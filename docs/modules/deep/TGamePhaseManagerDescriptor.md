# TGamePhaseManagerDescriptor · 游戏阶段管理器描述符（全局阶段机总表）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-gamephasemanager-b` · 状态 **needs_test** · 置信度 **推测**
> （数据事实是只读全量重算的确定值；运行期语义来自 `data/orig/WarGame3.exe.orig` 的静态反汇编，**未启动游戏、未改 NDF**。）
>
> 机器可读版：[TGamePhaseManagerDescriptor.json](../../../data/modules/deep/TGamePhaseManagerDescriptor.json)

## 0. 一句话

**游戏阶段机（`TGamePhaseManager`）的总控描述符**：每个实例保存本模式的全部阶段描述符清单 `GamePhaseDescriptorList`，并用 `InitPhaseType` 指定“默认起手阶段类型”。全库只有 2 个实例：**#18571 是经典 Wargame 战斗支**（部署 1 + 指挥 2，默认类型 2），**#18628 是 Army General / CampDyn 战略支**（Init 5 → EnvoiOrdre 3 → Realisation 4，默认类型 5）。两个都是 `top=True`、**0 条 NDF 入边**的 EXPR 根；不在任何单位链上。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TGamePhaseManagerDescriptor` / **62** |
| 实例 | **2**：`#18571`、`#18628`（全部 top=True、无 `ClassNameForDebug`） |
| 声明属性 | **2**（id 344–345）：`GamePhaseDescriptorList`(List)、`InitPhaseType`(Int32) |
| 填充 | `GamePhaseDescriptorList` 2/2、`InitPhaseType` 2/2（合计 4/4 格） |
| 出边 | **5 条**，全是 `GamePhaseDescriptorList` 的 ObjectReference：2 + 3 |
| 入边 | **0 条**（全库 385,812 条引用全扫）；反向闭包各只有自身 |
| 前向闭包 | **#18571 = 61** 个对象（24 类）；**#18628 = 4** 个对象（#18628–#18631）；两闭包交集 0 |
| 可达性 | `Unit_T34_85M #19914` 的 295 对象闭包 **0 命中**；`data/editor/project.json` 0；`deep_clone.CLONE_CLASSES` 不含 |
| EXPR 导出名 | #18571 `$/GFX/Everything/gamePhaseManagerDescriptor`；#18628 `$/GFX/Everything/campDynGamePhaseManagerDescriptor` |
| 全库合计 | 126,019 对象 / 375 类 / 1,996 属性 / 385,812 条 ObjectReference 边 |

两条阶段树（`[n]` 是 `GamePhaseDescriptorList` 下标；`→` 是字段引用）：

```text
TGamePhaseManagerDescriptor #18571   (top=True, 入边 0; InitPhaseType=2; 闭包 61)
├─[0] TWargameGamePhaseDescriptor #18572         GamePhaseType=2 (WargameCommandPhase)
│       └─ ZoneManagerDescriptor → #18574 TCommandementZoneManagerDescriptor (20 字段)
└─[1] TDeploiementGamePhaseDescriptor #18573    GamePhaseType=1 (WargameDeploiementPhase)
        ├─ ZoneManagerDescriptor → #18575 TDeploiementZoneManagerDescriptor (19 字段)
        ├─ GracePeriodForTimer = 20
        └─ StepList → [#18576, #18577, #18578, #18579]  (TGracePeriodStepForDeploiementTimer)
        （#18574/#18575 之后是 AreaEffect / Path / RuseChrono 标签等 61 对象的 UI 子树）

TGamePhaseManagerDescriptor #18628   (top=True, 入边 0; InitPhaseType=5; 闭包 4)
├─[0] TWargameStrategicGamePhaseDescriptor #18629   GamePhaseType=5 (Init)       frames=1, NextPhase→#18630
├─[1] TWargameStrategicGamePhaseDescriptor #18630   GamePhaseType=3 (EnvoiOrdre) IsTimerPaused=True, NextPhase→#18631
└─[2] TWargameStrategicGamePhaseDescriptor #18631   GamePhaseType=4 (Realisation) 86400 s / 48 frames, NextPhase→#18630
```

> 经典支 list 的顺序是 `[Command(2), Deploiement(1)]`，**不是**游戏里的先后顺序（部署→指挥）。list 是“按 `GamePhaseType` 取对象”的注册表；战略支的 5→3→4→3 顺序由各阶段自己的 `NextPhase` 链决定。

## 2. 声明的 2 个属性（全覆盖）

### 2.1 `GamePhaseDescriptorList` — List，prop_id 344，填充 2/2

