# TModernWarfareExperienceLevelDescriptor · 现代战争经验等级描述符（深度档案）

> 状态：`needs_test`（数据、引用、EXE 静态与语义链已查；**未启动游戏、未改 NDF**） · 置信度：**确定（结构 / 计数 / 全值 / 引用 / EXE 偏移与读取点）**，玩法语义逐项标注（多数由 EXE 读取点 + Toolkit 公式对得上，少数只能按名猜）
> 数据：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象；SHA-256 `6B829A65…9DC2C8`），对照 `archive/builds/pre-restore/everything_live.ndfbin`（同 6 个 id 同值）
> 反向：`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…82ECDE`）capstone 只读反汇编 + `archive/shelved/reverse_engineering/re_xrefs.pkl`
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`（派工消息里的任务 ID；team_task_get 返回 not found）
> 作者：`deep-explevel` · 更新：2026-12-22
> 机读档案：[TModernWarfareExperienceLevelDescriptor.json](../../../data/modules/deep/TModernWarfareExperienceLevelDescriptor.json)

---

## 0. 一页速读

- **全库只有 6 个**本类对象，**全部是 top-level**：`#115161–#115166`，class_id 324；26 个声明属性（prop_id 1770–1795），**全都被用到，没有第 27 个**；没有 `ClassNameForDebug` / `_ShortDatabaseName` / DescriptorId，也没有空对象。
- 它不是单位模块。**ObjectReference 入边 = 0、出边 = 0**（对全部 126,019 个对象递归展开 List/MapList/Map 反查）；不在任何单位 `Modules`、不被任何 `TModuleSelector` / `TShowRoomNdfDeckPack` 引用。它是**运行时单例 manager 的全局表**（EXE 全局 `[0x203689c]`，查表 `0xc9fd90`；RTTI：`TModernWarfareExperienceLevelDescriptorManager` + `TSingleton<…>`）。
- 6 行 = **5 个正常档 + 1 个疲劳档**：`Level` −1 = `Fatigue_1`；`Bleu` **不写 Level（按档位推 0）**；1 = `Regular`、2 = `Veteran`、3 = `Crack`、4 = `Elite`。按社区/Toolkit 的英文 5 档顺位对应：Rookie = Bleu、Trained = Regular、Hardened = Veteran、Veteran = Crack、Elite = Elite（**按档位推，不是数据直证；数据 Veteran 不是 UI Veteran！**）。
- 它**不含** XP 获取量、晋升阈值、最大等级。那些在 `TModernWarfareExperienceModuleDescriptor`（2 实例、0 引用到本类）和引擎公式（`promotionThreshold(n)=firstProductionPrice×n×(n+1)`，Toolkit，未测）。本表只决定「到了某级之后，属性/显示长什么样」。
- 6 档中 18 个字段 6/6 填、2 个 5/6（Level、Texture）、6 个 4/6（LevelDisplayInLabel、Vehicule/Infanterie/Avion_Chance_Toucher、Chance_Identification、Chance_Reperage）。**6 个字段全 6 档相同**（5 个 1.0 + StrategicMapMoralModifier 0.1）——钩子在、原版无等级差。
- **T-34 的等级**：T-34 的预置牌组卡是 `T-34_85M1 #19915` 的包 `#122250`，`ExperienceLevel=1` → `Regular #115163`；T-34_85M #19914 的 `MaxDeployableAmount=[0,24,18,0,0]` 也说明只能选 1/2 档（最低 Regular）。T-34 自己 0 引用本类，靠引擎查表得到这一行。
- 本轮新证据（EXE 只读）：属性注册函数给 26 个字段登记了 **C++ 偏移 0x10–0x74**；并在 0xcbfa60 的识别 term builder 里看到 `[desc+0x58]` = **Chance_Identification**，即 Toolkit 识别公式里的 `experienceTerm`（此前 Visibility 档案标未证）。压制恢复、士气测试、容量乘数、眩晕时长、价格乘数等也都有直接 `movss/mulss` 读点（§4）。

> ⚠ 三条最易踩：① 数据 `Veteran`(Level 2) ≠ 社区 UI 的 `Veteran`（第 4 档 = 数据 `Crack`, Level 3）；② `Bleu` 的 Level 与 7 个加成/显示字段是**缺失**不是 0，别补成 0 当默认；③ `Artillerie_Dispersion` 在 `Fatigue_1` 是 **−1.0 哨兵**（不是负散布），`DispersionMultiplier` 是另一个字段（Fatigue 1.25）。

---

## 1. 它做什么：等级 → 全局属性修正

`TModernWarfareExperienceLevelDescriptor` 是 6 行「当前老兵/疲劳等级 → 修正值」的**全局查表**。引擎不通过单位/选择器去找它：运行时单例 manager 持有 6 个描述符的数组，按当前等级（查表 `0xc9fd90` 的 `arg1−arg2`，clamp 到范围后 +base 取数组）返回一行。各系统拿到这一行后直接读字段：

- **压制恢复**：`Suppression_Regeneration`(+0x28) × recoveryFactor × Δt，从旧压制值减（EXE 0xca463a；Toolkit `newSuppression = max(0, oldSuppression − updateDelta * recoveryFactor * Suppression_Regeneration)`）。
- **士气测试**：`ChanceReussite_TestMoral`(+0x2c) 是 morale 掷骰的起点（EXE 0xbf9ec8；Toolkit `chance = max(ChanceReussite_Min, score)`，**无上界**）。
- **压制容量**：`MaxSuppressionDamagesMultiplier`(+0x70) 与 `MaxSuppressionDamages` 相乘（EXE 0xc02a46 / 0xcbead6；Toolkit `effectiveCapacity = floor(MaxSuppressionDamages * MaxSuppressionDamagesMultiplier)`）。
- **识别**：`Chance_Identification`(+0x58) 被识别 term builder 写入 extraTerm（EXE 0xcbfaee）→ Toolkit 识别公式的 `experienceTerm`。
- **眩晕时长**：`Infanterie_Effet_Sonne`(+0x48，类型==1) / `Vehicule_Effet_Sonne`(+0x34，类型 3/4)，EXE 0xca46a4 / 0xca46b9。旧手册秒数 ≈ 字段 × 0.8。
- **炮塔/底盘速度系数**：`Vehicule_CoefVitTourelle`(+0x3c) 0xda9ab1/0xca1199；`Vehicule_CoefVitChassis`(+0x40) 0xca1142。
- **炮兵散布**：`Artillerie_Dispersion`(+0x44)（军械库经验 tooltip XPDISP，0x12b0b2a）；**通用散布倍率** `DispersionMultiplier`(+0x68)（0xc9386a）；**暴击余量** `MargeDeReussite_Critique`(+0x64)（0xc93a97）。
- **价格乘数**：`Multiplicateur_Prix`(+0x60) 被 getter 0xba0220 取出，0xba048e/0xba04de 用它乘整数基价（→ int 截断）。原版全 1.0。
- **UI**：`TokenStringRepr`(+0x20) 做本地化名、`Texture`/`TiredTexture`(+0x18/+0x1c) 做图片、`LevelDisplayInLabel`(+0x24) 是标签上的等级数；军械库「经验」tooltip 有 `XPTIP / XPCONTENT1 / XPCONTENT2 / XPACCURACY / XPDISP / XPSUPP / XPIDEN / XPSTUN / XPNOBONUS`，对应读 +0x44 / +0x28 / +0x48 / 1–4 级的 +0x4c/+0x44/+0x28/+0x58/+0x48。

**它不是什么：** 不是 `TUniteAuSolDescriptor` 的模块；不持有 XP 获取量/阈值/最大级；不是 `TShowRoomNdfDeckPack.ExperienceLevel`（Int 1–4，不是引用）；不是 `TDeckRulesModifier.ExperienceBonus`（6 个，1/2）；不是 `TShowRoomDeckSerializer.MaxExperienceLevel=5`（档数 0..4）；不是 `TUniteAuSolDescriptor.MaxDeployableAmount`（5 槽名额）。

---

## 2. 6 个实例与等级表

