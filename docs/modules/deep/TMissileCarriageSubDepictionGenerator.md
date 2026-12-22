# TMissileCarriageSubDepictionGenerator · 导弹挂载子外观生成器

> **状态** `needs_test` — 结构 / 字段 / 引用 / 值分布 / 共享 / 与 WeaponInfo 的软对齐 = 确定；运行期调用顺序、Pylons 三套子集选择、Missiles 顺序 = 推测，未实机。
> **数据基准**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，Build 131544）。本轮用 `core/ndf_explore.Model` 只读全量重算，未启动游戏。
> **机器可读版**：[TMissileCarriageSubDepictionGenerator.json](../../../data/modules/deep/TMissileCarriageSubDepictionGenerator.json) · 作者 deep-subgenerator · 2026-12-21

## 0. 结论先行

- **它是什么**：宿主主 `TDepictionTemplate.SubDepictionGenerators[0]` 引用的「导弹挂载子外观生成器」。全库 **382 个**，只有 **3 个声明字段**：`Pylons`（ObjectReference→`TMultiPylonSet`）、`Missiles`（List→`TMissileCarriageSubDepictionMissileInfo`）、`MissileCarriageConnoisseur`（ObjectReference→`TMissileCarriageConnoisseur`）。
- **唯一入边是 `TDepictionTemplate.SubDepictionGenerators`**：389 条、389 个宿主主模板（全部在索引 0、列表长 1）→ **382 个** generator。其中 381 个各被 1 个模板引用，**#63625 被 8 家 HAWK 共用**。**不是 TSubDepiction**：TSubDepiction（全库 382 个）的 `Depiction` 指 TDepictionTemplate，与本类没有引用边；382 只是数字巧合。
- **`Pylons == conn.PylonSet` 382/382**：就是同一对象。全库 7 个 `TMultiPylonSet` 里 6 个被 generator 用（`#59051` 独占 363 个）；第 7 个 `#60237` 只被 43 个无 generator 的 conn 用。挂架集下是 8 个 `TDepictionPylonSet` → 22 个 pylon `TDepictionTemplate` → 共用 `TDepictionPylonSelector #102871`。
- **`Missiles`：346 个 generator 有字段 / 36 个字段完全缺省（不是空列表），共 1,824 条 → 1,824 个互异的 `TMissileCarriageSubDepictionMissileInfo`**（每个恰好 1 条入边、0 重复）。36 个缺省的全部只有 `MountingType=1` 的 WeaponInfo（41 条）。
- **与 `TMissileCarriageWeaponInfo` 没有对象引用，只有软对齐**：generator 通过 conn 拿到 568 条 WeaponInfo；其中非 `MountingType=1` 的 **497 组** 100% 被 `Missiles` 覆盖，每组 `MissileIndex` 恰为 `1..Count`（497/497），`ΣCount = 1824 = len(Missiles)`（346/346）。71 条 `MountingType=1` 一条都不进 Missiles。
- **与 `TDepictionMissileSelector` 隔两跳**：generator 不直接引用 selector；`Missiles[]→Depiction→TDepictionTemplate→Selector→TDepictionMissileSelector`。1,824 张弹体模板共用 **54 个** selector，`PhysicalProperty` 恰为 `tourelle{W}_missile_{M}`（1824/1824）。
- **T-34 #19914 没有** `MissileCarriage` 模块及任何 `TMissileCarriage*` 对象，不能当模板。用 A-10 #20557 / AH-64 #20315 / 2K12 Kub #18634 / Su-24MP #20799 / HAWK #19465。

## 1. 在对象图里的位置（A-10 实链）

```text
TUniteAuSolDescriptor Unit_A10_Thunderbolt_II #20557
  Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #32299
    .Depiction → TTimelyReceiverFactoryCarrier #45196
      .DepictionTemplate → TDepictionTemplate #56838（主外观，TWreckageAndLodSelector #58999）
        .SubDepictionGenerators[0] → TMissileCarriageSubDepictionGenerator #77138
          ├ .Pylons → TMultiPylonSet #59051
          │    ├ DefaultPylonSet → TDepictionPylonSet #81223（7 个 TDepictionTemplate：Pylone_1..7）
          │    ├ PodPylonSet     → TDepictionPylonSet #81224（8 个：Pylone_Roquettes_4/7/14/16/19/20/32、Matra_Type_155mm_x18；IsPod=True）
          │    └ BombPylonSet    → TDepictionPylonSet #81223
          ├ .Missiles[0..5] → TMissileCarriageSubDepictionMissileInfo #91307–#91312
          │       WeaponIndex=2 / MissileIndex=1..6
          │       Depiction → TDepictionTemplate #100744–#100749
          │         ├ DepictionAlternatives[0] → TDepictionDescriptor（high）→ TResourceMultiMaterialMesh #109740–#109745
          │         │     FileName = GameData:/Assets/3D/Units/Ammo/Missiles/AGM_65_Maverick.Ase2NdfBin
          │         ├ DepictionAlternatives[1] → #100742（none，全库共享）
          │         └ Selector → TDepictionMissileSelector（#105065/#105067/#105069/#105071/#105073/#105075）
          │               PhysicalProperty = "tourelle2_missile_1..6"；HighLimit 20000；HighLimitFar 60000
          └ .MissileCarriageConnoisseur → TMissileCarriageConnoisseur #56845
                ├ MeshDescriptor → TResourceMultiMaterialMesh #77149（宿主高模，不是弹体）
                ├ PylonSet → TMultiPylonSet #59051（同一个 Pylons 对象）
                └ WeaponInfos → [#77150 {WeaponIndex=2, MissileType=2, Count=6}]
  Modules["MissileCarriage"] → TModuleSelector #32307
    .Default → TMissileCarriageModuleDescriptor #45204 .Connoisseur → #56845（同一条 conn）
```

