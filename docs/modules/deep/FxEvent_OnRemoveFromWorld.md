# FxEvent_OnRemoveFromWorld · 特效事件标记：实体离开世界（OnRemoveFromWorld）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-fxeventremove` · 状态 **needs_test** · 置信度 **确定**（数据事实）
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 机器可读版：[`data/modules/deep/FxEvent_OnRemoveFromWorld.json`](../../../data/modules/deep/FxEvent_OnRemoveFromWorld.json)
> 数据来源：`data/ndf/everything.ndfbin`（375 类 / 1,996 属性 / 126,019 对象，全量只读复算）+ `data/reports/schema_classes.json` / `schema_reference.json` / `ndf_dictionary.json` + RTTI/EXE 字符串。**未启动游戏、未改 NDF。**

## 0. 一句话 + 速览

**`FxEvent_OnRemoveFromWorld` 是一个零属性的“事件类型标记”类（class_id 206）：全库只有 3 个匿名叶子对象 `#81211` / `#111214` / `#111216`，没有字段、没有出边；它们只被 `TFxHandler.Event` 各引用一次，告诉 FxModule 的“事件→FX 动作”条目“这是实体离开世界那一档”。** 3 个对象分别接到 `#59032`（fx_fire）、`#108470`（fx_smoke）、`#108472`（fx_smoke_sound），三个 handler 的 `Action` 都是 **4**。它们属于两个共享 launcher：`#47341`（9 个 Fire_* 单位）与 `#102854`（11 个 Smoke_* 单位）。

| 问题 | 结论 |
|---|---|
| 它是什么 | 零属性事件标记对象；不是模块、不是枚举表、不是脚本/条件；事件类别只靠“指向哪个类的实例”编码 |
| 类 / 实例 | class_id **206**；**3 个对象** `81211, 111214, 111216`（全部 `top=False`、无 `ClassNameForDebug`/`_ShortDatabaseName`） |
| 声明属性 | **0**（`n.properties` 无 class_id=206 行）；每个实例实填属性 **0**。`key_fields: []` 即全覆盖 |
| 原始对象 | 8 字节 = `i32 206` + `u32 0xABABABAB` 结束符（`ce 00 00 00 ab ab ab ab`）；无隐藏字段 |
| 谁引用它 | **恰好 3 条入边**，全部是 `TFxHandler.Event`：`59032→81211`、`108470→111214`、`108472→111216`；各入度 1 |
| 它引用谁 | **0 条出边**（0 属性，纯叶子） |
| TFxHandler.Event 的 6 条 | **3 条→OnAddToWorld（205）+ 3 条→OnRemoveFromWorld（206）**；本类占 3 条 |
| 归属 | launcher `#47341`（FireFxController，9 单位，WorldIndex 7）与 `#102854`（SmokeFxController，11 单位，WorldIndex 8）；共 20 个 `TUniteDescriptor` |
| 配对 | OnRemove 3/3 ↔ `Action=4`；OnAdd 3/3 ↔ `Action=1`（原版唯一配对；1/4 的枚举语义未证） |
| 共享 | 3 个事件对象 **1:1 独占、零共享**；但 handler/launcher 被 9/11 单位共享 → 间接覆盖 9 / 11 / 11 |
| T-34 | 只间接可达 **#81211**（295 对象闭包），路径经 DeathExplosionAmmo/HE → Fire_Incendie #34434 → #47341 → #59032 → #81211；T-34 本体没有 FxModule |
| 报告覆盖 | `schema_reference.json` / `ndf_dictionary.json` **没有它的顶层条目**（365 类）——因为生成器只收录有声明属性的类；`schema_classes.json`（375 类）有它 |
| 最大坑 | 搜不到 ≠ 不存在；它不是模块；不是共享单例；原版配对不能当公开 enum 乱改；改共享 launcher 会波及 9/11 单位 |

## 1. Schema：0 个声明属性（不是漏抓）

- `FxEvent_OnRemoveFromWorld` 在 `n.classes` 的下标 = **206**；`n.properties` 中 `class_id=206` 的行数 = **0**；3 个实例的 `props` 长度都 = **0**。
- **没有继承属性**：NDF 没有继承（`docs/NDF_DATA_GRAMMAR.md` §1.3）；`n.properties` 也没有任何 class 206 的行，所以该类**完全无字段**。
- **没有** EventName / EventType / Conditions / Delay / Duration / Parameters / Fx / Action 等等字段；也没有 ClassNameForDebug、_ShortDatabaseName。事件种类由目标对象的**类身份**（206 vs 205）决定，由 `TFxHandler.Event` 的 ObjectReference 指向。
- 因此 **`key_fields` 为空数组就是覆盖“全部声明属性”**，不是档案缺项。编辑器应显示 0 个直属属性、0 个子模块。

