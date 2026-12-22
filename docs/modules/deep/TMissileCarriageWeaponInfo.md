# TMissileCarriageWeaponInfo · 导弹挂载武器信息（深度档案）

> **状态** `needs_test`（EXP-02 已 passed → 建议 deep_state=tested） — 结构/计数/引用/公式=确定；`Count` 的可见枚数语义=EXP-02 实机 passed；`MissileType`/`MountingType` 语义与“是否影响开火”=推测/待测（其余实验 not_run）。
> **数据基准**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串，Build 131544）。本轮用 `core/ndf_explore.Model` 只读重算；统计脚本都在 `%TEMP%`，未写 NDF、未启动游戏。
> **机器可读版**：[TMissileCarriageWeaponInfo.json](../../../data/modules/deep/TMissileCarriageWeaponInfo.json) · 作者 `deep-missileinfo` · 2026-12-21

## 0. 结论先行

- **是什么**：导弹挂载外观链的叶子——**一条“可见武器组”**（711 个）。每个宿主单位的 `Modules["MissileCarriage"] → TModuleSelector → TMissileCarriageModuleDescriptor → TMissileCarriageConnoisseur → WeaponInfos[]` 把它挂上去。它只有 **4 个标量属性、0 个 ObjectReference 出边**。
- **四个值**：`WeaponIndex` = 宿主某炮塔的 **`TagIndex`**（`tourelleN` 的 N；711/711，**不是列表下标**）；`MissileType` = 1 对空/A2A、2 对地/A2G；`Count` = 该组**可见弹体枚数**（711/711 = 该炮 `Salves[SalvoStockIndex] × NbTirParSalves` 的镜像）；可选 `MountingType` = 1 火箭巢 / 2 炸弹（仅 174/711、只在 MissileType=2）。
- **规模/关系**：711 info、489 个 conn、489 个宿主单位（每单位 1–6 条：1:284、2:194、3:7、4:3、6:1）；入边只有 `TMissileCarriageConnoisseur.WeaponInfos`（711 条，**每 info 恰 1 条、无共享**）；出边 0。**T-34 没有本类**（`Unit_T34_85M #19914` 没有 MissileCarriage 模块，也递归不到任何 `TMissileCarriage*` 对象）。
- **已实测（唯一）EXP-02**：只把 A-10 `#77150` 的 `Count` 6→5 → 兵工廠预览模型上白色 Maverick **6→5**；面板仍 `AGM-65B Maverick … x6`（`Salves[2]=3 × NbTirParSalves=2` 不变）。**Count=2 的构建两次在 A-10 预览崩溃**（原因未定）。**没有开过火**。
- **社区口径**：Steam “help for modding”：`WeaponIndex` = 对应 `TTurret____Descriptor` 的 `TagIndex`；`A2A = 1, A2G = 2`；`Count = Number of weapon`，要等于总 ammo 否则 won't work；`MountingType` = 选挂架，`null = anywhere, 1 = Rocket Pods, 2 = Air to Ground`。TK3600 wiki 只有一句 `mounting type 2 = inner`。**两者对 2 有冲突**；`schema_reference` 的 “2=内置” 没有独立证据。

```text
TUniteAuSolDescriptor.Modules["MissileCarriage"]        489 个宿主（每单位恰 1 槽）
  → TModuleSelector #32307 …                            489 个；controller=MissileCarriageController
       Selection → 共享 TModuleSelectorFilter #34410     （condition #47305；不要改）
       Default   → TMissileCarriageModuleDescriptor #45204 …   489 个
                        ControllerName = "MissileCarriageController"
                        Connoisseur → TMissileCarriageConnoisseur #56845 …  489 个
                           ├ MeshDescriptor → TResourceMultiMaterialMesh（宿主高模）
                           ├ PylonSet       → TMultiPylonSet（7 个共享对象）
                           └ WeaponInfos[]  → TMissileCarriageWeaponInfo #77150   ← 本类（711 个）

软绑定（不是 ObjectReference）：
 宿主 TUniteAuSolDescriptor.Modules["WeaponManager"] → TModuleSelector → TWeaponManagerModuleDescriptor
   └ TurretDescriptorList[] → 炮塔.TagIndex   ←────────────── WeaponIndex（711/711 命中）
        └ MountedWeaponDescriptorList[] → TMountedWeaponDescriptor → TAmmunition
                 Salves[SalvoStockIndex] × NbTirParSalves  ←── Count（711/711 相等）

外观侧的“另一半”：
 宿主 TDepictionTemplate.SubDepictionGenerators[0] → TMissileCarriageSubDepictionGenerator #77138 …（389 宿主 / 382 个）
   ├ Missiles[] → TMissileCarriageSubDepictionMissileInfo #91307–#91312（1824 条；同 WeaponIndex + MissileIndex 1..Count）
   └ Pylons → TMultiPylonSet（与 conn.PylonSet 同一对象）
        Depiction → TDepictionTemplate → Selector(TDepictionMissileSelector).PhysicalProperty
                    = "tourelle{WeaponIndex}_missile_{MissileIndex}"（如 tourelle2_missile_1）
```

## 1. 它的位置：入边 / 出边 / 宿主

### 1.1 入边：只有 `TMissileCarriageConnoisseur.WeaponInfos`

