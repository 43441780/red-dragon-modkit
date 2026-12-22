# 全量 375 类 · 深度分析 + 对象页面式拼装 · 执行规格（DEEP_PLAN）

> 2026-12-21 12:10 起 · 替代上一轮"84 类初筛"的浅层标准。
> 旧 `docs/modules/state.json`（84 类：66 static_ok / 1 tested / 17 needs_user）只作为**参考**，
> 不再算完成。全量 = `data/reports/schema_classes.json` 的 **375 个类**（62 核心表 + 313 其他表）。

## 0. 用户这次的要求（转写）

| 用户说 | 术语化 |
|---|---|
| "84 个？我们不是有 300 多个吗？要完整分析啊" | 覆盖全集 **U = 375 个 NDF 类**；旧 84 不算完成 |
| "一个类一定要经过充分研究，查阅社区资料，然后能测试的话测试，才算做完了，不然过一遍等于没过" | **完成标准 = 深度档案**（见 §2）；不能只靠一个置信度列就 `static_ok` |
| "一个一个分析，彻底搞明白了，再去看下一个" | **队列串行**：`data/modules/deep_state.json` 队头一个个取 |
| "子Agent用上…一个Agent分析一个两个类就可以了" | 每个子 Agent 只领 **1–2 个类**；深度回来由 lead 验收入 KB，再派下一批 |
| "不是把所有表都显示出来…打开了 T-34，是 T-34 自己的界面…有自己的直属属性…可以改属性，添加/删除模块…点击跳进对应模块的界面…如果它有调用模块接口，就显示它的子模块" | **对象页面式编辑器**（`/unit`）：一层一个对象页；直属属性 + 模块表/子模块引用；面包屑逐层钻取；非全表浏览 |
| "配上界面模块说明…点击武器管理表，打开的界面就有这个模块是做什么的，怎么用怎么改" | 每类一份 **KB 说明**（what / how_to_use / key_fields / pitfalls）在模块页展示 |

## 1. 状态（`data/modules/deep_state.json`）

- `pending` 未开始 → `researching` 已派子 Agent → `dossier_ok` 已收档案待 lead 验收
  → `deep_done` 已验收（结论+证据+来源够，或已实测） / `needs_test` 需 lead 跑实验 / `tested` 已实测 / `needs_user` 留给用户
- CLI：`python core\deep_state.py status|next|set <cls> <status> "<note>"|render`
- 进度表：`docs/modules/DEEP_COVERAGE.md`
- **验收标准（lead 负责）**：`data/modules/deep/<Class>.json` 存在且字段齐全（§2）；证据具体
  （类名/对象 id/计数/字段/社区文档来源）；"不确定"要写清试过什么；空话/仅复述中文表名 = 退回重做。

## 2. 每类深度档案 `data/modules/deep/<ClassName>.json`

```json
{
  "class": "TWeaponManagerModuleDescriptor",
  "title_zh": "武器管理器表",
  "status": "deep_done | needs_test | needs_user",
  "confidence": "确定 | 推测 | 不确定",
  "summary": "一句话（能不能说人话）",
  "what_it_does": "2–6 句，讲清在单位里扮演什么、引擎何时/如何用它，证据是什么",
  "how_to_use": "在编辑器/拼装里怎么用：从哪个模板克隆、要改什么、和谁配对、顺序",
  "key_fields": [{"name": "Salves", "type": "List", "meaning": "…", "typical": "…", "edit_tip": "怎么改/单位换算/坑"}],
  "relations": {"references": ["TAmmunition"], "referenced_by": ["TWeaponManagerModuleDescriptor…"], "in_t34": "…"},
  "pitfalls": ["共享对象先克隆", "…"],
  "evidence": ["数据：…个实例，…/…", "…"],
  "sources": ["docs/UNIT_AUTHORING_GUIDE.md §…", "URL 或 archive/research/…md"],
  "tests": [{"id": "…", "status": "passed | failed | not_run", "what": "…", "result": "…"}],
  "open_questions": ["…（没有就 []）"],
  "dossier_author": "subagent name",
  "updated": "2026-12-21"
}
```

- 至少 `key_fields` 覆盖该类的**全部**声明属性（允许分组，但每列一个 name）。
- `sources` 至少 1 条社区资料或仓库内文档链接（查过什么写什么；查不到就写"查过哪些关键词/没找到"）。
- 能测的：在 `tests` 写实验规格；由 lead 的统一测试通道执行（子 Agent 不启动游戏）。

## 3. 子 Agent 派工规则

- **一个子 Agent 只负责 1–2 个类**（从队列头取）；不许多领。每类独立档案。
- 必读：目标类的 schema_reference 条目、`data/ndf/everything.ndfbin` 真实实例（1–3 个有代表性的 unit/对象链）、
  `docs/modules/00-overview.md`、`docs/UNIT_AUTHORING_GUIDE.md`、`docs/NDF_DATA_GRAMMAR.md`、`docs/UNIT_SCHEMA.md`、
  `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`、
  `archive/research/rd_mod-src/development/docs/*`、必要时 `archive/shelved/` 历史笔记。