### 1.1 为什么 `schema_reference` 搜不到它

| 报告 / 数据 | 类总数 | 是否含本类 | 说明 |
|---|---:|---|---|
| `data/reports/schema_classes.json` | 375 | ✅ | 按字母序两个 FxEvent 类排最前（positions 0、1） |
| `data/reports/schema_reference.json` | 365 | ❌ 无顶层键 | 全文只在 `TFxHandler.Event.samples` 出现 1 次：`"-> FxEvent_OnRemoveFromWorld"` |
| `data/reports/ndf_dictionary.json` | 365 | ❌ | 同样只收录有声明属性的类 |
| `data/ndf/everything.ndfbin`（`n.classes`） | 375 | ✅ | class_id 206；`n.classes.index(...) = 206` |
| `archive/shelved/bigmek_data/schema/class_schema.json` | — | ✅（旧审计） | `unique_objects_in_samples: 3, property_count: 0, properties: {}` |

原因（代码级）：`core/schema_reference.py:526–572` 的 `collect()` 先建立 `props_by_class`，然后**只遍历这个字典**；无声明属性的类不产生任何属性行，整类因此被跳过。`ndf_dictionary.json` 也是 365 类（同样只含非空属性）。这不是类不存在，也不是 3 个对象不存在——`n.objects` 里按 class_id=206 数得到 3 个。

全库的零属性类共 **10 个**（375 − 365 = 10）；只有 FxEvent 的两个类各 3 个实例，其它 8 个都是单例。详见 §10 的表。

### 1.2 原始序列化证据

3 个对象的原始字节（`n.objects` 的 `offset`）：

| 对象 | 文件内偏移 | 16 进制 | 长度 |
|---|---:|---|---:|
| `#81211` | `0xbf370e` | `ce 00 00 00 ab ab ab ab` | 8 B |
| `#111214` | `0x103060a` | `ce 00 00 00 ab ab ab ab` | 8 B |
| `#111216` | `0x103061a` | `ce 00 00 00 ab ab ab ab` | 8 B |

`0x000000ce` = class_id 206，`0xABABABAB` = 对象结束符（`ndf.END_MARK`）。读出 class_id 后立即是结束符——没有属性计数、没有 payload、没有隐藏字段。相邻位置也吻合：`#81210`（OnAdd）@`0xbf3706` 后紧接本类 `#81211` @`0xbf370e`；`#111213`→`#111214`→`#111215`→`#111216` 连续排列，各间隔 8 字节。

## 2. 三个实例全表

| # | 事件对象 | 入边（TFxHandler） | 所在 `Handlers[i]` | Fx（字符串下标） | Action | 所属 launcher | OnAdd 对偶（handler） | 间接单位 | T-34 |
|---:|---:|---|---|---|---:|---|---|---:|---|
| 1 | **81211** | `59032.Event` | `#47341.Handlers[1]` | `fx_fire`（19822） | **4** | 47341 · FireModuleFxLauncherDescriptor / FireFxController | #81210（#59031，Handlers[0]，Action 1） | 9 | ✅间接 |
| 2 | **111214** | `108470.Event` | `#102854.Handlers[1]` | `fx_smoke`（27843） | **4** | 102854 · SmokeModuleFxLauncherDescriptor / SmokeFxController | #111213（#108469，Handlers[0]，Action 1） | 11 | ❌ |
| 3 | **111216** | `108472.Event` | `#102854.Handlers[3]` | `fx_smoke_sound`（27844） | **4** | 102854 · SmokeModuleFxLauncherDescriptor / SmokeFxController | #111215（#108471，Handlers[2]，Action 1） | 11 | ❌ |

- 3 个都是 `props=[]`、`top=False`、没有 `ClassNameForDebug` / `_ShortDatabaseName`；`offset` 见 §1.2。
- 直接 `ObjectReference` 递归扫描（含 List / MapList / Map 展开）：3 个实例**各入度恰 1**，**出度 0**；没有任何其它类/字段引用它们。
- 同 launcher 同 Fx 的 OnAdd/OnRemove **严格成对**：Fire `[0]=OnAdd, [1]=OnRemove`；Smoke `[0]=OnAdd(fx_smoke), [1]=OnRemove(fx_smoke), [2]=OnAdd(fx_smoke_sound), [3]=OnRemove(fx_smoke_sound)`。**烟不是相邻成对**，必须按 Event 的类 + Action 找。

## 3. 引用拓扑

