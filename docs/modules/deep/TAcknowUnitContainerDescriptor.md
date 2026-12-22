# TAcknowUnitContainerDescriptor — 单位语音应答容器描述符

> **状态**：`needs_test` · **置信度**：`确定`（结构 / 全量数据复算；运行期语义未测）
> **档案**：[TAcknowUnitContainerDescriptor.json](../../../data/modules/deep/TAcknowUnitContainerDescriptor.json) · 2026-12-22 · `deep-ackunitcontainer`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类 / 1,996 属性声明 / 30,258 top-level）只读全量复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。本轮未启动游戏，`tests` 全部 `not_run`。

## 0. 一句话

**TAcknowUnitContainerDescriptor 是整张单位语音应答表的全局容器**：全库仅 **1 个实例 #927**，仅 **1 个声明属性 `Content`**（`List`，**6,580 个 ObjectReference**，全部指向 TAcknowUnitDescriptor #928–#7507）。它经 `TAcknowManagerDescriptor #926.AcknowUnitContainer` 挂在 `TWorldInterface #115030` 的全局声音链下，是单位语音查表的唯一表级入口；要给语音表增删行，改的就是 `#927.Content`。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **1**（#927；class_id 34；top=true；OBJE 偏移 63,425；105,300 B） |
| 声明属性 | **1**：`Content`（prop id 180） |
| 填充 | Content **1/1**（fill 1.0） |
| 列表 | `List[6580]`：全部 ObjectReference → TAcknowUnitDescriptor（class 35），id #928–#7507，连续/去重/严格升序 |
| 入边 | **1**：`TAcknowManagerDescriptor #926.AcknowUnitContainer`（prop 179） |
| 出边 | **6,580** → 6,580 个 TAcknowUnitDescriptor（每个行对象仅此 1 条入边） |
| 入口链 | TWorldInterface #115030 → #18514 → #926 → **#927** → Content[6580] → #928–#7507 |
| 兄弟容器 | TAcknowHQIntelContainerDescriptor #206.Content[239] → #207–#445（HQ/情报语音，不是本表） |
| 影响面 | 2,204 个 TUniteAuSolDescriptor 共用这一张表；2,035 个单位的 (国,型) 对在表中有行（295/400 对） |
| T-34 样本 | RDA × 22 → `Content[900..916]` = #1828–#1844（17 行） |

## 1. 它做什么

### 1.1 在语音系统里的位置

```text
TWorldInterface #115030                                      top=true，入度 0（根）
  .SoundAndMusicSwitchDescriptor → TSoundAndMusicSwitchDescriptor #18514   top=true，入度 1
      .AcknowManagerDescriptor → TAcknowManagerDescriptor #926             top=true，入度 1
          ├─ .AcknowHqIntelContainer → TAcknowHQIntelContainerDescriptor #206   top=true
          │      .Content[239] → TAcknowHQIntelDescriptor #207–#445   ← 另一张表（HQ/情报）
          └─ .AcknowUnitContainer → TAcknowUnitContainerDescriptor #927   top=true   ← 本类
                 .Content[6580] → TAcknowUnitDescriptor #928–#7507         ← 单位语音行
                     .FXName → TSoundDescriptor → TSoundStream → .ogg（包内 .ess）
```

- **它不是一行语音，而是“表根”**：容器自己不定义任何语音、规则或权重，只把 6,580 个 `TAcknowUnitDescriptor` 行装进一个有序列表 `Content`。行对象的 `FXName → TSoundDescriptor → TSoundStream` 音频链属于行，不属于容器（详见 [TAcknowUnitDescriptor.md](TAcknowUnitDescriptor.md)）。
- **它只有 1 个实例**（#927，class_id 34），只有 1 个属性 `Content`（prop id 180）。没有控制器名、没有 `ClassNameForDebug` / `_ShortDatabaseName`、没有权重/音量/冷却/语言设置。它列在 TOPO 里（`top=true`）。
- **唯一入口在全局声音链**：`TWorldInterface #115030.SoundAndMusicSwitchDescriptor → TSoundAndMusicSwitchDescriptor #18514.AcknowManagerDescriptor → TAcknowManagerDescriptor #926.AcknowUnitContainer → #927`。一个单位（如 T-34 #19914）没有任何指向 #927 的引用边；单位只按自己的 `MotherCountry` + `AcknowUnitType` 去表里找行。**运行期推断**：引擎从 #927 拿到整表，再按行上的 `MotherCountry × TypeSpecific × Action × Version` 匹配；#927 本身不参与匹配（尚未进游戏实测）。
- `#926` 同时有两个容器字段：`AcknowUnitContainer → #927`（本类，6,580 行单位语音）与 `AcknowHqIntelContainer → #206`（TAcknowHQIntelContainerDescriptor，239 行 HQ/情报语音）。二者只在 #926 汇合，**没有相互引用**。
- `TWorldInterface #115030.AcknowHQ` 是一个 **UI Map**（`Scene_2D_TopInterface → TRAN CalqueArray_TopUI`），不是这张表。旧资料里“AcknowHQ”容易和 #206 混淆；记住 #206 的 `Content` 才是 HQ/情报表。

### 1.2 数字速查

- 全库 126,019 对象 / 375 类；`TAcknowUnitContainerDescriptor` 只有 **1** 个实例（#927）。
- 唯一属性 `Content` 长 **6,580**，元素 id 恰为 **#928–#7507**（连续、0 重、0 缺、0 空引用）；这 6,580 个对象正好是全部 `TAcknowUnitDescriptor`（class 35）——**双向一一对应**。
- 列表按国家分成 **21 个连续块**（US 0–299 … ITA 6267–6579），见 §2.3。
- `#927` 入度 **1**（来自 #926.AcknowUnitContainer）；出度 **6,580**；没有其它入边。
- 全库只有 **2 个属性声明叫 `Content`**：本类（pid 180）与 HQ 容器 TAcknowHQIntelContainerDescriptor（pid 163，239 项）。其余带 Container 的类（TGameplayArmeArmureContainer、TFloatArmeArmureContainer、TVisibilityRangeContainer）用的是 `Values` / `ItemList`。
- 影响面：2,204 个 `TUniteAuSolDescriptor` 共用本容器；2,035 个单位的 (MotherCountry, AcknowUnitType) 对在表内有行，169 个没有；表内 400 个 (国,型) 对中 295 个被单位用到，105 个（1,730 行）无单位使用。

