# TAcknowHQIntelContainerDescriptor — 总部情报语音应答容器描述符

> **状态**：`needs_test` · **置信度**：`确定`（结构 / 全量数据复算；运行期语义未测）
> **档案**：[TAcknowHQIntelContainerDescriptor.json](../../../data/modules/deep/TAcknowHQIntelContainerDescriptor.json) · 2026-12-22 · `deep-hqintelcontainer`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类 / 1,996 属性 / 30,258 top-level）只读全量复算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)；`WarGame3.exe`（30,103,040 B）只做 ASCII 字符串池/RTTI 名称确认。本轮未启动游戏，`tests` 全部 `not_run`。

## 0. 一句话

**TAcknowHQIntelContainerDescriptor 是《红龙》Acknow HQ/Intel 语音分支的唯一容器**：1 个实例、1 个属性 `Content`，装 239 个 `TAcknowHQIntelDescriptor`（#207–#445，恰好等于全库该类的全部对象）。它被 `TAcknowManagerDescriptor #926` 的 `AcknowHqIntelContainer` 唯一引用，向上沿 `TSoundAndMusicSwitchDescriptor #18514.AcknowManagerDescriptor` 挂到 `TWorldInterface #115030.SoundAndMusicSwitchDescriptor`；自身 `top=true`。增删 HQ/Intel 语音候选就是增删这张 `Content` 列表；容器不直接引用声音，也没有第二个字段。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **1**（class_id 29，id **#206**，`top=true`，top-level 0 基 index **43** / 第 44 项） |
| 声明属性 | **1**：`Content`（prop id 163，`List`，类型码 0x11） |
| 字段填充 | **1/1** 对象；`List[239]` = 239 个 `T_OBJECTREF`（id, class_id 30） |
| 入边 | **1 条**：`#926.AcknowHqIntelContainer`（prop 178） |
| 出边 | **239**：`Content[i]` → `TAcknowHQIntelDescriptor #207–#445`；每行全库入度恰 1 |
| 传递闭包 | **718** 个对象（含自己）：1 容器 + 239 行 + 239 `TSoundDescriptor`（#446–#684）+ 239 `TSoundStream`（#685–#923） |
| 共享 | **0**：容器 / 行 / SD / stream / 文件名全部 1:1；行 `top=false`、SD `top=true`、stream `top=false` |
| 名字 | 无 `ClassNameForDebug` / `_ShortDatabaseName`；只有类名和对象 id |
| 兄弟 | `TAcknowUnitContainerDescriptor #927`：1 实例、`Content` prop 180、`List[6580]`（#928–#7507）、元素 `TAcknowUnitDescriptor`；由 `#926.AcknowUnitContainer` 指向 |
| 单位链 | **不在** T-34-85M（`TUniteAuSolDescriptor #19914`）的 295 个引用可达对象中 |

## 1. 它做什么

### 1.1 在 Acknow 语音体系里的位置

```text
TWorldInterface #115030 (top=true, top index 24610)
  .SoundAndMusicSwitchDescriptor (prop 1647) → TSoundAndMusicSwitchDescriptor #18514 (top, idx 326)
      .AcknowManagerDescriptor (prop 195) → TAcknowManagerDescriptor #926 (top, idx 284)
          ├─ .AcknowHqIntelContainer (prop 178) → TAcknowHQIntelContainerDescriptor #206 (top, idx 43)  ← 本类
          │      .Content (prop 163, List[239]) → TAcknowHQIntelDescriptor #207–#445 (top=false)
          │          .FXName → TSoundDescriptor #446–#684 (top=true)
          │              .TheSoundStream → TSoundStream #685–#923 (top=false)
          │                  .FileName = GameData:/Assets/Sons/Generated/Acknows/<stem>.ol
          └─ .AcknowUnitContainer (prop 179) → TAcknowUnitContainerDescriptor #927 (top, idx 285)
                 .Content (prop 180, List[6580]) → TAcknowUnitDescriptor #928–#7507   ← 兄弟，不是本类
```

- 本类是**容器壳**：它不定义事件键（`Faction` / `PrimaryType` / `State` / `TypeSpecific`）、`Version`、`Priority`、`Volume`、`FXName`，也不播放或选择声音。这些全在 239 个子行 `TAcknowHQIntelDescriptor` 上（详见该深档：11 属性 / 74 个事件组）。
- 数据上它仅做一件事：把 239 个 `TAcknowHQIntelDescriptor`（class_id 30）按顺序挂成 `Content` 列表；`Content[0..238]` 一一对应 `#207–#445`，恰好覆盖全库该类的全部对象（239/239）。没有标量、名字、启用位、权重、过滤或索引字段。
- `TAcknowManagerDescriptor #926` 只有两个属性：`AcknowHqIntelContainer`（prop 178 → `(206,29)`）与 `AcknowUnitContainer`（prop 179 → `(927,34)`）。同一 owner 的两个不同字段，两条分支**互不引用**。
- `#206` 自身 `top=true`，同时被 `#926` 指向（两条到达路径）；`#115030` 无 NDF 入边（根）。这些对象全部 top=true：`#115030`（index 24610）、`#18514`（326）、`#926`（284）、`#206`（43）。
- 近名陷阱：`TWorldInterface.AcknowHQ`（prop 1642）是 `T_MAP {TRAN Scene_2D_TopInterface → TRAN CalqueArray_TopUI}`，是 UI 用 Map，**不是**这个容器，也无对象引用。
- 本类没有国别 / 兵种 / 文本 / 本地化 token；239 行里 HQ_* 143 条 + Intel_* 96 条，全在这一个容器里。

