# TArmorDescriptor 深度档案

> 类：`TArmorDescriptor`（单面装甲描述符 / 护甲表）  
> 实例：**35**（27 个有引用：26 个被常规单位使用 + 1 个只被 FOB 使用；8 个无入边）  
> 状态：**needs_test** · 置信度：**确定**（字段/结构/卡面公式有截图 + 数据 + 社区互证；边界与引擎细节见实验/未解项）  
> 作者：deep-armor · 更新：2026-12-21  
> 机读档案：[TArmorDescriptor.json](../../../data/modules/deep/TArmorDescriptor.json)

> **先纠三条（都影响后续拼装与验收）**
>
> 1. **“26 在用”只是 TUniteAuSolDescriptor 口径。** 全库看是 **27 个 TArmorDescriptor 有引用**：26 个（raw 2–27）由 2,204 个 `TUniteAuSolDescriptor` 使用，另 **#94080 被 23 个 `Building_FOB_*`（`TUniteDescriptor`）使用**。旧浅层档案说的“#94080 未用、#81094 未用”不成立：链路实测为 `#94080 → TBlindageProperties #81094 → Common #58906 → Damage #47204 → selector #34309 → 23 个 FOB`（详见 §5.3）。因此 **144/144 个 TBlindageProperties 都在用**；同批 [TBlindageProperties.json](../../../data/modules/deep/TBlindageProperties.json) 已由 deep-blindage 独立复核并按全库口径修正（144/144 在用、#81094=23 FOB、#111318=32 反舰导弹），与本档案一致。
> 2. **WGRD Toolkit `units.md` 没有写 −4 公式。** 它只写 `Armor (BaseBlindage) — Protection rating for the selected facing`。−4 的证据来自：游戏内卡面截图、社区 Modding guide 摘要、rd_mod `DATA_MODEL.md`、`docs/NDF_WEAPONS.md`，不要误引 Toolkit。
> 3. **−4 只在卡面显示层**；伤害矩阵直接拿原始 `BaseBlindage` 当装甲列号。显示 0 的 raw 2/3/4 是步兵 / 飞机零甲 / 车辆零甲三个不同的内部档（§2、§4）。**不要把 raw 4 和 raw 2/3 互换，也不要写 raw 0 当车辆零甲。**

---

## 1. 一句话 & T-34 实链

**它是什么：** `TBlindageProperties` 四个面引用各指的一片“面甲记录”。它只有两个标量：`Name`（本地化标签 hash）与 `BaseBlindage`（内部装甲档 = 伤害矩阵列号）；没有引用、没有列表、没有其它字段。受击时引擎按命中面选到其中一个对象，拿 `BaseBlindage` 去查 `TGameplayArmeArmureContainer` 的 `Arme × 装甲列` 倍率；**卡面装甲 = `max(0, BaseBlindage − 4)`**。

**T-34 链（逐对象实读 `data/ndf/everything.ndfbin`，2026-12-21）：**

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor)
 └ Modules["Damage"] → TModuleSelector #21116
      Default → TModernWarfareDamageModuleDescriptor #34656   (28 单位用)
        MaxDamages 10.0 / MaxHPForHUD 10
        CommonDamageDescriptor → TModernWarfareCommonDamageDescriptor #47511  (33 单位用)
          BlindageProperties → TBlindageProperties #59365   (33 单位用；只被 #47511 引用)
            ├ ArmorDescriptorFront → TArmorDescriptor #81262
            │     Name 108108023986504 · BaseBlindage 7 → 卡面 3
            ├ ArmorDescriptorSides → #81198
            │     Name 108108023986503 · BaseBlindage 6 → 卡面 2
            ├ ArmorDescriptorRear  → #81199
            │     Name 108108023986502 · BaseBlindage 5 → 卡面 1
            └ ArmorDescriptorTop   → #81199   （与 Rear 是同一个对象）
                  Name 108108023986502 · BaseBlindage 5 → 卡面 1
```

- **5 个 T-34 变体全部共用这一条链、同一组 7/6/5/5**：`Unit_T34B` #19913、`Unit_T34_85M` #19914、`Unit_T34_85M1` #19915、`Unit_T_34_NK` #19992、`Unit_T_34_URSS` #19993（逐项核对 selector/damage/common/blindage/四向 id 与值）。
- 引用热度：#81262 被 **96** 条装甲槽 / **76** 个 TBlindageProperties 引用（297 个单位）；#81198 **126 / 77**（555 单位）；#81199 **61 / 38**（811 单位）。#59365 服务 **33** 个单位（不仅 T-34：还含 AMX-13、AMX-10P、Rooikat、BMP1D、BTR90 等），#47511 被 `#34656` 与 `#34677` 两个 Damage 模块引用。
- 关键看点：**后=顶共用 #81199**；改 Rear 的 `BaseBlindage` 若直接改对象会连 Top 一起变。前/侧/后/顶是 4 个独立引用，但可以指向同一对象。

---

## 2. 字段（类声明仅 2 个，均覆盖）

| 属性 | 类型 | 填率 | 含义 | 典型值 / 怎么改 |
|---|---|---:|---|---|
| `Name` | LocalisationHash (u64) | 35/35 | 本地化标签 hash，**不是数值、不是唯一 ID**。35 个对象只有 **28 个不同值**：`108108023986506` 被 raw 9–15 共 7 个对象共用，`6918913535135873` 被 raw 4 与 16 共用。 | T-34：前 `108108023986504`、侧 `...503`、后/顶 `...502`。克隆时原样带过去（CLI `hash:...`）；不要改来当 ID；改它预计不影响任何数值。 |
| `BaseBlindage` | UInt32 | 34/35（缺者 **#94080**） | **内部装甲档 = 伤害矩阵的装甲列号**；不是毫米、不是百分比。原版 1–34 各恰 1 个对象；卡面 = `max(0, 值−4)`。 | T-34：前 7 / 侧 6 / 后 5 / 顶 5 → 卡面 3/2/1/1。要卡面 N 就写 **N+4**（N≥1）；车辆零甲写 **4**；在用最高 raw 27（Challenger 2 正面 → 卡面 23）。 |

