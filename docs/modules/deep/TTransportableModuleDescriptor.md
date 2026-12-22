# TTransportableModuleDescriptor · 可运输（被运载方）模块表

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-transportable` · 状态 **needs_test** · 置信度 **确定**（结构/计数/取值/接线全部只读复算；运行语义未实机）
>
> 机器可读版：`data/modules/deep/TTransportableModuleDescriptor.json`。数据源：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象），`core/ndf.py` 只读解析；未启动游戏、未改 NDF、未改任何其它文件。

## 0. 一句话

**挂在“被运载单位”身上的直挂模块，回答四件事：我这类货物能被谁装（`Categories`）、部署时能选哪台具体运输载具（`TransportListAvailableForSpawn`）、运输 UI 里用哪个标签图标（`TransportedTexture`）、运载工具被毁后我承受多少压制（`SuppressDamageRatioIfTransporterKilled`）。**

- **290** 个实例、**5** 个声明属性；**全部** 290 个都被 `TUniteAuSolDescriptor.Modules['Transportable']` **直挂**引用（不是 `TModuleSelector`）。
- 覆盖 **1,627 / 2,204 = 73.8%** 的地面单位。`TUniteDescriptor`（公司/FOB/导弹等 2,641 个）**0** 条。
- **290/290 都有 `barge` 类别**；271 个另有 `infanterie`（= 全部 372 个步兵）。`['barge']` 的 19 个描述符覆盖 1,255 个非步兵地面单位。
- 白名单 **281/290** 有：**932 条边 → 189 个不同运输单位**；**9 个没有**（含 T-34 `#21209`），共 610 个单位没有部署运输选项。
- `SuppressDamageRatioIfTransporterKilled` **290/290 = 0.75**（只有这一个值）。
- `TransportedTexture` **290/290**、15 个 `TUIResourceTexture`（`transport_*.png` 标签图）；T-34 → `#34669 transport_armored.png`。
- T-34 `#21209` 被 **182 个单位**（跨 21 国）共享；`#20926` 被 **209** 个单位共享（最大）。
- 本版**没有** `AllowedTransporters` 字段/类/字符串；实际字段是 `TransportListAvailableForSpawn`。

## 1. 在对象图里的位置

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor，Modules 25 条 = 20 selector + 5 直挂)
  └─ Modules[18]  key="Transportable"      ← 0 基第 18 / 1 基第 19；槽顺序随单位变
        ObjectReference（直挂，无 TModuleSelector / 无 Default）
        └─────────────▶ TTransportableModuleDescriptor #21209
             ├─ ControllerName ............................ "TransportableController"
             ├─ Categories ................................ ["barge"]
             ├─ SuppressDamageRatioIfTransporterKilled .... 0.75
             ├─ TransportedTexture ────────────────────────▶ TUIResourceTexture #34669
             │     FileName = GameData:/Assets/2D/Interface/UseInGame/LabelIcons/transport_armored.png
             │     UsefulnessMask = 8404992，AsynchronousTextureSourceCarac = 66
             └─ TransportListAvailableForSpawn ............ （字段缺失）
```

配对关系（**不是**本类的入边，是类别词表＋清单的对应）：

```text
TTransportable.Categories  ◀── 同一词表 ──▶  TTransporter.Categories
TTransportable.TransportListAvailableForSpawn ──▶ 具体运输单位 (TUniteAuSolDescriptor)
                                                       └─ Modules['Transporter']（TModuleSelector）
                                                            └─ TTransporterModuleDescriptor
```

## 2. 全量账目

| 项目 | 数值 | 备注 |
|---|---:|---|
| 实例数 | 290 | class_id 87；`schema_reference.json` objects=290；没有未用实例 |
| 声明属性 | 5 | 全部实写 ≥281；无 `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId`，`top=False` |
| 入边 | **1,627** | 100% 来自 `TUniteAuSolDescriptor.Modules['Transportable']`，值类型 1,627/1,627 = ObjectReference（直挂） |
| 入边来源其它类/属性 | 0 | 全库 126,019 对象所有属性递归扫描（含 List/Map/MapList）；0 条来自 selector/Filter |
| 覆盖单位 | 1,627 / 2,204 | **73.8%**；`TUniteDescriptor` 2,641 个 0 条 |
| 出边 | 1,222 | `TransportedTexture` 290 + `TransportListAvailableForSpawn` 932 |
| 不同出边目标 | 15 + 189 | texture 15；transport 单位 189 |
| 单位带白名单 | 1,017 | 362 步兵 + 655 `barge` 类；正好 = 有 `TextureTransportForInterface` 的 1,017 单位 |
| 无白名单单位 | 610 | 来自 9 个缺字段描述符（600 barge-only + 10 步兵） |
| 在 `TAllUnits.PlayableUnits`（2,225） | 1,626 / 1,627 | 唯一不在：`Unit_HEMTT_E3 #113400` |

### 2.1 填充与取值

| 属性 | 类型 | 有值 | 占比 | 值分布（实测） |
|---|---|---:|---:|---|
| `ControllerName` | TableString | 290 | 100% | `TransportableController` ×290（唯一值；字符串索引 10438） |
| `Categories` | List\<TableString\> | 290 | 100% | `["infanterie","barge"]` ×271；`["barge"]` ×19（**每个都含 barge**） |
| `SuppressDamageRatioIfTransporterKilled` | Float32 | 290 | 100% | `0.75` ×290（唯一值，精确） |
| `TransportListAvailableForSpawn` | List\<ObjectReference → TUniteAuSolDescriptor\> | 281 | 96.9% | 1 项×31、2 项×25、3 项×100、4 项×74、5 项×51；合计 932 条 → 189 个不同单位 |
| `TransportedTexture` | ObjectReference → TUIResourceTexture | 290 | 100% | 15 个目标；见 §3.5 |

### 2.2 入边与槽位

- 1,627 条入边 = 1,627 个不同 `TUniteAuSolDescriptor`，每个恰 1 条 `Modules['Transportable']`，无重复槽、无别键。
- 槽位（`Modules` 是 List of Map，0 基）：**18 → 1,169 单位、17 → 457、19 → 1**。T-34 是 18；不要假设所有单位固定下标，按 key `Transportable` 找。
- 值形态：`Modules` 项的值是 `ObjectReference` → 本类描述符；**不是** `TModuleSelector`。全库 0 条本类入边来自任何 selector 的 `Default` / `Filter.Descriptor`。
- 所有 290 个实例都在入边里（无孤儿）；本类没有无主实例。

### 2.3 出边

| 出边 | 条数 | 目标类 | 不同目标 | 备注 |
|---|---:|---|---:|---|
| `TransportedTexture` | 290 | TUIResourceTexture | 15 | 唯一 ObjectReference 出边之一 |
| `TransportListAvailableForSpawn` | 932 | TUniteAuSolDescriptor | 189 | 全部是带 `TTransporter` 的运输单位 |

## 3. 五个声明属性（全部 / 本类只有这 5 个）

### 3.1 `ControllerName` — TableString，290/290 = `TransportableController`