| 对象 | 内部 Name | Level | TokenStringRepr | UI 五档（推断） | 备注 |
|---:|---|---:|---|---|---|
| #115161 | `Fatigue_1` | **−1** | EXPFATIG1 | *(疲劳/无对应)* | 唯一负等级；Artillerie_Dispersion=−1.0 哨兵；无 Texture/LevelDisplayInLabel/命中/识别 |
| #115162 | `Bleu` | **未写（≈0）** | EXPLEVEL0 | Rookie | Level 与 7 个加成/显示字段缺省（稀疏写法；Marge 仍是 0.05） |
| #115163 | `Regular` | **1** | EXPLEVEL1 | Trained | ★ T-34 的等级；全 26 字段都写的第一行 |
| #115164 | `Veteran` | **2** | EXPLEVEL2 | Hardened | ⚠ 数据 Veteran ≠ UI Veteran |
| #115165 | `Crack` | **3** | EXPLEVEL3 | Veteran | 社区第 4 档 |
| #115166 | `Elite` | **4** | EXPLEVEL4 | Elite | 最高正常档；TestMoral 1.4 > 1 |

- 顺序：对象 id 连续 `#115161 → #115166`，Level 递增（−1, 未写, 1, 2, 3, 4）；`Name` 6 值互不相同、`TokenStringRepr` 6 值互不相同；`Name` 字符串下标 29805/29807/29809/29811/29813/29815，`TokenStringRepr` 29806/29808/29810/29812/29814/29816（在 STRG 里交替）。
- `archive/builds/pre-restore/everything_live.ndfbin` 也是这 6 个 id、同 26 个值、同 top=true（逐项一致）→ 非本轮产物。
- 6 个值 `Name` 只出现在本类（全库无同名其他类使用这些字符串）。

### 2.1 全值矩阵（26 个声明属性）

> `–` = 该对象未写该属性（稀疏缺省，**不等于显式 0**）。数值按 float32 的十进制常规写法；原值如 0.08 存为 0.07999999821186066、0.6 存 0.6000000238418579、0.1 存 0.10000000149011612。

| # | 属性 | 类型 | 偏移 | 填 | Fatigue_1 | Bleu | Regular | Veteran | Crack | Elite |
|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | `Name` | TableString | 0x10 | 6/6 | Fatigue_1 | Bleu | Regular | Veteran | Crack | Elite |
| 2 | `Level` | Int32 | 0x14 | 5/6 | −1 | – | 1 | 2 | 3 | 4 |
| 3 | `TiredTexture` | TransTableReference | 0x1c | 6/6 | 302 | 304 | 306 | 308 | 310 | 312 |
| 4 | `TokenStringRepr` | TableString | 0x20 | 6/6 | EXPFATIG1 | EXPLEVEL0 | EXPLEVEL1 | EXPLEVEL2 | EXPLEVEL3 | EXPLEVEL4 |
| 5 | `Suppression_Regeneration` | Float32 | 0x28 | 6/6 | 1.0 | 2.0 | 3.0 | 4.0 | 5.0 | 6.0 |
| 6 | `ChanceReussite_TestMoral` | Float32 | 0x2c | 6/6 | 0.6 | 0.6 | 0.8 | 1.0 | 1.2 | 1.4 |
| 7 | `Vehicule_Effet_Sonne` | Int32 | 0x34 | 6/6 | 10 | 10 | 8 | 6 | 4 | 2 |
| 8 | `Vehicule_Dispersion` | Float32 | 0x38 | 6/6 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| 9 | `Vehicule_CoefVitTourelle` | Float32 | 0x3c | 6/6 | 1.0 | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 |
| 10 | `Vehicule_CoefVitChassis` | Float32 | 0x40 | 6/6 | 1.0 | 1.0 | 1.2 | 1.4 | 1.6 | 1.8 |
| 11 | `Artillerie_Dispersion` | Float32 | 0x44 | 6/6 | **−1.0** | 1.0 | 0.9 | 0.8 | 0.7 | 0.6 |
| 12 | `Infanterie_Effet_Sonne` | Int32 | 0x48 | 6/6 | 10 | 10 | 8 | 6 | 4 | 2 |
| 13 | `Infanterie_Coef_Dommages` | Float32 | 0x50 | 6/6 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| 14 | `Multiplicateur_Prix` | Float32 | 0x60 | 6/6 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| 15 | `MargeDeReussite_Critique` | Float32 | 0x64 | 6/6 | 0.05 | 0.05 | 0.07 | 0.10 | 0.15 | 0.20 |
| 16 | `DispersionMultiplier` | Float32 | 0x68 | 6/6 | **1.25** | 1.0 | 0.9 | 0.8 | 0.7 | 0.6 |
| 17 | `StrategicMapMoralModifier` | Float32 | 0x6c | 6/6 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 | 0.1 |
| 18 | `MaxSuppressionDamagesMultiplier` | Float32 | 0x70 | 6/6 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| 19 | `StunDamagesToGetStunnedMultiplier` | Float32 | 0x74 | 6/6 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 | 1.0 |
| 20 | `Texture` | TransTableReference | 0x18 | 5/6 | – | 303 | 305 | 307 | 309 | 311 |
| 21 | `LevelDisplayInLabel` | Int32 | 0x24 | 4/6 | – | – | 1 | 2 | 3 | 4 |
| 22 | `Vehicule_Chance_Toucher` | Float32 | 0x30 | 4/6 | – | – | 0.08 | 0.16 | 0.24 | 0.32 |
| 23 | `Infanterie_Chance_Toucher` | Float32 | 0x4c | 4/6 | – | – | 0.08 | 0.16 | 0.24 | 0.32 |
| 24 | `Avion_Chance_Toucher` | Float32 | 0x54 | 4/6 | – | – | 0.10 | 0.20 | 0.30 | 0.40 |
| 25 | `Chance_Identification` | Float32 | 0x58 | 4/6 | – | – | 0.05 | 0.10 | 0.15 | 0.20 |
| 26 | `Chance_Reperage` | Float32 | 0x5c | 4/6 | – | – | 0.05 | 0.10 | 0.15 | 0.20 |

- **填充统计**：18 个 6/6 + 2 个 5/6（Level、Texture）+ 6 个 4/6（LevelDisplayInLabel、Vehicule/Infanterie/Avion_Chance_Toucher、Chance_Identification、Chance_Reperage） = 26。与 `data/reports/schema_reference.json` 的 used/total 逐项一致。
- **全 6 档恒定**：`Vehicule_Dispersion`=1.0、`Infanterie_Coef_Dommages`=1.0、`Multiplicateur_Prix`=1.0、`StrategicMapMoralModifier`=0.1、`MaxSuppressionDamagesMultiplier`=1.0、`StunDamagesToGetStunnedMultiplier`=1.0（6 个）。
- **注意列顺序**：NDF prop_id 顺序是 Name, Level, TiredTexture, TokenStringRepr, …, Texture, LevelDisplayInLabel, Vehicule_Chance_Toucher…；**C++ 偏移顺序不同**（Name 0x10, Level 0x14, Texture 0x18, TiredTexture 0x1c, TokenStringRepr 0x20, LevelDisplayInLabel 0x24, …, Chance_Identification 0x58, Chance_Reperage 0x5c, Multiplicateur_Prix 0x60, …, StunDamagesToGetStunnedMultiplier 0x74）。本表的「偏移」列来自 EXE 注册函数（§4）。

### 2.2 Texture / TiredTexture 的 TRAN 名字

| 字段 | #115161 | #115162 | #115163 | #115164 | #115165 | #115166 |
|---|---|---|---|---|---|---|
| `Texture` | – | 303 `MouseCursorAnimationOrderCursorGreen` | 305 `…OrderCursorYellow` | 307 `CampagneDynamiqueZoneManagerProxy` | 309 `CampagneDynamiqueMoveOrderManagerProxy` | 311 `Managers` |
| `TiredTexture` | 302 `MouseCursorAnimationPointerSelectionWhite` | 304 `…OrderCursorRed` | 306 `…OrderCursorWhite` | 308 `CampagneDynamiqueReinforcementArrowManagerProxy` | 310 `Material_DynamicCampaign_Area_Fill` | 312 `InGameManagerHandler` |