### 1.3 近名对象速查（别混）

| 对象 | 实例 | 是什么 | 关键字段 / 指向 |
|---|---:|---|---|
| **TAcknowUnitContainerDescriptor #927** | 1 | **本类：单位语音应答容器** | `.Content[6580]` → TAcknowUnitDescriptor #928–#7507 |
| TAcknowHQIntelContainerDescriptor #206 | 1 | 兄弟：HQ / 情报语音容器 | `.Content[239]` → TAcknowHQIntelDescriptor #207–#445 |
| TAcknowManagerDescriptor #926 | 1 | ack 管理器 | `AcknowUnitContainer→#927`；`AcknowHqIntelContainer→#206` |
| TSoundAndMusicSwitchDescriptor #18514 | 1 | 声音/音乐开关 | `AcknowManagerDescriptor→#926`；`SoundServiceVolumesDescriptor=TRAN[39]`；`TriggMusicDynamicEventEnabled=True`；`TriggMusicDynamicEventDelay=10.0` |
| TWorldInterface #115030 | 1 | 根对象 | `SoundAndMusicSwitchDescriptor→#18514`；`PlayEventMessageSounds=True`；`AcknowHQ` 是 UI Map（不是表） |
| TAcknowSoundReferenceContainer、TUnitAcknowSoundReference | 0 | 只在 RTTI 里出现 | NDF 无这类/对象，别找、别补 |

> 全库 1,996 条属性声明里，“Content” 这个名字只出现在两个 ack 容器类上（pid 163 与 180）——它既是这两个类的字段名，也是它们唯一的字段。

## 2. 唯一声明属性：Content

### 2.1 属性卡

| 属性 (prop id) | 声明类 | 类型 | 填充 | 含义 / 典型值 / 改法 |
|---|---|---|---:|---|
| `Content` (180) | TAcknowUnitContainerDescriptor (class 34) | `List` | 1/1 | **整张单位语音应答表的行引用列表**：6,580 个 `ObjectReference`，全部指向 TAcknowUnitDescriptor（class_id 35）。有序、无重复；它不存触发规则/权重/音量/音频路径——规则在引擎、字段在行上。**改法**：增行 = 把新的 TAcknowUnitDescriptor 的 ObjectReference（新 id, class 35）append 进来；删行 = 从列表移除该元素（对象会留下变孤儿）；重排/重复/清空未测。 |

- schema_reference 的原始记录：`objects: 1`；`prop: Content`, `type: List`, `used: 1`, `total: 1`, `fill: 1.0`, `samples: ["List[6580]"]`, `meaning: "内容"`（`meaning_source: auto-exact`，无 unknown token）。这里的“内容”只是直译，真实语义是 **6,580 条单位语音行 / 整表**。
- 属性声明里它属于 class 34；`PROP` 中邻近的 id：178 `AcknowHqIntelContainer`、179 `AcknowUnitContainer`、**180 `Content`**、181 `FXName`、182 `Version`。
- 容器**没有其它字段**：没有默认值、没有 `_ShortDatabaseName` / `ClassNameForDebug`、没有 `ControllerName`。它不可被“名字”搜索到，只能按类、id 或链找。

### 2.2 列表元素（全量复算）

- `len(Content) = 6,580`；全部是 `ObjectReference`（`Value.type = T_OBJECTREF`）。
- 目标类：**6,580/6,580 都是 `TAcknowUnitDescriptor`（class_id 35）**；没有空引用、没有错类。
- id：`928, 929, …, 7507`；**连续、无重复、严格升序**；`Content[i].id = 928 + i`（原版 i = 0..6579，0 例外）。
- 这 6,580 个 id 正好覆盖全库所有 `TAcknowUnitDescriptor` 对象（class 35 总数 6,580，范围外 0 个）；反向，每个 `TAcknowUnitDescriptor` 的入度都恰好为 1，路径都是 `#927.Content[i]`。
- 全库 `TAcknowUnitDescriptor` 全部 `top=false`；本容器 `top=true`。

**字节布局**（`core/ndf.py` 解析 + 原始字节复核）：

```text
#927  doc offset 63,425 (0xF7C1)
  class_id            34            (0x22)
  prop_id              180          (0xB4)
  value type           T_LIST       (0x11)
  count                6,580        (0x19B4)
  element 0:           0x09 T_REFERENCE, 0xBBBBBBBB T_OBJECTREF, oid=0x3A0(928), class_id=0x23(35)
  ...                  每项 16 B，共 6,580 项 = 105,280 B
  0xABABABAB           END
```

- 对象总长 = 4(class) + 4(prop) + 4(type) + 4(count) + 6,580×16 + 4(END) = **105,300 B**；下一个对象 #928 就在 168,725（= 63,425 + 105,300）。
- 每项 16 B 而不是 12 B：元素外面还有一层 `0x09 T_REFERENCE` 包裹，里面才是 `0xBBBBBBBB T_OBJECTREF` + 4 B 对象 id + 4 B 类 id。**自己写 List 扩容/重编码时必须按 16 B 写**（不能只按 12 B）。
- 该 List 是 **#927 对象记录里的内联值**，不是独立对象、没有对象 id，不能单独被引用；改它等于重写 #927 的记录。

### 2.3 Content 的 21 个国家块

原版 Content 严格按 id 升序，且按国家连续分块（0 缺、无交叉）：