**两入口共指同一 conn**：模块 `MissileCarriageController` 的 `Connoisseur` 与主模板上的 generator `MissileCarriageConnoisseur` 都指向 `#56845`（389 对里 382 对直接相等；7 家 HAWK 是共享 generator 的例外）。运行期调用顺序（模块/控制器还是 generator 先生成）未实机。

## 2. 三个声明属性（全表，覆盖全部声明）

| 属性 | 声明类型 | 填充 | 含义 / 典型值 | 改法 |
|---|---|---:|---|---|
| **`Pylons`** | ObjectReference → `TMultiPylonSet` | 382/382 | 挂架外观集（**不是 List**，schema 粗译“挂架列表”易误解）。和同一 conn 的 `PylonSet` 是同一对象（382/382）。`TMultiPylonSet` 有 Default/Pod/Bomb 三套 `TDepictionPylonSet`→pylon `TDepictionTemplate`（`TDepictionPylonSelector #102871`，high/none 两档，网格是 `Pylone_*.Ase2NdfBin` / `Pylone_Roquettes_*` / `Pod_*`）。推断：引擎用它生成挂架或不挂弹的挂架/火箭巢外形；未实机。 | 改挂架：clone 整棵 `TMultiPylonSet`→`TDepictionPylonSet`→pylon `TDepictionTemplate`→descriptor→mesh（22 个 pylon 模板与 #102871 都共享），然后把 `generator.Pylons` 和 `conn.PylonSet` **一起**改到新对象。6 个不同目标：`#59051` 363 个（通用，Default #81223 7 个、Pod #81224 8 个、Bomb #81223）、`#74573` 7（AH-64 族，Pod #89863=1）、`#75382` 6（Mi-8 族）、`#74587` 3（Tigre 族，Pod #89869=2）、`#75686` 2（MD500/OH6D）、`#76124` 1（Mi-4AV）。`#60237`（Default #81992=1 个 `Pylone_ATGM`）只被 43 个无 generator conn 用。 |
| **`Missiles`** | List\<ObjectReference → `TMissileCarriageSubDepictionMissileInfo`\> | 346/382（36 缺省） | 逐枚可见导弹的子外观条目：每项 3 字段 `WeaponIndex` / `MissileIndex` / `Depiction`。共 1,824 条 → 1,824 个互异 MissileInfo（每个恰 1 条入边）。组靠 `WeaponIndex` 软分组、枚号靠 `MissileIndex`，列表位置不是索引。长度：1:4、2:61、3:23、4:106、5:2、6:69、7:4、8:53、10:8、12:7、14:2、16:4、18:1、25:1、30:1；36 个完全缺字段。WeaponIndex 1:198 / 2:1002 / 3:624；MissileIndex 1–30。 | 按同 conn.WeaponInfos 的**所有非 MountingType=1 组**补：每组 `MissileIndex` 恰 1..Count（497/497）、不重不漏；`len(Missiles) = Σ非M1 Count`（346/346）；**M1 一条也不放**（71/71 不在）。加/删条目要同步 `WeaponInfo.Count`、上游 `Salves×NbTirParSalves`、每条 `Depiction` selector 的 `PhysicalProperty=tourelle{W}_missile_{M}`（54 个 selector 共享，先克隆）与骨架物理状态。不要产生显式空列表（原版 0 个）。 |
| **`MissileCarriageConnoisseur`** | ObjectReference → `TMissileCarriageConnoisseur` | 382/382 | 回指 conn：经 `WeaponInfos` 拿组号/Count/MissileType/MountingType，经 `MeshDescriptor` 拿宿主高模（A-10 #77149），经 `PylonSet` 拿同一挂架集。382 个目标互不相同（generator↔conn 1:1，无 generator 间共享）；这 382 个 conn 占全库 489 个 conn 的 382 个。 | 克隆 generator 就连 conn（WeaponInfos、MeshDescriptor、PylonSet 全克隆并转指）一起；`gen.MissileCarriageConnoisseur` 指新 conn。389 对“宿主×generator”里 382 对 gen.conn == 本机 module.Connoisseur；**7 家 HAWK 是例外**（gen #63625 的 conn 固定 #51436=#19465 的；8 家 WeaponInfo 都是 {W1, MType1, Count3}、PylonSet 都 #59051，内容等价），不要当 bug 改回。conn 全在 TOPO（489/489），克隆保留注册。 |

- 属性集合只有两种：`Pylons+Missiles+MissileCarriageConnoisseur`（346）与 `Pylons+MissileCarriageConnoisseur`（36）；**没有显式空 `Missiles=[]`**。
- 实例属性顺序与 NDF class 176 的声明顺序一致：`[Pylons, Missiles, MissileCarriageConnoisseur]`（346）或 `[Pylons, MissileCarriageConnoisseur]`（36）。
- 实例 id 59044–113445；**0/382 在 TOPO**；无额外字段、无 W4–7 样本。