```text
9 × TUniteDescriptor（Fire_*，WorldIndex 7；FxModule 多在 Modules[5]，#115171 在 [4]）
        │ Modules['FxModule']
        ▼
TModuleFxLauncherDescriptor #47341  (_ShortDatabaseName='FireModuleFxLauncherDescriptor', top=True)
        │ ControllerName='FireFxController'；Position='Position'；Apparence='ApparenceModel'
        │ Handlers = [59031, 59032]
        ├── [0] TFxHandler #59031 {Event → #81210 OnAddToWorld(205), Fx='fx_fire', Action=1}
        └── [1] TFxHandler #59032 {Event → #81211 OnRemoveFromWorld(206), Fx='fx_fire', Action=4}  ← 本类

11 × TUniteDescriptor（Smoke_*，WorldIndex 8；FxModule 多在 Modules[5]，#115176 在 [4]）
        │ Modules['FxModule']
        ▼
TModuleFxLauncherDescriptor #102854  (_ShortDatabaseName='SmokeModuleFxLauncherDescriptor', top=True)
        │ ControllerName='SmokeFxController'；Position='Position'；Apparence='ApparenceModel'
        │ Handlers = [108469, 108470, 108471, 108472]
        ├── [0] TFxHandler #108469 {Event → #111213 OnAddToWorld(205), Fx='fx_smoke',        Action=1}
        ├── [1] TFxHandler #108470 {Event → #111214 OnRemoveFromWorld(206), Fx='fx_smoke',       Action=4}  ← 本类
        ├── [2] TFxHandler #108471 {Event → #111215 OnAddToWorld(205), Fx='fx_smoke_sound', Action=1}
        └── [3] TFxHandler #108472 {Event → #111216 OnRemoveFromWorld(206), Fx='fx_smoke_sound',Action=4}  ← 本类

本类节点（全部 0 属性、0 出边，入度 1）：
  #81211  ← 59032.Event          #111214 ← 108470.Event          #111216 ← 108472.Event
```

- **入边总数 = 3**；**TFxHandler.Event 全量 6 条**：3 条 → `FxEvent_OnAddToWorld`（#81210/#111213/#111215）+ 3 条 → 本类（#81211/#111214/#111216）。
- **出边 = 0**；没有任何 `TModuleSelector` 指向本类或 launcher（指向 launcher 的入边 20 条全部是 `TUniteDescriptor.Modules['FxModule']`），`TUniteAuSolDescriptor` 直接入边 0。
- 20 个单位互不重叠（Fire 9 + Smoke 11），全部是 `TUniteDescriptor`。每个事件的实际暴露量：`81211`→9 单位；`111214`→11；`111216`→11；合计 31 条 event–unit 间接关系。

## 4. 分布、共享与 T-34

### 4.1 9 个火焰单位（`#47341`）

| 单位 id | ClassNameForDebug | FxModule 下标 |
|---:|---|---:|
| 34434 | `Fire_Incendie` | 5 |
| 94570 | `Fire_NapalmLeger` | 5 |
| 94874 | `Fire_NapalmBuratino` | 5 |
| 95915 | `Fire_Napalm` | 5 |
| 100861 | `Fire_NapalmLourd` | 5 |
| 113261 | `Fire_FireTest1` | 5 |
| 113269 | `Fire_FireTest2` | 5 |
| 113283 | `Fire_FireTest3` | 5 |
| 115171 | `WargameFireForTestIA` | 4 |

`#81211` 是这 9 个单位共用的 `#47341.Handlers[1]` 指向的 OnRemove 事件对象。火主模板 `Fire_Incendie #34434` 的 `ApparenceModel` 模板 `#81209` 的 `Actions[["fx_fire"]] → TSequencingActionHappening #94140 → TActionCall #102856`（详见 TFxHandler 深档）。

### 4.2 11 个烟幕单位（`#102854`）

| 单位 id | ClassNameForDebug | FxModule 下标 |
|---:|---|---:|
| 94132 | `Smoke_Fumi152mm` | 5 |
| 94209 | `Smoke_Fumi122mm` | 5 |
| 94220 | `Smoke_Fumi120mm` | 5 |
| 94234 | `Smoke_Fumi203mm` | 5 |
| 94363 | `Smoke_Fumi60mm` | 5 |
| 94377 | `Smoke_Fumi105mm` | 5 |
| 94451 | `Smoke_Fumi155mm` | 5 |
| 95156 | `Smoke_Fumi81mm` | 5 |
| 96847 | `Smoke_Fumi107mm` | 5 |
| 113378 | `Smoke_FumiTest1` | 5 |
| 115176 | `WargameSmokeForTestIA` | 4 |

这 11 个单位共用的 `#102854.Handlers[1]` 指向 `#111214`（fx_smoke / Action 4），`Handlers[3]` 指向 `#111216`（fx_smoke_sound / Action 4）。模板 `#111212`（`Smoke_Fumi152mm`）的 `Actions`：`["fx_smoke"] → TSequencingActionHappening #111893`，`["fx_smoke_sound"] → TSoundHappening #108474`。