| 国家 | Content 下标 | 行数 |
|---|---:|---:|
| US | 0–299 | 300 |
| UK | 300–599 | 300 |
| FR | 600–899 | 300 |
| RDA | **900–1199** | 300 |
| URSS | 1200–1502 | 303 |
| POL | 1503–1802 | 300 |
| TCH | 1803–2102 | 300 |
| DAN | 2103–2395 | 293 |
| SWE | 2396–2688 | 293 |
| NOR | 2689–2981 | 293 |
| NK | 2982–3276 | 295 |
| ROK | 3277–3571 | 295 |
| CHI | 3572–3854 | 283 |
| JAP | 3855–4150 | 296 |
| ANZ | 4151–4450 | 300 |
| HOL | 4451–4805 | 355 |
| ISR | 4806–5168 | 363 |
| FIN | 5169–5495 | 327 |
| YUG | 5496–5852 | 357 |
| SA | 5853–6266 | 414 |
| ITA | 6267–6579 | 313 |
| **合计** | 0–6579 | **6,580** |

- 块内大体按 `TypeSpecific` 升序、动作 22→1→5→23、`Version` 升序，但**不严格**：400 个 (国,型) 对中有 **5 对**动作顺序不是这个标准序。别假设 `Content` 排序有语义，见 §7 第 8 条。
- 对照：全库所有“元素全是 ObjectReference 的 List”共 30,144 个，只有 23,194 个（76.9%）严格升序、20,340 个（67.5%）连续；两个 ack 容器的 Content 都属于严格升序连续的。升序很可能只是导出顺序（原版 id 递增），**不是**已验证的运行期要求。

## 3. 唯一实例 #927

### 3.1 实例卡

| 项目 | 值 |
|---|---|
| 类 / class_id | TAcknowUnitContainerDescriptor / **34**（CLASS 列表索引 34） |
| 实例数 / id | **1 / #927** |
| top-level | **true**（在 TOPO 里） |
| 属性 | 1 个：`Content`（prop 180，List[6580]） |
| 名称字段 | 无 `_ShortDatabaseName`、无 `ClassNameForDebug` |
| OBJE 偏移 / 大小 | 63,425（0xF7C1）/ **105,300 B**（到 #928 的 168,725） |
| 入边 / 出边 | **1**（#926.AcknowUnitContainer）/ **6,580**（Content 元素） |

- 全库同类实例只有它 1 个：`instances=1`，与 `schema_reference.objects=1`、`UNIT_SCHEMA.md` L505 一致。
- `#927` 是 top-level，却没有名字可搜：用 `ndf.classes.index("TAcknowUnitContainerDescriptor")` 找 class 34，或直接 `objects[927]`，或从 #926 的 `AcknowUnitContainer` 走。**不要依赖 id 稳定**（特别是改过 NDF 后）。
- class 34 在 CLAS 中夹在 `TAcknowManagerDescriptor`（33）与 `TAcknowUnitDescriptor`（35）之间；class 29 = `TAcknowHQIntelContainerDescriptor`，30 = `TAcknowHQIntelDescriptor`，31 = `TSoundDescriptor`，32 = `TSoundStream`。

### 3.2 入口链上各对象（实测值）

| 对象 id | 类 | top | 入度 / 出度 | 关键属性（值） |
|---:|---|---:|---:|---|
| #115030 | TWorldInterface | true | 0 / 13 | `SoundAndMusicSwitchDescriptor → #18514`；`PlayEventMessageSounds=True`；`AcknowHQ`=UI Map |
| #18514 | TSoundAndMusicSwitchDescriptor | true | 1 / 1 | `AcknowManagerDescriptor → #926`；`SoundServiceVolumesDescriptor=TRAN[39]`；`TriggMusicDynamicEventEnabled=True`；`TriggMusicDynamicEventDelay=10.0` |
| #926 | TAcknowManagerDescriptor | true | 1 / 2 | `AcknowHqIntelContainer → #206`；`AcknowUnitContainer → #927` |
| **#927** | **TAcknowUnitContainerDescriptor** | **true** | **1 / 6580** | `Content → #928–#7507` |
| #206 | TAcknowHQIntelContainerDescriptor | true | 1 / 239 | `Content → #207–#445`（HQ/情报行） |

- 链上 4 个对象（#115030、#18514、#926、#927）全部 `top=true`；#115030 在 NDF 中没有任何入边（顶层根）。
- #926 的唯一入边是 `#18514.AcknowManagerDescriptor`；#18514 的唯一入边是 `#115030.SoundAndMusicSwitchDescriptor`。
- **没有从任何单位指向 #927 的边**：T-34 的 `Modules` 里也没有能到它的路径。也就是说，从 `/unit` 的单位页顺着引用走不到 #927；必须从世界/声音链，或按类名搜索。

## 4. 引用关系

### 4.1 出边：Content → 6,580 个 TAcknowUnitDescriptor

- **6,580/6,580 元素**都指向 `TAcknowUnitDescriptor`（class 35），目标是 **#928–#7507**；无其它目标类。
- 与全库 class 35 对象集合 **双射**：0 缺、0 重、0 个范围外对象。
- 每个 `TAcknowUnitDescriptor` 入度 **1**，而且 6,580 条入边**全部**来自 `#927.Content[i]`（没有别的类/字段引用任意一行）。这是行档案“每行唯一入边 Content[i]”的同一口径。
- 下游（不是本类直接引用）：这些行每条有 `FXName → TSoundDescriptor`；6,580 行 → 5,464 个不同 SD → 5,464 个 TSoundStream → 5,464 个 .ogg。SD/stream 共享（788 个 SD 被 2–6 行用）是**行层**的事，改容器列表本身不会改变它。

### 4.2 入边：唯一来自 TAcknowManagerDescriptor #926.AcknowUnitContainer