## 3. 全库画像（只读重算）

### 3.1 引用图谱

| 方向 | 字段 / 来源 | 边 | 去重目标 | 说明 |
|---|---|---:|---:|---|
| 入 | `TDepictionTemplate.SubDepictionGenerators[0]` | **389** | 389 模板 → **382** generator | 全部在索引 0、列表长 1；381 个 ×1，#63625 ×8。**没有其它类/字段的入边**（0 条来自 TSubDepiction） |
| 出 | `MissileCarriageConnoisseur` | 382 | 382 conn | 1:1；conn 的 WeaponInfos 共 568 条 |
| 出 | `Pylons` | 382 | 6 个 TMultiPylonSet | 382/382 == conn.PylonSet；分布 #59051 363 / #74573 7 / #75382 6 / #74587 3 / #75686 2 / #76124 1 |
| 出 | `Missiles[]` | 1,824 | 1,824 MissileInfo | 346 个列表，**36 个字段缺省**；每个 MissileInfo 恰 1 条入边、0 重复 |
| 间接 | `Missiles[].Depiction→Template→Selector` | 1,824 | 1,824 模板 → 54 selector | PP=`tourelle{W}_missile_{M}`；high mesh FileName 有 86 种 |

- 全库共 7 个 `TMultiPylonSet`，第 7 个 `#60237` 仅被 43 个 `TMissileCarriageConnoisseur.PylonSet` 引用、**0 个 generator** 用。
- 8 个 `TDepictionPylonSet` → 22 个 pylon 模板（7+8+1+1+2+1+1+1）→ 全部用共享 `TDepictionPylonSelector #102871`（HighLimit 20000 / HighLimitFar 60000）；7/8 个 `TDepictionPylonSet` 有 `IsPod=True`（#81223 没有）。22 个 pylon 模板都是 2 档 `[high, none]`。

### 3.2 宿主（389）

- 2,204 个 `TUniteAuSolDescriptor` 中 **389 个** 的主外观模板挂了 generator；389 个宿主 = 389 张模板（无一张模板多单位），**389/389 也都有 `MissileCarriage` 模块**。
- 全库 489 个 `MissileCarriage` 模块/489 个 conn：382 个被 generator 指；**107 个没被 generator 指** = 100 个无 generator 单位的 conn + 7 家 HAWK 自己的 conn。
- 389 个宿主模板全是 `TWreckageAndLodSelector #58999`，全部有 Actions + Operators；329 个有 SubDepictions，33 个有 Constants。Factory：7_fixed_wing 260、11_helicopter 52、13_support 42、12_navy 23、10_recon 8、8_vehicle 3、9_tank 1。
- 有 generator 的 346 个非空 generator → **353 个宿主**（HAWK 8 家共享）；36 个缺省 Missiles 的 generator → 36 个宿主；合计 389 个宿主。缺省 Missiles 的 36 个按 Factory：固定翼 20、直升机 12、侦察 4。
- 389 对“宿主×generator”中 **382 对** gen.MissileCarriageConnoisseur == 本机 module.Connoisseur；**7 对 HAWK 例外**（见 §4.2）。

### 3.3 conn 与 WeaponInfo（568 条）

- 382 个 generator conn 的 `WeaponInfos` 共 **568 条**；每 conn 条数 1:198 / 2:182 / 3:2；同一 conn 内 WeaponIndex 无重复。
- WeaponIndex：W1 54 / W2 307 / W3 207（**无 W4–7**）；MissileType 1:278 / 2:290；MountingType 省略 405 / 1:71 / 2:92。
- 非 M1 组 **497** 个；M1 组 71 个。非 M1 Count 合计 **1,824** = Missiles 条数；M1 Count 合计 3,216；全部 Count 合计 5,040。

| 检查 | 结果 |
|---|---|
| 所有非 `MountingType=1` 的 (generator, WeaponIndex) 组被同 W 的 MissileInfo 覆盖 | **497/497** |
| 每组 `MissileIndex` 恰为 `1..Count`（无缺口、无重复） | **497/497** |
| 非空 generator 的 `len(Missiles) == Σ非M1 Count` | **346/346**（0 mismatch） |
| `MountingType=1` 的 WeaponInfo 有 MissileInfo | **0 / 71** |
| 36 个缺省 Missiles 的 generator 的 WeaponInfo 全为 M1 | 36/36（41 条：1 条 31 个、2 条 5 个） |
| 非空 generator 的 conn 同时含 M1 组（不进 Missiles） | 30 个（如 AH-64 W2 Count38、Tigre UHT W2 Count22） |
| 非空 generator 按非 M1 组数 | 1 组 196 / 2 组 149 / 3 组 1 |

### 3.4 Missiles 值分布与顺序