控制器名字符串，决定本槽由哪个运行期 module 实现（RTTI 中有 `TTransportableModule` / `TTransportableModuleDescriptor`）。它与 `Modules` 的 key `Transportable`（字符串 5948）不是一回事；本字段的值 `TransportableController`（字符串 10438）才是 controller。
- **典型**：290/290 唯一值 `TransportableController`。
- **改法**：一般不动。它是内联表字符串，不是引用；写错不一定会被校验器拦（没有声明枚举），运行期可能找不到实现（未测）。不要和 TTransporter 的 `TransporterController` 混。

### 3.2 `Categories` — List\<TableString\>，290/290

被运载**兼容类别**，与 `TTransporterModuleDescriptor.Categories` 共用词表。全库只有两个 token：

- `infanterie`：步兵——可乘 APC / 步战车 / 运输直升机（283 个运输单位：`#34680` 211 + `#43760` 72）。
- `barge`：可乘登陆舰/登陆艇（4 个运输单位：`#43379`）。

**不是**容量/重量/人数；没有第三种；也没有空的或只有 `infanterie` 的实例。

| 取值 | 描述符数 | 覆盖单位 | 单位构成 |
|---|---:|---:|---|
| `['infanterie','barge']` | 271 | 372 | 全部 `UnitMovingType=1` 步兵 |
| `['barge']` | 19 | 1,255 | 2 轮式重 49、3 轮式轻 293、5 履带 516、7 两栖轮 141、8 两栖履带 256 |

- **数据读法**：932 条白名单边全部满足“来源 `Categories` ∩ 目标 TTransporter.Categories ≠ ∅”；没有任何一个来源单独带 `infanterie`（它总是与 `barge` 同现）。
- **改法**：先 clone。给车辆加 `infanterie` 才**可能**被 APC/运输直升机装（还要补白名单；只改类别是否自动出现选项未实机，TT-T2）。删 `barge` 会断掉登陆艇兼容。不要造第三个 token（运行期只认 TTransporter 词表里出现过的两个）。原版顺序恒为 `['infanterie','barge']`；类别是字符串不是对象引用。

### 3.3 `SuppressDamageRatioIfTransporterKilled` — Float32，290/290 = 0.75

**运输工具被毁且该单位存活时，该单位承受的压制伤害占其“压制上限（suppression ceiling）”的比例。** 社区数据字典（ResidentMario/wargame-data README）对该字段的说明（按语义重述）：若运输工具被毁而该单位存活，它将承受相当于自身总压制上限该百分比的压制伤害（字段名 `SuppressDamageRatioIfTransporterKilled`）。

- 是 **suppression（压制）**，不是 HP/物理伤害。旧中文速记“乘员受击比例”不准确，应读作“乘员压制上限比例”。
- 也**不是** TTransporter 的 `WreckUnload*` 三字段——那在运载方一侧，是运载工具被毁时的额外物理/眩晕/压制加成；只有直升机模板 `#43760` 有（物理 12.0 / 眩晕 500.0 / 压制 1.0）。
- **典型**：290/290 全是 0.75，没有第二个值。常见 `MaxSuppressionDamages=800`（145/150 个 `TModernWarfareCommonDamageDescriptor`；另有 2000/1000/4000，来自全库 CDD 统计）→ 0.75 就是 600 点压制（算术推算，未实机）。
- **改法**：先 clone（`#21209` 被 182 单位共享）。小数写 0–1；原版恒 0.75，不要写成 75。实验见 TT-T6。

### 3.4 `TransportListAvailableForSpawn` — List\<ObjectReference → TUniteAuSolDescriptor\>，281/290

**部署（spawn）时该单位可选的“具体运输载具单位”白名单。** 每一项是 `TUniteAuSolDescriptor` 的 ObjectReference（运输方单位，带 TTransporter 模块），**不是** `TTransporterModuleDescriptor`（34680/43760/43379），也不是公司。WGRD Mod Toolkit units.md 的说明（按语义重述）：`TransportListAvailableForSpawn` 是部署时提供的运输选择；ResidentMario 数据字典对 `Transporters` 列的解释（按语义重述）：以竖线分隔的、可作为该单位运输者的单位 ID 列表。

| 指标 | 数值 |
|---|---:|
| 有字段 | 281 / 290 |
| 长度分布 | 1:31、2:25、3:100、4:74、5:51（没有 0 项列表） |
| 引用总数 / 不同目标 | 932 / 189 |
| 目标类 | TUniteAuSolDescriptor ×932 |
| 全部带 TTransporter？ | 189/189 是（932/932 条边） |
| 类别相交？ | 932/932 是：920 条 `['infanterie','barge']`→`infanterie`；12 条 `['barge']`→`barge` |
| 目标自身也有 Transportable | 135/189（= Factory 8 的那些） |
| 目标 Factory | 8→135、11→52、12→2（LCM_8、Yuqing） |
| 不同列表数组 | 213 / 281（很多原样复用） |
| 排序 | 123/281 按 id 升序（无排序保证） |

**例子**

- `#21001`（`Unit_2eme_REP` #18648，唯一 owner）：4 项 = `Unit_VLRA_Transport #20139`、`Unit_VAB #20123`、`Unit_SA_330H_Puma #20498`、`Unit_AS565_Panther_FR #20326`（全 FR、全是 infanterie 类运输）。
- `#21121`（185 单位）：1 项 = `Unit_LCM_8 #20269`；`#21599`（138 单位）：1 项 = `Unit_Type_068_Yuqing #20290`。
- 被列最多的目标：`Unit_SPW_60PB #19821`（13 个描述符）、`Unit_Buffel_APC_SA #18856` / `Unit_SKOT2 #19798` / `Unit_Alvis_Stalwart_UK #18728` / `Unit_BTR_60P_NK #18826`（各 12）、`Unit_VAB #20123` 等（11）。

**改法**：填运输**单位** id；目标须是 TTransporter 持有者且类别匹配。不要填 TTransporter 描述符或 Company。步兵列表要同国：**362 个有列表的步兵单位，列表中的所有目标都与该单位 `MotherCountry` 相同（0 跨国）**。`barge` 列表是阵营级：**6 个描述符（PACT 8 国）只指 CHI 的 Yuqing，6 个（NATO 15 国）只指 US 的 LCM_8**（见 §5.4）。新运输单位若换 Factory/牌组类别，要连其 CompanyUnit/Company 一起克隆、放进同一 Factory 并注册 `PlayableUnits` / 序列化 id（见 §10）。顺序未保证有语义（TT-T10）。

### 3.5 `TransportedTexture` — ObjectReference → TUIResourceTexture，290/290

该被运载单位的**运输类别标签图标**（UI 小图标）。15 个目标全是 `GameData:/Assets/2D/Interface/UseInGame/LabelIcons/` 下的 `Transport_*.png` / `transport_*.png`。**不是**单位卡图（`TextureForInterface`），也**不是**单位字段 `TextureTransportForInterface`（后者是运输卡背/卡面，T-34 没有）。

