# TFxHandler · 特效处理器（FxModule 的“事件→FX 动作条目”）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-fxhandler` · 状态 **needs_test** · 置信度 **确定**（数据事实）
> （6 个实例、3 个声明属性、值分布、入边/出边、2 个 launcher、20 个归属单位、20/20 外观 Actions key 对齐、下游动作链、T-34 可达路径，全部由 `data/ndf/everything.ndfbin` 只读全量复算；运行期语义未实测，见 §4、§8。）
> 机器可读版：[`data/modules/deep/TFxHandler.json`](../../../data/modules/deep/TFxHandler.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65…9dc2c8`，375 类 / 126,019 对象）+ `data/reports/schema_reference.json` + 只读 EXE/RTTI。**未启动游戏、未改 NDF。**

## 0. 一句话 + 速览

**`TFxHandler` 不是模块，而是 `TModuleFxLauncherDescriptor.Handlers` 列表里的一条“事件 → FX 动作”条目**：6 个实例全部非顶层、无名字，只有 `Event`（`ObjectReference` 指向一个零属性的 `FxEvent_OnAddToWorld` / `FxEvent_OnRemoveFromWorld` 对象）、`Fx`（`TableString` 动作 token）和 `Action`（`Int32`；原版 OnAdd 恒 1、OnRemove 恒 4）3 个声明属性。6 条只属于 2 个共享 launcher：`#47341`（`FireModuleFxLauncherDescriptor` / `FireFxController`，9 个 `Fire_*` 单位）与 `#102854`（`SmokeModuleFxLauncherDescriptor` / `SmokeFxController`，11 个 `Smoke_*` 单位）。`Fx` 的三个名字与这 20 个单位 `TDepictionTemplate.Actions` 的 1 段 key **20/20 同名**，对应真正执行的 `TSequencingActionHappening` / `TSoundHappening`（高置信推断）。

| 问题 | 结论 |
|---|---|
| 它是什么 | **`TModuleFxLauncherDescriptor.Handlers[i]` 中的“事件→FX 动作”记录**；不是模块描述符，不挂单位 `Modules` |
| 实例 / 声明属性 | **6 个对象**（59031/59032/108469/108470/108471/108472）；**3 个声明属性** `Event`(1069)、`Fx`(1070)、`Action`(1071)，全部 6/6 填；无名字、无 `ClassNameForDebug`、`top=False` |
| 谁引用它 | **6 条直接入边**，全部来自 `TModuleFxLauncherDescriptor.Handlers`：`#47341.Handlers[0,1]`、`#102854.Handlers[0..3]`；无其它类、无 `TModuleSelector` |
| 它引用谁 | **6 条出边**全部是 `Event`→`FxEvent_*` 零属性对象（3 个 OnAdd 类 205、3 个 OnRemove 类 206；每个入度 1） |
| 归属单位 | 2 个 launcher → **20 个 `TUniteDescriptor`**：9 个 `Fire_*`（WorldIndex 7）+ 11 个 `Smoke_*`（WorldIndex 8）；`TUniteAuSolDescriptor` 0 个、`Company_*` 0 个、其它类 0 个 |
| 值分布 | `Fx`：`fx_fire`×2、`fx_smoke`×2、`fx_smoke_sound`×2；`Action`：1×3（全 OnAdd）、4×3（全 OnRemove）；`Event`：3 OnAdd / 3 OnRemove |
| 共享 | **handler 本身 6/6 独占**；launcher 共享 **9/11 个单位**；烟音效 `TSoundHappening #108474` 被 11 个模板共享；7 个烟模板中 4 个被 2 个单位共享 |
| T-34 | **间接可达**：`#19914 → DeathExplosionAmmo #20901 / HE #87906 → FireDescriptor #34434 Fire_Incendie → Modules['FxModule'] #47341 → #59031/#59032`；T-34 本体没有 `FxModule` 槽，闭包 295 对象里 2 个 handler、1 个 launcher、0 个烟 handler |
| 运行时旁证 | RTTI：`TFxHandler`、`TModuleFxLauncherDescriptor/Instance/Event/Parameter/Delay`、4 种 `FxEvent_*`、5 种 `FxParameter_*`、2 种 `FxDelay_*`；EXE 反射给 `TFxHandler` 注册 5 个字段（多出 `Parameters` 0x18、`Delay` 0x28，NDF 没有） |
| 最大坑 | 不是模块；别把 6 个 handler 当成 6 个独立单位；`#47341/#102854` 是共享件；`Fx` 不是 TRAN 而是 Actions key；1/4 不是已证枚举；RTTI 的 `Parameters/Delay` 不能写进 NDF |

## 1. Schema 与全量数据

### 1.1 类声明（3 个属性，prop id 1069–1071）

- `n.classes` 索引 **174**；`TModuleFxLauncherDescriptor` 为 **143**；`FxEvent_OnAddToWorld` = **205**，`FxEvent_OnRemoveFromWorld` = **206**。
- `data/reports/schema_reference.json` 的 `TFxHandler` 条目：

```text
objects: 6
props: [
  { prop: "Action", type: "Int32",          used: 6, total: 6, fill: 1.0, samples: ["1", "4"] },
  { prop: "Event",  type: "ObjectReference", used: 6, total: 6, fill: 1.0,
    samples: ["-> FxEvent_OnAddToWorld", "-> FxEvent_OnRemoveFromWorld"] },
  { prop: "Fx",     type: "TableString",    used: 6, total: 6, fill: 1.0,
    samples: ["19822", "27843", "27844"] }
]
```

| # | 属性 | 类型 | NDF 属性 id | 填充 | 说明 |
|---:|---|---|---:|---:|---|
| 1 | `Event` | `ObjectReference` → `FxEvent_OnAddToWorld` \| `FxEvent_OnRemoveFromWorld` | 1069 | **6/6** | 目标对象 0 属性，仅类名表意；1:1、无共享 |
| 2 | `Fx` | `TableString` | 1070 | **6/6** | 动作 token：`fx_fire` / `fx_smoke` / `fx_smoke_sound`（下标 19822 / 27843 / 27844） |
| 3 | `Action` | `Int32` | 1071 | **6/6** | 原版只取 1 或 4：OnAdd→1、OnRemove→4（3/3 对） |

- `n.properties` 中 `class_id=174` 只有这三行；6 个对象各恰 3 个属性；无第 4 个声明属性。
- **没有** `Parameters`、`Delay`、`Duration`、`Chance`、`Condition`、`Sound`、`TRAN` 字段。
- **RTTI/EXE 还有 NDF 没有的运行时字段**：`Parameters`（偏移 0x18）与 `Delay`（0x28），见 §4。这与 NDF 的 3 属性 schema 不冲突：NDF 只导出/使用前 3 个。

### 1.2 6 个实例（3 对）

6 个对象 id（升序）：`59031 59032 108469 108470 108471 108472`；全部 `top=False`、无 `ClassNameForDebug`、无 `_ShortDatabaseName`。

| # | TFxHandler | 所在 launcher → Handlers 下标 | Event → 事件对象 | `Fx` | `Action` | 间接单位数 |
|---:|---:|---|---|---|---:|---:|
| 1 | **59031** | `#47341` → [0] | `FxEvent_OnAddToWorld` → `#81210` | `fx_fire` | **1** | 9 |
| 2 | **59032** | `#47341` → [1] | `FxEvent_OnRemoveFromWorld` → `#81211` | `fx_fire` | **4** | 9 |
| 3 | **108469** | `#102854` → [0] | `FxEvent_OnAddToWorld` → `#111213` | `fx_smoke` | **1** | 11 |
| 4 | **108470** | `#102854` → [1] | `FxEvent_OnRemoveFromWorld` → `#111214` | `fx_smoke` | **4** | 11 |
| 5 | **108471** | `#102854` → [2] | `FxEvent_OnAddToWorld` → `#111215` | `fx_smoke_sound` | **1** | 11 |
| 6 | **108472** | `#102854` → [3] | `FxEvent_OnRemoveFromWorld` → `#111216` | `fx_smoke_sound` | **4** | 11 |

- 事件对象 `#81210`/`#111213`/`#111215` 是 `FxEvent_OnAddToWorld`（类 205）；`#81211`/`#111214`/`#111216` 是 `FxEvent_OnRemoveFromWorld`（类 206）。6 个均 0 属性、`top=False`、入度 1。
- **Action 与 Event 严格配对**：3/3 的 OnAdd 为 1、3/3 的 OnRemove 为 4。全类无其它值。
- 烟 launcher 的 Handlers 排列是 **[onAddVisual, onRemoveVisual, onAddSound, onRemoveSound]**，不是相邻成对；要按 `Event` + `Action` 读，不要按相邻下标猜。

### 1.3 引用拓扑

```text
9 × TUniteDescriptor (Fire_*, WorldIndex 7)
        │ Modules['FxModule']  (8 个在 Modules[5]，WargameFireForTestIA 在 [4])
        ▼
TModuleFxLauncherDescriptor #47341   _ShortDatabaseName='FireModuleFxLauncherDescriptor'
        │ ControllerName='FireFxController'  Position='Position'  Apparence='ApparenceModel'
        │ Handlers[0,1]
        ▼
TFxHandler #59031 (fx_fire, Action 1) ── Event → FxEvent_OnAddToWorld    #81210
TFxHandler #59032 (fx_fire, Action 4) ── Event → FxEvent_OnRemoveFromWorld #81211

11 × TUniteDescriptor (Smoke_*, WorldIndex 8)
        │ Modules['FxModule']  (10 个在 Modules[5]，WargameSmokeForTestIA 在 [4])
        ▼
TModuleFxLauncherDescriptor #102854  _ShortDatabaseName='SmokeModuleFxLauncherDescriptor'
        │ ControllerName='SmokeFxController'
        │ Handlers[0..3]
        ▼
TFxHandler #108469 (fx_smoke,        Action 1) ── Event → #111213 OnAddToWorld
TFxHandler #108470 (fx_smoke,        Action 4) ── Event → #111214 OnRemoveFromWorld
TFxHandler #108471 (fx_smoke_sound,  Action 1) ── Event → #111215 OnAddToWorld
TFxHandler #108472 (fx_smoke_sound,  Action 4) ── Event → #111216 OnRemoveFromWorld
```

- 全库 `ObjectReference` 递归扫描：6 条直接入边、6 条直接出边，全部如上；没有其它类/字段引用这 6 个 handler 或 6 个 event；`TModuleSelector` 指向这两个 launcher 的为 0。
- `TFxHandler` 唯一的对象出边是 `Event`（`Fx` 是字符串、`Action` 是标量，均无对象出边）；`Event` 对象全部是叶子（0 属性、0 出边）。
- **间接**：每个 Fire handler 暴露给 9 个单位、每个 Smoke handler 暴露给 11 个单位，合计 **62 个 handler–unit 关系**（2×9 + 4×11）；直接持有者仍只有 2 个 launcher。

## 2. 谁拥有它：2 个共享 launcher 与 20 个火/烟实体

### 2.1 两个 `TModuleFxLauncherDescriptor`

| launcher | `_ShortDatabaseName` | `ControllerName` | `Handlers` | `Position` | `Apparence` | 归属 |
|---:|---|---|---|---|---|---:|
| **47341** | `FireModuleFxLauncherDescriptor` | `FireFxController` | `[59031, 59032]` | `'Position'` | `'ApparenceModel'` | 9 |
| **102854** | `SmokeModuleFxLauncherDescriptor` | `SmokeFxController` | `[108469, 108470, 108471, 108472]` | `'Position'` | `'ApparenceModel'` | 11 |

- `TModuleFxLauncherDescriptor`（class_id 143）NDF 声明 5 属性：`_ShortDatabaseName`(813)、`ControllerName`(814)、`Handlers`(815)、`Position`(816)、`Apparence`(817)；全库只有这 2 个实例，都 `top=True`。
- 两个 launcher 的 20 条直接入边全部是 `TUniteDescriptor.Modules['FxModule']`，无 `TModuleSelector`；`TUniteAuSolDescriptor` 为 0。
- `Position`/`Apparence` 是字符串槽名（不是引用）；值正好等于对应单位的模块槽键 `'Position'` / `'ApparenceModel'`（20/20 单位都有）。推测运行时用它们定位锚点/外观模块，未测（见 §8）。

### 2.2 9 个火焰单位（`#47341`，WorldIndex=7，全部 `TUniteDescriptor`）

| 单位 id | 名称 | 模板（`TDepictionTemplate`） | `fx_fire` 动作对象 | `TActionCall`（Action TRAN 全为 `TRAN[171] FX_Prod_Batiment_Base_Smoke_33_Call`） |
|---:|---|---:|---:|---:|
| 34434 | `Fire_Incendie` | 81209 | 94140 | 102856 |
| 94570 | `Fire_NapalmLeger` | 111293 | 111966 | 112357 |
| 94874 | `Fire_NapalmBuratino` | 111328 | 111992 | 112378 |
| 95915 | `Fire_Napalm` | 111409 | 112037 | 112417 |
| 100861 | `Fire_NapalmLourd` | 111785 | 112215 | 112591 |
| 113261 | `Fire_FireTest1` | 113266 | 113267 | 113268 |
| 113269 | `Fire_FireTest2` | 113275 | 113276 | 113277 |
| 113283 | `Fire_FireTest3` | 113289 | 113290 | 113291 |
| 115171 | `WargameFireForTestIA` | 115182 | 115184 | 115185 |

- 这 9 个单位各用**互不相同**的模板；每个模板的 `Actions` 只有 1 条 `["fx_fire"]` → `TSequencingActionHappening`。
- 9 个 `TSequencingActionHappening` 的 `ActionDescriptor` 都**直接**指向 `TActionCall`（不是 `TActionDescriptorLaunchEffetOnSousMobile`）；`NamedParams` 都是 3 键 `parRadius`/`parHeight`/`parDensity`；`LocalVariables` 各 3 个 `TPinnableValue`。
- `Fire_Incendie #34434` 是主模板：523 发 `TAmmunition.FireDescriptor` 指向它；T-34 的 HE #87906 与 DeathExplosionAmmo #20901 也指它（FireTriggeringProbability 各 0.1）。

### 2.3 11 个烟幕单位（`#102854`，WorldIndex=8，全部 `TUniteDescriptor`）

| 单位 id | 名称 | 模板 | `fx_smoke` 动作对象 | `TActionCall`（Action TRAN 全为 `TRAN[186] FX_Tir_ObusHE`） | `fx_smoke_sound` |
|---:|---|---:|---:|---:|---:|
| 94132 | `Smoke_Fumi152mm` | 111212 | 111893 | 112323 | 108474 |
| 94209 | `Smoke_Fumi122mm` | 111225 | 111912 | 112337 | 108474 |
| 94220 | `Smoke_Fumi120mm` | 111225 | 111912 | 112337 | 108474 |
| 94234 | `Smoke_Fumi203mm` | 111226 | 111913 | 112338 | 108474 |
| 94363 | `Smoke_Fumi60mm` | 111268 | 111945 | 112348 | 108474 |
| 94377 | `Smoke_Fumi105mm` | 111269 | 111946 | 112349 | 108474 |
| 94451 | `Smoke_Fumi155mm` | 111212 | 111893 | 112323 | 108474 |
| 95156 | `Smoke_Fumi81mm` | 111366 | 112012 | 112392 | 108474 |
| 96847 | `Smoke_Fumi107mm` | 111269 | 111946 | 112349 | 108474 |
| 113378 | `Smoke_FumiTest1` | 113384 | 113385 | 113386 | 108474 |
| 115176 | `WargameSmokeForTestIA` | 111366 | 112012 | 112392 | 108474 |

- 11 个单位映射到 **7 个唯一模板**：#111212（94132+94451）、#111225（94209+94220）、#111269（94377+96847）、#111366（95156+115176）各共享 2 单位；#111226、#111268、#113384 独占。
- 每个烟模板的 `Actions` 恰 2 条：`["fx_smoke"]` → `TSequencingActionHappening`、`["fx_smoke_sound"]` → `TSoundHappening #108474`（同一对象，全部 11 个模板共享；**#108474 入度 11**）。
- 7 个 `fx_smoke` `TSequencingActionHappening` → 7 个 `TActionCall`，Action 全为 `TRAN[186] FX_Tir_ObusHE`；`NamedParams` 同为 3 键、`LocalVariables` 各 3 个。

### 2.4 没有 `FxModule` 的火/烟实体（5 个）

- 火焰 10 个中：`FireWithHighSpreadProba #115188` 只有 3 槽（无 `ApparenceModel` / `LinkTeam` / `FxModule`）。
- 烟幕 15 个中 4 个无 `FxModule`：`Smoke_FumiIncendie #59029`（模板 102855）、`Smoke_FumiNapalmleger #108760`（112356）、`Smoke_FumiNapalm #108802`（112377）、`Smoke_FumiNapalmlourd #109801`（112590）。
- **细节**：这 4 个无 FxModule 的烟单位，其模板里**也有** `["fx_smoke"]` 与 `["fx_smoke_sound"]` 两个 key，sound 值同样是 `#108474`——只是没有 handler 来触发。11 个带 `fx_smoke_sound` 的模板 = 7 个 FxModule 模板 + 这 4 个无 FxModule 模板（即 #108474 的 11 条入边）。
- 所以“15 个烟实体”里只有 11 个走 TFxHandler；“10 个火实体”里只有 9 个走。

### 2.5 T-34 可达性（间接）

`Unit_T34_85M #19914` 的 295 对象闭包含 `TFxHandler #59031/#59032`、`TModuleFxLauncherDescriptor #47341`；**0 个烟 handler / 烟 launcher**。

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
  ├─ DeathExplosionAmmo #20901 (TAmmunition, FireTriggeringProbability=0.1) ─ FireDescriptor #34434
  └─ HE #87906 (TAmmunition, FireTriggeringProbability=0.1) ──────────────── FireDescriptor #34434
        Fire_Incendie #34434 (TUniteDescriptor, WorldIndex 7)
          └─ Modules['FxModule'] #47341 → Handlers[0]=#59031 / [1]=#59032
```

T-34 本体**没有** `FxModule` 槽；不要把“闭包可达”理解成 T-34 自己带特效处理器。

## 3. `Fx` 字符串的落点：20/20 对应 `TDepictionTemplate.Actions`

### 3.1 token 对照表

| `TFxHandler.Fx` | 字符串下标 | 本类出现 | 同名 Actions key 的模板 | 命中的动作值 | 全库 token 用量（含非本类） |
|---|---:|---:|---|---|---|
| `fx_fire` | 19822 | 2（59031/59032） | **9** 个火模板（每个只有 1 条） | `TSequencingActionHappening` → `TActionCall` `TRAN[171] FX_Prod_Batiment_Base_Smoke_33_Call` | **444** = 369 个模板 Actions key + 73 个导弹 `FxStartPropulsionToken` + 2 个本类 |
| `fx_smoke` | 27843 | 2（108469/108470） | **11** 个烟模板（7 个带 FxModule + 4 个无） | `TSequencingActionHappening` → `TActionCall` `TRAN[186] FX_Tir_ObusHE` | **13** = 11 个模板 Actions key + 2 个本类 |
| `fx_smoke_sound` | 27844 | 2（108471/108472） | **11** 个烟模板（同上） | `TSoundHappening #108474`（共享） | **13** = 11 个模板 Actions key + 2 个本类 |

- 三个字符串都以 1 元素 `List<TableString>` 作为 `TDepictionTemplate.Actions` 的 key（`["fx_fire"]` 这种显示）；不是 TRAN（`n.trans` 无 `fx_*` 条目），不是对象引用。
- 全库以 `fx_` 开头的字符串只有 11 个：`fx_deplacement`、`fx_Amphibious_Splash`、`fx_deplacement_Amphibious`、`fx_flare`、`fx_fire`、`fx_leurre`、`fx_leurre_1`、`fx_smoke`、`fx_smoke_sound`、`fx_propulsion_on`、`fx_propulsion_off`。其中 `fx_fire`/`fx_propulsion_on`/`fx_propulsion_off` 也用于 73 个 `TMouvementHandler_GuidedMissileDescriptor` 的 `Fx*Token`，并都出现在 360 个导弹模板的 Actions 中——`fx_*` 是外观动作 token 命名空间，本类只占其中 6 个单元格。
- NDF 未提供“Fx→模板 Actions”的显式引用：**这是按 20/20 同名结构推断**，未做运行时实验（见 §7 FXH-T1）。

### 3.2 两条样例链

**火（Fire_Incendie #34434 / 模板 #81209）**

```text
TDepictionTemplate #81209
  Actions[ ["fx_fire"] ] → TSequencingActionHappening #94140
    ActionDescriptor → TActionCall #102856
      Action = TRAN[171] FX_Prod_Batiment_Base_Smoke_33_Call
      NamedParams: parRadius → TIntrinsicCall_2Param #108478 (BinopCall "*": #108475 Radius=2600 × #109094 0.8)
                   parHeight → TPinnableValue #108476 (Height=5200)
                   parDensity → TPinnableValue #108477 (Density=0.5)
      LocalVariables: TPinnableValue #108475/#108476/#108477
```

**烟（Smoke_Fumi152mm #94132 / 模板 #111212）**

```text
TDepictionTemplate #111212
  Actions[ ["fx_smoke"] ] → TSequencingActionHappening #111893
    ActionDescriptor → TActionCall #112323
      Action = TRAN[186] FX_Tir_ObusHE
      NamedParams: parRadius → TPinnableValue #112699 (Radius=9100)
                   parHeight → TPinnableValue #111894 (Height=13312)
                   parDensity → TPinnableValue #112700 (Density=1.0)
  Actions[ ["fx_smoke_sound"] ] → TSoundHappening #108474
    SoundDesc   → TSoundDescriptor #111218 → TSoundStream #111896
                  FileName = GameData:/Assets/Sons/SFX_Wargame/Smoke/SFX_Looping_Smoke.wav
                  (SoundSettings_Identifier='SoundSettings_Fumigene_…'; SoundSettingsForLoading #111897)
    SoundDescLR → TSoundDescriptor #111219 → TSoundStream #111898
                  FileName = GameData:/Assets/Sons/SFX_Wargame/Smoke/SFX_Looping_Smoke_LR.wav
                  (SoundSettings #111899)
```

- 9 个火的 `TActionCall` 全是 `TRAN[171]`、7 个烟的全是 `TRAN[186]`：**名字看起来错位**（火用“Building_Base_Smoke_33_Call”、烟用“Tir_ObusHE”），这是原版数据，不要按名称“修正”。
- `parRadius`/`parHeight` 的样本值恰与单位的火/烟几何一致：Fire_Incendie 2600 = `TFireModuleDescriptor.Radius`、5200 = `Altitude`；Smoke_Fumi152mm 9100 = `TSmokeModuleDescriptor.Radius`、13312 = `Altitude`。看起来 FX 参数镜像了烟雾/火场尺度。
- 所有 9 个火 `TActionCall`、7 个烟 `TActionCall`、`TSequencingActionHappening` 都是 1 条入边的独占对象；下游 `TPinnableValue`/常量是否共享需逐 id 查（例 `parRadius` 走 `TIntrinsicCall_2Param #108478`）。**烟音 #108474 共享 11 个模板，不可就地改。**

## 4. 运行时旁证（RTTI / EXE）

### 4.1 RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）

| 行 | 符号 |
|---:|---|
| 7255–7260 | `vector<refptr<TFxHandler>>`、`TTypedPropertyTraitsList<refptr<TFxHandler>>` 等 |
| 7268–7271 | `TModuleFxLauncherDelay`、`FxDelay_MissileCollision`、`FxDelay_Constant`、`TModuleFxLauncherEvent` |
| 7272 | `TModuleFxLauncherParameter` |
| **7273** | **`TFxHandler@IA@Eugen`** |
| 7274 | `TModuleFxLauncherDescriptor` |
| 7276–7279 | `FxEvent_OnAddToWorld`、`FxEvent_OnRemoveFromWorld`、`FxEvent_MissileStopPropulsion`、`FxEvent_MissileCollided` |
| 7280–7284 | `FxParameter_Float` / `_Int` / `_Bool` / `_Float3` / `_OnGround` |
| **7285** | **`TModuleFxLauncherInstance@IA@Eugen`** |
| 7292 | `TPropertyFastAndDumbReadWriteField<evector<refptr<TFxHandler>>>` |
| 3895 | `TFXLauncher@Eugen`（另一个老式 FX 类名；与 `TModuleFxLauncher` 区别未证） |

### 4.2 EXE 字符串与反射注册

- `WarGame3.exe.orig` 文件偏移 `0x15aba70–0x15abbb4` 的字符串块：`TFxHandler`、`Event`、**`Delay`**、`TModuleFxLauncherDescriptor`、`Handlers`、**`Quiet`**、`Apparence`、`TModuleFxLauncherEvent`、`FxEvent_OnAddToWorld`、`FxEvent_OnRemoveFromWorld`、`FxEvent_MissileStopPropulsion`、`FxEvent_MissileCollided`、`TModuleFxLauncherParameter`、`FxParameter_Float`、`FxParameter_Int`、`FxParameter_Bool`、`FxParameter_Float3`、`FxParameter_OnGround`。
- 反射注册例程（`0xB0AAA0` 附近）给 `TFxHandler` 注册：
  - `0xC` = `Event`、`0x10` = `Fx`（名串 `0x193c0d4`）、`0x14` = `Action`（`0x197c780`）、`0x18` = `Parameters`（`0x197dffc`）、`0x28` = `Delay`（`0x15aba84`）。
- **NDF 只有前 3 个**；`Parameters`、`Delay` 无 NDF 属性、无实例。`TModuleFxLauncherDescriptor` 也只导出 `_ShortDatabaseName/ControllerName/Handlers/Position/Apparence` 5 个，EXE 的 `Quiet` 不在其中。
- NDF 主库没有 `FxEvent_MissileStopPropulsion` / `FxEvent_MissileCollided` 类（`classes` 中 FxEvent* 只有 205、206）。`gamefx.ndfbin`（95 类/7,411 对象）、`vfx_bank.ndfbin`（108 类/4,665 对象）、`fxsystem.ndfbin`（6 类/6 对象）都不声明 `TFxHandler`/`TModuleFxLauncherDescriptor`，也没有精确的 `fx_fire`/`fx_smoke`/`fx_smoke_sound` 字符串；这些 token 只存在 `everything.ndfbin` 的字符串表中。
- Web 检索（`TModuleFxLauncherDescriptor`、`TFxHandler` Eugen、`FxEvent_OnAddToWorld`、Wargame `fx_smoke fx_smoke_sound`）无相关命中；社区/Toolkit 文档没有本类条目。

### 4.3 可下的结论与不能下的结论

- **可下**：类的存在/字段/层级/计数/取值/引用确定；`Event` 的两个类名明确表达 OnAdd/OnRemove；`Fx` 有 20/20 Actions key 对齐；`Action` 与事件 3/3 配对；运行时字段 `Parameters/Delay` 是 EXE 有、NDF 无。
- **不能下**：`Action` 1/4 = Start/Stop 只是模式推断；Fx 查表未实测；`Parameters/Delay` 的用途/是否在运行时填充未知；“fx_fire 名字是火场粒子”未由代码或实验证明；`TModuleFxLauncherInstance` 的 per-instance 状态/生命周期未读代码。

## 5. 怎么用 / 怎么改

1. **找对层级**（不要找“TFxHandler 模块”）：`单位 → Modules['FxModule'] → TModuleFxLauncherDescriptor → Handlers[i] → TFxHandler → Event`。火用 `TUniteDescriptor Fire_*`（主模板 `Fire_Incendie #34434`，被 523 发 `TAmmunition.FireDescriptor` 引用，T-34 的 HE #87906 / DeathExplosionAmmo #20901 也指它）；烟用 `Smoke_*`（如 `#94363 Smoke_Fumi60mm`，由 `TAmmunition.SmokeDescriptor` 生成）。全库只有 20 个火/烟实体带这个模块。
2. **只影响一个单位的最小麦克隆**（以 `Smoke_Fumi60mm #94363` 为例）：clone `TUniteDescriptor`（连同要改的兄弟模块 TypeUnit/SmokeModule/Position/ApparenceModel；若改动作还要 clone `ApparenceModel→Depiction→TimelyReceiverFactoryCarrier→TDepictionTemplate`）；clone launcher `#102854`（保留/改 `_ShortDatabaseName`，`ControllerName` 保持 `'SmokeFxController'`）；clone 需要的 handler（如 `#108470`）及其零属性 Event `#111214`；把 `L′.Handlers` 换好、把 `U′.Modules['FxModule']` 指向 `L′`。`TFxHandler`/Event 没有名字字段，只能按 id 找。**不要原地改 `#102854`（11 个单位）或 `#47341`（9 个单位）**。
3. **改 Fx 要同时准备动作**：`Fx` 是 `TDepictionTemplate.Actions` 的 1 段 `List<TableString>` key。先 clone 模板（#111212/#111225/#111269/#111366 各被 2 单位共享；#111226/#111268/#113384 独占；火 9 个模板 1:1），在 clone 的 Actions 里保留旧 key 或加新 key，再把 handler.Fx 改成新 key。也可以保留 key 名（`fx_smoke`），只 clone 并改 Actions 值那条链（`TSequencingActionHappening → TActionCall`；9 个火的 Happening 与 7 个烟 visual 的 Happening 都入度 1、对应 TActionCall 独占，可整链克隆）。
4. **改视觉**（样例）：火 `fx_fire → #94140 → TActionCall #102856`：`Action=TRAN[171] FX_Prod_Batiment_Base_Smoke_33_Call`，`NamedParams={parRadius→#108478 (Radius×0.8), parHeight→#108476, parDensity→#108477}`，`LocalVariables` 3 个 `TPinnableValue`（Radius=2600、Height=5200、Density=0.5）。烟 `fx_smoke → #111893 → TActionCall #112323`：`Action=TRAN[186] FX_Tir_ObusHE`，同 3 键（9100/13312/1.0）。改范围/高度/密度就 clone 并改相应 `TPinnableValue`/`TConstantFloat`（先查入度防共享）。
5. **改声音**：`fx_smoke_sound → TSoundHappening #108474`（11 个烟模板的 Actions 共享）。`SoundDesc→#111218→TSoundStream #111896` (`SFX_Looping_Smoke.wav`)；`SoundDescLR→#111219→#111898` (`_LR.wav`)；`TSoundSettings #111897/#111899`。要换声先 clone 整链并把模板 `Actions['fx_smoke_sound']` 指向 clone；只删 handler 则无声但不影响视觉（未测）。
6. **改 Event/Action**：NDF 只有 `FxEvent_OnAddToWorld`(205) 与 `FxEvent_OnRemoveFromWorld`(206)；RTTI 的 `FxEvent_Missile*` 在主库无类/无实例。Action 1→OnAdd、4→OnRemove 是唯一原版配对；除非做 FXH-T2 实验不要改。RTTI 里的 `Parameters`/`Delay` 不在 NDF 声明中，编辑器不显示、无原版样本，**不能照搬 RTTI 当 NDF 字段填**。
7. **给普通单位新增**：不能只塞一个 launcher；还需要 `ApparenceModel` 模板 `Actions` 有同名 key。原版 0 例；建议先克隆火/烟整单位做实验，不要往 T-34 的模块表硬加。写回后按 DEEP_PLAN 的统一测试通道实测；本档案测试全 `not_run`。

## 6. 坑（Pitfalls）

1. **不是模块**：`TFxHandler` 只在 `TModuleFxLauncherDescriptor.Handlers` 中；单位 `Modules` 的槽键是 `'FxModule'`（值是 launcher），不是本类。
2. **共享 launcher**：`#47341` 被 9 个火单位共享、`#102854` 被 11 个烟单位共享；原地改 handler 的 `Fx/Action/Event` 会一次改掉全部对应单位。要单改：clone launcher → handler → event，再换目标单位的 `Modules['FxModule']`。
3. **T-34 不是自带**：T-34 本体没有 `FxModule` 槽；BFS 可达只是因为 HE/DeathExplosionAmmo→`Fire_Incendie #34434`→`FxModule #47341`。闭包 295 中含 2 个 handler（#59031/#59032）与 1 个 launcher。
4. **20/25 覆盖**：10 个火实体中的 `FireWithHighSpreadProba #115188` 没有 FxModule；15 个烟实体中的 `#59029/#108760/#108802/#109801` 没有。这 4 个烟模板里其实有 `fx_smoke`/`fx_smoke_sound` 两个 key 也指向 `#108474`，只是没有 handler。
5. **`Fx` 不是 TRAN / 不是裸字符串**：是 `TableString` token，20/20 对应模板 `Actions` 的 1 段 `List<TableString>` key。写 TRAN 名或路径不会工作；只改 Fx 而模板没有同名 key 预期无效果（FXH-T1）。
6. **`fx_fire` 很常见**：全库 444 次（369 个 Actions key + 73 个导弹 `FxStartPropulsionToken` + 2 个本类）。别把导弹 token 的用途混进来。`fx_smoke`/`fx_smoke_sound` 除本类 2 次外只在 11 个烟模板 Actions 里。
7. **#108474 共享**：`SFX_Looping_Smoke.wav/_LR.wav` 的 `TSoundHappening` 被 11 个烟模板引用（7 个带 FxModule + 4 个不带）；要改某烟的声音要 clone 整链并换模板 Actions 值，别动 `#108474`。
8. **`Action` 1/4 不是已证 enum**：没有源码/枚举名；“1 次 / 4 秒 / 4 次”都没有证据。保持 OnAdd→1、OnRemove→4 的配对，不要填其它值。
9. **RTTI 字段陷阱**：`Parameters`(0x18)、`Delay`(0x28) 与 launcher 的 `Quiet` 只存在于 EXE 反射，NDF 类/6 个实例都没有；“未设”≠0。不能凭 RTTI 写 NDF 字段。
10. **原始数据名字错位**：火 `fx_fire` 走 `FX_Prod_Batiment_Base_Smoke_33_Call`（建筑烟），烟 `fx_smoke` 走 `FX_Tir_ObusHE`（高爆炮弹命中）。不要按名称“修正”回 `FX_Tir`/烟名。
11. **Handlers 顺序不是成对相邻**：`#102854.Handlers = [onAddVisual, onRemoveVisual, onAddSound, onRemoveSound]`；按 `Event`+`Action` 读，不按相邻下标猜。
12. **别给普通单位硬加 FxModule**：全库 0 例；launcher 的 `Apparence/Position` 还要求模块槽键匹配与模板 Actions 同名 key，未测。先克隆火/烟实体做实验。

## 7. 建议实验（全部 `not_run`，由 lead 统一测试通道执行）

| id | 优先级 | 实验 | 预期/判据 |
|---|---|---|---|
| **FXH-T1** | P0 | **Fx 是否按模板 Actions 查表**：clone `Smoke_Fumi60mm #94363` 整链（含 ApparenceModel→…→模板 #111268 与 FxModule #102854、handler #108469/#108471、Event）。A=基线；B=只把 visual-add handler 的 Fx `fx_smoke→fx_smoke_sound`（模板有该 key）；C=只改成 `fx_no_such_token`；D=把模板 Actions key `['fx_smoke']→['fx_smoke_x']` 同时 handler.Fx=`fx_smoke_x`。发烟、慢放/截图看粒子与声。 | A 正常；B 视觉消失/换成声动作（若查表）；C 无效果；D 同步改仍正常、只改一边失效。若 C 与 A 无差别 → Fx 或被忽略，或另有全局 token 表。 |
| **FXH-T2** | P0 | **Action 1/4 与 Event 语义**：基于 FXH-T1 链：A 基线；B=onAdd handler Action 1→4；C=onRemove handler Action 4→1；D=删 onRemove handler 留 onAdd；E=onRemove handler 的 Event 改 OnAddToWorld（Action 仍 4）。录烟粒子与循环声。 | 若 1=Start/4=Stop：B 烟不出；C 烟正常出但消失不停/残留；D 烟/声随实体消失不停（或按 TTL 自灭）；E 在添加时即 Stop（立即取消）。若都正常 → 1/4 非 Start/Stop 或引擎有保护；若 D 无变化 → OnRemove 不是主停因。 |
| **FXH-T3** | P1 | **烟音 #108474 / OnRemove 停止**：A 基线；B=删 onRemove-sound handler；C=onAdd-sound 的 Fx 改 `fx_smoke`（视觉 key）；D=模板 Actions['fx_smoke_sound'] 指向 clone 的 TSoundHappening（换一个明显不同循环声）。发烟后录 70 s。 | A 循环声随烟出现/停止；B 无声视觉不变；C 调成视觉动作或无效；D 只改克隆单位。B 后声仍不停 → loop 生命周期不只靠 OnRemove→4；A 不停止 → 另有停声路径。 |
| **FXH-T4** | P1 | **共享隔离 / clone 写回**：clone `Fire_Incendie #34434` 整链 + `#47341`→L′ + 两 handler/Event→H′/E′ 接 U′；只改 H′ 的 `fx_fire` 为不存在值（或 Action 1→4）。不动原 #47341/#59031/#59032。另臂：原位改 #47341 的 #59031 Fx 为不存在值，看是否影响全部 9 个火单位。 | clone 链只改 U′，原版 #34434 与其它 8 个火单位不受影响；原位改 #47341 波及 9 个。clone 后不变 → U′ 外观/Actions 链没接上；原版被波及 → 漏 clone 共享件。 |
| **FXH-T5** | P2 | **T-34 间接可达实测**：不改数据的 T-34 用 HE #87906 命中可起火目标（FireTriggeringProbability 0.1，可重复）或死亡爆炸 #20901→Fire_Incendie；观察是否出现 `fx_fire` 对应的火场粒子/烟。另可把 HE 的 FireDescriptor 换成 clone 的 #34434（FxModule 用 clone launcher、Fx 改成无效果）看视觉是否消失。 | 预期 T-34 起火→Fire_Incendie 的 FxModule 触发 fx_fire 视觉。若视觉无变化 → T-34 起火可能另有视觉路径（TFireModule 侧/其它特效），BFS 可达 ≠ 已证运行时消费。 |
| **FXH-T6** | P2 | **运行时限定字段**：试通过 NDF 文本/编辑器给 clone 的 TFxHandler 写 `Parameters`/`Delay`（预期不能：属性表无定义）；若 lead 有 NDF 对象补字段通道，再试填 `FxDelay_Constant`/`FxParameter_*`（这些类在本库无 NDF 描述符可引用）。 | 预期当前 NDF/Schema 无法写入，编辑器无字段，只能列运行时/更老版本能力。若可写入并生效 → RTTI 家族（FxParameter_*、FxDelay_*、Missile 事件）可在本库启用；当前无样本，风险高。 |

## 8. 不确定项（open questions）

1. **`Action` enum 语义**：1 是否=开始/Play、4 是否=Stop；2/3/5… 是什么？无源码、RTTI 无 enum 名、原版只有 1/4。需 FXH-T2。
2. **`Fx` 的解析**：是“按单位 ApparenceModel→Depiction→TDepictionTemplate.Actions 查 1 段 key”，还是另有全局 fx_* 表？20/20 同名是强证据，但 `fx_fire` 也用于导弹 token/369 模板 Actions；FXH-T1 可判。
3. **`TModuleFxLauncherDescriptor.Apparence/Position`** 是否真用于定位对应模块槽？2/2 值都是 `'ApparenceModel'`/`'Position'`（与单位模块槽同名）但未测。
4. **`Parameters`(0x18) / `Delay`(0x28)** 为什么 NDF 没有：运行时填、旧版本字段、还是属于另一套导弹 FX launcher 数据？`FxParameter_Float/Int/Bool/Float3/OnGround`、`FxDelay_Constant/MissileCollision` 在本库无实例；`FxEvent_MissileStopPropulsion/MissileCollided` 无 NDF 类。哪个 `.ndfbin` 有这整套？
5. **动作名错位**：为什么火 `fx_fire` 指向 `TRAN[171] FX_Prod_Batiment_Base_Smoke_33_Call`、烟 `fx_smoke` 指向 `TRAN[186] FX_Tir_ObusHE`？是复用既有粒子序列/历史遗留，还是上下文/NamedParams 决定最终外观？未实测前不能凭名字改。
6. **4 个无 FxModule 烟单位**（#59029/#108760/#108802/#109801）模板里同样有 fx_smoke/fx_smoke_sound key、也指 #108474，却没有 handler：他们的可见烟/声来自哪里？为什么这 4 个拿不到 FxModule #102854，而测试烟 #115176 有？
7. **`FireWithHighSpreadProba #115188`** 没有 FxModule/ApparenceModel（只有 3 槽），但 `TFireModuleDescriptor` 有 10 个实例；它的火场是否完全没有视觉，还是走其它路径？
8. **Handlers 的执行顺序/广播**：`#102854` 排列是 [onAddVisual, onRemoveVisual, onAddSound, onRemoveSound]（不相邻成对）；引擎是按 Event 过滤后按顺序调，还是按 index 配对？未测。
9. **`Action 4` 的确切效果**：停止粒子发射、杀掉已有粒子、只关音，还是触发独立“结束”动作？对循环声 #108474，Action 4 停的是声源还是仅一次动作？FXH-T2/T3。
10. **#108474 循环时长**：为什么 11 个模板共享 `SFX_Looping_Smoke.wav/_LR.wav`（还有 4 个无 FxModule 模板也含该 key）？若 SoundStream 换成短声会怎样，循环由谁控制？
11. **匿名对象**：6/6 `top=False` 且无名字；编辑器新建/克隆后如何命名、是否必须匿名？mod 工具能否安全生成新 handler id？
12. **普通单位加 FxModule** 是否可行？全库 0 例；引擎 selector/controller 分派与校验未知。
13. **共享 launcher 的 per-instance 状态**：`TModuleFxLauncherInstance` 存在，但共享 handler 在多单位同时存在时 Action 1/4 是否互相干扰？未测。
14. **`TFXLauncher@Eugen`**（RTTI 3895）与 `TModuleFxLauncherInstance` 的关系？前者可能是旧式 FX 发射器；本库无 NDF 数据，未细查。

## 9. 证据与来源

**核心计数证据（全部全量只读复算，`data/ndf/everything.ndfbin`，375 类 / 126,019 对象）：**

- `TFxHandler`：class_id 174；6 对象（59031/59032/108469/108470/108471/108472）；3 个声明属性 prop id 1069/1070/1071；6/6 填充；全 `top=False`、无名字；6 条入边、6 条出边，如上。
- 6 个事件对象：3 个 `FxEvent_OnAddToWorld`（#81210/#111213/#111215）+ 3 个 `FxEvent_OnRemoveFromWorld`（#81211/#111214/#111216）；0 属性；每个入度 1。
- 2 个 launcher：`#47341`/`#102854`；20 条单位入边（9+11）；0 个 selector 入边；0 个 `TUniteAuSolDescriptor`。
- 20 个单位的模板：9 火模板全有 `["fx_fire"]`；11 烟模板（7 FxModule + 4 无 FxModule）全有 `["fx_smoke"]`、`["fx_smoke_sound"]`；20/20 一样本；#108474 入度 11。
- 9 个火动作：`TActionCall`→`TRAN[171] FX_Prod_Batiment_Base_Smoke_33_Call`；7 个烟动作：`TRAN[186] FX_Tir_ObusHE`；都带 3 个 NamedParams / 3 个 LocalVariables；样本值见 §3.2。
- `fx_*` 用量：`fx_fire` 444（369 Actions + 73 导弹 token + 2 本类）；`fx_smoke`/`fx_smoke_sound` 各 13（11 Actions + 2 本类）；`fx_propulsion_on/off` 各 433（360 + 73）。无 TRAN 名为 `fx_*`。

**来源：**

- `docs/modules/DEEP_PLAN.md` §2（格式/验收）；`data/reports/schema_reference.json` → `TFxHandler`
- `docs/modules/00-overview.md`、`docs/UNIT_SCHEMA.md:421`、`docs/NDF_DATA_GRAMMAR.md`、`docs/modules/03-visual.md`（grep FxHandler/FxModule 无专条，只参考 TActionCall / TDepictionTemplate.Actions 上下文）
- 关联深档：[`TSmokeModuleDescriptor`](../../../data/modules/deep/TSmokeModuleDescriptor.json)（fx_visual：fx_module 102854 / 4 handlers；4 个无 FxModule 烟单位）、[`TFireModuleDescriptor`](../../../data/modules/deep/TFireModuleDescriptor.json)（FxModule #47341 9 单位；Fire_Incendie 523 条 FireDescriptor）、[`TLinkTeamModuleDescriptor`](../../../data/modules/deep/TLinkTeamModuleDescriptor.json)（Fire*/Smoke* controller 家族）、[`TUniteDescriptor`](../../../data/modules/deep/TUniteDescriptor.json)（火/烟/测试实体）、[`TMouvementHandler_GuidedMissileDescriptor`](../../../data/modules/deep/TMouvementHandler_GuidedMissileDescriptor.json)（fx_fire 作导弹 token）、[`TSoundHappening`](../../../data/modules/deep/TSoundHappening.json)（#108474 11 模板）
- 社区/仓库资料：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:112,228`（FxModule | TModuleFxLauncherDescriptor | 20 | 烟雾/火焰实体的特效驱动；烟=SmokeDescriptor→Smoke_Fumi* 单位 + SmokeModule + FxModule）；`README.md:176`；`logs/2026-12-05/smoke-trial-0.4.0/NOTES.md:15`
- Toolkit：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`、`visuals.md`（读过；查 Fx / smoke / fire 无 FxModule/TFxHandler 条目）
- 逆向：`archive/shelved/reverse_engineering/re_rtti.txt:7255–7292`（及 3895、2049–2103）；`re_xrefs.pkl`（0xB0AAA0 附近字段注册）；`data/orig/WarGame3.exe.orig` 0x15aba70 起、0xB0AAA0 的注册；`data/orig/_ndfL_131544.orig` 抽取的 gamefx/vfx_bank/fxsystem NDF
- 旧资料：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:272`（6/3/share_optional）、`FIELD_GLOSSARY.md:218–226`（Fx*Token 命名）
- Web 检索（2026-12-21）：`TModuleFxLauncherDescriptor` / `TFxHandler` Eugen / `FxEvent_OnAddToWorld` / `Wargame Red Dragon fx_smoke fx_smoke_sound` 无相关命中
- 自检脚本（`%TEMP%`，只读）：`fx4.py`–`fx46.py`、`fxcheck.py`（全部只读 `core/ndf.py`；未改 NDF、未启动游戏）
- `docs/modules/deep/TFxModuleDescriptor.json`：文件不存在（已查）；用 `TModuleFxLauncherDescriptor` 自身 + `TSmokeModuleDescriptor` / `TFireModuleDescriptor` 深档替代；另读过 `TFiringHappening`、`TBombHappening` 深档作 happening 家族对照（本类不是 happening 叶子）。