### 4.3 共享口径

| 层次 | 是否共享 | 说明 |
|---|---|---|
| 3 个事件对象 | **否** | 每个入度 1，1:1；不存在共享单例。3 个字节完全同构（同为 class 206、0 属性） |
| 3 个 handler | 否 | 每个只在 1 个 launcher 的 Handlers 中出现 1 次 |
| 2 个 launcher | **是** | `#47341` 被 9 个火单位共享；`#102854` 被 11 个烟单位共享；均 `top=True` |
| 单位 | 20 个互不重叠 | 每个单位只指向其中 1 个 launcher；无 `TModuleSelector`、无 `TUniteAuSolDescriptor` 直接引用 |
| 间接暴露 | 9 / 11 / 11 | `#81211` 9 个、`#111214` 11 个、`#111216` 11 个；共 31 条 event–unit 关系 |

### 4.4 T-34 可达性（仅间接、仅 #81211）

`Unit_T34_85M #19914` 的 **295 对象闭包**中有 `#81211`、`#59031`、`#59032`、`#47341`、`#34434`，但**不含** `#111214`、`#111216`。BFS 的一条父路径是：

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor，自身 25 个 Modules 槽无 FxModule)
  → DeathExplosionAmmo #20901 (TAmmunition, FireTriggeringProbability=0.1, FireDescriptor → #34434)
  → Fire_Incendie #34434 (TUniteDescriptor, WorldIndex 7)
  → Modules['FxModule'] #47341
  → Handlers[1] #59032
  → Event #81211   ← 本类
```

TFxHandler 深档另列 `HE #87906` 同样有 `FireDescriptor → #34434`、`FireTriggeringProbability=0.1`。`#111214`/`#111216` 需要 Smoke_* 实体，T-34 闭包内没有。

## 5. 典型样本

### 5.1 火：`Fire_Incendie #34434 → #47341 → #59032 → #81211`

| 层 | 对象 | 关键字段 / 值 |
|---|---|---|
| 单位 | `TUniteDescriptor #34434` | `ClassNameForDebug='Fire_Incendie'`，`_ShortDatabaseName='Descriptor_Fire_Incendie'`，`WorldIndex=7`，`Modules[5]` = `FxModule → #47341` |
| launcher | `TModuleFxLauncherDescriptor #47341` | `_ShortDatabaseName='FireModuleFxLauncherDescriptor'`，`ControllerName='FireFxController'`，`Handlers=[59031,59032]` |
| handler | `TFxHandler #59032` | `Event → #81211`，`Fx='fx_fire'`，`Action=4` |
| 事件 | **`FxEvent_OnRemoveFromWorld #81211`** | **0 属性**；仅此 1 条入边 |
| 动作下游 | 模板 #81209 | `Actions[["fx_fire"]] → TSequencingActionHappening #94140 → TActionCall #102856`（`TRAN[171] FX_Prod_Batiment_Base_Smoke_33_Call`）；是否因 Action 4 停止、以及具体停止效果未测 |

### 5.2 烟：`Smoke_Fumi152mm #94132 → #102854 → #108470/#108472 → #111214/#111216`

| 层 | 对象 | 关键字段 / 值 |
|---|---|---|
| 单位 | `TUniteDescriptor #94132` | `ClassNameForDebug='Smoke_Fumi152mm'`，`WorldIndex=8`，`Modules[5]` = `FxModule → #102854` |
| launcher | `TModuleFxLauncherDescriptor #102854` | `_ShortDatabaseName='SmokeModuleFxLauncherDescriptor'`，`ControllerName='SmokeFxController'`，`Handlers=[108469,108470,108471,108472]` |
| handler 1 | `TFxHandler #108470` | `Event → #111214`，`Fx='fx_smoke'`，`Action=4` |
| 事件 1 | **`FxEvent_OnRemoveFromWorld #111214`** | **0 属性**；仅此 1 条入边 |
| handler 2 | `TFxHandler #108472` | `Event → #111216`，`Fx='fx_smoke_sound'`，`Action=4` |
| 事件 2 | **`FxEvent_OnRemoveFromWorld #111216`** | **0 属性**；仅此 1 条入边 |
| 动作下游 | 模板 #111212 | `Actions[["fx_smoke"]] → TSequencingActionHappening #111893`；`Actions[["fx_smoke_sound"]] → TSoundHappening #108474`（`SFX_Looping_Smoke.wav` / `_LR.wav`，11 个烟模板共享） |

### 5.3 三个实例的“身份”对比