| texture # | 文件（LabelIcons/） | 描述符数 | 单位数 |
|---:|---|---:|---:|
| 34569 | Transport_REGINF.png | 92 | 139 |
| 34561 | Transport_RECO.png | 43 | 55 |
| 34880 | Transport_LAAD.png | 31 | 49 |
| 34892 | Transport_ELIINF.png | 26 | 33 |
| 34858 | Transport_SUPPORT.png | 23 | 27 |
| 34547 | Transport_COMMAND.png | 23 | 23 |
| 34851 | Transport_ATGM.png | 17 | 29 |
| 34872 | Transport_FLAME.png | 16 | 17 |
| 34817 | transport_supply.png | 3 | 40 |
| 34915 | transport_CMD.png | 3 | 112 |
| 34473 | transport_APC.png | 3 | 532 |
| 34669 | transport_armored.png | 3 | 241 |
| 34446 | transport_flak.png | 3 | 158 |
| 34427 | transport_howitzer.png | 3 | 171 |
| 113412 | Transport.png | 1 | 1（HEMTT_E3） |

所有 15 个目标的 TUIResourceTexture 都是 `UsefulnessMask=8404992`、`AsynchronousTextureSourceCarac=66`；`TUIResourceTexture` 深档把它们写作“被运载单位的类别标签”。T-34 `#21209` → `#34669`（`transport_armored.png`，与另 2 个描述符共用）。

**改法**：换图标就 clone TUIResourceTexture（或直接用现有 15 个之一），别改共享 texture 本体。要改运输选择 UI 的卡片/卡背，应改**单位字段** `TextureTransportForInterface`（有白名单的 1,017 个单位恰好都有；T-34 没有）。图标到底在哪个界面显示（军械库/牌组/部署列表）未实机（TT-T9），但文件名与兵种角色高度对应。

## 4. 覆盖：谁有，谁没有

### 4.1 按移动类型（UnitMovingType）

| 移动类型 | 有 Transportable | 无 | 说明 |
|---|---:|---:|---|
| 1 步兵 | 372 | 0 | 全部带 `['infanterie','barge']` |
| 2 轮式重 | 49 | 0 | `['barge']` |
| 3 轮式轻 | 293 | 0 | `['barge']` |
| 5 履带 | 516 | 0 | `['barge']` |
| 7 两栖轮 | 141 | 2 | 无的是 `Unit_Barge_OTAN #20259`、`Unit_ProtoBatal_OTAN #20281` |
| 8 两栖履带 | 256 | 2 | 无的是 `Unit_Barge_PACT #20260`、`Unit_ProtoBatal_PACT #20282` |
| 6 直升机 | 0 | 541 | 全无 |
| 9 舰船 | 0 | 32 | 全无 |
| **合计** | **1,627** | **577** | 1,627 + 577 = 2,204 |

> 结论：**Transportable 只给“地面可运输单位”**；全部直升机和舰船都没有。少见的 4 个例外是 2 艘登陆艇（Barge_OTAN/PACT）和 2 个 ProtoBatal 单位（性质未明）；其中 2 艘登陆艇是运载方、有 TTransporter，另外 2 个 ProtoBatal 没有本模块也没有 TTransporter。

### 4.2 按 Factory（军械库页签）

| Factory | 3 后勤 | 6 步兵 | 7 空军 | 8 车辆 | 9 坦克 | 10 侦察 | 11 直升机 | 12 海军 | 13 支援 | 合计 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 有 Transportable | 176 | 294 | 0 | 398 | 232 | 198 | 0 | 6 | 323 | 1,627 |
| 无 | 42 | 0 | 264 | 0 | 0 | 45 | 167 | 59 | 0 | 577 |
| 总数 | 218 | 294 | 264 | 398 | 232 | 243 | 167 | 65 | 323 | 2,204 |

Factory 12 里 6 个带 Transportable 的是陆基反舰导弹发射车（移动类型 3）：`Unit_BAL_SSM #18738`、`Unit_Berliet_Exocet #18847`、`Unit_MOBA #19503`、`Unit_Redut_SSM #19749`、`Unit_Rubezh_SSM #19784`、`Unit_Type_88_SSM #20074`——全部 `['barge']`、无白名单。

### 4.3 可玩性与 “1,017 == 1,017” 强相关

- 带 Transportable 的 1,627 个单位里 **1,626** 个在 `TAllUnits.PlayableUnits`（2,225 项）；唯一不在的是 `Unit_HEMTT_E3 #113400`（描述符 `#113405`，1 个 owner，无白名单，`Transport.png`）。
- **有非空白名单的 1,017 个单位 == `TUniteAuSolDescriptor.TextureTransportForInterface` 非空的 1,017 个单位**（完全同一集合）。强相关（因果未证）：看起来有可选运输的单位才有 `TextureTransportForInterface`；T-34 没有该字段。
- 1,017 = 362 个步兵类 + 655 个 `barge` 类；其余 610（= 372−362 的 10 步兵 + 1,255−655 的 600 barge 类）没有部署选项。

## 5. 与 TTransporter 的对应

### 5.1 TTransporter 的 3 个实例（全部经 TModuleSelector，不是直挂）

| TTransporter # | Categories | owner 单位数 | selector | WreckUnload* | 典型 owner |
|---:|---|---:|---:|---|---|
| 34680 | `['infanterie']` | 211 | 21141 | — | 地面 APC/IFV/卡车（Unit_VAB、Unit_SPW_60PB…） |
| 43760 | `['infanterie']` | 72 | 30862 | 物理 12.0 / 眩晕 500.0 / 压制 1.0 | 运输直升机（唯一带 WreckUnload* 的模板） |
| 43379 | `['barge']` | 4 | 30472 | — | Unit_LCM_8 #20269、Unit_Type_068_Yuqing #20290、Unit_Barge_OTAN #20259、Unit_Barge_PACT #20260 |

合计 287 个 owner（211+72+4）。3 个 selector 的 ControllerName 均为 `TransporterController`，`Default` 分别指向上表描述符。全库没有第 4 个。

### 5.2 类别词表：两个词，两张网

| token | TTransportable（被运方） | TTransporter（运载方） |
|---|---:|---:|
| `barge` | 290/290 描述符都含（覆盖全部 1,627 单位） | 4 单位（#43379） |
| `infanterie` | 271 个描述符含（372 个步兵） | 283 单位（#34680 211 + #43760 72） |

**932 条白名单边 100% 类别相交**：920 条 `['infanterie','barge']` 来源 → infanterie 运输（187 个不同目标）；12 条 `['barge']` 来源 → barge 运输（2 个目标）。0 条不匹配、0 条指向非运输单位。

### 5.3 189 个白名单目标的画像

- 全部是 TTransporter owner（189/189）；135 个自身也带 Transportable（即 Factory 8 车辆：可被运 且 能运步兵）；52 个直升机、2 个登陆艇自身没有 Transportable。
- Factory：8→135、11→52、12→2；MovingType：6→52、8→49、7→24、2→23、3→21、5→18、9→2。
- 被列次数：最多 13（SPW_60PB）、12 有 4 个、11 有 5 个……最少 1；189 个目标里 22 个只在 1 个列表出现。
- 每个目标都带 TTransporter；这验证了“白名单填的是运输方单位，不是别的东西”。