### 1.2 数字速查

- **1** 个实例（#206，class_id 29，`top=true`，top index 43）；`PROP` 表中 class_id 29 只有 1 条声明：prop 163 `Content`，T_LIST 0x11，length 239。
- `Content`：239 项全部 `T_OBJECTREF`，第二元=class_id 30；id 序列 `207,208,…,445` **连续、升序、无重复、无空项**，等于全库 `TAcknowHQIntelDescriptor`（count 239，id 207–445）的完整集合。id 逗号串 SHA-1 = `57c73b8509cc0469ca396a9d0c9ad903d700073f`。
- 入边 1 条；出边 239 条；从 #206 BFS 闭包 **718** 个对象（含自己）：1 容器 + 239 行 + 239 SD + 239 stream；无其它类/分支。
- 239 行的全库入度均 = 1（唯一来源就是 `Content[i]`），全部 `top=false`；239 SD 全 `top=true`；239 stream 全 `top=false`。SD/stream 均 1:1，**无共享**。
- 全库 30,258 个 top 对象；#206 是 0 基 index 43（第 44 项），top 列表相邻 `#113 → #206 → #446`。
- T-34-85M（#19914）引用 BFS 访问 295 个对象，未遇 #206 或任何 `TAcknowHQIntelDescriptor`。
- 239 行中 143 个 `HQ_*`、96 个 `Intel_*`；Version 最大 8（`HQ_Order_Move_All` 组 #231–#238，8 条）。这些是子行事实，详见 `TAcknowHQIntelDescriptor`。

### 1.3 与兄弟容器 / 近名对象的区别

| 对象 | 类（class_id） | Content 属性 | 列表 | owner 字段 | 用途 |
|---|---|---|---|---|---:|---|
| **#206** | TAcknowHQIntelContainerDescriptor (29) | prop **163**，`List[239]`，元素 class **30** | #207–#445 | #926.AcknowHqIntelContainer (178) | HQ + Intel 事件语音（239 条） |
| #927 | TAcknowUnitContainerDescriptor (34) | prop **180**，`List[6580]`，元素 class **35** | #928–#7507 | #926.AcknowUnitContainer (179) | 单位语音（6,580 条） |
| — | `TWorldInterface.AcknowHQ`（T_MAP，prop 1642） | — | `{TRAN Scene_2D_TopInterface → TRAN CalqueArray_TopUI}` | — | UI Map，非容器，非对象引用 |

- 两个容器同形（都单实例、`top=true`、只有一个 `Content` 列表、子对象独占引用），但 **class / prop id / 元素类 / 长度都不同**；不要把一个容器里的对象塞进另一个。它们只共享同一个 owner `#926` 的两个不同字段。全库 1,996 条属性声明中，名字叫 `Content` 的只有这两条（prop 163 / prop 180）。
- 改名容易混：**类名**是 `TAcknowHQIntelContainerDescriptor`（HQ 大写），**#926 的字段**是 `AcknowHqIntelContainer`（Hq 小写 q）。脚本按字符串找时务必逐字照抄。

## 2. 声明属性（全部 1 个）

| 属性（prop id） | 类型 | 填充 | 含义 / 典型值 / 改法（摘要） |
|---|---|---:|---|
| `Content` (163) | `List`（T_LIST 0x11；`ObjectReference` 值 8 字节 = id + class_id 30；原始编码 16 B/项） | 1/1（`List[239]`） | 本类唯一属性、唯一数据：全部 HQ/Intel 事件语音候选的有序引用列表，等价于整张 HQ/Intel Acknow 表。239 项 = `Content[i] → #(207+i)`；首项 #207，末项 #445；全为 class 30，无空/重复，覆盖全库该类的 239 个对象。**改法**：新增就 append `TAcknowHQIntelDescriptor` 的引用（连同其 SD/stream/.ess），下架就从 List 移除引用；不要写死 id 偏移、不要混入 `TAcknowUnitDescriptor`。 |

- `PROP` 表 class_id 29 只有 `(163, 'Content')` 一条声明；对象 #206 的 `props=[(163, T_LIST, 239 项)]`，实际属性数 1/1；`schema_reference`：Content `used 1 / total 1 / fill 1.0 / samples ["List[239]"] / meaning "内容" (auto-exact)`。
- 没有 `ClassNameForDebug` / `_ShortDatabaseName` / 任何名字属性（0 个）。NDF 数据层无继承；RTTI 里能见到 `TAcknowDescriptor` 等类型名，但本类可填的只有 `Content`（NDF_DATA_GRAMMAR §1.3：严格 schema，越界属性 0 次）。
- 列表顺序是原版对象 id 顺序，**不是**事件组/Version 排序；例如 HQ_Score_VictoryCondition_Lose 的 #359 是 v3 却排在 v4/v5 之后（batch11 逐行核对）。要按事件找，请看子行的字段/文件名。
- 该列表里没有权重、概率、启用位、名字或分组；选择语义全在子行上，运行期是否读列表顺序未知。