- 全对象图递归扫描（含 List/Map/MapList）：指向本类的 **711 条边，全部来自 `TMissileCarriageConnoisseur.WeaponInfos`**；489 个不同 conn；**每个 info 入度恰 1**（`{1:711}`），0 共享、0 未引用、0 其它类/字段引用（`TModuleSelector.Default`、`TModuleSelectorFilter.Descriptor`、`TUniteAuSolDescriptor.Modules` 都 0 条）。
- **出边 = 0**：4 个声明属性全是标量，没有 ObjectReference/List/Map 子对象。
- conn 的 `WeaponInfos` 长度：`1:284、2:194、3:7、4:3、6:1`（总 711）——与宿主单位的 info 数分布相同；唯一 6 条的是 `Unit_Udaloy_II #20293`。

### 1.2 宿主链（1:1:1:1）

- 489 个 conn 各被 **1** 个 `TMissileCarriageModuleDescriptor.Connoisseur` 指向（489/489，互异）；每个 module 各被 **1** 个 `TModuleSelector.Default` 指向；每个 selector 各在 **1** 个 `TUniteAuSolDescriptor.Modules['MissileCarriage']` 槽。→ **489 个不同宿主单位，每单位恰 1 槽**。
- **489/489 宿主同时有 WeaponManager**；全库 2,204 个 `TUniteAuSolDescriptor` 里只有这 489 个有 MissileCarriage。
- 宿主 Factory 分布（`Factory` 是兵种页签）：**7 空军 261、13 支援 69、11 直升机 64、12 海军 45、8 车辆 30、10 侦察 19、9 坦克 1**。不只是飞机。
- **T-34 没有**：`Unit_T34_85M #19914` 的 25 条 Modules 键没有 `MissileCarriage`；从它递归可达的对象中没有任何 `TMissileCarriage*` 类（0 个）。全库 489 个宿主里也没有 T-34。

## 2. 四个声明属性（全表，覆盖全部声明）

| 属性 | prop_id | 类型 | 填充 | 一句话 | 典型值 / 改法 |
|---|---:|---|---:|---|---|
| **`WeaponIndex`** | 1083 | UInt32 | 711/711 | 本组对应的炮塔槽位 = 宿主炮塔的 **`TagIndex`**（不是列表下标） | 1–7：1:128、2:336、3:228、4:11、5:5、6:2、7:1；A-10 `#77150`=2、AH-64 `#74775`=2 / `#74776`=3、Kub `#59050`=1。填目标炮塔的 TagIndex。 |
| **`MissileType`** | 1084 | Int32 | 711/711 | 武器类别枚举：**1=A2A（对空） / 2=A2G（对地）**（社区 + 数据旁证，非官方字面量） | 1:332、2:379。A-10/AH-64/炸弹=2，Kub/HAWK=1。只用 1/2；改前实测。 |
| **`Count`** | 1085 | UInt32 | 711/711 | 该组**可见弹体枚数** = 玩法总弹数的镜像 | 1–128（31 个值）；4:224、2:220、8:53、6:45、3:27、12:27、16:15、64:14、32:10…；A-10=6、AH-64=38/8、Kub=3。算 `Salves[stock]×NbTirParSalves`；改弹数请改 WeaponManager 并同步。 |
| `MountingType` | 1109 | Int32（可选） | 174/711（24.5%） | 挂架/挂载类别：**1=火箭巢、2=炸弹**；只在 MissileType=2 | 1:81、2:93、未写 537。1 全匹配 TTurretUnitDescriptor（无 MissileDescriptor），2 全匹配 TTurretBombardierDescriptor（ProjectileType=4）。普通导弹省略；原版无 0/3。 |

### 2.1 `WeaponIndex` — 炮塔槽位（软绑定 711/711）

- 对每条 info 读宿主 `WeaponManager.TurretDescriptorList[]` 各炮塔的 `TagIndex` 集合，**711/711 能查到相等值**；每宿主 TagIndex 无重复，因此 (宿主, WeaponIndex) 唯一指向一座炮塔。
- 匹配炮塔类：**TTurretUnitDescriptor 460、TTurretTwoAxisDescriptor 158、TTurretBombardierDescriptor 93**（没有 `TTurretInfanterieDescriptor`——它没有 TagIndex）。
- 值域 1–7：`1:128、2:336、3:228、4:11、5:5、6:2、7:1`。
- 例：A-10 `#77150`=2 ↔ `TTurretUnitDescriptor #56840`（`Tag="tourelle2"`、`TagIndex=2`、`MountedWeaponDescriptorList=[#77145]`）；`#77145.SalvoStockIndex=2`。**第 2 座炮塔的列表下标是 1 而不是 2**——这是最常见的坑。
- 它**不是** `SalvoStockIndex`、**不是** `EffectTag`、**不是** `Tag` 字符串。

### 2.2 `MissileType` — 1/2 枚举（语义为强推测）

- 711/711 写出，只有两值：**1:332、2:379**。RTTI 中有独立枚举 `TPropertyTraits<W4Type@TMissileCarriage>`（`re_rtti.txt` L8546 / L8600），说明它确是一个 C++ 枚举字段。
- 社区（Steam）：`A2A = 1, A2G = 2`。数据旁证：**MissileType=1 的 332 条，其匹配炮塔挂载的弹药 332/332 都带对空射程**（`PorteeMaximaleHA` 或 `PorteeMaximaleTBA` > 0）；MissileType=2 以 AGM / ATGM / 反舰 / 火箭巢 / 炸弹为主（A-10 Maverick、AH-64 Hellfire、Exocet、A37B 炸弹）。MType=2 中也有 17 条所在炮塔的弹药带对空射程（同炮塔混装，如 Stormer 的 Starstreak air/sol、OHP 的 SM-1/Harpoon）——所以“按 info 绑定哪一条弹药”无法从数据里直接证明。
- 组合：`(1,∅)332、(2,∅)205、(2,1)81、(2,2)93`。**MissileType=1 从不带 MountingType**。
- 它不是弹种/伤害类型；伤害、制导在 `TAmmunition`（`MissileDescriptor`、`Guidance` 等）。