- **字面**：本管理器可用的全部阶段描述符，元素是 8 字节 ObjectReference（目标 id + class_id）。C++ 侧 trait 为 `evector<refptr<TGamePhaseDescriptor>>`（RTTI `0x1EB2670`），注册偏移 **+0xC**。
- **谁读它**：EXE `0xAB3FF0`（按类型查阶段）遍历这个 vector：`eax=[ecx+0x14]`（begin）、`ecx=[ecx+0x18]`（count），按 4 字节元素取 `edx=[eax]`，比较 `[edx+0x14]`（阶段描述符的 `GamePhaseType`）与请求类型 `esi`，相等就返回 `edx`，否则返回 0。→ **第一个匹配项生效**。
- **典型值**：
  - #18571 → `[#18572 TWargameGamePhaseDescriptor, #18573 TDeploiementGamePhaseDescriptor]`（2 项，class 63/64；GamePhaseType 2/1）。
  - #18628 → `[#18629, #18630, #18631]`（3 项，全为 class 79 `TWargameStrategicGamePhaseDescriptor`；GamePhaseType 5/3/4）。
  - 全库本类合计 5 个列表项，指向 5 个不同阶段描述符。
- **改法 / 坑**：`NdfEditor.set_scalar` 不管 List。只换一个已有引用可做**等长 8 字节 patch**；增删改长度要走 `core/ndf_build.py`（`clone_object` / `rebuild`）或自写 OBJE 重建。元素必须是 `TGamePhaseDescriptor` 派生对象；删掉被 `NextPhase` 指向的项会让下次按类型切换找不到目标；同 `GamePhaseType` 重复时只有第一个命中。改完必须与 `InitPhaseType`、`NextPhase` 自洽。

### 2.2 `InitPhaseType` — Int32，prop_id 345，填充 2/2

- **字面**：默认起始阶段类型。旧 `zh_labels` 译“初始类型”。语义是 `TGamePhase::Type` 枚举（RTTI `TPropertyTraits<W4Type@TGamePhase@IA@Eugen@@>`，`0x1EAF3C8`；注册偏移 **+0x1C**）。
- **谁读它（本档新证据）**：`TGamePhaseManager::Init` 路径 **0xAA6970**：`ecx=[manager+4]`（描述符）；`test esi,esi; jne …`；**参数为 0 时** `mov esi,[ecx+0x1c]`（=本字段），然后 `call 0xAB3FF0(descriptor, esi)` 按类型查表 → 命中后 `call [vtable+0x28]`（CreatePhase）→ `[manager+8]=eax`（当前阶段）。参数非 0 时用调用方给的显式类型。
- **枚举名表**（EXE VA `0x1D95668`，本轮复核）：

  | 值 | 枚举名 | 本库对应 |
  |---:|---|---|
  | 0 | `NotInitialized` | 未使用 |
  | 1 | `WargameDeploiementPhase` | #18573 `TDeploiementGamePhaseDescriptor`；#18571 的 list[1] |
  | 2 | `WargameCommandPhase` | #18572 `TWargameGamePhaseDescriptor`；**#18571.InitPhaseType** |
  | 3 | `ModernWarfareCampDynEnvoiOrdrePhase` | #18630；#18628 的 list[1] |
  | 4 | `ModernWarfareCampDynRealisationPhase` | #18631；#18628 的 list[2] |
  | 5 | `ModernWarfareCampDynInitPhase` | #18629；**#18628.InitPhaseType** |

- **典型值**：#18571=2 → 命中 #18572（2 = WargameCommandPhase）；#18628=5 → 命中 #18629（5 = CampDynInitPhase）。全库只有这两个值。
- **改法 / 坑**：可 `set_scalar`。**它是类型不是下标**；必须等于本实例 list 中某阶段描述符的 `GamePhaseType`。不匹配时 `0xAB3FF0` 返回 0，`0xAA6996` 起马上 `mov ecx,eax; mov edx,[eax]`（空指针）→ 推测进入该模式即崩（未实测）。#18571 合法值 1/2；#18628 合法值 3/4/5，别写 1/2（本 list 没有）。它只是**默认值**：0xAB06C0 分支可以传显式类型覆盖（见 §4.2）。

## 3. 2 个实例 / 两条平行阶段树