- TRAN 302–312 共 11 个下标，**每个全库只被本类一个字段引用 1 次**（无其它类/对象使用）。
- 这 11 个名字**不像等级图标**（是光标动画、战役代理、材质、Managers 之类）。EXE 有 UI 代码把 `[desc+0x18]`/`[desc+0x1c]` 当成图片 id 传入（0x11de9bd 一带按状态选 Texture/TiredTexture；0x12aff0b 的列表行把 +0x18 与 +0x20 一起用）。**真正**的 ShowRoom 等级图标是 `TDeckRulesModifier.Texture` 的 TRAN 313–321 `ShowRoomTexture_IconRank*`，不是本表这两列。→ 很可能历史遗留/占位；见 open_questions。

---

## 3. 逐字段：含义 / 典型值 / 改法

> 读法：`+0xNN` 是 C++ 偏移（EXE 注册确认）；「读点」是 lookup 返回后直接读该字段的代码位置（本轮只读反汇编）。没有读点的字段在 §3.4 单列。

### 3.1 身份与 UI

| 字段 | 含义（证据强度） | 典型值 | 改法 / 坑 |
|---|---|---|---|
| `Name` | 行内部名（STRG 下标，不是显示名）。6 个法语词按 Level 对应。EXE 注册 +0x10。 | Fatigue_1 / Bleu / Regular / Veteran / Crack / Elite | 通常不改；显示名是 TokenStringRepr。不要拿它做查表键（Level 才是）。 |
| `Level` | manager 的查表键。−1、1..4，Bleu 未写→0。**不是显示值**。 | −1,（–/0）,1,2,3,4 | 不要靠改 Level 来改某级属性；Bleu 的缺省 0 不要盲目补写。见 XPL-01。 |
| `TiredTexture` | 「疲惫态」贴图引用（按名/成对推断）；值是 302..312 的奇怪 TRAN。 | 302,304,306,308,310,312 | 纯展示、未实机；别当勋章。 |
| `TokenStringRepr` | 本地化 token（EXPFATIG1/EXPLEVEL0..4）；UI 行把 +0x20 给本地化查找。 | EXPFATIG1,EXPLEVEL0..4 | 改显示名改这里（真实 .dic 不在工作区）。别与 Name 互换。 |
| `Texture` | 正常态贴图引用（5/6，Fatigue 无）。 | 303,305,307,309,311 | 展示；不是 IconRank。 |
| `LevelDisplayInLabel` | 标签上的等级数字（推测星/杠数）；Regular–Elite=1..4；Bleu/Fatigue 无→不显示。同 Level 但不参与查表。 | –,–,1,2,3,4 | UI 用；直接读取点未定位。给 Bleu 加 1 是否显示需测。 |

### 3.2 核心战斗数值

| 字段 | 含义（证据强度） | 典型值 | 改法 / 坑 |
|---|---|---|---|
| `Suppression_Regeneration` | **压制恢复速度乘数**（EXE 0xca463a，Toolkit 公式）。旧手册 20/30/40/50/60 s ↔ 2..6 ×10。 | 1,2,3,4,5,6 | 大=恢复快；全区该等级生效。不是「每秒」直接值，别再乘 delta 两次。 |
| `ChanceReussite_TestMoral` | **士气测试基础成功概率**（EXE 0xbf9ec8，Toolkit 起点）。0.6–1.4，**无上限 clamp**。 | .6,.6,.8,1.0,1.2,1.4 | 提高=不易崩溃；1.4>1 必过（按 Toolkit）。`ChanceReussite_Min` 在 TestMoralRollRule 不在本表。 |
| `Vehicule_Effet_Sonne` | **车辆眩晕时长**（0xca46b9，类型 3/4 分支）；旧手册秒×0.8（10→8s … 2→1.6s）。 | 10,10,8,6,4,2 | 改小=快解晕。步兵走 `Infanterie_Effet_Sonne`，两列分开。 |
| `Infanterie_Effet_Sonne` | **步兵眩晕时长**（0xca46a4，类型==1；XPSTUN tooltip 0x12b0be5）。 | 10,10,8,6,4,2 | 同上，别与车辆列混。 |
| `Vehicule_CoefVitTourelle` | **炮塔速度系数**（0xda9ab1；0xca1199 内联查表）。字段名 coef de vitesse；具体转速/瞄准未实测。 | 1,1,1.2,1.4,1.6,1.8 | 大=快；Bleu 与 Fatigue 都 1.0 → 不是每级都有加成。 |
| `Vehicule_CoefVitChassis` | **底盘速度系数**（0xca1142 内联查表，类型 2/3 分支）。 | 1,1,1.2,1.4,1.6,1.8 | 同曲线；改前查 XPL 实验，别与 MouvementHandler 混。 |
| `Artillerie_Dispersion` | **炮兵散布倍率**（XP tooltip XPDISP 0x12b0b2a；旧手册 −0/−10/−19/−30/−39%）。**Fatigue −1.0 是哨兵**。 | −1,1.0,.9,.8,.7,.6 | 正常档越小越准；千万别把 −1.0 当倍率。只炮兵。 |
| `MargeDeReussite_Critique` | **暴击成功余量/暴击率项**（0xc93a97：×xmm3→max(其它+0x18)→×[edi+0xb0]）。6 档都有。 | .05,.05,.07,.10,.15,.20 | 拉高预期暴击多；精确公式/与 MinimalCritProbability 的关系未测。 |
| `DispersionMultiplier` | **通用散布倍率**（0xc9386a，函数 0xc932a0）；Fatigue 1.25（恶化）区别于 Artillerie 的 −1。 | 1.25,1.0,.9,.8,.7,.6 | 越小越准；与 Artillerie_Dispersion 是不同的列（原版标准档同曲线），可能叠乘。 |
| `Chance_Identification` | **识别掷骰 experienceTerm**（0xcbfaee → out+0xc；Toolkit 识别公式）。「看到→认出型号」的加法项。 | –,–,.05,.10,.15,.20 | 改 0.05→0.5 预期显著加速识别。不是探测距离；不是 Chance_Reperage。 |
| `Vehicule_Chance_Toucher` | 车辆类**命中加成**（按名；直接读点未定位）；旧手册 +8/+16/+24/+32%。 | –,–,.08,.16,.24,.32 | 可能按射手/目标分桶之一；改前确认（XPL-06）。 |
| `Infanterie_Chance_Toucher` | 步兵类**命中加成**（XP tooltip 的 1–4 级循环读 +0x4c）。 | –,–,.08,.16,.24,.32 | 同上；是 tooltip 的 XPACCURACY 行来源（步兵视图）。 |
| `Avion_Chance_Toucher` | 飞机类**命中加成**（按名；读点未定位）；比另两列陡：+10% 每级。 | –,–,.10,.20,.30,.40 | 别与 Vehicule 列同用一组数。 |
| `Chance_Reperage` | 按名是 **spot（repérage）** 概率项；**未找到读取点**（0xCADCD0 spot 例程里也没有 manager 引用）。 | –,–,.05,.10,.15,.20 | 未证实，先别依赖；做 XPL-02 负对照。 |
| `Multiplicateur_Prix` | **价格乘数**（getter 0xba0220 → 0xba0273 读 +0x60；0xba048e/0xba04de int 基价×它→int）。原版全 1.0。 | 1.0×6 | 改 2.0 → 该等级全单位价约 ×2（截断）；改 0.5 → 半价。别与 ProductionPrice 的占位 15 / XP 阈值里的 firstProductionPrice 混。 |
| `StrategicMapMoralModifier` | **战略层士气修正**（0xc40f2e 累加 int→float×该值；0xc49616、0x12f64d8、0x12f71e3；全 0.1）。 | 0.1×6 | 不是战术 ChanceReussite_TestMoral；全 0.1 原版无差异。 |
| `MaxSuppressionDamagesMultiplier` | 有效压制容量乘数（0xc02a46 / 0xcbead6；Toolkit floor(MaxSuppressionDamages × 该值)）。 | 1.0×6 | 0.5→容量减半；原版没有老兵加容量。 |
| `StunDamagesToGetStunnedMultiplier` | 致晕阈值乘数（按名；**未定位直接读取点**，全 1.0）。 | 1.0×6 | 与 Effet_Sonne（时长）不同；改 0.5 是否更易晕未测。 |

### 3.3 全 6 档恒定的 6 个字段怎么读