- `WeaponIndex`：1:198 / 2:1002 / 3:624；`MissileIndex` 1–30（1:497、2:488、3:273、4:253、5:71、6:67、7:38、8:38、9:13、10:13、11:12、12:12、13:7、14:7、15:6、16:6、17–25:各 2、26–30:各 1）；去重 (W,M) 共 54 对。
- 列表顺序：非空 **344/346** 按 (W,M) 升序；2 个例外 `#75334 Unit_HN42M_Gama` 与 `#75347 Unit_HN45M_Gama_2` 都是 `[W3×4, W2×2]`。**不要拿列表位置当索引**。
- 1,824 个 MissileInfo id 81216–113457；1,824 张弹体模板 id 94143–113464；54 个共享 `TDepictionMissileSelector`；86 种 high mesh FileName（65 Missiles + 21 Bombes）。
- 与 MissileInfo 的关系见 [TMissileCarriageSubDepictionMissileInfo.md](TMissileCarriageSubDepictionMissileInfo.md)；与 WeaponInfo 的关系见 [TMissileCarriageWeaponInfo.md](TMissileCarriageWeaponInfo.md)。

## 4. 关键关系

### 4.1 与 `TMissileCarriageWeaponInfo`（无对象引用）

- 不是 ObjectReference；唯一通道是 `generator.MissileCarriageConnoisseur → conn.WeaponInfos`。
- 软规则：`MissileInfo.WeaponIndex == WeaponInfo.WeaponIndex`；`MissileInfo.MissileIndex` 覆盖 `1..WeaponInfo.Count`；**只覆盖 `MountingType ≠ 1` 的组**（M1 = 火箭巢，81/81 全库无 MissileInfo；generator 宿主口径 71/71）。
- `WeaponInfo.Count` = 上游 `WeaponManager.Salves[stock] × NbTirParSalves` 的镜像（既有深档 711/711）；EXP-02 只改 Count 6→5：模型少一枚、面板仍 x6；6→2 预览崩两次。本类没有 Count 字段；改 Missiles 条数或 Count 必须两边同步并连上游一起。

### 4.2 HAWK #63625 共享

| 项 | 值 |
|---|---|
| generator | `#63625`（`Pylons #59051`、`conn #51436`） |
| Missiles | `#84004`、`#84005`、`#84006` = W1/M1–3 |
| 弹体模板 / selector | `#96554–#96556` / `#102858`、`#102860`、`#102862`（mesh Hawk，#109056–#109058） |
| 宿主（8 家） | `Unit_I_Hawk_III_ITA #19128`、`Unit_M727_Hawk_P3_US #19461`、`Unit_M727_Hawk_PIP1_NL #19462`、`Unit_M727_Hawk_PIP_ROK #19464`、`Unit_M727_I_Hawk #19465`、`Unit_M727_I_Hawk_ROK #19467`、`Unit_Shenav #19853`、`Unit_Shenav_II #19854` |
| 主模板（8 张） | `#49808`、`#51414`、`#51419`、`#51429`、`#51434`、`#51444`、`#53338`、`#53343` |
| 各自 conn | `#49810`、`#51416`、`#51421`、`#51431`、`#51436`、`#51446`、`#53340`、`#53345` |
| 一致的部分 | 8 家 conn 的 WeaponInfos 都是 `{W1, MType1, Count3}`；PylonSet 都是 `#59051`；只有 `#19465` 的 conn 等于 gen.conn `#51436` |

**改前先 clone** generator + 3 条 MissileInfo + 3 张模板（要动 PP 还要 clone selector）。原地改会让 8 家一起变。`#51436` 的 2 条入边 = #63625 的 generator 指针 + #19465 的 module 指针；另 7 家 module 仍指各自 conn。

### 4.3 与 `TMissileCarriageSubDepictionMissileInfo` / `TDepictionMissileSelector`

- `Missiles[]` 是唯一指向 MissileInfo 的字段：1,824 条边、1,824 个互异对象、每个恰 1 条入边。MissileInfo 的 3 字段（WeaponIndex / MissileIndex / Depiction）不属本类。
- 逐枚显隐钥匙不在本类、也不在 MissileInfo，而在两跳后的 `TDepictionMissileSelector.PhysicalProperty`：`tourelle{WeaponIndex}_missile_{MissileIndex}`（1,824/1,824）。54 个在用 selector 按 (W,M) 共享；第 55 个 `#100743`（PP=`InShowRoom`）被 279 个起落架模板用。
- 弹体模板只有 2 个属性：`DepictionAlternatives`（[high, none]；high→descriptor→mesh，none 全用共享 `#100742`）+ `Selector`。不要把它们和宿主模板（有 Actions/Operators/SubDepictions/SubDepictionGenerators）混淆。

### 4.4 TSubDepiction 不是本类

`TDepictionTemplate` 有两个同前缀字段：`SubDepictions: List→TSubDepiction`（737 模板/1,209 项）和 `SubDepictionGenerators: List→TMissileCarriageSubDepictionGenerator`（389/5175，全部在索引 0）。`TSubDepiction` 的 382 个对象各有 `Depiction→TDepictionTemplate`，但**没有一条指向 generator**。不要把 generator 塞进 `SubDepictions`。

## 5. 典型样本（全值）