| 对象 | 入边 handler | Fx | Action | 同组 OnAdd 对象 | 直接覆盖单位数 |
|---|---|---:|---:|---:|---:|
| 81211 | 59032 · 47341.Handlers[1] | fx_fire | 4 | 81210 | 9 |
| 111214 | 108470 · 102854.Handlers[1] | fx_smoke | 4 | 111213 | 11 |
| 111216 | 108472 · 102854.Handlers[3] | fx_smoke_sound | 4 | 111215 | 11 |

## 6. 怎么用 / 怎么改

1. **找到它**：从 `TUniteDescriptor.Modules['FxModule']` 进到 launcher（或按 id 47341/102854 查），看 `Handlers` 里 `TFxHandler.Event` 的目标。别在单位 Modules 里找本类：它不是模块；本库指向这两个 launcher 的 20 条入边全是 `TUniteDescriptor`。
2. **能改什么**：本类 0 字段，**不能填 / 改属性**。事件语义只能通过换 `TFxHandler.Event` 的目标（class 206 ↔ 205）或改消费方（`Event` / `Fx` / `Action` / `Handlers`）来改。原版 OnRemove 3/3 配 `Action=4`、OnAdd 3/3 配 `Action=1`；枚举未证，不要臆改。`Fx` 是单位 `TDepictionTemplate.Actions` 的 1 段 key（20/20 同名），只改 Fx 而模板没有同名 key 预期无效果（未测）。
3. **只改一个单位（最小克隆）**：clone 目标 `TUniteDescriptor` → clone 它的 FxModule launcher（#47341 / #102854 是 9/11 单位共享的，不能原地改）→ clone 要改的 `TFxHandler`（如 #108470）→ clone 它的零属性 event（如 #111214；保持 1:1，不要复用）→ 新 handler.Event 指向新 event → launcher.Handlers 换好 → U′.Modules['FxModule'] 指向 L′。零属性对象没有名字字段，只能按新 id 找。
4. **删除 / 停用 OnRemove**：从 clone launcher 的 `Handlers` 删除对应 handler（如 #108470 的 clone，或 #108472 的 clone），或改其 `Event` / `Action`。行为未测（EOR-T1/T2）；预期是让对应特效/循环声在实体移除时不被停止。不要为解决这个问题改原共享 launcher。
5. **新建事件对象**：原版只有 3 个、全库 0 例共享；如需可 clone 已有的 0 属性对象，或按 8 字节序列化（`class_id=206` + `0xABABABAB`）。现成编辑器/工具是否支持零属性对象克隆未证（EOR-T3）；**不要**添加未声明字段（NDF 严格 schema）。
6. **编辑器 / KB 提示**：对象页应当把它显示成“0 直属属性、0 子模块”的叶子，并允许从 `TFxHandler.Event` 点进来；如果页面只按 `schema_reference` 建表，本类不会出现——需要按 class_id=206（或 `schema_classes`）特殊支持。

## 7. 坑（Pitfalls）

1. **零属性 ≠ 缺数据**：`n.properties` 无 class_id=206 行，3 个实例各 0 属性；`schema_reference` / `ndf_dictionary` 的 365 类列表没有它是生成器只遍历有声明属性的类所致，`schema_classes` / 全量 `n.classes` 有它（class_id 206）。别把搜不到当不存在，也别给它硬加字段。
2. **不是模块，不能挂到单位 Modules**：`TModuleFxLauncherDescriptor` 才是 `Modules['FxModule']` 的值；本类只是 `TFxHandler.Event` 的叶子目标。T-34 的 25 个直属 Modules 槽没有 FxModule。
3. **3 个实例不是共享单例**：原版 1:1（每个 handler 独占 1 个事件对象，入度 1），3 个都匿名非顶层。不要为省对象让两个 handler 共用一个（未测）；替换/克隆后要更新 Event 指针，不要留下无人引用的孤儿。
4. **共享放大**：handler 挂在 launcher #47341 / #102854 上，分别影响 9 / 11 个 `TUniteDescriptor`；三个 OnRemove handler 间接覆盖 9 / 11 / 11 个单位。原地改任何 handler / launcher 会连环影响全部；单改先 clone 整链。
5. **Event 与 Action 的配对是数据事实，不是公开枚举**：原版 OnRemove 3/3 = Action 4、OnAdd 3/3 = Action 1；不要写 2/3/5，也不要把 4 当秒数/次数。把 Event 改成 OnAdd 而 Action 仍 4 会发生什么未知（EOR-T2）。
6. **索引不等于配对**：烟 launcher 的 `Handlers=[onAddVisual, onRemoveVisual, onAddSound, onRemoveSound]`；本类实例在 `[1]` 与 `[3]`，不是相邻/成对下标。必须按 Event 的类 + Action 找。
7. **RTTI 有、NDF 没有**：RTTI 里另有 `FxEvent_MissileStopPropulsion` / `FxEvent_MissileCollided`，但 NDF 主库没有它们的类声明/实例；不要凭 RTTI 名字在 NDF 里引用。RTTI 也没有给本类注册字段的证据，NDF 0 字段就是全部。
8. **没有隐藏 payload**：原始对象只有 8 字节（`ce 00 00 00 ab ab ab ab`）；任何声称本类带“事件名 / 条件 / 延迟”的说法都不成立。TFxHandler 的 `Parameters` / `Delay` 是 RTTI 运行时字段，不在本类，也不在 NDF。
9. **T-34 只是间接**：295 对象闭包里有 `#81211`（经 DeathExplosionAmmo #20901 → Fire_Incendie #34434 → #47341 → #59032 → #81211），不含另外两个；别把闭包可达当成 T-34 自带 FxModule。
10. **删除 OnRemove handler 的后果未测**：可能让循环烟声/粒子在实体移除后残留到自身寿命（EOR-T1）。不要在没有回滚/截图对照的情况下给共享 launcher 做删除。
11. **报告 / 编辑器缺口**：`schema_reference` 无顶层条目，若对象页 / KB 只按该表生成会看不到本类；需要按 class_id=206 或 `n.classes` 特别支持。

