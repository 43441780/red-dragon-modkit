# DEEP_FINAL_REPORT — 375 类深度分析 + 对象页面式编辑器（收尾报告）

**日期**：2026-12-22 09:12（北京时间） · **执行跨度**：2026-12-21 12:10 → 2026-12-22 09:12
**结果**：375 / 375 个 NDF 类全部有深度档案（`data/modules/deep/<Class>.json` + `docs/modules/deep/<Class>.md`）；`deep_state` 全部 **`needs_user`**（原 `needs_test`）；没有 `pending`/`researching`。

---

## 1. 交付物

| 路径 | 内容 |
|---|---|
| `data/modules/deep/<Class>.json` | 375 份机器可读深度档案（14 个必填键：class, title_zh, status, confidence, summary, what_it_does, how_to_use, key_fields, relations, pitfalls, evidence, sources, tests, open_questions） |
| `docs/modules/deep/<Class>.md` | 375 份可读深档（与 JSON 同源、逐字段表、引用链、EXE 证据、改法、实验规格） |
| `data/modules/deep_state.json` | 375 类状态（全部 `needs_user`）、`queue_order`、日志、`errata` E-001…E-001f / E-002 / E-003 / E-004 |
| `docs/modules/DEEP_COVERAGE.md` | 状态/覆盖总表（`deep_state.py render` 生成） |
| `docs/modules/DEEP_NEEDS_USER.md` | **遗留实测清单**：2869 条 experiments、2868 not_run、1 passed，以及逐类首条实验索引 |
| `docs/modules/DEEP_ERRATA.md` | 全局勘误（尤其 E-001：`0x09+0xAAAAAAAA` 是 IMPR import，不是 TRAN 下标） |
| `docs/table_editor/unit.html` + `core/assemble_model.py` + `core/unit_kb.py` + `core/table_server.py` | `/unit` 对象页面式编辑器（单位→模块→子模块→面包屑，直属属性、增删模块、子模块引用、深度 KB） |
| 既有 `docs/modules/DEEP_PLAN.md`, `DEEP_QA.md`, `EXPERIMENT_LOG.md`, `TEST_PLAN.md`, `UNIT_SCHEMA.md`… | 计划/旧 QA/测试记录，保留不动（旧 `docs/modules/state.json` 未改） |

统计（按 375 份 JSON 重算）：

- 类：**375**（core 62 + other 313）
- 置信度：**确定 268 / 推测 105 / 不确定 2** — 不确定 = `TGhostManagerDescriptor`、`TFloatArmeArmureContainer`
- 实验规格：**2,869 条**；`passed` **1**（`TMissileCarriageWeaponInfo` EXP-02）；`not_run` **2,868**；每个类都有 tests（0 个类无 tests）
- `open_questions` 合计 **4,678** 条；`sources` 合计 **7,269** 条；`evidence` 合计 **6,190** 条

## 2. 过程

- 47 批 × 1 子 Agent / 类：batch1–46 各 8 类（368），batch47 为最后 7 类；合计 375。
- 每类子 Agent 必读 `DEEP_PLAN.md` §2、`schema_reference.json` 条目、旧浅层文档、相邻已交深档、社区资料（WGRD Mod Toolkit / rd_mod / WRG-Patcher / EXE RTTI/字符串）并对 `data/ndf/everything.ndfbin` 做全量只读重算（126,019 对象 / 375 类）。
- Lead 对每份 JSON 检查：必填键、`key_fields` 覆盖声明属性、tests、sources、MD 存在 → `deep_state.py set <Class> needs_test …` → 最后统一转 `needs_user`。
- 子 Agent 只写自己两个档案文件，不启动游戏、不改 NDF；全部 `tests` 为 `not_run` 的实验规格（唯一历史 passed 为 EXP-02）。
- 期间修复若干上游档案/文档错误并写入 `DEEP_ERRATA.md`（下面 §4）。

> 插曲：batch29 首派 8 个子 Agent 全因 `TRANSPORT` 中断，保留已落盘产物并续派后 8 类补齐；详见当时汇报。

## 3. `/unit` 对象页面式编辑器（可用）