| 单位 | unit | 主模板→generator | conn / Pylons | WeaponInfos | Missiles |
|---|---:|---|---|---|---|
| **A-10A** | #20557 | #56838 → **#77138** | #56845 / #59051 | #77150 {W2, MType2, Count6} | 6 条 #91307–#91312（W2/M1–6）→模板 #100744–#100749→selector #105065…#105075→AGM_65_Maverick（mesh #109740–#109745） |
| **AH-64** | #20315 | #55739 → **#74768** | #55743 / #74573 | #74775 {W2, MType2, M1, Count38}、#74776 {W3, MType2, Count8} | 只有 8 条 #89955–#89962（W3/M1–8）→模板 #100232–#100239→Hellfire；W2 38 个 M1 不进；Pod #89863=Pod_Apache |
| **2K12 Kub** | #18634 | #47363 → **#59044** | #47367 / #59051 | #59050 {W1, MType1, Count3} | 3 条 #81216–#81218（W1/M1–3）→模板 #94143–#94145→Kub |
| **Su-24MP** | #20799 | #58639 → **#80586** | #58643 / #59051 | #80590 {W2, MType2, M2, Count30} | 30 条 #93688–#93717（W2/M1–30）→模板 #102513–#102542→FAB_500 |
| **Tigre UHT** | #20494 | #56542 → **#76512** | #56546 / #74587 | W1 MType1 C4、W2 MType2 M1 C22、W3 MType2 C4 | 8 条 = W1×4 + W3×4（跳 W2 的 22 个 M1）；mesh Stinger 等 |
| **A37B ROK** | #20558 | #56850 → **#77160** | #56856 / #59051 | W1 MType2 M2 C2、W2 MType2 M2 C2、W3 MType1 C2 | 6 条 = W1×2 + W2×2 + W3×2（3 个非 M1 组，唯一 3 个非 M1 组的样本） |
| **HAWK 家族** | #19465 等 8 家 | #51434 等 8 张 → **#63625** | #51436 / #59051 | #66719 {W1, MType1, Count3}（8 家签名一致） | 3 条 #84004–#84006（W1/M1–3）→#96554–#96556→Hawk |
| **AH-64 Escort NL**（空例） | #20317 | #55752 → **#74797** | #55755 / #74573 | W2 {MType2, M1, Count76} | **无 Missiles 字段**（36 个之一） |

> 结构：`generator = {Pylons, Missiles[], MissileCarriageConnoisseur}`；`MissileInfo = {WeaponIndex, MissileIndex, Depiction}`；`Depiction = TDepictionTemplate {DepictionAlternatives[2], Selector}`；`selector = TDepictionMissileSelector {HighLimit, HighLimitFar, PhysicalProperty, Camera, CameraMoverManagerModernWarfare}`。

## 6. 怎么用 / 怎么改

1. **选模板**：A-10 #20557（最干净）、AH-64 #20315（同时有 M1 火箭巢组与逐枚 Hellfire，是「conn 有组但 Missiles 不列」的活例）、2K12 Kub #18634（W1 三枚）、Su-24MP #20799（30 枚）、HAWK #19465（共享）。T-34 不能当模板。
2. **只改外观 / 深克隆整链**：`module selector → module → conn（WeaponInfos、MeshDescriptor、PylonSet）→ generator → MissileInfo → Depiction 模板 → high TDepictionDescriptor → TResourceMultiMaterialMesh`。换挂架再加 `TMultiPylonSet → TDepictionPylonSet → pylon TDepictionTemplate → high TDepictionDescriptor → TResourceMultiMaterialMesh`。然后让宿主主模板的 `SubDepictionGenerators[0]` 指新 generator；如同时改了 module/conn，也要把 `Modules['MissileCarriage']` 与 `module.Connoisseur` 转指新对象。
3. **指针一致性**：`gen.MissileCarriageConnoisseur` → 本机新 conn；`gen.Pylons` 与 `conn.PylonSet` → 同一个新 `TMultiPylonSet`；`gen.Missiles[i].Depiction` 的模板 → `TDepictionMissileSelector.PhysicalProperty = tourelle{W}_missile_{M}`。原版：`Pylons == conn.PylonSet` 382/382；`SubDepictionGenerators` 恰 1 项在索引 0（389/389）。
4. **组/枚数**：以 `conn.WeaponInfos` 为准：非 `MountingType=1` 组全列入，每组 `MissileIndex` 1..Count；M1 组不列入（71/71 不列）。`WeaponInfo.Count`、`Missiles` 条数、上游 `WeaponManager.Salves×NbTirParSalves` 一起同步。改 W/M 要克隆并改 selector 的 PP 与骨架同名状态（54 个在用的 selector 是按 (W,M) 共享的，不能原地改）。
5. **不要补**：36 个 generator 缺省 Missiles（全 M1），100 个有模块单位没有 generator（含 W4–7 的 19 条 WeaponInfo），第 7 个 `TMultiPylonSet #60237` 不被 generator 用。这些是原版状态，不是坏档。
6. **核对清单**：3 个字段类型正确；有 Missiles 的 346 个 `len(Missiles)==Σ非M1 Count`；497/497 组 1..Count；无 M1 混入 Missiles；`Pylons==conn.PylonSet`；gen.conn 与 `module.Connoisseur` 同（HAWK 7 家例外）；无共享对象被原地改（#63625、#59051 等 6 个 TMultiPylonSet、8 个 TDepictionPylonSet、22 个 pylon 模板、#102871、54 个 TDepictionMissileSelector）。

## 7. 坑（按踩中概率）