### 2.3 `Count` — 可见枚数 / 备弹镜像（EXP-02）

- 711/711 等于“匹配炮塔上至少一个挂载的总弹数”：`Salves[SalvoStockIndex（缺省 0）] × TAmmunition.NbTirParSalves`。**707 条唯一命中；4 条各命中同炮塔的两个同数挂载**（Stormer `#70420/#70421`、OHP `#74159/#74160`，都 Count=16）；0 条无命中。
- 值分布：1–128，共 31 个值：4:224、2:220、8:53、6:45、3:27、12:27、16:15、64:14、32:10、1:9、14:9、38:9、96:6、24:5、5:4、128:4、10:3、18:3、20:3、36:3、76:3、80:3、40:2、48:2、72:2、7/22/25/28/30/44 各 1。
- 例：**A-10 #77150 = 6 = Salves[2]=3 × NbTir=2**；AH-64 `#74775` = 38 = `Salves[2]=2 × 19`，`#74776` = 8 = `Salves[0]=8 × 1`；2K12 Kub `#59050` = 3 = `Salves[0]=1 × 3`。
- 按 MountingType 看 Count：未写 537（max 96）、1 的 81（max 128、min 4）、2 的 93（max 30、min 1）。Count=128 的 4 条都是 MountingType=1 火箭巢：`#76097`（Mi-4）、`#76109`（Mi-4A）、`#76191`（Mi-4_Rocket_NK）、`#77045`（Z-5_Assault_CHI）。
- **EXP-02**：只改 Count 6→5，模型可见枚数 6→5，**面板 x6 不变**（证明不改玩法弹数）；Count=2 预览崩溃×2（原因未定）；没开火。详见 §8。

### 2.4 `MountingType` — 可选，174/711

- 逐对象属性数：**3 个属性的 537 个、4 个属性的 174 个**。只出现在 **MissileType=2** 上。值：**1:81、2:93**。
- **1** 的 81/81：匹配炮塔全是 `TTurretUnitDescriptor`，该炮塔全部挂载弹药**没有 `MissileDescriptor`**（无制导火箭弹/火箭巢）。例：AH-64 `#74775`（W2 火箭巢，38）、Mi-24/Mi-4 的火箭组。
- **2** 的 93/93：匹配炮塔全是 `TTurretBombardierDescriptor`，弹药 **`ProjectileType=4`（炸弹）**。例：A37B `#77168/#77169`、A-6 Intruder `#77298`、F-104G `#77808`、F-111、F-15E、Mig-29_CZ `#79893` 等固定翼炸弹组。（93 个宿主里的 Bombardier 炮塔总数也恰 93。）
- **未写** 537：匹配炮塔 TwoAxis 158 + Unit 379（普通制导导弹的 AA/AG/ATGM 组）。
- 社区两说冲突：Steam “Determines which pylons should be used. null = anywhere, 1 = Rocket Pods, 2 = Air to Ground” vs TK3600 “mounting type 2 = inner”；`schema_reference` 的 “2=内置” 无独立证据。数据只强相关出 **1↔火箭巢、2↔炸弹**；推测它选 `TMultiPylonSet` 的 Pod/Bomb 子集（或挂点位置），未实机。
- 省略/0/3 的语义未知；原版无 0/3 样本。

## 3. 全库画像（只读重算）

| 项 | 值 |
|---|---:|
| `TMissileCarriageWeaponInfo` 实例 | **711** |
| class_id | 179 |
| 声明属性 | 4：WeaponIndex(1083, UInt32)、MissileType(1084, Int32)、Count(1085, UInt32)、MountingType(1109, Int32) |
| 属性个数 | 3 属性 537；4 属性 174 |
| 入边 | 711 条，全部来自 `TMissileCarriageConnoisseur.WeaponInfos`；入度 {1:711} |
| 出边 | 0 |
| conn / module / selector / 宿主 | 489 / 489 / 489 / 489（1:1:1:1；全库 10,918 selector、2,204 单位） |
| `WeaponInfos` 长度 | 1:284、2:194、3:7、4:3、6:1 |
| 宿主 Factory | 7 空军 261、13 支援 69、11 直升机 64、12 海军 45、8 车辆 30、10 侦察 19、9 坦克 1 |
| 宿主都有 WeaponManager？ | 489/489 是 |
| T-34 | 无（`Unit_T34_85M #19914`；无可达 TMissileCarriage*） |

**MissileType × MountingType**

| MissileType \ MountingType | 未写 | 1 | 2 | 合计 |
|---|---:|---:|---:|---:|
| 1 | 332 | 0 | 0 | 332 |
| 2 | 205 | 81 | 93 | 379 |
| 合计 | 537 | 81 | 93 | 711 |

**匹配炮塔类 ×（MissileType, MountingType）**

