# TStrategicActionConstantsDescriptor · 战略行动常量描述符（Army General / 动态战役战略层动作常量）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-stratactconst` · 状态 **needs_test** · 置信度 **推测**
> （数据/结构/全库计数/EXPR/11 个历史层一致/EXE 静态链为**确定**；玩法语义来自字段名 + 本地化 + 只读反汇编的**强推断**，未实机。）
> 机器可读版：[TStrategicActionConstantsDescriptor.json](../../../data/modules/deep/TStrategicActionConstantsDescriptor.json)
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`）＋ `data/reports/schema_reference.json`；EXE：`data/orig/WarGame3.exe.orig`（只读，未运行）；**未启动游戏、未改 NDF**。

---

## 0. 一句话

**`#23` 是 Army General（动态战役 / 战略地图，内部名 CampDyn）的全局「战略行动参数表」**：43 个字段 = 11 种战略行动各一段**以小时计**的时长、6 个**凝聚力/士气惩罚**、1 个**情报效果时长**、22 个 **TAreaEffect 引用**（11 行动 × Otan/Pacte 两阵营）、2 个**颜色**和 1 个**动画速度**。它是 `top=True` 的顶层单例、EXPR 名 `$/GFX/Everything/StrategicActionConstants`、NDF 内 **0 条入边**、只有 **22 条出边**到 `TAreaEffect #24–#45`；引擎用 vtable slot 7 的 **apply（0xD4C530）**把值抄到固定全局，供战略行动处理函数读。不是单位/模块链的一部分，`/unit` 从 T-34 走不到。

**先纠正三个常见误读：**

1. **它不是「费用表」**：`*_Prix`（11 个）、`TempsDecalageLancementActionsEnMinutes`、`FriendlyFire`、`BombardementNaval_Secteurs_*`、3 个缺失惩罚字段**只在 EXE 运行时类里**（运行时 61 个属性），**不在 Red Dragon 的 NDF 类里**（NDF 只声明 43 个）。
2. **`*_NbActionInitialInShop` 不是本类字段**：它们属于战役脚本里的 `TStrategicMapInitialisationParameters`（6 个 `campdyn_*` 的 `ndfscriptingforalternative1.ndfbin`，共 18 个对象；见 §7.3）。
3. **本类没有 `TransTableReference` / `IMPR import` 字段**（13 Float32 + 6 Int32 + 22 ObjectReference + 2 Color32），所以 `DEEP_ERRATA` 的 E-001/E-004 误读**不涉及本类**；不要用 `n.trans[...]` 读它的字段。

---

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_idx | `TStrategicActionConstantsDescriptor` / **10** |
| 实例 | **1 个**：`#23`（`top=True`，object offset `0xC11`） |
| 声明属性 | **43 个**（prop_id **55–97**）；43/43 全部在 #23 上填满，顺序与声明一致 |
| 类型构成 | Float32 **13**、Int32 **6**、ObjectReference **22**、Color32 **2**（无 List / Map / TRAN / import） |
| 值域 | 时长：1.0（Recon）、24.0（9 个）、48.0（Camouflage）；惩罚：−1/−2/−3/−4；DureeRens=3.0；颜色 (0,0,0,255)/(120,120,120,255)；速度 0.7 |
| 出边 | **22 条**，全部 → `TAreaEffect #24–#45`（class 11），每目标恰好 1 条入边 |
| 入边 | **0 条**（全 126,019 对象的全部属性递归扫描） |
| 登记 | TOPO 顶层 + 唯一 EXPR 名 `$/GFX/Everything/StrategicActionConstants`；**无** `ClassNameForDebug` / `_ShortDatabaseName` |
| 全 VFS | 12,093 个 `.ndfbin` 全部解析（0 错误）→ 只有 `pc\ndf\patchable\gfx\everything.ndfbin` 含本类，实例 1 个 |
| 历史层 | 48574…131544 共 **11 个 depot** 的 everything：class_idx 10 / #23 / top / 43 字段，**43 个值完全一致**（摘要 `39b6dce6467015bf…`） |
| 运行时类 | 工厂 0xD51F80 分配 **0x118 B**，vtable **0x19CA838**（10 项，slot 7 apply **0xD4C530**）；**61 个**注册属性（NDF 43 + EXE-only 18） |
| T-34 | `Unit_T34_85M #19914` 的闭包（295 对象 / 107 类）**不含 #23**；不在任何单位/模块/选择器链上 |
| 同族模式 | 与 `TAirplaneConstantesModernWarfareDescriptor #1`、`TEvaluationMenaceConstantesDescriptor #18` 等相邻 top 常量同样：top+EXPR 名+0 入边+vtable slot 7 apply |

---

## 2. 它做什么：Army General 的 11 种战略行动

### 2.1 系统位置

- **Army General（动态战役 / 战略地图）**：战略层有 11 种「战略行动（Strategic Strike / Order）」，由玩家（以及 AI）花费/使用行动次数，对地格或战斗群施加影响。战斗层（单位 / 武器 / 弹药）完全没有这些字段；这也是为什么本类 0 入边、且从 T-34 走不到。
- 战略层时间：1 个战役日 = **86400 s / 48 帧**（`TWargameStrategicGamePhaseDescriptor #18631`，见 [TWargameStrategicGamePhaseDescriptor.md](TWargameStrategicGamePhaseDescriptor.md)）。因此 **24.0 = 一天**、**48.0 = 两天** 完全对得上 8 条英文/法文说明里的「24H / 48 hours」。
- 运行时另有 `TStrategicActionManager`（`TSingleton`）、`TStrategicActionResolver`（`TSingleton`）、`TStrategicActionLauncher`、`TIAStrategicAction` / `TIASTrategicActionLaunch`（AI 战略动作层）等 RTTI 名字（`re_rtti.txt` L8996–9003、L11884、L11952）——说明在战略层有一套管理器/解析器/发射器；本档未把它们的 vtable 与常量读点逐函数绑定（见 §9）。

### 2.2 11 个行动主表（EXE 行动号 = NDF 声明顺序）

EXE 在 `0x1DB8D38` 有 **11 条 × 48 B 的行动定义表**，每条带一对 token（`ACS_*`/`TCS_*`）和若干 handler 指针；token 顺序与 NDF 字段顺序、duration 数组下标、`getEffect(index, side)` 的 index 完全一致。下表按此顺序把「行动名 → 标签 → 时长 → NDF 惩罚 → 两个 Effect 目标的实际 MeshMaterial」一次列全：

| # | NDF 字段（时长） | 界面标签（us 字典） | EXE token | 时长(h) | NDF 惩罚 | Otan Effect → 实际 MeshMaterial | Pacte Effect → 实际 MeshMaterial |
|---:|---|---|---|---:|---|---|---|
| 0 | `ReconnaissanceAerienne` | AERIAL RECON | ACS_AERECO | **1.0** | — | #24 · `CameraPrincipale` | #35 · `…__biohazard` |
| 1 | `BombardementAerien` | AIR RAID | ACS_AEBOMB | 24.0 | 凝聚力 **−2** | #25 · `GFX` | #36 · `…__nucleaire` |
| 2 | `BombardementNaval` | NAVAL BOMBARDMENT | ACS_NABOMB | 24.0 | 士气 **−2** | #26 · `Visibility` | #37 · `…__raid_commando` |
| 3 | `ArmeChimique` | CHEMICAL WEAPONS | ACS_CHWEAP | 24.0 | 凝聚力 **−3** | #27 · `AllRanges` | #38 · `…__raid_loups` |
| 4 | `NucleaireTactique` | TACTICAL NUCLEAR WEAPON | ACS_TANUKE | 24.0 | 凝聚力 **−4**、士气 **−2** | #28 · `Zoom1234` | #39 · `…__def_aerienne` |
| 5 | `RaidDeCommando` | Commando Raid | ACS_COMMRA | 24.0 | 凝聚力 **−1** | #29 · `ZoomSelection` | #40 · `…__def_commando` |
| 6 | `Loups` | SUBMARINES | ACS_UBOATS | 24.0 | — | #30 · `Material_FeedbackSelection_Highlight` | #41 · `…__vehicule_camo` |
| 7 | `CouvertureAerienne` | AERIAL COVER | ACS_AECOVR | 24.0 | — | #31 · `…__reco_aerienne` | #42 · `…__raid_mouilleurs` |
| 8 | `TroupesDeSecurite` | Security Troops | ACS_SECTRO | 24.0 | — | #32 · `Otan` | #43 · `Pacte` |
| 9 | `Camouflage` | CAMOUFLAGE | ACS_CAMOUF | **48.0** | — | #33 · `…__frappe_aerienne` | #44 · `Variability` |
| 10 | `MouilleursDeMine` | MINELAYER | ACS_MINELA | 24.0 | — | #34 · `…__frappe_naval` | #45 · `Fx` |