- 递归扫描全库后，`#927` 的入边**恰好 1 条**：`#926` 的属性 `AcknowUnitContainer`（prop id 179；type ObjectReference → class 34）。
- 没有其它类/字段引用 #927；也没有第二个 TAcknowUnitContainerDescriptor 实例。
- 因此：**要接管整张表**，改 `#926.AcknowUnitContainer`；**要改表内容**，改 `#927.Content`。克隆 #927 却不重指 #926，按结构是“不可达对象”；重指 #926 则所有单位一起换表（AUC-T6）。

### 4.3 全库扫描口径与结果

- 递归遍历每个对象的每个属性值（`T_LIST` / `T_MAPLIST` / `T_MAP` 的键与值 / `T_OBJECTREF`）共 **385,812** 条 ObjectReference：**421** 条是 `(0xFFFFFFFF, 0xFFFFFFFF)` 空哨兵（ResourceAnimationsList 376、Happenings 43、Damage 1、DeadUnit 1），其余全部可解析，**0** 条类号与目标对象类不符。
- `#927`：入度 **1**、出度 **6,580**。6580 个 `TAcknowUnitDescriptor` 的入度全 = 1、来源路径全是 `Content[i]`。
- `#926`：入度 1（#18514）、出度 2（#206、#927）；`#18514`：入度 1（#115030）、出度 1（#926）；`#115030`：入度 0、出度 13。
- **附带发现（不影响本类）**：TAcknowUnitDescriptor 深档说 `TWargameEventInfoManagerDescriptor #114252` 在 NDF 中无可见入边；本轮全量扫描到 `#114244（TModularUnitDescriptor，top=true，_ShortDatabaseName="WargameTeamUnitDescriptor"）.Modules[5].val → #114252`。它仍不被 #927 或 6,580 行引用，也不改变本类任何结论；建议 lead 顺便订正行档案的这句。

### 4.4 T-34 样本：从容器下标到音频文件

`Unit_T34_85M #19914` 是 `TUniteAuSolDescriptor`：`MotherCountry="RDA"`、`AcknowUnitType=22`、`TypeForAcknow=108`、`Nationalite=1`。
它不引用 #927，但在 `Content` 里按 `MotherCountry="RDA"` + `TypeSpecific=22` 过滤得到 **#1828–#1844**（严格等于 `Content[900..916]`，17 行）：

| 动作 | 行 id（Content 下标） | Version | 行数 |
|---|---|---|---:|
| Select (22) | #1828–#1833（900–905） | 1–6 | 6 |
| Move (1) | #1834–#1838（906–910） | 1–5 | 5 |
| Attack (5) | #1839–#1843（911–915） | 1–5 | 5 |
| Event/Damage (23) | #1844（916） | 1 | 1 |

音频链样本：

```text
#927 Content[0] = #928   (US, TypeSpecific 22, Action 22, Version 1)
    FXName → TSoundDescriptor #7508  Settings_Identifier="GENERATED_ACKNOW_UNIT"
             TheSoundStream → TSoundStream #12972  FileName="GameData:/Assets/Sons/Generated/Acknows/TankSelect1_US.ogg"

#927 Content[900] = #1828 (RDA, 22, Action 22, Version 1)
    FXName → SD #8264 → stream #13728 → TankSelect1_RDA.ogg
#927 Content[916] = #1844 (RDA, 22, Action 23, Version 1)
    FXName → SD #8280 → stream #13744 → TankEvent1_RDA.ogg

#927 Content[6579] = #7507 (ITA, 15, Action 5, Version 5)
    FXName → SD #12971 → stream #18435 → ITA_AirSup_Attack_sto_acquisendo_il_bersaglio.ogg
```

- 整组 17 行的 FXName → SD 是 #8264–#8280，stream 是 #13728–#13744；`TankSelect1–6_RDA.ogg`、`TankMove1–5_RDA.ogg`、`TankAttack1–5_RDA.ogg`、`TankEvent1_RDA.ogg`。这些行被**所有 RDA 坦克**共用（不是 T-34 独有），改行/改 SD 会波及同组。
- `.ogg` 是逻辑名；包内实际是 `allplatforms/sound/assets/sons/generated/acknows/<basename>.ess`（见行档案 / NDF_DATA_GRAMMAR §3.1）。本容器不直接引用任何音频文件。

## 5. 共享与影响面

### 5.1 一个全局容器，所有单位共用

- 全库 **2,204** 个 `TUniteAuSolDescriptor`；它们**没有** per-unit 的容器引用，2,204 个都查同一个 `#927`。
- 用单位的 `(MotherCountry, AcknowUnitType)` 与 Content 行的 `(MotherCountry, TypeSpecific)` 对照：
  - **2,035 / 2,204（92.3%）** 个单位的对在表内有行（可达）；
  - **169** 个单位没有对应行（27 个对）：**RFA 88 + CAN 71 = 159**（整国没有行），**ISR AcknowUnitType=33 ×9**，**ANZ AcknowUnitType=17 ×1**；
  - 表内 **400** 个 (国,型) 对；单位使用了 **322** 对（295 对在表内 + 27 对缺行）；表内 **295** 对被单位用到、**105** 对无单位使用；
  - 4,850 行属于“被单位用到的对”，1,730 行属于“无单位使用的对”；
  - 同对最多 **45** 个单位：US×27=45、URSS×22=38、URSS×27=36、URSS×29=30、US×24=25、US×22=21。原版行与 SD 的共享比这更细（见行档案 §3.3）。
- “共享”在本类这里的含义：**容器本身不被多个 owner 共享（只有 #926 一个 owner）**；但它是全局表单例，所有单位共享同一份 `Content`。给某个单位换声，最小办法是改单位的 `AcknowUnitType`，或克隆一组行并给一个独有的 `TypeSpecific`（原版 37/39 没有单位用到）。**没有 per-unit 的容器/子表覆盖**。

### 5.2 105 个无单位使用的 (国,型) 对（低风险实验区）