| 字段 | 全 6 档 | 已有读取点？ | 结论 |
|---|---:|---|---|
| `MaxSuppressionDamagesMultiplier` | 1.0 | 是（0xc02a46、0xcbead6） | 钩子存在、原版无差异 → 「老兵不加压制容量」 |
| `StunDamagesToGetStunnedMultiplier` | 1.0 | 否（未定位） | 疑保留钩子 → 无致晕阈值差异（与 02-defense §4.4 一致） |
| `Infanterie_Coef_Dommages` | 1.0 | 是（0xc56bfa，步兵分支） | 原版无差异；改 2.0 是否放大未测 |
| `Multiplicateur_Prix` | 1.0 | 是（0xba0220 getter） | 原版各级同价；改非 1 会变价 |
| `Vehicule_Dispersion` | 1.0 | 否（未定位） | 疑保留/未启用 |
| `StrategicMapMoralModifier` | 0.1 | 是（0xc40f2e 等） | 战略层加权；原版各级同 |

### 3.4 没有再找到直接读点的字段（按名推断，勿当已证）

`Vehicule_Dispersion`(+0x38)、`StunDamagesToGetStunnedMultiplier`(+0x74)、`Chance_Reperage`(+0x5c)、`Vehicule_Chance_Toucher`(+0x30)、`Avion_Chance_Toucher`(+0x54)、`LevelDisplayInLabel`(+0x24)、Texture/TiredTexture 的 *语义*（它们是 UI 图片，但实际显示什么）。其中后两者在 UI 代码里有把 +0x18/+0x1c 传入的痕迹，但“业务读取点”搜索（63 个 lookup 调用点后 70 条指令、40 个 manager 全局引用点后 90 条指令）没有命中 +0x30/+0x38/+0x54/+0x5c/+0x74。可能经虚表/别处使用——不能静态排除。

---

## 4. 运行时：单例 manager、查表与 EXE 证据

### 4.1 属性注册（C++ 偏移 / 被谁登记）

`data/orig/WarGame3.exe.orig`；类名串 VA `0x19c492c` 的 xref 在 `0xc9e5f3`。属性注册函数 **0xca19f0–0xca1c82** 对 26 个属性逐个 `push 偏移; push 类型; push 字段名 VA; call <类型描述符生成器>`（0x544de0 / 0x544760 / 0x544860 / 0xc96040）。偏移结果见 §2.1 的表（Name 0x10 … StunDamagesToGetStunnedMultiplier 0x74）。

> 结构提示：Name +0x10 是 TableString 的 4 字节下标（注册时为 2 字节），Level +0x14 是 Int32，+0x18..+0x24 是 4 个 4 字节字段，+0x28..+0x74 全是 Float32/Int32。类型与 NDF 一致。**NDF prop_id 顺序 ≠ C++ 偏移顺序**（尤其 TiredTexture 在 NDF 紧跟 Level，但 C++ 中 Texture 先于 TiredTexture）。

### 4.2 manager 与查表

- 全局：**`[0x203689c]`**（构造函数 0xc97c70 把 esi 写入；析构 0xc98580 清零）。RTTI：`re_rtti.txt:8646` TModernWarfareExperienceLevelDescriptor、`:8647` TModernWarfareExperienceLevelDescriptorManager、`:8648` `TSingleton<…>`。
- 查表 **0xc9fd90**（`__thiscall`，返回描述符指针）：
  ```text
  edx = arg1 − arg2
  esi = [this+0x1c]                       ; 上界
  if (edx > esi) keep esi else esi = clamp(edx, [this+0x20], esi)
  ecx = [this+0x18] + esi
  return [ [this+0x2c] + ecx*4 ]          ; 6 个描述符的数组
  ```
  本轮没有追到数组的构建/最终 base/min/max 值（构造函数初值 +0x1c=−1、+0x20=0x7530 显然是占位；之后被改）。从 6 个对象 Level=−1..4 推断它按 Level 填 6 槽、Clamp 在 [−1,4]。**两个参数是什么没定**：多数调用是 `(level, 0)`；识别处是 `([ctx+0x10], [ctx+0x14])`（两个未知量，可能是等级差/难度/队伍）。
- 调用规模：`re_xrefs.pkl` 里 0xc9fd90 有 **63 个 callers**；`.text` 里直接取 `[0x203689c]` 的指令 **40 处**（0xa974c3、0xba0263、0xbc4362、0xbf9eb5、0xc02a2a、0xc40efc、0xc495dc、0xc56bec、0xc93858、0xc93a89、0xca1119、0xca45b3、0xcbeabd、0xcbfae0、0xd803e3、0xda9aa3、0x1075863、0x11cd27b、0x11d9838、0x11de6b4、0x11de99e、0x12afe4d、0x12ba767、0x12badfa、0x12cdf1a、0x12f64b1、0x12f71bd …）。
- RTTI 里还有 `TModernWarfareExperienceModule`(:8650)、`TModernWarfareUnitLogicExperienceModuleData`(:8658,:14035)——它们是 XP 获取侧的运行时（见 TModernWarfareExperienceModuleDescriptor 档案），不是本表。

### 4.3 直接读取点（本轮只读反汇编；已核对是 lookup 返回值/内联查表结果）

| 字段 | 偏移 | 代码地址 | 旁证 |
|---|---|---|---|
| `Suppression_Regeneration` | 0x28 | **0xca463a**（函数 0xca4590） | xmm0=[edi+4]×recoveryFactor×[desc+0x28]；[esi+0x190]=max(0, old−xmm0)。与 Toolkit 恢复公式一致 |
| `ChanceReussite_TestMoral` | 0x2c | **0xbf9ec8**（0xbf9e40 起） | 读入 [ebp−0x4c] 后走 0xab3db0 的 morale 流程 |
| `MaxSuppressionDamagesMultiplier` | 0x70 | **0xc02a46**、**0xcbead6** | 基础容量（[ecx+0x198] / [edi+0x198]）×该值 |
| `Chance_Identification` | 0x58 | **0xcbfaee**（0xcbfa60 term builder） | 写 out+0xc（extraTerm）；Toolkit 的 experienceTerm |
| `Artillerie_Dispersion` | 0x44 | **0x12b0b2a**（军械库 XP tooltip，XPDISP） | 1–4 级循环里也读 |
| `Infanterie_Effet_Sonne` | 0x48 | **0xca46a4**（类型==1）、0x12b0be5（XPSTUN） | 与经过时间比较 |
| `Vehicule_Effet_Sonne` | 0x34 | **0xca46b9**（类型 3/4） | 同上 |
| `Vehicule_CoefVitTourelle` | 0x3c | **0xda9ab1**、0xca1199（内联） | 0xda9a15 先按单位类型 2/3 分支；乘到某浮点 |
| `Vehicule_CoefVitChassis` | 0x40 | **0xca1142**（内联） | 类型 2/3 分支；随后 push 9 与浮点给 0xb1f640 |
| `DispersionMultiplier` | 0x68 | **0xc9386a**（函数 0xc932a0） | [desc+0x68] 乘进散布计算 |
| `MargeDeReussite_Critique` | 0x64 | **0xc93a97** | ×xmm3 → max(其它对象+0x18) → ×[edi+0xb0] |
| `Infanterie_Coef_Dommages` | 0x50 | **0xc56bfa**（0xc56a80） | 单位类型==1 分支：×[desc+0x50] |
| `Multiplicateur_Prix` | 0x60 | **0xba0273**（getter 0xba0220）→ 0xba048e / 0xba04de | 整数基价→float→×该值→cvttss2si |
| `StrategicMapMoralModifier` | 0x6c | **0xc40f2e**、**0xc49616**、**0x12f64d8**、**0x12f71e3** | 0xc40f2e 处 int→float×0.1 后累加（战略层） |
| `Infanterie_Chance_Toucher` | 0x4c | **0x12b0ce6** 等（XP tooltip 的 1–4 级循环） | tooltip 把它作为 XPACCURACY 行 |
| `Chance_Reperage` / `Vehicule_Dispersion` / `Vehicule_Chance_Toucher` / `Avion_Chance_Toucher` / `StunDamagesToGetStunnedMultiplier` / `LevelDisplayInLabel` | — | **未定位** | 见 §3.4 |