### 5.4 barge 白名单只有两条“大船”

12 个有白名单的 `['barge']` 描述符（覆盖 655 单位）：

| 目标 | 描述符（owner 数） | 覆盖单位 | 阵营 |
|---|---|---:|---|
| `Unit_Type_068_Yuqing #20290` | 20876(28)、21044(43)、21599(138)、21753(24)、21766(22)、23150(13) | 268 | PACT 8 国（CHI/FIN/NK/POL/RDA/TCH/URSS/YUG；21766 只 7 国） |
| `Unit_LCM_8 #20269` | 21093(57)、21121(185)、21130(37)、21196(48)、21280(24)、21399(36) | 387 | NATO 15 国（ANZ/CAN/DAN/FR/HOL/ISR/ITA/JAP/NOR/RFA/ROK/SA/SWE/UK/US；21130 10 国） |

→ `barge` 白名单不是按国家，而是按阵营共用（PACT→Yuqing，NATO→LCM8）。有白名单的 655 个 barge 单位里，仅 68 个“至少一个目标同国”；所以步兵的“同国”规则不适用于 barge。

### 5.5 运输方侧的配套（数据里都存在，供拼装参考）

- **TTransporterCompanyModuleDescriptor**：2 个实例 `#81457 LoadRadius=5720`（285 家公司用）→ 5720×7/520 = **77 m**；`#89634 LoadRadius=11440`（2 家：Company_LCM_8、Company_Type_068_Yuqing）→ **154 m**。**287/287 个运输单位所在公司都有 `TransporterCompany` 模块**。
- **Label.IsTransporter=True**：287/287 家公司（`TWargameLabelModuleDescriptor` 286 个不同 label 对象）都有。
- 这三件套（TTransporter 模块 + company 的 TransporterCompany + Label.IsTransporter=True）与 TK3600 速查表的“change unit to transport”步骤吻合；**但速查表的数字 ID 是别的构建的**（见 §11）。
- 另有公司级 orderable 开关 `CanLoadIntoTransport`（9/24 个 `TModernWarfareOrderableModuleDescriptor`）、`CanUnloadFromTransport`（6/24）——不属本类，供追溯。

## 6. T-34 #21209 全值

`Unit_T34_85M #19914` → `Modules['Transportable']`（0 基第 18 项；1 基第 19 项）→ **#21209**（直挂，非 selector）：

| 字段 | 值 |
|---|---|
| `ControllerName` | `"TransportableController"` |
| `Categories` | `["barge"]` |
| `SuppressDamageRatioIfTransporterKilled` | `0.75` |
| `TransportListAvailableForSpawn` | **字段缺失**（0 项） |
| `TransportedTexture` | `#34669` TUIResourceTexture → `GameData:/Assets/2D/Interface/UseInGame/LabelIcons/transport_armored.png`（UsefulnessMask 8404992；AsynchronousTextureSourceCarac 66） |

- 原生 NDF 里 #21209 只有这四个属性（没有第五个 list，也没有 `_ShortDatabaseName` 之类）；顶层 `top=False`。
- **共享**：同一对象被 **182 个单位**引用（含 `Unit_T34B #19913`、`Unit_T34_85M1 #19915`、`Unit_AMX_30B`、`Unit_AMX_32`、`Unit_Leopard_2`、`Unit_M1A2_Abrams_US`、`Unit_T72B`、`Unit_Challenger2`、`Unit_Merkava_IIIB`、`Unit_Type_85_IIA_CHI`…），跨 **21 国**。完整 182 个 owner 名单在 JSON `t34_snapshot.sharing.owner_names`。
- Unit_T34_85M 自己没有 `TTransporter` 模块，也不是任何 `TransportListAvailableForSpawn` 的目标：类别里没有 `infanterie`（不能乘 APC/直升机是类别推断，未实机）、部署时**没有**运输选项；`['barge']` 只是类别，是否能被 barge 装载见 TT-T4。
- **必须克隆再改**；`#21209` 是“坦克通用、只可上 barge、部署不给选项”的共享模板。

## 7. 共享与模板选择

### 7.1 owner 数分布（290 个描述符 / 1,627 条入边）

```
1→194, 2→62, 3→13, 4→3, 7→1, 13→1, 22→1, 24→2, 28→1, 36→1, 37→1, 43→1,
48→1, 52→1, 57→1, 67→1, 86→1, 138→1, 182→1, 185→1, 209→1
```

**194 / 290（66.9%）是单用，96 个被 2 个及以上单位共用**。所以“clone 再说”不是只对几个大件。

### 7.2 Top 20 共享描述符

| 描述符 | owner 数 | Categories | 白名单 | texture | 国家数 | 代表 owner |
|---:|---:|---|---:|---|---:|---|
| 20926 | 209 | barge | — | transport_APC.png | 21 | Unit_2S15_Norov、Unit_AMX13_VTT |
| 21121 | 185 | barge | 1（LCM_8） | transport_APC.png | 15 | Unit_AMX13_FL12_NL |
| 21209 | 182 | barge | — | transport_armored.png | 21 | Unit_T34_85M、Unit_AMX_30B、Unit_M1A2_Abrams_US |
| 21599 | 138 | barge | 1（Yuqing） | transport_APC.png | 8 | Unit_BJ212_type56_CHI、Unit_BMP1 |
| 20935 | 86 | barge | — | transport_howitzer.png | 21 | Unit_2S19_MstaS |
| 20897 | 67 | barge | — | transport_flak.png | 20 | Unit_2K12_Kub |
| 21093 | 57 | barge | 1（LCM_8） | transport_howitzer.png | 15 | Unit_AMX105_Mk61_NL |
| 21555 | 52 | barge | — | transport_CMD.png | 21 | Unit_Achzarit_Pikud、Unit_BMD1K_URSS |
| 21196 | 48 | barge | 1（LCM_8） | transport_flak.png | 15 | Unit_AMX_13_DCA、Unit_Crotale_FR |
| 21044 | 43 | barge | 1（Yuqing） | transport_flak.png | 8 | Unit_9K33M3_Romb、Unit_9K33_OSA |
| 21130 | 37 | barge | 1（LCM_8） | transport_armored.png | 10 | Unit_AMX13_FL15_NL |
| 21399 | 36 | barge | 1（LCM_8） | transport_CMD.png | 14 | Unit_AR76_CMD_ITA |
| 20876 | 28 | barge | 1（Yuqing） | transport_howitzer.png | 8 | Unit_152mm_SpGH_Dana、Unit_2S1_Gvozdika |
| 21280 | 24 | barge | 1（LCM_8） | transport_supply.png | 15 | Unit_AMX_PRVR_NL |
| 21753 | 24 | barge | 1（Yuqing） | transport_CMD.png | 8 | Unit_BMP1_Sp2、Unit_BTR70_obr_1982 |
| 21766 | 22 | barge | 1（Yuqing） | transport_armored.png | 7 | Unit_BMP1_obr_685、Unit_Charioteer |
| 23150 | 13 | barge | 1（Yuqing） | transport_supply.png | 8 | Unit_FAP_2026A、Unit_MTLBVM |
| 21506 | 7 | infanterie+barge | — | Transport_REGINF.png | 2 | Unit_ATGM_Dragon、Unit_Soldat_Allemand_Leger |
| 21026 | 4 | infanterie+barge | 3 | Transport_REGINF.png | 1 | Unit_75_Highlanders |
| 22318 | 4 | infanterie+barge | 2 | Transport_REGINF.png | 1 | Unit_Buffalos_85_SA |