- 稀疏实例：34 个对象写 `Name + BaseBlindage`，**#94080 只写 Name、没有 BaseBlindage**（全库唯一）。NDF 的稀疏属性=缺省覆盖，不是写 0；它是否按 0 回退没有实测（§8/§9）。
- 没有任何 `ObjectReference`/List/子对象：**出边为 0**。不要在这张表上找“倾角 / 复合装甲 / 反应装甲 / 炮塔装甲 / 左右侧之分”。

### 2.1 BaseBlindage 数字的真实含义（社区口径 × 本库数据）

社区 Modding guide §Unit armour 的原文摘要：`1 = unused?; 2 = infantry; 3 = 0 armor plane; 4 = 0 armor vehicle; 5-34 = 1-30 armor on vehicle`。本库分布与之逐项吻合：

| raw `BaseBlindage` | 社区语义 | 本库对应 | 卡面 `max(0,−4)` | 本库使用情况 |
|---:|---|---|---:|---|
| 1 | unused? | #113244 | 0 | **无任何入边**（唯一 raw=1 对象） |
| 2 | infantry（步兵特殊档） | #81334 | 0 | 四向全 #81334 的组被 **372** 个单位用（ground combat，样例全是步兵班；TBlindageProperties 档案称 UnitMovingType 全=1） |
| 3 | 0 armor plane（飞机零甲） | #91337 | 0 | **273** 个固定翼用（样例含 A-4、A-37B、A-5；A-10 等少数用 raw 6 的 #81198=6） |
| 4 | 0 armor vehicle（车辆零甲） | #81311 | 0 | **721** 个 TUniteAuSolDescriptor（直升机、软车等）+ **32** 个反舰导弹（TUniteDescriptor）；共 753 |
| 5–27 | 1–23 甲车辆 | #81199 … #83022（每值恰 1 对象） | 1–23 | 26 个对象全部在用；raw 27 仅 #83022 / Unit_Challenger2 |
| 28–34 | 24–30 甲车辆（字段可存） | #113245–#113251 | 24–30 | **原版 0 引用**；是否可用于伤害查表未知（§4） |

> 实读单位数（固定链路：Damage→Common→Blindage→本对象）为 753 / 372 / 273 等；原始 2,204 个 `TUniteAuSolDescriptor` 之外，另有 55 个带 Damage 的 `TUniteDescriptor`（23 FOB + 32 反舰导弹），全库 2,641 个 TUniteDescriptor 中只有这 55 个有伤害槽。

### 2.2 卡面公式 `max(0, BaseBlindage − 4)` 的直接证据

