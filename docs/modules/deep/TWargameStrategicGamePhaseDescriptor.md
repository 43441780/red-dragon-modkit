# TWargameStrategicGamePhaseDescriptor · 战争游戏·战略游戏阶段（Army General 战役动态）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-stratgamephase` · 状态 **needs_test** · 置信度 **推测**
> （数据事实是只读全量重算的确定值；运行期语义来自 `data/orig/WarGame3.exe.orig` 的静态反汇编，**未启动游戏、未改 NDF**。）
>
> 机器可读版：[TWargameStrategicGamePhaseDescriptor.json](../../../data/modules/deep/TWargameStrategicGamePhaseDescriptor.json)

## 0. 一句话

**Wargame 动态战役（社区常称 Army General；内部名 CampDyn）战略层的 3 个阶段描述符**，只挂在唯一的管理器 `TGamePhaseManagerDescriptor #18628` 下，形成 **初始化(5) → 发令(3，计时暂停) → 推演(4，48 帧 / 86400 秒) → 回到发令(3)** 的循环；EXE 的 `CreatePhase 0xC01540` 按 `GamePhaseType` 给每个阶段 new 出对应的 `TCampDyn*GamePhase` 运行期类。全库无任何单位/模块可达。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TWargameStrategicGamePhaseDescriptor` / **79** |
| 实例 | **3**：`#18629`、`#18630`、`#18631`（全部 top=True，无 `ClassNameForDebug`） |
| 声明属性 | **5**（id 431–435）：`GamePhaseType`(Int32)、`GameTimeDurationInFrames`(Int32)、`NextPhase`(ObjectReference→本类)、`IsTimerPaused`(Bool)、`RealTimeDurationInSeconds`(UInt32) |
| 填充 | `GamePhaseType` 3/3、`NextPhase` 3/3、`GameTimeDurationInFrames` **2/3**、`IsTimerPaused` **1/3**、`RealTimeDurationInSeconds` **1/3**（合计 10/15 格） |
| 值域 | GamePhaseType {5,3,4}；frames {1,48}；IsTimerPaused {True}；seconds {86400}；NextPhase {→#18630, →#18631} |
| 入边 | **6 条**：manager list 3 条 + NextPhase 3 条；入度 #18629=1、#18630=3、#18631=2 |
| 出边 | **3 条**（3 个 NextPhase，全是同类） |
| 管理器 | **#18628** `TGamePhaseManagerDescriptor`：`GamePhaseDescriptorList=[#18629,#18630,#18631]`、`InitPhaseType=5`（top，0 入边） |
| 祖先并集（含 3 目标） | 4 个对象：`#18628`–`#18631`；**唯一 0 入边根 #18628** |
| 前向闭包 | #18628=4、#18629=3、#18630=2、#18631=2 |
| 可达性 | `Unit_T34_85M #19914` 的 295 对象闭包 **0 命中**；`data/editor/project.json` 0 命中；`deep_clone.CLONE_CLASSES` 不含 |
| EXPR 导出名 | #18628 `$/GFX/Everything/campDynGamePhaseManagerDescriptor`；#18630 `…/campDynEnvoiOrdreGamePhaseDescriptor`；#18631 `…/campDynRealisationGamePhaseDescriptor`；**#18629 无导出名** |
| 全库合计 | 126,019 对象 / 375 类 / 1,996 属性 |

> 与经典战斗管理器 `#18571`（EXPR 名 `$/GFX/Everything/gamePhaseManagerDescriptor`，InitPhaseType=2，`[#18572,#18573]`，前向闭包 61）完全平行：那是部署+指挥（战斗），这是战役动态（战略）。

## 2. 声明属性逐项（5 个，全覆盖）

### 2.1 `GamePhaseType` — Int32，prop_id 431，填充 3/3

- **字面**：阶段类型 = `TGamePhase::Type` 枚举值（EXE RTTI 有 `TPropertyTraits<W4Type@TGamePhase@IA@Eugen@@>`）。
- **EXE 枚举名表**（VA `0x1D95668`，逐对 (串, 值)）：

  | 值 | 枚举名 | 对应 NDF |
  |---:|---|---|
  | 0 | `NotInitialized` | — |
  | 1 | `WargameDeploiementPhase` | #18573 `TDeploiementGamePhaseDescriptor` |
  | 2 | `WargameCommandPhase` | #18572 `TWargameGamePhaseDescriptor` / #18571.InitPhaseType |
  | **3** | `ModernWarfareCampDynEnvoiOrdrePhase` | **#18630** |
  | **4** | `ModernWarfareCampDynRealisationPhase` | **#18631** |
  | **5** | `ModernWarfareCampDynInitPhase` | **#18629** / #18628.InitPhaseType |

  同值的 `TEugBInteger` 导出：`CampDynEnvoiOrdrePhase=3` (#123130)、`CampDynRealisationPhase=4` (#123131)、`CampDynInitPhase=5` (#123132)。
- **运行期消费**：`CreatePhase 0xC01540` 读描述符 `+0x14` 的 `GamePhaseType`：**3 → `TCampDynEnvoiOrdreGamePhase`（0xC39440）**、**4 → `TCampDynRealisationGamePhase`（0xC39480）**、**5 → `TCampDynInitGamePhase`（0xC39460）**，其余返回 `nullptr`。
- **典型值**：#18629=5（Init）、#18630=3（EnvoiOrdre）、#18631=4（Realisation）。
- **改法/坑**：本类只认 3/4/5；填 0/1/2/6 等不是「换阶段名」，而是生不出运行期类（静态推断会加载/切换失败）。改它 = 换运行期类（把 4 改 3 会让推演阶段实际跑发令阶段的类）。还要和 `#18628.InitPhaseType=5` 保持一致。

### 2.2 `NextPhase` — ObjectReference，prop_id 433，填充 3/3

- **字面**：下一阶段描述符；目标类全是 `TWargameStrategicGamePhaseDescriptor`（class_id 79），NDF 侧 8 字节（目标 id + class_id）。
- **值**：`#18629 → #18630`、`#18630 → #18631`、`#18631 → #18630`。**三个全填、无 null**；**闭环** `Init → EnvoiOrdre → Realisation → EnvoiOrdre → …`，且 **没有回 #18629 的边**（Init 只跑一次）。
- **改法/坑**：要改目标先保证它在本类、且在 `#18628.GamePhaseDescriptorList` 里。克隆新阶段后要同时修 list、修 NextPhase、必要时修 InitPhaseType。`NdfEditor` 只包 scalar，改引用/列表需 `ndf_build` 或自写 patch。#18630 入度 3：manager list[1] + #18629.NextPhase + #18631.NextPhase（循环的汇合点）。

### 2.3 `GameTimeDurationInFrames` — Int32，prop_id 432，填充 2/3

- **字面**：阶段持续的「帧 / tick」数（**不是秒**）。#18629=`1`（Init 只跑 1 帧）、#18631=`48`（Realisation 48 帧）；#18630 缺省（ctor 默认 0，它 IsTimerPaused=True 不靠计时结束）。
- **运行期（静态）**：TStrategicGamePhaseDescriptor vtable 槽 7 的 `0xAA5D60` 把 `RealTimeDurationInSeconds ÷ 本值`（无符号 `div`），商存描述符 `+0x24`、余数存 `+0x28`；仅当本值 `> 0`（`jle` 跳过）才做。计时判定 `0xAA6B10` 把全局计数 `[0x202e924]+0x1C` 与本值比较：**未暂停且计数 ≥ 本值 → true**。
- **改法/坑**：0/负数会让 `0xAA5D60` 跳过除法，并让 `0xAA6B10` 的 `count >= 0` 立刻为真；给需要计时的阶段别设 0/负数。`48→24` 而秒数仍 86400 ⇒ 每帧 3600 s；想维持 30 min/帧就同时把秒数减半。无范围校验证据。

### 2.4 `IsTimerPaused` — Bool，prop_id 434，填充 1/3

- **值**：**只有 #18630 = True**；#18629 / #18631 缺省（构造把 `+0x18` 字节置 0 → False）。
- **运行期（静态）**：`0xAA6B10` 一上来就 `cmp byte ptr [desc+0x18], 0`，非 0 **直接返回 false**（阶段不会因计时到而结束）；否则才走帧数比较。唯一为 True 的正是 EnvoiOrdre（发令）阶段，其 frames 也缺省 → 该阶段应靠外部事件/玩家结束回合等推进（未动态确认）。
- **改法/坑**：`#18630 True→False`：会走计时判定，但它的 frames 缺省 0 ⇒ 未暂停时 `count>=0` 立即真，可能直接跳过发令阶段。`#18631` 若设为 True：计时阶段永不结束、循环冻结。两者都会改整局节奏，必须副本 + 实测。

### 2.5 `RealTimeDurationInSeconds` — UInt32，prop_id 435，填充 1/3

- **值**：**只有 #18631 = 86400**（= 24 h）；其余缺省 0。TEugBInteger 同值导出 `#123126 RealisationPhaseSimulatedTimeDurationInSeconds = 86400`。
- **运算**：`0xAA5D60` 做 `86400 / 48 = 1800` s/帧、**余数 0**（30 分钟一个时间步）。`#18629` 的 frames=1、seconds=0 → 0/1=0、余 0。`#18630` frames=0 → 跳过除法。
- **命名坑**：字段名写 `RealTime`，同值导出名却写 `Simulated`。它更像是**战役推演时钟的总秒数（一天）**，不要当现实挂钟时间；静态只能确认「被 0xAA5D60 当被除数」。
- **改法/坑**：UInt32；与 `GameTimeDurationInFrames` 成对改。不整除时余数写 `+0x28`（余数用途未逆向）。例：`86400→43200` 且 `48→24` 仍 1800 s/帧；只把 48→24 则每帧 3600 s。

## 3. 3 个实例 / 分布

| 角色 | id | GamePhaseType | GameTimeDurationInFrames | IsTimerPaused | RealTimeDurationInSeconds | NextPhase | 入度 | 备注 |
|---|---:|---:|---:|---|---:|---:|---:|---|
| Init 初始化 | **#18629** | **5** | 1 | 缺省(F) | 缺省(0) | → **#18630** | 1 | 1 帧、无秒数；无 EXPR 名 |
| EnvoiOrdre 发令 | **#18630** | **3** | 缺省(0) | **True** | 缺省(0) | → **#18631** | 3 | 计时暂停；循环汇合点；EXPR 名有 |
| Realisation 推演 | **#18631** | **4** | **48** | 缺省(F) | **86400** | → **#18630** | 2 | 86400/48=1800 s/帧；EXPR 名有 |

- 对象偏移（解压后 NDF body 的 `o.offset`）：1261449 / 1261501 / 1261550。
- 无两个对象字段全同；三个都是 `top=True`。
- `NextPhase` 环：`#18629 → #18630 → #18631 → #18630 → #18631 → …`（初始化只一次）；`#18628.InitPhaseType=5` 指向 #18629。

```text
TGamePhaseManagerDescriptor #18628  ($/GFX/Everything/campDynGamePhaseManagerDescriptor, top=True, 0 入边, InitPhaseType=5)
├─ GamePhaseDescriptorList[0] → TWargameStrategicGamePhaseDescriptor #18629  {GamePhaseType=5, GameTimeDurationInFrames=1,  NextPhase→#18630}   (无 EXPR 名)
├─ GamePhaseDescriptorList[1] → ... #18630  {GamePhaseType=3, IsTimerPaused=True,                NextPhase→#18631}  (campDynEnvoiOrdreGamePhaseDescriptor)
└─ GamePhaseDescriptorList[2] → ... #18631  {GamePhaseType=4, RealTimeDurationInSeconds=86400, GameTimeDurationInFrames=48, NextPhase→#18630}
                                                                                     (campDynRealisationGamePhaseDescriptor)

NextPhase 环： #18629 ─→ #18630 ─→ #18631 ─→ #18630 ─→ …
                  Init(5)      EnvoiOrdre(3)   Realisation(4)
```

## 4. 它做什么：运行时机制（EXE 静态推断）

> 以下每段都给出 `data/orig/WarGame3.exe.orig` 的地址依据。**没有在游戏里跑过**，故整体 `needs_test` / 推测。

### 4.1 描述符 → 运行期阶段（CreatePhase `0xC01540`）

`TWargameStrategicGamePhaseDescriptor` 的 vtable = `0x19BCDD4`（11 槽），槽 10（`+0x28`）= `0xC01540`：

| `GamePhaseType` | alloc | ctor | 运行期类 | vtable |
|---:|---:|---:|---|---|
| **3** | 0x18 B | `0xC39440`（push 3） | `TCampDynEnvoiOrdreGamePhase` | `0x19C0610` |
| **4** | 0x18 B | `0xC39480`（push 4） | `TCampDynRealisationGamePhase` | `0x19C0738` |
| **5** | 0x18 B | `0xC39460`（push 5） | `TCampDynInitGamePhase` | `0x19C06A4` |
| 其它 | — | — | `nullptr` | — |

三个 ctor 都走 `0xAA0390`（基类运行期构造）：把**描述符指针存进 `[phase+8]`**；还会根据描述符 `+0xC`（MenuDescriptor）/`+0x10`（ZoneManagerDescriptor）建辅助对象——本类这两个槽为 0（NDF 无这两个属性）。描述符基类构造 `0xAA0E20` 把 +0x18 字节、+0x1C、+0x20、+0x24、+0x28、+0x2C 全清 0。

### 4.2 时长单位换算 —— `0xAA5D60`（TStrategicGamePhaseDescriptor vtable 槽 7）

```text
; 描述符 vtable 槽 7（TStrategicGamePhaseDescriptor 0x19A90D0、TWargameStrategic 0x19BCDF0 都是它）
push [esp+8]; call 0x55D190       ; 基类同名虚方法
ecx = [esi+0x20]                  ; GameTimeDurationInFrames
eax = [esi+0x1C]                  ; RealTimeDurationInSeconds
test ecx,ecx; jle skip            ; <=0 → 除法跳过
xor edx,edx; div ecx              ; 无符号 32 位除
[esi+0x24] = eax                  ; 商（每帧秒数）→ 未注册的缓存槽
[esi+0x28] = edx                  ; 余数 → 未注册的缓存槽
```

→ `#18631`：`86400 / 48 = 1800`、余 0（30 分钟/帧）；`#18629`：`0 / 1 = 0`、余 0。**商/余数后面被谁读没追到**（见未知项）。这两个缓存槽不在 NDF schema 里（+0x24/+0x28 未注册）。

### 4.3 「计时到了」判定 —— `0xAA6B10`（Init/Envoi 的 vtable 槽 33）

`0xAA6B10` 同时出现在 `TCampDynInitGamePhase`（0x19C0728）与 `TCampDynEnvoiOrdreGamePhase`（0x19C0694）的 vtable 槽 33：

```text
ecx = [this+8]                    ; 描述符
if (byte [ecx+0x18] != 0) return false    ; IsTimerPaused → 永不“到”
eax = [0x202E924]; eax = [eax+0x1C]       ; 全局计数（身份未定）
if (eax < [ecx+0x20]) return false        ; < GameTimeDurationInFrames
return true
```

- **EnvoiOrdre**：IsTimerPaused=True → 永远 false → 只能靠外部事件结束。
- **Init**：frames=1 → 计数 ≥1 即 true（若该函数就是它用的结束判据）。
- **Realisation 不走它**：`TCampDynRealisationGamePhase` 的槽 33/34 换成了 **`0xC423F0` / `0xC43E20`**（槽 35 仍 0x4D7EA0）。`0xC423F0` 构造含 `1,4,2,3` 的数组、调 `0xA89060`（ecx=[0x2036500]）后返回 `!al`；`0xC43E20` 调 `0xA893E0`。静态上它们不像计时器，更像另一套推演/结算结束判据 → **不能把 0xAA6B10 的阈值结论直接套到 Realisation 的结束时机**。

### 4.4 起始阶段 / 循环

- `#18628.InitPhaseType = 5`，与 #18629.GamePhaseType=5 相同 → 起始应是 Init（语义上由管理器按 `InitPhaseType` 从 list 里挑；挑法未反编译）。
- 循环 = `#18629 → #18630 → #18631 → #18630 → …`。Init 只进一次；之后 Envoi↔Realisation 往复。若战役结束是另一层逻辑（未追）。
- `#18629.NextPhase` 指 #18630；`#18630` 自身没有回指 Init 的边（入度 3 中两条来自 NextPhase）。

### 4.5 与 TEugBInteger 导出常量的同值对应（仅数值，无字段边）

| 导出常量 | 值 | 同值目标 | 强度 |
|---|---:|---|---|
| `CampDynEnvoiOrdrePhase` (#123130) | 3 | #18630.GamePhaseType | 强 |
| `CampDynRealisationPhase` (#123131) | 4 | #18631.GamePhaseType | 强 |
| `CampDynInitPhase` (#123132) | 5 | #18629.GamePhaseType；#18628.InitPhaseType | 强 |
| `RealisationPhaseTickCount` (#123125) | 48 | #18631.GameTimeDurationInFrames | 强 |
| `RealisationPhaseSimulatedTimeDurationInSeconds` (#123126) | 86400 | #18631.RealTimeDurationInSeconds | 中-强（Simulated vs RealTime 命名不一致） |

这 5 个 TEugB 常量本身 0 入边；是否被引擎按值/按名读取未知（见 `TEugBInteger` 档的 EBI-T4）。

### 4.6 社区旁证（只证「Army General 是回合制/以天计」，不证字段）

- 游侠网《战争游戏:红龙 中国战役三回合通关图文攻略》整篇按 **「第0天」「第1天」…** 讲，每回合有行动点，结束回合后推进（[链接](https://gl.ali213.net/html/2014-6/42801.html)）。
- namu.wiki 的 Wargame: Red Dragon/Campaign 战役页写目标 *"within 16 days"*，并提到 *"before turn 7"*，天数与回合数同步用。
- 与 `86400 s = 1 天 / 回合`、`48 帧 / 回合`（30 min 一步）数值吻合；但社区没有这些内部字段的文档。
- **命名说明**：「Army General」是玩家社区对同一动态战役系统的通称（WARNO 讨论称其与 Steel Division 2、Wargame Red Dragon 同系统），本作 EXE 里只搜到 `Campaign`、没有 `Army General` 字符串；本档沿用仓库既有叫法，内部名以 `CampDyn` 为准。

## 5. 引用图、祖先与可达性

- **入边 6 条**：`#18628.GamePhaseDescriptorList[0..2]`（各 1）+ `NextPhase`（3）。全库递归扫描确认**没有其它类/字段引用**本类。
- **入度**：#18629=1、#18630=3、#18631=2；**出边** 3（全是同类 NextPhase）。
- **祖先并集 4 个对象**：#18628–#18631。0 入边根只有 **#18628**（top=True）。
- **EXPR 导出**：#18628 `$/GFX/Everything/campDynGamePhaseManagerDescriptor`；#18630 `…EnvoiOrdreGamePhaseDescriptor`；#18631 `…RealisationGamePhaseDescriptor`；#18629 **没有**导出名。对照 #18571 `…/gamePhaseManagerDescriptor`。这两个管理器都 0 入边 → 大概率按 EXPR 名/注册表取，而非 NDF 边可达（未查引擎的取名代码）。
- **没有别的线**：与 `TWorldInterface #115030`、`TGracePeriodStepForDeploiementTimer #18576–#18579`、`TRuseChronoLabelDescriptor`、`ZoneManagerDescriptor` 等**均无 NDF 引用边**（全部祖先/后代就是 #18628–#18631 这 4 个对象）。TGracePeriod 只挂在 #18573（TDeploiementGamePhaseDescriptor）；本类是平行的 CampDyn 战略管理器支。运行期消费者线索：`TGamePhaseManager` RTTI 名 0x1EB0794、vtable 0x19A91EC，ctor 0xAA0C20 把描述符指针存 `[manager+4]`；同区有 `TCommonGamePhaseManagerLogicIATo3D`（RTTI 0x1FA59D8、vtable 0x1A1FD2C）。但没有把 #18628 接到它们的直接数据边（靠 EXPR 名/运行时选择，见未知项）。
- **T-34 与单位**：`Unit_T34_85M #19914` 的 295 对象闭包 0 命中；所有单位/模块链不可达。`data/editor/project.json` 0 命中；`core/deep_clone.CLONE_CLASSES` 不含；`/unit` 无入口。
- **与经典管理器对比**：#18571 前向闭包 61 个对象（2 个阶段 + 2 个 ZoneManager + 12 个 RuseChrono wrapper + 4 label 等）；#18628 闭包只有 4 个（本身+3 阶段）。本类的 3 个阶段没有 ZoneManager/Menu，结构极简。

## 6. 共享 / 克隆 / 怎么改

- **共享情况**：#18630 被 3 条边指（manager list + 两个 NextPhase），#18629 和 #18631 各被 1/2 条指 —— 这是**对象级共享**（同一个阶段描述符同时是列表项和跳转目标），不是重复副本。改任一对象都会影响该阶段的全部进入路径；库中只有这一套（1 个 manager、3 个阶段），没有第二份。
- **定位**：`python core\ndf_explore.py class-objs TWargameStrategicGamePhaseDescriptor` → 3 个 id。按名字找不到（无 `ClassNameForDebug`）。EXPR 名目前 `ndf_explore` 不解析（EXPR 需自写解析，见 §11）。
- **改标量**：`core/ndf_edit.py` 的 `NdfEditor.set_scalar(obj, name, value)` 支持 Int32/UInt32/Bool → 四个标量都能原地写。
  - 例：`#18631.GameTimeDurationInFrames` 48→24；`#18631.RealTimeDurationInSeconds` 86400→43200；`#18630.IsTimerPaused` True→False；`#18629.GamePhaseType` 5→3。
- **改引用/列表**：`NextPhase` 是 ObjectReference，`#18628.GamePhaseDescriptorList` 是 List。仓库的 `NdfEditor` 只做 scalar；需要 `core/ndf_build.py`（`clone_object`）或自写等长 patch。克隆阶段后必须：新 id → 填字段 → 改 `NextPhase` → 把新 id 加进 manager 的 list → 若要做起始就把 `InitPhaseType` 改成它的 GamePhaseType。**列表顺序**目前对应 [Init, Envoi, Realisation]；顺序是否有语义（除了 InitPhaseType 选起点）未知。
- **不要**：把它当模块挂到单位；不要给本类补 `MenuDescriptor`/`ZoneManagerDescriptor`（C++ 基类有，但 NDF 类未声明、值为 0）；不要用 type 1/2；不要直接改原 `everything.ndfbin`（先备份副本）。
- **测试通道**：`tests` 里 7 条规格全部 `not_run`（TWSP-01..07），等 lead 统一跑。

## 7. 典型样本（全库唯一一套战略阶段）

```text
#18628 TGamePhaseManagerDescriptor
  GamePhaseDescriptorList = [ -> #18629, -> #18630, -> #18631 ]
  InitPhaseType           = 5
#18629 TWargameStrategicGamePhaseDescriptor
  GamePhaseType            Int32   5
  GameTimeDurationInFrames Int32   1
  NextPhase                -> #18630
#18630 TWargameStrategicGamePhaseDescriptor
  GamePhaseType            Int32   3
  IsTimerPaused            Bool    True
  NextPhase                -> #18631
#18631 TWargameStrategicGamePhaseDescriptor
  GamePhaseType            Int32   4
  RealTimeDurationInSeconds UInt32 86400
  GameTimeDurationInFrames Int32   48
  NextPhase                -> #18630
```

## 8. 坑

1. **不在 `/unit`，也不在 editor project.json**：T-34 闭包 0 命中；没有 ControllerName；别把它当模块挂单位。
2. **本类只认 `GamePhaseType` 3/4/5**：1/2 是别的描述符类（#18573/#18572）的。写非法值 CreatePhase 会返 `nullptr`。改类型=换运行期类，不是改显示名。
3. **对象没有 debug 名**：#18630/#18631 只有 EXPR 导出名，**#18629 连 EXPR 名都没有**；按名字找不到时用 id 或 #18628 list。
4. **#18628 是 top + 0 入边根 ≠ 未用**：靠 EXPR 名 `campDynGamePhaseManagerDescriptor` 被取（#18571 同构，名为 `gamePhaseManagerDescriptor`）；这是平行两套管理器（经典战斗 vs CampDyn 战略），别混。
5. **`GameTimeDurationInFrames` 不是秒**：0/负数 → `0xAA5D60` 跳过除法、`0xAA6B10` 的 `count>=frames` 未暂停时立刻 true。
6. **86400 与 48 要配套**：86400/48=1800 s/帧（余 0）。只改其一等于改每帧步长；余数写 +0x28，用途未追。
7. **`RealTime` vs `Simulated` 名字冲突**：字段叫 RealTimeDurationInSeconds，同值 TEugB 导出叫 RealisationPhaseSimulatedTimeDurationInSeconds；不应据此当现实挂钟秒数。
8. **`IsTimerPaused=True` 与 frames=0 是配套的**：Envoi 靠外部事件结束；改成 False 会因 `count>=0` 立刻可结束（可能跳过发令阶段）。
9. **Realisation 的槽 33 被 0xC423F0 覆盖**（Init/Envoi 是 0xAA6B10）：推演阶段可能另有一套结束判据；别只凭 0xAA6B10 就断言「48 帧后一定切阶段」。
10. **C++ 基类字段 `MenuDescriptor` (+0xC) / `ZoneManagerDescriptor` (+0x10) 在 NDF 类里没有**（也没有值）；别硬加。`0xAA0390` 会尝试用它们，本类为 0。
11. **`NextPhase` 是引用不是数字**；改环要同时修 manager list / InitPhaseType，否则可能死链。
12. **top=True 只是 NDF 顶层标记**：#18630 入度 3；三个阶段都 top=True。
13. **全部未实测**：静态地址来自 `data/orig/WarGame3.exe.orig`（30,103,040 B）；不要当已测结论。7 个实验都 not_run。

## 9. 未知项

- `0xAA6B10` 的精确接口/方法名与调用点未追；只知道它读 `[phase+8]` 描述符、IsTimerPaused 与 frames，并对比全局计数。
- 全局 `[0x202e924]+0x1C` 是什么（帧/tick/回合步数？）、谁递增它。
- **Realisation 的槽 33/34**（0xC423F0 / 0xC43E20）到底查什么（0xC423F0 调 0xA89060，传含 1/4/2/3 的数组；0xC43E20 调 0xA893E0）；48 帧/86400 秒与它的真实关系未清。
- 0xAA5D60 写的 +0x24/+0x28 被谁消费；是否按帧递增模拟时钟。
- `RealTimeDurationInSeconds` 是推演时间还是现实时间（命名冲突）。
- EnvoiOrdre 的结束条件（玩家按结束回合？所有玩家提交命令？UI 事件？）。
- Init 的 1 帧由谁决定、为何无 EXPR 名。
- #18628 的选择/加载机制（EXPR 名/硬编码 id/gameplay type），以及 #18571 vs #18628 的模式互斥。
- 是否只有 `everything.ndfbin` 这一份（其它 pack/场景/版本/补丁未扫）。
- 缺省属性是否真等于 ctor 默认（静态推断；未运行验证）。
- 加 MenuDescriptor/ZoneManagerDescriptor 等基类字段会怎样（不建议）。
- 非法字段值/断环/null NextPhase/越界帧数的容错；7 个实验都未跑。

## 10. 实验规格（全部 `not_run`）

| id | 操作 | 判读 |
|---|---|---|
| **TWSP-01** 基线循环 | 不改 NDF，进 Army General 战役，记录进入战略层后的阶段顺序：开局是否短暂 Init → 可下命令（发令，不自倒计时）→ 结束回合后推演/结算 → 回到发令。 | 与 Init(5)→EnvoiOrdre(3)→Realisation(4)→Envoi 循环一致则模型成立；无独立 Init 或顺序不同 → 重估。 |
| **TWSP-02** 帧数缩放 | 副本只改 `#18631.GameTimeDurationInFrames` 48→24（秒仍 86400），测从结束回合到推演返回发令的耗时/推进量。 | 推演速度/长度约减半 → 帧数驱动；不变 → 未读或被覆盖。再试 48→96。 |
| **TWSP-03** 秒数缩放 | 只改 `#18631.RealTimeDurationInSeconds` 86400→43200（帧仍 48），看一天推进/日期或计时条是否变半。 | 时间流速减半 → 是推演总秒数；不变 → 读的是常量 86400 或另有来源。可试 86400→3600（75 s/帧）。 |
| **TWSP-04** 暂停位 | A：只把 `#18630.IsTimerPaused` True→False；B：只把 `#18631` 加 `IsTimerPaused=True`。 | A 在玩家没结束回合时自动跳阶段、B 冻结 → 该位是 0xAA6B10 的暂停门；都无变化 → 该字段未读或另有状态。 |
| **TWSP-05** NextPhase 环 | 副本把 `#18631.NextPhase` 从 #18630 改成 #18629（Realisation→Init），或 `#18630.NextPhase`→#18629。 | 阶段顺序跟随 NextPhase → 它确是跳转边；仍固定顺序 → 另有硬编码/排序。小心卡死，先备份。 |
| **TWSP-06** GamePhaseType 分派 | `#18629.GamePhaseType` 5→6（非法）或 5→3（换成 Envoi 类型），观察加载/阶段切换；也可 4↔3 互换。 | 非法值导致创建失败/卡住 → CreatePhase 只认 3/4/5；改成 3 得到发令行为 → 分派确被用。 |
| **TWSP-07** InitPhaseType | 只改 `#18628.InitPhaseType` 5→3（仍合法），开局进 Army General。 | 直接从发令阶段开始（无 Init 1 帧）→ 它是开局类型选择；不变 → 初始阶段另有逻辑。 |

## 11. 证据与来源

### 11.1 可复算（只读 `data/ndf/everything.ndfbin`）

- 类 `TWargameStrategicGamePhaseDescriptor`，class_id **79**；对象 **#18629–#18631**；5 属性、填充 3/3/2/1/1；3 个全 `top=True`、无名字字段。
- 全库入边 **6**、出边 **3**；入度 1/3/2；反向祖先并集 **4**；根 #18628；前向闭包 #18628=4、#18629=3、#18630=2、#18631=2；T-34 #19914 闭包 295、0 命中。
- EXPR 导出（自写 EXPR 树解析，15,874 条导出路径）：#18628→`$/GFX/Everything/campDynGamePhaseManagerDescriptor`；#18630→`…/campDynEnvoiOrdreGamePhaseDescriptor`；#18631→`…/campDynRealisationGamePhaseDescriptor`；#18629 无；#18571→`…/gamePhaseManagerDescriptor`。
- 复用工具：`core/ndf.py`、`core/ndf_explore.py` 的 `Model` + 自写图统计（%TEMP%，只读）。
- 枚举名表：EXE VA 0x1D95668 逐对 (Init,5)/(Realisation,4)/(EnvoiOrdre,3)/(Command,2)/(Deploiement,1)/(NotInitialized,0)。

### 11.2 EXE 静态证据（只读，`data/orig/WarGame3.exe.orig`，30,103,040 B，imagebase 0x400000）

| 项 | 地址 |
|---|---|
| 描述符 RTTI 名 / TD / COL / CHD | `.?AVTWargameStrategicGamePhaseDescriptor@IA@Eugen@@` VA **0x1EDF004**（file 0x1ADE404）/ TD 0x1EDEFFC / COL **0x1BBBD04** / CHD 0x1BBBD18（9 基类） |
| 描述符 vtable / CreatePhase | **0x19BCDD4**（11 槽）；槽 10 = **0xC01540** |
| 描述符 ctor / clone-factory | 基类 ctor **0xAA0E20**（alloc 0x30，清零 +0x18/+0x1C/+0x20/+0x24/+0x28/+0x2C）；工厂 **0xC02C70**（0x30 B → 0xAA0E20 → vtable 0x19BCDD4） |
| 属性名串 | MenuDescriptor 0x19A9124；ZoneManagerDescriptor 0x19A9134；GamePhaseType 0x19A914C；IsTimerPaused 0x19A917C；RealTimeDurationInSeconds 0x19A918C；GameTimeDurationInFrames 0x19A91A8；NextPhase 0x19A91C4 |
| 属性注册 | TGamePhaseDescriptor 段 **0xAA7EC0**（+0xC/+0x10/+0x14）；TStrategicGamePhaseDescriptor 段 **0xAA7F50**（+0x18/+0x1C/+0x20/+0x2C） |
| 时长除法 | **0xAA5D60**（vtable 槽 7；TStrategic 0x19A90D0 / TWargameStrategic 0x19BCDF0） |
| 计时判定 | **0xAA6B10**（Init 槽 33 0x19C0728 / Envoi 槽 33 0x19C0694） |
| Realisation 覆写槽 | **0xC423F0**（槽 33）/ **0xC43E20**（槽 34）；内部调 0xA89060 / 0xA893E0 |
| 运行期类（RTTI 名 / COL / vtable / ctor） | Init: 0x1EE52E4 / 0x1BBFEE4 / **0x19C06A4** / 0xC39460；Envoi: 0x1EE52B0 / 0x1BBFE94 / **0x19C0610** / 0xC39440；Realisation: 0x1EE5314 / 0x1BBFF34 / **0x19C0738** / 0xC39480 |
| 运行期基类 ctor | **0xAA0390**（`[phase+8]=descriptor`；用 desc+0xC/desc+0x10） |
| 枚举名表 TGamePhase::Type | **0x1D95668**（file 0x1994A68） |
| TGamePhaseManagerDescriptor 注册 | 0xAB6350：GamePhaseDescriptorList +0xC、InitPhaseType +0x1C |
| 运行期 TGamePhaseManager / 逻辑类 | TGamePhaseManager RTTI 名 0x1EB0794、COL 0x1BA04AC、vtable 0x19A91EC，ctor 0xAA0C20（`[manager+4]=descriptor`）；安装 0xAB4730 → `[*(0x202cfa8)+0x38]`；TCommonGamePhaseManagerLogicIATo3D RTTI 0x1FA59D8、vtable 0x1A1FD2C |

RTTI 名单见 `archive/shelved/reverse_engineering/re_rtti.txt`：6991–6996（TGamePhase 枚举 traits）、7048–7049（IStrategicGamePhase / TStrategicGamePhaseDescriptor）、7056（TStrategicGamePhaseDescriptor 指针 traits）、7071（TGamePhaseManagerDescriptor）、8241（TWargameStrategicGamePhaseDescriptor）、8426–8428（TCampDyn* 运行期类）、13849（TCommonGamePhaseManagerLogicIATo3D）。

### 11.3 来源 / 查过无果

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` 本类条目（objects=3；属性 fill 3/3、3/3、2/3、1/3、1/3）。
- 既有深档：`docs/modules/deep/TEugBInteger.md:60–67,107–114,146–152,165`（CampDyn* 枚举名与 48/86400 常量同值）；`TSequenceCondition_Phase.md:50,413`（GamePhaseType 全库 1–5，提示别与 PhaseType 混）；`TGfxDescriptorRuseChrono.md:148–155`（#18571 的经典阶段树）；`TGfxDescriptorPath.md:187–195`；`TGracePeriodStepForDeploiementTimer.md:61–70,126–143`（部署描述符 CreatePhase 0xC01380 只认 1/2 的对照）。
- `docs/UNIT_SCHEMA.md:450,469,515–516`；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.3（0x02=Int32、0x03=UInt32、0x00=Bool、List/ObjectReference、稀疏属性）。
- 社区：游侠网中国战役攻略 <https://gl.ali213.net/html/2014-6/42801.html>（按天/回合、行动点）；namu.wiki Campaign 页 <https://en.namu.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84:%20%EB%A0%88%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4/%EC%BA%A0%ED%8E%98%EC%9D%B8>（16 days / turn 7）。
- **查过无果**：`archive/research/WGRD-Mod-Toolkit-src` 与 `rd_mod-src` 的 docs 无 `GamePhaseType` / `GameTimeDurationInFrames` / `RealTimeDurationInSeconds` / `IsTimerPaused` / `NextPhase` 命中（只有 CampDyn 地图文件名）；网络搜索 `TWargameStrategicGamePhaseDescriptor` / `GameTimeDurationInFrames` / `CampDynEnvoiOrdreGamePhase` 无社区页；`docs/UNIT_AUTHORING_GUIDE.md` 无 GamePhase/CampDyn 命中；旧浅层 `docs/modules/00-overview.md`、`05-identity-logic.md` 无本类专节。

### 11.4 与本批/前批的关系

- 本类是本轮 `batch28` 的 `deep-375` 分配；只写本档 JSON + MD。未改任何其它文件；未启动游戏。
- 同族的 `TDeploiementGamePhaseDescriptor`（#18573）、`TWargameGamePhaseDescriptor`（#18572）、`TGamePhaseManagerDescriptor`（#18571/#18628）尚无独立深档；本档只覆盖 `TWargameStrategicGamePhaseDescriptor` 这一支。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- Army General 名称旁证（WARNO 论坛称与 Wargame Red Dragon / Steel Division 2 同系统）：https://forum.quartertothree.com/t/warno-the-rts-formerly-known-as-wargame-4/154403/90 ；本作 EXE 无 “Army General” 字符串（只有 Campaign），Army General 是社区通称。