### 7.3 模板建议

| 需求 | 模板 | 说明 |
|---|---|---|
| 坦克/车辆、只要 barge 类、不要部署运输 | **#21209**（T-34） | barge，无白名单，texture armored，182 单位共用 → 先 clone |
| 车辆、部署时可选登陆艇（NATO） | #21121 / #21093 / #21196 等 | barge + [LCM_8]，15 国共用；先 clone，确认自己国家可用 |
| 车辆、部署时可选登陆艇（PACT） | #21599 / #21044 / #20876 等 | barge + [Yuqing]，8 国共用 |
| 步兵，可选运输 | #21001（Unit_2eme_REP） | infanterie+barge + 4 项 FR 运输：VLRA_Transport/VAB/SA_330H_Puma/AS565_Panther_FR；texture Transport_COMMAND.png |
| 步兵，通用同国模板 | 任意有白名单的同国步兵描述符（362 个有列表步兵都同国） | 按国家挑一个，clone；不要跨国家抄 |
| 无部署选项的步兵 | #21506（7 单位）/ #21018（3 单位） | infanterie+barge 但无白名单 |

## 8. 白名单缺失的 9 个（原版正常，不是坏数据）

| 描述符 | Categories | owner 数 | 代表 owner |
|---:|---|---:|---|
| 20897 | barge | 67 | Unit_2K12_Kub、Unit_2K22M_Tunguska_M |
| 20926 | barge | 209 | Unit_2S15_Norov、Unit_AMX13_VTT |
| 20935 | barge | 86 | Unit_2S19_MstaS、Unit_2S3M_Akatsiya |
| 21018 | infanterie+barge | 3 | Unit_2eme_REP_FAMAS、Unit_CAN_85_Pathfinders、Unit_UK_85_Green_Jacket |
| 21209 | barge | 182 | **Unit_T34_85M**、Unit_AMX_30B |
| 21506 | infanterie+barge | 7 | Unit_ATGM_Dragon、Unit_Soldat_Allemand_Leger、Unit_Soldat_US_Leger |
| 21555 | barge | 52 | Unit_Achzarit_Pikud、Unit_BMD1K_URSS |
| 23158 | barge | 3 | Unit_FAP_2832A、Unit_Oshkosh、Unit_Trabant01 |
| 113405 | barge | 1 | Unit_HEMTT_E3 |

合计 **610 单位**无部署运输选项（7 个 barge-only 描述符 = 600 单位；2 个步兵描述符 = 10 单位）。**不要“补全”；删掉 list 字段/不给 list 是原版常见的“无部署运输”状态。** 另两个反例：`#20926`（209 单位）虽然类别是 barge，却和 T-34 一样没有白名单。

## 9. 相邻字段、易混项（都不是本类的字段，除非注明）

| 字段 | 所属 | 规模（本库） | 是什么 |
|---|---|---:|---|
| `TransportedTexture` | **本类** | 290 → 15 TUIResourceTexture | 被运载单位的**类别标签**小图标（transport_*.png） |
| `TransportListAvailableForSpawn` | **本类** | 281 → 932 边 / 189 目标 | 部署时可选运输**单位**白名单 |
| `Categories` | **本类** | 290 | 兼容类别 token（barge / infanterie） |
| `TextureTransportForInterface` | TUniteAuSolDescriptor | **1,017** 单位 | 运输卡背/被运载卡图（TUIResourceTexture）；**集合 = 有白名单的 1,017 单位**；T-34 没有 |
| `TextureForInterface` | TUniteAuSolDescriptor | 2,204 级 | 单位卡图（如 T-34 #28613），与本类无关 |
| `TextureMotherCountryForInterface` | TUniteAuSolDescriptor | 2,204 级 | 国旗（TransTableReference） |
| `TTransporterModuleDescriptor.Categories` | TTransporter | 3 实例 | 配对词表；WreckUnload* 只 #43760 有 |
| `TTransporterCompanyModuleDescriptor.LoadRadius` | TTransporterCompany | 2 实例 / 287 家 | #81457 5720=77m（285 家）、#89634 11440=154m（2 家：LCM_8/Yuqing） |
| `TWargameLabelModuleDescriptor.IsTransporter` | Label（公司） | 287 公司（286 label 对象） | 运输方标记；社区配方必需 |
| `TShowRoomDeckSerializer.MaxNbTransports` / `MaxNbSuperTransports` | 牌组序列化器 | 1 实例 | **32 / 16**（卡数上限，和 whitelist 不同层） |
| `TShowRoomNdfDeckPack.OptionalTransport` | 预制牌组包 | 160 个中 **28** | 28 个里 21 个在 owner 单位的原版白名单中、7 个不在；不是动态牌组名单 |
| `TShowRoomNdfDeckPack.OptionalSuperTransport` | 同上 | 160 个中 **2** | #20269 LCM_8、#20290 Yuqing；都**不在**原单位白名单（super transport 单独字段） |
| `TUnitSpawnInfos.TransportDescriptor` | TUnitSpawnInfos | 166 个中 **28** | **0/28** 在该单位白名单内；疑为战役直派或旧数据，不是白名单镜像 |
| `TLimitationPerUnit.Transporter` / `SuperTransporter` | 战役限制 | 3,881 个中 **1,063** / **2** | 战役 TLimitationPerUnit 也有运输字段；SuperTransporter 只见 2 条，都指 Yuqing |
| `TPoolElement.TransportTypePriority` | TPoolElement | 335 个中 155 | AI/池子的运输类型优先级整数表，未解 |
| `TModernWarfareOrderableModuleDescriptor.CanLoadIntoTransport` / `CanUnloadFromTransport` | Orderable（公司） | 24 个中 9 / 6 | 公司级装卸命令开关；配合专门 orderable 描述符 |
| `TWargameDeckEndOfMissionRules.TransportsNotToSave` | 任务规则 | 5/5 | 任务结束时哪些运输不保存 |
| **`AllowedTransporters`** | — | **0** | **本版不存在**：无属性、无类、无字符串。不要当字段写。 |

另外：`archive/research/.../units.md` 的 “Carrier-destruction bonuses（WreckUnloadPhysicalDamageBonus / Stun / Suppress）” 属**运载方**；本类只有 `SuppressDamageRatioIfTransporterKilled`。两处名字相近但方向相反。

## 10. 怎么用 / 怎么改