- 可以写 `%TEMP%` 只读 Python 脚本做统计；**只写自己的 `data/modules/deep/<Class>.json`（+可选的 `docs/modules/deep/<Class>.md`）**；
  不启动游戏、不改 NDF、不改其它文件。
- 返回：档案路径 + 3–5 条要点 + 不确定项 + 建议实验（如有）。

## 4. Lead 每轮

1. 从 `deep_state.py next` 取 1–2 个 `pending` 类 → `researching` → 派 1 个子 Agent（可多 Agent 并行，但每个只领 1–2 类）。
2. 收到档案：校验字段；抽查数字/引用；合格 → `deep_done`（或 `needs_test`）；不合格退回补。
3. 对 `needs_test`：能做的进统一测试通道（写回链路见 `EXPERIMENT_LOG.md`、`docs/Game 测试协议`）。
4. 更新 `DEEP_COVERAGE.md`；继续下一批。
5. 同时维护对象页面式编辑器 `/unit` + KB 说明。

## 5. 对象页面式编辑器（`/unit`，替换 `/assemble` 的"全表树"体验）

- **单位页**（打开 `Unit_T34_85M`）：标题+类名；**直属属性**（`TUniteAuSolDescriptor` 的字段，可改）；
  **模块表**（controller → 模块对象，可点进去 / 删除）；`＋ 添加模块`（选 controller + 模板模块 → 克隆并挂上）；
  `克隆此单位`、`校验`、保存。
- **模块页**（点模块表/子模块链接）：标题+类名；**直属属性**（可改）；**子模块**（该对象 `ObjectReference`/`List` 引用到的子对象，逐条可点进去）；
  `＋ 接引用`（把某模块接到某个可引用的属性）；`删除引用`；模块说明（KB：做什么 / 怎么用 / 怎么改 / 坑）。
- **面包屑/返回**：`Unit_T34_85M › 武器管理器 #41579 › 炮塔 #53660 › 挂载 #70663 › 弹药 #87905 …`；
  只显示当前对象的属性+子模块，**不显示全库表**（需要全表可点"表编辑器"链接）。
- API：在 `assemble_model.py` 基础上补：对象视图（直属属性、子模块、模块表）、`remove_unit_module`、`remove_ref`，
  复用 `set_prop` / `add_ref` / `add_unit_module` / `clone_module` / `clone_unit` / `check`。
- 模块说明来源：`data/modules/deep/<Class>.json`（有则展示 what/how_to_use/key_fields/pitfalls；没有则显示表描述+列含义，并标"深度分析待做"）。

## 6. 完成条件

- `deep_state.json`：375/375 终态（`deep_done` / `tested` / `needs_user`；`skipped` 仅限确实非模块的占位类，需注明理由）。
- `/unit` 页面可用：从 T-34 逐层点到 武器管理器→炮塔→挂载→弹药，能改属性、添加/删除模块，显示模块说明。
- 最终报告 + 遗留名单（`docs/modules/DEEP_NEEDS_USER.md`）。

## 7. 自动运行时段（2026-12-21 用户追加）

**北京时间 09:00–12:00、14:00–18:00 停止；其余时段（12:00–14:00、18:00–次日 09:00）继续。**

| 定时任务 | id | 时间 | 作用 |
|---|---|---|---|
| 红龙 375 类深度分析 + 对象式拼装自动推进 | `schedule-51acd202-acaf-4e1c-a37f-4cb06ca1d5d9` | `FREQ=DAILY;BYHOUR=12,13,18,19,20,21,22,23,0,1,2,3,4,5,6,7,8;BYMINUTE=15,35,55` | 只在允许时段 :15/:35/:55 触发 → 继续深度分析/`/unit` |
| 红龙任务 · 休止时段暂停（09:00 / 14:00） | `schedule-2e691054-998e-43ec-a76d-30cbbe7d91ef` | `FREQ=DAILY;BYHOUR=9,14;BYMINUTE=0` | 若 goal 还在 active → `update_goal pause`；否则什么都不做 |
| 红龙任务 · 休止结束恢复（12:00 / 18:00） | `schedule-3352e010-3583-460f-9b1c-2c5aeb43f0f4` | `FREQ=DAILY;BYHOUR=12,18;BYMINUTE=0` | 只是"开始工作"提示：直接按本计划继续（不调 update_goal） |

**⚠️ 当前 goal 状态：`paused`。** 2026-12-21 12:25 验证"暂停→恢复"机制时发现：`update_goal pause` 成功，但
`update_goal resume` 被拒（`the model cannot resume a paused goal; the user must resume it`）。
所以 goal 的自动续轮已停，**工作改由上面的定时任务（允许时段每 20 分钟）驱动**。
- 不影响：定时任务照常触发，读 `deep_state`/派子 Agent/验收/`/unit` 都继续做。
- 若用户想恢复 goal 的自动续轮：在对话/界面里明确说"恢复 goal"即可（用户才能 resume）。
- 如果 goal 被用户恢复：休止任务会在 09:00/14:00 再次暂停它；但 12:00/18:00 的启动任务不会自动 resume（模型不能），所以恢复后仍需用户操作。
- 完成时的 goal 标记：goal 仍 paused 时模型不能 `update_goal complete`；到时会在报告里说明，或请用户恢复后再标完成。
