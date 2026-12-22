# TGracePeriodStepForDeploiementTimer · 部署计时器·宽限步长

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-graceperiod` · 状态 **needs_test** · 置信度 **推测**
> （数据 / 引用 / 4 实例 / 2 字段是只读全量重算的确定事实；运行时公式来自 `WarGame3.exe.orig` 的静态反汇编，**未启动游戏实测**。）
>
> 机器可读版：[TGracePeriodStepForDeploiementTimer.json](../../../data/modules/deep/TGracePeriodStepForDeploiementTimer.json)

## 0. 一句话

**这是「部署阶段有人按下 launch 后，给别人留多久」的阶梯参数表**：4 个纯数据对象各有两个 Int32，按「部署阶段已过秒数」挑一个倍率，把基础宽限 `GracePeriodForTimer=20` 秒放大成 **120 / 80 / 40 / 20 秒** 的倒计时；全库只挂在唯一的部署阶段 `TDeploiementGamePhaseDescriptor #18573.StepList[0..3]` 上，没有任何单位可达。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TGracePeriodStepForDeploiementTimer` / **67** |
| 实例 | **4**（#18576、#18577、#18578、#18579） |
| 声明属性 | **2**：`TimeMaxInSecond`(391, Int32)、`GracePeriodMultiplicator`(392, Int32)；4/4 填充 |
| 值域 | `(60,6)`、`(120,4)`、`(180,2)`、`(-1,1)`，4 个组合互不相同 |
| 入边 | **4** 条，全是 `TDeploiementGamePhaseDescriptor #18573.StepList[0..3]`，每个目标入度 1 |
| 出边 | **0**（两个字段都是 Int32，没有任何 ObjectReference / 字符串 / List） |
| top 标记 | 4 个全部 `top=False`；父 #18573 与根 #18571 为 `top=True` |
| 名字字段 | 无 `ClassNameForDebug`、无 `_ShortDatabaseName` |
| 祖先并集（含自身） | 6 个对象：4 步 + #18573 + #18571；0 入边根是 `TGamePhaseManagerDescriptor #18571` |
| 可达性 | T-34 #19914 的 295 对象闭包 **0 命中**；#18571 前向闭包 61 个对象；#18573 闭包 53 个 |
| 工具可达 | `data/editor/project.json` 0 命中；`core/deep_clone.CLONE_CLASSES` 不含；`/unit` 无入口 |
| 全库合计 | 126,019 对象 / 375 类 / 1,996 属性 |

## 2. 声明属性逐项（2 个，全覆盖）

### 2.1 `TimeMaxInSecond` — Int32，prop_id 391

- **字面**：TempsMaxEnSecondes（法语编辑器标签「最大秒数」）。
- **运行时的含义（静态推断）**：它是**时间门限**。运行时算 `e = 0.2×时钟 tick − 阶段 Init 时记的起始秒数`（= 部署阶段已过秒数），按 `StepList` **列表顺序**取第一个满足
  `TimeMaxInSecond > e`（**严格大于**）的步；`TimeMaxInSecond == -1` 是特例哨兵，命中就取这一步（不再比大小）。全部不命中 → 倍率 1。