1. **定位**：`Unit_T34_85M #19914` → `Modules['Transportable']`（0 基 18 / 1 基 19）→ 直接 ObjectReference `#21209` → 本类对象。**它不在 selector 链里**，不要找 `Default`；它在 T-34 的 25 条中占 1 条，且 5 条直挂之一是它。
2. **选模板**：见 §7.3。无部署选项的坦克/车辆用 `#21209`；NATO 登陆艇选项用 `#21121`；PACT 用 `#21599`；步兵用 `#21001` 或同国步兵的实例。所有模板都**先 clone**。
3. **克隆与改接**：clone 描述符（新对象/新 DescriptorId）→ 只改目标单位的 `Modules['Transportable']` 指向克隆件。然后按需改：`Categories`（与目标 TTransporter 类别匹配）、`TransportListAvailableForSpawn`（填 TUniteAuSolDescriptor 运输单位引用；目标必须带 TTransporter 且类别相交）、`TransportedTexture`（15 个之一或克隆）、`SuppressDamageRatioIfTransporterKilled`（一般不动 0.75）。
4. **新增/换 Factory 的运输单位**：连运输 unit + CompanyUnit/Company 一起克隆，放进同一 Factory/牌组类别；更新 `TAllUnits.PlayableUnits` 与 `TShowRoomDeckSerializer` 的 `OtanUnitIds`/`PactUnitIds`（必要时）。rd_mod 的 `SPECIAL_CATEGORY` 已实测：给猎人复制私有 Transportable，把 5 个运输引用改指私有运输单位 → 组卡、部署、卸载成功（WZ-551、Z-9A 已验证；另外 3 台 SX250/ZZC-55/Z-5 只进编辑器未逐个实机）；`engineer/build_data.py` L46 注释 “Infantry decks require their spawn transports in the same factory.”。**只克隆主单位而白名单仍指旧运输** → 选项会消失/无法生成（TT-T8）。
5. **步兵列表同国；barge 列表按阵营**（§3.4/§5.4）。不要把别国步兵运输填进步兵列表。
6. **要“能被 barge 装”但不要部署选项**：保持 `['barge']` 且不写白名单（原版 9 个例子 / 610 单位）。要 T-34 有部署选项：clone #21209 + 加 `#20269` 或 `#20290` 到 list（TT-T1 / TT-T5）。
7. **造新的运输载具（运载方，不是本类）**：需要 TTransporter 模块（本版 selector：21141→34680、30472→43379、30862→43760）+ Company 的 `TransporterCompany`（287 家全有）+ `Label.IsTransporter=True`（287/287 家）。**不要照抄 TK3600 的数字 ID**（见坑）。
8. **复核命令**：`python core\ndf_explore.py object Unit_T34_85M --depth 1`；`class-objs TTransportableModuleDescriptor --limit 300`；`python core\ndf_explore.py refs Unit_T34_85M`。本档案 JSON `descriptor_table` 有全部 290 个 id 的类别/owner 数/白名单/texture，可对账。

## 11. 坑（最容易被坑到的）

1. **直挂不是 selector**：`Modules['Transportable']` 直接指向描述符；全库 0 条 selector 入边。别包 `TModuleSelector`，别找 `Default`。
2. **共享先 clone**：`#21209` 182 单位（21 国）、`#20926` 209、`#21121` 185、`#21599` 138、`#20935` 86、`#20897` 67。改描述符本体 = 同时改上百个单位。194 个单用、96 个共享。
3. **9 个无白名单是原版正常**（含 T-34）；共 610 单位。**不要补全**，不要以为数据损坏。
4. **`Categories` 与白名单两回事**：类别是兼容词（`barge`/`infanterie`，数据支持“集合相交”的读法）；名单是具体运输单位白名单。只加 `infanterie` 不保证自动出现选项（TT-T2）；只清名单不会改类别。
5. **`TransportListAvailableForSpawn` 填运输单位（TUniteAuSolDescriptor），不是 TTransporterModuleDescriptor / Company**。原版 932/932 都是带 TTransporter 的单位；填错未测（TT-T3）。
6. **`AllowedTransporters` 本版没有**：属性名、类名、strings 都没有。实际字段叫 `TransportListAvailableForSpawn`。不要自创字段。
7. **`SuppressDamageRatioIfTransporterKilled` 是压制不是物理伤害**；是“占压制上限的比例”，旧译“乘员受击比例”不准确；与运载方的 `WreckUnload*` 相反方向（运载方那三个只在 #43760 直升机上）。
8. **290/290 恒 0.75**：没有其它值；不要把它当可自由找参考的范围值。
9. **步兵白名单同国、barge 白名单按阵营**：362 个有列表步兵全部目标同国（0 跨国）；有列表的 655 个 barge 单位只有 68 个有同国目标。PACT→Yuqing（268 单位/6 描述符）、NATO→LCM8（387 单位/6 描述符）。
10. **换 Factory 要连运输单位一起克隆并同厂**：rd_mod engineer 注释 + SPECIAL_CATEGORY 实测；否则运输选项缺失/无法生成。
11. **`TextureTransportForInterface` ≠ `TransportedTexture`**：前者是单位字段、1,017 个有白名单的单位恰好都有、T-34 没有；后者是本类 290 个模块的 15 种类别标签图标（T-34 #34669 transport_armored.png）。还有单位卡图 `TextureForInterface`。
12. **没有空列表**：281 个列表全部 1–5 项；9 个是整字段缺失。要停用就学原版删字段（或设空数组，未测）。
13. **社区数字 ID 跨版本不可抄**：TK3600 速查表 18863/27329/27675/53756/53758 在本版 131544 分别指向 Unit_CAN_85_PPLI / 一个 TTransportable 描述符 / 一个 WeaponManager selector / TTurretTwoAxisDescriptor / TTypeUnitModuleDescriptor。本版正确：selector 21141/30472/30862 → 34680/43760/43379。
14. **社区速查表漏了 Company 侧**：变运输方还要 CompanyDescriptor 的 `TransporterCompany` 与 `Label.IsTransporter=True`（数据 287/287 家都有）；别只加 TTransporter。
15. **其它 transport 字段不是本类**：`TShowRoomNdfDeckPack.OptionalTransport`（28/160；21 在名单）、`OptionalSuperTransport`（2/160；LCM8/Yuqing，都不在名单）、`TUnitSpawnInfos.TransportDescriptor`（28/166；0 在名单）、`TLimitationPerUnit.Transporter`（1,063/3,881）、`MaxNbTransports` 32 / `MaxNbSuperTransports` 16、`TPoolElement.TransportTypePriority`（155/335）。不要拿它们当白名单。
16. **槽位不固定**：0 基 18 只有 1,169 单位；457 个单位是 17、1 个单位是 19。按 `Modules` 的 key 找，别硬编码下标。

## 12. 证据与复核（数据 + 社区）

