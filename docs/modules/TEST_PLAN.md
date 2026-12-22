# 模块逐个验证 · 执行规格（TEST_PLAN）

> 2026-12-21 · 用户需求 → 可执行术语的转写 + 自动循环的规则。
> 配套：`docs/modules/00-overview.md`（六组静态分析）、`docs/modules/COVERAGE.md`（84 类进度）、
> `data/modules/state.json`（机器状态）、`docs/modules/NEEDS_USER.md`（留给用户的名单）、
> `docs/modules/EXPERIMENT_LOG.md`（实验流水）。

## 1. 用户原话 → 术语转写

| 用户原话 | 术语 / 定义 |
|---|---|
| "所有模块都过一遍" | **覆盖全集 U** = `docs/modules/01..06` 的 84 个 `##` 模块类（见 `COVERAGE.md`，group 01–06），每类必须到终态 |
| "能分析的分析" | **静态判定**：读已有分析 + 重算数据（`schema_reference.json` / `everything.ndfbin` / 英文社区文档）能定论 → `static_ok` |
| "分析不出来的你就跑测试" | **单变量对照实验**：克隆单位/模块，只改一个字段；写回游戏数据 → 启动游戏 → 观察 → 还原 → `tested` |
| "读图不太行…动态特效之类静态图片不好分析" | **判读能力边界 / 遗留项**：截图只能稳定读静态数值、卡面、模型外观；粒子、镜头、音效、细微动画、微观时序这类动态现象 → 标注 `needs_user` |
| "剩下的给我个名单" | **`docs/modules/NEEDS_USER.md`**：每项写"卡在哪 / 试过什么 / 已排除什么 / 建议你怎么看" |
| "跑个自动任务…按列表一个个跑…全部跑完" | 自动循环：每次从 `state.json` 的 `queue_order` 取未决类的第一项处理并落状态；直到全部终态。定时任务每 15 分钟续跑，goal 维持目标 |

## 2. 覆盖全集与状态

- **U：84 个类**（武器 9 / 防御 22 / 外观 15 / 移动 13 / 身份 14 / 杂项 11），由 `core\module_state.py reset` 从六份文档的二级标题生成。
- **状态机**（`data\modules\state.json` → `classes.<类名>.status`）：
  - `pending` 未审 → 每轮从队头取；
  - `static_ok` 静态已解（写 `note`：结论 + 证据）；
  - `needs_test` 静态未决，已写实验（`experiments` 可记条目/优先级）；
  - `tested` 已实测并得结论（写 `note`：实验、观察、结论）；
  - `needs_user` 实测仍判不了 → 进 `NEEDS_USER.md`；
  - `skipped` 不适用/重复（极少）。
- **终态** = `static_ok` / `tested` / `needs_user` / `skipped`。**完成条件：84/84 终态**，然后写最终报告并停掉定时任务。

工具：
```powershell
python core\module_state.py status       # 进度 + 下一个 pending
python core\module_state.py next         # 下一批未决类（前 8 + 详情）
python core\module_state.py set <类> <状态> "<备注>"
python core\module_state.py groups
python core\module_state.py render       # 重新生成 docs/modules/COVERAGE.md
```

## 3. 每个类的处理 SOP

1. **静态复核**：读它在 `01..06` 的节（含"置信度/不确定项/实验"）+ 需要时回原库统计。
   - 能定论 → `module_state.py set <类> static_ok "<一句话结论 + 证据>"`，下一类。
   - 有明确未决问题 → `needs_test`，记下要测的最小问题（一般取该节实验表的 P0/P1），进入 2。
2. **设计单变量实验**（先写进 `EXPERIMENT_LOG.md` 的 `planned` 行）：
   - 模板：复制 `Unit_T34_85M`（或该模块更合适的宿主）→ 克隆相关模块/子对象 → **只改一个字段** → 接回引用。
   - 预期观察必须写清：期望在哪个界面看到什么（兵牌数值 / 武器卡 / 模型 / 行为）。
3. **执行（写回 → 启动 → 观察 → 还原）**：
   - 基线：`python core\restore_orig.py` 必须 `need restore 0`。
   - 改 NDF：`core\ndf_edit.py` 的 `NdfEditor(raw)` → `find(obj, "字段名")` → `set_scalar(obj, name, new)` → `to_bytes()` 写新 `.ndfbin`。只支持同尺寸标量（Int32/UInt32/Float32/Bool/…）——很多 P0 正合适。需要新增/改引用/克隆对象的实验留到能做对象克隆时（`deep_clone.py` / `ndf_build.py` 已有雏形）。
   - 回写容器：`python core\edat_write.py replace <原 NDF_Win.dat> <新 NDF_Win.dat> "pc\ndf\patchable\...\everything.ndfbin" <新.ndfbin>`（原版备份在 `data\orig\NDF_Win_131544.orig`）。
   - 安装到游戏：备份已由 `restore_orig.py` 持有；把新 `NDF_Win.dat` 复制到游戏对应路径。
   - 启动：`powershell -NoProfile -ExecutionPolicy Bypass -File core\game_probe.ps1 -Tag <exp> -TimeoutSec 60 -ShotEverySec 10`；按 `docs/GAME_TEST_PROTOCOL.md` 判读（主菜单 / 战斗 / 卡死 / 崩溃）。
   - 导航：参考 `docs/GAME_TEST_PROTOCOL.md` §5 的兵牌编辑器坐标；需要点击时按协议先最小化干扰。
   - **还原**：`python core\restore_orig.py --apply`，再 `python core\restore_orig.py` 确认 `need restore 0`（每一步测试后都做）。
