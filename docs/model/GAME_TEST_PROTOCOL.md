# 游戏内验证协议（血泪版）

> 这份协议是为了修掉我犯过的一类错误：**把"内存涨到 900 MB"当成"进游戏了"**。
> 实际上游戏卡在"載入中…"时内存也会一路涨到 900 MB 以上，
> 于是多次把"卡死"误判成"进了主菜单"，浪费了很多轮。

---

## 1. 判定的唯一标准：**截图**

| 截图内容 | 结论 |
|---|---|
| 出现 `NAVIGATION` 面板（單人/多人/部隊組合…）| ✅ 真的进主菜单 |
| 出现战场地图（区域名 + 倒计时 `00:40:00`）| ✅ 真的进战斗 |
| 只有 `載入中…` + 战舰/云 | 🚫 **卡死**（超过 30 秒没变化就是卡死）|
| 黑屏 / 无窗口 / 进程消失 | ❌ 崩溃 |

**内存数字只能当参考，不能当判据。** 卡死时记得：
* 主菜单约 843–850 MB，战斗约 910–950 MB，但**卡死也会到 970 MB**。

## 2. 启动前必须做的检查（否则 Epic 会说"游戏正在运行"）

1. **杀掉残留进程**：`Get-Process WarGame3 | Stop-Process -Force`
   （残留进程 = 上次崩溃留下的窗口，或"Game did not terminate properly"对话框）；
2. **把待上报的崩溃报告挪走**，否则下次启动还会弹对话框：
   `%LOCALAPPDATA%\CrashRpt\UnsentCrashReports\WARGAME_131544\`
3. 确认 **Epic 启动器在运行**（没有就启动并等 45 秒）；
4. `Start-Service EpicOnlineServices` 后**立刻**启动游戏（服务只活约 6 秒）；
5. 出现 "Game did not terminate properly" → 对该窗口 `AppActivate` 后按 **`y`**。

上面的 1/2/3/4/5 已经封装在 `tools\game_launch.ps1` 里（还会累加启动次数到
`exported\launch\launch_count.txt`）。

## 3. 标准流程

```powershell
# 1) 装构建
python tools\install_build.py --pack exported\_xxx_dat.dat
python tools\install_build.py --ndf  exported\NDF_Win_xxx.dat

# 2) 启动 + 每 30 秒截图（默认 4 张，覆盖 2 分钟）
powershell -File tools\game_launch.ps1 -Shots 4 -IntervalSec 30 -Tag mytest

# 3) 看图判断（exported\launch\mytest_01..04.png）
#    30 秒仍是"載入中" -> 卡死，直接判失败，不用再等

# 4) 需要点 UI 时：先把 DSH 窗口挪开 + 把游戏切前台，再点
powershell -File tools\game_focus.ps1
powershell -File tools\click.ps1 -X 143 -Y 361

# 5) 无论成功失败，收尾
python tools\install_build.py --restore
python tools\install_build.py --status     # 三个文件都应显示 pristine
```

## 4. 为什么点击会打空

`click.ps1` 用的是**屏幕坐标**（`SetCursorPos` + `mouse_event`），
而 DSH 的窗口每次执行命令都会**自己弹到最前**——于是点击落在 DSH 上，游戏毫无反应，
截出来的图还是 DSH。`tools\game_focus.ps1` 会把 DSH 窗口挪到屏幕外再激活游戏，
**每次点击批次之前都要跑一次**。

## 5. 结论记录方式

每次实验记录三件事，缺一不可：

```
构建：pack=... ndf=...（md5/大小）
观察：t=30s 截图 -> 載入中 / 主菜单 / 战斗 / 崩溃
判定：卡死 / 通过 / 崩溃
```

已发生过的事故（用于自查）：
* 2026-11-22：把"838 MB"当主菜单，实际截图仍是"載入中"（`exported\ui_menu_ok.png` 可复查）；
* 2026-11-23：点卡片时截图拍到的是 DSH 窗口，误以为"卡片没崩"。

---

## ⚠️ 2026-11-23 修正：**禁止移动 DSH 窗口**

早期用 `SetWindowPos(-12000,-12000)` 把窗口挪出屏幕，导致用户无法切回桌面。
现在 `tools\game_focus.ps1`：

* 只 **最小化**（任务栏可恢复），从不移动窗口；
* `-Restore` 恢复窗口；`-NoHarness` 完全不碰它；
* 启动时若检测到窗口被挪到屏幕外（x/y < -5000），**自动放回 (120,80)**。

测试点击的标准流程：`game_focus` → 点击 → `game_focus -Restore`。