- 军械库经验 tooltip：函数 **0x12af6f0** 里的字符串 `XPTIP`(0x1a1a5f0)、`XPCONTENT1`(0x1a1a5f8)、`XPCONTENT2`(0x1a1a604)、`XPACCURACY`(0x1a1a610)、`XPDISP`(0x1a1a61c)、`XPSUPP`(0x1a1a624)、`XPIDEN`(0x1a1a62c)、`XPSTUN`(0x1a1a634)、`XPNOBONUS`(0x1a1a63c)；0x12b0b2a 读 +0x44（XPDISP）、0x12b0b71 读 +0x28（XPSUPP）、0x12b0be5 读 +0x48（XPSTUN）；随后按 1–4 级循环读 +0x4c / +0x44 / +0x28 / +0x58 / +0x48（0x12b0ce6 起）。这是「这些字段被引擎真正消费」的最直接 UI 侧证据；但**tooltip 的读取不代表唯一消费者**。
- 识别 term builder 0xcbfa60：`movss xmm0,[eax+0x58]`（0xcbfaee）→ `movss [edi+0xc],xmm0`（0xcbfb08）。Toolkit：`chance=(IdentifyBaseProbability + distanceTerm + experienceTerm + movingTerm + previousAttempts×SeveralIdentifyModifier + recentSightTerm)×gameMultiplier`。此前 `TModernWarfareVisibilityRollRuleDescriptor.md` §8 #1 的「experienceTerm 未证」到这里可定为 **Chance_Identification**（字段级直接证据）。
- 价格 getter 0xba0220：`push 0; push <level>; call 0xc9fd90; fld [eax+0x60]`；0xba048e 里 `movd xmm0,[esi+edi*4]; cvtdq2ps; fmul; cvttss2si eax`。→ `Multiplicateur_Prix` 是整数基价的价格乘数（float→int 截断）。
- 眩晕：0xca46a4 用 `[desc+0x48]`（0xa76aa0==1 步兵）；0xca46b9 用 `[desc+0x34]`（类型 3/4）；旧手册 8s→1.6s = 10..2 ×0.8。
- 战略：0xc40f2e 处 `movss xmm0,[eax+0x6c]; movss [ebp−0x10],xmm0; call b9fed0 (int→float); mulss; addss` → 逐项加权累积。

---

## 5. 引用关系

### 5.1 ObjectReference：0 入 / 0 出

- **入边 0**：对全部 126,019 个对象的所有属性递归展开 List/MapList/Map，找 T_OBJECTREF 指向 `#115161–#115166` → 0 条。没有 TModuleSelector / Default、没有 TUniteAuSolDescriptor / TUniteDescriptor 的 Modules、没有 TShowRoomNdfDeckPack 或别的类引用它们。
- **出边 0**：26 个声明类型中没有 ObjectReference（TableString / TransTableReference / Float32 / Int32）。`Texture`、`TiredTexture` 是 TransTableReference（TRAN 302–312），不是对象引用。
- 6/6 都在 `n.top_objects`（30258 个 top-level 中），所以即使无入边也会被加载/被 manager 扫描（假设）。
- 「共享」：6 个对象本身就是**全局唯一原件**（无克隆、无同 Level 副本）；它们被全库所有同等级单位共享。改一个 = 改所有用该等级的单位（不是单位之间共享引用，而是引擎查表）。

### 5.2 与其它表的数值/语义关系（都不是 ObjectReference）

| 表 / 字段 | 关系 |
|---|---|
| `TModernWarfareExperienceModuleDescriptor`（2 实例 #34416/#34811） | 管 XP 获取；**不**引用本类（本类也不引用它）。`CanWinExperience=True` 的 #34416 是 T-34 的。旧 `NDF_WEAPONS.md`「没有老兵加成」只能指本模块没有；本表有。 |
| `TModernWarfareCommonDamageDescriptor`（152 实例） | `MaxSuppressionDamages`、`StunDamagesToGetStunned`、`SuppressDamagesRegenRatio`、`TestMoralRollRule`；本表 `MaxSuppressionDamagesMultiplier` / `Suppression_Regeneration` / `StunDamagesToGetStunnedMultiplier` 是其公式的全局输入（0 引用边）。 |
| `TModernWarfareTestMoralRollRule`（8 个） | 本表 `ChanceReussite_TestMoral` 是 morale 基础值；`ChanceReussite_Min` 是 floor（规则里）。 |
| `TModernWarfareVisibilityRollRule` / `…RollRuleDescriptor` | 本表 `Chance_Identification` = experienceTerm（EXE 已证）。 |
| `TShowRoomNdfDeckPack.ExperienceLevel` | Int32（1–4），160 包中 131 个有值：1:85、2:21、3:14、4:11、缺 29；**不是引用**。数值即本表 Level 1..4；缺省≈0/Bleu。 |
| `TShowRoomDeckSerializer #122358.MaxExperienceLevel` | =5（0..4 共 5 档的计数，不是允许写 5）。 |
| `TDeckRulesModifier.ExperienceBonus` | 6 个非 Naval 特化（#121508–#121513），值 1 或 2；牌组/工厂初始老兵调整，不是本表（0 引用）。 |
| `TUniteAuSolDescriptor.MaxDeployableAmount` | 5 槽 [Rookie,Trained,Hardened,Veteran,Elite] 的可用数；T-34 `[0,24,18,0,0]`。 |
| `TLimitationPerUnit.NbUnitByLevel` / `TWargameNationDeck` | 5 槽【战役编制数量】，槽位顺序与本表五档同源，但不是本表。 |
| `TDeckRulesModifier.Texture` | TRAN 313–321 `ShowRoomTexture_IconRank*` —— 才是军械库等级图标；**别**与 §2.2 的 Texture/TiredTexture 混。 |

### 5.3 T-34 的等级（典型样本）

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
  ProductionPrice=[15,15,15,15,15]   MaxDeployableAmount=[0,24,18,0,0]
  ShowInMenu=[True×5]                Experience 槽(第8个/0-based 7) → TModuleSelector #20865 → #34416
      CanWinExperience=True, ExperienceGainBySecond=0.1, KillExperienceBonus=2.5
  （T-34 85M 不在任何预置牌组包；只可选 Level 1/2）
T-34_85M1 #19915 → TShowRoomNdfDeck #122232 (REDFOR Starter Deck).UnitPacks[17]
                  → TShowRoomNdfDeckPack #122250 { MainUnit=#19915, ExperienceLevel=1 }
                  → 初始等级 = Level 1 → TModernWarfareExperienceLevelDescriptor #115163 (Regular)
```

- **T-34 的等级 = 1（Regular；社区 UI 顺位 Trained）**。由预置包 `ExperienceLevel=1` 直接给出；`MaxDeployableAmount=[0,24,18,0,0]` 印证 Rookie 不可选、最低 1 档（24 辆），也可选 2 档（18 辆）。
- 升级后（`CanWinExperience=True`、`ExperienceGainBySecond=0.1`、`KillExperienceBonus=2.5`，见 EXP 档案）读 Level 2–4 的对象（#115164/#115165/#115166）；T-34 能否在战斗里升到 Elite 未实机。
- Level 1 全值（详见 JSON levels[2]）：SuppRegen 3.0、TestMoral 0.8、Veh/Inf Chance 0.08、Avion 0.10、Effet_Sonne 8、CoefVit 1.2/1.2、ArtDisp 0.9、Crit 0.07、DispMult 0.9、Chance_Identification 0.05、Chance_Reperage 0.05、Price 1.0、MaxSuppr 1.0、StunMult 1.0、Strategic 0.1、LevelDisplayInLabel 1。
- `Fatigue_1`(Level −1) 在查找范围里但 T-34 正常不会用；何时触发未解。

---

## 6. 怎么用 / 怎么改（authoring 指南）

1. **定位**：`python core\ndf_explore.py class-objs TModernWarfareExperienceLevelDescriptor` → 6 个 id；`python core\ndf_explore.py object` 式按 id 看。class_id=324，prop 1770–1795。
2. **要改『等级属性的效果』**：在隔离副本中改对应等级的某个 prop（如 `#115163` 的 `Suppression_Regeneration`）。这会影响**所有**处于该等级的单位。6 个对象是全局单例，不能通过 `/unit` 的 link 挂到某个单位。不要直接改原版 `data/ndf/everything.ndfbin` 作为最终产物；要另存 mod/副本。
3. **要改『某个单位的初始等级』**：不改这里。① 预置卡：`TShowRoomNdfDeckPack.ExperienceLevel`（Int，1–4；没写≈0）；② 常规牌组：`TUniteAuSolDescriptor.MaxDeployableAmount` 五槽名额（顺序 Rookie..Elite；T-34 `[0,24,18,0,0]`）；③ 牌组/工厂的老兵加成：`TDeckRulesModifier.ExperienceBonus`（1/2，6 个对象）。
4. **要改『怎么涨经验/等级上限/阈值』**：不改这里。XP 拿量在 `TModernWarfareExperienceModuleDescriptor` 的 `CanWinExperience / ExperienceGainBySecond / KillExperienceBonus`；晋升阈值是引擎公式 `promotionThreshold(n)=firstProductionPrice×n×(n+1)`（Toolkit，T-34 ProductionPrice[0]=15 → 30/90/180/300，未实测；`firstProductionPrice` 是否=ProductionPrice[0] 也待 EXP-04）。最大级在数据里没有显式字段（只有 5 个正常档）。
5. **想只改一种兵种/一支部队**：别动本表，改那个单位自己的武器/规则/模块字段或克隆对应规则对象再重指。本表是「全等级加成」；逐单位覆盖会让同等级所有单位一起变（常见坑）。
6. **实验隔离**：因为没有任何入边、没有 selector，不能靠「克隆 selector→指向新描述符」隔离；只能整表替换 6 个对象或改原对象后保存到副本。当前 `unit_editor` 的 clone-module/link 不适用于本类。lead 若要测试，建议统一改一份副本的 `everything.ndfbin`，每臂一个表。**本轮没改任何 NDF、没启动游戏。**

