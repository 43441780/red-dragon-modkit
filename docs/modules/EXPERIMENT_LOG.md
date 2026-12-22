# 模块实验流水（EXPERIMENT_LOG）

> 按 `docs/modules/TEST_PLAN.md` 维护。每次实验：编号 · 类 · 改法（克隆/字段/原→新） ·
> 写回方式 · 截图 · 观察 · 结论 · 还原确认。

---

## EXP-01 · 写回链路验证：`Unit_T34_85M.ProductionYear` 1969 → 1986（2026-12-21 02:33–02:42）

**目的**：证明"同尺寸标量补丁 → 重建 NDF_Win.dat → 游戏接受 → 兵工廠单位卡读数变化 → 还原"整条链路可用。
（`ProductionYear` 属于单位 `TUniteAuSolDescriptor`，不在 84 类覆盖清单里——本实验是工具链验证，不改变任何类的状态。）

| 项 | 值 |
|---|---|
| 对象 | `Unit_T34_85M`（object `#19914`）；兵工廠显示名 **KPZ T-34/85M**，东德 RDA；原 `ProductionYear=1969`（`data\schema\units.csv` year=1969、默认 NDF=1969） |
| 改法 | `NdfEditor(data\ndf\everything.ndfbin)` → `find(obj, "ProductionYear")` → `set_scalar(…, 1986)` → `to_bytes()` = 1,578,006 B（原 1,578,004 B）；`ndf_explore.Model` 重解析 = 1986 |
| 回写 | `python core\edat_write.py replace data\orig\NDF_Win_131544.orig %TEMP%\pilot_NDF_Win.dat "pc\ndf\patchable\gfx\everything.ndfbin" %TEMP%\pilot_pt.ndfbin` → 新容器 **7,395,437 B**（原 24,281,088 B，2664 条，校验/MD5 自洽） |
| 安装 | 新 NDF_Win.dat → `…\Data\WarGame\PC\131544\NDF_Win.dat` |
| 启动 | `game_probe.ps1 -Tag pilot01 -TimeoutSec 60 -ShotEverySec 10` → 主菜单正常（840MB，60s 后仍活着）→ **重建容器被游戏接受** |
| 导航 | 旧脚本在 `archive\shelved\tools_legacy\`（`game_focus.ps1` / `click.ps1` / `shot.ps1`；`shot.ps1` 要先建好 `archive\shelved\exported\`）。主菜单 `(143,496)` 部隊組合 → `(119,375)` 兵工廠 → 点搜索框 `(300,267)` → 输入 `T-34` → 5 条结果 |
| 读图 | 右面板标题 **KPz T-34/85M**，右下 **年份 1986**（改变前 units.csv=1969）→ ✅ 生效 |
| 截图 | `docs\modules\shots\EXP01-year1986.png`（兵工廠搜索+卡面 1986）、`EXP01-year1986-detail.png`（详情页 1986） |
| 还原 | `python core\restore_orig.py --apply` → `…\131544\NDF_Win.dat` 回到 24,281,088 B；输入法切回中文 |

**踩到的坑（下一轮直接用）**

1. `game_probe.ps1` 在 `-TimeoutSec` 到点后会留下游戏进程；要重开先 `Stop-Process WarGame3 -Force`。强杀后的第一次启动可能 15s 就退（`pilot01b`）；**再跑一次** `game_probe` 会答掉 "recovery dialog"（`pilot01c`：dialogAnswered=1）→ 正常进主菜单。所以启动失败先重试一次，仍失败才算阻塞。
2. 兵工廠搜索框输入：**中文输入法候选框会吃字符**。先 `Win+Space` 切到"美式键盘"再 SendKeys；切回中文也用 Win+Space。
3. 游戏文本框不吃 `Ctrl+A`（会被当快捷键弹出个 "1 T-" 小浮层）、退格和 `Shift+End` 也不能清空——**只会在末尾追加**。要清空搜索框最省事的是重启游戏（搜索框初始为空）。
4. 兵工廠列表右侧面板：搜索后默认显示第一个结果；`顯示單位資料` 会进详情页（列表消失），`返回`(1813,1128) 回列表。
5. 点击坐标用 1920×1200 的窗口坐标（截图同尺寸）。

**结论**：写回链路 ✅ 跑通；`ProductionYear` 直接驱动兵工廠卡面"年份"。后续实验可沿用此流程。

---

## EXP-02 · `TMissileCarriageWeaponInfo.Count` 6 → 5（A-10 的可见导弹枚数）— 2026-12-21 02:42–02:48

**问题**：`TMissileCarriageWeaponInfo`（一条可见导弹组）是纯视觉的，还是影响备弹/发射？`Count` 是不是"可见弹体枚数"？

| 项 | 值 |
|---|---|
| 对象 | `#77150`（`TMissileCarriageWeaponInfo`，A-10A THUNDERBOLT II 的 MissileCarriage 链，doc 给的是 A-10 的 WeaponInfo）。字段 `WeaponIndex=2`、`MissileType=2`、`Count=6`（UInt32） |
| 改法 | `NdfEditor.set_scalar(obj, "Count", 5)` → `exp02b.ndfbin` 1,578,003 B → `edat_write replace data/orig/NDF_Win_131544.orig …` → 7,395,434 B；重解析确认 Count=5 |
| 基线 | 原版启动（game_probe -Tag exp02base，答 Y）→ 部隊組合 → 兵工廠 → 搜 `A-10` → 5 条结果，选中 **A-10A THUNDERBOLT II**。模型机翼下挂架：**6 枚**白色 Maverick（裁图左）。面板写 `AGM-65B Maverick … x 6`（这是弹药数，另一个字段） |
| 补丁运行 | `game_probe -Tag exp02b` → 主菜单正常 840MB → 导航 → 搜 `A-10` → **模型挂架变 5 枚**（裁图右）→ 面板仍 `x 6`（弹药数没受影响） |
| 读图 | `docs\modules\shots\EXP02-A10-compare.png`（左=原版6，右=Count5）、`EXP02-A10-baseline-count6.png`、`EXP02-A10-count5.png` |
| 副作用 | **`Count=2` 的构建（exp02patch）进 A-10 预览会崩溃**：第一次在兵工廠/搜索后崩（2 次复现），恢复弹窗后重试仍崩（崩溃报告 02:44:40 / 02:46:04）。`Count=5` 正常 —— 结论先记为"改小到 2 可能越界/不合法（也可能是偶发）" |
| 还原 | kill WarGame3 → `restore_orig.py --apply` → NDF_Win.dat 24,281,088 B → `need restore 0`；输入法切回中文 |

**结论（→ `TMissileCarriageWeaponInfo` = `tested`）**：
`TMissileCarriageWeaponInfo.Count` **驱动模型上可见导弹/弹体的枚举枚数**（6→5，模型少一枚）；**不影响面板弹药数**（x6 不变）；`Count=2` 时游戏预览崩溃，说明该值不是随便能设小（可能受网格/挂点容量限制）——具体下限留给用户/后续。
`WeaponIndex` 与 `MissileType` 的语义仍未实测（doc 给了 711/711 的对应关系）。