- **计数/取值**：290 个实例（class_id 87）；5 个声明属性全实写。ControllerName 290/290 = `TransportableController`；Categories 271/19；Suppress 290/290=0.75；TransportedTexture 290/290、15 个目标；TransportList 281/290、1:31/2:25/3:100/4:74/5:51、932 条 → 189 目标。
- **入边全扫描**：126,019 对象、所有属性递归（List/Map/MapList）：只有 1,627 条，均来自 `TUniteAuSolDescriptor.Modules['Transportable']` 的直挂 ObjectReference；0 selector、0 其它类。1,627 个单位各 1 条、无重复；槽位 18:1,169 / 17:457 / 19:1；290/290 非孤儿。
- **覆盖**：1,627/2,204=73.8%；按 UnitMovingType 1:372、2:49、3:293、5:516、7:141、8:256；未覆盖 577=541(6)+32(9)+2(7)+2(8)。Factory 表见 §4.2。1,626/1,627 在 PlayableUnits；仅 `Unit_HEMTT_E3 #113400` 不在。
- **1,017 等价**：有非空白名单的单位集合 == `TextureTransportForInterface` 非空集合（1,017 == 1,017，集合完全相等）。281 个列表 → 213 个不同数组；123/281 按 id 升序。
- **TTransporter**：3 个实例（34680/43760/43379）→ 287 单位；3 个 selector（21141/30472/30862）→ 一一对应。932/932 条名单边目标都为 TTransporter 持有者且类别相交（920 inf→inf，12 barge→barge）；189 个目标中 135 个自身也有 Transportable；目标 Factory 8:135 / 11:52 / 12:2。
- **T-34**：Unit_T34_85M #19914 的 Modules[18].Transportable → #21209；#21209 四属性如上；182 owners / 21 国；不在任何名单内；没有 TTransporter。
- **上下文**：TTransporterCompany 2 实例 / 287 家；Label.IsTransporter 287 家（286 label 对象）；DeckSerializer MaxNbTransports 32 / MaxNbSuperTransports 16；TShowRoomNdfDeckPack 160 个（OptionalTransport 28、21 在名单；OptionalSuperTransport 2，均不在名单）；TUnitSpawnInfos.TransportDescriptor 28/166（0 在名单）；TLimitationPerUnit.Transporter 1,063/3,881（SuperTransporter 2，Yuqing）；TModernWarfareOrderableModuleDescriptor 24 个（CanLoadIntoTransport 9、CanUnloadFromTransport 6）。
- **RTTI/EXE**：`re_rtti.txt` L9122–9125 有 `TTransporterModule`、`TTransportableModule`、`TTransportableModuleDescriptor`、`TTransporterModuleDescriptor`；`data/orig/WarGame3.exe.orig`（30,103,040 B）ASCII 偏移 `0x15cc53c` 有 `TTransportableModuleDescriptor`/`TTransportableModule`，`0x15a5d70` `TransportableController`，`0x15cc55c` `SuppressDamageRatioIfTransporterKilled`，`0x15cc584` `TransportListAvailableForSpawn`，`0x15cc5a4` `TransportedTexture`。
- **社区**：ResidentMario/wargame-data README（字段释义见 §3.3/§3.4/§5.5）；WGRD Mod Toolkit `parameters/units.md` L103–112、`decks.md` L51；TK3600 速查表（步骤吻合、数字 ID 跨版本失效）；Google Docs 的 “Super transporter is just a naval barge…”（仅搜索摘要，fetch 超时）。
- **旧浅层复核**：`06-misc.md` L34–52 的 290/1,627/932/189/长度分布/15 texture/#21209 182/#20897 67/T-34 第 19 条/0.75 全部复算一致；两处纠正：① 旧称“乘员受击比例”→应为“压制上限比例”；② “372 步兵、1,255 非步兵”是**单位数**，描述符数是 271/19。

## 13. 实验规格（全部 not_run，由 lead 统一测试通道执行）