- URL：**http://127.0.0.1:8766/unit**（`core\table_server.py --port 8766`，当前监听 PID 14940）。
- 收尾验证：`GET /unit` → **200**（17,687 B）；`GET /api/assemble/state` → **200**，返回 `units: [Unit_T34_85M]`、**206 个模块**；深度 KB 走 `core/unit_kb.py` 读取 `data/modules/deep/<Class>.json`（deep 命中）。
- 能力（前几轮已完成并验证）：
  - 单位页：T-34 直属属性可改；模块表可点/删除/添加（模板克隆 + controller）；`克隆此单位`、`校验`、保存。
  - 模块页：直属属性可改；引用的子模块可点进（武器管理器 → 炮塔 → 挂载 → 弹药…）；`＋ 接引用`、`删除引用`；面包屑与 `?ref=` 深链。
  - 右侧 **深度知识库**：显示 `what_it_does` / `how_to_use` / `key_fields` / `pitfalls`；若类没有深档则退回旧说明并标注。
- 限制：`data/editor/project.json` 仍只导入 T-34 草稿（1 单位 / 206 模块）；要编辑别的单位需先在单位页导入。`deep_clone.CLONE_CLASSES` 不含许多新分析类（各深档 pitfalls 已逐类记）；`add_unit_module` 会生成 `selection:[]`；共享对象不能原地改。旧 `assemble.html` / `nesting.html` / 旧 `state.json` 保留参考，不参与完成统计。

## 4. 全局勘误（读旧档前必看 `DEEP_ERRATA.md`）

1. **E-001 — `0x09+0xAAAAAAAA` 是 IMPR import 引用，不是 TRAN 下标**。`core/ndf.py` 的 `T_TRANSTABLE` 命名/`n.trans[i]` 显示是错的；正确用 `IMPR` ReferenceTree（同 EXPR）解析跨文件路径。实例：
   - `TInterfaceInGameResources #115141` 的 3 个 import（296/297/298）→ InGameManagerHandler / InGameHUDResource / UIWargame2InGameAlertMessagesResource #2183。
   - `TBase_Apparence_Constante`：Forest raw42→`MultiRenderTypeMaterialPack_Forest`；但 raw45→`ShootVideoModeDisabled`（scene #1040 TEugBMutableFloat），**并非所有字段名都吻合**（E-001b）。
   - `Camera` raw3→`$/M3D/Scene/CameraPrincipale`→scene #1 `TCameraWithMover`；`Scene2D` raw192→`$/M3D/Scene/Scene_2D_Interface`→#776。
   - `TAreaEffect` 的“材质名错位”应撤销：按 IMPR 解后 #24–#45 与 22 个 `*_Effect_*` 一一对应（E-001e）。
   - ZoneManager 代理：#115036→`ScriptZoneManagerProxy`；#18574/#18575→`CommandZoneManagerProxy`；#115089→`CampagneDynamiqueZoneManagerProxy`（E-001c）；`THelperVisibility.RangeList`→`$/GFX/Visibility/AllRanges`（E-001c）；`TEnumAlertMessageType` 的 UI 字段不是“同名干扰”而是 import→同一对象 #2183。
   - `TShowRoomDeckRuleManager`：`TDeckRulesModifier.Texture` raw313–321→`OutgameTexture_DeckBonus*`（E-001d）。
2. **E-004**：`TGetFromContext_*` 的 `Variability` raw29 → IMPR `$/Variability/Fx`（不是 `TRAN[29] System`）；`TIntrinsicCall_*` 的 `Intrinsic` raw30–35/37/182 → IMPR `$/System/EvaluableIntrinsics/*`（早先“枚举内码”机制改为 import slot，语义名不变）。
3. **E-002**：`TLabelTransformScaleAsInterface` apply `0xe66b20` 仅行0–2 乘 `s`，平移行保持 1.0，且 `s==1.0` 跳过 → 旧“四行同乘”错；Post/Pre 的位移不被它缩放。
4. **E-003**：`TLabelTransformPostTranslate` 平移广播 lane4 是 0 不是 z；Pre/Post 代数可交换。
5. 其他已修文字：`TUniteDescriptor` FOB 模块共享分类（逐 FOB 只有 TypeUnit/ApparenceModel/CompanyUnit 三槽不同，其余 20 槽 23 家共用）、`TNdfVectorList` 米换算（×7/520 得 211.3/105.6/28.9 m，旧 157/78.5/21.5 是 raw÷100）、`TPoolModel` navy 标签（`GUN_ship`/`GUN_AAsh` 实为直升机标签，剔除后 169/174=97.1%、15/1,315=1.1%）。