> `…__X` 全名是 `Material_DynamicCampaign_Area_Effect__X`（TRAN 表里没有阵营前缀；shaders.ndfbin 的 TMeshMaterial 是另一套带 `__Otan__`/`__Pacte__` 的名字，两者无对象引用，见 TAreaEffect 深档）。  
> **最醒目的坑：字段名暗示的材质和实际 MeshMaterial 整体错位。** 例如 `ReconnaissanceAerienne_Effect_Otan` 实际是 `CameraPrincipale`，而真正的 `reco_aerienne` 在 `CouvertureAerienne_Effect_Otan`（#31）。详细表见 §3.4 / §6。

### 2.3 本地化说明（`pc\localisation\us\localisation\interface_ingame.dic`）

11 个标签都确实存在，且各有说明文本。8 条英文，**4 条（AIR RAID / NAVAL BOMBARDMENT / CHEMICAL WEAPONS / TACTICAL NUCLEAR WEAPON）在 us 字典里仍是法文**（未英化）；说明里的若干数字与 NDF 值对不上（见 §6）。

| 标签 | 中文 | 说明要点（原文摘意） |
|---|---|---|
| AERIAL RECON | 空中侦察 | 侦察任务会揭示目标地格内 **6:00 AM 时在场**的敌方战斗群的名称、类型、国籍、士气、主动和编成 |
| AIR RAID（法文） | 空袭 | 轰炸机群轰炸；地格内每个敌方战斗群 −1 士气、−1 凝聚力；**基础设施 24H 内失效** |
| NAVAL BOMBARDMENT（法文） | 海上打击 | 巡洋舰队用巡航导弹打击海岸地格/交战区；每个敌方战斗群 −1 士气、−1 凝聚力 |
| CHEMICAL WEAPONS（法文） | 化学武器 | 毒气炮弹幕；每个敌方战斗群 −2 士气、−2 凝聚力；因 NBC 妨碍，**24H 内禁止休息、进攻准备、防御准备** |
| TACTICAL NUCLEAR WEAPON（法文） | 战术核武器 | 每个敌方战斗群 −4 士气、−4 凝聚力；**定身 24H**、基础设施全毁；定身时不能撤退 |
| Commando Raid | 突击队突袭 | 6:00 AM 起 24H 内，位于/进入目标地格的敌方战斗群 **−1 主动点**并定身到次日 |
| SUBMARINES | 潜艇 / 狼群 | 6:00 AM 起 24H 内，目标海域的敌方 **潜艇活动被取消** |
| AERIAL COVER | 空中掩护 | 6:00 AM 起 24H 内，目标地格不受敌方空袭 |
| Security Troops | 安全部队 | 该地格 **48 小时**内受保护、防敌方突击队 |
| CAMOUFLAGE | 伪装 | 6:00 AM 后 **48 小时**内，本方地格内战斗群不被敌方侦察 |
| MINELAYER | 布雷 | 6:00 AM 起 24H 内，目标海域的敌方 **潜艇活动被取消** |

> 注意：上面这些说明文字**不是当前数值的证据**——空袭/海军/化武/核武的「−1/−1、−2/−2、−4/−4、−1 initiative」与 NDF 里的 6 个惩罚值不一致（例如空袭 NDF 只有凝聚力 −2）。这些更像是 Wargame: AirLand Battle 时期留下的旧文本。**当前数据 = NDF；描述是否仍被界面显示、是否由别处覆盖 = 未测**，已写入 open questions。

---

## 3. 43 个声明属性逐项（全覆盖）

### 3.1 11 个行动时长（Float32；小时）

**同一机制的证据**：apply 把 11 个 float 写进连续全局 `0x1DB8CC8..0x1DB8CF0`（0xD4C559 起）；唯一「按行动号索引」的读点在 `0xD4B5E9`：`movss xmm0, [edi*4 + 0x1DB8CC8]`，随后 `mulss xmm0,[0x194B4F0]` **两次**（该 float = **60.0**）→ ×3600 = 秒；同一函数 0xD4B5D0 还读 `0x204FDE0`（TempsDecalage ×60 后的秒）。因此 **NDF 里写的是小时**，引擎自己换算为秒；不要写 86400。

| prop_id | 字段 | 值 | 说明 / 本地化吻合 |
|---:|---|---:|---|
| 55 | `ReconnaissanceAerienne` | **1.0** | AERIAL RECON；11 个里唯一非 24/48 的。描述说 6:00 揭示，但没写「1 小时」→ 时长到底作用在何处待测（SAC-T1/T6） |
| 56 | `BombardementAerien` | 24.0 | AIR RAID；描述有「基础设施 24H 失效」 |
| 57 | `BombardementNaval` | 24.0 | NAVAL BOMBARDMENT；描述未写时长，但仍走同一时长数组 |
| 58 | `ArmeChimique` | 24.0 | CHEMICAL WEAPONS；描述有「24H 禁止休息/攻防准备」 |
| 59 | `NucleaireTactique` | 24.0 | TACTICAL NUCLEAR WEAPON；描述有「定身 24H」 |
| 60 | `RaidDeCommando` | 24.0 | Commando Raid；描述有「24H、定身到次日」 |
| 61 | `Loups` | 24.0 | SUBMARINES；描述有「24H」；0xD57DB3 还有一次直接读该值 |
| 62 | `CouvertureAerienne` | 24.0 | AERIAL COVER；描述有「24 hours」 |
| 63 | `TroupesDeSecurite` | 24.0 | Security Troops；描述写 **48 小时** ← 与 NDF 不符（§6） |
| 64 | `Camouflage` | **48.0** | CAMOUFLAGE；描述「48 hours」吻合 |
| 65 | `MouilleursDeMine` | 24.0 | MINELAYER；描述有「24 hours」 |

### 3.2 6 个 NDF 惩罚（Int32；负数 = 惩罚）

| prop_id | 字段 | 值 | 调用链（静态） | 说明 |
|---:|---|---:|---|---|
| 66 | `BombardementAerien_PenaltieCohesion` | −2 | 0xD438A0 空袭 handler：0xD43958 读全局 0x1DB8CF4 → `0xC26350(bg, val, 1)` | 改 `[bg+0x28]`（clamp）并记历史 `[bg+0x64]` |
| 67 | `BombardementNaval_PenaltieMorale` | −2 | 0xD51D30 海军 handler：0xD51DF8 读 0x1DB8D00 → `0xC263F0` | 改 `[bg+0x18]`（clamp）并记历史 `[bg+0x74]` |
| 68 | `ArmeChimique_PenaltieCohesion` | −3 | 0xD46B60 化武 handler：0xD46C1D 读 0x1DB8D04 → `0xC26350` | |
| 69 | `NucleaireTactique_PenaltieCohesion` | −4 | 0xD564E0 核武 handler：0xD5659F 读 0x1DB8D10 → `0xC26350` | 注意 apply 把 +0x58/0x5c 互换写到 D10/D0C |
| 70 | `NucleaireTactique_PenaltieMorale` | −2 | 0xD564E0 handler：0xD565AE 读 0x1DB8D0C → `0xC263F0` | |
| 71 | `RaidCommando_PenaliteCohesion` | −1 | 0xD470D0 突击队 handler：0xD4718D 读 0x1DB8D14 → `0xC26350` | **拼写陷阱**：RaidCommando（无 De）、Penalite（无 e） |