| ID | 状态 | 做什么 | 判据 / 预期 |
|---|---|---|---|
| TT-T1 | not_run | 克隆 Unit_T34_85M 与 #21209；给克隆件加 `TransportListAvailableForSpawn=[#20269 Unit_LCM_8]`，Categories=['barge']；另一组同样加 list 但 Categories=['infanterie']；对照原版。部署看是否出登陆艇选项、能否装载。 | +barge 组出现 LCM8 选项并可部署→白名单生效且类别相交；改成不匹配类别后消失→类别是门。 |
| TT-T2 | not_run | clone #21209，Categories 改 ['infanterie','barge']，不加 list；另 clone #21001（4 项步兵运输）把 Categories 改成 [] 或 ['barge']。 | 只加类别是否自动出 APC 选项（定“类别是否足以生成候选”）；清/换类别后 4 项是否还出现（定白名单是否独立于类别）。 |
| TT-T3 | not_run | clone #21001；把 list 目标分别换成 (a) #20269 LCM_8（有 TTransporter，类别不交）、(b) #19914 Unit_T34_85M（无 TTransporter，barge）。放进部署 UI/日志看结果。 | (a)(b) 是否被忽略/报错/仍显示；确认 932/932 边满足的两个条件是否为硬约束。 |
| TT-T4 | not_run | 地图里单独生成 Unit_T34_85M (#21209，['barge']，无 list) 与 Unit_LCM_8 #20269；开 T-34 到旁边试 Load；对照 #21018 步兵（无 list）与 #20123 VAB。 | 能被 barge 装载→Categories/barge 是运行期装载条件、白名单只管部署选项；不能→无 list 即完全不可运。这区分两种大读法。 |
| TT-T5 | not_run | clone #21209 加 list=[#20269]（或 [#20290]）保持 barge；clone Unit_T34_85M 给 `TextureTransportForInterface` 填运输卡面（如从 Unit_VAB 抄）；对照不填。进牌组编辑器看运输选择按钮/卡面。 | 有 list 且有 TextureTransportForInterface 才显示完整选项（1,017 集合相等提示）；记录空白/崩溃。 |
| TT-T6 | not_run | clone Unit_2eme_REP 的 #21001 三份：Suppress 0.0 / 0.75 / 1.0。上 VAB 被击毁且乘员存活（只击杀运输、不伤乘员）；读乘员压制条与 `MaxSuppressionDamages`。 | 新增压制≈ceiling×比例（ceiling 800→0/600/800）。若 0.0 仍有压制或作用于别的量，社区释义需修。 |
| TT-T7 | not_run | 克隆 VAB 的 TTransporter selector→描述符，Categories infanterie→['barge']，只让克隆 VAB 用；看原步兵是否不再能选它、T-34 是否能上（类别对称测试）。反向改 #43760 副本。 | 用跨类配对确认“来源与运输方类别相交才可装”是对称规则。 |
| TT-T8 | not_run | 按 rd_mod engineer：克隆步兵到新 Factory 14 并私有化 Transportable；A 同时克隆名单里的运输单位（unit+Company）到 Factory 14 并改指；B 只克隆主单位。 | A 应可获取运输、生成、卸载（SPECIAL_CATEGORY 已实测 WZ-551/Z-9A）；B 预期选项消失/生成失败。确认“同 Factory”约束。 |
| TT-T9 | not_run | 克隆 #21001，把 TransportedTexture 从 #34547(COMMAND) 改为 #34561(RECO) 或新 TUIResourceTexture；只改 Unit_2eme_REP 克隆。观察军械库/牌组/部署/战场；再改单位 `TextureTransportForInterface` 对照。 | 确认 15 种标签图到底显示在哪层、是否纯视觉。 |
| TT-T10 | not_run | 克隆一个 5 项步兵描述符，倒转 list 顺序；牌组编辑器看运输选项排序是否跟着变。并验证改 A 的克隆 list 不影响共享原件的 B。 | UI 顺序是否跟数组；clone 隔离是否成立。 |

## 14. 不确定项（open questions）

1. **类别匹配的执行细节**：932/932 边都类别相交，但引擎是“任意交集即可”“还查 IsTransporter 标签 / TransporterCompany”“部署时只查名单、装载时才查类别”还是别的，未被代码或实机验证（TT-T1/T2/T7）。
2. **`barge` 在运行期做什么**：290/290 都含 barge（甚至步兵），但只有 12 个 barge-only 描述符（655 单位）白名单指 LCM8/Yuqing；T-34 等 600 单位无白名单。是“T-34 能在战斗中被登陆艇装载但不能以运输卡部署”，还是“无 list 就完全不能装”，未知（TT-T4）。
3. **9 个无白名单是设计还是遗留**：2 个步兵（#21018 3 单位、#21506 7 单位）+ 7 个 barge-only（含 T-34）。为什么这些单位没有部署运输选项，字段/文档无解释。
4. **`SuppressDamageRatioIfTransporterKilled` 精确公式**：社区说占压制上限的百分比；是否取整、是否叠老兵压制乘数/压制效果、是否仅在“击毁载具”时触发（强制卸载/落水呢）、是否对同载具所有乘员等同，未测（TT-T6）。
5. **为何 290/290 都 0.75**：没有第二取值，像统一默认；是专门为“载具被毁乘员受压制”机制写的全局值，还是复制模板遗留，无 NDF 线索。
6. **`TextureTransportForInterface` 恰好 = 1,017 个有白名单单位**：是 UI 运输卡面/卡背，还是导出器按名单存在性补的字段？机制未验证（TT-T5/T9）。
7. **`TransportedTexture` 的具体显示位置**：15 个文件名与兵种角色对应（REGINF/RECO/LAAD/ELIINF/COMMAND/SUPPORT/ATGM/FLAME/howitzer/flak/APC/armored/supply/CMD，HEMTT 用通用 Transport.png），但在军械库兵卡、牌组选择框、部署列表还是战场标签显示、有无 tooltip 未知（TT-T9）。
8. **4 个无 Transportable 的移动类型 7/8 单位**（Barge_OTAN/PACT、ProtoBatal_OTAN/PACT）：为什么没本模块，ProtoBatal 是什么实体，它们是否能被别的载具装载？未解。
9. **白名单顺序语义**：123/281 按 id 升序（其余无序），281 个列表 → 213 个不同数组；UI 是否按数组顺序、首项是否默认选中未知（TT-T10）。
10. **白名单 vs 其它运输入口**：`TUnitSpawnInfos.TransportDescriptor` 的 28 个里 0 个在白名单内；`TShowRoomNdfDeckPack.OptionalTransport` 的 28 个里 21 个在白名单、7 个不在；2 个 OptionalSuperTransport 都不在名单。战役/预制牌组可能有另一条直派路径或旧数据，未知。
11. **`MaxNbTransports` 32 / `MaxNbSuperTransports` 16、`TPoolElement.TransportTypePriority`（155/335）如何与本类 whitelist 交互**；“super transporter”是否专指 LCM8/Yuqing（OptionalSuperTransport 正是它俩），未证。
12. **运行期 `TTransportableModule` 的字段布局/行为**：RTTI 只有类名（无 offset 实测）。本档未做运行时只读内存探针、未反汇编此模块；要钉死 suppression 公式需 TT-T6 或 native 探针。
13. **是否有别版 `AllowedTransporters`**：本版 131544 的 290 个实例、375 类、1,996 属性名、30,362 个 strings 里都没有。不能排除别的构建有，但本版无。

## 15. 来源

**仓库内**
- `docs/modules/DEEP_PLAN.md` §2 L27–53（深度档案字段规格）
- `data/reports/schema_reference.json` → `TTransportableModuleDescriptor`（objects=290、5 props、fill）
- `docs/modules/06-misc.md` L34–52（旧浅层类节；已复核 + 2 处措辞纠正）
- `docs/modules/00-overview.md` L43（T-34 第 19 条 TransportableController → 06）
- `docs/UNIT_AUTHORING_GUIDE.md` L226（模块 19 直挂）、L248（1627/2204）、L547（直挂清单）
- `docs/NDF_DATA_GRAMMAR.md` §4.8 L446–470（运输/登陆系统；类别只有两个值）、L441（Factory 12 含登陆舰可呼叫陆战单位）
- `docs/UNIT_SCHEMA.md` L214–222（本类 290 实例 / 5 属性）
- `docs/modules/deep/TModuleSelector.md` L28、L146–148、L174（直挂 vs selector；T-34 第 19 槽；直挂 1,627）
- `docs/modules/deep/TUIResourceTexture.md` L20、L113、L127、L195、L206、L266（#34669 transport_armored.png；290→15 目标；与 TextureTransportForInterface 的区别）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md` L103–112（Transport and supply-related effects）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md` L51（MaxNbTransports / MaxNbSuperTransports）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L97、L103、L234、L243（Transportable 1,627 / Transporter 287 / 类别对应）
- `archive/research/rd_mod-src/development/docs/SPECIAL_CATEGORY.md` L9–11、L62–64、L68（猎人 Transportable 私有副本 + 5 运输引用，实机成功）
- `archive/research/rd_mod-src/development/tools/runtime/special_category/build.py` L81–114；`.../special_category/test_recipe.py` L26–30；`.../engineer/build_data.py` L16–17、L46–48（克隆/改指/同 Factory）
- `archive/shelved/reverse_engineering/re_rtti.txt` L9122–9125（4 个 transport RTTI 类名）
- `data/orig/WarGame3.exe.orig` ASCII 0x15cc53c / 0x15a5d70 / 0x15cc55c / 0x15cc584 / 0x15cc5a4（类名与字段名）

**社区（网络）**
- <https://github.com/ResidentMario/wargame-data>（README 数据字典：`SuppressDamageRatioIfTransporterKilled` / `SuppressionCeiling` / `Transporters` / `IsTransporter`；经 api.github.com 读取 README 原文）
- <https://raw.githubusercontent.com/wiki/TK3600/Wargame-Red-Dragon-modding-wiki/TK3600's-cheat-sheets.md>（change unit to transport 步骤；其 ID 属别的构建）
- <https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM>（Modding guide wargame red dragon；仅搜索摘要——TLimitationPerUnit.Transporter / Super transporters 是登陆艇；fetch 超时未读全文）

**复核命令**
- `python core\ndf_explore.py object Unit_T34_85M --depth 1`
- `python core\ndf_explore.py class-objs TTransportableModuleDescriptor --limit 300`
- `python core\ndf_explore.py refs Unit_T34_85M`
- 自写只读脚本：`core/ndf.py` 载入 126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN，递归扫全部属性做入边；与 `schema_reference.json`、`UNIT_SCHEMA.md`、旧 `06-misc.md` 对账。