- 400 对里 **105 对 / 1,730 行**在 Content 中有行，但没有任何原版 `TUniteAuSolDescriptor` 的 `(MotherCountry, AcknowUnitType)` 命中。它们仍在 Content 里，不是“坏行”。
- 按类型粗分（按对计）：37 ×20、39 ×20、38 ×14、34 ×12、28 ×11、36 ×11、18 ×4、15/16/17 各 ×3、35 ×2、31 ×1、26 ×1。`37/38/39` 这些整组复制别组 SD 的“备用/舰艇复制组”多在此列。
- 这 1,730 行按动作：22(Select) 623、1(Move) 524、5(Attack) 487、23(Event/Damage) 96——可拿来做 append/删行/重排/重复引用的低风险试验（不影响 2,035 个原版单位）。
- 反过来说：**“表里有”不等于“有单位用”**。只改这 105 对里的行，不会改变任何原版单位的声音。

## 6. 怎么用 / 怎么改

1. **定位**：走 `TWorldInterface #115030 → #18514 → #926.AcknowUnitContainer → #927`，或按类筛（1 个实例），或算下标（US 0–299，…，ITA 6267–6579）。T-34 (RDA, 22) = `Content[900..916]` = #1828–#1844。**从单位页的直接引用走不到它**。
2. **只改一个单位的声音（最小）**：改该单位 `TUniteAuSolDescriptor.AcknowUnitType`（指向另一个已存在/新建的 TypeSpecific）；不要改 `Content` 里被同国同型单位共用的行。想给少数单位独立语音，需要它们有独有的 `TypeSpecific` 并补整组行；原版未用的 37/39 可占（先用前先把它们现有的复制行克隆成独立 SD/stream）。
3. **换/加一行**：克隆 `TAcknowUnitDescriptor`（换音再克隆 `FXName → TSoundDescriptor → TSoundStream` 并改 `FileName`）；把新行的 ObjectReference（新对象 id + class_id 35）**append 到 #927.Content**。新行必须挂进 Content 才入表：原版每行的唯一入边就是 Content。
4. **删行**：从 `Content` 去掉该元素即可（对应 TAcknowUnitDescriptor 会变成孤儿对象，仍在 OBJE 里；行只被 Content 引用）。删行/清空后的运行期表现见 AUC-T3，未测；先备份。
5. **改 NDF 的写法**：`Content` 是 #927 对象记录里的内联 List 值。要增删，必须按 16 B/项重写该值（`0x11` + u32 count + 每项 `0x09`+`0xBBBBBBBB`+u32 oid+u32 class 35），并重建 #927 的完整记录和 OBJE 段（以及 CHNK/topo 若新增对象）。**截至 2026-12-22，`core/ndf_build.py` 只有 `add_string` / `clone_object` / `rebuild`，没有 List 增删 helper**；`core/ndf_edit.py` 只能同尺寸标量补丁。先写工具并做静态往返（AUC-T8）。
6. **顺序**：原版 `Content` 是严格升序 id（国家连续块），最稳的做法是**追加到末尾**；不要假设引擎要求升序，也不要在意“`Content[i].id=928+i`”在改过之后还成立。插入/重排/倒序见 AUC-T2。
7. **改后检查**：
   - `len(Content)` = 新增后 `TAcknowUnitDescriptor` 对象总数（原版 6,580）；每项 class_id=35、无空引用/错类；
   - `#927` 是唯一实例、仍被 `#926.AcknowUnitContainer` 引用；`#926` 仍只被 `#18514` 引用；没有第二份容器；
   - 对象数 / CHNK / TOPO / 各段偏移自洽（重载验证）；
   - 最后才进游戏听声（AUC-T1..T7）。
8. **不要顺手改**：`#206`（HQ 容器）/ `TWorldInterface.AcknowHQ`（UI Map）/ `#114252`（event info manager，见 §7）/ `TAcknowUnitDescriptor` 行里的 Priority/Volume 等（那些是行字段，与容器无关）。

## 7. 坑