- 这些字段用的是法文 `Penaltie`（部分）与 `Penalite`（#71）两种拼写；照抄名字，别自作主张统一。
- 6 个字段全部是「惩罚值」；「加负值」即扣。运行时的 0xC26350 / 0xC263F0 都是 `add` + clamp，所以**正数会变成增益**（推测会，未实测）。
- 其它行动（侦察 / 狼群 / 空中掩护 / 安全部队 / 伪装 / 布雷）**没有** NDF 惩罚字段；核武一项同时有凝聚力和士气两条。

### 3.3 `DureeEffetRenseignement`（prop_id 72，Float32 = 3.0）

- 直译「情报效果时长」（renseignement = 情报）。**不在** 11 个时长的连续数组里；apply 单独写全局 `0x204FC70`。
- 唯一读点 **0xD63058**（函数 0xD62FC0）：`movss xmm0,[0x204FC70]` → `mulss xmm0,[0x194BEA0]`（该 float = **5.0**）→ 经 floor/整型化后 **加到战略时钟 `[0x202cfa8]+0xD0`** 上，存 `[obj+0x48]`（到期时间）。→ 它决定某个「情报」效果的到期；**3.0×5.0=15 个时钟单位，单位未证**（不能当秒：一天=86400 s）。
- 是否就是空中侦察揭示效果的保持时长、还是「特殊部队/一般情报」的时长，没实证。放 open question。

### 3.4 22 个 `*_Effect_Otan` / `*_Effect_Pacte`（ObjectReference → TAreaEffect）

**读法**：22 条引用按行动顺序：第 i 个行动 → `_Effect_Otan` → #24+i；`_Effect_Pacte` → #35+i。`0xD4D640 getEffect(idx, side)`：side 0 取 `[idx*4+0x204FC74]`（=11 个 Otan 指针），side 1 取 `[idx*4+0x204FCA0]`（Pacte 11 个）；其余返回 0。**Otan=NATO，Pacte=华约**（页面上的阵营）。

**完整映射表（字段 → 目标 → TRAN → MeshMaterial）：**

| 字段 | 目标 | TRAN | 实际 MeshMaterial | 按名字“直觉应配”的材料在哪（**猜测**，不是事实） |
|---|---:|---:|---|---|
| `ReconnaissanceAerienne_Effect_Otan` | #24 | 7 | `CameraPrincipale` | reco_aerienne → 在 #31（CouvertureAerienne_Effect_Otan） |
| `BombardementAerien_Effect_Otan` | #25 | 8 | `GFX` | frappe_aerienne → 在 #33（Camouflage_Effect_Otan） |
| `BombardementNaval_Effect_Otan` | #26 | 9 | `Visibility` | frappe_naval → 在 #34（MouilleursDeMine_Effect_Otan） |
| `ArmeChimique_Effect_Otan` | #27 | 10 | `AllRanges` | biohazard → 在 #35（ReconnaissanceAerienne_Effect_Pacte） |
| `NucleaireTactique_Effect_Otan` | #28 | 11 | `Zoom1234` | nucleaire → 在 #36（BombardementAerien_Effect_Pacte） |
| `RaidDeCommando_Effect_Otan` | #29 | 12 | `ZoomSelection` | raid_commando → 在 #37（BombardementNaval_Effect_Pacte） |
| `Loups_Effect_Otan` | #30 | 13 | `Material_FeedbackSelection_Highlight` | raid_loups → 在 #38（ArmeChimique_Effect_Pacte） |
| `CouvertureAerienne_Effect_Otan` | #31 | 14 | `Material_DynamicCampaign_Area_Effect__reco_aerienne` | def_aerienne → 在 #39（NucleaireTactique_Effect_Pacte） |
| `TroupesDeSecurite_Effect_Otan` | #32 | 15 | `Otan` | def_commando → 在 #40（RaidDeCommando_Effect_Pacte） |
| `Camouflage_Effect_Otan` | #33 | 16 | `Material_DynamicCampaign_Area_Effect__frappe_aerienne` | vehicule_camo → 在 #41（Loups_Effect_Pacte） |
| `MouilleursDeMine_Effect_Otan` | #34 | 17 | `Material_DynamicCampaign_Area_Effect__frappe_naval` | raid_mouilleurs → 在 #42（CouvertureAerienne_Effect_Pacte） |
| `ReconnaissanceAerienne_Effect_Pacte` | #35 | 18 | `Material_DynamicCampaign_Area_Effect__biohazard` | — |
| `BombardementAerien_Effect_Pacte` | #36 | 19 | `Material_DynamicCampaign_Area_Effect__nucleaire` | — |
| `BombardementNaval_Effect_Pacte` | #37 | 20 | `Material_DynamicCampaign_Area_Effect__raid_commando` | — |
| `ArmeChimique_Effect_Pacte` | #38 | 21 | `Material_DynamicCampaign_Area_Effect__raid_loups` | — |
| `NucleaireTactique_Effect_Pacte` | #39 | 22 | `Material_DynamicCampaign_Area_Effect__def_aerienne` | — |
| `RaidDeCommando_Effect_Pacte` | #40 | 23 | `Material_DynamicCampaign_Area_Effect__def_commando` | — |
| `Loups_Effect_Pacte` | #41 | 24 | `Material_DynamicCampaign_Area_Effect__vehicule_camo` | — |
| `CouvertureAerienne_Effect_Pacte` | #42 | 25 | `Material_DynamicCampaign_Area_Effect__raid_mouilleurs` | — |
| `TroupesDeSecurite_Effect_Pacte` | #43 | 26 | `Pacte` | — |
| `Camouflage_Effect_Pacte` | #44 | 27 | `Variability` | — |
| `MouilleursDeMine_Effect_Pacte` | #45 | 28 | `Fx` | — |