## 3. 唯一实例与 Content 全量

### 3.1 实例

```text
#206 TAcknowHQIntelContainerDescriptor   (class_id=29, top=true, top_index=43)
  Content = T_LIST (prop_id=163, length=239)
    [0]   -> (207, class 30) TAcknowHQIntelDescriptor
    [1]   -> (208, class 30)
    ...
    [238] -> (445, class 30)
```

- 全库按 class 过滤 = **1 个**（#206）。它在对象表中紧接 `#205 TIntrinsicCall_2Param`、紧邻 `#207 TAcknowHQIntelDescriptor`；在 top 列表中前一个是 #113、后一个是 #446。
- `top=true`；top-level index 43（0 基，全库 30,258 个）。没有名字字段。
- 类信息与 schema 一致：`schema_reference.objects=1`；`docs/UNIT_SCHEMA.md` L503 = `| TAcknowHQIntelContainerDescriptor | 1 | 1 | Content |`；`data/schema/unit_schema/class_schema_all.json` = objects 1 / property_count 1 / Content List occurrence 1；旧 bigmek `component_audit.json` = count 1 / sample_ids [206] / prop_count 1。

### 3.2 Content 逐项核对

- 239 项全部是 `T_OBJECTREF`（引用值 8 字节 = 对象 id + 类 id）；第二元全部 = **30**；原始编码 16 B/项（`0x09 Reference + 0xBBBBBBBB ObjectReference + u32 id + u32 class_id`）。id 序列严格等于 `range(207,446)`（`Content[i].value=(207+i,30)`，i=0..238），无空缺、无重复、无空项、无越界。
- 与全库 `TAcknowHQIntelDescriptor`（class_id 30，count 239，id #207–#445）**双射**：`covers_all_class_instances = true`。也就是说这张表 = 该类的全部实例；没有游离的 HQIntel 行，也没有行被别的字段引用。
- 所有 239 行的全库入度 = 1，唯一来源即 `Content[i]`；全部 `top=false`。
- 239 项 id 逗号串 SHA-1 = `57c73b8509cc0469ca396a9d0c9ad903d700073f`（可用于完整性自检）。
- 第 24 项 `Content[24]` = #231（因为 231−207=24），是 `HQ_Order_Move_All_1.ol`。

### 3.3 典型样本

| index | 子行 | 文件名 | FXName → SD | stream | 事件键 / Version |
|---:|---:|---|---:|---:|---|
| 0 | #207 | `HQ_Score_VictoryCondition_VictoireMineure_1.ol` | #446 | #685 | PrimaryType 4 Score / State 16 VictoryCondition / TypeSpecific 23 VictoireMineure / Faction 0 HQ / v1 |
| 24 | #231 | `HQ_Order_Move_All_1.ol` | #470 | #709 | PrimaryType 11 Order / State 26 Move / TypeSpecific 0 All / Faction 0 HQ / v1（该组 8 条，最大 v8） |
| 238 | #445 | `HQ_Unit_OpenFire_All_5.ol` | #684 | #923 | PrimaryType 2 Unit / State 9 OpenFire / TypeSpecific 0 All / Faction 0 HQ / v5 |

- 文件名全部形如 `GameData:/Assets/Sons/Generated/Acknows/<stem>.ol`，239 个不同 stem（HQ_* 143 + Intel_* 96）。
- 239 个 SD 全部只有 `Settings_Identifier='GENERATED_ACKNOW_HQ'` 与 `TheSoundStream` 两个属性、全部 `top=true`；239 个 stream 只有 `FileName`、全部 `top=false`。SD/stream 无共享（详见 TAcknowHQIntelDescriptor / TSoundDescriptor / TSoundStream 深档）。

### 3.4 共享 / 顶层 / 入边

- **入边**：全库递归扫 `T_OBJECTREF / T_LIST / T_MAPLIST / T_MAP`（含 map key）后，指向 #206 的只有 1 条：`#926.AcknowHqIntelContainer`（prop 178，值 (206,29)）。无其它类/字段引用。
- **向上**：#926 入边 1 条 = `#18514.AcknowManagerDescriptor`（prop 195，值 (926,33)）；#18514 入边 1 条 = `#115030.SoundAndMusicSwitchDescriptor`（prop 1647，值 (18514,38)）；#115030 无入边。四者（#115030/#18514/#926/#206）全部 top=true。
- **向下**：Content 239 条 → 239 个 TAcknowHQIntelDescriptor（每行入度 1、top=false）→ 239 个 SD（#446–#684，top=true）→ 239 个 stream（#685–#923，top=false）→ 239 个不同 `.ol`。从 #206 的闭包 = **718** 个对象（含自己），无其它类/分支。
- **兄弟**：#926.AcknowUnitContainer（prop 179）→ #927（class 34，top/index 285），再 → 6,580 个 TAcknowUnitDescriptor（#928–#7507）。与本容器无直接边；不要动它。
- 全库没有 `TUnite*` / `TTurret*` / `TAmmunition` / 模块描述符引用本容器或它的 239 行。