1. **全局单例、全单位共享**：#927 只有 1 个实例、1 条入边，Content 全库只有这一份；2,204 个单位查同一个容器。原版 2,035 个单位的对在表内有行；同一 (国,型) 对最多 **45** 个单位（US 27）。改任何行/共享 SD 都会波及整组；没有 per-unit 覆盖字段。
2. **三个近名别混**：`TWorldInterface.AcknowHQ` 是 UI Map（`Scene_2D_TopInterface → TRAN CalqueArray_TopUI`）；`TAcknowHQIntelContainerDescriptor #206` 是 239 行 HQ/情报语音容器（Content pid 163）；本类 `#927` 是 6,580 行单位语音容器（Content pid 180）。`#926` 同时指向 #206 和 #927。
3. **入口唯一**：#927 入边仅 `#926.AcknowUnitContainer`（prop 179）。没有单位直接引用；从 T-34 的模块/引用链走不到 #927。克隆 #927 不重指 #926 → 不可达；重指 #926 → 全表替换（未测）。
4. **只有 Content 一个字段**：没有规则/权重/音量/冷却/语言/名称字段。Priority、TimeBeforeLooping、Volume、Version 都在行 `TAcknowUnitDescriptor` 上，不在容器上；别在这里找“全局语音设置”。
5. **Content 是强类型 List**：6,580 个元素全部是 class_id=35 的 ObjectReference（0 空引用、0 错类、0 重复）。不要把 HQ 行（#207–#445，class 30）、TSoundDescriptor、容器自己写进去；原始写入时每项必须带 class_id=35。
6. **6,580 不是 schema 上限**：Content 是内联 List 值，增删要改 #927 记录长度、List count、OBJE 段；不能用同尺寸标量补丁。**截至 2026-12-22，`core/ndf_build.py` 没有 List 增删 helper**（只有 add_string / clone_object / rebuild）。
7. **`Content[i].id = 928+i` 只在原版成立**；复制/追加/删除后不要写死偏移，也不要用 Content 下标当长期主键。新对象 id 从当前对象总数 126,019 起，必须正确写进 ObjectReference 并同步 CHNK/TOPO。
8. **顺序是否重要未知**：原版严格按 id 升序（21 个国家连续块），但全库 30,144 个 ObjectReference List 只有 23,194 个（76.9%）严格升序；原版 5/400 个 (国,型) 对的动作顺序也不标准。升序更像导出顺序，**不是**已验证的运行期要求；先用 append，别依赖顺序。
9. **“删除”不等于删对象**：从 Content 去掉一行后，行对象、SD、stream 仍是库中对象（孤儿）；原版每行只有 Content 这一个入边。清空 Content / 删整组 / 重排后的回退、静音、崩溃未知（AUC-T3）；先备份。
10. **重复引用没有先例**：原版 6,580 槽 0 重复。把同一行引用两次，运行期是去重、加权、报错还是不变未知（AUC-T4）；不要拿重复引用当权重。
11. **“表里有”不等于“有单位用”**：400 个 (国,型) 对中 **105 对 / 1,730 行**没有任何原版 TUniteAuSolDescriptor 使用；它们仍在 Content 里。反过来，2,204 个单位里 **169 个**的 (国,型) 对没有行（RFA 88 + CAN 71 整国；ISR 33 ×9；ANZ 17 ×1）。改/加行前先确认影响面；105 个未用对是低风险实验区。
12. **改行不等于引擎会触发**：行只是候选池，触发由引擎按动作/时机构造键去查（行档案 AUD 系列未测）；容器不创造动作键，也不显示权重/回退逻辑。
13. **RTTI 还有两个没数据的类**：`TAcknowSoundReferenceContainer`（re_rtti.txt L6677）与 `TUnitAcknowSoundReference`（L6398）在 NDF 里没有任何对象（`TAcknow*` 只有 5 个类：HQ 容器 / HQ 描述符 / Manager / Unit 容器 / Unit 描述符）。别去找或乱补。
14. **#114252 不是容器字段**：TWargameEventInfoManagerDescriptor #114252 的 `SoundAcknowUnitPriority=1`、`SoundAcknowUnitDuration=5` 与行常量同值，但 #927 没有任何边指向它；它是 `TModularUnitDescriptor #114244.Modules[5].val` 的模块（见 AUD-T11）。不要把它当作 Content 的全局默认/替代。
15. **旧资料别沿用**：`docs/modules/00-overview.md`、`03-visual.md` 无 Acknow* 命中；`archive/shelved/projects/editor/zh_labels.json` L1455 把本类误标“单位描述符”；bigmek `component_audit.json` 里 Content 是 documented=false、samples `['None']`；WGRD Mod Toolkit 文档 grep `Acknow` 0 命中。

## 8. 证据（复核口径）

- **文件/规模**：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；`core/ndf.py`：126,019 对象 / 375 类 / 1,996 属性声明 / 30,258 top-level。
- **类/实例**：class 34 只有 1 个对象 #927；`top=true`；`offset=63,425`；到 #928 的 `offset=168,725` → 105,300 B；1 个属性（pid 180 `Content`）；无 `_ShortDatabaseName`/`ClassNameForDebug`。`schema_reference` 的 `objects=1`、`used/total=1`、`fill=1.0`、`samples=["List[6580]"]` 全部与数据一致。
- **Content 全量**：len 6,580；元素 id = #928..#7507 连续、唯一、严格升序（`Content[i].id=928+i`，0 例外）；全为 class 35 的 ObjectReference（0 空、0 错类）；与全库 6,580 个 TAcknowUnitDescriptor 双射（范围外 0）；每个 class 35 对象入度=1 且来源均为 `Content[i]`。字节复核：`34 / 180 / 0x11 / 0x19B4` + 6,580×16 B + `0xABABABAB` = 105,300 B。
- **引用扫描**：全库递归（List / MapList / Map / ObjectReference 的键和值）385,812 条引用；421 条空哨兵（全为 `0xFFFFFFFF,0xFFFFFFFF`；ResourceAnimationsList 376、Happenings 43、Damage 1、DeadUnit 1）；0 条类号不符。`#927` 入度=1（#926.AcknowUnitContainer），出度=6,580。`#926` ← #18514 ← #115030；`#115030` 入度 0。
- **兄弟/近名**：`#206` Content 239 项 → #207–#445；全库仅两个类声明 `Content`（pid 163 与 180）；5 个 *Container* 类里另 3 个是 Values/ItemList；top 容器 4 个（#206/#927/#112746/#113377）；`TAcknowSoundReferenceContainer`/`TUnitAcknowSoundReference` 只在 RTTI，NDF 无对象。
- **分块**：21 个国家连续块（US 0–299 … ITA 6267–6579）；合计 6,580。行集全量 400 个 (国,型) 对；行数分布 17:316 对、14:30、16:26、12:15、15:9、18:2、10:1、11:1。
- **影响面**：2,204 个单位；`(MotherCountry, AcknowUnitType)` 对照：2,035 可达、169 无行（RFA 88 + CAN 71 整国；ISR 33 ×9；ANZ 17 ×1）；单位用到 322 对（295 在表内 + 27 缺行）；表内 295 对在用 / 105 对未用；4,850 行在用对 / 1,730 行未用对；同对最多 45 个单位（US 27），其后 URSS 22=38、URSS 27=36、URSS 29=30。
- **顺序惯例**：全库 30,144 个“全 ObjectReference 的 List”中 23,194（76.9%）严格升序、20,340（67.5%）连续；#206/#927 均严格升序连续；400 对里 5 对的动作顺序不是 22→1→5→23。
- **T-34 样本**：#19914（RDA, 22）→ Content[900..916]=#1828–#1844（Select 6、Move 5、Attack 5、Event 1）；#1828→SD #8264→stream #13728→TankSelect1_RDA.ogg；#1844→SD #8280→stream #13744→TankEvent1_RDA.ogg；Content[0]→#928→SD #7508→stream #12972→TankSelect1_US.ogg；Content[6579]→#7507→SD #12971→stream #18435→ITA_AirSup_Attack_sto_acquisendo_il_bersaglio.ogg。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L6676 `TAcknowUnitContainerDescriptor`；L6672 `TAcknowDescriptor` 基类族；L6633–6636 `TPropertyTraits<refptr<TAcknowUnitContainerDescriptor>>` 等 4 条；L6658–6663 `TPropertyTraits<evector<refptr<TAcknowUnitDescriptor>>>` / `TTypedPropertyTraitsList<refptr<TAcknowUnitDescriptor>>`；L6695 `TPropertyFastAndDumbReadWriteField<refptr<TAcknowUnitContainerDescriptor>>`；L6707 `TPropertyFastAndDumbReadWriteField<evector<refptr<TAcknowUnitDescriptor>>>`。→ 证明 Content 的 C++ 类型是 `evector<refptr<TAcknowUnitDescriptor>>`。
- **旧资料**：bigmek `class_schema_all.json`（objects 1 / property_count 1 / Content List occurrences 1，无语义）；`component_audit.json` L5365–5380 / L12126–12160（Content documented=false，samples ['None']，zh_class 误标“单位描述符”）；`zh_labels.json` L1455–1456。rd_mod `DATA_MODEL.md` 只有 `TAcknowUnitDescriptor` 6,580 与单位 `AcknowUnitType` 字段，无容器条目。
- **社区**：WGRD Mod Toolkit 全部 md 与代码 grep `Acknow` **0 命中**（`parameters/*.md` 只有 decks/effects/interface/missiles/mounts-loadouts/movement-sensors/text-settings/units/values-and-ownership/visuals/weapons；只有 `tutorials/weapons/weapon-editor.md` L28–55 讲武器 firing sound，不是单位 ack）。web_search 没有本类专属文档。
- **只读**：本轮未启动游戏、未改 NDF；`tests` 全部 `not_run`。