## 8. 测试规格（全部 `not_run`，由 lead 的统一测试通道执行）

### EOR-T1 · P1 · 删 OnRemove handler 后，实体移除时是否仍停止

- **状态**：`not_run`
- **做什么**：基于克隆烟链（`Smoke_Fumi60mm #94363` → clone launcher L′ 自 `#102854`；`U′.Modules['FxModule']=L′`；保留 `ApparenceModel → … → TDepictionTemplate`）。A=基线；B=从 `L′.Handlers` 删除 `fx_smoke` 的 OnRemove handler（`#108470` 的 clone）；C=删除 `fx_smoke_sound` 的 OnRemove handler（`#108472` 的 clone）。发烟并等烟自然结束或强制移除实体，用慢放 + 录音比较视觉/循环声停止时刻。
- **预期 / 判据**：若本类是“世界移除时的停止”事件：B 的烟视觉仍在移除时不停/残留到 TTL，C 的循环声不随移除停；A 正常。若 B/C 与 A 相同 → OnRemove 不是唯一停因，或引擎另有清理。

### EOR-T2 · P1 · 零属性事件对象的身份与类别可替换性

- **状态**：`not_run`
- **做什么**：在克隆烟链上只改 OnRemove handler 的 `Event` 指针（Fx/Action 不动，Action=4）。A=基线 `#111214`；B=改指另一个现有 OnRemove 对象 `#111216`（class 206，原本给 fx_smoke_sound）；C=改指新 clone 的零属性 OnRemove 对象；D=改指 OnAdd 对象 `#111213`（class 205）。比较发烟→移除时的视觉/循环声；另在火链上用 `#81211` 对 `#81210` 做同类对照。
- **预期 / 判据**：若引擎只看目标 class：B/C 与 A 行为相同；若对象身份必须专属：B/C 异常。D 若行为与 A 相同 → Event 类别可能不参与判断（只看 Action）；D 若不再在移除时停止 → Event class 决定事件通道。

### EOR-T3 · P2 · 零属性事件对象的克隆/新建与写回

- **状态**：`not_run`
- **做什么**：在克隆链中按本库读到的最短序列化 `i32 206 + u32 0xABABABAB`（8 字节）新建一个 `FxEvent_OnRemoveFromWorld` 对象（分配新 id），让 clone handler.Event 指向它；重新打包/读回，确认 NDF 校验通过、loader/编辑器能看到 0 属性对象，再发烟看 OnRemove 行为是否同基线。
- **预期 / 判据**：若通过且行为同基线，说明零属性事件可按 8 字节对象安全克隆；若编辑器/loader 拒绝或对象被丢弃，记录工具缺口；不要因此绕过严格 schema 给对象写未声明字段。

## 9. 不确定项（Open Questions）