| 单位 | 数据链（前 / 侧 / 后 / 顶 raw） | 卡面（前 / 侧 / 后 / 顶） | 来源 |
|---|---|---|---|
| **T-34/85** | 7 / 6 / 5 / 5（#81262 / #81198 / #81199 / #81199） | **3 / 2 / 1 / 1** | [ui_source_t34_flower_diag.png](../../../archive/screens/ui_source_t34_flower_diag.png)：軍械庫 T-34/85 卡的“裝甲”四行逐个可读 |
| **T-80UK** | 24 / 13 / 7 / 7（#82894 / #82620 / #81262 / #81262） | **20 / 9 / 3 / 3** | [ui_t80uk_clean_card.png](../../../archive/screens/ui_t80uk_clean_card.png)：軍械庫 T-80UK 卡 |
| T-80（旧档核对） | 17 / 12 / 7 / 7 | 13 / 8 / 3 / 3 | [NDF_WEAPONS.md](../../NDF_WEAPONS.md#L123-L144)（原文“装甲 −4 是常数偏移”） |
| AB.205 | 4 / 4 / 4 / 4（#81311） | 0 / 0 / 0 / 0 | 同上 L126、L143–144（“两个差得很远的单位都严格差 4”） |

- **T-34 具体**：#81262=7→3、#81198=6→2、#81199=5→1（Rear/Top 同对象），与截图完全一致。T-80UK 再给了一个 20 档的独立样本：24→20、13→9、7→3。
- 旧文档 [02-defense.md](../02-defense.md) L82–86 与 [NDF_WEAPONS.md](../../NDF_WEAPONS.md#L346-L351) 的编辑器约定也是 `max(0, BaseBlindage − 4)`；rd_mod [DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md#L180) 写“装甲显示值 = BaseBlindage − 4（22 → 18），取值域 1–34；0–4 为特殊档，同显 0 但后台不同”。
- **边界提醒：** 截图/数据直接验证的 lower bound 是 raw **4→0**、5→1、6→2、7→3、13→9、24→20；raw 2/3 的“卡面 0”来自社区说明与公式外推，本次没有找到军械库截图（raw 1–3 是否严格钳到 0 属强推断，见 §9）。
- `Name` 字段与这条公式无关：它不含数值；7 个不同档共用同一个 Name，因此也不可能用 Name 反推数值。

---

## 3. 它如何被引擎使用（与 TBlindageProperties 的关系）

```text
TUniteAuSolDescriptor.Modules["Damage"]  ── TModuleSelector.Default ──▶ TModernWarfareDamageModuleDescriptor
      .CommonDamageDescriptor ──▶ TModernWarfareCommonDamageDescriptor
      .BlindageProperties      ──▶ TBlindageProperties
                                      ├─ ArmorDescriptorFront ─┐
                                      ├─ ArmorDescriptorSides ─┤ 4 条 ObjectReference → TArmorDescriptor
                                      ├─ ArmorDescriptorRear  ─┤ （144 组、576 条边、27 个不同目标）
                                      └─ ArmorDescriptorTop   ─┘
TArmorDescriptor.BaseBlindage ──▶ TGameplayArmeArmureContainer.Values[Arme][BaseBlindage]  (伤害倍率)
```

- **唯一入边**：全库指向 TArmorDescriptor 的引用恰 **576 条 = 144 个 TBlindageProperties × 4 字段**；没有别的类引用它（已全库扫描所有对象的所有属性）。四个字段分别 144 条 → **Front 27 / Sides 16 / Rear 10 / Top 8** 个不同目标，并集 27。
- **T-34 的宿主链读数**：selector #21116 → Damage #34656 → Common #47511 → Blindage #59365 → 前 #81262 / 侧 #81198 / 后 #81199 / 顶 #81199。`TBlindageProperties` 的 4 个字段本身不存数值；只改引用不会动到被引用的 TArmorDescriptor 对象，也不会影响别的单位（参见 [TBlindageProperties 深度档案](TBlindageProperties.md)）。
- **命中面在引擎里选**：Eugen 官方 damage 页只讲按 front / back / flanks / top 分面；TBlindageProperties 档案引用与 rd_mod 反汇编证据确认面 4=顶（攻顶/集束），面 1–3 与 front/sides/rear 的逐项映射未逐条实测。本类只负责“那个面的数值”。
- **共享是常态**：144 个 TBlindageProperties 的四元组互异（144/144），但只由 27 个 TArmorDescriptor 组合出来；`#81198` 被 77 组、`#81262` 被 76 组、`#81500` 被 52 组、`#81199` 被 38 组引用。四向完全同目标的有 6 组（有效值 5 组：`#59049 [5,5,5,5]`、`#59213 [2,2,2,2]`、`#59253 [4,4,4,4]`、`#61636 [6,6,6,6]`、`#77166 [3,3,3,3]`，另 `#81094` 全 #94080）。
- **侧面只有一个 Sides 字段**（左右共用）；**车体+炮塔合并**、**无倾角/复合/反应装甲**（rd_mod DATA_MODEL）。T-34 四向卡面 3/2/1/1 是这些平坦档位的显示，不是 4 个实物厚度。

---

## 4. −4 的边界：显示偏移，不是战斗公式

这是本类最容易搞混、也最容易改错的地方。

**伤害矩阵实读（`TGameplayArmeArmureContainer` #112746，`data/ndf/everything.ndfbin`）：**
`Values` 是 65 对 `Arme → 浮点列表`（MapList）。**64 行 30 列，只有 Arme=2 行 25 列**（所以 raw 0–29 常规，0–24 在 Arme=2 行）。把某行按索引展开后与社区公式对齐：

| 行（Arme） | 读数（索引:值） | 说明 |
|---|---|---|
| **3（HE）** | 6:0.4、7:0.3、8:0.2、9:0.15、10:0.10、12:0.05、18:0.01 | 与社区表“装甲 2/3/4/5/6/8/14”的倍率逐项相等 → **列索引 = raw BaseBlindage**（6−4=2 即卡面 2） |
| **5（KE）** | 3:2.0、4:2.0、5:1.0、6:0.0 | 对应社区“装甲 0 → 2×AP；1 → 1×AP；>AP → 0” |
| **40（HEAT）** | 3:12.0、4:12.0、5:6.0、6:3.0、7:2.5 … | 列 5/6（卡面 1/2）对应 6/3；raw 4（卡面 0）=12=2×AP6 |
| **2（特种，长度 25）** | 全 0 | 只有 25 列；超出即未知 |

- **结论**：`−4` 只发生在卡面读数上；**引擎用原始 raw 当列号**。佐证：rd_mod [CLU_DAMAGE_RESEARCH.md](../../../archive/research/rd_mod-src/development/docs/CLU_DAMAGE_RESEARCH.md#L40-L44) 写猎人（18889）四向 `BaseBlindage` 全为 2，这是内部步兵档（不是界面“2 点装甲”）；`TGameplayArmeArmureContainer` 的 Arme40/42 的列 2 为 0、Arme 3 的列 2 为 1，`damage_probe.py` 直接读 `rows[Arme][2]`。
- **因此“卡面 0”至少有 4 种内部列**：raw 0（缺省/无值）、raw 2 步兵、raw 3 飞机、raw 4 车辆。raw 4 的 HE/KE 伤害不是“免伤”：HE 行 3 的列 4=1.0、KE 行 5 的列 4=2.0（即 0 甲车的 2×AP 规则）；与 raw 2（HE 1.0，但 KE/HEAT 列 2=0）不同。**别用 raw 2/3 当“0 甲车”，也别写 raw 0 当“0 甲车”。**
- **上界**：原版有 raw 28–34 的对象但 0 引用；而矩阵多数行只到索引 29（Arme=2 只到 24）。所以 raw 30–34（按公式卡面 26–30，正是字段可存的上限）**超出了 30 列矩阵**。rd_mod [COMBAT_MODEL.md](../../../archive/research/rd_mod-src/modern%20data/COMBAT_MODEL.md) 明说“装甲 26–30 没有社区数据……引擎在 26+ 时是截断到 25、回 0 还是异常，没有实测”。**不要把“社区说 5–34=1–30 甲”当成“raw 34 一定能用”**；先做 §8 的 ARM-T4。
- 这与 `Arme` 的 −4 是两回事：Arme 的 −4 是 `KE AP = Arme−4`（档位编码），BaseBlindage 的 −4 是卡面偏移。两者不是同一个公式，但都只是档位而非毫米。

---

## 5. 全库普查（2026-12-21 重算，35 个对象）

### 5.1 数量与值域

- **TArmorDescriptor = 35**；`Name` 35/35；`BaseBlindage` 34/35（唯一缺者 **#94080**）。
- 有值对象 raw **1–34 各恰 1 个**（34 个不同值）；**在用 27 个 = raw 2–27 的 26 个 + 缺值 #94080**；**8 个无任何入边**：`#113244`(raw 1) 与 `#113245–#113251`(raw 28–34)。
- 直接引用次数（576 条，按 raw）：6=126、7=96、8=62、5=61、9=31、10=28、4=20、11=20、12=18、13=13、14=13、16=10、15=9、17=9、19=7、24=7、20=6、18=5、21=5、22=5、23=4、25=4、26=4、2=4、3=4、27=1、缺值=4。合计 576。
- 使用单位数（固定链路唯一单位；含 TUniteDescriptor 的 23 FOB/32 导弹）：**#81199 811、#81311 753、#81198 555、#81334 372、#81262 297、#91337 273**、#81500 133、#81261 87、#81538 65、#81530 61、#82062 47、#82620 43、#81569 36、#81575 23、#81551 18、#82656 14、#82061 14、#82300 11、#82894 10、#84233 10、#83103 8、#82575 7、#84240 7、#84825 7、#84729 5、#83022 1、#94080 23（FOB）。
- 完整 35 行（含四向槽数、直接引用、单位数、Name）见 [附录 A](#附录-a35-个-tarmordescriptor-全表)。

### 5.2 Name：28 个不同值 / 35 对象（不是 ID）

- 最多重复：`108108023986506` 被 **raw 9、10、11、12、13、14、15** 共 **7** 个对象共用。
- `6918913535135873` 被 **raw 4（#81311）与 raw 16（#81575）** 共用。
- 其它 26 个 Name 各 1 个。T-34：前 `...504`、侧 `...503`、后/顶 `...502`。
- 工作区没有 `*.dic` 文件（游戏安装目录里也未见未打包的 `*.dic`），所以无法把 28 个 hash 解成文本；全库也**没有任何属性引用 Name**（它只是 u64 值）。用法：克隆时照抄，不要当唯一键、不要按它判断数值、不要用它去重。

### 5.3 “#94080/#81094 未用”是旧口径错误

旧浅层档案（以及同批 TBlindageProperties 初稿，后已由 deep-blindage 修正）曾把 144 个 TBlindageProperties 记成 143 在用，把 `#81094` 四向全指的 `#94080` 记为未用/坏模板。这次逐条走全库（含 `TUniteDescriptor`）得到：

```text
Building_FOB_ANZ #20835  (TUniteDescriptor)
 └ Modules["Damage"] → TModuleSelector #34309
      Default → TModernWarfareDamageModuleDescriptor #47204
        CommonDamageDescriptor → TModernWarfareCommonDamageDescriptor #58906
          BlindageProperties → TBlindageProperties #81094
            Front/Sides/Rear/Top → TArmorDescriptor #94080  （只写 Name，没有 BaseBlindage）
```

- 23 个 `Building_FOB_*` 全部走这条链（TUniteDescriptor）；#47204、#58906 也因此**不是未用对象**（与已验收的 [TModernWarfareDamageModuleDescriptor 深度档案](TModernWarfareDamageModuleDescriptor.md) 一致：4 个旧“未用” Damage 模块 = 23 FOB + 32 反舰导弹在用；2 个旧“未用” Common 也被它们使用）。
- 因此：**TBlindageProperties 在用 144/144**（旧“143/144”应更正）；**TArmorDescriptor 在用 27/35**（旧“26/35”只统计 TUniteAuSolDescriptor）。
- #94080 仍然**不建议当模板**：它缺 `BaseBlindage`，全库仅此 1 例；只适合被 FOB 这种“没有装甲需求”的实体共享。若克隆它，必须显式补 BaseBlindage。
- 同类“未用”修正还有：反舰导弹 `#111318 → #59253 → #81311 raw 4`（rd_mod [WEAPON_TARGET_SYSTEM.md](../../../archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md#L75-L78)），说明 #81311 也被 32 个反舰导弹 TUniteDescriptor 引用。

### 5.4 与 `TBlindageProperties` 的 576 条边

| 面字段 | 引用条数 | 不同 TArmorDescriptor 数 | 最热目标（次数） |
|---|---:|---:|---|
| `ArmorDescriptorFront` | 144 | 27 | #81198 9、#81262 9、#81500 9、#81575 9、#82300 9、#81261 8、#81530 7 … |
| `ArmorDescriptorSides` | 144 | 16 | #81198 21、#81262 20、#81530 17、#81261 15、#81538 15、#81500 12 … |
| `ArmorDescriptorRear` | 144 | 10 | #81198 47、#81262 34、#81500 24、#81199 21、#81261 8 … |
| `ArmorDescriptorTop` | 144 | 8 | #81198 49、#81262 33、#81199 28、#81500 17、#81311 14 … |

- 144 个 TBlindageProperties 四字段 100% 填满（无缺字段）；**后=顶同目标 75/144**（含 T-34 的 #81199，#81199 被 21 次 Rear + 28 次 Top 引用）。
- 目标共享：#81198 同时是最热前/侧/后/顶（9/21/47/49）；#81262 为 9/20/34/33；#81199 为 4/8/21/28；#81311 为 1/2/3/14（多用于顶甲 0）。共用对象是设计常态，不是“错误”。

---

## 6. 拼装怎么用（对象页 / `unit_editor.py`）

**看链（只读）：**

```powershell
python core\unit_editor.py tree Unit_T34_85M
python core\unit_editor.py show tarmordescriptor_81262
python core\unit_editor.py show tblindageproperties_59365
```

默认项目 `data/editor/project.json` 已导入 T-34 的 206 个模块，id 就是 `tarmordescriptor_81262`、`tblindageproperties_59365`、`tmodernwarfarecommondamagedescriptor_47511`、`tmodernwarfaredamagemoduledescriptor_34656`（`/unit` 对象页沿 Unit → 模块表 Damage → Damage 模块 → Common → BlindageProperties → 4 个装甲对象 逐层点击）。

### 6.1 路线 A：新的 BaseBlindage（例：把 T-34 前甲改为 raw 30 → 卡面 26）

```powershell
# ① 只克隆并改前甲；Name 随克隆带过去（原 108108023986504）
python core\unit_editor.py clone-module tarmordescriptor_81262 --id g_armor_front
python core\unit_editor.py set g_armor_front BaseBlindage 30

# ② 克隆护甲组，只换 Front 引用；Sides/Rear/Top 保持原引用
python core\unit_editor.py clone-module tblindageproperties_59365 --id g_blindage
python core\unit_editor.py set g_blindage ArmorDescriptorFront @g_armor_front

# ③ Common 指新组
python core\unit_editor.py clone-module tmodernwarfarecommondamagedescriptor_47511 --id g_common
python core\unit_editor.py set g_common BlindageProperties @g_blindage

# ④ Damage 指新 Common，并接回单位的 Damage 槽
python core\unit_editor.py clone-module tmodernwarfaredamagemoduledescriptor_34656 --id g_dmg
python core\unit_editor.py set g_dmg CommonDamageDescriptor @g_common
python core\unit_editor.py link Unit_T34_85M DamageController g_dmg

# ⑤ 校验
python core\unit_editor.py check
python core\unit_editor.py tree Unit_T34_85M
```

> 注意 raw 30 只是格式示例；原版未用，伤害表可能越界（§4、ARM-T4）。做正式实验前先用安全值（7→11 等）。

### 6.2 路线 B：只换现成档位（不改数值，不新建 TArmorDescriptor）

例如“正面从 #81262 raw 7 换成 #82300 raw 17（卡面 13）”：只需 clone `tblindageproperties_59365` → `set ... ArmorDescriptorFront @tarmordescriptor_82300`，然后走上 ③④⑤（clone Common、clone Damage、link）。**不要**为了换引用去 clone 目标装甲对象；原版 35 个对象覆盖了所有 raw 值 1–34，直接复用即可（rd_mod 的 `equipment_polish/build_data.py` 就是这么按 `tiers={BaseBlindage: oid}` 做的）。

### 6.3 模板速查

| 用途 | 模板 TBlindageProperties | 四向 raw（F/S/R/T） | 指向的 TArmorDescriptor | 备注 |
|---|---|---:|---|---|
| 中甲（T-34 链） | `#59365` | 7 / 6 / 5 / 5 | 81262 / 81198 / 81199 / 81199 | 33 单位共用；后=顶 |
| 零甲车辆（四向） | `#59253` | 4 / 4 / 4 / 4 | 81311 ×4 | 499 单位（467 AuSol + 32 反舰导弹）；不要写 raw 0 |
| 步兵 | `#59213` | 2 / 2 / 2 / 2 | 81334 ×4 | 372 单位；内部步兵档 |
| 固定翼 | `#77166` | 3 / 3 / 3 / 3 | 91337 ×4 | 273 单位 |
| 全 1 甲 | `#59049` | 5 / 5 / 5 / 5 | 81199 ×4 | 220 单位 |
| 重坦（Challenger 2） | `#61997` | 27 / 15 / 10 / 8 | 83022 / 81551 / 81530 / 81500 | 前 27=卡面 23 |
| 重坦（Leopard 2A5） | `#65054` | 26 / 13 / 8 / 7 | 84825 / 82620 / 81500 / 81262 | 可作现代坦克模板 |

### 6.4 拼装顺序为什么必须是“自下而上”

`clone-module` 只做**浅拷贝**：复制出来的对象仍然引用原来的下层（`TBlindageProperties` 仍指向原 Common、`Common` 仍指向原 Blindage、原装甲对象）。所以只克隆 `TArmorDescriptor` 而不改父链=新对象无人引用；只克隆 `TBlindageProperties` 而不克隆 Common/Damage=单位还走原链。必须按 **装甲对象 → TBlindageProperties → Common → Damage → 单位 Damage 槽** 逐层换引用。反过来只“改”原共享对象（例如直接 `set tarmordescriptor_81262 BaseBlindage 11`）会立刻影响 297 个单位（96 条槽），是**不可接受**的改法。

---

## 7. 坑（改前先读）

1. **共享**：#81262 96 条 / 76 组、#81198 126 / 77、#81199 61 / 38（使用单位数 811）；任何 `set` 原对象都是“全服改甲”。先 clone。
2. **两层共享都要克隆**：装甲对象本身、TBlindageProperties、Common、Damage 至少四层（T-34 的 #59365 33 单位、#47511 33 单位/2 模块、#34656 28 单位）。`clone-module` 不是 deep clone。
3. **卡面 ≠ 内部档**：−4 是显示偏移；伤害列 = raw。显示 0 的 raw 2/3/4 分别步兵/飞机/车辆，不可互换（§4）。
4. **#94080 不是死对象**：它在用（23 FOB），但缺 `BaseBlindage`、只写 Name；不要当模板，也不要说“#81094 未用”。旧“26 在用”加 FOB 后是 27；旧“143/144”加 FOB 后是 144/144。
5. **高值陷阱**：raw 28–34 有对象、无引用；多数行 30 列、Arme=2 行 25 列。写 34 不一定得到可用的 30 甲；先 ARM-T4，离线备份。
6. **Name 不是 ID**：28 个值 / 35 对象；7 个不同档共用 `...506`。不要用 Name 选模板/去重；`.dic` 不在库中，无法解文本。
7. **后=顶常见**：T-34 Rear 与 Top 都 #81199；零甲组 #59253 四向全 #81311。改一向前确认其余三向是否也指同一对象；需要分开就先 clone 装甲对象。
8. **不要照抄原对象的 `Name` 到别的数值**（会产生重复标签；虽然大概无害，但混淆）；克隆时原样复制即可。也不要改 `Name` 试图改数值。
9. **本类只做 4 个平坦面**：无左右侧之分（共 Sides）、车体+炮塔合并、无倾角/复合/反应装甲；需要 ERA 等附加层只能换用更高 raw 档，不是本类字段。
10. **只换引用不会改别人，但必须把整条上链接回单位**；只 clone 一个对象不会生效（§6.4）。最后必须 `unit_editor.py check`。
11. **T-34 链不是 T-34 专属**：#59365 33 单位含 AMX-13 / AMX-10P / Rooikat / BMP1D / BTR90；#47511 还被 #34677 用（5 单位）。只改 T-34 必须逐层 clone 并让 selector #21116 指新 Damage 模块。
12. **不要把 Name / BaseBlindage 缺省当 0**：NDF sparse（未设置 ≠ 0）。#94080 缺字段的运行时效果未实测。

---

## 8. 测试规格（全部 `not_run`；由 lead 的统一测试通道执行）

| id | what（具体改法/对照） | 预期结果 / 判别 |
|---|---|---|
| **ARM-T1** | `import Unit_T34_85M`；按 §6.1 clone 前甲 #81262→raw 11 与上链，link 回单位。看军械库卡面 & 正面/侧面 AP 命中。 | 卡面前甲 3→7，侧仍 2、后/顶仍 1；正面更难击穿。若不变化，先查是否 link 到 Damage 槽/是否重读了原链。 |
| **ARM-T2** | 克隆 #81262 与上链，分别设 raw=5/4/3/2；看卡面 + 用 Arme 3 HE / 5 KE / 40 HEAT 打正面。 | 卡面应为 1/0/0/0；HE 行 3 的列 2/3/4 都为 1.0，但 KE/HEAT 下不同（KE 行 5：列2=0、列3/4=2.0；HEAT 行 40：列2=0、列3/4=12.0）。证明 raw 2 步兵档与 raw 4 零甲车不同。 |
| **ARM-T3** | 克隆前甲设 raw=4（卡面 0）与 raw=5（卡面 1）对照；用 Arme=5 KE 或 Arme=40 HEAT 从正面打。 | 若按 raw 列：raw4 伤害 = raw5 的 2 倍（KE 行 5 列4=2.0 vs 列5=1.0；HEAT 行 40 列4=12.0 vs 列5=6.0）。若按卡面 0/1 查表，会得列 0/1 的不同结果（HE 列0=0.25 等）→ 可证伪“−4 只是显示”。预期前者成立。 |
| **ARM-T4** | 克隆 #83022（raw 27）或 #81262 并上链，设 raw=28/29/30/34；记录卡面、AP/HE 实伤、是否报错/崩溃。 | 卡面应 24/25/26/30；伤害表边界（多数 30 列、Arme=2 25 列）未知：记录截断/回退/异常，判定最高可用 raw。**离线单机、先备份**。 |
| **ARM-T5** | 核对 FOB 链 `Building_FOB_ANZ #20835 → selector #34309 → #47204 → Common #58906 → #81094 → 4×#94080`；克隆后比较 #94080 缺省 vs 显式 raw 0 / raw 4 的校验与 FOB 受 HE/AP 伤害。 | 预期缺省按 0（矩阵列 0，HE 行 3 列0=0.25）回退；确认 23 个 FOB 都走该链，且 #94080 不是未用对象。 |
| **ARM-T6** | 克隆 T-34 前甲（raw 保持 7），把 Name 改成 0 或别的 hash（如 108108023986497），上链、读回；看卡面/提示/实伤。 | 预期无任何变化 → Name 是标签/遗留；若某处变化，记录位置（显示文本/本地化 key）。 |

（还可以做“只换引用”的 D5 原实验：把克隆组的 Front 改为 #82300 raw 17 → 卡面 3→13；见 §6.2。本次把它归入 T1 的对照即可。）

---

## 9. 未解 / 不确定

- **Name 文本与用途未解**：28 个 hash 的文本不在库内（无 `.dic`）；raw 9–15 共用一个 hash、raw 4/16 共用一个 hash 的原因；是否显示在某处/是否仅调试。
- **#94080 缺 `BaseBlindage`** 的运行时回退：0？报错？未实测（ARM-T5）。
- **raw 28–34 / raw 30–34** 是否合法：多数行 30 列、Arme=2 行 25 列；截断/越界/回退/异常未测（ARM-T4）。
- **raw 1–3 的卡面钳位**：社区说 0–4 同显 0（2 步兵、3 飞机）；本次截图只直接验证 raw≥4 的 −4（AB.205 4→0、T-34 5–7、T-80UK 7/13/24、T-80 7/12/17）。raw 2/3 的军械库截图未找到 → `max(0,·)` 对 1–3 是强推断。
- **raw 1 与 raw 28–34 为何完整存在却 0 引用**（预留/历史残留/给 mod 用）无证据；144 个 TBlindageProperties 为何恰好组合成这些 27 个对象也无文档。
- **“显示 0”的实战差异**：raw 2/3/4/缺省之间的实际伤害差（矩阵列不同）未在统一通道实测（ARM-T2/T3/T5）。
- **面索引 1–3 与 Front/Sides/Rear 的逐项对应**未逐条实测（4=顶已由 rd_mod 反汇编/官方口径佐证）；命中面归类的引擎阈值属本类之外。
- **除伤害表外是否还有消费者**（压制/溅射/撞击等）未穷尽；本类自身无出边，只能通过全库引用面判断。

---

## 10. 来源

**仓库内文档 / 数据**
- [UNIT_AUTHORING_GUIDE.md §3.5 伤害与护甲](../../UNIT_AUTHORING_GUIDE.md#L316-L339)：护甲就是 4 个 TArmorDescriptor（Name + BaseBlindage），没有全局 Armor.ini；§4.4 的 clone-module / 接回流程。
- [NDF_WEAPONS.md §四](../../NDF_WEAPONS.md#L123-L144)：−4 常数偏移，T-80 17/12/7/7→13/8/3/3；AB.205 4/4/4/4→0/0/0/0；[§九 编辑器约定](../../NDF_WEAPONS.md#L346-L351) `max(0, BaseBlindage−4)`。
- [NDF_DATA_GRAMMAR.md §1.3/§2](../../NDF_DATA_GRAMMAR.md)：LocalisationHash / ObjectReference / 稀疏实例。
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md)：TArmorDescriptor 35 实例、2 属性。
- [02-defense.md §TArmorDescriptor](../02-defense.md)：旧浅层档案（26 在用需按全库更正为 27）。
- [TBlindageProperties 深度档案](TBlindageProperties.md) / [TBlindageProperties.json](../../../data/modules/deep/TBlindageProperties.json)：四向宿主（已按全库口径修正：144/144 在用、#81094=23 FOB、#111318=32 反舰导弹）。
- [TModernWarfareDamageModuleDescriptor 深度档案](TModernWarfareDamageModuleDescriptor.md)：209 Damage / 152 Common 全部在用；23 FOB + 32 反舰导弹 TUniteDescriptor；T-34 链。
- [CLU_DAMAGE_RESEARCH.md L40–44, L54–56](../../../archive/research/rd_mod-src/development/docs/CLU_DAMAGE_RESEARCH.md)：猎人 raw 2 = 步兵档；HEAT 列2=0 / HE 列2=1；CFA2A1 全局表。
- [DATA_MODEL.md L180, L297](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md)：显示 = BaseBlindage−4；1–34；0–4 特殊档；65×30 表；四向无倾角。
- [WEAPON_TARGET_SYSTEM.md L75–78](../../../archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md)：反舰导弹 Common #111318→#59253→#81311 raw 4。
- [COMBAT_MODEL.md §2/§3/§7](../../../archive/research/rd_mod-src/modern%20data/COMBAT_MODEL.md)：HE/KE/HEAT 公式与装甲 0/1 特例；原版最高正面 23 = Challenger 2；装甲 26–30 无社区数据。
- rd_mod `tools/runtime/damage_probe.py` L36–46、L64–70：`rows[Arme][2]`、从 `BaseBlindage` 取 sides。
- 截图：[ui_source_t34_flower_diag.png](../../../archive/screens/ui_source_t34_flower_diag.png)（T-34/85 装甲 3/2/1/1）；[ui_t80uk_clean_card.png](../../../archive/screens/ui_t80uk_clean_card.png)（T-80UK 20/9/3/3）。
- [WGRD Mod Toolkit `units.md` L18–26](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md)：只写 `Armor (BaseBlindage) — Protection rating for the selected facing`，**没有 −4**。
- [values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md)：显示换算表无装甲项，Unset≠0。

**社区（外部）**
- [Modding guide wargame red dragon §Unit armour](https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic)：`1 = unused?; 2 = infantry; 3 = 0 armor plane; 4 = 0 armor vehicle; 5-34 = 1-30 armor on vehicle`；并说明 TBlindageProperties 是指向 TArmorDescriptor 的引用组（全文抓取超时，使用搜索摘要）。
- [TK3600's cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)：armor 定位链 `tmoduleselector > TModernWarfareDamageModuleDescriptor > CommonDamageDescriptor > TBlindageProperties`；common armor values。
- [CSDN mod 修改教程](https://blog.csdn.net/dear_Wally/article/details/127155816)：`ArmorDescriptor*.BaseBlindage` 四向（搜索摘要）。
- 检索关键词：`TArmorDescriptor`、`BaseBlindage`、`BlindageProperties`、`ArmorDescriptorFront`、`Wargame Red Dragon armor −4`、`unit armour`；未找到 Eugen 官方 TArmorDescriptor 字段说明。

---

## 附录 A：35 个 TArmorDescriptor 全表

> `F/S/R/T 槽数` = 四个 TBlindageProperties 字段引用该对象的条数；`直接引用` = 四者之和（全库仅此一种入边，合计 576）；`单位数` = 沿固定 Damage 链可到达该对象的唯一单位数（TUniteAuSolDescriptor + TUniteDescriptor，含 32 导弹/23 FOB）。`卡面` 对缺值按 0 记（**推断**）。

| id | BaseBlindage | 卡面 | F/S/R/T 槽数 | 直接引用 | 单位数 | 在用 | Name |
|---|---:|---:|---|---:|---:|---|---|
| #113244 | 1 | 0 | 0/0/0/0 | 0 | 0 | 否 | 108108023986498 |
| #81334 | 2 | 0 | 1/1/1/1 | 4 | 372 | 是 | 108108023986500 |
| #91337 | 3 | 0 | 1/1/1/1 | 4 | 273 | 是 | 108108023986501 |
| #81311 | 4 | 0 | 1/2/3/14 | 20 | 753 | 是 | 6918913535135873 |
| #81199 | 5 | 1 | 4/8/21/28 | 61 | 811 | 是 | 108108023986502 |
| #81198 | 6 | 2 | 9/21/47/49 | 126 | 555 | 是 | 108108023986503 |
| #81262 | 7 | 3 | 9/20/34/33 | 96 | 297 | 是 | 108108023986504 |
| #81500 | 8 | 4 | 9/12/24/17 | 62 | 133 | 是 | 108108023986505 |
| #81261 | 9 | 5 | 8/15/8/0 | 31 | 87 | 是 | 108108023986506 |
| #81530 | 10 | 6 | 7/17/4/0 | 28 | 61 | 是 | 108108023986506 |
| #81538 | 11 | 7 | 5/15/0/0 | 20 | 65 | 是 | 108108023986506 |
| #82062 | 12 | 8 | 7/11/0/0 | 18 | 47 | 是 | 108108023986506 |
| #82620 | 13 | 9 | 3/10/0/0 | 13 | 43 | 是 | 108108023986506 |
| #81569 | 14 | 10 | 7/6/0/0 | 13 | 36 | 是 | 108108023986506 |
| #81551 | 15 | 11 | 6/3/0/0 | 9 | 18 | 是 | 108108023986506 |
| #81575 | 16 | 12 | 9/1/0/0 | 10 | 23 | 是 | 6918913535135873 |
| #82300 | 17 | 13 | 9/0/0/0 | 9 | 11 | 是 | 6918913535135874 |
| #82656 | 18 | 14 | 5/0/0/0 | 5 | 14 | 是 | 6918913535135875 |
| #82061 | 19 | 15 | 7/0/0/0 | 7 | 14 | 是 | 6918913535135876 |
| #83103 | 20 | 16 | 6/0/0/0 | 6 | 8 | 是 | 6918913535135877 |
| #84240 | 21 | 17 | 5/0/0/0 | 5 | 7 | 是 | 6918913535135878 |
| #84233 | 22 | 18 | 5/0/0/0 | 5 | 10 | 是 | 6918913535135879 |
| #82575 | 23 | 19 | 4/0/0/0 | 4 | 7 | 是 | 6918913535135880 |
| #82894 | 24 | 20 | 7/0/0/0 | 7 | 10 | 是 | 6918913535135881 |
| #84729 | 25 | 21 | 4/0/0/0 | 4 | 5 | 是 | 6918913535135882 |
| #84825 | 26 | 22 | 4/0/0/0 | 4 | 7 | 是 | 6918913535135937 |
| #83022 | 27 | 23 | 1/0/0/0 | 1 | 1 | 是 | 6918913535135938 |
| #113245 | 28 | 24 | 0/0/0/0 | 0 | 0 | 否 | 6918913535135939 |
| #113246 | 29 | 25 | 0/0/0/0 | 0 | 0 | 否 | 6918913535135940 |
| #113247 | 30 | 26 | 0/0/0/0 | 0 | 0 | 否 | 6918913535135941 |
| #113248 | 31 | 27 | 0/0/0/0 | 0 | 0 | 否 | 6918913535135942 |
| #113249 | 32 | 28 | 0/0/0/0 | 0 | 0 | 否 | 6918913535135943 |
| #113250 | 33 | 29 | 0/0/0/0 | 0 | 0 | 否 | 6918913535135944 |
| #113251 | 34 | 30 | 0/0/0/0 | 0 | 0 | 否 | 6918913535135945 |
| #94080 | 缺 | 0 | 1/1/1/1 | 4 | 23 | 是（仅 FOB） | 108108023986497 |

## 附录 B：复算方法（可重现）

`data/ndf/everything.ndfbin` 用 `core/ndf.py` 加载（无需启动游戏）。关键步骤：

1. `cls = n.classes; [o for o in n.objects if cls[o.class_id]=="TArmorDescriptor"]` → 35。
2. `n.properties` 中 `class_id == 202` 的声明 → 仅 `Name`、`BaseBlindage` 两个 pid（1209/1210）。
3. 递归展开所有对象的 `ObjectReference`（含 LIST/MAP/MAPLIST 内的）得到入边；指向 TArmorDescriptor 的入边全部来自 TBlindageProperties 的 4 个字段（576 条）。
4. 正向可达：从全部 `TUniteAuSolDescriptor` + `TUniteDescriptor` 的 `Modules["Damage"]` 出发，**只走固定类链** `TModuleSelector → TModernWarfareDamageModuleDescriptor → TModernWarfareCommonDamageDescriptor → TBlindageProperties → TArmorDescriptor`。不要走通用对象图的全部引用：`TransportListAvailableForSpawn` 等旁路会把“可运输载具”误算成装甲使用者（例如 #81198 若按通用可达会虚增到 1,394 单位，按固定链是 555）。
5. 完整 35 行结果已写入本文件附录 A 与 JSON 的 evidence；T-34 的链路可用 `core/nest_graph.py Unit_T34_85M` 或 `unit_editor.py tree Unit_T34_85M` 复核。

---

## 审计补录 · 数据依据（2026-12-22）

- 数据依据（本地从正版游戏提取的 data/ndf/everything.ndfbin，SHA-256 6b829a65…9dc2c8；2026-12-22 来源审计补录）：数据（2026-12-21 用 core/ndf.py 对 data/ndf/everything.ndfbin 全量重算）：TArmorDescriptor 35 个实例；类声明恰 2 个属性：Name（pid 1209，LocalisationHash）与 BaseBlindage（pid 1210，UInt32）。34 个实例写 2 属性、1 个只写 Name（#94080）；无其它属性、无 ObjectReference。