| 组合 | 炮塔类 | 条数 |
|---|---|---:|
| M1, 未写 | TTurretTwoAxisDescriptor | 87 |
| M1, 未写 | TTurretUnitDescriptor | 245 |
| M2, 未写 | TTurretTwoAxisDescriptor | 71 |
| M2, 未写 | TTurretUnitDescriptor | 134 |
| M2, MountingType=1 | TTurretUnitDescriptor | 81 |
| M2, MountingType=2 | TTurretBombardierDescriptor | 93 |

> `TTurretInfanterieDescriptor` 无 TagIndex，也没有任何 info 匹配到它。

## 4. 与 WeaponManager 的软绑定（不是引用）

### 4.1 `WeaponIndex` ↔ 炮塔 `TagIndex`：711/711

见 §2.1 / §3。要点：按 **TagIndex**；每宿主 TagIndex 无重复；(宿主, WeaponIndex) → 唯一炮塔。改它的预期后果未知（E10）。

### 4.2 `Count` ↔ `Salves[stock] × NbTirParSalves`：711/711

见 §2.3。**707 条唯一命中，4 条模糊（同炮塔双挂载同数）**，无 miss。它是**镜像**而不是备用弹池；玩法弹药在 WeaponManager → TMountedWeaponDescriptor → TAmmunition 上。

### 4.3 组键必须是 `(WeaponIndex, MissileType)`

原版 711/711 `(宿主, WeaponIndex, MissileType)` 唯一；单用 `(宿主, WeaponIndex)` 有 **2 对重复**：

| 宿主 | 两条 info | 值 |
|---|---|---|
| Unit_Stormer_HMV_UK `#19887` | `#70420` / `#70421` | 都是 W1、Count 16；MissileType 1 / 2（Starstreak air / sol） |
| Unit_Oliver_Hazard_Perry `#20275` | `#74159` / `#74160` | 都是 W3、Count 16；MissileType 2 / 1（Harpoon / SM-1） |

所以“同一武器槽一个 info”的假设不对。引擎是否按 MissileType 区分多组没有直接证据，但这 4 条是原版合法样本。

### 4.4 `MissileType` 与对空射程的交叉

- MissileType=1：332/332 的匹配炮塔挂载弹药带 HA/TBA 对空射程（330 条所有挂载都带，2 条因同炮塔还挂了对地弹的不是全带）。
- MissileType=2：17 条所在炮塔的弹药也带对空射程（混装/多用途）；362 条不带。
- 结论：**1 基本=防空/空空、2 基本=对地/反舰/火箭/炸弹**，但不是严格的一一对应；权威字面量只见 Steam 帖。

## 5. 逐枚外观的另一半：generator 与 selector

`WeaponInfo` 只是“组”；每一枚弹体的显示由宿主主 `TDepictionTemplate.SubDepictionGenerators[0]`（`TMissileCarriageSubDepictionGenerator`）给出。

| 项 | 数字 | 说明 |
|---|---:|---|
| 宿主有 `SubDepictionGenerators` | **389 / 489**（均恰 1 项） | 100 个宿主没有（如 BMP1P）；有 generator 的宿主引用 382 个不同 generator |
| 有 `Missiles` 的 generator | 346 / 382（去重） | 36 个（宿主级）为空；对应 MountingType=1 的 41 条 info |
| `TMissileCarriageSubDepictionMissileInfo` | **1,824** | 全部指向 1,824 个不同 `TDepictionTemplate` |
| 非 MountingType1 的 info 与 generator 对齐 | **504 / 504** | 同 WeaponIndex 的 MissileIndex 恰 = 1..Count |
| MountingType=1 的 info 在 `Missiles` 中 | **0 / 81** | 81/81 都不在（有 gen 宿主的 71 条 + 无 gen 宿主的 10 条） |
| 无 generator 的宿主里的 info | **136**（100 个宿主） | 只有 info + PylonSet；是否逐枚显示未知 |
| 共享 generator 的 hosts | 8（HAWK 家族） | 共用 `#63625`，其 `MissileCarriageConnoisseur` 固定指 `#51436`；其中 7 家自己的 conn 不是 #51436 |

- **按 index 对齐**：`TMissileCarriageSubDepictionMissileInfo` 有 `WeaponIndex`、`MissileIndex`、`Depiction` 三字段（1,824 个全填）；`MissileIndex` 是组内 **1 基**序号，原版非 M1 组严格连续 1..Count。
- **显隐选择器**：`Depiction → TDepictionTemplate → Selector → TDepictionMissileSelector.PhysicalProperty`，**1,824/1,824 = `tourelle{W}_missile_{M}`**（A-10：`tourelle2_missile_1..6`，selector `#105065…`；AH-64：`tourelle3_missile_1..8`；Kub：`tourelle1_missile_1..3`）。55 个 `TDepictionMissileSelector` 里 54 个在用（`#100743` 未用），共享严重（`#105065` 253 次）。
- **EXP-02 的旁证**：只改 Count 6→5、generator 仍 6 条 → 模型少一枚（渲染按 Count 截断/限制枚举）；但 Count=2 崩溃说明并非任意小值都可。**哪一枚被省掉没有记录**（可能按 MissileIndex 顺序的最后一条）。
- 无 generator 的 100 个宿主（136 条 info）：`PylonSet` 有的 Default 仅一个 `IsPod=True` 模板（如 BMP1P `#60237` → `#81992`）。是否只靠它显示未实测。
- HAWK 8 家共享 generator `#63625` 的 7 个“gen.conn 指向别家”是原版数据；不要把 `gen.conn != 自己 conn` 当校验错误，要改先克隆 generator。

