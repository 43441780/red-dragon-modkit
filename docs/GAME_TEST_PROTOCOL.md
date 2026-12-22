# 游戏内验证协议

> 目的：判断"这份数据改动游戏到底吃不吃得下"。
> 唯一可靠判据是**截图 + 进程状态**，不是内存数字，也不是"进程还活着"。

---

## 1. 判定标准

| 观察 | 结论 |
|---|---|
| 主菜单（`NAVIGATION` 面板：單人/多人/部隊組合…） | ✅ 进主菜单 |
| 战场地图（区域名 + 倒计时） | ✅ 进战斗 |
| **启动并点掉弹窗后 20 秒仍是"載入中…"** | 🚫 **卡死**，直接判失败 |
| 黑屏 / 无窗口 / 进程消失 | ❌ 崩溃 |
| 弹窗（有错误日志） | ⚠️ 看日志；处理完再决定 |

内存只作参考：主菜单约 843–850 MB，战斗约 910–950 MB，但**卡死也会涨到 970 MB**。
所以"内存到 900 MB"绝对不能当成功判据。

---

## 2. 启动前必做（否则 Epic 会拒绝启动）

按顺序：

1. **杀残留进程**：`Get-Process WarGame3 -ErrorAction SilentlyContinue | Stop-Process -Force`
   —— 上次崩溃留下的进程 / 弹窗会让 Epic 认为游戏还在运行；
2. **关掉弹窗**：弹窗（"Game did not terminate properly" / 错误框）会**持有进程**。
   必须在下次启动前关掉；否则 Epic 一直认为游戏在跑，禁止重复运行。
3. **挪走崩溃报告**（否则下次还弹）：
   `%LOCALAPPDATA%\CrashRpt\UnsentCrashReports\WARGAME_<build>\`
4. **Epic 启动器在运行**（没有就启动并等约 45 秒）；
5. `Start-Service EpicOnlineServices` 后**立刻**启动游戏（服务只活约 6 秒）；
6. 启动时若弹 "Game did not terminate properly"：
   - **回车 / `y` / `n` 都能继续**（`y` = 加载上次良好配置，`n` = 正常启动）；
   - **不输入就一直卡在那里**——所以自动化必须"检测到窗口 → 发一个键"；
   - `core\game_probe.ps1` 已经封装了这一步（检测标题含 terminate 就 `SendKeys("y")`）。

> 直接点窗口右上角关游戏 = 制造上面的弹窗。测试结束优先用游戏内退出，或杀进程后清弹窗。

---

## 3. 三种失败模式

| 模式 | 表现 | 日志 |
|---|---|---|
| 卡死 | 一直"載入中…"，进程在、内存涨 | 一般无游戏日志；可截图定案 |
| 弹窗 | 错误对话框，进程挂着 | **通常带错误日志**，先读日志再关 |
| 闪退 | 进程消失 | 可能无游戏日志；**Windows 事件查看器**一般有记录 |

判失败前先截图存证；截图落在 `archive/screens/` 或测试目录。

---

## 4. 标准流程

主入口是 `core\game_probe.ps1`（自包含：预检 → 启动 → 截图 → 答弹窗）：

```powershell
# 0) 原版基线（任何测试前）
python core\restore_orig.py            # 应显示 need restore 0

# 1) 装测试数据（按需）
python core\edat_write.py replace in.dat out.dat "pc\ndf\patchable\gfx\everything.ndfbin" new.ndfbin

# 2) 只看环境，不启动
powershell -NoProfile -ExecutionPolicy Bypass -File core\game_probe.ps1 -CheckOnly

# 3) 启动 + 每 10 秒截图（60 秒）
powershell -NoProfile -ExecutionPolicy Bypass -File core\game_probe.ps1 -Tag mytest -TimeoutSec 60 -ShotEverySec 10

# 4) 看 data\out\game_tests\mytest_*.png
#    启动并点掉弹窗后 20 秒仍是"載入中" => 卡死

# 5) 收尾：恢复原版 + 确认
python core\restore_orig.py --apply
python core\restore_orig.py            # need restore 0
```

`game_probe.ps1` 会自动：杀残留 `WarGame3`/`CrashSender`、把待上报崩溃报告挪到
`data\out\game_tests\crashreports\`、启动 Epic 和 `EpicOnlineServices`、
遇到 "did not terminate properly" 弹窗发 `y`、逐次截图并写 `*_result.json`。

### 4.1 旧脚本（归档区，仅参考）

`archive\shelved\tools_legacy\` 里的 `game_launch.ps1` / `shot.ps1` / `game_focus.ps1` /
`click.ps1` 是早期版本，路径指向已迁移的 `tools\`、`exported\`；需要时按新分区改路径再用。

需要点 UI 时（DSH 窗口会抢焦点）：先 `game_focus.ps1` 最小化 DSH，再 `click.ps1 -X -Y`。

> 脚本执行策略：本机默认禁止运行 `.ps1`，要加 `-ExecutionPolicy Bypass`。

---

## 5. 牌组编辑器导航（2026-12-11 实测）

- 主菜单 →「部隊組合」→「建立」→ 填名字点「建立」→ 进入编辑器；
- 编辑器 9 个分区行：後勤/步兵/支援/坦克/偵察單位/車輛/直升機/飛機/海軍，
  点某行的「花費」格子直接打开该分区的单位选择页；
- **单位选择页是模态**：顶部那一排页签此时点击无效，要先点右下「返回」回编辑器；
- 单位选择页坐标（1920×1200 物理像素，窗口在 0,0）：
  「返回」≈(1813,1128)，「顯示單位資料」≈(1722,1128)；
- 编辑器分区行（花費:1 格子）x≈483，y 依次约 200/266/415/528/595/700/790/882/980。

## 6. 点击为什么老打空

`click.ps1` 用屏幕坐标，而 DSH 窗口每次执行命令都会弹到最前，点击就落在 DSH 上。
`game_focus.ps1` 会把 DSH **最小化**（不是移出屏幕）再激活游戏；每批点击前都要跑一次。

---

## 7. 记录方式

每次测试记录四件事：

```text
构建：pack=... ndf=...（大小/md5）
启动：弹窗?(y/n/回车) 首次截图时间
观察：t=10s / 20s -> 載入中 / 主菜单 / 战斗 / 崩溃
判定：卡死 / 通过 / 崩溃（附截图路径）
```

---

## ⚠️ 禁止移动 DSH 窗口

早期把窗口 `SetWindowPos(-12000,-12000)` 挪出屏幕，导致用户无法切回桌面。
现在只用**最小化**；`game_focus.ps1 -Restore` 恢复。