**常见改法速查（全部仅作为实验规格，未实测）：**

| 想做什么 | 改哪一行的哪个字段 | 示例 | 预期（按 EXE/Toolkit） |
|---|---|---|---|
| Regular 压制恢复更快 | Regular #115163.Suppression_Regeneration | 3.0→30.0 | 恢复约 ×10 |
| 老兵压不住 | Regular.MaxSuppressionDamagesMultiplier | 1.0→0.5 | 有效容量 800→400（阈值提前） |
| 老兵不易崩 | Elite.ChanceReussite_TestMoral | 1.4→0.6（反向） | 士气失败增多；原 1.4 几乎必过 |
| 更快认出型号 | Veteran.Chance_Identification | 0.10→0.40 | 识别 chance 加 0.3 |
| 眩晕更久 | Veteran.Vehicule_Effet_Sonne / Infanterie_Effet_Sonne | 6→12 | 时长约 ×2（8s→…） |
| 打得更准 | Veteran.Vehicule/Infanterie/Avion_Chance_Toucher | 0.16→0.5 等 | 命中加成 +0.34（加/乘待测） |
| 炮兵更准 | Veteran.Artillerie_Dispersion | 0.8→0.4 | 散布减半；通用散布试 DispersionMultiplier |
| 加价 | Regular.Multiplicateur_Prix | 1.0→2.0 | 全单位该等级价格约 ×2（截断） |
| 升级更快/阈值 | **不在本表** | — | TModernWarfareExperienceModuleDescriptor + 引擎公式 |

---

## 7. 坑（合订）

1. **不是模块，没有引用**：0 入/0 出、不在 Modules、/unit 挂不上；改一行 = 全库同等级生效。想 per-unit 改去单位/规则，不是这里。
2. **6 行 = 5 正常 + 1 疲劳**：`Fatigue_1` Level −1 不是 Rookie。Fatigue 的 SuppRegen 1、DispMult 1.25 更差；`Artillerie_Dispersion=-1` 是哨兵。何时用未知。
3. **数据 Veteran ≠ UI Veteran**：数据 `Veteran`(Level 2) = UI 第 3 档 Hardened；UI 第 4 档 Veteran = 数据 `Crack`(Level 3)。只认 Level 与档位。
4. **Level 是键不是显示**：`Level` 缺省 0 的 Bleu 是稀疏写法；`LevelDisplayInLabel` 才是显示数（1–4，仅 Regular–Elite）。不要给 Bleu 乱写 Level，也不要为了显示改 Level。
5. **缺省≠0**：`Bleu` 没写 Level、LevelDisplayInLabel、4×*_Chance_Toucher、Chance_Identification、Chance_Reperage（7 个加成/显示字段）；`Fatigue_1` 也没写这 7 个、且没写 Texture，但有 Level=−1。两行的 `MargeDeReussite_Critique` 都写 0.05。Toolkit values-and-ownership：Unset 与 False/0 不同、回退依字段。不要批量补 0。
6. **6 个常数 1.0/0.1 不是没用**：价格乘数、MaxSuppressionDamagesMultiplier、Infanterie_Coef_Dommages、StrategicMapMoralModifier 有读点只是值相同；Vehicule_Dispersion、StunDamagesToGetStunnedMultiplier 读点未定位。别写『不存在』。
7. **Artillerie_Dispersion ≠ DispersionMultiplier**：皆 1.0→0.6 标准档，但 Fatigue 一个是 −1.0、一个是 1.25；炮散/通用两个落点，可能叠乘未知。`Vehicule_Dispersion` 又是第三个（全 1.0）。
8. **多个同名/近名字段易混**：`ChanceReussite_TestMoral`(0.6–1.4) ≠ `StrategicMapMoralModifier`(0.1) ≠ 规则里的 `ChanceReussite_Min`；`Suppression_Regeneration` ≠ `MaxSuppressionDamagesMultiplier`；`Effet_Sonne`(时长) ≠ `StunDamagesToGetStunnedMultiplier`(阈值)。三列命中按兵种、且飞机曲线更陡。
9. **Multiplicateur_Prix 全 1.0 但引擎会读**：0xba0220→0xba048e 真是 int 基价×该 float；改 ≠1 会改价（原版没有老兵差价）。不要与 ProductionPrice 的 5 元数组/占位 15 混，也不是 XP 公式里的 firstProductionPrice。
10. **纹理不是等级图标**：Texture/TiredTexture 的 TRAN 302–312 是 CursorAnimation/Campaign/Material/Managers 这些名字；真 IconRank 是 TDeckRulesModifier.Texture 的 313–321。各 TRAN 只此一处用。
11. **本表没有 XP 参数/阈值/最大级**：TModernWarfareExperienceModuleDescriptor 才有 CanWinExperience/ExperienceGainBySecond/KillExperienceBonus；TShowRoomNdfDeckPack.ExperienceLevel、TDeckRulesModifier.ExperienceBonus、TShowRoomDeckSerializer.MaxExperienceLevel(=5 是档数) 都不是本表。
12. **查表会 clamp**：0xc9fd90 对 arg1−arg2 clamp 到 [min,max]，再 +base 取数组；Level>4 可能被夹到 Elite（而非报错/新档）。不确定能否加第 7 个对象（manager 的数组构建未追）。
13. **`Chance_Identification` 是识别 term (experienceTerm)，不是探测距离**：别拿 `PorteeVision`/`OpticalStrength` 代它；`Chance_Reperage` 是另一列（未证）。
14. **`ChanceReussite_TestMoral` 无上界 clamp**（Toolkit）：Elite 1.4 > 1 可能近乎必过；不要“顺手”把它 clamp 到 1 再拿去比对。
15. **不用 `TModernWarfareExperienceLevelDescriptor` 去实现老兵命中**：要 per-unit/武器，改武器/规则；改本表是全局的，而且命中三列还没有寻到读点，先做实验。
16. **EXE 地址只对这份 exe**（SHA-256 FE70…82ECDE）：换版本/重编译地址不同。所有读写结论均未实机。

---

## 8. 实验规格（全部 `not_run`，lead 统一通道）

> 所有实验都只动**隔离副本**的 `everything.ndfbin`（建议整表 6 对象一起复制），每次只改一个字段；对照用未改副本。**不要启动脚本以外的游戏进程**（按分工，本轮未启动游戏）。每个实验 `status: not_run`。

