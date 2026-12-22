# TDepictionAnimationTreeNode · 外观动画树节点（Fusilier 的 AI 状态 → 上/下半身动画 DAG）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-animtreenode` · 状态 **needs_test** · 置信度 **确定**（类结构、计数、引用、共享、值分布、TOPO/EXPR 均为全量只读重算；**运行时语义与是否被引擎消费是推断**，见 §4 / §11）
>
> 机器可读版：[`data/modules/deep/TDepictionAnimationTreeNode.json`](../../../data/modules/deep/TDepictionAnimationTreeNode.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 15,874 EXPR / 30,258 TOPO）+ `data/reports/schema_reference.json`。本轮只读重算（脚本在 `%TEMP%`），未启动游戏、未改 NDF。

## 0. 一句话

**39 个匿名节点组成、只覆盖 Fusilier 一套的「AI 状态 → 上/下半身动画片段」树（实际是 4 个共享节点的 DAG）**：3 个声明属性 `Childs` / `Animations` / `IAStates`；`Animations` 49 条边 → 38 个 `TGfxDescriptorAnimation`（**36 个仅本树用、2 个与 holder 表共用**），`Childs` 47 条边 → 38 个 distinct 节点（深度 0–5）；**根 #114509 是 39 个中唯一 TOPO 顶层节点**，但无 EXPR 导出名、**无任何 ObjectReference 入边、全库 0 个单位可达**。

| 问题 | 答案（本轮全量重算） |
|---|---|
| 它是什么 | 39 个 `TDepictionAnimationTreeNode`；3 个属性 `Childs`(19/39, List)、`Animations`(30/39, List)、`IAStates`(32/39, UInt32)；类索引 **295**，属性 id 1628/1629/1630 |
| 它做什么 | 按 `IAStates` 的一个 2 的幂状态位选节点；`Animations` 给该状态的上/下半身 clip（单 TOP 或 TOP+BOTTOM）；`Childs` 下钻更细状态。**整棵树没有接到任何单位** |
| 谁引用它 | **只有本类 `Childs`**：47 条入边 / 19 个父节点 / 38 个 distinct 目标；**其它类 0 条**。root #114509 无入边（但 top=True） |
| 它引用谁 | `Childs` → 本类 47 条；`Animations` → `TGfxDescriptorAnimation` 49 条 → 38 distinct（36 个仅本树 + 2 个 holder 共用）；共 96 条 ObjectReference 出边 |
| 序列化登记 | 39 个中**仅 #114509 在 TOPO**（top=True）；**EXPR 0 条**（15,874 条导出路径无本类）；IMPR 无；无 `ClassNameForDebug`/`_ShortDatabaseName` |
| 单位可达 | **0 / 2,204** 个 `TUniteAuSolDescriptor`（反向祖先闭包=恰好这 39 个节点）；T-34 三型也 0 |
| 共享 | 节点 DAG 4 个多父节点（#114519×5、#114541×4、#114560×2、#114562×2）；gfx 的 #102977/#102978 各 375 holder + 树 #114513 = 入度 376 |
| 与 TGfxDescriptorAnimation | 38 个值里 36 个只属本树（FastAccesKey=KEY 占位）、2 个 STAND 共用；20 个 distinct clip，全是 holder 46 个 clip 的子集 |
| 最大坑 | 不是单位动画入口；#102977/#102978 是 holder 高共享对象；DAG 克隆要保留共享；IAStates 是单个 bit 而非自由掩码 |

## 1. 对象图里的位置

```text
【现行步兵 GDC 动画链——与本树无关，不要混】
Unit_CHI_85_Riflemen #18880
 └ Modules['GroupeCombat'] → TGroupeCombatModuleDescriptor #35973
    └ Behaviour → TUniteBehaviourDescriptor #48544
       └ AnimationFastAccessor → TUnite_Gdc_AnimationFastAccessor #61446
          └ ResourceAnimationHolder → TMultipleResourceAnimationMapHolder #82687
             └ ResourceAnimationsList[1] → TResourceAnimationMapHolder #95221
                └ ResourceAnimations : MapList
                   t_stand → TGfxDescriptorAnimation #102977 ─FastAccesKey→ #108562 {STAND, TOP}
                   b_stand → TGfxDescriptorAnimation #102978 ─FastAccesKey→ #108563 {STAND, BOTTOM}
                   …（70,598 条）

【本类：一棵完全独立的树（0 单位可达；无字段引用；仅 root 在 TOPO）】
TDepictionAnimationTreeNode #114509  (top=True；无 IAStates；无 Animations；Childs[4])
 ├─ #114510  IA=1         Animations [mort_balle T, mort_balle B]
 ├─ #114511  IA=1024      Animations [accroupi T, accroupi B]
 ├─ #114512  IA=16777216  Animations 无；Childs[4] → course 四向
 └─ #114513  IA=8388608   Animations [#102977, #102978] ← 与上面的 holder 表共用 STAND T/B
       ├─ #114527（组）→ #114550（组）→ hit 三态；#114551 → stand_vise → fire 等
       └─ #114528  IA=16384 → look_around T/B

重叠点只有：TDepictionAnimationTreeNode #114513 ─Animations→ #102977 / #102978
                          ↑ 同一 gfx 也各被 375 个 TResourceAnimationMapHolder 引用
```

- **不是模块、不是 accessor、不是 MapList**：本类没有 `ControllerName`，不在 `Modules` 里，也没有任何 `AnimationFastAccessor` 字段指向它。
- **全库没有任何其它类/字段指向它**（NDF 的 PROP 不携带目标类型；依据=无外部 ObjectReference 入边 + 375 类无 animation-tree 候选属性名）；见 §6.3。它与现行动画链的唯一交点是两个共享 gfx（#102977/#102978）。
- **T-34 不用**：`Unit_T34_85M #19914` 的 295 个可达对象里本类 0 个；事实上全部 2,204 个地面单位都到不了本类。

## 2. 全库数据画像（39）

### 2.1 类声明与填充

`data/reports/schema_reference.json` → `TDepictionAnimationTreeNode`：`objects=39`，3 个属性，与本轮从 `data/ndf/everything.ndfbin` 的重算逐项一致。

| 属性 | 类型 | 填充 | 说明 |
|---|---|---:|---|
| `Childs` | `List`（→ `TDepictionAnimationTreeNode`） | **19 / 39**（48.7%） | 子节点列表；字段名即 `Childs`（少 e） |
| `Animations` | `List`（→ `TGfxDescriptorAnimation`） | **30 / 39**（76.9%） | 1 条或 2 条；TOP / TOP+BOTTOM |
| `IAStates` | `UInt32` | **32 / 39**（82.1%） | 单 bit 状态标签；17 个不同值 |

- 类索引 **295**；属性 id **1628 Childs、1629 Animations、1630 IAStates**；**无** `ClassNameForDebug`、**无** `_ShortDatabaseName`。39 个实例全部匿名。
- 实例属性组合（39）：**仅 Childs ×7**（分组节点）、**三字段全有 ×10**、**Childs+IAStates ×2**、**Animations+IAStates ×20**（动作叶）。无空列表、无第 4 个属性、无越界属性。
- 39 个 id（升序，不连续）：114509–114516（8）、114519–114520（2）、114523–114529（7）、114536–114539（4）、114541（1）、114550–114551（2）、114559–114563（5）、114565–114568（4）、114573–114574（2）、114578–114581（4）。
- **id 批次**：114509–114585 连续 77 个 id **恰好** = 39 个 tree 节点 + 36 个 tree-only gfx + 2 个 key（#114534/#114535），三类交错；114495–114508 是 14 个 `*_COWERING` 的 `TGdcFastAccessKey`（供 G4 孤叶 gfx 114416–114429），114586 起是 `TCosmeticMovementSoundOperatorDesc`。强烈提示是一次生成的一整批后期数据。

### 2.2 全部 39 个节点（id / IAStates / Animations / Childs）

`T`=TOP `#108520`、`B`=BOTTOM `#108522`；括号内是 clip 名（`GameData:/Assets/3D/Units/Common/<名>.Ase2NdfBin` 的 stem）。

| 节点 | IAStates | Animations（gfx # + clip + 层） | Childs |
|---|---:|---|---|
| #114509 | - | - | 114510,114511,114512,114513 |
| #114510 | 1 | 114517(Fusilier_mort_balle,T) 114518(Fusilier_mort_balle,B) | 114514,114515,114516 |
| #114511 | 1024 | 114521(Fusilier_accroupi,T) 114522(Fusilier_accroupi,B) | 114519,114520 |
| #114512 | 16777216 | - | 114523,114524,114525,114526 |
| #114513 | 8388608 | 102977(Fusilier_stand,T) 102978(Fusilier_stand,B) | 114527,114528 |
| #114514 | 65536 | - | 114529 |
| #114515 | 262144 | 114530(Fusilier_mort_balle_dos,T) 114531(Fusilier_mort_balle_dos,B) | - |
| #114516 | 32768 | 114532(Fusilier_mort_balle_violente,T) 114533(Fusilier_mort_balle_violente,B) | - |
| #114519 | - | - | 114536,114537,114538 |
| #114520 | 4194304 | 114540(Fusilier_stand_vise,T) | 114539 |
| #114523 | 1048576 | 114542(Fusilier_course_gauche,T) 114543(Fusilier_course_gauche,B) | 114519,114541 |
| #114524 | 524288 | 114544(Fusilier_course_droite,T) 114545(Fusilier_course_droite,B) | 114519,114541 |
| #114525 | 2097152 | 114546(Fusilier_course_arriere,T) 114547(Fusilier_course_arriere,B) | 114519,114541 |
| #114526 | 16777216 | 114548(Fusilier_course,T) 114549(Fusilier_course,B) | 114519,114541 |
| #114527 | - | - | 114550,114551 |
| #114528 | 16384 | 114552(Fusilier_look_around,T) 114553(Fusilier_look_around,B) | - |
| #114529 | 262144 | 114554(Fusilier_mort_explosion_dos,T) 114555(Fusilier_mort_explosion_dos,B) | - |
| #114536 | 262144 | 114556(Fusilier_hit_dos,T) | - |
| #114537 | 65536 | 114557(Fusilier_hit_explosion,T) | - |
| #114538 | 8 | 114558(Fusilier_hit,T) | - |
| #114539 | - | - | 114559,114560,114561,114562 |
| #114541 | 4194304 | 114564(Fusilier_course_vise,T) | 114563 |
| #114550 | - | - | 114565,114566,114567 |
| #114551 | 4194304 | 114540(Fusilier_stand_vise,T) 114569(Fusilier_stand_vise,B) | 114568 |
| #114559 | 32 | 114570(Fusilier_tir_accroupi,T) | - |
| #114560 | 4096 | 114571(Fusilier_grenade,T) | - |
| #114561 | 8192 | 114570(Fusilier_tir_accroupi,T) | - |
| #114562 | 16 | 114572(Fusilier_recharge,T) | - |
| #114563 | - | - | 114573,114560,114574,114562 |
| #114565 | 262144 | 114556(Fusilier_hit_dos,T) 114575(Fusilier_hit_dos,B) | - |
| #114566 | 65536 | 114557(Fusilier_hit_explosion,T) 114576(Fusilier_hit_explosion,B) | - |
| #114567 | 8 | 114558(Fusilier_hit,T) 114577(Fusilier_hit,B) | - |
| #114568 | - | - | 114578,114579,114580,114581 |
| #114573 | 32 | 114582(Fusilier_tir,T) | - |
| #114574 | 8192 | 114582(Fusilier_tir,T) | - |
| #114578 | 32 | 114582(Fusilier_tir,T) 114583(Fusilier_tir,B) | - |
| #114579 | 4096 | 114571(Fusilier_grenade,T) 114584(Fusilier_grenade,B) | - |
| #114580 | 8192 | 114582(Fusilier_tir,T) 114583(Fusilier_tir,B) | - |
| #114581 | 16 | 114572(Fusilier_recharge,T) 114585(Fusilier_recharge,B) | - |

### 2.3 树 / DAG 形状

```text
#114509 (根, TOPO top=True; 无 IA / 无 Anim)
├─ #114510 [1 死亡] Anim mort_balle T+B
│  ├─ #114514 [65536] (组，无 Anim)
│  │  └─ #114529 [262144] Anim mort_explosion_dos T+B
│  ├─ #114515 [262144] Anim mort_balle_dos T+B
│  └─ #114516 [32768] Anim mort_balle_violente T+B
├─ #114511 [1024 蹲] Anim accroupi T+B
│  ├─ #114519 [组，共享×5] → #114536 [262144] hit_dos TOP / #114537 [65536] hit_explosion TOP / #114538 [8] hit TOP
│  └─ #114520 [4194304 瞄准] Anim stand_vise TOP
│     └─ #114539 [组] → #114559 [32] tir_accroupi TOP | #114560 [4096] grenade TOP | #114561 [8192] tir_accroupi TOP | #114562 [16] recharge TOP
├─ #114512 [16777216 移动] (组)
│  ├─ #114523 [1048576 左] course_gauche T+B → #114519 (复用), #114541 [4194304] course_vise TOP
│  ├─ #114524 [524288 右]  course_droite T+B → #114519, #114541
│  ├─ #114525 [2097152 后] course_arriere T+B → #114519, #114541
│  └─ #114526 [16777216 前] course T+B → #114519, #114541
│       （#114541 → #114563 [组] → #114573 [32] tir TOP | #114560 [4096] grenade TOP(复用) | #114574 [8192] tir TOP | #114562 [16] recharge TOP(复用)）
└─ #114513 [8388608 站] Anim stand T+B (#102977/#102978 与 holder 共享)
   ├─ #114527 [组]
   │  ├─ #114550 [组] → #114565 [262144] hit_dos T+B / #114566 [65536] hit_explosion T+B / #114567 [8] hit T+B
   │  └─ #114551 [4194304] stand_vise T+B (#114540 + #114569) → #114568 [组] → #114578 [32] tir T+B | #114579 [4096] grenade T+B | #114580 [8192] tir T+B | #114581 [16] recharge T+B
   └─ #114528 [16384] look_around T+B
```

- **深度（从 root BFS）**：0:1、1:4、2:11、3:8、4:9、5:6；最长 root→leaf 5 条边；**46 条 root→leaf 完整路径**；**无环**。
- **共享节点（DAG 证据）**：#114519 有 **5 父**（114511,114523,114524,114525,114526）；#114541 **4 父**（114523–114526）；#114560 **2 父**（114539,114563）；#114562 **2 父**（114539,114563）。47 条 Childs 边 → 38 个 distinct 目标，冗余 9 条。其余 34 节点入度 1，root 入度 0。
- **结构角色**：仅 Childs 的分组节点 **7** 个（114509,114519,114527,114539,114550,114563,114568）；Childs+IAStates 无 Animations **2** 个（#114512, #114514）；三字段全有 **10** 个；动作叶（Animations+IAStates）**20** 个。没有「无属性」节点，也没有空 List。

### 2.4 IAStates 的 17 个值（全是单个 2 的幂）

| 值 | bit | 节点数 | 节点 | 挂的 clip（distinct） |
|---:|---:|---:|---|---|
| 1 | 2^0 | 1 | #114510 | Fusilier_mort_balle |
| 8 | 2^3 | 2 | #114538,#114567 | Fusilier_hit |
| 16 | 2^4 | 2 | #114562,#114581 | Fusilier_recharge |
| 32 | 2^5 | 3 | #114559,#114573,#114578 | Fusilier_tir、Fusilier_tir_accroupi |
| 1024 | 2^10 | 1 | #114511 | Fusilier_accroupi |
| 4096 | 2^12 | 2 | #114560,#114579 | Fusilier_grenade |
| 8192 | 2^13 | 3 | #114561,#114574,#114580 | Fusilier_tir、Fusilier_tir_accroupi |
| 16384 | 2^14 | 1 | #114528 | Fusilier_look_around |
| 32768 | 2^15 | 1 | #114516 | Fusilier_mort_balle_violente |
| 65536 | 2^16 | 3 | #114514,#114537,#114566 | Fusilier_hit_explosion |
| 262144 | 2^18 | 4 | #114515,#114529,#114536,#114565 | Fusilier_hit_dos、Fusilier_mort_balle_dos、Fusilier_mort_explosion_dos |
| 524288 | 2^19 | 1 | #114524 | Fusilier_course_droite |
| 1048576 | 2^20 | 1 | #114523 | Fusilier_course_gauche |
| 2097152 | 2^21 | 1 | #114525 | Fusilier_course_arriere |
| 4194304 | 2^22 | 3 | #114520,#114541,#114551 | Fusilier_course_vise、Fusilier_stand_vise |
| 8388608 | 2^23 | 1 | #114513 | Fusilier_stand |
| 16777216 | 2^24 | 2 | #114512,#114526 | Fusilier_course |

- **缺字段 7 个**（全部是仅 Childs 的分组节点）：#114509、#114519、#114527、#114539、#114550、#114563、#114568。未用的 bit：1,2,6,7,8,9,11,17。
- 没有一个值是组合（如 9、4097、4194312）；也没有 0。

### 2.5 Animations 的形态

- 30 个节点 / **49 条边** / 38 个 distinct gfx。长度：**1×11、2×19**。
  - 长度 1（11 节点）：#114520、#114536、#114537、#114538、#114541、#114559、#114560、#114561、#114562、#114573、#114574 —— 唯一一项 Mask **全是 #108520(TOP)**。
  - 长度 2（19 节点）：首项 **#108520(TOP)**、次项 **#108522(BOTTOM)**；无一例外（不是按目标对象 id 排序，而是固定层序）。
  - **没有 BOTTOM-only、没有第三个槽位、没有其它 Mask、没有 ForceDuree**。
- 目标引用次数：29×1、8×2、**1×4**（#114582 Fusilier_tir TOP 被 #114573/#114574/#114578/#114580 引用）。8 个被 2 个节点用：#114540、#114556、#114557、#114558、#114570、#114571、#114572、#114583。

### 2.6 38 个 gfx 目标（全表）

`holder` = 同一个 gfx 还被多少个 `TResourceAnimationMapHolder` 引用；`树端` = 被多少个 tree 节点的 Animations 引用。

| gfx | clip | 层 | PlayInLoop | FastAccesKey Key/Mask | holder | 树端 | 树端节点 |
|---|---|---|---:|---|---:|---:|---|
| #102977 | Fusilier_stand | T | True | STAND/TOP | 375 | 1 | 114513 |
| #102978 | Fusilier_stand | B | True | STAND/BOTTOM | 375 | 1 | 114513 |
| #114517 | Fusilier_mort_balle | T | 缺省 | KEY/TOP | 0 | 1 | 114510 |
| #114518 | Fusilier_mort_balle | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114510 |
| #114521 | Fusilier_accroupi | T | True | KEY/TOP | 0 | 1 | 114511 |
| #114522 | Fusilier_accroupi | B | True | KEY/BOTTOM | 0 | 1 | 114511 |
| #114530 | Fusilier_mort_balle_dos | T | 缺省 | KEY/TOP | 0 | 1 | 114515 |
| #114531 | Fusilier_mort_balle_dos | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114515 |
| #114532 | Fusilier_mort_balle_violente | T | 缺省 | KEY/TOP | 0 | 1 | 114516 |
| #114533 | Fusilier_mort_balle_violente | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114516 |
| #114540 | Fusilier_stand_vise | T | True | KEY/TOP | 0 | 2 | 114520,114551 |
| #114542 | Fusilier_course_gauche | T | 缺省 | KEY/TOP | 0 | 1 | 114523 |
| #114543 | Fusilier_course_gauche | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114523 |
| #114544 | Fusilier_course_droite | T | 缺省 | KEY/TOP | 0 | 1 | 114524 |
| #114545 | Fusilier_course_droite | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114524 |
| #114546 | Fusilier_course_arriere | T | True | KEY/TOP | 0 | 1 | 114525 |
| #114547 | Fusilier_course_arriere | B | True | KEY/BOTTOM | 0 | 1 | 114525 |
| #114548 | Fusilier_course | T | True | KEY/TOP | 0 | 1 | 114526 |
| #114549 | Fusilier_course | B | True | KEY/BOTTOM | 0 | 1 | 114526 |
| #114552 | Fusilier_look_around | T | 缺省 | KEY/TOP | 0 | 1 | 114528 |
| #114553 | Fusilier_look_around | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114528 |
| #114554 | Fusilier_mort_explosion_dos | T | 缺省 | KEY/TOP | 0 | 1 | 114529 |
| #114555 | Fusilier_mort_explosion_dos | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114529 |
| #114556 | Fusilier_hit_dos | T | 缺省 | KEY/TOP | 0 | 2 | 114536,114565 |
| #114557 | Fusilier_hit_explosion | T | 缺省 | KEY/TOP | 0 | 2 | 114537,114566 |
| #114558 | Fusilier_hit | T | 缺省 | KEY/TOP | 0 | 2 | 114538,114567 |
| #114564 | Fusilier_course_vise | T | True | KEY/TOP | 0 | 1 | 114541 |
| #114569 | Fusilier_stand_vise | B | True | KEY/BOTTOM | 0 | 1 | 114551 |
| #114570 | Fusilier_tir_accroupi | T | 缺省 | KEY/TOP | 0 | 2 | 114559,114561 |
| #114571 | Fusilier_grenade | T | 缺省 | KEY/TOP | 0 | 2 | 114560,114579 |
| #114572 | Fusilier_recharge | T | 缺省 | KEY/TOP | 0 | 2 | 114562,114581 |
| #114575 | Fusilier_hit_dos | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114565 |
| #114576 | Fusilier_hit_explosion | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114566 |
| #114577 | Fusilier_hit | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114567 |
| #114582 | Fusilier_tir | T | 缺省 | KEY/TOP | 0 | 4 | 114573,114574,114578,114580 |
| #114583 | Fusilier_tir | B | 缺省 | KEY/BOTTOM | 0 | 2 | 114578,114580 |
| #114584 | Fusilier_grenade | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114579 |
| #114585 | Fusilier_recharge | B | 缺省 | KEY/BOTTOM | 0 | 1 | 114581 |

- 38 个目标里：**36 个 tree-only**（holder 入边 0），**2 个 holder 共享**（#102977/#102978，各 375）。
- 38 个目标的其它字段：`UsefulnessMask` 38/38 = **81920**；`ForceDuree` **0/38**；`PlayInLoop=True` **11 个**（#102977,#102978,#114521,#114522,#114540,#114546–#114549,#114564,#114569）；字段数 27×4 + 11×5；Mask 只有 #108520/#108522；FileName 20 种；FastAccesKey 除两个 STAND 外全是 **KEY**（#114534 TOP ×19 / #114535 BOTTOM ×17，无 Variant/Version）。

## 3. 三个声明属性逐条

### 3.1 `Childs` — List → TDepictionAnimationTreeNode（19/39）

- **含义**：子状态列表；字段拼写就是 `Childs`（少 e）。每项是 `(对象 id, 类 id)` 的 ObjectReference，**class tag 96/96 全对**。没有 Childs 的 20 个节点是动作叶。
- **典型**：长度 1×4、2×7、3×3、4×5，共 47 条 → 38 个 distinct。多父 4 个（见 §2.3）；其余入度 1；root 入度 0。
- **怎么改**：整树克隆必须先做 39 个旧→新映射、4 个共享节点只 clone 一次再重指；只摘一枝也要连祖先一起 clone。列表顺序是否优先级未测，不要重排。别误以为按 IAStates 排序（例如 #114520 只有 1 个子节点 #114539）。

### 3.2 `Animations` — List → TGfxDescriptorAnimation（30/39）

- **含义**：该节点要应用的动画片段。形态只有 **`[TOP]`** 与 **`[TOP, BOTTOM]`**：首项 Mask 恒 #108520（上半身）、次项恒 #108522（下半身）；无 BOTTOM-only、无第三项；没有 ForceDuree。
- **典型**：30 节点 / 49 边 → 38 个 distinct gfx；29×1、8×2、#114582×4；11 个节点仅 TOP（列表见 §2.5）。示例：#114513=[#102977,#102978]；#114565=[#114556,#114575]；#114536=[#114556]；#114578=[#114582,#114583]；#114573=[#114582]。
- **怎么改**：保持 TOP→BOTTOM 顺序；不要造 BOTTOM-only。换片段要 clone 目标 gfx；#102977/#102978 绝对不能原地改（各 375 holder + 树 1 = 376 入边）。tree-only 36 个 gfx 用 KEY 占位键，不是真实状态键。

### 3.3 `IAStates` — UInt32（32/39）

- **含义**：AI 状态位标签（IA 在该库 = AI，如 `TIAStratModuleDescriptor`）。值全是**单个 2 的幂**：17 种，bit0,3,4,5,10,12–16,18–24；7 个节点缺（均为仅 Childs 的分组节点：114509,114519,114527,114539,114550,114563,114568）。
- **典型**：见 §2.4 全表；出现次数 1×1、8×2、16×2、32×3、1024×1、4096×2、8192×3、16384×1、32768×1、65536×3、262144×4、524288×1、1048576×1、2097152×1、4194304×3、8388608×1、16777216×2。
- **怎么改**：不要造组合值（9、32|8192 等从未出现）；不要做扁平 value→clip 表（同一值在不同枝挂不同 clip）。改状态前先确认匹配规则（未测）。缺省仅见分组节点。

## 4. 语义推断（无源码、未实测，全部是推测）

> 证据只是「结构 + 挂在同节点的 clip 文件名」。没有任何字段名/枚举名/调用点来自 schema、STRG、TRAN、RTTI 或引擎反编译。**不要把这些推断当官方状态名。**

### 4.1 状态位 ↔ clip 的「按文件名反推」

| IAStates | 挂的 clip 名 | 反推含义（非官方） |
|---:|---|---|
| 1 | mort_balle | 被枪弹击毙 |
| 8 | hit | 中弹（一般） |
| 16 | recharge | 换弹 |
| 32 | tir / tir_accroupi | 开火 A |
| 1024 | accroupi | 蹲姿 |
| 4096 | grenade | 投手榴弹 |
| 8192 | tir / tir_accroupi | 开火 B（clip 同 32，区别未知） |
| 16384 | look_around | 张望 |
| 32768 | mort_balle_violente | 「剧烈」枪弹死亡（文件名） |
| 65536 | hit_explosion | 爆炸命中 |
| 262144 | hit_dos / mort_balle_dos / mort_explosion_dos | 「dos」=背后 |
| 524288 | course_droite | 向右跑 |
| 1048576 | course_gauche | 向左跑 |
| 2097152 | course_arriere | 向后跑 |
| 4194304 | stand_vise / course_vise | 瞄准/举枪 |
| 8388608 | stand | 站立 |
| 16777216 | course | 向前跑（也挂在 #114512 这个无 Anim 的移动枝头） |

### 4.2 最合理的用法（假设）

1. **根是分发点**：#114509 没有 IA / 没有 Anim，只有 4 个子枝：死亡(1)、蹲(1024)、移动(16777216)、站(8388608)。这 4 个像最高层姿态/局面。
2. **每层按当前 IA 状态位的子节点下钻**：如在站立枝 #114513 下，#114551 的 IA=4194304 → stand_vise；它的子 #114568 → 再按 32/4096/8192/16 选择开火/手雷/换弹。
3. **未写 IA 的节点是纯分组**（7 个）；它们只是把层级展开，不另给状态。（如 #114513→#114527→#114550→hit 三态；#114526→#114541→#114563→fire 四态。）
4. **Animations 像「分层槽位」**：站立/死亡枝给 TOP+BOTTOM；蹲枝、移动枝的动作叶只给 TOP。最自然的解释是：子节点只覆盖它列出的层，腿保持上级的 accroupi / course 循环。这一条是结构推断，**未实测**。
5. **同一 IA 值出现在不同枝**（8 出现 2 节点、32 出现 3、262144 出现 4；32 与 8192 挂同一 tir clip）说明它不是全局唯一的 flat 枚举键，而是「在某父枝上下文里的条件」：262144 在死亡枝是 mort_balle_dos / mort_explosion_dos，在站/蹲/移动枝是 hit_dos；4194304 在站枝是 stand_vise，在移动枝是 course_vise。因此运行时必须沿树/上下文找，而不能只按 IAStates 查表（推断）。
6. **为什么** tree-only 的 36 个 gfx 全是 `Key=KEY` 占位：很可能这套树只吃直接对象指针（Animations → gfx），不靠 FastAccesKey；但运行时若仍读 gfx.FastAccesKey，KEY 会命中什么未知。仅 2 个 STAND gfx 与 holder 共享，可能是为了复用原版 `t_stand/b_stand` 的对象。

### 4.3 为什么孤立？（候选解释，均未证）

- 旧版步兵 AI 状态动画系统被 GDC `AnimationFastAccessor → holder → gfx` 链取代；本树是**遗留/未完成/被裁的替代实现**。
- 或生成器/编辑器导出的**原型批次**（连号 77 个对象 + 36 个重复 gfx + KEY 占位），从未接线。
- 或引擎按类/固定 id 扫 TOPO root（静态数据里看不到），但没有任何字段提示——这只能靠实验（T-DATN-01/02）。
- 可确定的是：**它没有从任何单位/模块/模板/ObjectReference 路径可达**；全库也没有其它类/字段指向它，375 类属性名里没有 animation-tree 候选槽位（PROP 不带目标类型，不能排除隐藏的未用字段）。

## 5. 典型样本（全字段）

### 5.1 根 #114509
```
TDepictionAnimationTreeNode #114509   (top=True；TOPO 成员；无 EXPR 路径)
  Childs = [ #114510, #114511, #114512, #114513 ]
  （无 IAStates、无 Animations、无 ClassNameForDebug）
```
- 是 39 个中唯一在 TOPO 的；没有 ObjectReference 入边。

### 5.2 站立主干（最完整、带共享）
```
#114513  IAStates=8388608  Childs=[#114527,#114528]  Animations=[#102977,#102978]
   #102977: UsefulnessMask=81920; FileName=.../Fusilier_stand.Ase2NdfBin; PlayInLoop=True;
            Mask=#108520(TOP); FastAccesKey=#108562 {STAND, TOP}       ← 375 holder 也引用
   #102978: UsefulnessMask=81920; FileName=.../Fusilier_stand.Ase2NdfBin; PlayInLoop=True;
            Mask=#108522(BOTTOM); FastAccesKey=#108563 {STAND, BOTTOM}  ← 375 holder 也引用
#114527  (无 IA/Anim) Childs=[#114550,#114551]
#114551  IAStates=4194304 Childs=[#114568] Animations=[#114540,#114569]
   #114540: .../Fusilier_stand_vise.Ase2NdfBin; PlayInLoop=True; Mask #108520; FastAccesKey #114534 {KEY,TOP}
   #114569: .../Fusilier_stand_vise.Ase2NdfBin; PlayInLoop=True; Mask #108522; FastAccesKey #114535 {KEY,BOTTOM}
#114568  Childs=[#114578,#114579,#114580,#114581]
#114578  IAStates=32 Childs=None Animations=[#114582,#114583]
   #114582: .../Fusilier_tir.Ase2NdfBin; Mask #108520; FastAccesKey #114534 {KEY,TOP}        （4 个节点共用）
   #114583: .../Fusilier_tir.Ase2NdfBin; Mask #108522; FastAccesKey #114535 {KEY,BOTTOM}     （2 个节点共用）
```

### 5.3 蹲姿开火（只有 TOP）与移动开火
```
#114511 IAStates=1024 Animations=[#114521,#114522] (accroupi T/B, PlayInLoop=True) Childs=[#114519,#114520]
#114520 IAStates=4194304 Animations=[#114540] (stand_vise TOP) Childs=[#114539]
#114539 Childs=[#114559,#114560,#114561,#114562]
#114559 IAStates=32   Animations=[#114570 Fusilier_tir_accroupi TOP]      ← 只有上半身
#114560 IAStates=4096 Animations=[#114571 Fusilier_grenade TOP]          ← 2 父共享
#114561 IAStates=8192 Animations=[#114570 Fusilier_tir_accroupi TOP]     （与 32 同 clip）
#114562 IAStates=16   Animations=[#114572 Fusilier_recharge TOP]         ← 2 父共享

#114526 IAStates=16777216 Animations=[#114548,#114549] (course T/B, PlayInLoop=True) Childs=[#114519,#114541]
#114541 IAStates=4194304 Animations=[#114564 course_vise TOP, PlayInLoop=True] Childs=[#114563]
#114563 Childs=[#114573,#114560,#114574,#114562]
#114573 IAStates=32   Animations=[#114582 tir TOP]     ← 单上层（腿继续跑）
#114574 IAStates=8192 Animations=[#114582 tir TOP]
```

### 5.4 死亡枝
```
#114510 IAStates=1 Animations=[#114517,#114518] (mort_balle T/B) Childs=[#114514,#114515,#114516]
#114514 IAStates=65536 (无 Anim) Childs=[#114529]
#114529 IAStates=262144 Animations=[#114554,#114555] (mort_explosion_dos T/B)
#114515 IAStates=262144 Animations=[#114530,#114531] (mort_balle_dos T/B)
#114516 IAStates=32768  Animations=[#114532,#114533] (mort_balle_violente T/B)
```

### 5.5 被多次复用的 gfx
- `#114582` Fusilier_tir TOP（KEY/TOP，不循环）被 4 个节点引用：#114573、#114574、#114578、#114580。
- `#114556` hit_dos TOP -> #114536（蹲枝）+ #114565（站枝）；`#114557` hit_explosion TOP -> #114537 + #114566；`#114558` hit TOP -> #114538 + #114567。
- `#114540` stand_vise TOP -> #114520（蹲）+ #114551（站）；`#114571` grenade TOP -> #114560 + #114579；`#114572` recharge TOP -> #114562 + #114581。

## 6. 引用 / 入边 / 可达性 / 序列化登记

### 6.1 出边
- **96 条 ObjectReference** = 47 Childs（→ 38 distinct 节点）+ 49 Animations（→ 38 distinct gfx）；96/96 的类 tag 与目标对象 class 一致。
- 属性只有 3 个 List/UInt32；**没有字符串字段**（所以无名字、无文件名）。

### 6.2 入边（全库递归扫，含 List/MapList/Map key）
- 指向本类的入边 **47 条 / 19 个源对象，全部是 `Childs` 且源全是本类**。其它类/字段 **0 条**。
- 入度：0×1（#114509）、1×34、2×2（#114560,#114562）、4×1（#114541）、5×1（#114519）。
- **反向 BFS 的祖先闭包 = 恰好 39 个 TDepictionAnimationTreeNode**：没有任何单位、模块、模板、holder、gfx 能到它。→ **0/2,204** 个 `TUniteAuSolDescriptor`（T-34 也没有）。
- 与 TGfxDescriptorAnimation 相反：gfx 的 holder 入边有 70,598 条、单位可达 1,122 个；本类是彻底孤立。

### 6.3 是否存在能接它的字段
- `schema_reference.json` 375 类全扫：只有本类自己声明 `Childs`/`Animations`/`IAStates`；**全库没有其它类/字段指向 TDepictionAnimationTreeNode**（由入边扫描证明）。NDF 的 PROP 只有属性名+所属类、不携带目标类型，所以**不能从元数据证明「不存在未用的可接字段」**；能说的只是属性名里没有 animation-tree 候选槽位。
- 全库里能通向单位步兵动画 accessor 的字段只有：`TUniteBehaviourDescriptor.AnimationFastAccessor`（372/372）、`TCosmeticSkeletalAnimationOperatorDesc.AnimationFastAccessor`（27/27）；另有 `TMountedWeaponDescriptor.AnimateOnlyOneSoldier`（1826/4986）。前两者通向 `TUnite_Gdc_AnimationFastAccessor`，不是本类。其余名里带 Animation/Anim 的字段（`TAmmunition.TempsAnimation`、`TStrategicActionConstantsDescriptor.EffetActionStratSurBattleGroup_VitesseAnimation`、鼠标光标 `TMouseCursorAnimation` 等）与本类无关；全库没有 animation-tree 字段。
- 想靠现有 NDF 字段把本树「接回」单位：**做不到**（没有可用的槽位）。

### 6.4 TOPO / EXPR / IMPR
| 登记 | 结果 |
|---|---|
| TOPO（`n.top_objects`，30,258 个 id） | **仅 #114509**（top=True）；其它 38 个 top=False |
| EXPR 导出（15,874 条唯一路径，`(token, oid, count, rel offsets)` 解析） | **0 条**指向本类任何 id → root 没有名字。全库唯一含 Animation 的导出名是 `…/DepictionOperator_SkeletalAnimation_Default_Object`（#94255，`TCosmeticSkeletalAnimationOperatorDesc`，与本类无关） |
| IMPR | 本类 id 字节 0 命中 |
| 原始 u32 命中 | root 只在 TOPO 出现 1 次；其它节点=自身 Childs 入边数（如 #114519×5、#114541×4）；无额外登记 |
| 类名/字段名字符串 | `STRG`、`TRAN` 里搜不到 `AnimationTreeNode`/`DepictionAnimation`/`IAStates` 字样（类名只存在于 CLAS 段；TRAN 里唯一含 Animation 的导出名与本类无关） |

> 结论：**0 条 ObjectReference 入边 + 0 条 EXPR 路径 + root 唯一在 TOPO**。这意味着它被当成一个「顶层 NDF 对象」序列化过（和全库 30,258 个 top 一样），但没有名字、没有字段可找；引擎是否在加载时枚举 TOPO 未知。

## 7. 与 TGfxDescriptorAnimation 的关系

| | 数量 | 说明 |
|---|---:|---|
| 被 tree 引用的 gfx | **38** | 30 节点 / 49 条 Animations |
| 只被 tree 用 | **36** | FastAccesKey = #114534(KEY/TOP)×19 或 #114535(KEY/BOTTOM)×17；0 个 holder |
| tree + holder 共用 | **2** | #102977/#102978（STAND/TOP、BOTTOM），各 375 holder + 树 #114513 = 376 入边 |
| tree 用到的 FileName | **20** distinct | 全是 `GameData:/Assets/3D/Units/Common/Fusilier_*.Ase2NdfBin`，全部在 holder 的 46 个 clip 内 |

- **这些 gfx 与 holder 链的等价副本**：把 36 个 tree-only gfx 按 `(FileName, Mask, PlayInLoop)` 在 holder-used gfx 中找，18 个 clip 名能找到一个同签名对象（例如 tree #114547 course_arriere BOTTOM True ↔ holder 多个同名同层 True）。**例外**：`Fusilier_course_gauche` / `Fusilier_course_droite` 的 4 个 tree-only gfx（#114542–114545）**PlayInLoop 缺省**，而 holder 链同 clip 的 6 个 gfx 全 True（#102943–102946、#114372–114375、#114388–114391）。此外，Fusilier_stand 的 2 个 gfx 直接是 holder 的共享对象，而不是 tree-only 副本。
- **FastAccesKey 占位**：36 个 tree-only gfx 的 Key 全是 `KEY`（不是有意义的动画状态键；holder 链未见 KEY 被 map 使用；#114534/#114535 只被这 36 个 gfx 引用）。2 个共享 STAND gfx 用的是真实的 STAND 键。
- **Mask / UsefulnessMask / ForceDuree**：38 个目标全是 #108520(TOP)/#108522(BOTTOM)，UsefulnessMask 全 81920，无 ForceDuree；与 holder 用 gfx 同一套 Mask/用途位。
- **来源说明**：TGfxDescriptorAnimation 深档已确认本类 49 条入边 / 30 节点 / 36 tree-only + 2 共享 / 0 单位；本轮独立重算一致，并补出 TOPO root、DAG 共享、TOP/BOTTOM 槽位、17 个 IA 位、77-id 批次。

## 8. 共享、影响半径、克隆策略

### 8.1 共享
- **节点 DAG**：4 个多父节点（见 §2.3），冗余 9 条边；46 条 root→leaf 路径。
- **gfx 共享**：8 个×2 + #114582×4；跨系统的只有 #102977/#102978（375 holder + 1 tree = 376）。
- **资源层**：Mask #108520（20 distinct gfx / 30 条 TOP 边）、#108522（18 distinct / 19 条 BOTTOM 边）、#108562/#108563（STAND 键）、#114534/#114535（KEY 键）。这些 mask/key 的共享范围远大于本树（mask 被 holder 链 153/150 gfx 用）。
- **影响半径**：改 tree-only gfx/节点 → 只影响本树（而本树 0 单位可达，所以对游戏行为预期 0）；改 #102977/#102978 → 影响 375 holder、372 个 Behaviour 单位；改 mask/key → 影响 holder 链数百 gfx。

### 8.2 克隆策略
- 不改是 0 风险；要改先 clone。**整树克隆**：39 个节点做旧→新 id 映射，4 个共享节点各只克隆一次并重接（不要按父枝逐份复制）；树专用 36 个 gfx + 2 个 KEY 可一起 clone；若保留 #102977/#102978 原指针，则仍共享（改它们字段会波及 holder）——要独立就 clone 它们。
- 工具：`core\ndf_build.clone_object`（按文档原样复制记录并扩 OBJE/CHNK/TOPO；**会自动把 clone 加进 TOPO**，而原版 38 个子节点不是 top——克隆完要按原样修正 TOPO：只留 root clone 在 TOPO）。`core\ndf_edit.py` 可改标量，但列表增删/重接要看 `ndf_build`。
- **不要依赖整单位深克隆**：`core\deep_clone.py` 的 `CLONE_CLASSES` 不含本类、`TGfxDescriptorAnimation`、`TGdcFastAccessKey`；`clone_unit_deep` 不会复制这棵树。克隆不会新增 EXPR 名，也不会获得 `ClassNameForDebug`。

## 9. 怎么用 / 怎么改

1. **只读研究**：`python core\ndf_explore.py class-objs TDepictionAnimationTreeNode --limit 39` 列出 id；从 #114509 沿 `Childs` 走，或查 §2.2 的 39 行表 / §6 的 gfx 表。无名字字段，不能按名查找。
2. **不要当模板**：它不是单位动画链的入口，也不该作为「新增步兵动画」的模板。现行链是 `TUniteBehaviourDescriptor.AnimationFastAccessor → TUnite_Gdc_AnimationFastAccessor → TMultipleResourceAnimationMapHolder → TResourceAnimationMapHolder.ResourceAnimations → TGfxDescriptorAnimation`；要改单位动画改那条链（见 TGfxDescriptorAnimation / TResourceAnimationMapHolder 深档）。
3. **若只是实验/学习**：clone 39 节点（DAG 重映射）+ 树专用 gfx，保留/克隆共享 gfx；用 §2.2、§2.4 的表做读数。别原地改 #102977/#102978。
4. **想启用**：没有已知的字段入口。先做 T-DATN-01（改树专用 gfx 看游戏有无变化）与 T-DATN-02（TOPO 删 root）确认是否真被引擎消费；若确实不被消费，只能停在此处，不要臆造接线。
5. **改值规则**：`IAStates` 用已有单 bit，不要造组合；`Animations` 保持 TOP→BOTTOM 顺序，1 项=只覆盖上半身；`Childs` 保持 DAG 共享语义与分组节点。

## 10. 坑（改前必读）

1. **不是单位动画入口**：0 外部 ObjectReference 入边、0/2,204 单位可达；改树不会影响任何单位动画。别混入现行 GDC 链。
2. **root #114509 在 TOPO 顶层**（39 个中唯一），但**没有 EXPR 名**（15,874 条路径 0 命中）。「0 入边」≠「完全没登记」；top-level 也不证明可达/被消费。
3. **#102977/#102978 高共享**：各 375 holder + 树 #114513 = 376 入边；原地改会波及 372 个步兵班的 stand。必须 clone。
4. **DAG 不是树**：4 个共享节点（#114519 5 父、#114541 4 父、#114560/#114562 各 2 父）；克隆要合并共享；删边会动多枝。
5. **IAStates 不是自由掩码**：17 值全是单 bit（1..2^24 的子集）；7 节点全缺；组合值/0/判等规则均未证。同一个值在不同枝可对应不同 clip，不能做 flat 表。
6. **Animations 只有两种形态**：`[TOP]` 或 `[TOP,BOTTOM]`；没有 BOTTOM-only、没有第三项、没有 ForceDuree。
7. **KEY 是占位**：36 个 tree-only gfx 的 FastAccesKey 是 #114534 / #114535 的 `KEY`（19/17），不是真实状态；别去 holder MapList 找 KEY。
8. **loop 差异**：tree-only 的 course_gauche/droite（#114542–#114545）没有 PlayInLoop，holder 同 clip 全 True；别假设同名 clip 的旗标一致。38 个目标中 11 个 PlayInLoop=True、0 个 ForceDuree。
9. **无名字**：39 个节点 0 个 ClassNameForDebug/_ShortDatabaseName；只能 id/结构定位。类索引 295；属性 id 1628–1630。
10. **id 连号批次**：114509–114585 连续 77 个 = 39 节点 + 36 专用 gfx + 2 KEY；前面 114495–114508 是 G4 COWERING 键；说明是同一批生成，id 顺序不是逻辑顺序。
11. **clone_object 改 TOPO**：原版只有 root 是 top；clone 会把全部新对象加 TOPO，要按原样修正。`deep_clone` 白名单不含本类，整单位深克隆不会复制它。
12. **没有已知的字段可接**：全库没有其它类/字段指向本类（数据层证明）；375 类属性名里也没有 animation-tree 候选槽位（PROP 不带目标类型，不能排除隐藏未用字段）。通向单位动画的 accessor 字段只有 2 个（+ `AnimateOnlyOneSoldier`）。
13. **不能凭感觉下结论**：别说「旧版一定废弃」或「TOPO 里所以活着」；两个方向都需要 T-DATN-01/02。
14. **RTTI 不能当枚举名来源**：只证明类与 evector/refptr traits 存在（re_rtti L5540–5551/5625/5669/9807），没有字段名/状态名/调用点。

## 11. 未知项 / open questions

1. **谁在运行时读它？** 没有 ObjectReference 入边/字段；唯一登记是 root #114509 在 TOPO（无 EXPR 名）。遗留旧 AI 状态动画系统、编辑器导出残留、被裁内容，还是引擎按类/固定 id 扫描 TOPO？
2. **IAStates 的正式枚举名/17 个 bit 的官方名**？反推的名字（mort_balle/hit/recharge/tir/accroupi/grenade/look_around/…/stand/course）没有一处来自 schema、STRG、TRAN、RTTI。缺的 bit 1,2,6,7,8,9,11,17 是什么状态？
3. **匹配规则**：判等、按位与、包含、还是集合？组合值会怎样？为何 32 与 8192 两个 bit 各挂同一个 tir/tir_accroupi clip？
4. **遍历/继承语义**：子节点按什么顺序匹配？命中子后父节点未给的层（只有 TOP）是否沿用？兄弟/共享节点优先级？46 条 root→leaf 路径里到底遍历哪条？
5. **为什么只有 2 个 STAND gfx 与 holder 共享、其余 36 个全是 KEY 占位副本？** 如果运行时按 FastAccesKey 查找，KEY 命中什么？为什么 #114534/#114535 只被树专用 gfx 用？
6. **loop 差异**：course_gauche/droite 树专用 gfx 缺 PlayInLoop（holder 同 clip 全 True）是遗漏、特意的单次播放还是生成器 bug？tree-only gfx 与 holder 同名 clip 是否真的语义等价？
7. **两个 Childs+IAStates 无 Anim 的中间节点**：#114512 的 IA=16777216 与子 #114526 同值；#114514 的 IA=65536 直接走到 #114529 的 262144。是表达 AND/优先级还是历史残迹？为什么只有 7 个无 IA 的分组节点被省略？
8. **为什么只覆盖 Fusilier 的 20 个 clip**（无 crew、无 special/bazooka、无 suppressed/pinned/cowering/stunned/_replace 状态）？针对哪种步兵/是否通用原型？
9. **TOPO 的语义**：root top=True 是加载必需还是导出登记？删掉会崩/有日志吗？无 EXPR 名是否说明从未按名引用过？
10. **怎么接回单位**（若它是活系统）？375 类的属性名里没有 animation-tree 候选槽位（PROP 不带目标类型，不能排除未用字段）；是否引擎硬编码类/资源名？是否需要旧式 AI 状态机/行为树配套？
11. **与 GDC 链的关系**：新旧/并行/废弃？为什么树也用 `TGfxDescriptorAnimation` 当片段？
12. **77-id 连号批次**（39+36+2）紧接 114495–114508 的 14 个 COWERING 键和 G4 gfx：是否同一次未上线内容补丁/生成器产物？
13. **能否重用 holder 链的等价 gfx**（省 36 对象）？共享/Key/loop 差异会不会出问题？
14. **共享子图**是手工复用还是生成器剪枝？蹲枝/移动枝共用同一 hit 组（只 TOP），站立枝的 hit 组是 TOP+BOTTOM —— 「只给 TOP=保留当前下层」的推断成立吗？
15. **其它文件**：本轮只查 everything.ndfbin、EXPR/IMPR/TOPO、re_rtti；其它 .ndfbin、WSD、场景、本地化有没有按 id/类名的入口？未查。
16. **克隆后的 TOPO 语义**：`ndf_build.clone_object` 会把 38 个子节点 clone 也加进 TOPO；多个同类 top 对象会不会被枚举/加载？未知。

## 12. 实验规格（`status` 全为 `not_run`；由 lead 统一测试通道执行；本子 Agent 未启动游戏）

| id | what | 预期 / 判读 |
|---|---|---|
| **T-DATN-01** | 只读之外最直接的孤立验证：备份 `everything.ndfbin` → 只把树专用 gfx #114582（Fusilier_tir TOP，被 #114573/#114574/#114578/#114580 引用、不入 holder）的 FileName 改成 `GameData:/Assets/3D/Units/Common/Fusilier_course.Ase2NdfBin` → 进游戏用含 Fusilier 的对局（如 Unit_CHI_85_Riflemen #18880）看开火动作 + 军械库展示；对照=未改。 | 预期完全无变化（0 单位可达）。若开火/展示 clip 变了 → 存在隐藏的按类/id/TOPO 消费路径，立刻记录。 |
| **T-DATN-02** | TOPO root 是否加载入口：临时 NDF。A=原版；B=把 #114509 从 TOPO 删掉（对象与 Childs 原样）；C=保留 TOPO 但把 #114509.Childs 清空。分别进对局/军械库，看加载、日志、Fusilier 动作。 | B/C 有告警/行为差异 → 引擎启动时枚举/实例化 TOPO root；三者无差 → TOPO 更像导出登记/遗留。 |
| **T-DATN-03** | 整树 DAG 克隆正确性：clone 39 节点 + 36 专用 gfx（可选 2 KEY）+ 共享节点只 clone 一次，用 39 项旧→新映射重接；#114513 的 Animations 改指 clone 的 #102977/#102978。读回：副本 39 节点 / 47 Childs→38 distinct / 49 Animations→38 distinct / 同入度分布与深度；只 root clone 进 TOPO、无新 EXPR、原树不变。 | 预期数值全一致、原版无变化；若多克隆共享节点或子节点意外进 TOPO，说明克隆流程需按 DAG/TOPO 修正。 |
| **T-DATN-04** | IAStates/遍历语义（依赖入口，T-DATN-02 若证明被消费再做）：在克隆 stand 枝上把叶 #114578 的 IAStates 32 → 32\|8192 / 0 / 删；把 #114513 的 IAStates → 0 / 删；看同一动作选哪条 clip。 | 组合值仍触发→按位与/包含；不触发→判等；删 0 后子树继承失效→必需字段；顺便观察兄弟 32/8192 优先级。 |
| **T-DATN-05** | loop 差异与共享隔离：A=clone #114542/#114543（course_gauche T/B，无 PlayInLoop）补 PlayInLoop=True 挂到克隆 #114523 的 Animations，看向左跑是否循环；B=实验副本不 clone 直接改 #102977 的 FileName，确认 372 个单位 stand 一起变（反向确认必须 clone）。 | A 由一次播放变循环（前提：树被消费）；B 大范围改步兵班 stand。破坏性，仅实验副本不要保留。 |

## 13. 证据与来源

### 13.1 本轮实测数字（只读）
- 数据：`everything.ndfbin` 1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 objects / 375 classes / 1,996 props / 30,362 STRG / 15,874 EXPR（唯一）/ 30,258 TOPO。
- 类：index 295；39 实例；ids 见 §2.1；无 `ClassNameForDebug`/`_ShortDatabaseName`；唯一 top=#114509。
- 填充：Childs 19、Animations 30、IAStates 32（与 schema_reference 一致）；属性组合 7/10/2/20。
- 引用：出边 96（47+49），96/96 class tag 对；入边 47 = 19 个本类 Childs 源；反向祖先=39 个节点；0 单位。
- 登记：TOPO 仅 #114509；EXPR 0；IMPR 0；原始 id 命中只来自 TOPO/Childs。
- gfx：38 distinct（36 tree-only + 2 holder 共享）；49 条 = 30 TOP + 19 BOTTOM；Animations 长度 1 的节点 11 个、长度 2 的 19 个（§2.5）；20 FileName；Mask 2 种；PlayInLoop 11；ForceDuree 0。
- 批次：114509–114585 = 77 连号 = 39 + 36 + 2。
- RTTI：`re_rtti.txt` L5540–5551、5625、5669、9807。
- 脚本（只读，未入仓库）：`%TEMP%\animtree_analyze.py`、`animtree_check.py`、`animtree_gfx.py`、`animtree_expr.py`、`animtree_tables.py`。

### 13.2 来源
- `docs/modules/DEEP_PLAN.md` §2（深度档案键）
- `data/reports/schema_reference.json` → TDepictionAnimationTreeNode（objects 39；Childs/Animations/IAStates 19/30/32）＋相邻 TGfxDescriptorAnimation / TGdcFastAccessKey 条目
- `data/ndf/everything.ndfbin`；`core/ndf.py`、`core/ndf_explore.py`、`core/ndf_build.py`、`core/ndf_edit.py`（只读全量重算；%TEMP% 脚本）
- `docs/UNIT_SCHEMA.md` L349（本类 39 / 3 / IAStates, Animations, Childs）；L309 gfx；L314 key
- `docs/NDF_DATA_GRAMMAR.md` §1（ObjectReference / List / MapList / TOPO-EXPR 未完全解析）
- `docs/UNIT_AUTHORING_GUIDE.md` §1.3（严格 schema、无继承、稀疏写、弱类型引用）、§3.7（外观链）、§4.5（先 clone）
- `docs/modules/00-overview.md`、`docs/modules/03-visual.md`（旧浅层：未覆盖本类）
- `docs/modules/deep/TGfxDescriptorAnimation.json/.md`（36 tree-only + 2 共享、root 无入边、0 单位；本轮复核）
- `docs/modules/deep/TGdcFastAccessKey.json/.md`（#114534/#114535 KEY 占位）
- `docs/modules/deep/TDepictionTemplate.json/.md`、`docs/modules/deep/TUnite_Gdc_AnimationFastAccessor.md`（现行链与树无关）
- `docs/modules/deep/TResourceAnimationMapHolder.md`、`TMultipleResourceAnimationMapHolder.md`（70,598 条、36 个 KEY-only gfx、0 单位）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` §Animation（L37–41）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（NDF 概览；无本类）
- `archive/shelved/reverse_engineering/re_rtti.txt` L5540–5551/5625/5669/9807（类 + evector/refptr traits）
- `archive/shelved/docs/COMPONENT_AUDIT.md` L207、`archive/shelved/bigmek_data/schema/component_audit.json`（39 / 3 / 0 documented）
- 检索记录：WGRD-Mod-Toolkit / rd_mod 源码 grep `DepictionAnimationTreeNode` / `IAStates` → 0；web_search（TDepictionAnimationTreeNode、DepictionAnimationTreeNode、IAStates、Eugen NDF animation tree）无相关命中；看过 dreamfarer/WARNO-DATA 的 data dictionary（WARNO 后续作品，无此字段，不作红龙证据）。