| 项 | #18571 经典 Wargame 支 | #18628 CampDyn 战略支 |
|---|---|---|
| EXPR 名 | `$/GFX/Everything/gamePhaseManagerDescriptor` | `$/GFX/Everything/campDynGamePhaseManagerDescriptor` |
| `InitPhaseType` | 2（→ #18572，Command） | 5（→ #18629，Init） |
| `GamePhaseDescriptorList` | `[#18572 (2), #18573 (1)]` | `[#18629 (5), #18630 (3), #18631 (4)]` |
| list 顺序 = 流程？ | 否：Command 在前、Deploiement 在后；实际先部署 | 恰好同向；但流程由 NextPhase 成环决定 |
| 阶段描述符类 | TWargameGamePhaseDescriptor、TDeploiementGamePhaseDescriptor | TWargameStrategicGamePhaseDescriptor ×3 |
| 前向闭包 | **61**（含两套 ZoneManager 的 UI/反馈子树；与 TWorldInterface 共享 35 个） | **4**（只有 manager+3 phase） |
| 备注 | 纯阶段切换型；没有 NextPhase；有部署宽限 4 步与计时器 | Init(1 帧)→Envoi(暂停)→Realisation(86400 s/48 帧)→Envoi 的循环 |

- 两者**没有共同后代**（闭包交集 0），都是 0 入边根、走 EXPR 名取用。
- 5 个阶段描述符的入度（含 NextPhase/manager list）：#18572=1、#18573=1、#18629=1、#18630=3（manager list[1]+#18629.NextPhase+#18631.NextPhase）、#18631=2（manager list[2]+#18630.NextPhase）。
- 5 个阶段描述符中只有 #18630、#18631 有额外的 EXPR 名（`campDynEnvoiOrdreGamePhaseDescriptor` / `campDynRealisationGamePhaseDescriptor`）；#18572、#18573、#18629 无导出名。

## 4. 它做什么：运行时机制（EXE 静态推断）

> 二进制：`data/orig/WarGame3.exe.orig`，30,103,040 B，imagebase `0x400000`，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`。以下全是静态反汇编，**未动态验证**。

### 4.1 描述符 → 运行期管理器

- `TGamePhaseManager` RTTI `0x1EB0794`，vtable `0x19A91EC`。ctor **0xAA0C20**：`[esi]=0x19A91EC`、`[esi+4]=arg`（本描述符）、`[esi+8]=[esi+0xC]=[esi+0x10]=0`，另在 +0x10 分配一个 0x2C 字节的辅助对象。
- installer **0xAB4730**：`new 0x14` → `call 0xAA0C20(descriptor)` → `[*(0x202cfa8)+0x38]=manager`。唯一直接 call 0xAA0C20 的就是 0xAB4781；0xAB4730 唯一 caller 0xA44F00（在 `InitializeGameplayServices` 资源装载路径附近，字符串 `InitializeGameplayServices` VA `0x1DACA5C` 被引用）。
- 描述符对象从哪来：0xA44E80 区段用 `0x1543e70/0x15436a0` 与字符串 `P0` 等做资源解析，然后 call 0xAB4730。具体 key/EXPR 选择机制未逐一追清（见未知项）。

### 4.2 `InitPhaseType` 的真实消费者：0xAA6970（默认起点）

```text
0xAA6970(ecx=manager, [esp+8]=type_or_0):
  esi = [esp+8]            ; 请求类型；0 表示用默认值
  edi = ecx                ; manager
  ecx = [edi+4]            ; TGamePhaseManagerDescriptor
  test esi,esi
  jne  skip
  mov  esi,[ecx+0x1c]      ; ★ 0xAA697F：InitPhaseType
skip:
  call 0xAB3FF0            ; FindPhaseByType(descriptor, esi)
  mov  ecx,eax
  test ecx,ecx
  je   no_phase            ; → 0xAA6993（随后解引用 eax）
  mov  eax,[ecx]
  call [eax+0x28]          ; 阶段描述符 vtable 槽 10 → CreatePhase
  mov  [edi+8],eax         ; 当前阶段
  ...
```

- **唯一直接调用点 0xAB06C0**（附近 0xAB06A0 起，属于某个“开始阶段”流程；仅此一处 `E8` call 0xAA6970）：
  - `xor eax,eax`；`esi=[0x202cfa8]`；
  - `cmp [0x202cfac],eax; je 0xAB06BC` → 标志为 0 时保留 `eax=0`，于是 0xAA6970 读 `InitPhaseType`；
  - 标志非 0 时：`[esi+0x3c]` 取对象 → `vtable+4` 调用 → 取 `[eax+0xc]` 作为**显式类型**；于是 InitPhaseType 被覆盖；
  - `ecx=[esi+0x38]`（manager）；push eax；`call 0xAA6970`；`mov byte [esi+0x40],1`。
- 因此 `InitPhaseType` 是**参数为 0 时的默认起手类型**，不是唯一决定因素。0x202cfac 全局标志和 [0x202cfa8]+0x3c 的对象是什么（存档/复局/任务脚本？）未定位。

### 4.3 按类型查表：0xAB3FF0

```text
0xAB3FF0(ecx=TGamePhaseManagerDescriptor*, [esp+4]=type):
  eax = [ecx+0x14]         ; list 的 begin
  ecx = [ecx+0x18]         ; count
  ecx = eax + ecx*4