读法（与 [TAreaEffect.md](TAreaEffect.md) §5 一致，本档独立复算）：
- 22 个值正好是 TRAN[7]–TRAN[28] **按顺序机械填**到 22 个 TAreaEffect (#24→#45)，和行动语义的「应该配」**完全对不上**。从顺序看像一张列表批量填入，而不是按行动挑选。
- 这是**原版数据 bug 还是引擎本来按位置取**（字段名仅便于人看）**未实测**（AE-T3 / SAC-T4）。改材质前以这张表的「实际值」为准。
- 更麻烦的是：22 个 TAreaEffect 的 MeshMaterial 里**没有一个是** shaders.ndfbin 那 27 个 `TMeshMaterial.MaterialType`（带 `__Otan__`/`__Pacte__` 的完整名），15 个通用 token 也不在其中。`.MeshMaterial` 的解析机制未解（TAreaEffect 深档 open questions）。**不要**直接把这 22 个字符串拿去改 shaders；也不要在没有测试前断定「材质都会生效」。

若你要改某个行动的地图显示材质：
1. 查上表的「目标」id，打开那个 TAreaEffect；
2. 改它的唯一字段 `MeshMaterial`（**TRAN 下标**：`n.trans.index('Material_DynamicCampaign_Area_Effect__…')`）；
3. 或 clone 该 TAreaEffect（新 id）→ 改 clone 的 MeshMaterial → 把本类的 `*_Effect_*` 的 ObjectReference 指到 clone。
   #24–#45 每个只有本类 1 条入边，**无其它 owner**，原地改只影响这一个字段（不像 TAreaEffect #18580 那样有 3 个 owner）。

### 3.5 `EffetActionStratSurBattleGroup_*`（prop_id 95–97）

| 字段 | 类型 | 值 | 作用链（静态） |
|---|---|---|---|
| `EffetActionStratSurBattleGroup_Couleur1` | Color32（4×u8） | **(0, 0, 0, 255)** | 5 个 handler 与通用函数 0xD6FF1B 都在调用 0xA79F50 前 push 全局 0x204FCD8 的指针（xref 操作数 0xD439D4、0xD46D19、0xD471F6、0xD51E63、0xD56619、0xD6FF36） |
| `EffetActionStratSurBattleGroup_Couleur2` | Color32（4×u8） | **(120, 120, 120, 255)** | 同上，传 0x204FCDC |
| `EffetActionStratSurBattleGroup_VitesseAnimation` | Float32 | **0.699999988079071**（≈0.7） | 同一个 `0xA79F50` 的第 3 个 float 参数（全局 0x1DB8D18） |

- `0xA79F50`（从 5 个惩罚型行动 handler 和 0xD6FF1B 调用）先用 `punpcklbw/cvtdq2ps` 把两个 Color32 展开成 float，×某个 0x2035D10 的系数，再把颜色/速度交给 0x1488BD0、0xF79ED0 等渲染/UI 函数，**最后作用在 `ecx` 这个对象上**（handler 里 ecx 来自影响的战斗群）。→ 合理推断是**地图上战斗群被战略行动命中后的颜色/脉冲动画**；具体是兵牌高亮、边框还是叠加层，**未实测**。
- **同族的名字，不是战斗层 `TAmmunition` 的东西**：它与武器、爆炸、士气数值都无关；名称里的 `BattleGroup` 是 Army General 的战斗群（battlegroup），不是战术战的 Group。

---

## 4. 唯一实例、登记与引用

### 4.1 身份

- `#23` 是 **everything.ndfbin 里唯一的 `TStrategicActionConstantsDescriptor`**，也是该类 43 个属性唯一的宿主；`n.top_objects` 含 #23。
- **没有** `ClassNameForDebug`、`_ShortDatabaseName`、`DescriptorId` 等字段；只能靠 `#23`、class 枚举、或 EXPR 名定位。
- EXPR 树（自写 ReferenceTree，节点 `(u32 token, u32 oid, u32 count)`，子偏移 = node+12+rel）：**15,874 条唯一路径 / 15,874 个不同 oid**，恰 1 条指向 #23：**`$/GFX/Everything/StrategicActionConstants`**。
  - 注意：EXE 里既没有这整条 EXPR 字符串，也没有 `StrategicActionConstants` 这个字段名；它是 NDF 的导出路径（token 拼出），不是 C++ 直接可见的 `0x19C…` 字符串。
- 全 VFS：`core.game_data.GameData()` 读 12,093 个 `.ndfbin` 全部 `ndf.Ndf` 解析（0 错误）→ 只有 `pc\ndf\patchable\gfx\everything.ndfbin` 命中本类（1 个实例）。其余 12,092 个文件里都没有这个类。
- 11 个历史层（48574 / 49125 / 49964 / 58710 / 59095 / 59638 / 68335 / 72352 / 116084 / 130278 / 131544）的 `NDF_Win.dat → everything.ndfbin` 都：class_idx 10、实例 #23、top True、43 字段、43 值完全一致（重算的 JSON 摘要 `39b6dce6467015bf…` 全同）。**从 2013? 的最初 depot 到 131544 值没变过**。

### 4.2 引用图（everything，递归 OREF）

```
TStrategicActionConstantsDescriptor #23  (top=True, 0 入边)
 ├─ 11 个 *_Effect_Otan  ──→ TAreaEffect #24..#34
 └─ 11 个 *_Effect_Pacte ──→ TAreaEffect #35..#45
     每个 #24–#45：仅 1 属性 MeshMaterial（TRAN 下标）→ 无 OREF 出边
```

- **入边 0**：一切 126,019 个对象（含 List / MapList / Map key/value 递归）都没有引用 #23。
- **出边 22**：全部是上述 TAreaEffect；无其它 OREF。无 List / Map 字段，因此没有隐藏的嵌套引用。
- 22 个目标 TAreaEffect：每个只有 1 条入边（来自本类）、全为 top、无 OREF 出边；26 个 TAreaEffect 中唯有 #113868 是 0 入边孤立项（见 TAreaEffect 深档）。
- **T-34**：`Unit_T34_85M #19914` 的 OREF 闭包 = 295 对象 / 107 类，**不含 #23**；本类没有 `ControllerName`、不在任何 `Modules` / selector / company 链。`/unit` 从 T-34 逐层点不到。**并不等于它对 T-34 无影响**：T-34 可以是 Army General 战役里的某战斗群成员，而行动参数是全局的——只是不通过 OREF/模块链。
- **不是任何单位/模块的实例化输入**：0 入边；引擎靠加载时的 top-level/class 枚举（推测）取它，而非对象图。

### 4.3 全库同名/近名（防混淆）

| 名字 | 是什么 | 与本类关系 |
|---|---|---|
| `TStrategicMapInitialisationParameters.*_NbActionInitialInShop` | 战役脚本对象（6 个 campdyn 文件 ×3 = 18 个；每个 *NbActionInitialInShop 字段 11 个） | **不是本类**。只有 `ReconnaissanceAerienne_NbActionInitialInShop=6` 等个别值被写；其余缺省 0。见 §7.3 |
| `TStrategicActionManager` / `TStrategicActionResolver` / `TStrategicActionLauncher` / `TIASTrategicActionLaunch` / `TIAStrategicAction` | EXE RTTI 名（运行时管理器/解析器/发射器与 AI 战略动作） | 运行时消费者/上下文；无 NDF 对象引用本类，本档未逐函数绑定 |
| `TMacroActionDescriptor_Reco` 的 `Reco` | 战术层的宏观动作（另一系统） | **完全无关**；`ReconnaissanceAerienne` 不是它（见 [TMacroActionDescriptor_Reco.md](TMacroActionDescriptor_Reco.md)） |
| `TEnumUnitTypeForPool` 的 `Recon`（索引 59） | 兵种类型 | 无关 |
| `TAreaEffect` #24–#45 | 区域效果叶子（唯一字段 MeshMaterial） | **本类唯一的 22 条出边目标**；材质错位见 §3.4 |
| `TStrategicMapAutoResolveCalculatorDescriptor #113` | 自动结算评分公式单例（同批另一类） | **无引用边**；仅同为战略层 top 单例/共享「全局常量」模式，`TStrategicMapAutoResolve…` 未提本类 |
| `TStrategicMapZoneManagerDescriptor_MW #115089` / `TCommandementZoneManagerDescriptor` 等 | 战略地图区域管理器 | 与本类无引用；它们的 `AreaDefaultEffect` 指向**别的** TAreaEffect（#18580/#18581/#115090 等），不是 #24–#45 |

---

## 5. EXE 只读静态：注册、布局、apply 与消费链

> 全部来自 `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 FE70E785…ECDE），pefile + capstone 32 位，只读；地址为 imagebase 0x400000 的 VA。**没有运行游戏、没有改 EXE/NDF。**

### 5.1 类 / 工厂 / vtable

| 项 | 证据 |
|---|---|
| 类名字符串 | 0x19CA860（file 0x15C9C60）`TStrategicActionConstantsDescriptor`；在 0xD4A806 被 push |
| 类注册 | 0xD4A7A0 附近：`push 0; push 0x118; push 0x19CA860; push 0xD51F80; push [0x2011CD4]; call 0x54F140; mov [0x204FCCC], eax` |
| 工厂 | **0xD51F80**：`push 0x118; call 0x556F90` 分配 0x118 B；写 vtable **0x19CA838**；把 `+0x0C`…`+0x114` 全部清 0（**没有非零默认**） |
| vtable | 0x19CA838，10 项；slot 0 = 0xD42CF0、slot 2 = 0xD57B20（`mov eax,[0x204FCCC]; ret`）、**slot 7 = 0xD4C530（apply）** |
| 字段注册 | 0xD533C0（到 0xD53A1D）→ 61 次 `push offset; push 0; push name; call 绑定器; push eax; call 0x5658A0`。绑定器：0x544860=Float32；0x544760=Int32；0xD3F2E0=ObjectReference；0x6DD270=Color32；0x545460=Bool（FriendlyFire）；0x5447E0=整数（与 UInt32 的 InitialPoliticalPoints 同）；0x5450E0=evector/List |

### 5.2 运行时布局：61 个字段 vs NDF 43

| 偏移 | 名称 | 类型（绑定器） | NDF 有? | 出厂值 |
|---:|---|---|---|---|
| 0x0C | `FriendlyFire` | Bool | ✘ | false |
| 0x10 | `TempsDecalageLancementActionsEnMinutes` | 整数（分钟） | ✘ | 0 |
| 0x14–0x3C | 11 个行动名（ReconnaissanceAerienne…MouilleursDeMine） | Float32 | ✔ 11 | NDF 值 |
| 0x40 | `BombardementAerien_PenaltieCohesion` | Int32 | ✔ | −2 |
| 0x44 | `BombardementAerien_PenaltieMorale` | Int32 | ✘ | 0 |
| 0x48 | `BombardementNaval_PenaltieCohesion` | Int32 | ✘ | 0 |
| 0x4C | `BombardementNaval_PenaltieMorale` | Int32 | ✔ | −2 |
| 0x50 | `ArmeChimique_PenaltieCohesion` | Int32 | ✔ | −3 |
| 0x54 | `ArmeChimique_PenaltieMorale` | Int32 | ✘ | 0 |
| 0x58 | `NucleaireTactique_PenaltieCohesion` | Int32 | ✔ | −4 |
| 0x5C | `NucleaireTactique_PenaltieMorale` | Int32 | ✔ | −2 |
| 0x60 | `RaidCommando_PenaliteCohesion` | Int32 | ✔ | −1 |
| 0x64–0x8C | 11 个 `*_Prix`（同行动顺序） | 整数 | ✘ 11 | 0 |
| 0x90 | `DureeEffetRenseignement` | Float32 | ✔ | 3.0 |
| 0x94–0xE8 | 22 个 `*_Effect_Otan` / `*_Effect_Pacte` | ObjectReference（运行时 4 B 指针） | ✔ 22 | → #24–#45 |
| 0xEC | `BombardementNaval_Secteurs_Otan` | evector/List | ✘ | 空 |
| 0xFC | `BombardementNaval_Secteurs_Pacte` | evector/List | ✘ | 空 |
| 0x10C | `EffetActionStratSurBattleGroup_Couleur1` | Color32 | ✔ | (0,0,0,255) |
| 0x110 | `EffetActionStratSurBattleGroup_Couleur2` | Color32 | ✔ | (120,120,120,255) |
| 0x114 | `EffetActionStratSurBattleGroup_VitesseAnimation` | Float32 | ✔ | 0.7 |

- **18 个 EXE-only 字段** = 2（FriendlyFire/Temps…）+ 3 缺失惩罚 + 11 Prix + 2 Secteurs；它们在 **everything 的 PROP 表里完全没有同名属性**（本轮已核对），NDF 无从赋值，构造时全 0 / false / 空。
- 这是「引擎类比 NDF 模式多」的典型：不要把 EXE 字符串里的 `*_Prix`、`*_Morale` 当成 NDF 可编辑字段，更不要拿它们去填 `key_fields`（本档 `key_fields` 只覆盖 NDF 43 个）。
- 为什么会多 18 个？很像 ALB→Red Dragon 战略行动系统改版后的遗留（ALB 用点数买行动，Red Dragon 改用卡片/初始次数 + TStrategicMapInitialisationParameters）。**这是推断，不是已证**。

### 5.3 apply（0xD4C530，vtable slot 7）

`0xD4C530` 先把字段值按结构复制到固定全局（只读反汇编摘要）：

```
0xD4C53F  mov al,[ebp+0x0C]  → [0x204FC40]            ; FriendlyFire
0xD4C547  mov ecx,[ebp+0x10] → ecx*16-ecx → *4 → [0x204FDE0] ; TempsDecalage ×60 (min→s)
0xD4C559  movss [ebp+0x14]   → [0x1DB8CC8] … 11 个 float → 0x1DB8CC8..0x1DB8CF0
0xD4C5E8  mov [ebp+0x40] → [0x1DB8CF4] … 9 个 int → 0x1DB8CF4..0x1DB8D14
0xD4C630  mov [ebp+0x64] → [0x204FC44] … 11 个 Prix → 0x204FC44..0x204FC6C
0xD4C694  movss [ebp+0x90] → [0x204FC70]              ; DureeEffetRenseignement
0xD4C6A4  mov [ebp+0x94] → [0x204FC74] … 22 个指针 → 0x204FC74..0x204FCC8 (Otan 11 + Pacte 11)
0xD4C796  evector [ebp+0xEC] → 全局 evector 0x204FDD0  ; Naval_Secteurs_Otan
0xD4C7DE  evector [ebp+0xFC] → 全局 evector 0x204FE04  ; Naval_Secteurs_Pacte
0xD4C825  mov [ebp+0x10C] → [0x204FCD8] ; +0x110 → [0x204FCDC]
0xD4C83D  movss [ebp+0x114] → [0x1DB8D18]
```

- 9 个惩罚的全局落点（顺序与字段的偏移顺序**不同**）：
  `0x1DB8CF4`←AerCohesion, `CF8`←AerMorale, `CFC`←NavCohesion, `D00`←NavMorale, `D04`←ChimCohesion, `D08`←ChimMorale, **`D10`←NucCohesion (+0x58)**, **`D0C`←NucMorale (+0x5C)**, `D14`←RaidCohesion。
- apply 是**把旧值/新值整套抄进全局**；不是每帧更新。什么时候调用 apply（加载时一次？有修改时？）未逐一追，但一般 top-level 对象加载后即 apply（同族 `TEvaluationMenaceConstantesDescriptor` 的模式见其深档 §4）。

### 5.4 读点/消费者（静态）

| 全局/字段 | 读点（VA） | 作用 |
|---|---|---|
| 11 duration @0x1DB8CC8 | **0xD4B5E9**（函数 0xD4B5A0） | `[edi*4+0x1DB8CC8]`，edi=行动号；×60×60→秒；0xD4B5D0 读 0x204FDE0（发射延迟秒）；0xD4B68F 又按 `edi*48` 取 `0x1DB8D3C` 的 handler → **按行动号调度** |
| FriendlyFire @0x204FC40 | 0xD43931（空袭 handler 0xD438A0）等 | `cmp byte [..],0`；若目标战斗群==发起者且 false → 跳过（不伤自己）。0 入 NDF→永远 false |
| AerCohesion / AerMorale @0x1DB8CF4/CF8 | 0xD43958 / 0xD43967 | → 0xC26350 / 0xC263F0；空袭处理 |
| ChimCohesion/Morale @0x1DB8D04/D08 | 0xD46C1D / 0xD46C2C | 化武处理 |
| RaidCohesion @0x1DB8D14 | 0xD4718D | 突击队处理 |
| NavCohesion/Morale @0x1DB8CFC/D00 | 0xD51DE9 / 0xD51DF8 | 海上打击处理 |
| NucCohesion/Morale @0x1DB8D10/D0C | 0xD5659F / 0xD565AE | 核武处理 |
| Color1/Color2/Speed | 0xD439C0–D8、0xD46D09–1D、0xD471E6–FA、0xD51E53–67、0xD56609–1D、0xD6FF26–3A | 6 处调用 **0xA79F50**（两色指针 + float 速度 + ecx 对象）—给受影响的战斗群加显示效果 |
| DureeEffetRenseignement @0x204FC70 | **0xD63058**（函数 0xD62FC0） | ×5.0 → 加到 `[0x202cfa8]+0xD0` → 写 `[obj+0x48]`（到期） |
| 22 Effects @0x204FC74..0x204FCC8 | **0xD4D640** getEffect(idx,side) | side 0 → 0x204FC74+idx*4；side 1 → 0x204FCA0+idx*4；否则 0 |
| 11 Prix @0x204FC44 | 0xD80A01 | 逐行动写入某个每行动结构（0×B 循环）；`_Prix` 全部 0（NDF 无字段） |
| 0x1DB8D38 行动表（11×48 B） | 0xD4B68F 等 | 每条含 handler 指针与 ACS_/TCS_ token；索引与 11 字段完全同序 |

- **惩罚函数语义（读 0xC26350 / 0xC263F0）**：0xC26350 取 `esi+0x28` 加值、clamp 到 [最小值, 最大值]、push/记录到 `esi+0x64`；0xC263F0 取 `edi+0x18` 加值、clamp、记录到 `edi+0x74`。字段名 + 调用点已对应（Cohesion→0xC26350，Morale→0xC263F0），所以读作凝聚力/士气惩罚。
- **时长语义（读 0xD4B5A0）**：`esi=[0x202e924]+0x14`（某当前时间）+ `[0x204fde0]`（延迟）之后，取 `[action*4+0x1DB8CC8]`×3600，然后 `0x529250` 分配 0x24 B 对象、0xA881A0/0xA898D0/0xA89F70 加入某定时队列，最后按 `action*48` 调 handler；看起来是「(延迟 + 时长) 后执行/结束行动」。可用于证实「小时」而非「秒」，但「时长」是效果持续还是调度间隔仍待实测。
- **EXE 里另有一张 11 条（48B）行动定义表 0x1DB8D38**：每行 offset+24/+28 是 ACS_/TCS_ 字符串指针（如 `ACS_AERECO` / `TCS_AERECO`），+16/+20 是行动 handler 的函数指针。11 个 token 一一对应：AERECO / AEBOMB / NABOMB / CHWEAP / TANUKE / COMMRA / UBOATS / AECOVR / SECTRO / CAMOUF / MINELA。这是把「NDF 字段顺序 = 行动号」钉死的关键证据。
- RTTI：`TStrategicActionManager` / `TStrategicActionResolver` 都有 `TSingleton<...>` 版本（re_rtti L9000–9003）；`TStrategicActionLauncher`（L11952）与 `TIASTrategicActionLaunch`（0x1F6C2F1 等）说明有战略层发射/ AI 动作层。但**没有**把它们的 vtable 与本类全局读点逐函数连起来；只能作为上下文。

---

## 6. 数据 ↔ 本地化的冲突（必须留意）

| 行动 | 本地化说明 | NDF 实际 | 冲突 |
|---|---|---|---|
| AIR RAID | −1 士气、−1 凝聚力；24H 基础设施失效 | 凝聚力 **−2**；士气无 NDF 字段（运行期 0） | 说明的 −1/−1 与 −2/0 不符 |
| NAVAL BOMBARDMENT | −1 士气、−1 凝聚力 | 士气 **−2**；凝聚力无 NDF 字段（0） | 不符 |
| CHEMICAL WEAPONS | −2 士气、−2 凝聚力 | 凝聚力 **−3**；士气无 NDF 字段（0） | 不符 |
| TACTICAL NUCLEAR WEAPON | −4 士气、−4 凝聚力 | 凝聚力 **−4**、士气 **−2** | 士气不符 |
| Commando Raid | 敌方 −1 **主动点**、定身到次日 | `RaidCommando_PenaliteCohesion` **−1** | 说明说 initiative，字段名说 cohesion |
| Security Troops | 48 小时保护 | 时长 **24.0** | 48 vs 24 |
| AERIAL RECON | 6:00 AM 揭示 | 时长 1.0；`DureeEffetRenseignement` 3.0 | 说明不谈 1h/3 的关系 |

- 8 条英文说明里，有 7 条与 NDF 时长或值是一致的（24h/48h 等）；但 4 条法文说明（未英化）和 Security/Commando 的数值对不上。
- 解释一：说明属于 Wargame: AirLand Battle 的旧版本（ALB 时代是另一套「Intelligence 即时 / Tactical 有持续时间」的系统；WALB 西班牙语手册仍能找到这个三分法）；Red Dragon 数值改了，文本没同步。
- 解释二：说明是玩家-facing 的近似描述、真实结算只认 NDF/EXE 值。
- **未实机核对**：界面上到底显示哪一句、结算用 NDF 还是另有硬编码？列入 open questions 与 SAC-T1/T2/T3。

---

## 7. 共享、隔离、怎么改

### 7.1 共享面

- 它是**全局单例**：#23 从来不被其它 NDF 对象引用；所有 Army General 战役、两个阵营、AI 都读同一份数据。**不能按战役/按阵营分别覆盖**（没有 per-campaign 覆盖字段）。
- 唯一的「共享」发生在其 22 个 TAreaEffect 子对象上，而它们每个**只被本类 1 个字段引用** → 改 TAreaEffect.MeshMaterial 是低风险的（不动 ZoneManager 的 #18580 等）。
- 文本共享：无字符串/hash 字段；只有 TRAN（在 TAreaEffect）与本地化（在 .dic）被别处共享，改它们小心。

### 7.2 改法（表编辑器）

1. 备份 `data\ndf\everything.ndfbin`（或整文件副本）。
2. 打开 everything → 找 `TStrategicActionConstantsDescriptor`（唯一 #23；或 EXPR 名 `$/GFX/Everything/StrategicActionConstants`）→ 43 个字段。
3. 改**时长**：填 float，单位 **小时**（24.0 = 1 天），引擎 ×3600 转秒。只改一个行动的一个值，做前后对照。
4. 改**惩罚**：填负 Int32（−2/−3/−4/−1）；0 表示此维度不惩罚；正值会变加成。
5. 改**区域效果材质**：按 §3.4 找目标 TAreaEffect（#24–#45）→ 改它的 `MeshMaterial`（**TRAN 下标**）。写字符串不行；新名字先确认 TRAN 表已有。或 clone TAreaEffect 后改 clone 再让本类字段重新 OREF 指向 clone。
6. 改**战斗群效果色/速度**：改 Color32 的 4 字节 / 浮点速度；先成对改色 + 速度看是否可见。
7. 改**初始可用次数**：不在这里；去 `scenario\campdyn_*\ndfscriptingforalternative1.ndfbin` 的 `TStrategicMapInitialisationParameters`（如 `ReconnaissanceAerienne_NbActionInitialInShop`；见 §7.3）。
8. 保存 → 重载/重启游戏。**缓存/哪些 .ndfbin 需一并分发**未测试（很可能只 everything 即可，但 Army General 可能还在内存里保留旧 apply 值）。

### 7.3 容易找错的地方：`*_NbActionInitialInShop`

- 这些字段**不在本类**，而在 `TStrategicMapInitialisationParameters`（不在 everything.ndfbin；全 VFS 6 个 `pc\ndf\patchable\scenario\campdyn_*\ndfscriptingforalternative1.ndfbin` 各有 3 个对象，共 18 个）。
- EXE 0xD6B4FE 的字段注册函数显示这些属于 `TStrategicMapInitialisationParameters`：`InitialPoliticalPoints`(0xC)、`MoralPointsToReach`(0x10)、`ReconnaissanceAerienne_NbActionInitialInShop`(0x14)…`MouilleursDeMine_NbActionInitialInShop`(0x40)、`ReserveSectorList`(0x50)、`ZoneOwnedAtStartList`(0x60)、`ProductionSlots`(0x68)。**不要把它们算进本类的 key_fields**（有的旧文档误引 `TMacroActionDescriptor_Reco` 说 *_NbActionInitialInShop 是 TStrategicActionConstantsDescriptor 的——那是 EXE 字符串表相邻造成的假象）。
- 实际值抽查（六个 campdyn 的 `ndfscriptingforalternative1.ndfbin`）：`ReconnaissanceAerienne_NbActionInitialInShop=6`（5 个文件；climbnarodnaia 没写）、`InitialPoliticalPoints` 15/40/50/9/30/30、`MoralPointsToReach` 300；其它 *_NbActionInitialInShop 未写（默认 0）。这说明初始行动次数由战役脚本管，不在本类。

### 7.4 是否影响 T-34 / 单位

- 不从任何单位/模块/选择器引用；T-34 闭包不含它。想要「给 T-34 加一个战略行动参数」做不到——T-34 是战术单位，而本类只用在 Army General 战略层。
- 但**改它会间接影响含 T-34 的战斗群**在 Army General 里的遭遇（如被空袭后的凝聚力）。这不是 OREF 关系，不要在对象图里找。

---

## 8. 坑（Quick Reference）

1. **全局单例、0 入边**：改 #23 = 全战役、双方、AI 同时改；没有按战役覆盖。试改先备份。
2. **不是单位表**：/unit 从 T-34 走不到；用表编辑器按 EXPR 名/class 枚举查 #23。
3. **没有调试名**：#23 没有 ClassNameForDebug/_ShortDatabaseName；只能靠 EXPR `$/GFX/Everything/StrategicActionConstants` 或 id。
4. **NDF 43 vs EXE 61**：18 个 EXE-only 字段（FriendlyFire、TempsDecalage…、3 缺失惩罚、11 Prix、2 Secteurs）在 NDF 中根本不存在，默认 0/false/空。别拿 EXE 字段名去 NDF 找字段。
5. **`*_NbActionInitialInShop` 不属于本类**：在 TStrategicMapInitialisationParameters（战役脚本）里；找错类会白忙。
6. **单位陷阱**：时长为**小时**（×3600→秒）；TempsDecalage 为**分钟**（×60→秒）；DureeRens 有 ×5.0 的神秘时钟。不要写 86400，也不要把 DureeRens 当秒。
7. **符号**：惩罚值是负数，handler 用 add（0xC26350/0xC263F0）；填正数会变加成（推测）。
8. **拼写**：`Penaltie`（多数）vs `Penalite`（RaidCommando）；`RaidCommando`（无 De）vs `RaidDeCommando`；字段名照抄，别“修正”。
9. **Effect↔材质整体错位**：22 个字段机械对 #24–#45；字段名和 MeshMaterial 含义对不上（Recon→CameraPrincipale、reco_aerienne→CouvertureAerienne…）。改前查 §3.4 表。
10. **别把 Effect 的 OREF 写成 TRAN 下标**；TAreaEffect.MeshMaterial 才是 4 字节 TRAN。TAreaEffect #24–#45 每人 1 入边、可安全改。
11. **本类没有 import/TRAN 字段**：E-001/E-004 不适用；别拿 `n.trans[...]` 去解释 22 个 OREF。
12. **本地化不可靠**：4 条说明仍未英化，数值与 NDF 多处冲突；以 NDF + EXE 读点为准，实测定案。
13. **clone 不一定能用**：未测 top-level 多实例 apply 行为；不要以为克隆就能「按战役分配」。
14. **`Prix` 和 `Secteurs` 空但代码在**：EXE 仍会读，但值全 0/空；别把「代码有读点」误当成「NDF 有字段可改」。

---

## 9. 未知 / 待证（open questions 摘要）

1. **时长是效果持续还是调度/冷却**：×3600 后只进 0xD4B5A0 的定时调度；本地化多数描述吻合，但 Security Troops 48h vs 24.0、Recon 1.0 没说明。需 SAC-T1。
2. **DureeEffetRenseignement 的单位**：×5.0、加到战略时钟 `[0x202cfa8]+0xD0`、3.0→15 的时间单位未知；它对应的「情报效果」是哪一个事件未证。
3. **本地化 vs NDF 冲突**：是 ALB 旧文本？结算听谁的？界面显示哪一句？需实机。
4. **18 个 EXE-only 字段**的真实作用与为何从 NDF 精简掉：Prix（是否曾为政治点购买）、FriendlyFire（可否自伤）、TempsDecalage（发射延迟）、3 个缺失惩罚（空袭士气等是否真为 0）、2 个 Secteurs 列表（作用域？）。
5. **Effect↔材质错位**：数据 bug 还是按位置消费的刻意安排？AE-T3 / SAC-T4。
6. **通用 token 当材质**（Otan/Pacte/Variability/Fx 等）：与 shaders.ndfbin 的 TMeshMaterial 没有交集，运行时如何解析未知（TAreaEffect 深档）。
7. **Couleur1/2/VitesseAnimation 的视觉位置**：0xA79F50 具体画在哪（兵牌/边框/overlay），0.7 的观感未测。
8. **`TStrategicActionManager/Resolver/Launcher` 与 AI 层**是否都读同一全局、有无覆盖路径未逐函数绑定。
9. **行动表 0x1DB8D38 每行剩余字段**（函数指针/3/1/0/2/0/1 等）的含义未解读完（不属于本类字段）。
10. **Naval_Secteurs 空 evector** 时海上打击如何选区域；若填元素（元素类型未证）会限制哪些海域。
11. **缺失的一半惩罚**：空袭−3 只凝聚力、海军只士气、化武只凝聚力；究竟是设计如此，还是字段缺失/默认 0 导致「少算一半」？
12. **为什么 DureeEffetRenseignement 单独、不与 ReconnaissanceAerienne 1.0 合并**；两者叠加关系未明。
13. **clone 实例的 apply 语义**（多个 top 时哪个生效、是否全部写同一全局）未测。
14. **缓存 / 重载**：改 everything 后要重载哪些 NDF、是否需要清存档缓存未测。

---

## 10. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

> 子 Agent 不启动游戏、不改 NDF；下面都是**一次性副本**的实验规格。详情版见 JSON `tests[]`。

| id | 做什么 | 判读 |
|---|---|---|
| **SAC-T1** | 副本改 #23.`BombardementAerien` 24.0→2.0（对照 48.0）。Army General 用空袭，记录目标地格基础设施/状态持续时间 | 变短/变长⇒字段是效果时长（小时）；不变⇒时长进别的调度（或该行动不走此数组） |
| **SAC-T2** | 副本改 `BombardementAerien_PenaltieCohesion` −2→−8（另一次 0）。对凝聚力已知的敌方战斗群用空袭，记录变化 | 差值与新值一致→是凝聚力惩罚；0 仍掉→另有硬编码/说明影响 |
| **SAC-T3** | 副本改 `NucleaireTactique_PenaltieCohesion` −4→−1、`_PenaltieMorale` −2→−6；核武一次看两值变化 | 两项按新值→字段对；错了→消费方式另有解释 |
| **SAC-T4** | A：改 #25 TAreaEffect.MeshMaterial=GFX→reco_aerienne（或 clone #31 回指）；B：把 `BombardementAerien_Effect_Otan` 改指 #31。空袭看叠层 | 若 A 变 reco⇒读 MeshMaterial；若 B 显示 reco⇒位置索引（字段名不可靠） |
| **SAC-T5** | 改 `Couleur1` 红、`Couleur2` 蓝、`VitesseAnimation` 0.7→2.0；空袭/化武看战斗群高亮与速度 | 变色/变快⇒三字段是战斗群视觉参数；无变化⇒别的 UI/视图 |
| **SAC-T6** | 改 `DureeEffetRenseignement` 3.0→30.0（另一次 0）。空中侦察一个敌方地格，数被揭示信息保持多久 | 保持更久/立刻消失⇒是情报时长；同时可定 ×5 的时钟单位 |
| **SAC-T7** | clone #23 为 #23'（`ReconnaissanceAerienne`=10.0），原 #23 保留；看加载/进战役是否异常、哪个生效 | clone 生效/被忽略/崩溃→界定登记方式是 top 枚举 / EXPR 名 / 固定 id |
| **SAC-T8** | 仅规格：EXE-only 字段无法从 NDF 改；需改 EXE 或用调试器写 0x204FC40=1、0x204FDE0=60 等再进游戏 | FriendlyFire=1 是否自伤；Temps=60 是否拖慢；Prix 是否进入购买逻辑 |

（SAC-T4 与 TAreaEffect 的 **AE-T3** 是同一实验；可合并。）

---

## 11. 证据、复现与来源

### 11.1 关键数字（都已重算）

| 事实 | 数值 | 来源 |
|---|---:|---|
| everything.ndfbin | 1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8` | 直接 SHA-256 |
| 对象 / 类 / 属性 / top / EXPR 路径 | 126,019 / 375 / 1,996 / 30,258 / 15,874（oid 唯一 15,874） | core/ndf.py + 自写 EXPR ReferenceTree |
| 本类实例 | 1（#23，class_idx 10，top） | 同上 |
| 声明属性 / 全填 | 43 / 43（prop_id 55–97） | 同上 |
| 类型 | Float32 13、Int32 6、ObjectReference 22、Color32 2 | 同上 |
| 出边 / 入边 | 22 → TAreaEffect #24–#45 / 0 | 递归 OREF 扫描 |
| EXPR 名 | `$/GFX/Everything/StrategicActionConstants` | EXPR ReferenceTree |
| 全 VFS 命中 | 12,093 个 .ndfbin 全解析，仅 1 个文件 1 个实例 | GameData + ndf.Ndf |
| 11 层一致性 | 43 值全部一致（摘要 39b6dce6467015bf… ×11） | 逐层 NDF_Win.dat 解析 |
| EXE 运行时属性 / 对象大小 / apply | 61 / 0x118 B / 0xD4C530 | 反汇编（D533C0 注册；D51F80 工厂；0x19CA838 vtable） |
| 11 duration 的秒换算 | ×60×60（0x194B4F0=60.0） | 0xD4B5E9–0xD4B5FA |
| DureeRens 的换算 | ×5.0（0x194BEA0=5.0） | 0xD63058 |
| 行动表 | 0x1DB8D38，11×48 B，token AERECO/AEBOMB/NABOMB/CHWEAP/TANUKE/COMMRA/UBOATS/AECOVR/SECTRO/CAMOUF/MINELA | 静态 dump |
| TAreaEffect 目标入口 | #24–#45 每人 1 属性、1 入边 | 本档 + TAreaEffect 深档 |

### 11.2 复现（只读；`%TEMP%` 脚本，未改 NDF）

```powershell
$env:PYTHONIOENCODING='utf-8'
$py = 'C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'

# 1) 43 字段 + 值 + 唯一实例
@'
import sys, os
ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, os.path.join(ROOT, "core"))
import ndf
n = ndf.load(os.path.join(ROOT, "data", "ndf", "everything.ndfbin"))
pn = {p.id: p.name for p in n.properties}
cid = n.classes.index("TStrategicActionConstantsDescriptor")
objs = [o for o in n.objects if o.class_id == cid]
print(len(n.classes), len(objs), objs[0].id, objs[0].top)
for pid, v in objs[0].props:
    print(pn[pid], v.type, v.text())
# 出边目标
for pid, v in objs[0].props:
    if v.type == ndf.T_OBJECTREF:
        t = n.objects[v.value[0]]
        mat = [(pn[q], n.trans[x.value]) for q, x in t.props]
        print(pn[pid], '->', t.id, mat)
@ | & $py -

# 2) EXPR 名字：ReferenceTree 节点 (token, oid, count)，子偏移 = node+12+rel
# 3) 全 VFS：for k in g.files if k.endswith('.ndfbin'): ndf.Ndf(g.read_path(k))，找 classes 里含本类名
# 4) 11 层：edat.EdatContainer(%GAME%\Data\WarGame\PC\<layer>\NDF_Win.dat) → everything.ndfbin → ndf.Ndf
# 5) EXE：pefile 段映射 + capstone；类名 VA 0x19CA860；注册 0xD4A7A0/0xD533C0；
#    工厂 0xD51F80；vtable 0x19CA838；apply 0xD4C530；读点见 §5.4；
#    re_xrefs.pkl 用于字符串 xref（0x19CA884 FriendlyFire→0xD533CB 等）
```

- 全 VFS 扫描（12,093 个 .ndfbin，约 12 秒）与 EXPR 全树（15,874 路径）脚本曾写在 `%TEMP%\stratconst_*.py`（临时，不进交付）。
- 只读来源：`core/ndf.py`（NDF 解析）、`core/game_data.py`（VFS）、`core/schema_audit.py` 的 `read_dic`（本地化）；所有写操作只写本档两个文件。

### 11.3 来源

**仓库内**

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2、§3。
- `data/reports/schema_reference.json` → `TStrategicActionConstantsDescriptor`（objects=1；43 props；used=1/total=1；samples 与本档一致）。
- [TAreaEffect.md](TAreaEffect.md) / [TAreaEffect.json](../../../data/modules/deep/TAreaEffect.json)（独立复算的 22 条入边 + 错位表 + AE-T3）。
- [TMacroActionDescriptor_Reco.md](TMacroActionDescriptor_Reco.md)（说明 `ReconnaissanceAerienne` 属于另一战略层系统，不是 macro Reco）。
- [TAirplaneConstantesModernWarfareDescriptor.md](TAirplaneConstantesModernWarfareDescriptor.md) §3.4、[TEvaluationMenaceConstantesDescriptor.md](TEvaluationMenaceConstantesDescriptor.md) §2.4（同族 top 常量模式/`…/StrategicActionConstants` 的登记）。
- [TWargameStrategicGamePhaseDescriptor.md](TWargameStrategicGamePhaseDescriptor.md) §2.5（1 天=86400 s / 48 帧）。
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.2–1.4；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L496；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md)；[05-identity-logic.md](../05-identity-logic.md)（查过，无本类条目）。
- `data/orig/WarGame3.exe.orig`（只读 pefile+capstone）；[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L8996–9003 / L11884 / L11952；`re_xrefs.pkl`。
- `pc\localisation\us\localisation\interface_ingame.dic`（VFS；`read_dic`）的 11 条行动说明。
- `data/modules/deep/TStrategicMapAutoResolveCalculatorDescriptor.json`（同批；读完确认无引用边，仅邻类）。

**社区/网络（2026-12-22 查）**

- 没有找到 `TStrategicActionConstantsDescriptor` / `ReconnaissanceAerienne` / `DureeEffetRenseignement` 的字段级公开资料。
- 系列背景只找到：[Wargame: AirLand Battle 手册](https://cdn.focus-home.com/Manual/WALB/WALB_Manual_Spanish.pdf)（战略层分 Intelligence 即时 / Tactical 有持续时间的攻击——只作为 ALB 语境；与 Red Dragon NDF 数值不能直接对应）；[Wargame: Red Dragon 战役页（namu.wiki）](https://en.namu.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84:%20%EB%A0%88%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4/%EC%BA%A0%ED%8E%98%EC%9D%B8)（一般战役背景；其中「部分战役取消空中侦察」与现代 Army General 数字无关）。
- `WGRD-Mod-Toolkit` 的 `parameters/*.md`、`rd_mod` 的 docs、`archive/research` 全 grep `StrategicAction*` / `ReconnaissanceAerienne` / `DureeEffetRenseignement` / `TStrategicAction` → **0 命中**；以上结论均来自 NDF + EXE 只读静态 + 本地化，不采信外部断言。

---

**状态**：`needs_test`（静态到指令级；未实机）。**为什么不能仅仅静态结案**：时长的实际作用（效果持续 vs 调度）、惩罚在战斗群上的可见结果、颜色/动画在界面上的位置、以及本地化数值与 NDF 冲突的取舍，都需要 Army General 实机或调试器确认。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- 社区/网络（2026-12-22，web_search）：无 TStrategicActionConstantsDescriptor / ReconnaissanceAerienne / DureeEffetRenseignement 的字段级资料；只有系列背景资料——Wargame: AirLand Battle 手册（战略层 Intelligence 攻击即时、Tactical 攻击有持续时长）https://cdn.focus-home.com/Manual/WALB/WALB_Manual_Spanish.pdf ，以及 Wargame: Red Dragon 战役页 https://en.namu.wiki/w/…（说明 Red Dragon 某些战役取消了空中侦察，与 Army General 的数值无关）。WGRD-Mod-Toolkit 的 parameters/*.md、rd_mod docs、archive/research 全 grep `StrategicAction*` / `ReconnaissanceAerienne` / `DureeEffetRenseignement` / `TStrategicAction` → 0 命中；以上结论均来自 NDF + EXE 静态与本地化，不采信外部断言。