## 6. 典型实例

| 单位 / unit id | conn | info（W=WeaponIndex, M=MissileType, MT=MountingType, C=Count） | 公式 / 备注 |
|---|---:|---|---|
| **A-10A THUNDERBOLT II** `#20557` | `#56845` | `#77150`：W2、M2、C6（无 MT） | W2 ↔ `TTurretUnitDescriptor #56840` (`tourelle2`)，挂载 `#77145`，`Salves[2]=3 × NbTir 2 = 6`；gen `#77138` 6 条 `#91307–#91312` → `tourelle2_missile_1..6`；**EXP-02 样本** |
| **AH-64 Apache** `#20315` | `#55743` | `#74775`：W2、M2、**MT1**、C38；`#74776`：W3、M2、C8 | `#74775` 火箭巢 = `Salves[2]=2 × 19`；`#74776` 地狱火 = `Salves[0]=8 × 1`；gen `#74768` 只有 W3 的 8 条 `#89955–#89962` → `tourelle3_missile_1..8`；W2 不在 Missiles（Pod 集） |
| **2K12 Kub** `#18634` | `#47367` | `#59050`：W1、M1、C3 | W1 ↔ `TTurretTwoAxisDescriptor #47364` (`tourelle1`)，`Salves[0]=1 × 3 = 3`；gen `#59044` 3 条 `#81216–#81218` → `tourelle1_missile_1..3` |
| **Stormer HMV UK** `#19887` | — | `#70420`：W1、M1、C16；`#70421`：W1、M2、C16 | **同 WeaponIndex 双 info**（Starstreak air/sol），两挂载同数 → 公式模糊命中 |
| **Oliver Hazard Perry** `#20275` | — | `#74159`：W3、M2、C16；`#74160`：W3、M1、C16 | **同 WeaponIndex 双 info**（Harpoon / SM-1），两挂载同数 |
| **A37B_ROK** `#20558` | — | `#77168` W1 M2 **MT2** C2；`#77169` W2 M2 **MT2** C2；`#77170` W3 M1 C2 | 炸弹组（TTurretBombardierDescriptor）+ 一个 A2A 组；3 条 info |
| **A-6 Intruder** `#20567` | — | `#77298`：W2、M2、MT2、C12 | 炸弹组（MountingType=2；host = Unit_A6_Intruder） |
| **F-104G Starfighter** | — | `#77808`：W2、M2、MT2、C2；`#77809`：W3、M1、C2 | 同机炸弹+空空两种 MissileType |
| **BMP1P** `#18753` | `#47947` | `#60236`：W1、M2、C4（无 MT） | **无 generator**（100 个之一）；PylonSet `#60237`（Default `#81992` 1 个 IsPod=True 模板） |
| **Udaloy II** `#20293` | — | `#74478..#74483`：W2 M2 C8、W3 M2 C8、W4 M1 C64、W5 M1 C64、W6 M1 C32、W7 M1 C32 | **最多 6 条** info 的宿主 |
| **Mi-4 / Mi-4A / Mi-4_Rocket_NK / Z-5_Assault_CHI** | — | Count=128（火箭巢，M2、MT1） | info `#76097` / `#76109` / `#76191` / `#77045`（宿主 `#20448` / `#20449` / `#20458` / `#20548`）；Count 最大值 |

其他多 info 宿主：3 条 = Hatsuyuki `#20265`、Lafayette `#20271`、Nanuchka_III `#20274`、Tarantul_III `#20286`、Type_053HT_Jianghu_III `#20289`、RFA Tigre UHT `#20494`、A37B_ROK `#20558`；4 条 = Kongo `#20268`、Osa `#20276`、Sovremenny `#20285`；6 条 = Udaloy II `#20293`。

## 7. 拼装怎么用

1. **选模板（别从 T-34）**：单组 Maverick → A-10 `#20557`（conn `#56845` → `#77150`）；火箭巢 + 地狱火 → AH-64 `#20315`（`#74775`/`#74776`）；SAM → 2K12 Kub `#18634`（`#59050`）；炸弹 → A37B `#20558`；多组 → Udaloy II `#20293`（6 条）；无 generator 反例 → BMP1P `#18753`。
2. **克隆整条外观链**：selector → module → conn → 每条 info（原版 711 个 info 入度都 1、互不共享；克隆后仍要 1:1），把克隆 `conn.WeaponInfos` 指向克隆 info。保留 `TModuleSelector` 包装；`Selection` 共享 filter `#34410` 不要动。若宿主有 generator，同步克隆/重指主模板上的 generator（共享 #63625 先克隆）。
3. **WeaponIndex**：读宿主 `WeaponManager.TurretDescriptorList[]` 中目标炮塔的 `TagIndex`（A-10 的 W2 ↔ `#56840` `tourelle2` `TagIndex=2`）；不是 0 基列表下标。
4. **MissileType**：1=A2A、2=A2G；按宿主实际武器选；两条不同类别的同一炮塔要分别保留（Stormer/OHP）。
5. **Count**：先算 `Salves[SalvoStockIndex（缺省 0）] × NbTirParSalves`（A-10：`Salves[2]=3×2=6`；AH-64 W2 `2×19=38`、W3 `8×1=8`）。要改“能打几发”就改 WeaponManager 侧（Salves / NbTir / 挂载），再把 Count 设为同值；**只改 Count 只改可见枚数**（EXP-02），而且 Count=2 会崩。
6. **MountingType**：普通制导导弹省略；只有火箭巢写 1、只有炸弹写 2，且 MissileType 必须为 2。别把 2 当“内置”照抄到普通 AGM 槽。
7. **逐枚外观同步**：改 Count/加删组时，在宿主主 `TDepictionTemplate.SubDepictionGenerators[0]`（`TMissileCarriageSubDepictionGenerator`）的 `Missiles[]` 里为同 `WeaponIndex` 准备 `MissileIndex=1..Count`（504/504 原版规则），每条 `TMissileCarriageSubDepictionMissileInfo.Depiction → TDepictionTemplate → Selector(TDepictionMissileSelector).PhysicalProperty="tourelle{W}_missile_{M}"`。MountingType=1 的火箭巢不建 MissileInfo（81/81 都不在）。
8. **验证**：① WeaponIndex ∈ 宿主炮塔 TagIndex（711/711）；② Count == Salves×NbTir（711/711）；③ (宿主, WeaponIndex, MissileType) 唯一（711/711）；④ 非 M1 的 generator MissileIndex 连续 1..Count；⑤ 没动共享（`#59051`、`#34410`、generator `#63625`、54 个在用的 `TDepictionMissileSelector`）；⑥ 先在兵工廠进该机预览（Count=2 崩）。