1. **确切触发时机与作用域**：OnRemoveFromWorld 具体指单位被摧毁、实体卸载、烟雾/火实体模块寿命结束、还是地图卸载？是每个 `TUniteDescriptor` 触发一次，还是每个 `TModuleFxLauncherInstance` / 共享 handler 都广播？没有运行时源码或实测。
2. **Action 4 / 1 的枚举语义**：是否 Start/Stop？`Event=OnRemove` 与 `Action=4` 是强绑定，还是引擎只按 Action 执行、Event 只做通道过滤？改 Event 为 OnAdd（保持 Action=4）或 Action 改为 1（保持 OnRemove）的行为未知（EOR-T2）。
3. **为什么 1:1 独占 0 属性对象**：是导出器为每个 handler 生成一个实例，还是运行时依赖对象身份/每对象事件订阅状态？三个同构对象是否可以安全互换或共用一个？EOR-T2 可判。
4. **零属性对象的写回/克隆性**：lead 的写入通道能否新增 class 206 的 8 字节对象、对象式编辑器是否显示并允许重新指向？只按 `schema_reference` 建对象页会漏掉本类（本库 10 个零属性类都受影响）；EOR-T3。
5. **RTTI 的 `TModuleFxLauncherEvent` 与 FxEvent_\* 的关系**（是否事件回调基类/继承/虚函数）未解析；`FxEvent_MissileStopPropulsion` / `FxEvent_MissileCollided` 只在 RTTI，NDF 主库无类/无实例，是否属于其他 NDF/pack 或旧版本？
6. **删除 OnRemove handler 或从 Handlers 数组移除 handler 后**，烟/火/循环声会残留到自然寿命、永不停止，还是引擎另有清理？未测（EOR-T1）。
7. **三个对象均 `top=False`、无名字**；除 NDF ObjectReference 之外，是否有引擎内运行期结构（事件表、字符串、脚本）引用本类？RTTI 只证实类型名存在。
8. **T-34 闭包里只有 #81211**；其 HE #87906 / DeathExplosionAmmo #20901 的 `FireTriggeringProbability=0.1` 是否在实战触发 Fire_Incendie 的 FxModule 并走到本类的 OnRemove，依赖 TFxHandler 的 FXH-T5 实测。

## 10. 证据与来源

### 10.1 关键计数（全量只读复算）

- **库**：`data/ndf/everything.ndfbin`，375 类 / 1,996 属性 / 126,019 对象。
- **本类**：`classes.index('FxEvent_OnRemoveFromWorld')=206`；class_id 206 对象恰 3 个 `[81211, 111214, 111216]`；`n.properties` 无 class_id=206 行；3 个实例 `props=[]`、`top=False`、无 `ClassNameForDebug` / `_ShortDatabaseName`；`n.objects` 中对象偏移分别为 `0xbf370e / 0x103060a / 0x103061a`，字节均为 `ce 00 00 00 ab ab ab ab`。
- **入边 / 出边**：全库 ObjectReference 递归扫描（List / MapList / Map 展开）：3 个实例 **入度各 1、出度 0**；入边恰 3 条 `59032.Event→81211`、`108470.Event→111214`、`108472.Event→111216`。
- **handler 值**：`59032 {Event:#81211, Fx:'fx_fire'(19822), Action:4}`、`108470 {Event:#111214, Fx:'fx_smoke'(27843), Action:4}`、`108472 {Event:#111216, Fx:'fx_smoke_sound'(27844), Action:4}`；launcher 入口 `#47341.Handlers[1]`、`#102854.Handlers[1]`、`#102854.Handlers[3]`。
- **launcher**：`#47341`（FireModuleFxLauncherDescriptor / FireFxController，Handlers `[59031,59032]`，`top=True`，9 条单位入边，WorldIndex 7）；`#102854`（SmokeModuleFxLauncherDescriptor / SmokeFxController，Handlers `[108469,108470,108471,108472]`，`top=True`，11 条单位入边，WorldIndex 8）。`TModuleSelector` 0 条、`TUniteAuSolDescriptor` 0 条；20 个单位无重叠。
- **OnAdd 对照**：class 205 有 3 个对象 `[81210,111213,111215]`，0 属性、0 出边、各入度 1（59031 / 108469 / 108471.Event）；`TFxHandler.Event` 全量 6 条 = 3 条 OnAdd + 3 条 OnRemove；OnAdd 3/3 Action=1，OnRemove 3/3 Action=4。
- **T-34**：从 `Unit_T34_85M #19914` 全引用 BFS = 295 对象；含 `81211`（`#19914→#20901 TAmmunition→#34434 Fire_Incendie→#47341→Handlers[1] #59032→Event #81211`）、`59031/59032/47341/34434`；不含 `111214/111216`；T-34 的 25 个 Modules 槽无 `FxModule`。
- **零属性类普查**（`n.properties` 按 class_id 分组后无行的类）：