## 9. 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案字段标准）、§3（子 Agent 只读范围）。
- [schema_reference.json](../../../data/reports/schema_reference.json) → `TAcknowUnitContainerDescriptor`（objects 1；Content List used/total 1、fill 1.0、samples `["List[6580]"]`）与 `TAcknowManagerDescriptor`。
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.1–1.3（L26–70：对象/值类型/List/ObjectReference 编码、严格 schema、无继承）、§3.1–3.2（L140–196：TSoundDescriptor→TSoundStream→.ogg→.ess）、§4.5（L340–370：AcknowUnitType / Action）。
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L503–505（三个 ack 容器的 1 实例 / 1 属性表）；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) L172。
- [TAcknowUnitDescriptor.json](../../../data/modules/deep/TAcknowUnitDescriptor.json) 与 [TAcknowUnitDescriptor.md](TAcknowUnitDescriptor.md)（batch11；入口链、行属性/分布/共享、T-34 样本）；[TAcknowHQIntelDescriptor.json](../../../data/modules/deep/TAcknowHQIntelDescriptor.json) 与 [TAcknowHQIntelDescriptor.md](TAcknowHQIntelDescriptor.md)（兄弟 239 行、GENERATED_ACKNOW_HQ、#206/#926 对照）。
- [00-overview.md](../00-overview.md)、[03-visual.md](../03-visual.md)（grep `AcknowUnitContainer` / `AcknowUnit` / `AcknowManager`：0 命中；旧浅层未覆盖本类）。
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6633–6636、L6658–6663、L6672–6679、L6695、L6707；L6398 `TUnitAcknowSoundReference`、L6677 `TAcknowSoundReferenceContainer`（仅 RTTI）。
- [class_schema_all.json](../../../archive/shelved/bigmek_data/schema/class_schema_all.json) L109–128；[component_audit.json](../../../archive/shelved/bigmek_data/schema/component_audit.json) L5365–5380 / L12126–12160；[zh_labels.json](../../../archive/shelved/projects/editor/zh_labels.json) L1455–1456。
- [DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) L49 / L121（只有 TAcknowUnitDescriptor 计数与单位 AcknowUnitType 字段）；rd_mod `v1.1.0-dev.1/local-artifacts.csv`（generated/acknows，行档案用来核对 .ess；容器本身不引用文件）。
- WGRD Mod Toolkit `Mod-SDK-Public/src/content/docs/parameters/*.md` 与全 toolkit grep `Acknow` 0 命中；[weapon-editor.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md) L28–55（武器 firing sound，不是 unit ack）。
- <https://github.com/ev1313/wgrd-cons-tools>（web_fetch 可访问；NDF/XML mod 工具，无本类字段说明）。
- <https://github.com/is-consulting/moddingSuite>（web_search 找到的 NDF 编辑器，无本类语义说明）。
- web_search 关键词：`TAcknowUnitContainerDescriptor`、`AcknowUnitContainer`、`Wargame Red Dragon unit voice acknowledgements modding TAcknowUnitDescriptor`、`Wargame Red Dragon NDF List Content container descriptor modding`、`wgrd-cons-parsers TAcknowUnitContainerDescriptor`（无可用的专属文档/字段说明）。

## 10. 实验规格（全部 `not_run`，由 lead 测试通道执行）