> E-001 的发现是逐类分析过程中自然冒出来的：旧库到处使用 `n.trans` 名字，所以**任何旧档依赖 `TRAN[n]` 名字的语义判断都应先对照 `DEEP_ERRATA.md`**；但 OREF 图、对象/实例计数、EXE 地址、字段偏移等不受影响。

## 5. 最值得记住的跨类结论（示例）

- **大量 “类” 不是单位模块**：如 `TWorldInterface`、`TWorldConstantes`、`TBaseUniteConstantes`、`TBase_Apparence_Constante`、`TModernWarfareUniteDescriptorConstantes`、`TStrategicActionConstantsDescriptor`、`TEnum*`、`TLabel*`、`TGfxProperties`、`TAllUnits`、`TDeckAttributes` 等全局单例/枚举/配置根，0 入边或仅全局引用；不可挂到单位 Modules。
- **对象级共享很普遍**：如 `TWreckageAndLodSelector #58999` 被 1,832 模板引用；`#18548` 47 入边/5 类；`#18559` 5 入边；`TGameplayArmeArmureContainer #112746` 是 65×30 全局伤害倍率表（1,945 格）；`TModernWarfareResourcesAccesser #19`/`TWargameResourcesAccesser #20` 只有两个/0 个 NDF 字段，但 EXE 的 `CommandPointResource` 只在 #20 运行时存在。
- **很多字段是 EXE-only**（NDF schema 不能写）：如 `TAirplaneModuleDescriptor.TravelDuration`、`TFormationConstantes.PositionTyranProfondeur`、`TAirplaneConstantes…` 的多字段、`TSoundAndMusicSwitchDescriptor` 的 2 个字段、`TWorldInterface` 的 +0x44/+0x54/+0x60 槽、`TStrategicActionConstantsDescriptor` 的 18 个字段、`TWorldInterface` 三个 import/三个 Map。
- **0 属性类不会出现在 `schema_reference.json`**（该文件只收录有声明属性的 365 类；375−365=10 个 0 属性类）。它们仍有 `schema_classes.json` 与深档；判断类是否存在要查 `everything.ndfbin` 的 CLAS，不要以 report 缺条目误判。
- 运行时代码证据来自 `data/orig/WarGame3.exe.orig` 只读反汇编/RTTI/字符串；深档内已写地址与调用点，但**全部运行时行为/视觉效果未实机验证**（见下）。
- **改法通律**：改前 clone 共享链；不能改全局单例/TSingleton 对象本身；`NdfEditor.set_scalar` 不支持 Vector/OREF/TableString 等类型；0xAAAAAAAA 的 import 不能用 `tran:` 写；单位页的可编辑范围以 `/unit` 的当前能力为限。

## 6. 遗留 / 未做（交给用户）

- **实测**：2,868 条 tests 仍是 `not_run`；1 条 passed 是历史的 EXP-02。要让任何类的置信度从 推测 变 确定/tested，需要进游戏或用调试器逐条验证。`docs/modules/DEEP_NEEDS_USER.md` 是逐类索引与实验入口。
- **2 个不确定类**：`TGhostManagerDescriptor`、`TFloatArmeArmureContainer`（用途仅数据/结构；未定位消费者）。
- **`/unit` 的深 KB** 来自本批 deep JSON；`core/deep_clone.py` 的类白名单、List/Vector 编辑、共享对象隔离仍有限（各 pitfalls 有写）。当前实际项目只含 T-34。
- **旧 `docs/modules/state.json`（84 类浅层）未改**；旧文档中依赖误读 TRAN 名的句子与 E-001 冲突者，以 `DEEP_ERRATA.md` 为准。
- **goal 仍为 paused**（模型不能 resume/complete）。自动定时任务现已停用；用户如需继续，请手动恢复 goal 或直接打开对话。若要接着做，可先跑 `DEEP_NEEDS_USER.md` 的高优先项，再每类把 `tests[].status` 更新为 passed/failed，并将已验证的类经 `deep_state.py set <Class> tested "…"` 设为终态 `tested`。
