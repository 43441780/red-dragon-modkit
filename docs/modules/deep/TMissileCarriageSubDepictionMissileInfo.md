# TMissileCarriageSubDepictionMissileInfo · 导弹挂载子外观导弹信息

> **状态** `needs_test` — 结构 / 字段 / 引用 / 值分布 / Count 回路 = 确定；运行期显隐、发射顺序、阈值语义 = 推测，未实机。
> **数据基准**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）。本轮用 `core/ndf_explore.Model` 只读全量重算；未启动游戏。
> **机器可读版**：[TMissileCarriageSubDepictionMissileInfo.json](../../../data/modules/deep/TMissileCarriageSubDepictionMissileInfo.json) · 作者 deep-subdepictioninfo · 2026-12-21

## 0. 结论先行

- **它是什么**：`TMissileCarriageSubDepictionGenerator.Missiles[]` 里的“**一枚可见导弹**”记录，只有 **3 个声明字段**：`WeaponIndex`（武器组号）、`MissileIndex`（组内 1 基枚号）、`Depiction`（→ 一张 high/none 两档的 `TDepictionTemplate`）。1824 个实例，1824 张互不相同的模板，**入边只有** `TMissileCarriageSubDepictionGenerator.Missiles`（1824 条、346 个非空 generator，每条恰好 1 次）。
- **`PhysicalProperty` 不在本类**（题面猜测的字段不存在）。真正决定逐枚显隐的字符串在 **下一跳** `TDepictionMissileSelector.PhysicalProperty`：1824/1824 恰为 `tourelle{WeaponIndex}_missile_{MissileIndex}`；`HighLimit=20000`、`HighLimitFar=60000`（54 个 selector 全同）。
- **与 `TMissileCarriageWeaponInfo` 没有对象引用**，只是软对齐：每个 `(generator, WeaponIndex)` 组的 `MissileIndex` 都是 `1..Count`（497/497 组，无缺口、不重复、唯一匹配同组 WeaponInfo）。**宿主口径 504/504** 个非 `MountingType=1` 组全覆盖；`MountingType=1` 的 81 条全部没有逐枚条目（36 个空 generator 全是它）。
- **1824 实例从哪来**：346 个非空 generator 的 `Missiles` 总长；按宿主看是 353 个宿主（8 家 HAWK 共用 generator `#63625` 的 3 条），另有 36 个宿主空 generator、100 个有 `MissileCarriage` 模块的单位没有 generator。**没有** W4–7 的样本（19 条 W4–7 WeaponInfo 全在无 generator 宿主）。
- **只改本类不会改数量/备弹**：数量在 `TMissileCarriageWeaponInfo.Count`（更上游是 WeaponManager 的 `Salves×NbTirParSalves`）；模型在 `Depiction→high→MeshDescriptor.FileName` 与共享 selector 的 `PhysicalProperty`。EXP-02 证明只改 Count 6→5 只少一枚模型、面板仍 x6；6→2 预览崩。
- **T-34 #19914 没有** `MissileCarriage` 模块及任何 `TMissileCarriage*` 对象，不能当本类模板；用 A-10 #20557 / AH-64 #20315 / 2K12 Kub #18634。

## 1. 在对象图里的位置（A-10 实链）

```text
TUniteAuSolDescriptor Unit_A10_Thunderbolt_II #20557
  Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #32299
    .Depiction → TTimelyReceiverFactoryCarrier #45196
      .DepictionTemplate → TDepictionTemplate #56838（主外观，TWreckageAndLodSelector）
        .SubDepictionGenerators[0] → TMissileCarriageSubDepictionGenerator #77138
          ├ .Missiles[0] → TMissileCarriageSubDepictionMissileInfo #91307
          │     WeaponIndex   = 2
          │     MissileIndex  = 1
          │     Depiction     → TDepictionTemplate #100744
          │        ├ DepictionAlternatives[0] → TDepictionDescriptor #106655
          │        │     SelectorId = "high" ; MeshDescriptor → TResourceMultiMaterialMesh #109740
          │        │     FileName = GameData:/Assets/3D/Units/Ammo/Missiles/AGM_65_Maverick.Ase2NdfBin
          │        ├ DepictionAlternatives[1] → TDepictionDescriptor #100742（SelectorId="none"，全库共享）
          │        └ Selector → TDepictionMissileSelector #105065
          │              PhysicalProperty = "tourelle2_missile_1" ; HighLimit 20000 ; HighLimitFar 60000
          └ .Missiles[1..5] → #91308–#91312（W2 / M2–6，模板 #100745–#100749，selector #105067/#105069/#105071/#105073/#105075）
          .Pylons → TMultiPylonSet #59051 ; .MissileCarriageConnoisseur → #56845
```