1. **把 36 个“空”当 `Missiles=[]`**：原版 0 个显式空列表；它们是**字段整体缺省**（只有 Pylons+MissileCarriageConnoisseur）。克隆它们应省略字段。
2. **原地改共享**：#63625（8 家 HAWK）最危险；其次 6 个 TMultiPylonSet（#59051 363 个 generator / 370 个宿主）、8 个 TDepictionPylonSet、22 个 pylon 模板、#102871、54 个 TDepictionMissileSelector。统统先 clone。
3. **把 `Pylons` 当 List**：它是单个 ObjectReference → `TMultiPylonSet`（三子集：Default/Pod/Bomb）。schema 的“挂架列表”是粗译。不要把它写成数组，也不要把 pylon 模板直接塞进去。
4. **只改 `generator.Pylons` 或只改 `conn.PylonSet`**：原版 382/382 相等，数据分不清引擎读哪个（SDG-T3）。改就两边一起改。
5. **给 `MountingType=1` 补 MissileInfo**：71/71 不在 Missiles；30 个非空 generator 的 conn 同时含 M1 组，36 个空 generator 全是 M1。原版把火箭巢留给 `Pylons`→`PodPylonSet`（推测）。
6. **给 W4–7 造 generator**：generator 宿主的 568 条 WeaponInfo 只有 W1–3；W4–7 的 19 条全在没有 generator 的 100 个单位。
7. **只 clone generator**：conn（382 个 1:1）、Missiles 目标（1,824 个）、模板/high descriptor/mesh（1,824 个）都要一起处理；光换 generator 不隔离。
8. **列表位置当索引**：#75334 / #75347 的 `Missiles` 是 W3 在 W2 前；请按 `WeaponIndex` / `MissileIndex` 字段读。
9. **只改 Count 或只改 Missiles**：EXP-02：Count 6→5 只少模型、面板 x6；6→2 预览崩。Count 在 WeaponInfo，不在本类；上游还有 Salves×NbTir。
10. **把 generator 放进 `SubDepictions`**：两个同前缀字段；正确字段是 `SubDepictionGenerators`（索引 0）。TSubDepiction 的 382 与本类无关。
11. **把 MissileInfo 的字段写进 generator**：本类只有三个属性；WeaponIndex/MissileIndex/Depiction/PhysicalProperty/Count 都不在 generator 上。
12. **TOPO 不对称**：原版 generator / MissileInfo / TDepictionTemplate 0 个在 TOPO；conn 489/489、TMultiPylonSet 7/7、TDepictionPylonSet 8/8 全在 TOPO。克隆 conn/PylonSet 要保留 TOPO 注册（rd_mod 日志：conn 57425 顶层、克隆 127430 未登记被怀疑影响生命周期）；别因为 generator 不在 TOPO 就全都不登记。
13. **T-34 不能当模板**；T-34 #19914 没有任何 MissileCarriage 对象。
14. **第三方工具覆盖缺口**：WRG-Patcher 的 RenderRules 有 SubDepictionGenerators→generator、generator→conn、generator→Pylons，**没有 Missiles 的 route**；不能据此说 Missiles 不被读。同一工具的 GraphEquivalence 把 generator.conn 的替换归为 render 等价（Carriage）——外观定位旁证，不是完整规范。

## 8. 实验规格（全部 `not_run`；由 lead 统一通道执行，本 Agent 未启动游戏）

| id | 变量 | 做法（摘要） | 判读 |
|---|---|---|---|
| **SDG-T1** | generator 存在性 / 外观边界 | 复制 A-10 整链；A 组清空/删主模板 #56838 的 `SubDepictionGenerators`（保留 module/conn/Missiles）；B 组删 generator 保留 module。兵工廠预览 + 对局：6 枚 Maverick 与挂架是否消失；机炮/Maverick 是否仍开火、Salves 是否照扣。 | 只少模型、开火不变→纯外观生成器；开火也失效→隐藏联动（对照 MC-T1）。 |
| **SDG-T2** | Missiles 条数 vs Count | 复制 A-10；只从 gen #77138.Missiles 删 #91312（W2/M6），`WeaponInfo.Count` 仍 6、其余 5 条不动。预览 + 对局看是否只显示 5 枚 / 崩 / 面板仍 x6；反向：Count 6→5、Missiles 仍 6。 | 原版 1..Count 是硬约束则缺条会错位/崩；若正常 5 枚则 Missiles 可独立于 Count。 |
| **SDG-T3** | 读 generator.Pylons 还是 conn.PylonSet | 复制 A-10（原 #59051）。A 组只改 `gen.Pylons`→#60237（Default #81992=1 个 Pylone_ATGM），conn.PylonSet 仍 #59051；B 组只改 conn.PylonSet→#60237。看挂架网格从 7 个 Pylone_1..7 是否变 1 个 Pylone_ATGM。 | A 变→读 generator.Pylons；B 变→读 conn.PylonSet；都变→两处都参与；都不变→另有决定源。 |
| **SDG-T4** | MountingType → PylonSet 子集 | 复制 AH-64（Pylons #74573：Default #81223 / Pod #89863=Pod_Apache / Bomb #81223；W2 #74775 M1 Count38）。只把 #74775.MountingType 1→删/2，其余与 gen.Pylons 不变。看火箭巢外形是否切到 Default/Bomb 的 Pylone_*。 | 切换→M1 选 Pod 子集；不变→子集另有来源（对照 MC-T3/MC-T6）。 |
| **SDG-T5** | 列表顺序是否参与 | 复制 A-10；只反转 `gen.Missiles` 的 6 条顺序（W/M 字段不改），看兵工廠显示与对局发射/消失顺序。 | 行为不变→读字段；错位→位置参与（原版 #75334/#75347 已是 W3 在 W2 前，但未实机）。 |
| **SDG-T6** | 给空 generator 补 Missiles | 复制 AH-64 Escort NL #20317（gen #74797、conn #55755 只有 W2 MType2 M1 Count76、无 Missiles）。克隆链后仅加 W2/M1：克隆现有导弹模板 + selector（PP=`tourelle2_missile_1`），WeaponInfo 不动。看是否多一个弹体/与 Pod #89863 重叠/报错。 | 36/36 空 generator 全是 M1；无效果或报错→原版靠 Pylons+Pod；出现→只是缺数据。 |
| **SDG-T7** | 给无 generator 单位补 generator | 复制 BMP1P #18753（module #35227→conn #47947、WI #60236={W1,MType2,Count4}、Pylons #60237、主模板 #47945 无 SubDepictionGenerators）。克隆 generator + 4 条 MissileInfo + 模板/selector（PP=tourelle1_missile_1..4）挂到主模板，Pylons 用 #60237、conn 不变。看 4 枚可见弹体是否出现/报错。 | 出现→100 个无 generator 单位可扩展；不显示/报错→缺失是设计。 |
| **SDG-T8** | 共享 HAWK generator | #19465：不克隆直接删 #63625.Missiles 的 #84006，看 8 家是否一起少一枚；再克隆 gen+3 条 Missiles+3 模板（要动 PP 再 clone selector）只指自己，看其余 7 家是否不变；顺带确认 7 家 gen.conn=#51436 有无运行期后果。 | 不克隆→8 家一起变；克隆后→只自己变。也用于判定 gen.conn 运行期是否被读。 |