- **典型值**：`60`(#18576, [0])、`120`(#18577, [1])、`180`(#18578, [2])、`-1`(#18579, [3])。
- **改法/坑**：单位是**秒**，语义是「已过多久的上界（不含）」——不是倒计时剩余，所以值越小对应越早的窗口、倍率越大。若重排列表，先命中的优先（`-1` 放最前会永远 ×1）。保留末尾 `-1` 哨兵会更直观：代码对 `-1` 有单独 `cmp edx,-1` 分支，命中仍取它自己的倍率。改完用 `ndf` 回读；函数内未观察到范围/溢出校验。

### 2.2 `GracePeriodMultiplicator` — Int32，prop_id 392

- **字面**：MultiplicateurTempsGrace（「宽限时间乘数」）。
- **运行时的含义（静态推断）**：选中的步被使用时的**倍率**；启动后的倒计时秒数
  `= GracePeriodForTimer × GracePeriodMultiplicator`。默认 20 × [6,4,2,1] = **120/80/40/20 秒**。
- **典型值**：`6`(#18576) → `4`(#18577) → `2`(#18578) → `1`(#18579)，与 `TimeMaxInSecond` 一一配对，4/4 填充。
- **改法/坑**：Int32 原地改即可（例：6→3 会让 e<60 档由 120 秒变 60 秒，容易验证）。`0` 会得到 0 秒（推测立即到 0）；负数 / 超大值行为未知。不要把它当百分比、部署点数或本地化文本。

## 3. 4 个实例 / 分布

| StepList 下标 | id | TimeMaxInSecond | GracePeriodMultiplicator | 选中时倒计时 | 对应窗口（e=已过秒） |
|---:|---:|---:|---:|---:|---|
| 0 | **#18576** | 60 | 6 | **120 s**（2:00） | `e < 60` |
| 1 | **#18577** | 120 | 4 | **80 s**（1:20） | `60 ≤ e < 120` |
| 2 | **#18578** | 180 | 2 | **40 s**（0:40） | `120 ≤ e < 180` |
| 3 | **#18579** | -1 | 1 | **20 s**（0:20） | `e ≥ 180`（-1 哨兵） |
| — | — | 列表空 / 都不命中 | 1（代码兜底） | 20 s | — |

- 对象偏移（解压后 NDF body 的 `o.offset`）：1257268 / 1257300 / 1257332 / 1257364。
- 入边逐条：`#18573.StepList[0] → #18576`、`[1] → #18577`、`[2] → #18578`、`[3] → #18579`。
- 出边 0；对象本身没有名字/调试字段，只有这两个属性。

## 4. 它做什么：运行时机制（EXE 静态推断）

> 下面每一段都有 `data/orig/WarGame3.exe.orig` 的地址依据；方法/字段偏移由反汇编与注册函数核对。**没有在游戏里跑过**，所以整体标 `needs_test`。

### 4.1 描述符 → 阶段对象

- `TDeploiementGamePhaseDescriptor` 的 vtable 槽 10 = **0xC01380** `CreatePhase`：读 `[desc+0x14]` = `GamePhaseType`；`==1` 时分配 **0xC0** 字节并调用 **0xBCF710**（`TDeploiementGamePhase` 构造，参数是被创建它的描述符）；`==2` 时分配 0x18 字节并调 **0xBC18B0**；否则 nullptr。
- `0xBCF710` → `0xAA0240` 把描述符指针存入 `[phase+8]`（后面所有 `[esi+0x18]`、`[esi+0x28]` 都是从这里取）。
- `0xBCF710` 构造默认值：`[+0x90] = -1`、`[+0x96] = 0`、`word[+0x9C] = 0x101`（即 0x9C=1、0x9D=1）、`[+0x98] = 0` 等（`0xBCF780–0xBCF7B8`）。
- `#18573` 的 `GamePhaseType=1` 在 `TEugBInteger` 深档里对到 **DeploiementPhase**（#18572 的 2 = CommandPhase）。

### 4.2 选步长并设定倒计时 —— 0xBD2350

该函数由 0xBD271A、0xBD2923 两个 adjustor thunk 进入（二级接口的虚方法；确切触发时机未动态确认）。等价伪代码：

```text
if [phase+0x9d] == 0: return            # 默认 1
if [phase+0x96] != 0: goto refresh       # 默认 0；已经启动过就不重算
if [phase+0x90] > 0:  goto refresh       # 默认 -1；已有正数计时就不重算

desc = [phase+8]                         # TDeploiementGamePhaseDescriptor #18573
base = [desc+0x18]                       # GracePeriodForTimer = 20
e    = 0.2 * clockTick() - [phase+0x98]  # 0.2 在 VA 0x196B7A8；[phase+0x98] 由 Init 在 0xBD1033 写入
mult = 1
for step in StepList:                    # [desc+0x28] begin，[desc+0x2c] count；按列表顺序
    if float(step.TimeMaxInSecond) > e or step.TimeMaxInSecond == -1:   # [step+0xc]
        mult = step.GracePeriodMultiplicator                           # [step+0x10]
        break
# 没有命中 / 列表为空 → mult = 1
[phase+0x90] = base * mult               # 0xBD23DA imul eax, ebx；0xBD23DE 写入
[phase+0x96] = 1                         # 0xBD245E
refresh HUD: 0x982340(ui, float([phase+0x90])), 0x982400(ui, 1)   # ui = 0xBB6930 返回的全局对象
```

对应的关键指令：

- `0xBD237A: mov esi,[edi+8]`；`0xBD2384: mov ebx,[esi+0x18]`；`0xBD2387: call 0xBB43E0`；`0xBD2392: fsub dword ptr [edi+0x98]`。
- `0xBD238C: mov eax,[esi+0x28]`；`0xBD238F: mov ecx,[esi+0x2c]`；`0xBD23B2: mov edx,[esi+0xc]`；`0xBD23BC: comiss xmm0,xmm1`；`0xBD23BF: ja 0xBD246B`；`0xBD23C5: cmp edx,-1`；`0xBD246B: mov eax,[esi+0x10]`。
- 无命中：`0xBD23D5: mov eax,1` → `0xBD23DA: imul eax,ebx` → `0xBD23DE: mov [edi+0x90],eax`。
- `0xBB43E0` → `jmp 0xAB2B80`：`movd xmm0,[ecx+0xD0]; cvtdq2ps; mulss [0x196B7A8]`，常量 **0.2**，即时间单位是秒。
- `[phase+0x98]` 是 `TDeploiementGamePhase::Init`（vtable 槽 2 @0xBD0FB0）在 `0xBD1033` 写入的 `0xBB43E0()` 快照。

### 4.3 倒计时与阶段结束 —— 0xBD2870

- `0xBD2870`：`eax=[phase+0x90]`；若为 0 → 以全局对象 ecx `call 0xAB8510(…, 2)`（阶段结束/推进事件，具体消息码未追）；否则 `dec eax` 写回，再从全局取 UI 对象（`0xBB6930`）调 `0x982340` / `0x982400` 刷新 HUD 秒数显示；`0xBD29C0`（数据区 file 0x15BAA50 里的回调指针）`mov ecx,[ecx+0x18]; jmp 0xBD2870` 是适配入口。
- **0xBD35C0** 是另一条路：直接把参数写进 `[phase+0x90]`（调用点 `0xC01D1B`），可能用于外部/联机同步——未追。
- **0xBD2930** 是 RTTI 明名的 `TDeploiementGamePhase::OnEndPhaseTimer` 回调：只把 `[phase+0x95]=1`，**不参与**步长/宽限计算。

### 4.4 默认参数导出的 4 档

| 按下 launch 时 e（阶段已过） | 命中的步 | 倍率 | 倒计时 |
|---:|---|---:|---:|
| `0 ≤ e < 60 s` | #18576 | 6 | **120 s = 2:00** |
| `60 ≤ e < 120 s` | #18577 | 4 | **80 s = 1:20** |
| `120 ≤ e < 180 s` | #18578 | 2 | **40 s = 0:40** |
| `e ≥ 180 s` | #18579（-1） | 1 | **20 s = 0:20** |

**怎么理解**：玩家按 launch 后，系统给还在部署的人一段「宽限」倒计时；**越早按 launch，给别人的宽限越长**（最多 2 分钟），部署阶段已经拖得越久，宽限越短（3 分钟后只剩 20 秒）。这就是字段名 Grace（宽限）、TempsMaxEnSecondes（上界秒数）、TempsGracePourTimerEnSecond（计时器宽限秒数）的含义。

### 4.5 社区旁证（最直接的一致点）

- Wargame: **AirLand Battle** 官方手册（同引擎前作）：*“When a player presses the ‘launch battle’ button, a 2-minute timer starts. At the end of these 2 minutes, or if each player has pressed ‘launch battle’, the deployment phase ends.”* → **2 分钟 = 120 秒 = 20 × 6**，正好是 e<60 档。来源：<http://cdn.focus-home.com/Manual/WALB/WALB_Manual_English.pdf>。
- Cheatbook 的 Red Dragon 提示：*“Deployment ends once all players launch or when the two-minute countdown triggered by a launch expires.”* → <https://www.cheatbook.de/files/wargamereddragon.htm>。
- 旧作 Steam 讨论也说部署阶段不按开始就无限长，有人按开始才起倒计时（<https://steamcommunity.com/app/58610/discussions/0/864959336484067489/>）。这三点与静态分析的「launch → 20×倍率 秒倒计时」完全吻合。

## 5. 引用图、祖先与可达性

```text
TGamePhaseManagerDescriptor #18571   (top=True, 入边 0; InitPhaseType=2)
└─ GamePhaseDescriptorList[1]
   └─ TDeploiementGamePhaseDescriptor #18573   (top=True, 入边 1; GamePhaseType=1=DeploiementPhase)
      ├─ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575 (top; 19 字段)
      ├─ GracePeriodForTimer = 20
      └─ StepList = [#18576, #18577, #18578, #18579]
                   ├─[0] TGracePeriodStepForDeploiementTimer #18576 {TimeMaxInSecond=60,  GracePeriodMultiplicator=6}
                   ├─[1] TGracePeriodStepForDeploiementTimer #18577 {TimeMaxInSecond=120, GracePeriodMultiplicator=4}
                   ├─[2] TGracePeriodStepForDeploiementTimer #18578 {TimeMaxInSecond=180, GracePeriodMultiplicator=2}
                   └─[3] TGracePeriodStepForDeploiementTimer #18579 {TimeMaxInSecond=-1,  GracePeriodMultiplicator=1}
```

- **入边 4 条 / 出边 0**：全库递归扫 `ObjectReference / List / MapList / Map`，只有 #18573.StepList 指向它们；每个 step 入度 1，彼此不共享。
- **祖先并集 6 个对象**（含 4 目标）：#18576–#18579、#18573、#18571。反向再往上就没有了；0 入边根是 **#18571**。
- **没有其它类/字段引用本类**：`StepList` 与 `GracePeriodForTimer` 只有 `TDeploiementGamePhaseDescriptor` 用；`TimeMaxInSecond` / `GracePeriodMultiplicator` 只有本类用。`TWargameGamePhaseDescriptor` #18572（GamePhaseType=2）没有 StepList。
- **可达性**：`TGamePhaseManagerDescriptor #18571` 前向闭包 **61** 个对象（含本类 4 个）；#18573 闭包 **53** 个。T-34 `Unit_T34_85M #19914` 的 **295** 对象闭包 0 命中；所有单位链都不经过它。
- `top=True` 不等于未用：#18573 是 top 但被 #18571 引用；4 个 step 是 top=False。

## 6. 共享 / 克隆 / 怎么改

- **不共享**：#18576–#18579 每个入度 1，只属于 #18573.StepList 的一个槽；改一个只影响对应的那一档。**但** #18573 本身是库中**唯一**的部署阶段描述符（被 #18571 引用），所以改它或改任一步都是全局的，所有走这个部署阶段的模式都受影响（是否含单机/联机未实测）。
- **定位**：`python core\ndf_explore.py class-objs TGracePeriodStepForDeploiementTimer` → 4 个 id；按名字 `object` 找不到（无 ClassNameForDebug）。
- **改两个 Int32**：`core/ndf_edit.py` 的 `NdfEditor.set_scalar(obj, 'TimeMaxInSecond'|'GracePeriodMultiplicator', int)` 可原地写（4 字节，同宽）。`#18573.GracePeriodForTimer` 同理。建议先备份 `data/ndf/everything.ndfbin` 再写副本。
- **增删/重排 StepList**：`StepList` 是 `List`（ObjectReference 列表）；仓库里 `NdfEditor` 只有 scalar helper，**没有 list 改写 helper**。要换元素/重排/新增，需走 `core/ndf_build.py` 或自写等长列表 patch。克隆 step 可用 `ndf_build.clone_object`；生成新 id 后要重建/改写 #18573 的 StepList。
- **不要**把它当模块挂到单位上（无 `ControllerName`/`Selection`；`/unit` 连不到它）。也不在 `data/editor/project.json` 里（0 命中）。

## 7. 典型样本（唯一一份部署阶段）

```text
#18573 (TDeploiementGamePhaseDescriptor)
  ZoneManagerDescriptor      -> TDeploiementZoneManagerDescriptor #18575
  GamePhaseType              Int32   1             (= DeploiementPhase)
  GracePeriodForTimer        Int32   20
  StepList                   List    [-> #18576, -> #18577, -> #18578, -> #18579]
```

- 4 步：`#18576 (60, 6)`、`#18577 (120, 4)`、`#18578 (180, 2)`、`#18579 (-1, 1)`。
- 参照：同管理器 #18571 的 list[0] 是 `TWargameGamePhaseDescriptor #18572`（GamePhaseType=2，只有 ZoneManagerDescriptor/GamePhaseType，无宽限字段）。`#18575` 是部署区管理器（19 字段），与本类无关（同级的视觉/反馈子树，详见 TGfxDescriptorRuseChrono / TGfxDescriptorPath 深档）。

## 8. 坑

1. **`GracePeriodForTimer` 的编辑器标签是错的**：EXE 字符串表把它标成 `PourcentPointUniteADepenserPourDegriserBouton`（「花多少百分比单位点数才解锁按钮」），全 EXE 只出现 1 次。字段名、`StepList` 的标签 `TempsGracePourTimerEnSecond`（秒）、以及 `0xBD2350` 的 `imul` 都说明它是**秒基准**（20 × 倍率）。不要按百分比改。
2. **TimeMaxInSecond 比的是「已经过了多久」而不是「还剩多久」**，而且是**严格大于**：`e < TimeMax` 才进这一档，恰好 60 s 时第一档已经不命中。按剩余时间理解会把整张表反过来。
3. **列表顺序先到先得**：代码按 StepList 顺序找第一个满足者；`-1` 放到最前就会永远 ×1。不要只按数值大小推理；重排前先验证（TGRACE-06）。
4. **-1 是特例哨兵**（单独 `cmp edx,-1`），命中时取它自己的倍率；不是简单「兜底 1」。若删掉 -1 且 e≥180，会走无命中 fallback ×1；想改后期宽限就改 -1 这步的倍率。
5. **4 个 step 不共享，但父描述符唯一**。改 #18573 等于改全部部署阶段；如需多套并存，clone step + 重建 StepList。
6. **没有名字**：无 `ClassNameForDebug`、无 `_ShortDatabaseName`；`ndf_explore object` 按名字找不到，用 id 或 class-objs。
7. **别混淆**：`TModernWarfareTacticalGameRulesHelper.EconomyTimeOfGraceInMinutes`（经济宽限）；`TCommandManagerModuleDescriptor.DeploymentDuration`（0.2 s，部署动作时长）；服务器选项 `DeploiementTimeMax`（EXE 串 0x15BCB6C；wargame_server 部署时限 10–60 s）——三者与本表无 NDF 引用边。
8. `top=True` 不等于根/未用；#18573 是 top 但被 #18571 引用。`#18571` 与 `#18573` 都是 top。
9. 修改 List 必须重写（无现成 helper）；改 4 个步长值用 scalar 可以。所有测试都还没跑。
10. 只读静态分析没有追踪 `0xBD35C0`（另一个直接写 [phase+0x90] 的 setter，调用点 `0xC01D1B`）的用途；联机时倒计时可能是由外部写入的，步长公式是否只在主机一侧执行未知。

## 9. 未知项

- `0xBD2350` 的确切触发点：只追到 thunk `0xBD271A` / `0xBD2923`；是否由「第一个玩家按 launch」事件触发、还是每 tick 轮询，未动态确认。
- `0xBD35C0`（调用点 `0xC01D1B`）写 `[phase+0x90]` 的用途：是否联机服务器下发/同步倒计时；若两边都算，谁覆盖谁。
- `e` 的零点是否恰好是部署阶段开始（Init 0xBD1033 的调用时机 = 阶段开始时/加载时？）；0.2 s/tick 的换算已经确认。
- StepList 读取前是否另有排序（代码里没看到；按列表顺序取值）。TGRACE-06 可证。
- `GracePeriodForTimer` 的错标标签来源（疑似历史复制粘贴）；是否旧版本有百分比语义。
- `TimeMaxInSecond` 0 或其它负数的行为（-1 以外不命中；0 时 e≥0 不命中、e<0 未知）；是否有合法域校验。
- 倍率 0/负/INT32_MAX：`imul` 溢出行为、是否有护栏。
- `DeploiementTimeMax`（服务器/大厅选项，10–60 s）与 #18573 宽限倒计时谁覆盖谁；单机 skirmish 是否也按 launch 走本表（社区说的是 multiplayer / 前作；red dragon 是否一样未测）。
- HUD 刷新频率、1 tick 对应现实多久、到 0 后切阶段的延迟；所有实验（TGRACE-01..06）都还没跑。

## 10. 实验规格（全部 `not_run`）

| id | 操作 | 判读（按静态推断） |
|---|---|---|
| **TGRACE-01** 基线 | 不改 NDF，开本地 skirmish，在 e<60 / 60–120 / 120–180 / >180 s 按 launch，记录倒计时初值/持续 | 应约 120 / 80 / 40 / 20 s；始终 120 → 公式错 |
| **TGRACE-02** 改一个乘数 | `#18576.GracePeriodMultiplicator` 6→3，在 e<60 s 按 launch | 该档 120→60 s，其它档不变；再试 4→2（80→40 s） |
| **TGRACE-03** 改时间窗 | TimeMax 改 10/20/30/-1（倍率 6/4/2/1），在 e=5/15/25/35 s 按 launch | 120/80/40/20 s；恰在 e=10 s 按应落 80 s 档 → 证明严格 `>` |
| **TGRACE-04** 基准秒数 | `#18573.GracePeriodForTimer` 20→40 | 四档 240/160/80/40 s → 是秒基准、不是百分比 |
| **TGRACE-05** 哨兵/兜底 | A: `#18579.TimeMaxInSecond` -1→-2，e=200 s；B: `#18579` 倍率 1→7（保留 -1）；C: -1→9999 且倍率 7 | A: fallback ×1 → 20 s；B: 140 s；C: e=200 命中 7 → 140 s |
| **TGRACE-06** 顺序依赖 | 重排 StepList 为 [#18576, #18579, #18577, #18578]，e≈30 s 按 launch | 20 s（先命中 -1）→ 按顺序；120 s → 会排序 |

> 未启动游戏、未改 NDF；全部为交给 lead 的统一测试通道的实验规格。

## 11. 证据与来源

### 11.1 可复算（只读 `data/ndf/everything.ndfbin`）

- 类 `TGracePeriodStepForDeploiementTimer`，class_id **67**；对象 **#18576–#18579**；2 个属性、4/4 填充；4 个对象 `top=False`、无名字字段。
- 全库入边 **4**（#18573.StepList[0..3]）、出边 **0**、每个入度 1；字段名全库唯一（StepList/GracePeriodForTimer → #18573；TimeMaxInSecond/GracePeriodMultiplicator → 本类）。
- 祖先并集 6 个；0 入边根 #18571；#18571 闭包 61、#18573 闭包 53；T-34 #19914 闭包 295、命中 0。
- 复算脚本（`%TEMP%` 只读，不在仓库）：`core/ndf_explore.py` 的 `Model` + 递归 ref 遍历；`data/reports/schema_reference.json` 条目；`docs/UNIT_SCHEMA.md:438,516`。

### 11.2 EXE 静态证据（只读，`data/orig/WarGame3.exe.orig`，30,103,040 B）

| 项 | 地址 |
|---|---|
| 类名 RTTI / COL / vtable | `.?AVTGracePeriodStepForDeploiementTimer@IA@Eugen@@` VA **0x1ED81A8**；COL **0x1BB8D28**；vtable **0x19BB44C**（10 槽）；析构槽 **0xBCFD40**（删除路径释放 0x14 字节） |
| 字段偏移 | `TimeMaxInSecond` +0xC；`GracePeriodMultiplicator` +0x10 |
| 字段注册函数 | **0xBD2DA0**（名称 0x19BB510 / 0x19BB520；标签 0x19BB53C / 0x19BB550） |
| 父描述符注册 | **0xBD2B60**：GracePeriodForTimer 名 0x19BB58C、标签 0x19BB5A0（错标 `PourcentPointUniteADepenserPourDegriserBouton`）；StepList 名 0x19BB5D0、标签 0x19BB5DC（`TempsGracePourTimerEnSecond`） |
| 描述符析构槽 / 工厂 | **0xBCFC00**（删除路径释放 0x30 字节）；CreatePhase **0xC01380**（GamePhaseType 1→0xBCF710 / 2→0xBC18B0） |
| 宽限设定 | **0xBD2350**（入口 thunk 0xBD271A / 0xBD2923） |
| 倒计时 / 结束 | **0xBD2870**（0xBD29C0 适配 jmp）；0xBD2930 = OnEndPhaseTimer；0xBD35C0 外部 setter |
| 时间基 | **0xBB43E0** → 0xAB2B80：`0.2 × [ecx+0xD0]`（常量 0.2 @ VA 0x196B7A8）；`[phase+0x98]` 在 0xBD1033 写入 |
| 运行期类 | `TDeploiementGamePhase` 名 0x1ED813C、COL 0x1BB8BD0、vtable 0x19BB3A0（33 槽）、size 0xC0、ctor 0xBCF710 |

完整 RTTI 名见 `archive/shelved/reverse_engineering/re_rtti.txt:8095–8109`。

### 11.3 来源 / 查过无果

- `docs/modules/DEEP_PLAN.md` §2；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.3（0x02=Int32、List/ObjectReference）。
- `data/reports/schema_reference.json` → 本类条目（objects=4；两字段 used 4/total 4/fill 1.0）。
- 既有深档：`docs/modules/deep/TGfxDescriptorRuseChrono.md:155,173`、`docs/modules/deep/TGfxDescriptorPath.md:195`（#18573 的 StepList 4 步上下文）；`docs/modules/deep/TEugBInteger.md:63,110–113,146–150`（GamePhaseType 1=DeploiementPhase、2=CommandPhase）。
- Wargame: AirLand Battle 官方手册（Focus Home）：<http://cdn.focus-home.com/Manual/WALB/WALB_Manual_English.pdf>。
- Cheatbook: Wargame: Red Dragon Hints & Tips：<https://www.cheatbook.de/files/wargamereddragon.htm>。
- **查过无果**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md` 没有 `GracePeriod` / `DeploiementTimer` / `DeploymentTimer` 命中；`archive/research/rd_mod-src/development/docs` 只在 `combat_map_creation.md` 提到一般 Deployment；网络搜索 `"TGracePeriodStepForDeploiementTimer"`、`"GracePeriodMultiplicator"` 无直接社区页面。旧浅层 `docs/modules/03-visual.md`、`05-identity-logic.md`、`00-overview.md` 用 `GracePeriod` / `DeploiementTimer` / `DeploymentTimer` / `StepList` 检索均 0 命中（没有本类专节）；本档的机制来自 EXE 静态分析 + 既有深档里 #18573 的上下文。