| class_id | 类 | 对象数 | top 对象数 |
|---:|---|---:|---:|
| 8 | `TWargameResourcesAccesser` | 1 | 1 |
| 56 | `TDebugDepictionSelector` | 1 | 1 |
| 157 | `TCosmeticSetToPoseOperatorDesc` | 1 | 1 |
| 167 | `TUnitIdleManagerArtillerieAutoMoteurDescriptor` | 1 | 1 |
| 205 | `FxEvent_OnAddToWorld` | 3 | 0 |
| **206** | **`FxEvent_OnRemoveFromWorld`** | **3** | **0** |
| 237 | `TMissileCarriageConnoisseurHandler` | 1 | 1 |
| 247 | `TLabelTransformScaleAsInterface` | 1 | 0 |
| 349 | `TSequenceCondition_CmdInDeck` | 1 | 1 |
| 365 | `TBaseClass` | 1 | 1 |

- **报告缺口**：`schema_reference.json` 365 个顶层条目无本类；全文只在 `TFxHandler.Event.samples` 出现 1 次；`ndf_dictionary.json` 365 类无；`schema_classes.json` 375 类有（positions 0/1）。`core/schema_reference.py:526–572` 的 `collect()` 只遍历 `props_by_class`。旧 bigmek 审计 `class_schema.json → FxEvent_OnRemoveFromWorld` = `{unique_objects_in_samples: 3, property_count: 0, properties: {}}`。
- **RTTI / EXE**：`re_rtti.txt:7277` 为 `.?AVFxEvent_OnRemoveFromWorld@IA@Eugen@@`（同区 7271 `TModuleFxLauncherEvent`、7273 `TFxHandler`、7276 `FxEvent_OnAddToWorld`、7278/7279 `FxEvent_Missile*`）；`WarGame3.exe.orig` 命中本类名偏移 `0x15abaf8`、`0x1ab7cf0`。RTTI 名不等于字段注册；NDF 本类 0 属性。

### 10.2 来源

- [`docs/modules/DEEP_PLAN.md`](../DEEP_PLAN.md) §2（深度档案格式与验收标准）
- [`data/reports/schema_classes.json`](../../../data/reports/schema_classes.json)（375 类，含 FxEvent 两个类）；[`data/reports/schema_reference.json`](../../../data/reports/schema_reference.json) → `TFxHandler`（`objects: 6`、`Event` samples 含 `-> FxEvent_OnAddToWorld` / `-> FxEvent_OnRemoveFromWorld`；**本类自身无条目**）；[`data/reports/ndf_dictionary.json`](../../../data/reports/ndf_dictionary.json)（365 类）
- [`docs/UNIT_SCHEMA.md`](../../UNIT_SCHEMA.md):421（`TFxHandler | 6 | 3 | Action, Event, Fx`）；[`docs/NDF_DATA_GRAMMAR.md`](../../NDF_DATA_GRAMMAR.md)（无继承、严格 schema、ObjectReference 语法）；[`docs/modules/00-overview.md`](../00-overview.md) 与 [`docs/modules/03-visual.md`](../03-visual.md)（grep `FxEvent` / `OnRemoveFromWorld` 0 命中，无本类专条）
- [`docs/modules/deep/TFxHandler.md`](TFxHandler.md) 与 [`data/modules/deep/TFxHandler.json`](../../../data/modules/deep/TFxHandler.json)（6 handlers、3+3 Event、2 launchers、20 units、Action 1/4 配对、Fx token 对照、T-34 间接路径）
- [`docs/modules/deep/TSmokeModuleDescriptor.md`](TSmokeModuleDescriptor.md):303–306（烟 handlers `#108469..#108472` 的 OnAdd/OnRemove 对照）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:112`（`FxModule | TModuleFxLauncherDescriptor | 20 | 烟雾/火焰实体的特效驱动`）、`:228`（烟 = SmokeDescriptor → Smoke_Fumi* + SmokeModule + FxModule）；`README.md:176`；`logs/2026-12-05/smoke-trial-0.4.0/NOTES.md:15`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`（读过全文 2,322 字符；只讲粒子/发射/武器特效参数，无 FxEvent/TFxHandler 条目）
- `archive/shelved/reverse_engineering/re_rtti.txt:7271–7279`；`data/orig/WarGame3.exe.orig` 字符串偏移 `0x15abaf8`、`0x1ab7cf0`
- `archive/shelved/bigmek_data/schema/class_schema.json` → `FxEvent_OnRemoveFromWorld`（`property_count: 0, unique_objects_in_samples: 3`）
- Web 检索 2026-12-22：`"FxEvent_OnRemoveFromWorld"` / `"FxEvent_OnAddToWorld" Wargame` / `"TFxHandler" "FxEvent"` ——无 WGRD 相关命中（结果均为其他引擎/项目的通用 OnRemoveFromWorld 文本）
- 自检脚本（`%TEMP%`，只读）：`core/ndf.py` + `core/ndf_explore.py` 全量扫描；未改 NDF、未启动游戏