## 9. 未决问题（open_questions）

1. 运行期谁在什么时候读本类（MissileCarriageController？某单例 Handler？`TAbstractSubDepictionGenerator` 基类机制？）？生成/重建时机（兵工廠/部署/显隐变化）未测。
2. `Pylons` 的权威字段：`generator.Pylons` vs `conn.PylonSet` 原版 382/382 同一对象，数据无法判定引擎读哪一个；Default/Pod/Bomb 如何选（MountingType？MissileType？）未实机。Steam 帖说 MountingType 决定 pylons（null=anywhere、1=Rocket Pods、2=Air to Ground），与数据观察（1↔火箭巢、2↔炸弹）只有相关性。
3. 为什么 36 个是「字段缺省」而不是显式空列表？二者引擎里是否等价？给它们补 M1 条目会显示、被忽略还是报错？
4. 100 个有 MissileCarriage 模块却无 generator 的单位（含 W4–7 的 19 条 WeaponInfo；如 BMP1P #18753、Berliet Exocet #18847）为何没有 generator？是否另有显示入口？
5. 共享 #63625 的 7 家 gen.conn 指别家 conn（#51436）：运行期用不用 gen.conn？读到的 WeaponInfos/PylonSet 内容等价；这是复用还是历史 bug？
6. `Missiles` 列表顺序是否参与发射/消失顺序？Steam 帖说 `MissileIndex` 对应发射顺序；原版 2 个 generator 的列表不是 (W,M) 升序。
7. 30 个非空 generator 的 conn 同时有 M1 组却没有 MissileInfo、36 个空 generator 全是 M1：火箭巢是否 100% 由 `Pylons`→`PodPylonSet` 负责？
8. W4–7 与任意 (W,M) 的扩展性：原版只覆盖 W1–3；新增 `tourelle4_missile_1` 之类 PP 是否被引擎接受？引擎是否硬编码 3 个武器组/炮塔？
9. 完整性约束：`Missiles` 的 1..Count 连续是否硬约束？缺号/重号/多条同 (W,M)、或条数与 Count 不一致会报错、崩溃还是不显示？
10. `SubDepictionGenerators` 是否只支持 1 项？原版 389/389 只有索引 0；多项是叠加还是只读 [0]？
11. PylonSet 三子集与 `TDepictionPylonSet.IsPod` 的运行期作用；#60237 的 Default（1 个 IsPod=True 的 Pylone_ATGM）被 43 个无 generator conn 用，是否由引擎自选？为什么它不能用于 generator？
12. TOPO 注册的真实后果：原版 generator/MissileInfo/模板都不在 TOPO，conn/PylonSet 都在 TOPO；克隆后是否必须补 TOPO（rd_mod 的 conn 57425 线索只到“疑似影响生命周期”）？
13. `TDepictionMissileSelector.PhysicalProperty` 的写入者/时机与骨架同名状态要求（与 MissileInfo 深档同源未决）：只改 WeaponIndex/MissileIndex 不同步 PP 会怎样？
14. Pylons/Missiles 的变更是否需要重新导出/打包或重编资源索引（`TResourceMultiMaterialMesh.FileName` 是共享资源名）；未验证。

## 10. 证据与来源

**只读重算（`core/ndf_explore.Model`，data/ndf/everything.ndfbin，126,019 对象 / 375 类）**