loop:
  edx = [eax]              ; ObjectReference → 阶段描述符
  cmp [edx+0x14], type     ; ★ 阶段描述符的 GamePhaseType
  je  return edx
  eax += 4; ...
return 0
```

- 它解释了两个数据现象：**InitPhaseType 是类型、不是 list 下标**（#18571 的 2 不可能当下标）；**list 顺序只在同类型重复时影响“谁先被找到”**。
- 读到 0 后 0xAA6993 会将 0 存到 `[edi+8]` 接着 `mov ecx,eax; mov edx,[eax]` → **空指针**（静态推断）。

### 4.4 阶段切换与读档：同一条 type → list → CreatePhase 链

- **切换 0xAA3310**：`edi=[0x202cfa8]+0x38`（manager）；`eax=[edi+0xC]`（pending type）；若当前 `[edi+8]` 阶段对象的 `[ecx+4]`（phase type）等于 pending 则直接返回；否则 `call 0xAB3FF0([edi+4], eax)` → `call [vtable+0x28]`（CreatePhase）→ 对旧阶段调 vtable 收尾 → `[edi+8]=esi`；最后 `[edi+0xC]=0`。· 它只在 0xBE5319 被调用。
- **读档 0xAA94C9**：从存档读一个 int type → `0xAB3FF0(descriptor, type)` → `call [vtable+0x28]` → `[edi+8]=eax`。说明当前阶段对象可以由 type + list 重新构造。
- **0xC2F911** 也调 `0xAB3FF0`（type=4，Realisation），随后读 `[eax+0x24]`（=0xAA5D60 算的每帧秒数商）。同一条链的另一处消费者。
- 0xAA0C20 之后 manager+8 就是当前阶段对象；0x103C55C 有 `mov eax,[manager+8]; cmp dword ptr [eax+4],2` 之类的判断，与“phase+4=类型”的布局一致。

### 4.5 另外两个对照点

- **CreatePhase 的 vtable 槽**：本档的查表指向阶段描述符的 vtable+0x28（槽 10）。对 #18573，该函数是 `0xC01380`（TGracePeriod 深档已证）：读 `[desc+0x14]` 的 `GamePhaseType`，`1→TDeploiementGamePhase`（0xC0 字节，ctor 0xBCF710），`2→0x18 字节/0xBC18B0`，其它 `nullptr`。同一个枚举值既决定“查到哪张描述符”也决定“造出哪个运行期类”。
- **`TCommonGamePhaseManagerLogicIATo3D`**：RTTI `0x1FA59D8`（re_rtti L13849）、vtable `0x1A1FD2C`。名字很像阶段管理器的逻辑层，但本档没有找到它与 `TGamePhaseManager` 的直接数据边，未据此下结论。

### 4.6 两条支的差别（静态）

- **经典支 #18571**：两个阶段描述符都只有 `ZoneManagerDescriptor`(+ 部署支的宽限字段)；没有 `NextPhase`。切换只能靠某处对 manager+0xC 写 pending type（0xAA3310 消费）。**谁写它、何时写（部署结束/按钮）未追到**。
- **战略支 #18628**：三个 `TWargameStrategicGamePhaseDescriptor` 各自有 `NextPhase`；循环 5→3→4→3；时长/暂停机制见 `TWargameStrategicGamePhaseDescriptor` 深档（0xAA5D60 商/余数、0xAA6B10 暂停+帧判定、Realisation 的槽 33/34 override）。

## 5. 引用图、祖先与可达性

- **入边 0**：对 126,019 个对象的所有 ObjectReference（含 List/MapList/Map）扫描，没有任何对象指向 #18571 或 #18628；反向闭包各只有自身。
- **出边 5**：2 条 + 3 条，全部来自 `GamePhaseDescriptorList`。目标 5 个别无其它由本类发出的字段。
- **闭包**：#18571=61 个对象（含 1 个 manager + 2 个 phase + 2 个 ZoneManager + 4 个宽限步 + 大量 UI/Path/RuseChrono 子节点）；#18628=4。两闭包交集 0。
- **下游共享**：#18571 闭包与 `TWorldInterface #115030` 的闭包（18,364）共享 35 个对象：#18580 TAreaEffect、#18583–#18587 TGfxDescriptorPath、#18595 / #18601–#18603 TRuseChronoLabelDescriptor 以及它们的子对象。这些对象同时被脚本区 UI 用；不是本管理器独占。
- **T-34**：`Unit_T34_85M #19914` 前向闭包 295 个对象，与本类/阶段描述符 0 交集；`data/editor/project.json` 0 命中；`core/deep_clone.CLONE_CLASSES` 不含本类。**不在 `/unit` 对象页链上**。
- **EXPR**：自写解析（15,874 条导出）得到 #18571/#18628 的两个名字（见 §1）；#18572、#18573、#18629 无导出名。这是无 NDF 入边的两个根唯一“被点名”的地方。