调用顺序：**单位外观模板 → generator → 本类 → 逐枚模板 → 选择器 → mesh**。本类不直连 `WeaponManager`、炮塔、`TAmmunition` 或 `TMissileCarriageWeaponInfo`。

## 2. 三个声明属性（全表，覆盖全部声明）

| 属性 | 声明类型 | 填充 | 含义 / 典型值 | 改法 |
|---|---|---:|---|---|
| **`WeaponIndex`** | UInt32 | 1824/1824 | 可见武器组号；必须等于同 generator 的 conn 的某条 `TMissileCarriageWeaponInfo.WeaponIndex`（原版 = 炮塔 `TagIndex`，即 `tourelleN` 的 N）。**不是** WeaponInfos/Missiles 的 0 基下标。典型：1:198、2:1002、3:624；只出现 1–3。 | 照抄同组 WeaponInfo.WeaponIndex。改 W 需同步：组内 MissileIndex 1..Count、selector 的 `PhysicalProperty=tourelle{W}_missile_{M}`（共享 selector 先克隆）、同 conn 有同 W 的 WeaponInfo。W4–7 无本类原版样本。 |
| **`MissileIndex`** | UInt32 | 1824/1824 | 组内 **1 基**枚号；与 WeaponIndex 共同定位一枚可见弹。社区 Steam 说它对应发射顺序（未实机）；数据证明它是 `1..Count` 槽位号。范围 1–30。 | 组内 1..Count 连续、不重复（原版 497/497 组）。不要 0 基；不要同一 generator 内复用同一 MissileInfo/Depiction 模板。Count 由 WeaponInfo.Count 控制，要两边同步。列表顺序 380/382 升序，2 个例外不是合同。 |
| **`Depiction`** | ObjectReference → `TDepictionTemplate` | 1824/1824 | 该枚弹的逐枚模板。模板只有 2 个属性：`DepictionAlternatives`（2 项：[high, none]；high→`TDepictionDescriptor`→`MeshDescriptor`→`TResourceMultiMaterialMesh`；none 无 mesh）与 `Selector`→`TDepictionMissileSelector`。**PhysicalProperty 在 selector 上，不在此类**。 | 只换模型：克隆 template + high descriptor + mesh 对象，改 `MeshDescriptor.FileName`，把 Depiction 指过去。换 W/M 必须同步 PP；新标签克隆 selector。勿改共享 `#100742`、54 个共享 selector；导弹模板无 Actions/Operators/SubDepictions，别硬加。 |

- 1824 个实例 **全部且只**填这 3 个属性，属性顺序均 `[WeaponIndex, MissileIndex, Depiction]`；UInt32×2 + ObjectReference×1；无 `DescriptorId`、无 `MissileType`、无 `Count`、无 `MountingType`、**无 `PhysicalProperty`**。
- 对象 id 81216–113457；**0 个在 TOPO 顶层注册表**（`n.top_objects`）。相关类量：generator 382、connoisseur 489、WeaponInfo 711、TDepictionMissileSelector 55、TDepictionTemplate 5175、TDepictionDescriptor 15909。

## 3. 全库画像（只读重算）

### 3.1 值分布

- **WeaponIndex**：`1:198、2:1002、3:624`（去重宿主组 W1:56、W2:253、W3:195；generator 口径 49 / 253 / 195）。
- **MissileIndex**（1–30）：

| M | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17–25 | 26–30 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 条数 | 497 | 488 | 273 | 253 | 71 | 67 | 38 | 38 | 13 | 13 | 12 | 12 | 7 | 7 | 6 | 6 | 各 2 | 各 1 |

- **按 W**：W1: 198 条 / 8 个 (W,M) 对 / max M=8；W2: 1002 条 / 30 对 / max M=30；W3: 624 条 / 16 对 / max M=16。**所有 W 的 M 都从 1 连续**。
- **(W,M) 对共 54 个**，与 54 个 `TDepictionMissileSelector` 一一对应。最热：`(2,1)=253`、`(2,2)=246`、`(3,1)=195`、`(3,2)=193`、`(2,3)=137`、`(2,4)=135`、`(3,3)=96`、`(3,4)=94`、`(1,1)=49`、`(1,2)=49`、`(2,5)=47`、`(2,6)=43`。

### 3.2 引用与列表