## 4. 怎么用 / 怎么改

1. **进入**：`TWorldInterface #115030.SoundAndMusicSwitchDescriptor → TSoundAndMusicSwitchDescriptor #18514.AcknowManagerDescriptor → TAcknowManagerDescriptor #926.AcknowHqIntelContainer → TAcknowHQIntelContainerDescriptor #206.Content`。只有 1 个对象（class_id 29，id #206，top=true），无名字可搜；按类筛、按 id 或沿 #926 的字段进入。表编辑器筛类 `TAcknowHQIntelContainerDescriptor` 打开唯一项 #206。
2. **读**：`Content[0..238]` = `TAcknowHQIntelDescriptor #207–#445`。点任一项进入子行对象页；事件键、Version、Priority、Volume、FXName 都在子行。容器只有这一个列表，没有可调标量。
3. **增（加候选）**：克隆/新增一个 `TAcknowHQIntelDescriptor`，连同它的 `TSoundDescriptor` → `TSoundStream` → fr/ger/us 三份 `.ess`（细节见 TAcknowHQIntelDescriptor 深档）；把新行的对象引用 **append 到 #206.Content 末尾**。不 append 就不在候选集合内。原版 239 行都是 `top=false`；不要依赖 id 连续（#207+i 只是原版布局）。先备份。
4. **删（下架候选）**：从 Content 移除该对象的引用（并可另行删除孤儿行/SD/stream 与 .ess）。不要只把 FXName 清空当作下架；绝不能留下 Content 指向不存在或错类对象的悬空项。原版每行全库入度=1 且唯一来源是 Content；移出后（若对象保留）是 0 入边的孤儿（top=false）。
5. **整表克隆/替换**：克隆 #206（复制或改好 Content）→ 把 `#926.AcknowHqIntelContainer` 改指克隆（class 必须仍是 29）→ 触发验证。克隆对象的 top 如何处理、原 #206（top=true）是否仍会被加载，未知（HQIC-T4/T5）；不要克隆后不重接 #926 就期待生效。
6. **不要混用**：单位语音走 `#926.AcknowUnitContainer → #927`（class 34，Content prop 180，List[6580] #928–#7507，元素 class 35）；本容器 class 29、Content prop 163、List[239] #207–#445、元素 class 30。同名 `Content` 的 class / prop id / 元素类都不同。`TWorldInterface.AcknowHQ` 是 UI Map（`TRAN Scene_2D_TopInterface → TRAN CalqueArray_TopUI`），与本容器无关。
7. **改完自检**：Content 数量（原版 239）、无空/重复/错类引用、顺序符合预期；`#926.AcknowHqIntelContainer` 仍指 #206（或故意改的新容器且 class id=29）；子行 FXName→SD→stream 完整；不要动 #927；进游戏触发对应事件验证。
8. **大小写**：类名 `TAcknowHQIntelContainerDescriptor`（HQ），#926 字段 `AcknowHqIntelContainer`（Hq）。写脚本/做属性搜索时逐字照抄。

## 5. 对象页面（/unit 风格）建议

- **位置**：不在任何单位/模块链上，`/unit` 的 T-34 页面到不了；只在表编辑器按类筛，或从 `TWorldInterface #115030` 的声音链进入。
- **页面标题**：`总部情报语音应答容器描述符 · TAcknowHQIntelContainerDescriptor #206`。直属属性只有 1 个 List，没有标量——不要把 Content 做成属性 JSON 文本框，应渲染成 239 行可点击列表：每行显示子行摘要（事件组 / `.ol` 文件名 / Version），点击进入 TAcknowHQIntelDescriptor 对象页。
- **面包屑**：`TWorldInterface #115030 › SoundAndMusicSwitchDescriptor #18514 › AcknowManagerDescriptor #926 › AcknowHqIntelContainer #206 › TAcknowHQIntelDescriptor #207…`。
- **操作**：`＋ 接引用`（选现有 TAcknowHQIntelDescriptor 或克隆后 append 到 Content）、`删除引用`（只从 Content 移除，不自动删子对象；要提示 0 入边孤儿）、`克隆容器`（克隆 #206 后还要让 #926.AcknowHqIntelContainer 指过去才可能生效，未测）。
- **校验**：Content 项 class_id 30；数量/重复/顺序；#926 指针；逐行入度。本类无 `_ShortDatabaseName`，搜索只能按类名/对象 id；列表不按事件键排序，UI 最好按子行字段分组，不要假设相邻项同组。

## 6. 坑