> `/unit` 编辑器目前是扁平的 `link` 模型（本项目 add_unit_module 只 append `{controller, default, selection: []}`，不生成 `TModuleSelector`）；写到 NDF 时要恢复原版的 selector 包装（见 `TMissileCarriageModuleDescriptor` 深档 §8）。

## 8. 已实测：EXP-02 证明了什么、没证明什么

| 项 | 内容 |
|---|---|
| 对象 | A-10A THUNDERBOLT II `#20557` → `#77150`（W2、MissileType2、Count6） |
| 改法 | `NdfEditor.set_scalar(obj, "Count", 5)`（只改这一个标量；generator `#77138` 的 6 条 MissileInfo 未动）→ 写回（1,578,003 B → 容器 7,395,434 B）→ 重解析确认 Count=5 |
| 基线 | 原版：兵工廠 → 搜 A-10 → 模型机翼下 **6 枚**白色 Maverick；面板 `AGM-65B Maverick … x 6` |
| 补丁 | Count=5：模型 **5 枚**；面板仍 `x 6`（Salves[2]=3 × NbTir=2=6 没变） |
| 副作用 | **Count=2 构建（exp02patch）两次在 A-10 预览崩溃**（02:44:40 / 02:46:04）；Count=5 正常 |
| 截图 | `docs/modules/shots/EXP02-A10-compare.png`、`EXP02-A10-baseline-count6.png`、`EXP02-A10-count5.png` |
| 已证明 | Count 驱动**模型上可见弹体枚数**；不改武器面板的弹药数（至少预览界面）；6→5 可过。 |
| 未证明 | 开火后的行为/第 6 发是否可打/耗尽后消失；Count=2 崩溃根因；WeaponIndex/MissileType/MountingType 的语义；对局内表现。 |

**旁证（非实机）**：`WRG-Patcher` 的 `GraphEquivalence.h` L483–548 把 `TMissileCarriageConnoisseur` 的替换归入 render 等价，`WeaponInfo` 比较时要求 `MissileType=int32(2)`、`WeaponIndex/Count=uint32(3)` 且值完全相等——第三方工具把这条链当外观/渲染对象（该文件按 3 属性写，对应 MountingType 出现之前的版本；本库 537 条 3 属性、174 条 4 属性）。`rd_mod` 2026-12-08 日志 L31 记录可见弹体由 MissileCarriage 模块 / Connoisseur / WeaponInfo / SubDepictionGenerator 协作生成，WeaponIndex+MissileIndex 区分武器组与组内枚数，`TDepictionMissileSelector` 读 `tourelleN_missile_M` 物理状态。RTTI 有 `TMissileCarriageWeaponInfo@Eugen`、`TMissileCarriage::Type`、`TMissileCarriageMounting` 三个类型（`re_rtti.txt`）。

**旧说修订**：`archive/shelved/docs/archive/BIGMEK_PLAN_rounds1-24.md` L256–258 曾写“引擎按 WeaponInfos(Count) 决定每类弹药还剩几发”。EXP-02 面板/备弹（Salves×NbTir）不变，说明**玩法备弹至少不是从 Count 读的**；该句降级为未验证旧说。旧 `docs/modules/01-weapons.md` L222 的“推测”定位与各项基础计数仍成立，本轮补了公式 711/711、MountingType 实际相关、EXP-02 结果。

## 9. 坑（按踩中概率）

