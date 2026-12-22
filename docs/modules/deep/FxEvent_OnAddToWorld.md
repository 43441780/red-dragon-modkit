# FxEvent_OnAddToWorld · 特效事件·加入世界

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-fxeventadd` · 状态 **needs_test** · 置信度 **确定**（结构/计数）/ 运行时语义为高置信推断
> 数据：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65…9dc2c8`，375 类 / 1,996 属性 / 126,019 对象）+ `data/reports/schema_reference.json` + 只读 EXE/RTTI + 旧档。**未启动游戏、未改 NDF。**
> 机器可读版：[`data/modules/deep/FxEvent_OnAddToWorld.json`](../../../data/modules/deep/FxEvent_OnAddToWorld.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`

## 0. 一句话 + 速览

**`FxEvent_OnAddToWorld` 是挂在 `TFxHandler.Event` 上的空事件标记对象**：NDF 里它声明 **0 个属性**，只有 3 个实例（`#81210` / `#111213` / `#111215`），各自只被 1 个“OnAdd”的 `TFxHandler` 引用（`#59031` `fx_fire`、`#108469` `fx_smoke`、`#108471` `fx_smoke_sound`，Action 全为 **1**）。它表示“实体加入世界时触发某个 FX 动作”；类本身没有可填字段，改事件只能改引用它的 `TFxHandler.Event` 指针。

| 问题 | 结论 |
|---|---|
| 它是什么 | `TFxHandler.Event` 的**事件类型标记对象**（0 属性、无名字、`top=False`、叶子）；C++/RTTI 类名 `FxEvent_OnAddToWorld@IA@Eugen` |
| 实例 / 声明属性 | **3 个对象**（`#81210` / `#111213` / `#111215`）；**0 个声明属性**（PROP 表 `class_id=205` 0 行，3 个实例 `props=[]`） |
| 谁引用它 | 仅 `TFxHandler.Event`（prop 1069，ObjectReference）3 条：`#59031`→`#81210`、`#108469`→`#111213`、`#108471`→`#111215`；每个事件入度 1，无其它父 |
| 它引用谁 | **0 条出边**（声明 0 属性；纯叶子） |
| 归属 | 3 个 host handler → 2 个共享 `TModuleFxLauncherDescriptor`：`#47341`（9 个 `Fire_*` 单位）+ `#102854`（11 个 `Smoke_*` 单位） |
| 配对 | 同类 `FxEvent_OnRemoveFromWorld`（类 206，`#81211`/`#111214`/`#111216`）在 OnRemove handler 上；**OnAdd→Action 1（3/3）、OnRemove→Action 4（3/3）** |
| 共享 | 事件对象 **3/3 独占**（每个 1 个 handler）；launcher 共享 9 / 11 个单位；`#111213` 与 `#111215` 祖先集只差它们各自的 handler+event |
| T-34 | 闭包 295 对象里**仅有 `#81210`**（经 DeathExplosionAmmo/HE→`Fire_Incendie #34434`→`#47341`→`#59031`）；不含 `#111213`/`#111215`；T-34 本体无 `FxModule` 槽 |
| 祖先范围 | 3 个 OnAdd 事件的单位祖先并集 **2,223** = 2,203 `TUniteAuSolDescriptor` + 20 `TUniteDescriptor`（与旧档 `units_using 2223` 吻合）；直接 FxModule 持有者仍只是 9+11 |
| ⚠ Schema 坑 | **`schema_reference.json` 没有本类条目**、`UNIT_SCHEMA.md` 也没有 → 因为生成器只遍历“有属性声明”的类；375−365=10 个 0 属性类全缺。**类仍然真实存在**：CLAS[205]、3 对象、`schema_classes.json` 有它 |
| top / 克隆坑 | 原版 3 个 `top=False`、无名字；`core/ndf_build.clone_object` 克隆后新对象 `top=True`（被追加进 TOPO）；是否有影响未测 |

## 1. Schema 与数据

### 1.1 为什么 `schema_reference.json` 里搜不到它（重要）

- `data/reports/schema_reference.json` 是 **365 个键**的 dict（`{ClassName: {objects, props}}`），**没有** `FxEvent_OnAddToWorld` 条目，也没有 `FxEvent_OnRemoveFromWorld`。
- 原因：`core/schema_reference.py:526–572` 的 `collect()` 只遍历 `props_by_class`（PROP 表里有属性声明的类）。**375 类 − 365 条 = 10 个 0 属性类**，这 10 个恰好就是 schema_reference 缺失的 10 个：
  `FxEvent_OnAddToWorld`、`FxEvent_OnRemoveFromWorld`、`TBaseClass`、`TCosmeticSetToPoseOperatorDesc`、`TDebugDepictionSelector`、`TLabelTransformScaleAsInterface`、`TMissileCarriageConnoisseurHandler`、`TSequenceCondition_CmdInDeck`、`TUnitIdleManagerArtillerieAutoMoteurDescriptor`、`TWargameResourcesAccesser`。
- `docs/UNIT_SCHEMA.md` 同一来源，也没有本类行（只有 `:421` 的 `TFxHandler | 6 | 3 | Action, Event, Fx`）。
- 但类真实存在：
  - `data/reports/schema_classes.json` 的 375 名单含 `FxEvent_OnAddToWorld`；
  - 直接解析 `data/ndf/everything.ndfbin`：`n.classes[205] == 'FxEvent_OnAddToWorld'`；
  - 3 个对象 `#81210 / #111213 / #111215`。
- 旧资料一致：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:262` 记 `FxEvent_OnAddToWorld | 3 | 2223 | 0 | share_optional`；`archive/shelved/bigmek_data/schema/class_schema_all.json:5–14` 记 `objects 3 / property_count 0`。
- 同型先例：`docs/modules/deep/TLabelTransformationComposition.md:110` 也记过“0 属性类不在 schema_reference/UNIT_SCHEMA，但 NDF 里有对象且被引用”。

### 1.2 类与 3 个实例

- 类 id / 列表索引 **205**；相邻：`TSmokeModuleDescriptor=204`、`FxEvent_OnAddToWorld=205`、`FxEvent_OnRemoveFromWorld=206`、`TMissileCarriageSubDepictionMissileInfo=207`。
- **声明属性 0**：PROP 表里 `class_id=205` 的行数 = 0；3 个实例各 `props=[]`。
- 每个对象的 OBJE 记录只有 **8 字节**：`cd000000abababab`（class_id 205 + END_MARK）；没有 `ClassNameForDebug` / `_ShortDatabaseName`，无任何字符串。
- 全部 **`top=False`**（3/3 不在 TOPO 集合）；无出边。

| # | 事件对象 id | OBJE offset | 引用它的 `TFxHandler` | `Fx` | `Action` | 所属 launcher | `Handlers` 下标 | 直接 FxModule 单位数 | T-34 可达 |
|---:|---:|---:|---:|---|---:|---:|---:|---:|---|
| 1 | **81210** | 12531462 | 59031 | `fx_fire` | **1** | `#47341` FireModuleFxLauncherDescriptor | 0 | 9 | ✅ |
| 2 | **111213** | 16975362 | 108469 | `fx_smoke` | **1** | `#102854` SmokeModuleFxLauncherDescriptor | 0 | 11 | — |
| 3 | **111215** | 16975378 | 108471 | `fx_smoke_sound` | **1** | `#102854` SmokeModuleFxLauncherDescriptor | 2 | 11 | — |

- 3 个 host handler 都满足：`Event` = 上表事件（ObjectReference）、`Fx` 是非空 TableString、`Action=1`。
- 事件对象与 handler **1:1**：每个事件对象只被 1 个 handler 引用（直接入度 1）。

### 1.3 与 `FxEvent_OnRemoveFromWorld` / `Action` 的配对

全库 6 个 `TFxHandler` 的 `(Event 类, Action, Fx)` 组合正好 6 种，**无例外**：

| Fx | OnAddToWorld 事件 → handler（Action） | OnRemoveFromWorld 事件 → handler（Action） | launcher |
|---|---|---|---:|
| `fx_fire` | `#81210` → `#59031` (**1**) | `#81211` → `#59032` (**4**) | 47341 |
| `fx_smoke` | `#111213` → `#108469` (**1**) | `#111214` → `#108470` (**4**) | 102854 |
| `fx_smoke_sound` | `#111215` → `#108471` (**1**) | `#111216` → `#108472` (**4**) | 102854 |

- 也就是说：**事件对象本身不带数字**；“开始/停止”的数值在引用方 `TFxHandler.Action`（OnAdd=1、OnRemove=4，3/3 对）。
- 对侧类 `FxEvent_OnRemoveFromWorld`（类 206）有 3 个实例：`#81211`、`#111214`、`#111216`；同样是 0 属性、`top=False`、每例入度 1。
- 注意 4 个烟事件的 id 顺序是 `#111213 Add`、`#111214 Remove`、`#111215 Add`、`#111216 Remove`，**不是按 Add 全在前/Remove 全在后**；按 `Event` 类 + `Action` 读，不按 id 顺序猜。

### 1.4 引用拓扑

```text
9 × TUniteDescriptor (Fire_*, WorldIndex 7)
        ──Modules['FxModule']──► TModuleFxLauncherDescriptor #47341 (FireFxController)
              ──Handlers[0]──► TFxHandler #59031 (Fx='fx_fire', Action=1)
                    ──Event──► FxEvent_OnAddToWorld #81210   (本类，叶子)

11 × TUniteDescriptor (Smoke_*, WorldIndex 8)
        ──Modules['FxModule']──► TModuleFxLauncherDescriptor #102854 (SmokeFxController)
              ├ Handlers[0] ─► TFxHandler #108469 (Fx='fx_smoke',       Action=1) ─Event─► #111213
              ├ Handlers[1] ─► TFxHandler #108470 (Fx='fx_smoke',       Action=4) ─Event─► #111214 (OnRemove)
              ├ Handlers[2] ─► TFxHandler #108471 (Fx='fx_smoke_sound', Action=1) ─Event─► #111215
              └ Handlers[3] ─► TFxHandler #108472 (Fx='fx_smoke_sound', Action=4) ─Event─► #111216 (OnRemove)
```

- 全库 ObjectReference 递归扫描（List / MapList / Map 展开）：指向这 3 个事件的入边 **恰 3 条**，全部来自 `TFxHandler.Event`；出边 **0 条**。
- 没有 `TModuleSelector`，也没有其它类/字段指向这 3 个事件对象。
- 祖先闭包（反走全部引用，**包含自身**）：`#81210` **12,141** 个对象；`#111213` **3,317**；`#111215` **3,317**。并集 2,223 个单位 = 2,203 `TUniteAuSolDescriptor` + 20 `TUniteDescriptor`（另含 `TLimitationPerUnit` 3,825、`TWargameNationDeck` 934、`TAmmunition` 574 等）。
  - 2,223 与旧档 `units_using=2223` 逐字吻合；它是**祖先并集**，不是“直接拥有”。
  - `#111213` 与 `#111215` 的祖先集只差 `{108469, 108471, 111213, 111215}`（各自 handler+event），其余共享同一 launcher 祖先。

## 2. 它在哪里起作用：2 个 launcher → 20 个单位

### 2.1 两个 `TModuleFxLauncherDescriptor`

| launcher | `_ShortDatabaseName` | `ControllerName` | `Handlers` | `Position` | `Apparence` | 直接单位数 |
|---:|---|---|---|---|---:|---:|
| **47341** | `FireModuleFxLauncherDescriptor` | `FireFxController` | `[59031, 59032]` | `'Position'` | `'ApparenceModel'` | 9 |
| **102854** | `SmokeModuleFxLauncherDescriptor` | `SmokeFxController` | `[108469, 108470, 108471, 108472]` | `'Position'` | `'ApparenceModel'` | 11 |

- 两个 launcher 都 `top=True`；20 条直接入边全部是 `TUniteDescriptor.Modules['FxModule']`（0 个 TModuleSelector、0 个 TUniteAuSolDescriptor）。
- **`#81210` 对应 `#47341` 的 `Handlers[0]`；`#111213` 对 `#102854` 的 `Handlers[0]`；`#111215` 对 `#102854` 的 `Handlers[2]`。**

### 2.2 20 个直接 FxModule 单位

**`#47341`（WorldIndex 7，9 个）**：`34434 Fire_Incendie`、`94570 Fire_NapalmLeger`、`94874 Fire_NapalmBuratino`、`95915 Fire_Napalm`、`100861 Fire_NapalmLourd`、`113261 Fire_FireTest1`、`113269 Fire_FireTest2`、`113283 Fire_FireTest3`、`115171 WargameFireForTestIA`。

**`#102854`（WorldIndex 8，11 个）**：`94132 Smoke_Fumi152mm`、`94209 Smoke_Fumi122mm`、`94220 Smoke_Fumi120mm`、`94234 Smoke_Fumi203mm`、`94363 Smoke_Fumi60mm`、`94377 Smoke_Fumi105mm`、`94451 Smoke_Fumi155mm`、`95156 Smoke_Fumi81mm`、`96847 Smoke_Fumi107mm`、`113378 Smoke_FumiTest1`、`115176 WargameSmokeForTestIA`。

- 烟事件有**第 12 个 `TUniteDescriptor` 祖先**：`#115171 WargameFireForTestIA` → `Modules` → `#115174 TFireModuleDescriptor` → `SmokeDescriptor` → `#115176 WargameSmokeForTestIA` → `Modules['FxModule']` → `#102854` → `#108469` → `#111213`。它是间接祖先，不是 `#102854` 的直接持有者（`#115171` 自己的 `FxModule` 是 `#47341`）。
- 祖先里还有 2,203 个 `TUniteAuSolDescriptor`（经弹药→`Fire_Incendie` / `SmokeDescriptor` 等间接到达），不要当作直接拥有者。

### 2.3 T-34 可达性（间接）

`Unit_T34_85M #19914` 的 **295 对象闭包**含 `#81210`（与 `#81211`），**不含** `#111213`/`#111215`：

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
  ├─ DeathExplosionAmmo #20901 (TAmmunition) ─ FireDescriptor → Fire_Incendie #34434
  └─ HE #87906 (TAmmunition) ───────────────── FireDescriptor → Fire_Incendie #34434
        Fire_Incendie #34434 (TUniteDescriptor, WorldIndex 7)
          └─ Modules['FxModule'] #47341 → Handlers[0] #59031 → Event #81210 (FxEvent_OnAddToWorld)
```

T-34 本体**没有** `FxModule` 槽；别把“闭包可达”说成 T-34 自带事件对象。

### 2.4 下游的 Fx 落点（摘要，详见 TFxHandler 深档）

| OnAdd 事件 | Fx token | TDepictionTemplate.Actions 同名 key 的模板 | 下游 |
|---|---|---|---|
| `#81210` | `fx_fire` | 9 个火模板（每模板仅 1 条 `["fx_fire"]`） | `TSequencingActionHappening` → `TActionCall` `TRAN[171] FX_Prod_Batiment_Base_Smoke_33_Call`；`NamedParams` 3 键（parRadius/parHeight/parDensity） |
| `#111213` | `fx_smoke` | 11 个烟模板（每模板 2 条 key） | `TSequencingActionHappening` → `TActionCall` `TRAN[186] FX_Tir_ObusHE`；3 个 NamedParams |
| `#111215` | `fx_smoke_sound` | 11 个烟模板 | `TSoundHappening #108474`（11 模板共享）→ SoundDesc → `SFX_Looping_Smoke.wav` / `_LR.wav` |

- 事件对象不存 token；`fx_*` 在引用它的 `TFxHandler.Fx` 里（TableString），再按 `TDepictionTemplate.Actions` 的 1 段 key 解析（20/20 同名，高置信推断，见 TFxHandler §3、FXH-T1）。
- **本类只决定“时刻”，`Fx`（哪个动作）和 `Action`（1/4）都在 handler 上。**

## 3. 运行时旁证（RTTI / EXE / 其它层）

- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：
  - `7276` `.?AVFxEvent_OnAddToWorld@IA@Eugen@@`
  - `7277` `FxEvent_OnRemoveFromWorld@IA@Eugen`、`7278` `FxEvent_MissileStopPropulsion@IA@Eugen`、`7279` `FxEvent_MissileCollided@IA@Eugen`
  - `7271` `TModuleFxLauncherEvent@IA@Eugen`（疑似事件基类/关联类，**NDF 没有这个类**）；`7288` `TPropertyFastAndDumbReadWriteField<refptr<TModuleFxLauncherEvent>>`
  - `7273` `TFxHandler@IA@Eugen`；`7274` `TModuleFxLauncherDescriptor@IA@Eugen`；`7285` `TModuleFxLauncherInstance@IA@Eugen`
- EXE 字符串（`data/orig/WarGame3.exe.orig`）：`0x15abac8` 起 `TModuleFxLauncherEvent`；`0x15abae0` `FxEvent_OnAddToWorld`；`0x15abaf8` `FxEvent_OnRemoveFromWorld`；`0x15abb14` `FxEvent_MissileStopPropulsion`；`0x15abb34` `FxEvent_MissileCollided`（各出现 2 次）。`TFxHandler` 反射注册里 `Event` 在偏移 `0xC`。
- **NDF 只有 205/206 两个 FxEvent 类**：`FxEvent_MissileStopPropulsion`、`FxEvent_MissileCollided` 在 NDF 无类无实例，不能在本库引用。
- **全包扫描**：用 `core/edat.py` 对 `data/orig/_ndfL_131544.orig` 的 **2,664 个 ndfbin** 逐个 `ndf.Ndf` 解析（0 失败，约 10.4 s）：**只有** `pc\ndf\patchable\gfx\everything.ndfbin` 声明 `FxEvent_OnAddToWorld` / `FxEvent_OnRemoveFromWorld` / `TFxHandler` / `TModuleFxLauncherDescriptor`。另抽 `gamefx.ndfbin`（95 类 / 7,411 对象）、`vfx_bank.ndfbin`（108 / 4,665）、`fxsystem.ndfbin`（6 / 6）均无 FxEvent 类或 `FxEvent`/`OnAddToWorld` 字符串。
- 社区：`web_search`（2026-12-22，`"FxEvent_OnAddToWorld"`、`"FxEvent_OnRemoveFromWorld"`、`"TFxHandler" "Wargame"` 等）无相关命中；Toolkit `effects.md` / `visuals.md`、rd_mod 文档只到 `FxModule` 层，没写到本类。

## 4. 怎么用 / 怎么改

1. **找对 host，不要找“模块”**：`单位.Modules['FxModule'] → TModuleFxLauncherDescriptor（#47341 / #102854）→ Handlers[i] → TFxHandler → Event → 本类对象`。本类只在 `Event` 指针位置出现；单位 `Modules` 的槽键值是 launcher，不是本类。
2. **本类没有字段可改**：“设置事件种类”= 把 `handler.Event` 指向 `FxEvent_OnAddToWorld` 的某个实例（或 clone）。做 OnAdd FX 的完整条件是：`Event`=OnAddToWorld 实例、`handler.Action=1`、`handler.Fx` 指向目标单位 `TDepictionTemplate.Actions` 中存在的同名 key。
3. **只影响一个单位的最小克隆**（以 `Smoke_Fumi60mm #94363` 为例）：
   - clone `TUniteDescriptor` U′（连同要改的兄弟模块；要改 Fx 时再 clone `ApparenceModel→Depiction→TimelyReceiverFactoryCarrier→TDepictionTemplate #111268` 及 `Actions` 下游）；
   - clone launcher `#102854` → L′；clone 要用的 handler（如 `#108469`）→ H′，clone 它的事件 `#111213` → E′；
   - 把 `L′.Handlers` 设好、把 `U′.Modules['FxModule']` 指向 L′。
   - 保留原版 **1 个 handler 配 1 个事件对象** 的 1:1 做法（无共享样本）。**不要原地改共享 launcher**（`#47341` 9 单位 / `#102854` 11 单位）或它们的 handler。
4. **切换 OnAdd ↔ OnRemove**：把 `handler.Event` 换成 `FxEvent_OnRemoveFromWorld` 的实例（`#81211/#111214/#111216` 或 clone），并**同步**把 `handler.Action` 从 1 改 4（反向 1←4）。原版 3/3 严格配对；只换 Event 不改 Action 无原版样本（未测）。
5. **改外观/参数/声音/启动停止**：不在本类。去 `TFxHandler.Fx` / `Action` 或 `TDepictionTemplate.Actions` 下游（`fx_fire→TSequencingActionHappening→TActionCall`；`fx_smoke_sound→TSoundHappening #108474`），详见 `docs/modules/deep/TFxHandler.md` §5。
6. **编辑器/API 只能按 id 选**（3 个对象无名字）；对象页上本类应显示“0 个属性”。**不要为它造属性**（NDF 严格 schema，声明 0 个就是 0 个；`NdfEditor.set_scalar` 也会因找不到属性抛 KeyError）。
7. **新建事件对象**：`core/ndf_build.clone_object(cont, doc, 81210)` 已内存自检可复制 0 属性记录（见 §8），但新对象被追加进 TOPO → `top=True`，与原版 3 个 `top=False` 不同；是否有影响见 FXEA-T3。

## 5. 坑（Pitfalls）

1. **schema_reference / UNIT_SCHEMA 查不到 ≠ 类不存在**：0 属性类被生成器排除（375→365，缺的 10 个全是 0 属性类）。用 `schema_classes.json` / 原始 NDF / 旧 bigmek `class_schema_all.json` 查它。
2. **没有字段可改**：类声明 0 属性、3 个实例 `props=[]`；不要给事件对象加属性（NDF 严格 schema，越界 0）。可改的是引用它的 `TFxHandler.Event` 指针。
3. **Event 与 Action 要成对**：OnAddToWorld 事件本身不含“启动/停止”值；原版 OnAdd handler 全 `Action=1`，OnRemove handler 全 `Action=4`。换事件时刻时一起改；只换 Event 不改 Action 未测。
4. **原版 1:1 独占**：3 个事件对象各只被 1 个 handler 引用；无共享样本。0 属性对象看似可共享，但引擎是否按实例/身份处理未测；照原版 1 handler 1 event clone。
5. **共享 launcher 的波及**：`#81210` 的 handler 在 `#47341`（9 单位共享）；`#111213`/`#111215` 的 handler 在 `#102854`（11 单位共享）。原地改 `Event`（或 Action）会波及整组单位 → 先 clone launcher→handler→event。
6. **不是模块**：本类只在 `TFxHandler.Event` 里；`TFxHandler` 又只在 `TModuleFxLauncherDescriptor.Handlers` 里。别挂到单位 `Modules`。
7. **T-34 只够到 `#81210`**：295 对象闭包含 `#81210`（经 DeathExplosionAmmo→`#34434 Fire_Incendie`→`#47341`→`#59031`），不含烟的两个 OnAdd 事件；T-34 本体没有 `FxModule`。
8. **RTTI 有 4 个 FxEvent 类，NDF 只有 2 个**（205/206）：`FxEvent_MissileStopPropulsion` / `FxEvent_MissileCollided` 没有 NDF 类，不能引用；不要手写 class id。
9. **top 被 clone 工具改掉**：原版 3 个 `top=False`、无名字；`core/ndf_build.clone_object(81210)` 在内存里复制成功（新 id 126019、0 属性、raw `cd000000abababab`），但新对象被追加进 TOPO → `top=True`。是否影响运行时未测（FXEA-T3）。
10. **`units_using 2223` 不是直接拥有数**：2,223 = 2,203 `TUniteAuSolDescriptor` + 20 `TUniteDescriptor`（3 个 OnAdd 事件的祖先并集）；直接 FxModule 持有者只有 9+11 个 `TUniteDescriptor`。祖先数（12,141 / 3,317）还包含 deck、`TLimitationPerUnit` 等。
11. **烟事件有第 12 个 `TUniteDescriptor` 祖先**：`#115171 WargameFireForTestIA` 经 `TFireModuleDescriptor #115174.SmokeDescriptor → #115176 → #102854` 间接到达；`#115171` 自己的 FxModule 是 `#47341`（火），不要把它当 `#102854` 的直接持有者。
12. **别把 Fx token 写进本类**：3 个 OnAdd 事件分别对应 `fx_fire`、`fx_smoke`、`fx_smoke_sound`；这些都在 `TFxHandler.Fx` / `TDepictionTemplate.Actions`，本类对象里没有任何 token 或数值。
13. **只在 `everything.ndfbin` 一个层**：全包 2,664 个 ndfbin 只有 `gfx\everything.ndfbin` 声明本类；`gamefx` / `vfx_bank` / `fxsystem` 没有 FxEvent 类。
14. **“加入世界”的时刻/次数是推断**：名字 + RTTI + 3/3 Action 配对很强，但没有源码/实验证明是实体生成瞬间、是否只一次、地图载入已存在对象是否触发。KB 里不要写成已测事实。

## 6. 建议实验（全部 `not_run`，由 lead 统一测试通道执行）

| id | 优先级 | 实验 | 预期/判据 |
|---|---|---|---|
| **FXEA-T1** | P0 | **事件类切换是否决定触发时刻**：clone `Smoke_Fumi60mm #94363` 整链（U′ + ApparenceModel→…→模板 `#111268`；launcher `#102854`→L′；4 个 handler + 4 个事件 clone）。单变量五臂：A=基线；B=`#108469′`（add-visual）的 Event 改为 OnRemoveFromWorld 的 clone，Action 仍 1；C=同 B 但 Action 改 4；D=`#108470′`（remove-visual）的 Event 改为 OnAddToWorld 的 clone，Action 仍 4；E=同 D 但 Action 改 1。用烟弹发烟，慢放看烟在“出现”还是“消失”时起、是否停。 | 若引擎按事件对象运行时类型分派：A 正常（出现起烟、消失停）；B/D 触发时刻挪到反面；C/E 可看 Action 1/4 的启动/停止语义。若 B–E 与 A 完全一样 → 事件类可能不参与分派或事件只是占位；记录报错/无现象。 |
| **FXEA-T2** | P1 | **0 属性事件对象共享/克隆等价**：同一 smoke 克隆链上 A=基线；B=让 `#108469′`（视觉 add）和 `#108471′`（声音 add）的 Event 都指向同一个新 clone 的 OnAddToWorld 对象 X；C=各自 clone（X1/X2）；D=都直接指原版 `#111213`。发烟看视觉+循环声是否都正常起、消失时停。 | 若事件对象是无状态类型令牌：B/C/D 都应等价于 A（也验证 clone 的 0 属性对象可用、可共享）；若 B/D 只触发一个 handler 或错乱/不触发 → 实例身份有语义，必须 1:1 独占。 |
| **FXEA-T3** | P1 | **新事件对象的 TOPO/top 标志与严格 schema**：`core/ndf_build.clone_object(81210)` 得 E′（top=True）。A=烟链 add-visual handler 的 Event 指向 E′；B=同 A 但手改 TOPO 使 E′ top=False；C=给 E′ 强加一个未声明属性（静态，预期加载拒绝/解析破坏，不要进游戏）。保存临时 ndfbin 后按统一测试通道加载。 | 预期 A/B 都能正常发烟 → top 对匿名事件对象无影响；若只有 B 正常 → 新事件对象必须 top=False，clone 工具需加“不追加 TOPO”分支；C 预期失败（严格 schema）。 |
| **FXEA-T4** | P2 | **触发时刻/次数/可重入**：不改数据，用原版 Smoke 或 Fire 生成路径，慢放/逐帧记录实体创建 → fx_smoke/fx_smoke_sound（或 fx_fire）出现的延迟；看同一实体存在期间 Action 1 是否只触发一次；再试同地点连续两次发烟（2 个实例）；若可行，观察读图时已有对象、或被移除后重新加入是否触发。 | 预期每实体实例加入世界时触发一次、持续期间不重复；两个实例各触发一次。若地图已有/重新加入也触发 → “世界”范围比“新生成”大。记录延迟量。 |

## 7. 不确定项（open questions）

1. **OnAddToWorld 的精确触发时刻**：实体构造、首次进入世界、网络复制完成？是否每次实例只一次、重新加入世界会不会再触发、地图载入已存在对象是否触发？未测（FXEA-T4）。
2. **为什么 3 个 OnAdd handler 各有自己的事件对象（1:1）而不共享**？事件对象是否完全无状态、可互换/共享？共享会不会只触发一个 handler 或产生占用冲突？（FXEA-T2）
3. **引擎如何分派**：按事件对象 class id / 动态 RTTI 类型，还是事件枚举？`Event` 指向非 FxEvent 的 0 属性对象或 null 时是报错、无事件还是崩溃？
4. **RTTI 有 4 个 FxEvent 类型，NDF 只有 2 个类**：`FxEvent_MissileStopPropulsion` / `FxEvent_MissileCollided` 在哪里实例化（导弹 launcher 运行时事件？）？`TModuleFxLauncherEvent` 是否这 4 类的基类？无 NDF 类，本库无法引用。
5. **top 标志与名字**：原版 3 个 top=False、无 ClassNameForDebug/_ShortDatabaseName；`core/ndf_build.clone_object` 克隆后 top=True。TOPO/top 对运行时、导出器或编辑器有无意义？（FXEA-T3）
6. **Action 1 与 OnAddToWorld 的 3/3 配对是否硬性**？OnAdd handler 用别的 Action（2/3/5…）是什么语义？全库只有 1/4 两值，无 enum 名。
7. **为什么只有 fire / smoke / smoke_sound 3 个 FX 用 OnAddToWorld**，没有普通单位的生成特效？是否有别的“加入世界”事件路径没进 NDF（如 C++ 侧的 `TModuleFxLauncherInstance`）？全包 2,664 个 ndfbin 只有 everything 有本类。
8. **类家族的函数级关系**：`FxEvent_OnAddToWorld` ↔ `TModuleFxLauncherEvent` / `TAbstractLauncherStateContainer` / `TModuleFxLauncherInstance` 的虚函数/状态机未知（无符号级反汇编）；共享 handler 在多单位同时存在时 Action 1/4 会不会互相干扰？

## 8. 证据与来源

**关键计数与复算（`data/ndf/everything.ndfbin`，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top）：**

- `n.classes[205]='FxEvent_OnAddToWorld'`；PROP 表 class_id=205 行数 **0**；对象 3 个：`81210 / 111213 / 111215`；3 个 `props=[]`、`top=False`；offset `12531462 / 16975362 / 16975378`；每个记录 `cd000000abababab`（8 B）。
- 入边：`59031.Event=81210`、`108469.Event=111213`、`108471.Event=111215`（各 1 条；无其它父）；出边 0。
- 3 个 host handler：`59031 {Event 81210, Fx fx_fire, Action 1}`、`108469 {111213, fx_smoke, 1}`、`108471 {111215, fx_smoke_sound, 1}`。全库 6 个 TFxHandler 的组合为 OnAdd→1 (3/3)、OnRemove→4 (3/3)，Fx 成对。
- 2 个 launcher：`47341`（`FireModuleFxLauncherDescriptor` / `FireFxController` / Handlers `[59031,59032]`，9 个 Fire_*）、`102854`（`SmokeModuleFxLauncherDescriptor` / `SmokeFxController` / `[108469,108470,108471,108472]`，11 个 Smoke_*）。直接入边都在 `TUniteDescriptor.Modules['FxModule']`。
- 祖先：`81210` 12,141；`111213` 3,317；`111215` 3,317（含自身）；并集 2,223 单位 = 2,203 `TUniteAuSolDescriptor` + 20 `TUniteDescriptor`（与旧档 `units_using 2223` 吻合）。
- T-34 `#19914` 闭包 295 对象，含 `#81210`（不含烟的两个 OnAdd）：`19914 → 20901 TAmmunition(DeathExplosionAmmo) → 34434 TUniteDescriptor Fire_Incendie → 47341 → 59031 → 81210`；HE `#87906` 同路径。
- 烟事件的第 12 个 TUniteDescriptor 祖先：`115171 → 115174 TFireModuleDescriptor → SmokeDescriptor → 115176 WargameSmokeForTestIA → 102854 → 108469 → 111213`。
- 全包 2,664 个 ndfbin 扫描：仅 `pc\ndf\patchable\gfx\everything.ndfbin` 声明本类/OnRemove 类/TFxHandler/launcher；抽出 gamefx / vfx_bank / fxsystem 无 FxEvent 类/字符串。
- schema：`schema_reference.json` 365 键，不含本类；10 个 0 属性类 = 缺失的 10 个；`schema_classes.json`（375 名单）含本类；`core/schema_reference.py:526–572` 只遍历 `props_by_class`。
- RTTI/EXE：`re_rtti.txt:7271,7273–7279,7288`；`WarGame3.exe.orig` `0x15abae0` 等（4 个 FxEvent 类名）。
- **零属性对象克隆自检（仅内存，不写库、不进游戏）**：`core/ndf_build.clone_object(cont, doc, 81210)` → 新 id 126019；重解析为 `FxEvent_OnAddToWorld`、`props=[]`、raw `cd000000abababab`；但 `top=True`（追加进 TOPO），原版 3 个 `top=False`。
- 旧档：`UNIT_PROPERTY_SCHEMA.md:262`（3 / 2223 / 0 / share_optional）、`bigmek class_schema_all.json:5–14`（objects 3 / property_count 0）、`component_audit.json:38190–38223`（sample_ids 同）、`all_units_property_stats.json:153`（2223）。

**来源：**

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/DEEP_QA.md`（验收字段 / key_fields 覆盖口径）
- `data/reports/schema_reference.json`（365 键，无本类）；`core/schema_reference.py:526–572`；`data/reports/schema_classes.json`（375 名单）
- `data/ndf/everything.ndfbin`；只读复算脚本 `%TEMP%\fxadd\*.py`
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.3（对象记录、严格 schema、无继承、弱类型引用）；`docs/UNIT_SCHEMA.md:421`；`docs/modules/00-overview.md`；`docs/modules/03-visual.md`（grep 无本类专条）
- 深档：[`TFxHandler`](../../../data/modules/deep/TFxHandler.json) / [`TFxHandler.md`](TFxHandler.md)、[`TSmokeModuleDescriptor`](../../../data/modules/deep/TSmokeModuleDescriptor.json) / [`.md`](TSmokeModuleDescriptor.md)、[`TFireModuleDescriptor`](../../../data/modules/deep/TFireModuleDescriptor.json) / [`.md`](TFireModuleDescriptor.md)
- 同型先例：[`TLabelTransformationComposition.md:110`](TLabelTransformationComposition.md)（0 属性类不在 schema_reference/UNIT_SCHEMA）
- 旧档：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:262`；`archive/shelved/bigmek_data/schema/class_schema_all.json:5–14`、`property_classification.json:40–47`、`component_audit.json:38190–38223`、`all_units_property_stats.json:153–154`；`editor_zh_labels.py:132`、`zh_labels.json:1450`
- 逆向：`archive/shelved/reverse_engineering/re_rtti.txt:7239–7242,7271,7273–7279,7288`；`data/orig/WarGame3.exe.orig` `0x15abac8–0x15abb54`
- 社区/仓库：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:112,228`、`README.md:176`、`logs/2026-12-05/smoke-trial-0.4.0/NOTES.md:15`（仅到 FxModule 层）；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md` / `visuals.md`（grep 无命中）
- 全包：`data/orig/_ndfL_131544.orig` + `core/edat.py`（2,664 个 ndfbin 全扫描，0 失败）；抽取复核 gamefx / vfx_bank / fxsystem
- 工具：`core/ndf_build.py:119–136`（clone_object）、`core/ndf_edit.py:56–59`（set_scalar 找不到属性会 KeyError）、`core/ndf.py`、`core/ndf_explore.py`
- Web：2026-12-22 `web_search` `"FxEvent_OnAddToWorld"` / `"FxEvent_OnRemoveFromWorld"` / `"TFxHandler" "Wargame"` / Wargame Red Dragon FxEvent TFxHandler FxModule → 无相关命中