| ID | 改什么 | 怎么测 | 预测 / 判读 |
|---|---|---|---|
| **XPL-01** level key & Bleu default | Bleu.Level 显式 0 / 写 2 / 写 5；Fatigue Level 改动 | 在隔离副本逐臂改；用有 Rookie 名额的单位（MaxDeployableAmount[0]>0）与 T-34 这样的 1/2 档单位对照，看 SuppRegen、命中、识别等是否跟对对象 | 写 0 仍取 Bleu；写 2 与 Veteran 冲突时谁赢决定 manager 是按 Level 映射还是顺序；写 5 可能 clamp 到 Elite 或报错 → 回答能否加档 |
| **XPL-02** Chance_Identification = experienceTerm | A 原版；B Regular.Chance_Identification 0.05→0.50；C Regular.Chance_Reperage 0.05→0.50（负对照） | 同一 Regular 观察者在 ~30% 光学距离看同一静止目标（T-34）；从首次可见到出现具体型号名的耗时/掷骰次数，≥10 轮 | B 显著更快（+0.45）；C 不变→Reperage 不参与识别；若 C 也变→两字段都进 identify |
| **XPL-03** 压制恢复 & 容量 | A Regular.Suppression_Regeneration 3→30；B Regular.MaxSuppressionDamagesMultiplier 1.0→0.5 | 对同型 T-34 灌固定压制后停火，读回到 Calm 的时间/压制条；同级 Worried/Shaken/Panicked 阈值是否提前 | A 恢复约 ×10；B 有效容量 800→400（阈值 0/100/200/300）；若 B 无变化→乘数未用或公式不同 |
| **XPL-04** 士气基础概率 | A Regular.TestMoral 0.8→0.1；B 0.8→1.4；C Elite 1.4→0.6 | Regular/Elite 各吃同样伤害/压制（同位置同血量），统计触发 Worried/Shaken 的比例、等待时间 | 0.1 更易失败，1.4（>1 无 clamp 时）近乎必成；Elite 降 0.6 后失败增多；无变化→另有覆盖 |
| **XPL-05** 眩晕时长按兵种 | A Regular.Infanterie_Effet_Sonne 8→2；B Regular.Vehicule_Effet_Sonne 8→2；C 两列 8→16；D 原版；E Regular.StunDamagesToGetStunnedMultiplier 1.0→0.5 | 以 300 压/秒打晕 Regular 步兵班与 Regular 坦克，读眩晕锁定时长（按秒） | A 只缩步兵；B 只缩车辆；原值 8 对应约 6.4s（×0.8）；E 若更易晕则阈值乘数有效、若否可能未用 |
| **XPL-06** 命中三列分类/公式 | 分别改 Regular.Vehicule / Infanterie / Avion_Chance_Toucher 0.08/0.08/0.10 → 0.48/0.48/0.50 | 坦克炮手、步兵班、对地飞机各打同一固定目标 ≥200 发；看哪一臂命中率变。再做基础 40% 弹药看 + 还是 × | 只有对应桶变：射手类别 vs 目标类别由三臂结果判；40%→+0.4（绝对）或 ×1.4 区分；都无变化→字段可能未用 |
| **XPL-07** 三种散布字段 | A Regular.Artillerie_Dispersion 0.9→0.2；B DispersionMultiplier 0.9→0.2；C Vehicule_Dispersion 1.0→0.2；D 原版 | 同一门自行火炮 fire-pos 量弹着半径（多次）；同一坦克对固定点 fire-pos 看圆；同为 Regular 的步兵/车辆记录 | A 缩火炮散布；B 缩通用（可能含直射）；C 若不变→该字段可能是死钩；都变→可能叠乘 |
| **XPL-08** 暴击余量 | A Regular.MargeDeReussite_Critique 0.07→0.50；B Elite 0.20→0.02；C 对照（并把 HitRollRule.MinimalCritProbability 0.01→0.3 做另臂） | 高命中的机炮打高 HP 非步兵 ≥300 命中，记系统故障/暴击飘字频次 | A 暴击率升、B 降；与 MinimalCritProbability 的关系（max?）由 0.01→0.3 臂看；若 B 无变化可能被地板吃掉或字段未用 |
| **XPL-09** 价格乘数 | A Regular.Multiplicateur_Prix 1.0→2.0；B →0.5；C 原版 | 军械库卡面价、遭遇战部署点扣减；T-34 原价 15（Regular）是否 30/7、是否截断 | 15×2=30、15×0.5=7（cvttss2si 截断）；若不变→getter 只 UI 或不用于实际扣点 |
| **XPL-10** 预置 ExperienceLevel 映射 | T-34_85M1 预置包 #122250：A 原 1；B 4；C 删字段；D 0（在隔离副本的 TShowRoomNdfDeckPack） | 进预置牌组界面/战斗后读初始 veterancy 与 SuppRegen/命中 | 1→Regular #115163；4→Elite #115166；缺省/0→Bleu #115162（若缺省=0）；顺带确认 UI 档名 |
| **XPL-11** Fatigue/等级差 clamp | 在 Army General/战役里触发疲劳（若可）；或脚本/内存只读观测查表 arg1−arg2 为 −1/5 时的返回 | 若能做到：看 Fatigue_1 的 SuppRegen1/DispMult1.25 是否出现；查表越界是否夹到 Elite/Fatigue | 静态预测 clamp 到 [−1,4]；Fatigue 条件不在 NDF，做不到就记 needs_user |
| **XPL-12** Texture/TiredTexture 是否可见 | 改 Regular.Texture 305→311 或 313–321 的 TRAN；改 TiredTexture | 看军械库/单位面板是否出现图标变化 | 原值不像图标、可能无变化或显示未知资源；仅外观验证 |

> 优先做 **XPL-02（识别 experienceTerm，最硬）、XPL-03（压制恢复+容量）、XPL-05（眩晕）、XPL-09（价格）**：这四条都有直接 EXE 读点与公式，最容易证伪或证实。XPL-01/06 决定以后能否扩档/正确用命中三列。

---

## 9. 未知项 / open questions（节选，完整版在 JSON）

1. **UI 英文档名与内部名**的严格对应（Rookie/Trained/Hardened/Veteran/Elite ↔ Bleu/Regular/Veteran/Crack/Elite 按档位推断）；本地化 .dic 不在工作区（找不到 EXPLEVEL 文本）。尤其「data Veteran = UI Hardened」要靠界面实测确认。
2. `Bleu` 未写 `Level` 是否严格 = 0；Bleu/Fatigue 未写的 7 个加成/显示字段（4×*_Chance_Toucher、Chance_Identification、Chance_Reperage、LevelDisplayInLabel）的真实缺省（0 还是引擎特判）。MargeDeReussite_Critique 两行都写 0.05，不是缺省。
3. `Fatigue_1`(Level −1) 的触发条件/使用场景；`Artillerie_Dispersion=−1.0` 哨兵在引擎里怎样被处理。
4. manager 数组的构建与 base/min/max 的最终值（0xc9fd90 已读，但构造函数初值只是占位）；6 个对象怎么排序放入；能否加第 7 个；等级 >4 是 clamp 还是另有 gate；查表 `arg1−arg2` 的两个参数语义。
5. `Vehicule/Infanterie/Avion_Chance_Toucher` 到底按射手、目标还是武器分桶，加/乘/上限；`Avion` 的 +0.10/级是否对所有航空（含直升机/舰载机）都套。
6. `Chance_Reperage` 是否有消费者（spot 通道）；0xCADCD0 的 spot 例程里没有 manager 引用。
7. `Vehicule_Dispersion`、`StunDamagesToGetStunnedMultiplier`、`LevelDisplayInLabel`、`Texture/TiredTexture` 的直接业务读取点没有定位到；它们是死钩子还是走虚表/UI。
8. `MargeDeReussite_Critique` 公式（0xc93a97 的 xmm3 是什么；与 MinimalCritProbability/1% 基础/85% 上限的关系）。
9. `Multiplicateur_Prix` 原版全 1.0 的设计意图；改它影响卡面显示还是实战扣点（XPL-09）。
10. `StrategicMapMoralModifier` 的精确公式（哪类战略计数；全 0.1）。
11. 最高级是否硬 4；超过 Elite 的 XP 会怎样（CanWinExperience 的 "below maximum"）；T-34 实际能否升到 4 级。
12. 是否有另一份数据/DLC 的 `TModernWarfareExperienceLevelDescriptor`（当前仅 everything + 快照 6 个）。
13. 隔离/回滚渠道：全局 top-level、无 selector/引用，unit_editor 的 clone/link 不适用；lead 的统一测试通道如何替换 manager 的 6 对象数组尚未定。
14. 本地化：`EXPLEVEL0..4` 的实际英文档名未读到（.dic 不在工作区；EXE 只有 token 名）。