| id | 实验 | 判据 / 预期 |
|---|---|---|
| AUC-T1 | 克隆 RDA Tank Select v1 行 #1828（连 SD #8264 / stream #13728；换新独特 FileName）；新对象 id 追加到 OBJE 末尾；把 ObjectReference（新 id, class 35）append 到 `#927.Content`（重写 #927、count=6581；#926→#927 不动）→ 进游戏选 RDA 坦克 40 次 | 列表扩容 + 追加行是否进候选池？新变体是否出现（等概率约 1/7）？验证写回路径与 Content 是唯一表入口 |
| AUC-T2 | 把 AUC-T1 的新行插在最前 / 中间 / 末尾；另把原 RDA Tank Select 6 行的 Content 顺序倒置/打乱 | 同一新行是否仍会被选中、概率是否变、是否只认第一条/固定位置？判断引擎是遍历全表还是依赖顺序/排序 |
| AUC-T3 | 从 `#927.Content` 删掉 RDA Tank Select v6（#1833）条目（对象保留），选 40 次；再把 RDA×22 的 17 条全删或把整个 Content 置空（备份、高风险） | 删掉的行是否不再出现？其余是否正常？空表是静音、回退别国/别型/兄弟表，还是崩溃？ |
| AUC-T4 | 把 #1828 的 ObjectReference 在 Content 里再 append 一次（同 id 出现 2 次，其余不变）；选 40 次 | v1 出现率 ≈2/7（按行计数）、≈1/6（去重）还是报错/行为不变？判断重复引用是否加权 |
| AUC-T5 | 在备份上把 Content[0] 指向 `TAcknowHQIntelDescriptor #207`（class 30）或 `TSoundDescriptor #7508`，或写空哨兵 (0xFFFFFFFF,0xFFFFFFFF)，或让 count 与内容不符；只启动到加载/主菜单（不进战斗） | 引擎是拒绝加载、崩溃还是忽略坏项？优先由静态校验拦截，不建议正常游玩 |
| AUC-T6 | clone #927 → 新容器（同 6,580 引用，新 id；先不进 TOPO 做一组，再加 TOPO 做一组）；只把 `#926.AcknowUnitContainer` 重指到新容器，并改新容器 Content 删掉 RDA×22 Select 组；启动听 RDA 坦克 | 验证 (a) 引擎认 #926 字段而不是固定 id #927；(b) 新容器是否必须 top/TOPO；(c) 旧 #927 是否仍生效 |
| AUC-T7 | 把 `#926.AcknowUnitContainer` 清空（Unset）或改指 `#206`（TAcknowHQIntelContainerDescriptor，类不匹配）；进游戏听单位语音 | 缺容器时是静音/回退/崩溃？#206 是否会被错误解析？备份后进行 |
| AUC-T8 | 写一个最小 List 扩容器（按 16 B/项重编码 #927 记录），把 Content 改成 6,581 项后重新用 `core/ndf.py` 载入 | len、id 序列、class 35、对象总数/CHNK/TOPO、其它对象 id 与后续偏移都正确？静态通过后再做 AUC-T1 |

## 11. 未解问题

1. **引擎如何消费 Content**：加载时建哈希/数组，还是按 `(MotherCountry, TypeSpecific, Action, Version)` 线性过滤？会否按顺序取候选/只取第一条？打乱/插入顺序会不会改变选声（AUC-T2）？
2. **重复引用**同一 `TAcknowUnitDescriptor` 会怎样——去重、加权、报错还是行为不变？能否当概率权重（AUC-T4）？
3. **空表/缺行/坏项**：Content 为空、删掉某动作/整组行、或引用错类/空哨兵时，运行期是静音、回退到别国/别型/兄弟 HQ 表，还是拒绝加载/崩溃（AUC-T3/T5/T7）？
4. **top 标志与 TOPO**：Content 是否必须 top-level？只经 `#926.AcknowUnitContainer` 引用、不在 TOPO 的新容器能被加载吗（AUC-T6）？
5. **多个同类实例**：全库只有 1 个 `TAcknowUnitContainerDescriptor` 是数据现状还是硬约束？若存在多个同类实例，引擎按 #926 字段取还是按类遍历（多出来的容器会不会生效）？
6. **为什么单设这个只有 Content 的容器类**（以及同形的 HQ 容器），而不把列表直接放 `TAcknowManagerDescriptor`？类型化/代码生成还是历史结构？
7. **RTTI 的 `TAcknowSoundReferenceContainer` / `TUnitAcknowSoundReference`** 在 NDF 中无类/无对象：是运行期缓存/解析后的引用结构吗？与 Content 有没有关系？
8. **顺序/分块的来源**：原版按 id 升序、国家分块、动作/Version 大体分组——是导出工具的顺序产物，还是运行期依赖？新增行是否有必须的排列规范？
9. **105 个未用对 / 1,730 行**是纯死数据、备用（37/39 等），还是被别的系统（UI/回放/未列单位）读取？
10. **新 TypeSpecific**：单位侧 24 个在用值之外，能否新增任意 Int32 值并用新增 Content 行命中？引擎对 TypeSpecific/Action 是否有硬校验（与行档案共享问题）？
11. **长度上限/性能**：Content 的长度有没有上限/校验（u32 count；当前 6,580）？大量追加（如翻倍）后加载时间/内存如何？
12. **缺项回退**：某 (国,型) 缺动作、CAN/RFA 无国家行时，是否由容器级回退兜底？若是引擎默认/全局表，入口在哪（行档案 AUD-T5/T6）？

## 附：拼装页 / 校验清单（供 `/unit` 或脚本使用）

- [ ] 先确认对象是 `TAcknowUnitContainerDescriptor` 且 id=927（原版）或由 `#926.AcknowUnitContainer` 指到；当前类只有 1 个实例。
- [ ] 不要把它显示成“单位描述符”或和 `TAcknowHQIntelContainerDescriptor` 混用；标题“单位语音应答容器描述符”。
- [ ] 子模块列表：`Content` 的 6,580 条全部可点到 `TAcknowUnitDescriptor`（class 35）；保留原下标以便定位（T-34 = 900..916）。
- [ ] 增/删条目写回后：`len(Content)` = `TAcknowUnitDescriptor` 对象数；所有元素 class 35；0 空引用；`#927` 唯一实例；`#926.AcknowUnitContainer` 仍指向它。
- [ ] UI 加行是“把现有/新克隆的 TAcknowUnitDescriptor 引用接到 Content 列表”；UI 删行只是从列表移除；若支持“添加新容器”应先提示会全表换入口（未测）。
- [ ] 若要显示影响面：`(MotherCountry, AcknowUnitType)` 命中 2,035/2,204 单位；105 对 / 1,730 行为未用行，适合提示为可实验区。