## 6. 共享 / 克隆 / 怎么改

- **全局单例**：每支只有 1 个 manager 对象，是整场模式的全局状态机表；不存在“每个单位一份”。就地改会影响所有该模式的战斗/战役。
- **不要克隆后随便挂**：引擎看不到新的对象，除非修改 EXPR 名/注册表（本库只有这 2 个名字）；没有“把 manager 挂到 unit 的字段”。
- **改默认起点**：`NdfEditor.set_scalar(ed.doc.objects[18628], 'InitPhaseType', 3)` 或对 18571 改 1/2。改完先回读；合法性见 §2.2。
- **改 list**：`NdfEditor` 只支持标量；用 `core/ndf_build.py` 的 `clone_object` / `rebuild` 或自己 patch。只换一个引用可以原地写 8 字节；增删元素必须重建 OBJE 区段。克隆阶段后还要处理该阶段的 `GamePhaseType` / `NextPhase` / `ZoneManagerDescriptor` 等（各自深档）。
- **改阶段行为**：不在本类。去改阶段描述符：
  - #18572 `TWargameGamePhaseDescriptor`：`GamePhaseType`、`ZoneManagerDescriptor`；
  - #18573 `TDeploiementGamePhaseDescriptor`：另加 `GracePeriodForTimer`、`StepList`；
  - #18629–31 `TWargameStrategicGamePhaseDescriptor`：另加 `NextPhase`、`GameTimeDurationInFrames`、`IsTimerPaused`、`RealTimeDurationInSeconds`。
- **下游共享要克隆**：改 #18574/#18575 共用的 #18580/#18583–#18587/#18595/#18601–#18603 等会同时影响别的树（例如 TWorldInterface 的脚本区）；先 clone 再改。
- **工具**：`python core\ndf_explore.py class-objs TGamePhaseManagerDescriptor` → #18571/#18628；`object 18571 --depth 2` 看树；`object 18628` 看战略支。EXPR 名要用自写解析（`core/ndf_explore.py` 不解析 EXPR）。

## 7. 典型样本（全库只有这两套）

```text
#18571 TGamePhaseManagerDescriptor  (top, 0 入边, InitPhaseType=2)
  GamePhaseDescriptorList = [ -> #18572, -> #18573 ]
#18572 TWargameGamePhaseDescriptor (top, 入边 1)
  ZoneManagerDescriptor -> #18574 TCommandementZoneManagerDescriptor
  GamePhaseType = 2
#18573 TDeploiementGamePhaseDescriptor (top, 入边 1)
  ZoneManagerDescriptor -> #18575 TDeploiementZoneManagerDescriptor
  GamePhaseType = 1
  GracePeriodForTimer = 20
  StepList = [->18576, ->18577, ->18578, ->18579]
  #18576: TimeMaxInSecond=60,  GracePeriodMultiplicator=6
  #18577: TimeMaxInSecond=120, GracePeriodMultiplicator=4
  #18578: TimeMaxInSecond=180, GracePeriodMultiplicator=2
  #18579: TimeMaxInSecond=-1,  GracePeriodMultiplicator=1

#18628 TGamePhaseManagerDescriptor  (top, 0 入边, InitPhaseType=5)
  GamePhaseDescriptorList = [ -> #18629, -> #18630, -> #18631 ]
#18629 TWargameStrategicGamePhaseDescriptor: GamePhaseType=5, GameTimeDurationInFrames=1, NextPhase→#18630
#18630: GamePhaseType=3, IsTimerPaused=True, NextPhase→#18631
#18631: GamePhaseType=4, RealTimeDurationInSeconds=86400, GameTimeDurationInFrames=48, NextPhase→#18630
```