1. **不是声音描述符、不是触发逻辑**：只持有 239 个对象引用，没有 FXName / Volume / Priority / 事件键字段；改声音/事件/音量去子行及其 SD/stream。
2. **唯一实例且无名字**：全库仅 1 个（#206，class 29），没有 `ClassNameForDebug` / `_ShortDatabaseName` / 任何命名属性；只能按类筛、按 id 或沿 #926 字段找。按名字/本地化字符串搜不到。
3. **大小写陷阱**：类名 `TAcknowHQIntelContainerDescriptor`（HQ），#926 字段 `AcknowHqIntelContainer`（Hq，小写 q）；另一个字段 `AcknowUnitContainer` 是单位分支。
4. **同名 Content 不同类**：本类 Content=prop 163 / List[239] / 元素 class 30；#927 的 Content=prop 180 / List[6580] / 元素 class 35。脚本不要只按「Content」查；不要跨表塞元素或互换容器。
5. **`TWorldInterface.AcknowHQ` 不是本容器**：它是 `T_MAP {TRAN Scene_2D_TopInterface → TRAN CalqueArray_TopUI}`（prop 1642，纯 UI），与本表无对象引用。
6. **只克隆不 append 无效**：原版 239 行全部 top=false、唯一入边 = Content[i]。克隆了 `TAcknowHQIntelDescriptor` 但不 append，就无入边、不在表内；反过来只从 Content 删引用、不删对象会产生 top=false 的孤儿（一般无入口）。
7. **不要写死偏移**：原版 `Content[i].id=207+i`、`SD=id+239`、`stream=id+478` 只是原版布局；克隆/新增后 id 不保证。按引用读，不按公式猜。
8. **列表顺序未证明无意义**：原版按对象 id 升序（不是按事件组/Version 排）；引擎是否顺序查、是否做同 Version 的 tie-break 未知。保持原顺序、只 append 最稳。
9. **长度/重复/空项未知**：原版 239 个引用唯一、无空项；引擎能否接受重复引用、空列表、数量 !=239、是否硬编码 239/容量上限都未测。不要假设可任意改长度。
10. **top 标志与克隆**：容器 top=true（top index 43），同时被 #926 指向。克隆 #206 后改 #926 指向时，新对象 top 如何处理、原 #206 仍 top=true 会否双注册均未测（HQIC-T4/T5）。不要随意清/改 top 或复制出两个活动容器。
11. **替换容器要改 #926 指针**：ObjectReference 存 (206,29)；克隆 #206 后必须把 #926.AcknowHqIntelContainer 改指新对象（class 29）。只复制不重接 = 新容器没入口；只重接而容器构造错 = 可能加载失败/无声（未测）。
12. **严格 schema**：PROP 表里本类只声明 `Content` 一条（prop 163）；NDF 数据层无继承可套字段；写别的属性会被严格 schema 拒绝（NDF_DATA_GRAMMAR §1.3）。
13. **别动兄弟分支和无关开关**：不要改 #927 的 6,580 条单位语音；也不要以为 `TWargameEventInfoManagerDescriptor #114252` 的 `SoundAcknowUnitPriority/Duration` 或 `TWorldInterface.PlayEventMessageSounds` 是本容器字段（前者 Unit 命名且无 HQ 字段；后者只是可能的总开关，未测）。
14. **只读**：本轮未启动游戏、未改 NDF/资源；tests 全部 not_run，任何运行期说法都是待验证假设。

## 7. 证据（复核口径）