4. **记录**：`EXPERIMENT_LOG.md` 加一行（编号、类、改法、构建 hash、截图路径、观察、结论）。
   - 结论明确 → `tested`；静态回推也可以 -> `static_ok`（注明由实验佐证）。
   - **判读不了**（动态特效/镜头/音效/微观时序/截图读不出）→ `needs_user`，并在 `NEEDS_USER.md` 写一条（卡在哪、试过什么、建议你怎么看）。
5. **继续下一类**，直到覆盖完成。

## 4. 自动循环

- **定时任务**（每 15 分钟，target=本会话）：读本文件 + `COVERAGE.md` + `state.json` → 按队列继续；每轮至少推进一个类。
- **goal**：保持本任务为长期目标（自动续轮）。
- 不要每做两个就停：**只要还有 `pending` / `needs_test`，下一轮继续**。
- 只有"无法绕过的硬阻塞"（例如游戏多次启动失败 / 写回链路确定不可行）才停下来写 blocker；
  若写回不可行：仍把全部类过一遍 —— 能静态的 `static_ok`，其余标 `needs_user` 并写明"未实测（工具受限）"。
- 全部 84 个类终态后：更新 `NEEDS_USER.md` 为最终名单，写最终报告，暂停/删除该定时任务，`get_goal` → 标完成。

## 5. 安全 / 边界

- 改游戏文件前先 `restore_orig.py --apply` 有备份；**每个实验后必须还原并确认 need restore 0**。
- 只动 `NDF_Win.dat` 的 `pc\ndf\patchable\...\everything.ndfbin` 这一个条目（先只做同尺寸标量）。
- 游戏测试截图存 `data\out\game_tests\`；不删历史。
- **只做验证，不做"新玩法"**；不碰联机、不碰存档；不需要改其它数据文件。
- 实验一次只改一个变量；不猜着下结论——有疑问就标 `needs_user`。
- 时间预算：单次游戏启动/截图约 1–3 分钟；每轮做完一个类（或一个实验）即可停待下一轮。

## 6. 写回预检（2026-12-21 02:35，未进游戏）

- ✅ `NdfEditor(data\ndf\everything.ndfbin)` → `find(unit, "ProductionYear").value = 1969` → `set_scalar(..., 1986)` → `to_bytes()`（1,578,006 B，原 1,578,004 B）→ 以 `ndf_explore.Model` 重新解析 → `ProductionYear = 1986`。
- ✅ `python core\edat_write.py replace data\orig\NDF_Win_131544.orig <tmp>\pilot_NDF_Win.dat "pc\ndf\patchable\gfx\everything.ndfbin" <patched.ndfbin>` → 新容器 7,395,437 B，2664 条，everything 条目 1,578,006 B，能读回。
- ⚠ 新容器只有原 24,281,088 B 的 ~30%（`EdatWriter.rebuild` 把各条目紧凑重排、丢掉原 padding）。逻辑上自洽（文件数/字典/校验/MD5 都对），**但游戏是否接受未测** —— 自动轮第一步就用这个实验验证；若不接受，备选：
  1. `edat_write.patch_inplace`：要求替换 blob 与原条目**同字节数**；可对 patched ndf 用 zlib 重新压缩并补零到原长度（zlib 流末尾允许尾随字节），再 in-place 替换条目 + MD5；
  2. 只修压缩流内某字节（不改大小）等其它手段。
- 这些只是工具预检，**尚未改游戏目录**；`restore_orig.py` 状态仍是 need restore 0。

### 6.1 后续实测（2026-12-21 02:33–02:42，EXP-01）✅

- 已把上面的预检真的装进游戏：`ProductionYear 1969→1986`，启动到主菜单（重建 7.4MB 容器**被游戏接受**），
  兵工廠搜索 `T-34` → 第一张卡 `KPz T-34/85M` 的右下"年份"= **1986**（原版 1969）。
- UI 流程/坐标/坑（输入法要切美式键盘、搜索框要重启清空、重试启动）写进了 `EXPERIMENT_LOG.md` 的 EXP-01。
- 已还原：`restore_orig.py --apply`，`NDF_Win.dat` 回 24,281,088 B。
- **现在 can 做**：同尺寸标量补丁（Int32/UInt32/Float32/Bool 等）的实验；列表元素/克隆对象/改引用的实验还需要扩展编辑工具。