- 两个管理器本体都没有 `ClassNameForDebug` / `_ShortDatabaseName`，不要用名字找；用 id / class-objs。
- 5 个阶段里只有 #18630/#18631 有 EXPR 别名；#18572/#18573/#18629 只能从 manager 的 list 找到。

## 8. 坑

1. **0 入边 ≠ 未用**；这两个都是 EXPR 根。克隆新 manager 没有入口名，引擎不会自己发现它。
2. **两支不能混**：#18571 只该放类型 1/2 的阶段描述符，#18628 只该放 3/4/5；闭包互不相交。
3. **InitPhaseType 是类型不是下标**；必须在 own list 中命中，否则推测空指针崩溃。
4. **list 顺序不是执行顺序**；#18571 的 list[0] 是 Command(2) 而实际先部署。顺序只在同类型重复时决定 first-match。
5. **InitPhaseType 只是默认值**；0xAB06C0 在 [0x202cfac]≠0 时会从 [0x202cfa8]+0x3c 取显式类型传入并覆盖它。改它不保证改变每一局开局。
6. **改 list 不能用 NdfEditor.set_scalar**；List/ObjectReference 要 ndf_build/自写 patch；增删会改变 OBJE 长度。
7. **本类只有 2 个属性**；`MenuDescriptor`/`ZoneManagerDescriptor` 在阶段描述符类里，不在本类。不要硬加字段。
8. **全局共享**：就地改任何一个 manager 字段都会影响整个模式；不在 /unit。
9. **下游大量共享**：#18571 闭包与 TWorldInterface #115030 共享 35 个对象；两个 ZoneManager 也共用 #18580、#18583–#18587 等，改前先克隆、确认归属。
10. **别混淆** `TSequenceCondition_Phase.PhaseType`（38/38 = 2）、`GamePhaseType`（本类与阶段描述符）、脚本 DSL 的 `InitialGamePhase`（`WargameTacticalGameRulesDefault`，everything.ndfbin 里没有这个属性）。
11. **并非已实测**：所有运行期链路都是静态；`tests` 全部 `not_run`。先备份再试。

## 9. 未知项

1. **#18571.InitPhaseType 为什么是 2 而不是部署阶段 1？** 若普通遭遇战走 0xAA6970 默认值，就会从 Command 开始；可能调用方在部署界面传显式 type=1，或部署另走入口。TGPM-01/02 才能证。
2. **0xAB06C0 的显式覆盖分支**：[0x202cfac] 是什么标志、[0x202cfa8]+0x3c 的对象是什么（存档/replay/任务？）、哪些模式走它。
3. **谁写 manager+0xC 的 pending type**？0xAA3310 消费它，但没有定位 setter（部署结束/计时到/按钮触发）。
4. **容错**：0xAB3FF0 返回 0 或 CreatePhase 返回 0 时的行为（推测空指针）未实测；重复类型/空 list/乱序是否有校验未知。
5. **两支如何被选择**：EXPR 名存在、NDF 0 入边；0xAA6970 唯一调用点的上层在哪个流程、谁决定用 #18571 还是 #18628，未追。
6. **安装入口**：0xAB4730 的 caller 0xA44F00 如何找到 descriptor（0x15438f0/0x1543e70 的查找键/P0 资源）未完全逆向。
7. **#18572 的 CreatePhase** 没单独反汇编：InitPhaseType=2 命中 #18572 后造出的运行期类是什么？#18573 的 0xC01380 能建 type 1/2，两者对 type 2 的关系未确认。
8. **TGamePhaseManager 布局细节**：+0x10 的 0x2C 辅助对象是什么；descriptor 的 evector 内部布局仅由 0xAB3FF0 的 +0x14/+0x18 读取推定。
9. **TCommonGamePhaseManagerLogicIATo3D（0x1FA59D8）**：与 TGamePhaseManager 的关系，是否参与 pending/InitPhaseType。
10. **脚本 DSL `InitialGamePhase`**（docs/SCRIPT_DSL.md:392，两个 `WargameTacticalGameRulesDefault` 实例，值 `NotInitialized`）与 InitPhaseType 是否同一套选择逻辑。
11. 其它 NDF 包（campaign 地图 / patch 层）是否还有本类实例或引用；本档只统计 `data/ndf/everything.ndfbin`。

## 10. 实验规格（全部 `not_run`）