- `generator.Missiles` 长度分布：**0:36、1:4、2:61、3:23、4:106、5:2、6:69、7:4、8:53、10:8、12:7、14:2、16:4、18:1、25:1、30:1**（382 个 generator）。
- 1824 个对象都被 1 个 generator 列表包含恰好 1 次；**无重复项、无遗漏、无多余**。346 个 generator 非空，36 个空。
- 入边只有 `TMissileCarriageSubDepictionGenerator.Missiles` 的 1824 条；**没有**其它类或字段指向本类（不是 module/conn/WeaponInfo/炮塔/Unit 的直连）。
- `(gen, W)` 组 497 个；宿主 `(unit, W)` 组 504 个（HAWK 共享 generator → 多 7 个宿主组）；**两口径全部 100% 为 MissileIndex 1..Count**。
- 组尺寸（宿主口径）：1:9、2:215、3:27、4:182、5:4、6:29、8:25、10:1、12:5、14:1、16:4、25:1、30:1。去掉 HAWK 重复后 generator 口径 497 组（size=3 的 27→20）。

### 3.3 与 MissileType / MountingType（由匹配的 WeaponInfo 继承；本类无这些字段）

| 口径 | 结果 |
|---|---|
| 唯一 MissileInfo 按 MissileType | 1:893、2:931 |
| 唯一 MissileInfo 按 MountingType | 省略:1361、2:463 |
| generator 组（497）按 MissileType | 1:278、2:219 |
| generator 组（497）按 MountingType | 省略:405、2:92 |
| 宿主组（504）按 (W, MissileType) | (1,1)43、(1,2)13、(2,1)77、(2,2)176、(3,1)165、(3,2)30 |
| 宿主组（504）按 (W, MountingType) | (1,空)55、(1,2)1、(2,空)165、(2,2)88、(3,空)192、(3,2)3 |

完整 54 对选择器表、逐值分布、宿主表在 JSON 的 `data_profile`（`selector_by_pair` / `selector_table` / `pair_counts_by_weapon`）。

## 4. 出边：Depiction → 逐枚 TDepictionTemplate → 选择器 → mesh

### 4.1 模板（1,824 个，全独享）

- 1824 个 `Depiction` 目标 **互不相同**（id 94143–113464）；每个只被 1 条 `MissileInfo.Depiction` 引用。
- 模板**只有 2 个属性**：`DepictionAlternatives` + `Selector`。没有 Actions / Operators / SubDepictions / Constants。
- `DepictionAlternatives` 长度全为 2，顺序全 `[high, none]`：
  - **high**：`TDepictionDescriptor`，仅 `SelectorId` + `MeshDescriptor`；1824 个 high descriptor 互异（各 1 条入边）。
  - **none**：全为共享 `TDepictionDescriptor #100742`（只有 `SelectorId`，没有 MeshDescriptor）。
- high 的 `MeshDescriptor` → `TResourceMultiMaterialMesh`：1824 个对象互异（各 1 条入边，`UsefulnessMask=81920`），**但 FileName 仅 86 种**：65 个 `Ammo/Missiles` + 21 个 `Ammo/Bombes`。
- Top FileName：AIM_9_Sidewinder 276、FAB_500 96、AIM_120_Amraam 75、Hellfire 68、Mk_20_Rockeye_II 60、R_60_Molniya 56、Mk_77 52、AIM_7_Sparrow 50、Shturm 48、Mk_82 47、AGM_65_Maverick 44、R_73_Vympel 44、Kub 42、Malyutka 42、Mk_83 37。

### 4.2 选择器（54 个在用；PP 是显隐钥匙）

- 1824 个模板的 `Selector` 全是 `TDepictionMissileSelector`；去重 **54 个**（55 个中的 54 个给本类）。
- **1824/1824 的 `PhysicalProperty` 恰为 `tourelle{WeaponIndex}_missile_{MissileIndex}`**；54 个 PP 与 54 个 selector 一一对应。
- **54/54**：`HighLimit=20000.0`、`HighLimitFar=60000.0`、`Camera=TRAN[3] DefaultWorld`、`CameraMoverManagerModernWarfare=TRAN[93] CommonTexture_MotherCountryFlag_RFA`。
- 使用数 Top：#105065 253、#105067 246、#103499 195、#103501 193、#105069 137、#105071 135、#103503 96、#103505 94、#102858 49、#102860 49、#105073 47、#105075 43、#102862 40、#103172 24、#105077/#105079 各 25…
- 使用数直接等于对应用例数：`tourelle2_missile_1` 253 条 = 54 对里的 (2,1) 253 条。

> **口径纠正**：早前 `TMissileCarriage*` 深档写“1 个 TDepictionMissileSelector 未用（#100743）”。全图重算与 `TDepictionTemplate` / `TDepictionDescriptor` 深档一致：**#100743 在用**，PP=`InShowRoom`、HighLimit 1000000、HighLimitFar 1000001，被 **279** 个固定翼起落架 `TSubDepiction` 模板引用。55/55 selector 都有入边；本类恰好用另外 54 个。