---

## 10. 证据与来源

### 10.1 数据（本轮重算）

- `data/ndf/everything.ndfbin`：375 类 / 126,019 对象 / 1,996 属性 / 30,258 top-level。本类 class_id=324，6 个对象 `#115161–#115166`，全 top=true；26 声明属性（prop_id 1770–1795，class_id 全 324）全部被这 6 个对象用到（26 个都用，0 个空对象；无其它/继承/隐藏字段）。`data/reports/schema_reference.json` 的 objects=6 / 26 props 全一致。
- 填充：18 个 6/6 + 2 个 5/6（Level、Texture）+ 6 个 4/6（LevelDisplayInLabel、Vehicule_Chance_Toucher、Infanterie_Chance_Toucher、Avion_Chance_Toucher、Chance_Identification、Chance_Reperage）；见 §2.1。
- 引用：递归全库 T_OBJECTREF 反查 0 入边；0 出边；6 个在 top_objects。
- TRAN：Texture 303/305/307/309/311；TiredTexture 302/304/306/308/310/312；每个 TRAN 302–312 全库只被本类引用 1 次。
- 快照：`archive/builds/pre-restore/everything_live.ndfbin` 同 id/同值/同 top。
- 字符串：`n.strings` 29805–29816 交替 Name/Token。
- T-34：`#19914` MaxDeployableAmount `[0,24,18,0,0]`、ProductionPrice `[15×5]`、ShowInMenu `[True×5]`、Experience #20865→#34416；`#19915` 预置包 #122250 ExperienceLevel=1。
- 相关：TShowRoomNdfDeckPack ExperienceLevel 131/160（1:85、2:21、3:14、4:11，缺 29）；TShowRoomDeckSerializer #122358 MaxExperienceLevel=5；TDeckRulesModifier ExperienceBonus 6 个（值 1/2）；TDeckRulesModifier Texture 9 个 ShowRoomTexture_IconRank*（313–321）。
- `data/modules/deep/TModernWarfareExperienceModuleDescriptor.json` 的重算（2 实例 #34416/#34811、selector #20865/#21274、T-34 链、0 引用本类）与本轮一致。

### 10.2 代码（只读 EXE 静态）

- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）capstone 5.0.7；`re_xrefs.pkl`。地址清单与读点见 §4、§2.1，完整列在 JSON `exe_evidence`。
- 属性注册 0xca19f0–0xca1c82；manager 全局 0x203689c；lookup 0xc9fd90（63 callers）；识别 term builder 0xcbfa60；经验 tooltip 0x12af6f0；价格 getter 0xba0220；运行时压制/眩晕 0xca4590；散布/暴击 0xc932a0；士气 0xbf9e40；伤害系数 0xc56a80；等。

### 10.3 社区 / 文档

- **ResidentMario, Wargame: Red Dragon Mechanics Manual**（`Wargame_Values_Manual.tex`，已抓全文）：Veterancy Bonus to Accuracy **+0/+8/+16/+24/+32%** ↔ 本表 0.08→0.32；Suppression Cooldown **20/30/40/50/60** ↔ Suppression_Regeneration 2..6 ×10；Stun Time **8/6.4/4.8/3.2/1.6s** ↔ Effet_Sonne 10..2 ×0.8；Dispersion **−0/−10/−19/−30/−39%** ↔ Artillerie_Dispersion 1.0→0.6。手册没覆盖本表 26 字段，只覆盖了这几项。URL: https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Values_Manual.tex
- **Wargame Internal Values Manual**（同仓库 `Wargame_Internal_Values_Manual.tex`）：HitRollRule 四变量（MinimalCritProbability=crit floor、MinimalHitProbability=floor、HitProbability 基础、WhileMoving）；ProductionPrice 第 0 项实际价、其余占位 15；Training 是卡面标签。URL: https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex
- **ResidentMario/wargame-data README**（五档列名 Rookie/Trained/Hardened/Veteran/Elite；MaxDeployableAmount 等）：https://raw.githubusercontent.com/ResidentMario/wargame-data/master/README.md
- **WGRD Mod Toolkit**（仓库内 `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/`）：`parameters/units.md` L28–50（XP 公式、damageXP/killXP/promotionThreshold）、L52–91（effectiveCapacity 公式、newSuppression 公式、morale chance 公式）、`parameters/movement-sensors.md` L59–76（识别公式 `chance=…+experienceTerm+…`）、`parameters/decks.md` L11–28（Rookie..Elite 五档、ExperienceBonus）、`values-and-ownership.md` L30–34（Unset ≠ False/0）。
- 其它深档：`TModernWarfareExperienceModuleDescriptor.md/.json`（EXP 前案、§5 数值表）、`TModernWarfareCommonDamageDescriptor.md` §4.4、`TModernWarfareTestMoralRollRule.md`、`TModernWarfareVisibilityRollRule.md`、`TModernWarfareVisibilityRollRuleDescriptor.md` §8 #1、`TShowRoomNdfDeckPack.md/.json`、`TDeckRulesModifier.md`、`TUniteAuSolDescriptor.md`、`TLimitationPerUnit.md`、`TWargameNationDeck.md`。
- 旧浅层：`docs/modules/02-defense.md` §4.4（数值表）、`04-move-sense.md` §TModernWarfareExperienceModuleDescriptor、`00-overview.md` L32（ExperienceController）、`05-identity-logic.md`（selector 三件套；本类不是 selector）；`docs/NDF_WEAPONS.md` L278–280（旧「无老兵加成」需限定）；`docs/UNIT_SCHEMA.md` L423；`docs/NDF_DATA_GRAMMAR.md`（类型表、L67 稀疏）。
- 检索范围：grep `docs/modules`、`archive/research`、全库 md/json/二进制中的 `ExperienceLevelDescriptor / EXPLEVEL / EXPFATIG / Rookie / Elite / Chance_Identification / Vehicule_Chance_Toucher / MargeDeReussite_Critique …`；web_search 多组（字段名）无更好的专门来源；本地化 .dic 未在工作区/安装目录找到（EXPLEVEL 文本 grep 无结果）。`data/reports/schema_reference.json`、`docs/ndf_dict.html` 的 auto 释义只作方向，不作硬证据。

---

## 11. 一页速查

| 想做的事 | 去哪 |
|---|---|
| 改某级命中/士气/压制/散布/价格加成 | **本表** 6 个对象之一（全局；先隔离） |
| 改单位初始等级 | `TShowRoomNdfDeckPack.ExperienceLevel`（1–4）或 `TUniteAuSolDescriptor.MaxDeployableAmount` 五槽 |
| 改牌组/工厂初始老兵加成 | `TDeckRulesModifier.ExperienceBonus`（6 个，1/2） |
| 改涨经验速度/击杀系数/能否涨 | `TModernWarfareExperienceModuleDescriptor` 的 CanWinExperience / ExperienceGainBySecond / KillExperienceBonus |
| 改晋升阈值/最大级 | 引擎公式（Toolkit promotionThreshold；本表无阈值字段） |
| 改压制容量/恢复/眩晕/士气公式系数 | 公式在 `TModernWarfareCommonDamageDescriptor` / `TTestMoralRollRule`，本表只给等级乘数 |
| 改识别 experience term | 本表 `Chance_Identification`（已证 = experienceTerm）；不是 Chance_Reperage |
| 改等级图标 | 不是本表 Texture/TiredTexture（302–312 像占位）；看 `TDeckRulesModifier.Texture`（313–321 IconRank*） |
| T-34 现在是哪级 | Level 1 Regular（预置包 #122250 ExperienceLevel=1）；T-34 85M 可 1/2 档 |
| 最大级 / 疲劳级别 | 正常最大 Level 4 Elite；Fatigue_1(Level −1) 是额外的疲劳态，触发条件未知 |
| 看全部声明属性 | 26 个，§2.1 矩阵 / JSON `key_fields`（prop_id 1770–1795；偏移 0x10–0x74） |
| 证明「老兵有加成」 | 命中 0.08→0.32、士气 0.6→1.4、压制恢复 1→6、识别 0.05→0.20 等；但全 1.0 的容量/阈值/价格不加（有钩子） |