| id | 改法 | 判读 |
|---|---|---|
| **TGPM-01-baseline-classic** | 不改 NDF，开普通遭遇战（AI 对 AI / skirmish），记录加载后先出现的阶段（是否先部署再战斗）。 | 若 InitPhaseType=2 但第一可见阶段是部署 → 正常战斗不是靠这个默认值起手（显式 type=1 或另一入口）；若直接进指挥 → 与默认值一致。 |
| **TGPM-02-initphase-classic-2to1** | 副本只把 #18571.InitPhaseType 2→1，开普通遭遇战对比 01。 | 行为变化 → InitPhaseType 作默认起手；完全不变 → 正常流程总传显式类型/不走默认。 |
| **TGPM-03-initphase-campaign-5to3** | 副本只把 #18628.InitPhaseType 5→3，开 Army General。 | 直接进 EnvoiOrdre（跳过 Init 1 帧）→ 默认起点确由 InitPhaseType；不变 → 显式参数/别的路径。 |
| **TGPM-04-invalid-out-of-list** | 副本把 #18628.InitPhaseType 5→9（或 #18571 2→9）。 | 进入即崩/卡 → 支持 lookup 失败→空指针；回退 → 有容错。高风险，只副本。 |
| **TGPM-05-remove-nextphase-target** | 副本从 #18628 list 删 #18630（type 3），保留 #18629.NextPhase→#18630；进 Army General 等 Init 结束。 | 切换失败/崩溃 → 切换按类型查 list；仍能跳 → 不经过 list 查找。 |
| **TGPM-06-swap-list-order-classic** | 副本把 #18571 list 换成 [#18573, #18572]，InitPhaseType 仍 2；开普通遭遇战对比 01。 | 不变 → 顺序无语义；变化 → 顺序另有作用。 |
| **TGPM-07-save-reload-current-phase** | 不改 NDF；Army General 中途（EnvoiOrdre / Realisation）存档再读。 | 恢复保存时阶段而非回到 #18629 → 与 0xAA94C9 读档 type→lookup→CreatePhase 一致；InitPhaseType 只用于新局默认。 |

## 11. 证据与来源

### 11.1 可复算（只读 `data/ndf/everything.ndfbin`）

- 126,019 对象 / 375 类 / 1,996 属性 / 385,812 条 ObjectReference 边；`class_id=62` 的 `TGamePhaseManagerDescriptor` 恰 2 个：`#18571`（offset 1256376）、`#18628`（offset 1261369），`top=True`；各只写 2 属性。
- `#18571 = {GamePhaseDescriptorList:[#18572,#18573], InitPhaseType:2}`；`#18628 = {GamePhaseDescriptorList:[#18629,#18630,#18631], InitPhaseType:5}`；无其它属性、无 `ClassNameForDebug` / `_ShortDatabaseName`。
- 属性 `344 GamePhaseDescriptorList`(List)、`345 InitPhaseType`(Int32)，used/total 均 2/2；全库只有这两个对象使用这两个属性。
- 出边 5（全为 list）；入边 0；反向闭包各 1；前向闭包 61 / 4（类目见 JSON `evidence`）；两闭包交集 0；#18571 与 TWorldInterface #115030 闭包共享 35 对象。
- T-34 #19914 闭包 295 与全部 0 交集；`data/editor/project.json` 0；`core/deep_clone.CLONE_CLASSES` 不含。
- EXPR（自写树解析，15,874 条）：#18571、#18628 的 2 个根名；#18572/#18573/#18629 无导出；#18630/#18631 有各自导出。
- `data/reports/schema_reference.json` 同（objects 2；两字段 2/2，samples）；`ndf_dictionary.json` 同；`archive/shelved/bigmek_data/schema/component_audit.json` 旧 audit 同 sample_ids [18571,18628]；`archive/shelved/projects/editor/zh_labels.json` 译 InitPhaseType=初始类型。

### 11.2 EXE 静态证据（只读，SHA-256 见 §4）