## 5. 与 `TMissileCarriageWeaponInfo` 的 Count ↔ MissileIndex 回路

**关系类型**：不是 ObjectReference，而是 `(WeaponIndex, MissileIndex)` 的软索引对齐。WeaponInfo 来自同一 `generator.MissileCarriageConnoisseur.WeaponInfos`。

| 检查 | 结果 |
|---|---|
| 非空 generator 的 `(gen, WeaponIndex)` 组 | **497** 组；MissileIndex 全为 `1..Count`，无缺口/重复 |
| 按 Count 找同 conn 唯一同 W 的 WeaponInfo | **497/497** 唯一匹配（无多候选） |
| 宿主 `(unit, WeaponIndex)` 非 `MountingType=1` 组 | **504/504** 全覆盖（每组 1..Count） |
| `MountingType=1` 的 generator 宿主 WeaponInfo | **71/71** 无 MissileInfo（0 条混入） |
| 无 generator 宿主 | 100 个单位 / 136 条 info；`MountingType=1` 10 条；W1–7 = 67/29/21/11/5/2/1 |
| 有 generator 宿主 conn 的 WeaponInfo | 575 条：W1 61、W2 307、W3 207；**无 W4–7** |
| 全库 W4–7 | 19 条（11/5/2/1），**全在无 generator 宿主** |
| 1824 的构成 | 504 个宿主组 Count 之和（宿主口径 1845 = 1824 + HAWK 3 条×7 个额外宿主） |

- **A-10 例**：`#77150`（W2、MissileType2、Count6、MountingType 省略）↔ `Missiles` 中 W2 的 6 条，M1–6。
- **AH-64 例**：`#74775`（W2、MType2、**MountingType1**、Count38，火箭巢）→ **无**逐枚条目；`#74776`（W3、MType2、Count8）→ 8 条 W3/M1–8。
- **Kub 例**：`#59050`（W1、MType1、Count3）↔ 3 条 W1/M1–3。
- **空 generator**：36 个（对应 36 个宿主）；其 conn 共 41 条 WeaponInfo，**全是 MountingType=1**。别“自动补齐”。
- **EXP-02 只证明**：只改 `WeaponInfo.Count 6→5` 时模型少一枚、面板仍 x6；`Count=2` 两次预览崩。**没有**删/加本类条目或改 MissileIndex 的实验；不能把它叙述为“本类导致开火变化”。

## 6. 宿主、分布、共享

### 6.1 宿主覆盖

- `TUniteAuSolDescriptor` 共 2,204；有 `MissileCarriage` 模块 **489** 个。
- 有 `SubDepictionGenerators` 的宿主 **389** 个/389 张主模板（每模板恰好 1 个 generator）；382 个 generator。
- 389 家自己的 `MissileCarriage.Connoisseur` 与 `generator.MissileCarriageConnoisseur` 的 WeaponInfo 签名 **389/389 相同**（7 家 HAWK 仅指针不同）。
- 353 个宿主有非空 Missiles（346 个非空 generator + HAWK 8 家共用折 7），36 个宿主空（=36 个空 generator）。
- **100 个**有 `MissileCarriage` 模块的单位没有 generator（含 BMP1P #18753、Berliet Exocet #18847 等）。不是坏档。
- 宿主 `Factory` 分布（389）：7 空军 260、11 直升机 52、13 支援 42、12 海军 23、10 侦察 8、8 车辆 3、9 坦克 1。
- 1824 条按宿主 Factory 去重：7:1286、11:248、13:146、12:92、10:34、8:14、9:4。
- 每宿主 MissileInfo 数分布：0:36、1:4、2:61、3:30、4:106、5:2、6:69、7:4、8:53、10:8、12:7、14:2、16:4、18:1、25:1、30:1。最多：Su-24MP #20799=30、F4Ds_ROK #20643=25、Su-25T #20802=18。

### 6.2 共享清单（改前必须克隆）

| 对象 | 数量 | 证据 |
|---|---:|---|
| `TDepictionMissileSelector` | 54 | 全部被本类 1824 条用；#105065 253、#105067 246、#103499 195、#103501 193… 按 (W,M) 全局共享；改 PP/HighLimit 必须先 clone |
| `TDepictionDescriptor #100742`（none） | 1 | 被 1824 + 279 起落架 = **2,103** 个模板引用，永不原地改 |
| 弹体资源 `FileName` | 86 | 1824 个 mesh 对象共用 86 个文件；改资源文件影响所有引用（如 AIM_9_Sidewinder 276 条） |
| `TMissileCarriageSubDepictionGenerator #63625` | 1 | 8 家 HAWK 共用；Missiles #84004–#84006、模板 #96554–#96556；改前 clone generator+3 条+3 模板 |
| 本类对象 / 模板 / high descriptor / mesh 对象 | 1824 各 | 对象层面互异、各恰 1 条入边（HAWK 3 条经共享 generator 间接给 8 家） |