- **数据基线**：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；解压后 `m.data=21,188,634 B`；126,019 对象 / 375 类 / 1,996 属性 / 30,258 top-level。`core/ndf.py` 只读加载与复算（临时脚本只写 `%TEMP%`）。
- **唯一实例**：按 `m.classes[o.class_id]` 过滤得 1 个 `#206`，class_id 29，`top=true`；TOPO 0 基 index 43（第 44 项；全库 30,258 个 top），top 列表相邻 `#113 → #206 → #446`。`schema_reference.objects=1`；`docs/UNIT_SCHEMA.md` L503；`data/schema/unit_schema/class_schema_all.json`（objects 1 / property_count 1 / Content List occurrence 1）；旧 bigmek `component_audit.json`（count 1 / sample_ids [206] / prop_count 1）。
- **属性**：PROP 表 class_id==29 只有 `(prop_id 163, 'Content')`；对象 #206 `props=[(163, T_LIST, length 239)]`，实际属性 1/1；没有 `ClassNameForDebug` / `_ShortDatabaseName`，无其它属性。`schema_reference`：Content List `used 1/total 1/fill 1.0/samples ['List[239]']/meaning 内容 (auto-exact)`。对象 #206 在解压流 offset 13,941，下一对象 #207 在 17,785 → 序列化 3,844 B = class_id 4 + prop_id 4 + T_LIST 4 + count 4 + 239×16 + END 4（每项 16 B，与 #927 的 6,580×16+20=105,300 B 同构）。
- **Content 逐项**：239 项全为 T_OBJECTREF（第二元 class 30）；id 序列 207…445，连续、升序、无空、无重；等于全库 `TAcknowHQIntelDescriptor`（count 239，id 207–445）的完整集合。首 #207、末 #445；`Content[24]=#231`；id 串 SHA-1 = `57c73b8509cc0469ca396a9d0c9ad903d700073f`。
- **入边**：全库对 `T_OBJECTREF/T_LIST/T_MAPLIST/T_MAP`（含 map key）递归反扫，指向 #206 仅 1 条：`#926.AcknowHqIntelContainer`（prop 178，值 (206,29)）。#926 top=true/index 284，2 属性（178→206、179→927）；#926 入边 1 条 = #18514.AcknowManagerDescriptor（prop 195，值 (926,33)；#18514 top/index 326，4 属性 195–198）；#18514 入边 1 条 = #115030.SoundAndMusicSwitchDescriptor（prop 1647，值 (18514,38)；#115030 top/index 24610，17 属性）；#115030 无入边。
- **出边/闭包**：Content 239 条 → #207–#445；239 行每行全库入度 = 1（唯一来源 #206），top=false。从 #206 BFS 闭包 718 对象（含自己）：1 容器 + 239 行 + 239 `TSoundDescriptor`(#446–#684) + 239 `TSoundStream`(#685–#923)，无其它类、无分支。239 SD 全 top=true，239 stream 全 top=false；SD/stream 均 1:1 无共享。
- **兄弟对照**：#927 TAcknowUnitContainerDescriptor = class 34、1 个、top=true/index 285、prop (180,'Content')、T_LIST length 6580 → #928–#7507、全 TAcknowUnitDescriptor(class 35)、top=false；入边 1 条 #926.AcknowUnitContainer（prop 179）。#926 两字段分别指 #206/#927，无交叉引用。同批深档交叉：#926 闭包 18,228 = 1 manager + 2 容器 + 6,819 行 + 5,703 SD + 5,703 stream，HQ 子树 718（与本类闭包同值）、Unit 子树 17,509、交集 0；全库 1,996 个属性声明里叫 `Content` 的只有本类 prop 163 与 #927 的 prop 180。
- **无关项**：`TWorldInterface.AcknowHQ`（prop 1642）= `T_MAP {TRAN Scene_2D_TopInterface → TRAN CalqueArray_TopUI}`；`PlayEventMessageSounds`（prop 1646）=true（可能总开关）；`TWargameEventInfoManagerDescriptor #114252` 只有 `SoundAcknowUnitPriority=1` / `SoundAcknowUnitDuration=5`（Unit 命名，无 HQ 字段，无 NDF 入边）。
- **不挂单位**：`TUniteAuSolDescriptor #19914`（AliasName 'KPz T-34/85M'）全属性引用 BFS 访问 295 个对象，未达 #206，也未达任何 `TAcknowHQIntelDescriptor`。
- **社区/旧资料**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs` 的 50 个 .md（parameters/*.md、tutorials）与 `archive/research/rd_mod-src/development/docs` 搜 `AcknowHQIntelContainer / AcknowHqIntelContainer / HQIntel` → 0 个类相关命中（rd_mod `DATA_MODEL.md` 只列 `TAcknowUnitDescriptor` 6580 的计数；`list_aircraft.py` 只出现 `AcknowUnitType/TypeForAcknow`）；`docs/modules/00-overview.md`、`03-visual.md`、`06-misc.md` 无本类；无本容器语义，只有通用 NDF 工具。
- **二进制侧**：`archive/shelved/reverse_engineering/re_rtti.txt` L6629–6632 / 6674 / 6694 有本类 RTTI/traits；`WarGame3.exe`（30,103,040 B，SHA-256 `FE70E785…82ECDE`）ASCII 字符串池 0x15a2d70 起有 `TAcknowManagerDescriptor / AcknowHqIntelContainer / AcknowUnitContainer / TAcknowDescriptor / TAcknowHQIntelDescriptor / TAcknowHQIntelContainerDescriptor / Content`（其中 0x15a2e94 与 0x15a2eb8 分别是后两者）、0x1aa33e0 起是对应 RTTI。除名字存在外无运行期语义。
- **旧资料**：bigmek `class_schema_all.json` 有 1 对象/1 属性（Content List）；`component_audit.json` zh_class 即类名、missing_props ['Content']、documented/translated 0；`zh_labels.json` 无中文标签；`core/class_gloss.py` L92 给出「总部情报语音应答容器描述符」；`data/reports/missing_props.txt` L5 列 `AcknowHqIntelContainer`（缺中文标签）。
- **备份对照**：`archive/builds/pre-restore/everything_live.ndfbin` 的 #206.Content 与 `data/ndf/everything.ndfbin` 的 239 个 id 序列完全相同（确认两份原始数据一致）。
- **只读**：本轮未启动游戏、未修改 NDF 或资源；tests 全 not_run。

## 8. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）、§3（子 Agent 只读范围）。
- `data/reports/schema_reference.json` → TAcknowHQIntelContainerDescriptor（objects 1；1 prop Content List used 1/total 1/fill 1.0/samples ["List[239]"]/meaning 内容），及其相邻 `TAcknowManagerDescriptor` / `TAcknowUnitContainerDescriptor` / `TAcknowHQIntelDescriptor` 条目。
- `docs/UNIT_SCHEMA.md` L503–505（Container 1 / Manager 2）、L498–507；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.3（值类型 0x11 List、ObjectReference 8 字节、严格 schema、无继承）、§3.1–3.2（Acknow 样例）；`docs/UNIT_AUTHORING_GUIDE.md`。
- `data/modules/deep/TAcknowHQIntelDescriptor.json` / `docs/modules/deep/TAcknowHQIntelDescriptor.md`（batch11；239 行、74 组、子行属性、FXName→SD→stream 全链）。
- `data/modules/deep/TAcknowUnitDescriptor.json` / `docs/modules/deep/TAcknowUnitDescriptor.md`（6,580 行兄弟分支对照）；`data/modules/deep/TSoundDescriptor.json`、`TSoundStream.json`（239 SD / 239 stream 复核）。
- `data/modules/deep/TAcknowManagerDescriptor.json` / `docs/modules/deep/TAcknowManagerDescriptor.md`（同批已交付：#926 两字段、HQ 子树 718 / Unit 子树 17,509 / 合计 18,228、交集 0、EXE 强类型指针）；`data/modules/deep/TAcknowUnitContainerDescriptor.json` / `docs/modules/deep/TAcknowUnitContainerDescriptor.md`（同批已交付：#927 6,580 项 Content；全库仅两个 Content 声明 = prop 163/180）。
- `data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65…9dc2c8`）只读全量复算 + `core/ndf.py`；`data/reports/schema_classes.json`（375 类名单）。
- `data/schema/unit_schema/class_schema_all.json`（objects 1/property_count 1）与 `archive/shelved/bigmek_data/schema/class_schema_all.json`、`component_audit.json`（count 1/sample_ids [206]/prop_count 1）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6629–6632、L6674、L6694（TAcknowHQIntelContainerDescriptor 的 RTTI/traits）。
- `WarGame3.exe`（`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B，SHA-256 `FE70E785…82ECDE`）ASCII 字符串池 0x15a2d70–0x15a2f60、0x1aa33e0 RTTI——只读扫描，用于确认类/属性名存在。
- `archive/shelved/projects/editor/zh_labels.json`（无本类中文标签）；`core/class_gloss.py` L92（中文名）；`data/reports/missing_props.txt` L5（AcknowHqIntelContainer 未译）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md` 与 tutorials、`archive/research/rd_mod-src/development/docs` 关键词 `AcknowHQIntelContainer|AcknowHqIntelContainer|HQIntel` 检索：无类相关说明（只有通用 NDF 工具）。
- web_search 关键词：`"TAcknowHQIntelContainerDescriptor"`、`"AcknowHqIntelContainer" Wargame`、`"Wargame Red Dragon AcknowHQIntelContainerDescriptor Content modding"` → 未找到类专属文档/讨论；仅有通用工具 <https://github.com/ev1313/wgrd-cons-tools> 与 <https://github.com/is-consulting/moddingSuite>。
- `docs/modules/00-overview.md`、`03-visual.md`、`06-misc.md`、`docs/modules/deep/TAcknowUnitDescriptor.md`、`TAcknowHQIntelDescriptor.md`（容器路径与近名陷阱的交叉对照）。

## 9. 实验规格（全部 `not_run`，由 lead 测试通道执行）

| id | 实验 | 判据 / 预期 |
|---|---|---|
| **HQIC-T1** | 验证内容成员关系：基线记录 Move 指令时 HQ_Order_Move_All（#231–#238）播放；备份副本上把这 8 个引用从 #206.Content 移除（对象仍保留），连续触发 Move 20 次；恢复再试。 | 移除后不播 → 引擎通过 Content 枚举；仍播 → 另有按类/top-level 直接枚举的路径。 |
| **HQIC-T2** | 验证 append 的新候选：克隆 #231 → 克隆 SD #470 → TSoundStream #709，FileName 改新 .ol，fr/ger/us 三处放可辨 .ess；Version=9；新行引用 append 到 Content 末尾（保留原 239 条）。连续 Move 200 次以上；再试插到开头。 | 出现新声 → append 生效、长度>239 可用（若 Version 选择允许）；不出现 → Version 上限 / top 要求 / 硬编码 239 等，需要拆因。 |
| **HQIC-T3** | 验证列表顺序：备份上把 #206.Content 239 项整体倒序（或只倒序 #231–#238），Move 200 次与基线比较；再把 Move 组移到末尾重复。 | 命中分布/选择顺序变化 → 顺序或索引参与选择；不变 → 只按内容查表。 |
| **HQIC-T4** | 验证 manager 指针 vs top-level：克隆 #206 为 #new、Content=[]（空）→ #926.AcknowHqIntelContainer 改指 #new（原 #206 保持 top=true）；触发 HQ 事件；之后 #new.Content 恢复 239 条再试。 | 指向空克隆后静音 → 运行期入口是 #926 指向的 Content；仍播 → 另有 top-level/按类枚举，或缓存/双注册。 |
| **HQIC-T5** | 验证 top 标志：(a) #206.top 改 false（仍由 #926 指向）→ 触发；(b) 克隆 #206 为 #new，Content 同原版、top=false，#926 改指 #new，原 #206 top=true 保留 → 触发；(c) #new.top 改 true 重复。 | top 是否加载/注册必需、原 top 容器是否造成双注册。 |
| **HQIC-T6** | 验证重复/错类容错（仅一次性副本）：(a) Content 末尾追加重复 #231 引用（240 项）→ Move，观察双播/概率/报错；(b) 一项改指 TAcknowUnitDescriptor（#928）；(c) #926.AcknowHqIntelContainer 改指 #927。 | 引擎是否校验 ObjectReference 的 class_id、是否容忍重复/错类、失败是崩溃还是静默。 |
| **HQIC-T7** | 验证长度/空表/容量：克隆 #206 为 #new、Content=[]，#926 改指 #new（原 #206 保留 top=true）→ 触发；再把 Content 只留 1 条 / 8 条逐次试；也把 239 条复制扩到约 500 条。 | 引擎按 Content.size 迭代吗？空表是否崩/静默？存在 239 硬编码或容量上限吗？ |
| **HQIC-T8** | 验证与单位容器隔离：副本上交换 #926 的 AcknowHqIntelContainer 与 AcknowUnitContainer（#206↔#927）→ 触发 Move 与单位 Select，观察是否报错/无声；再恢复。 | 两容器同形但类型不通用；ObjectReference 的 class id 是否参与判定。 |

## 10. 未解问题

1. 运行期入口到底是 `TAcknowManager` 读 `#926.AcknowHqIntelContainer → #206.Content`，还是引擎按 top-level/按类直接枚举 HQ/Intel 行？#206 同时 top=true 且被 #926 引用，哪一个生效（HQIC-T4/T5）？
2. Content 是唯一候选来源吗？从 Content 移除引用后，原对象（top=false、0 入边）是否从此永不被用？引擎是否遍历全部 `TAcknowHQIntelDescriptor` 类对象而不看本容器？
3. 239 是数据巧合还是逻辑约束？Content 能否增删（239±n）？有硬编码 239、最大容量、必须非空吗？（HQIC-T2/T7）
4. Content 的顺序/重复/空项/错类引用分别会怎样？同 Version 的选择是否用列表顺序做 tie-break？重复引用会双播吗？（HQIC-T3/T6）
5. top=true 对这个容器意味着什么？克隆容器后必须 top=true 吗？保留原 #206 top=true 是否会与新容器双注册或仍用旧表？（HQIC-T4/T5）
6. 为什么容器没有名字/调试名？其它 `*ContainerDescriptor`（如 #927）同样形态——是否所有容器都是无名单例、只靠 owner 引用/top 表加载？
7. RTTI 中还有 `TAcknowDescriptor`、`TAcknowManager`、`TAcknowSoundReferenceContainer`、`TUnitAcknowSoundReference`（NDF 没有对应类/对象）：它们与运行时 TAcknowManager 及本容器如何协作？`TAcknowDescriptor` 基类是否有数据层看不到的字段？
8. TAcknowManager 运行期如何组织 Content：预建 (Faction,PrimaryType,State,TypeSpecific,Version)→行 索引，还是线性扫描？修改 Content 后是否只需重载 NDF/重开，还是要在存档/场景中重建？
9. 本容器不直接引用任何 TSoundDescriptor；239 SD 全部 top=true（单位表的 SD 由各 FXName 直挂）。SD 的 top 标志与容器/manager 的加载顺序有何关系？修改成员时是否有 SD 注册时序问题？
10. 239 个 TAcknowHQIntelDescriptor 是否全部实机可达（是否有废弃行/仅特定模式/旧版本事件）？原版 74 个事件组与本容器的排列顺序是否带语义？
11. 只扫了 `data/ndf/everything.ndfbin`；游戏包内 2664+ 个其它 ndfbin（scenario、地图等）是否也定义/引用 `TAcknowHQIntelContainerDescriptor`？没有逐包展开核对。
12. 编辑器/保存工具（`core/ndf_build`、`assemble_model` 等）克隆 #206、改 #926 指针、append Content 时是否保留 top 标志、class_id 29/30 和 PROP 声明？当前没有修改/写回实验。
13. `TWorldInterface.PlayEventMessageSounds`（prop 1646=true）是否是本容器播报的总开关？设为 false 后 HQ/Intel 语音是否全静音、还是另有路径？
14. 为什么 #206 的顶层号这么靠前（index 43），紧邻 TSoundDescriptor 顶层块 #446 起？top 列表按 id 排序；这是否只是序列化顺序，还是注册顺序有语义？
15. `TAcknowManagerDescriptor` 只有一个 `AcknowHqIntelContainer` 单值引用，是否存在任何机制挂多个 HQ/Intel 容器（另一 manager/top 自动注册）？