1. **只改 Count 就想改备弹/火力**：EXP-02 只变模型枚数、面板仍 x6；Count 是 711/711 对 Salves×NbTirParSalves 的镜像。要改实际弹数请改 WeaponManager 侧并同步 Count 与 generator。
2. **把 Count 缩小当“少挂几枚”**：A-10 Count=2 两次预览崩溃（5 正常），根因/下限未知；不要随意设小，改完先在兵工廠预览。
3. **WeaponIndex 填 0 基列表下标/0**：它对齐的是炮塔 `TagIndex`（A-10 W2 = 第 2 座炮塔 `#56840`，列表下标是 1）。
4. **以为宿主内 WeaponIndex 唯一**：Stormer `#19887`（`#70420/#70421` 同 W1）、OHP `#20275`（`#74159/#74160` 同 W3）是反例——组键是 `(WeaponIndex, MissileType)`，原版 711/711 唯一。
5. **给普通 AGM 槽照抄 MountingType**：仅 174/711，且只在 MissileType=2；1=火箭巢（81，全 TTurretUnitDescriptor、无 MissileDescriptor），2=炸弹（93，全 TTurretBombardierDescriptor、ProjectileType=4）。原版无 0/3；“2=内置”没有证据，Steam 与 TK3600 对 2 冲突。
6. **把原版 711 条 info 当共享对象直接改**：它们入度都是 1、互不共享；但克隆不完整/复制单位会把它们变成共享。克隆 conn 后把 `WeaponInfos` 指向克隆 info。
7. **忘了 generator**：逐枚外观在宿主主 `TDepictionTemplate.SubDepictionGenerators` 上（不在 module 对象）；要同步 generator 的 conn、`Missiles` 的 WeaponIndex/MissileIndex 1..Count、Depiction→selector 的 `PhysicalProperty`。
8. **动共享对象**：generator `#63625`（8 个 HAWK 宿主；7 家 gen.conn 指别家 `#51436`）、`TMultiPylonSet #59051`（425 宿主）、`TDepictionMissileSelector` 54 个在用（`#105065` 253 次）、filter `#34410`（3,741 selector）。改前克隆。
9. **以为有 MissileCarriage 就有 generator**：389/489 有，100 个没有（136 条 info）；36 个 generator 的 Missiles 为空（对应 M1 的 41 条）；不要把“无”当缺档去补。
10. **把 MountingType=1 火箭巢塞进 Missiles**：81/81 都不在；只有非 M1 的 504/504 才是 1..Count。
11. **去 T-34 找模板**：`Unit_T34_85M #19914` 没有 MissileCarriage，也没有任何可达 TMissileCarriage* 对象。
12. **把 MissileType 当弹种/伤害类型/拿本类改伤害**：只有 1/2；伤害/制导/射程都在 `TAmmunition`。
13. **跳过 TModuleSelector 包装或改共享 filter**：489/489 都是 selector→module；原版 0 直挂；`#34410/#47305` 不要动。

## 10. 实验清单

| id | status | 改法（摘要） | 预期 / 判读 |
|---|---|---|---|
| **EXP-02 (E9)** | **passed** | A-10 `#20557` → `#77150` 只 `Count` 6→5（generator 6 条不动），写回进兵工廠；另做 Count=2 | 已执行：模型 6→5，面板 x6 不变；Count=2 预览崩溃×2；未开火（见 §8） |
| **E10** | not_run | 复制 A-10 链 → 克隆 info，`WeaponIndex` 2→1（gen 仍 W2 6 条） | 若按 TagIndex 槽位绑定 → 模型可能消失/错位/生成失败；若照旧 → 另有绑定层 |
| **MC-T2** | not_run | A-10 `#77150`、AH-64 `#74776` 的 `MissileType` 2→1；AH-64 `#74775` 1→2 反向 | 若 A2A=1/A2G=2 成立，对地弹逐枚外观换分支；不变则只是内部分类 |
| **MC-T3** | not_run | AH-64 `#74775`（MT1 火箭巢）1→2/删；A37B `#77168/#77169`（MT2 炸弹）2→1/删；A-10（未写）→1/2 | 判 PodPylonSet/BombPylonSet/Default 的映射；判 Steam vs TK3600 vs schema |
| **MC-T4** | not_run | A-10 克隆：A 组删 gen 一条（6→5）而 Count 6；B 组删 gen 且 Count→5；C 组 Count=5 而 gen 6（EXP-02 预览已见 5） | 非 M1 的 1..Count 是硬约束；失配→少枚/错位/不消失；并查 Count=2 崩溃是否因失配/越界 |
| **MI-T5** | not_run | A-10 Count=5 进对局，开火看 6 发是否都能打、Salves[2] 是否照扣、第 5/6 发可见弹体 | 6 发照打且只少一模型 → Count 纯视觉；若第 5 发后无弹/卡住 → Count 也参与玩法 |

## 11. 未决问题（open_questions）