**HAWK 8 家**：`#63625` 的 Missiles = [#84004, #84005, #84006]（W1/M1–3）→ 模板 #96554–#96556 → selector #102858/#102860/#102862 → mesh Hawk（#109056–#109058）。8 家：I_Hawk_III_ITA #19128（own conn 49810）、M727_Hawk_P3_US #19461（51416）、M727_Hawk_PIP1_NL #19462（51421）、M727_Hawk_PIP_ROK #19464（51431）、M727_I_Hawk #19465（51436）、M727_I_Hawk_ROK #19467（51446）、Shenav #19853（53340）、Shenav_II #19854（53345）。除 #19465 外 7 家 `generator.MissileCarriageConnoisseur=#51436`（#19465 的 conn），但 8 家 WeaponInfo 均为 `{W1, MissileType1, Count3, MountingType 省略}`，内容等价。**不要“修正”这个指针；改要连 generator 整条克隆。**

### 6.3 列表顺序

380/382 个 generator 的 Missiles 按 (WeaponIndex, MissileIndex) 升序；两个例外：`#75334` Unit_HN42M_Gama 与 `#75347` Unit_HN45M_Gama_2，序列都是 `[3.1,3.2,3.3,3.4,2.1,2.2]`。**两种顺序都合法** → 引擎读字段而不靠列表位置是合理推断，但未实机验证。

## 7. 典型样本（全值）

| 项目 | A-10A THUNDERBOLT II | AH-64 Apache | 2K12 Kub | M727 I-Hawk（HAWK 共享） |
|---|---|---|---|---|
| unit | #20557 | #20315 | #18634 | #19465（共 8 家） |
| 主模板 / generator / conn | #56838 / #77138 / #56845 | #55739 / #74768 / #55743 | #47363 / #59044 / #47367 | #51434 / #63625 / #51436 |
| WeaponInfos | #77150（W2、MType2、Count6） | #74775（W2、MType2、Count38、**MT1**）；#74776（W3、MType2、Count8） | #59050（W1、MType1、Count3） | #66719（W1、MType1、Count3） |
| MissileInfo | #91307–#91312（W2/M1–6） | #89955–#89962（W3/M1–8；W2 无） | #81216–#81218（W1/M1–3） | #84004–#84006（W1/M1–3） |
| Depiction 模板 | #100744–#100749 | #100232–#100239 | #94143–#94145 | #96554–#96556 |
| Selector | #105065/067/069/071/073/075 | #103499/501/503/505/106245/247/249/251 | #102858/102860/102862 | #102858/102860/102862（与 Kub 共享） |
| PhysicalProperty | tourelle2_missile_1..6 | tourelle3_missile_1..8 | tourelle1_missile_1..3 | tourelle1_missile_1..3 |
| high descriptor | #106655–#106660 | #106255–#106262 | #102857/#102859/#102861 | #104374–#104376 |
| mesh / FileName | #109740–#109745 / AGM_65_Maverick | #109410–#109417 / Hellfire | #108479–#108481 / Kub | #109056–#109058 / Hawk |

- AH-64 的 W2 `#74775` 是 38 条 MountingType=1（Hydra 火箭巢）→ 原版 **0** 个 MissileInfo；不要补。
- 反例：BMP1P #18753 有 MissileCarriage 但没有 generator/逐枚外观；Berliet Exocet #18847 同类。
- HAWK 8 家中 7 家的 generator.conn 不是自己的 conn（见 §6.2），但 Missiles 和模板完全共用。

## 8. 怎么用 / 怎么改

1. **选模板**：A-10 #20557（W2/M2/Count6，6 条都指 AGM_65_Maverick）、AH-64 #20315（W3/M2/Count8 地狱火；W2 火箭巢无条目）、2K12 Kub #18634（W1/M1/Count3）、HAWK #19465（共享 generator 范例）。T-34 没有此链。
2. **只换一枚弹的模型**：`generator.Missiles[] → MissileInfo → Depiction(TDepictionTemplate) → DepictionAlternatives 的 high → TDepictionDescriptor → MeshDescriptor → TResourceMultiMaterialMesh.FileName`。克隆 template / high descriptor / mesh 三件（原版对象各 1 条入边；HAWK 先 clone generator），改 `FileName` 为新 `.Ase2NdfBin`，把 MissileInfo.Depiction 指向克隆模板。**不要改共享 none #100742 或 54 个共享 selector。**
3. **加一枚/一组**：克隆整链（module→conn→WeaponInfos→generator→MissileInfo→模板→descriptor→mesh；主模板 `SubDepictionGenerators` 指到新 generator，PylonSet 与 conn 同步）。`WeaponIndex` 填同组 WeaponInfo.WeaponIndex（=炮塔 TagIndex，不是 0 基）；`MissileIndex` 填 1..Count 连续不重；模板 selector 的 `PhysicalProperty` 必须 `tourelle{W}_missile_{M}`（新 (W,M) 就克隆 selector 改 PP，并确认模型骨架有同名物理状态）。最后 `WeaponInfo.Count=条数`；要改备弹还要对 `WeaponManager.Salves[SalvoStockIndex]×NbTirParSalves`。
4. **不要**给 MountingType=1 火箭巢补 MissileInfo，不给空 generator 自动补条目，不把 W4–7 的 WeaponInfo 当模板。W4–7 的全在无 generator 宿主。
5. **WSD 参考**：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L675–768 有 4 条 MissileInfo 的完整 WSD 写法（WeaponIndex `2u`、MissileIndex、`Depiction : t09 = @object TDepictionTemplate (...)`，且每枚有自己克隆的 selector）。字段顺序/类型可照抄；其 PP=`tourelle2_missile_1..2` / `tourelle3_missile_1..2`。
6. **核对**：3/3 字段有值；按 (generator, W) 分组后 MissileIndex 恰为 1..Count；对应 WeaponInfo.Count 一致；每模板 high+none 两档；PP 与 (W,M) 匹配；未改共享对象（54 selector / #100742 / #63625）。

## 9. 坑（按踩中概率）

1. **把 `PhysicalProperty` 当本类字段**：schema/数据只有 3 个字段；`tourelle{W}_missile_{M}` 在 `Depiction→Selector.PhysicalProperty` 上。不要往 MissileInfo 加字段。
2. **把 WeaponIndex 当 0 基列表下标**：它=同 conn 的 WeaponInfo.WeaponIndex（原版=炮塔 TagIndex，tourelleN 的 N）。1824 条只出现 1/2/3；填错会与 Count/模板 PP 对不上。
3. **MissileIndex 断号/从 0 开始/重复**：原版 497/497 个 (gen,W) 组严格 1..Count；最大 30。缺号/重号的行为未测（EXP-02 的 Count 6→2 崩是相关警告）。
4. **只改本类不改 Count / 只改 Count 不改条目**：数量在 `TMissileCarriageWeaponInfo.Count`，更上游是 WeaponManager.Salves×NbTirParSalves。EXP-02：Count 6→5 只少一枚模型、面板 x6；6→2 预览崩两次。
5. **原地改 54 个共享 selector**：#105065 253 次、#105067 246、#103499 195…；它们按 (W,M) 跨单位复用（Kub 与 HAWK 的 `tourelle1_missile_1` 都是 #102858）。改 PP/HighLimit 前必须 clone。
6. **原地改 `#100742`**：none 描述符被 2103 个模板共用（本类 1824 + 起落架 279）。high descriptor/mesh 对象虽然逐模板独享，但 86 种 FileName 被多单位复用——直接改资源字节会波及所有引用。
7. **把导弹模板当普通模板加 Actions/Operators**：1824 张都只有 `DepictionAlternatives`+`Selector`；无 Actions（社区也说导弹没有 TCompositeHappening）。加开火 FX 应去主模板，不是逐枚模板。
8. **HAWK #63625 共享**：8 家 HAWK 共用 generator、3 条 MissileInfo、3 张模板；7 家 gen.conn 指 #51436（别家 conn），但 WeaponInfo 签名相同。改前 clone generator+Missiles+模板；不要“修正” gen.conn 指针。
9. **给 MountingType=1 补 MissileInfo**：81/81 条 M1 没有逐枚条目；其中 36 个空 generator 对应 36 个宿主、41 条 info 全 M1。原版设计如此，结果未知，不要擅自“修好”。
10. **看到有 MissileCarriage 就以为有 generator**：100 个单位有模块但没 generator（W4–7 的 19 条 WeaponInfo 全在它们身上）。本类只到 W3；百个单位不是坏档。
11. **列表顺序当合同**：380/382 升序，但 #75334/#75347 是 `[W3×4, W2×2]`。按字段读；新增建议排序，但不依赖位置。
12. **同一 MissileInfo/Depiction 复用给多枚**：原版 1824 个对象各 1 条入边（除 HAWK 共享 generator 外）；Steam 说同一 Missile reference 用多次时 “the missiles may not disappear from the aircraft when fired”。要多个外观就各克隆。
13. **同 W 多 WeaponInfo 的特例**：#19887 Stormer_HMV_UK（Starstreak_air/Starstreak_sol）、#20275 Oliver_Hazard_Perry（SM-1/Harpoon）各有两条同 W 的 WeaponInfo，且都**没有** generator。若硬加 generator，MissileInfo 没有 MissileType 可消歧；原版无样本。
14. **T-34 当模板**：T-34 #19914 没有 MissileCarriage；用 A-10/AH-64/Kub。
15. **旧说法“#100743 未用”**：错。它是 InShowRoom 的 TDepictionMissileSelector，被 279 个起落架模板引用；55/55 全用。本类用另外 54 个。

## 10. 实验规格（全部 `not_run`，由 lead 统一通道执行；本次未启动游戏）

| id | 变量 / 做法 | 预期 / 判读 |
|---|---|---|
| **SDMI-T1** | A-10 全链；克隆 selector #105065，把 PP `tourelle2_missile_1` → `tourelle2_missile_6`，只接到克隆 M1 模板 #100744（Count6 不变）。看第 1 与第 6 枚是否同显同隐 | PP 是唯一钥匙 → 两槽同状态；若第 1 枚仍独立 → 索引/槽位也参与 |
| **SDMI-T2** | A-10 全链；只反转 `generator.Missiles` 的 6 条顺序（W/M 字段不变），看预览 6 枚是否还在、第一发/最后消失哪枚 | 行为不变 → 引擎读字段；错位/消失 → 列表位置参与 |
| **SDMI-T3** | Kub #18634：克隆 M2 模板与 selector #102860，PP 改 `tourelle1_missile_4`；MissileInfo.MissileIndex 2→4，M1/M3 与 Count3 不动。看第 2 枚是否消失、第 4 枚出现或报错 | 必须 1..Count 连续 → 缺枚/报错；若照新标签正常显隐 → 索引可跳号 |
| **SDMI-T4** | AH-64：克隆 gen #74768 后给 W2 新增 1 条 M1（模板照 W3 复制，selector clone 改 PP 为 `tourelle2_missile_1`），Count38/MountingType1 不变 | 报错/不显示 → MType1 设计上排除；出现一枚火箭弹 → 只是缺数据 |
| **SDMI-T5** | Unit_M727_I_Hawk #19465：克隆 generator #63625 + 3 MissileInfo + 3 模板（要改 PP 则 clone selector），只改自己一条 mesh；另一组只改共享 #63625 不克隆 | 克隆后只改本机；不克隆 8 家一起变。顺带验证 7 家 gen.conn 指别家是否无后果 |
| **SDMI-T6** | Kub：克隆 M1 模板 + selector #102858，HighLimit 20000→5000、HighLimitFar 60000→10000（另组只改其一），接回 M1。改镜头距离看何时隐藏/切 none | 判定 20000/60000 是否距离阈值与比较方向；阈值语义 unknown |
| **SDMI-T7** | A-10：把 M2 的 MissileInfo.Depiction 改成与 M1 相同的 #100744（两枚都读 missile_1），对局发射第 1/2 发 | 若一发发射后另一模型不消失 → 复现 Steam 警告；若正常 → 警告针对别层复用 |

## 11. 未决问题（open_questions，全部保留）

1. **PhysicalProperty 的写入者/时机**：`tourelle{W}_missile_{M}` 由谁（骨架物理状态、WeaponManager/Salves 消耗、脚本）置位/清除？开火后该枚何时隐藏（按单发还是齐射）？
2. **MissileIndex 是否等于发射/消失顺序**：Steam 说 “corresponds to the order the missiles are fired”；index 小者先打还是先消失？列表顺序是否参与？原版 2 个 generator 列表不排序（#75334/#75347）只是间接线索。
3. **HighLimit 20000 / HighLimitFar 60000 的单位/比较方向/语义**：镜头阈值、可见距离还是物理属性阈值？两阶段？与 TDepictionTemplate 深档 open #1 同源未决。
4. **PP 是否必须有同名骨架状态**：无对应状态时是永不显示、一直显示、报错还是回退 high？自建骨架（J-20 的 AA_1_x）该改节点名还是改 PP？
5. **任意 (W,M) 的可扩展性**：原版只用 W1–3、M1–30 的 54 个 PP；新增 `tourelle4_missile_1` 是否被接受？为什么 W4–7 的 19 条 WeaponInfo 全在无 generator 宿主？
6. **Count/Missiles 失配边界**：EXP-02 只测 Count 6→5（模型少一枚、面板仍 6）与 6→2（预览崩）。本类只改 MissileIndex 断号/删条/重复/多条目会怎样？未测。
7. **36 个空 generator（全 MountingType=1，41 条 info）**：火箭巢只靠 PylonSet/PodPylonSet 显示吗？补 MissileInfo 是忽略、出错还是能显示？
8. **Depiction 模板/对象能否跨槽共享**：原版 1824 条每对象 1 条入边、1824 个不同模板；Steam 警告“same reference … may not disappear”。共享是否真的坏、哪些层可共享（高模/selector 已共享）未测。
9. **新克隆对象的 TOPO/导出登记**：原版 1824 个 MissileInfo 0 个在 TOPO；新建 Ammunition 曾需 TOPO（rd_mod），但不能外推到本类；克隆 MissileInfo/模板/descriptor/mesh 是否要注册，未知。
10. **无 fallback 规则**：模板只有 high/none 两档，none=#100742；读不到 PP 或缺 high/none 时怎么选？HighLimit 与 HighLimitFar 是否对应两阶段？
11. **同 W 两条 WeaponInfo 的消歧**：#19887/#20275 同 W 双 info 且无 generator；若硬加 generator，MissileInfo 无 MissileType，是否只能靠 Count 相等/不同来碰？
12. **TOPO**：本类全部非顶层；克隆时若被独立注册为顶层，是否会改变生命周期/重复渲染？未验证。

## 12. 证据与来源

**本轮重算（只读）**：`core/ndf_explore.Model(data/ndf/everything.ndfbin)`（126,019 对象 / 375 类）——1824 实例/3 字段/全部填充；W/M 分布与 54 对；入边 1824 仅来自 generator.Missiles，346 源、每对象 1 次；模板 1824 独享/2 属性/high+none；54 selector 的 PP 1824/1824 匹配且 HighLimit 20000/60000；497 个 (gen,W) 组与 504 个宿主组全部 1..Count（504/504 非 M1 覆盖，71/71 M1 无条目）；389 宿主（489 有 MissileCarriage；100 无 generator）；Factory 分布；HAWK #63625 8 家；2 个非排序 generator；#100743 由 279 起落架模板使用（55/55 selector 全用）；0 个 MissileInfo 在 TOPO。

**社区 / 仓库**：
- Steam『help for modding』讨论（本轮 web_search 得摘要；直连 web_fetch 两次超时）：<https://steamcommunity.com/app/251060/discussions/0/558752450924292432/> — “Open the Missiles collection, the object references determine what weapon models show on the aircraft”；“opening the Missile object reference it will show MissileIndex; this corresponds to the order the missiles are fired, if you use multiple of the same reference the missiles may not disappear from the aircraft when fired”。
- `archive/research/rd_mod-src/development/logs/2026-12-08-model-refinement.md` L31、L65、L106：可见弹体由 MissileCarriage/Connoisseur/WeaponInfo/SubDepictionGenerator 协作；WeaponIndex+MissileIndex 区分武器组与组内枚数；TDepictionMissileSelector 读 `tourelleN_missile_M`；J-20 挂载/TOPO 坑。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L675–768：4 条 MissileInfo 的 WSD 原文，每枚 clone selector。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6080–6085、L6181、L6206（`TMissileCarriageSubDepictionMissileInfo@Eugen` + evector traits）。
- `archive/research/WRG-Patcher-src/.../RenderRules.h` L225–237、`GraphEquivalence.h` L433–444：generator/render 路由背景（未单列本类 Missiles 字段）。
- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md`、`missiles.md` 已读全文：grep SubDepiction/MissileInfo/MissileIndex/PhysicalProperty/MissileCarriage **0 命中**（不覆盖这层）；仅一般模型/导弹飞行字段。
- 前轮浅层：`docs/modules/01-weapons.md` L212（存在与按索引）、`docs/modules/03-visual.md` L106（入边 1,824）、`docs/modules/00-overview.md` L70（外观链）。
- 深档：`docs/modules/deep/TMissileCarriageModuleDescriptor.md`、`TMissileCarriageWeaponInfo.md`、`TDepictionTemplate.md`（§3.2/§3.6/§9 坑 9）、`TDepictionDescriptor.md`；`docs/UNIT_SCHEMA.md` L289/L342；`docs/UNIT_AUTHORING_GUIDE.md` L238–260；`docs/NDF_DATA_GRAMMAR.md` L256；`docs/modules/EXPERIMENT_LOG.md` L37–53（EXP-02）。
- 旧假设：`archive/shelved/docs/archive/BIGMEK_PLAN_rounds1-24.md` L246–258 “打掉一枚就少渲染一个”是未验证旧笔记，不作结论。

**完整证据/来源数组**（18 条 evidence、21 条 sources、7 条 tests、12 条 open_questions、字段/数据画像/选择器表）见同名 JSON。