- 实例：382 个，id 59044–113445，0/382 在 TOPO。NDF class 176 声明 `Pylons, Missiles, MissileCarriageConnoisseur`；属性集 346 全 / 36 缺 Missiles；0 显式空列表。schema_reference：objects 382；MissileCarriageConnoisseur 382/382、Pylons 382/382、Missiles 346/382（fill 0.906）。UNIT_SCHEMA L301：382 / 3。
- 出边：conn 382→382 distinct；Pylons 382→6 distinct（59051:363、74573:7、75382:6、74587:3、75686:2、76124:1）；Missiles 1,824→1,824 distinct（0 重复，每对象 1 入边）；总出边 2,588。
- 入边：389 条，全为 `TDepictionTemplate.SubDepictionGenerators[0]`（389 模板，列表长 1）；382 distinct；381×1 + #63625×8；无其它类/字段；无 TSubDepiction 入边（TSubDepiction 全库 382 只是巧合）。
- 宿主：389 个 `TUniteAuSolDescriptor`（全有 MissileCarriage），389 张主模板；全部 `TWreckageAndLodSelector #58999`，全部有 Actions+Operators；329 SubDepictions、33 Constants。Factory 260/52/42/23/8/3/1。489 模块−389 宿主 = 100 个无 generator。
- conn/WeaponInfo：382 distinct conn；568 WeaponInfo（W1 54/W2 307/W3 207；MType 1:278/2:290；MT ∅405/1:71/2:92；每 conn 1:198/2:182/3:2；同 conn WeaponIndex 无重复）。非 M1 497 组、Count 和 1,824=Missiles 条数（346/346）；497/497 组 1..Count；M1 71/71 无 MissileInfo；36 缺省 generator 的 41 条全 M1；30 个非空 generator 也带 M1 组。全 Count 和 5,040。
- Missiles：W 1:198/2:1002/3:624；M 1–30 分布；54 个 (W,M) 对；非空 344/346 升序，#75334/#75347 例外；1,824 个 MissileInfo、1,824 个不同 Depiction 模板（id 94143–113464）、54 个 selector、86 个 FileName。
- Pylons：382/382 == conn.PylonSet；6/7 个 TMultiPylonSet；第 7 个 #60237 43 个 conn、0 generator；8 个 TDepictionPylonSet；22 个 pylon 模板全是 [high,none]、全用 #102871；7/8 个 DPS IsPod=True（#81223 无）。
- TOPO：generator 0/382、MissileInfo 0/1824、TDepictionTemplate 0/5175；conn 489/489、TMultiPylonSet 7/7、TDepictionPylonSet 8/8；55 个 TDepictionMissileSelector 只有 #100743 在 TOPO。
- 样本：A-10 #20557、AH-64 #20315、2K12 Kub #18634、Su-24MP #20799、Tigre UHT #20494、A37B ROK #20558、HAWK #19465、AH-64 Escort NL #20317 的完整 id 见表/JSON。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt` L6178 `TAbstractSubDepictionGenerator`、L6179–6182 TDepictionPylonSet / TPylonSet / TMissileCarriageSubDepictionMissileInfo / TMissileCarriageSubDepictionGenerator、L8585 TMultiPylonSet、L15508–15513 `evector<refptr<TAbstractSubDepictionGenerator>>` traits。NDF 375 类里没有其它具体 SubDepictionGenerator 子类。
- WRG-Patcher：`RenderRules.h` L225/230/231（SubDepictionGenerators→generator→conn/Pylons；**无 Missiles route**）；`GraphEquivalence.h` L432–444、L483–529（generator.conn 的 render 等价 Carriage）。
- rd_mod：`development/logs/2026-12-08-model-refinement.md` L31（四件套协作、PylonSet 挂架外形、PhysicalProperty）、L65（TModuleSelector 包装坑）、L106（conn 57425 TOPO / 克隆 127430 未登记）；`development/docs/DATA_MODEL.md` L261；`.../XJU9_J20_CHI.unit.wsd` L446–784（克隆 generator、Pylons、4 条 MissileInfo、conn 的实例）。
- 社区：Steam『help for modding』（https://steamcommunity.com/app/251060/discussions/0/558752450924292432/ ，2026-12-21 web_search 摘要；web_fetch 超时）：ApparenceModel→Depiction→DepictionTemplate→SubDepictionGenerators→TMissileCarriageSubDepictionGenerator→Missiles；MountingType null=anywhere / 1=Rocket Pods / 2=Air to Ground；MissileIndex=order the missiles are fired；同 reference 多用可能不消失。WGRD Mod Toolkit `parameters/visuals.md`、`missiles.md` 全文 0 命中；TK3600 wiki 经 TDepictionTemplate 深档转述。
- 相关深档：[TMissileCarriageModuleDescriptor.json](../../../data/modules/deep/TMissileCarriageModuleDescriptor.json)、[TMissileCarriageWeaponInfo.json](../../../data/modules/deep/TMissileCarriageWeaponInfo.json)、[TMissileCarriageSubDepictionMissileInfo.json](../../../data/modules/deep/TMissileCarriageSubDepictionMissileInfo.json)、[TDepictionTemplate.json](../../../data/modules/deep/TDepictionTemplate.json)、[TDepictionDescriptor.json](../../../data/modules/deep/TDepictionDescriptor.json)、[EXPERIMENT_LOG.md](../EXPERIMENT_LOG.md)（EXP-02）。
- 旧浅层：`docs/modules/01-weapons.md` L212、L220–237；`docs/modules/03-visual.md` L104–106；`docs/modules/00-overview.md` L70；`docs/UNIT_AUTHORING_GUIDE.md` L238–260；`docs/NDF_DATA_GRAMMAR.md` L256。