1. **Count=2 崩溃的根因/下限**：只知 6→5 可行、6→2 两次崩；5 是唯一成功小值。越界？与 6 条 MissileInfo 的失配？兵工廠 LOD 限制？偶发？未知。
2. **Count 改小后的发射/耗尽**：第 6 发是否可打、可见弹体发射后是否消失、是否崩——未开火（MI-T5）。
3. **WeaponIndex 的运行时消费**：711/711 对齐 TagIndex 只是数据相关；改 W2→W1 的行为未测（E10）；它是 group key / MissileInfo 派发键，还是两者？
4. **MissileType 枚举字面量与分支**：`W4Type@TMissileCarriage` 存在，原版仅 1/2；A2A=1/A2G=2 来自 Steam+数据；写 0/3 或其他会怎样未知（MC-T2）。
5. **MountingType 语义**：1=火箭巢、2=炸弹是数据强相关；是否选 `TMultiPylonSet` 的 Pod/Bomb 子集、缺省是否 Default、Steam/TK3600/schema 谁对，未测（MC-T3）；0/3 默认语义未知。
6. **100 个无 generator 的宿主（136 条 info）**：靠 PylonSet 还是根本没有逐枚显示？36 个空 Missiles 的 generator（41 条 M1）是否靠 PodPylonSet？未知。
7. **HAWK 共享 generator `#63625`**：7 家 gen.conn 指 `#51436` 而非自己 conn；运行期用 gen.conn 还是 module.conn？是否 bug？克隆时怎么处理？未知。
8. **同一 WeaponIndex 双 info（Stormer、OHP）**：引擎是否按 MissileType 区分多组？出现同 (W, MType) 第二条会怎样（原版 0 例）？
9. **Count 是否必须等于 Salves×NbTir**（社区说 otherwise won't work）：不相等时只是显示不一致还是报错/崩溃（MC-T4）。
10. **WeaponInfos 列表顺序**是否有意义（Udaloy II 按 W2..W7 升序）；是否必须排序、重复组是否影响生成顺序。
11. **TMissileCarriageConnoisseurHandler 单例 / TMissileCarriageModule@IA 的运行期职责**：本档案只有数据与第三方文档，没有反汇编确认 WeaponInfo 的读取代码。
12. **兵工廠预览之外**：对局内、发射后、回放/军械库统计中的可见弹体是否同此逻辑；EXP-02 只看了兵工廠 A-10 预览。
13. **`Count=5` 时少了哪一枚**：截图只比较数量；是否按 MissileIndex 末尾（6）截断、排除了哪一枚未记录。

## 12. 证据与来源

- **数据重算**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…D2C8`）；`core/ndf_explore.Model` = 126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串。711 个实例、4 个 prop_id、值分布、入边 711 全来自 Conn.WeaponInfos、WeaponIndex↔TagIndex 711/711、Count=Salves×NbTirParSalves 711/711（707 unique + 4 ambiguous）、匹配炮塔类、generator 覆盖（389 宿主/382 个/1824 条/504 exact/71 M1 absent/136 无 gen/7 HAWK conn 不一致）、T-34 无 = 本轮只读脚本重算。统计脚本在 `%TEMP%`（未进仓库），未写 NDF、未启动游戏。
- **EXP-02**：`docs/modules/EXPERIMENT_LOG.md` L37–53（2026-12-21 02:42–02:48）——Count 6→5 模型少一枚、面板 x6 不变；Count=2 预览崩溃两次；截图与还原记录。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L8546、8548（`W4Type@TMissileCarriage`、`W4Type@TMissileCarriageMounting`）、L8554–8559（`evector<refptr<const TMissileCarriageWeaponInfo>>`）、L8586（`TMissileCarriageWeaponInfo@Eugen`）、L8600–8601（`TPropertyFastAndDumbReadWriteField` 对应两种枚举）。
- **工具分类**：`archive/research/WRG-Patcher-src/src/ndf/classification/GraphEquivalence.h` L483–548（Carriage/WeaponInfos/WeaponInfo 的 render 等价；按 3 属性）。
- **rd_mod**：`archive/research/rd_mod-src/development/logs/2026-12-08-model-refinement.md` L31（可见弹体链协作；WeaponIndex/MissileIndex 分组；selector 读 `tourelleN_missile_M`）、L65（原版 TModuleSelector 包装）；`archive/research/rd_mod-src/tank_model_creation.md` L168。
- **社区**：[Steam “help for modding”](https://steamcommunity.com/app/251060/discussions/0/558752450924292432/)（WeaponIndex=TagIndex；A2A=1/A2G=2；Count=总 ammo；MountingType null/1 Rocket Pods/2 Air to Ground。本轮直连页面超时，用搜索结果摘要复核原文并保留链接）；[TK3600 cheat sheets (GitHub wiki)](https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600%27s-cheat-sheets)（raw 已抓取：`mounting type 2 = inner`）。
- **查过但没覆盖本层的**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/missiles.md`、`weapons.md`、`visuals.md`、`mounts-loadouts.md`（missiles 只讲飞行/制导；对 MissileCarriage/WeaponInfo/MissileType/MountingType 搜索 0 命中；mounts-loadouts 有通用 pylon/connector 说明）。
- **仓库文档**：`docs/modules/DEEP_PLAN.md` §2/§3；`docs/modules/01-weapons.md` L220–237、L253–254；`docs/modules/00-overview.md` L70、L94；`docs/modules/deep/TMissileCarriageModuleDescriptor.md/.json`（batch2 深档）；`docs/UNIT_AUTHORING_GUIDE.md` §3.3–3.4、§4.4、第五章；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/UNIT_SCHEMA.md` L295；`docs/NDF_WEAPONS.md` L235；`docs/modules/COVERAGE.md` L20。
- **旧说**：`archive/shelved/docs/archive/BIGMEK_PLAN_rounds1-24.md` L256–258 的“Count 决定还剩几发”按 EXP-02 降级为未验证；`schema_reference.json` 的 `MountingType “2=内置”` 无独立证据（本轮标未定）。

**口径**：除 EXP-02（passed）外，其余实验均为 not_run；任何“会/不会影响开火/耗尽”的句子都是推测，未实测。所有计数以 `data/ndf/everything.ndfbin` 为准；`schema_reference` 的 used/total 只作对照。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- 社区 TK3600 Wargame-Red-Dragon-modding-wiki → TK3600's cheat sheets https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets （raw 已抓取：'---missile stuff / mounting type 2 = inner'）