| 项 | 地址 / 证据 |
|---|---|
| 描述符 RTTI 名 | `TGamePhaseManagerDescriptor@IA@Eugen@@` VA `0x1EB23C4`（re_rtti L7071） |
| 运行期 manager | RTTI `0x1EB0794`（L7016）、vtable `0x19A91EC`、ctor `0xAA0C20`（[+4]=descriptor）、installer `0xAB4730` → `[*(0x202cfa8)+0x38]` |
| 字段注册 | `0xAB6350`：GamePhaseDescriptorList +0xC（名串 `0x19A956C`，helper 0xAACE30）；InitPhaseType +0x1C（名串 `0x19A9584`，helper 0xA9CA30） |
| InitPhaseType 读点 | `0xAA697F`：`mov esi,[ecx+0x1c]`（ecx=descriptor；仅在 0xAA6970 参数为 0 时） |
| Init 调用点 | `0xAB06C0`（唯一 call 0xAA6970）；上层 `0xAB06A0–0xAB06C0` 的 `[0x202cfac]` 分支可传显式覆盖类型 |
| 按类型查表 | `0xAB3FF0`：遍历 `[descriptor+0x14]`(begin) / `[+0x18]`(count)，`cmp [edx+0x14], type` |
| 切换 / 读档 | `0xAA3310`（pending type→0xAB3FF0→CreatePhase→manager+8）、`0xAA94C9`（读档同链） |
| 枚举表 | `TGamePhase::Type` 名表 VA `0x1D95668`（file 0x1994A68）：0 NotInitialized、1 WargameDeploiementPhase、2 WargameCommandPhase、3 CampDynEnvoiOrdre、4 CampDynRealisation、5 CampDynInit |
| 类型 traits | `TPropertyTraits<W4Type@TGamePhase@IA@Eugen@@>` RTTI `0x1EAF3C8`（L6991）；`TPropertyFastAndDumbReadWriteField<evector<refptr<TGamePhaseDescriptor>>>` `0x1EB2670`（L7083） |
| 对照 CreatePhase | `TDeploiementGamePhaseDescriptor::CreatePhase 0xC01380`：type 1→TDeploiementGamePhase(0xC0)、2→0x18/0xBC18B0、其它 nullptr（见 TGracePeriod 深档） |

### 11.3 来源 / 查过无果

- 规格：`docs/modules/DEEP_PLAN.md` §2。
- 数据：`data/ndf/everything.ndfbin` 全量只读；`data/reports/schema_reference.json`、`ndf_dictionary.json`、`schema_classes.json`、`archive/shelved/bigmek_data/schema/component_audit.json`。
- 类清单：`docs/UNIT_SCHEMA.md:450,469,515–516`。
- 同族深档：`docs/modules/deep/TWargameStrategicGamePhaseDescriptor.md`（+ .json；L151 旧结论“选法未反编译”，本档补 0xAB3FF0）；`TGracePeriodStepForDeploiementTimer.md`（+ .json；0xC01380、StepList）；`TRuseChronoLabelDescriptor.md`、`TGfxDescriptorRuseChrono.md`、`TGfxDescriptorPath.md`（#18571 下游/共享）；`TEugBInteger.md:110–114,146–152,164–165`（枚举同值）；`TSequenceCondition_Phase.md:50,413`（PhaseType 辨析）。
- 其它：`docs/SCRIPT_DSL.md:392`（InitialGamePhase）；`archive/shelved/reverse_engineering/re_rtti.txt:6991,7016,7071,7083,13849`；`archive/shelved/projects/editor/zh_labels.json:421–422,1565`；`archive/shelved/bigmek_data/schema/component_audit.json:16264–16320`。
- 社区背景（只证 Army General 回合制，不证字段）：[《战争游戏:红龙》中国战役心得](https://gl.ali213.net/html/2014-4/41264.html)、[Wargame: Red Dragon (Wikipedia)](https://en.wikipedia.org/wiki/Wargame:_Red_Dragon)。
- web_search 查过 `GamePhaseManagerDescriptor` / `InitPhaseType` / `GamePhaseDescriptorList` / `Wargame Red Dragon Army General turn phases`：无直接字段级命中（多 Army General 攻略、ndf-parse README）。
- 查过无果：`archive/research/WGRD-Mod-Toolkit-src`、`archive/research/rd_mod-src` 的 docs 以及 `docs/UNIT_AUTHORING_GUIDE.md`、`docs/modules/00-overview.md`、`docs/modules/05-identity-logic.md`：无本类/字段专节。
- 本档使用的 `archive/shelved` 旧资料与 8 个自写只读 EXE/NDF 统计脚本均只读；未启动游戏、未改 NDF。

### 11.4 与已有深档的关系

- 本档补齐了 `TWargameStrategicGamePhaseDescriptor` 深档 §4.4 留下的“InitPhaseType 挑法未反编译”（L151）：实际是 0xAA6970 → 0xAB3FF0 → CreatePhase。
- 与 `TGracePeriodStepForDeploiementTimer` 深档：它讲的 4 个步长是 #18573.StepList；本档的 #18571 列表把 #18573 收为 list[1]（InitPhaseType=2 指向的是 #18572，不是部署支）。
- 与 `TEugBInteger` 深档的 1–5 同值对应一致：本档只把“值相等”进一步接到运行期查表代码上。
- 本类不涉及任何单位/模块；不要按 `TModuleSelector`/`TUnite*` 的思路找入口。
