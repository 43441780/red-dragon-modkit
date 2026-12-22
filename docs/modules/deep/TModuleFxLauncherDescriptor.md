# TModuleFxLauncherDescriptor · 模块特效发射器描述符（FxModule）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-fxlauncher` · 状态 **needs_test** · 置信度 **确定**（数据事实）
> （2 个实例、5 个声明属性、全部值、20 条入边 / 6 条出边、6 条 TFxHandler、20/20 外观 Actions 对齐、T-34 可达路径，全部由 `data/ndf/everything.ndfbin` 只读全量复算；运行时语义未实测，见 §7、§8。）
> 机器可读版：[`data/modules/deep/TModuleFxLauncherDescriptor.json`](../../../data/modules/deep/TModuleFxLauncherDescriptor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65…9dc2c8`，375 类 / 126,019 对象 / 2,641 个 TUniteDescriptor）+ `data/reports/schema_reference.json` + 只读 EXE/RTTI。**未启动游戏、未改 NDF。**

## 0. 一句话 + 速览

**`TModuleFxLauncherDescriptor` 是 20 个火/烟世界效果单位（9 个 `Fire_*` + 11 个 `Smoke_*`）挂在 `Modules['FxModule']` 上的共享特效发射器模块**：全库仅 2 个实例 —— `#47341`（`FireModuleFxLauncherDescriptor` / `FireFxController`，9 个火实体）与 `#102854`（`SmokeModuleFxLauncherDescriptor` / `SmokeFxController`，11 个烟实体）。它只有 5 个属性：`ControllerName` 选控制器，`Handlers` 列 6 条 `TFxHandler`（把 `FxEvent_OnAddToWorld` / `OnRemoveFromWorld` 接到 `fx_fire` / `fx_smoke` / `fx_smoke_sound` 与 Action 1/4），`Position` / `Apparence` 则只是与同单位模块槽同名的字符串 `'Position'` / `'ApparenceModel'`。它自己不含任何半径、时长、颜色或粒子参数；真正的视觉效果在 `TFxHandler` 的下游（`TDepictionTemplate.Actions` → `TSequencingActionHappening` / `TSoundHappening`）。

| 问题 | 结论 |
|---|---|
| 它是什么 | **`TUniteDescriptor.Modules['FxModule']` 的直挂模块描述符**（共享 launcher）；不是 `TModuleSelector`，也不是 `TFxHandler` |
| 实例 / 声明属性 | **2 个对象** `#47341` / `#102854`，均 `top=True`；**5 个声明属性** `_ShortDatabaseName`(813)、`ControllerName`(814)、`Handlers`(815)、`Position`(816)、`Apparence`(817)，2/2 全填；无 `ClassNameForDebug` |
| 谁引用它 | **20 条直接入边**全是 `TUniteDescriptor.Modules['FxModule']`：9 个 `Fire_*`→#47341、11 个 `Smoke_*`→#102854；**0 个 `TModuleSelector`**、0 个 `TUniteAuSolDescriptor`、其它类 0 |
| 它引用谁 | **6 条直接出边**：`Handlers` → 6 个 `TFxHandler`（47341→[59031,59032]；102854→[108469,108470,108471,108472]）；每个 handler 入度 1、每个 Event 入度 1 |
| 归属单位 | 20 个 `TUniteDescriptor`：9 个 `Fire_*`（WorldIndex **7**）+ 11 个 `Smoke_*`（WorldIndex **8**）；18 个在 `Modules[5]`，2 个测试单位在 `Modules[4]` |
| 值分布 | `Handlers`：`List[2]`×1、`List[4]`×1；`ControllerName`：`FireFxController`/`SmokeFxController` 各 1；`Position`=`'Position'`×2；`Apparence`=`'ApparenceModel'`×2；短名各 1 |
| 共享 | **两个 launcher 都共享（9 / 11 单位）**；6 个 `TFxHandler` 独占；烟音 `TSoundHappening #108474` 被 11 个烟模板共享 |
| T-34 | **间接可达**：`#19914 → DeathExplosionAmmo #20901 / HE #87906 → FireDescriptor #34434 Fire_Incendie → Modules['FxModule'] #47341 → #59031/#59032`；T-34 本体没有 `FxModule` 槽 |
| 运行时旁证 | RTTI 有 `TModuleFxLauncherDescriptor/Instance/Event/Parameter/Delay` 家族；EXE 反射在 **0xB0ACD0** 注册 `Handlers / Quiet / Position / Apparence`；**`Quiet` 不在 NDF schema**（偏移 0x28） |
| 最大坑 | 共享件（先 clone）；`Position`/`Apparence` 是字符串槽名不是引用；`Handlers` 里装的是 `TFxHandler`；`Quiet` 不能写进 NDF；T-34 只是闭包间接可达 |

## 1. Schema 与全量数据

### 1.1 类声明（5 个属性，prop id 813–817）

- `n.classes` 索引 **143**（`TModuleFxLauncherDescriptor`）；全库 375 类 / 126,019 对象（`core/ndf.py` 的 `ndf.load` 只读）。
- `n.properties` 中 `class_id=143` **只有 5 行**；2 个对象各恰 5 个属性，全部 `fill 1.0`。
- `data/reports/schema_reference.json` 的 `TModuleFxLauncherDescriptor` 条目：

```text
objects: 2
props: [
  { prop: "_ShortDatabaseName", type: "TableString", used: 2, total: 2, fill: 1.0, samples: ["15244", "27841"] },
  { prop: "Apparence",          type: "TableString", used: 2, total: 2, fill: 1.0, samples: ["5940"] },
  { prop: "ControllerName",     type: "TableString", used: 2, total: 2, fill: 1.0, samples: ["15245", "27842"] },
  { prop: "Handlers",           type: "List",        used: 2, total: 2, fill: 1.0, samples: ["List[2]", "List[4]"] },
  { prop: "Position",           type: "TableString", used: 2, total: 2, fill: 1.0, samples: ["5934"] }
]
```

| # | 属性 | prop id | 类型 | 填充 | 2 个实例的值（字符串下标） |
|---:|---|---:|---|---:|---|
| 1 | `_ShortDatabaseName` | 813 | TableString | 2/2 | `'FireModuleFxLauncherDescriptor'`（15244，→#47341）、`'SmokeModuleFxLauncherDescriptor'`（27841，→#102854） |
| 2 | `ControllerName` | 814 | TableString | 2/2 | `'FireFxController'`（15245，→#47341）、`'SmokeFxController'`（27842，→#102854） |
| 3 | `Handlers` | 815 | List → ObjectReference（`TFxHandler`，class 174） | 2/2 | `[59031, 59032]`（#47341，List[2]）、`[108469, 108470, 108471, 108472]`（#102854，List[4]） |
| 4 | `Position` | 816 | TableString | 2/2 | `'Position'` ×2（下标 5934） |
| 5 | `Apparence` | 817 | TableString | 2/2 | `'ApparenceModel'` ×2（下标 5940） |

**重要澄清**

- **没有 `Quiet`**：全库 `n.properties` 没有任何名为 `Quiet` 的属性，2 个实例也只有这 5 个属性，`schema_reference` 也没有。`Quiet` 只出现在 **EXE 运行时反射**（偏移 0x28），见 §4。
- 没有 `InitStage`、`Radius`、`TimeToLive`、`Altitude`、`SpreadProbability`、`Density`、`Parameters`、`Delay` 等字段；本类不是数值/参数表。
- 属性名 `Handlers` 在全库 `n.properties` 里只在 class 143 出现（只此一类），因此它是本类的识别属性。
- `schema_reference` 对 `_ShortDatabaseName` 的通用解释写着「Descriptor_ 前缀」——**对本类不成立**：两值都不带 `Descriptor_`，也不带首字母 `T`，只是各自的类名去 `T`。
- `Apparence`（无 `Model` 尾）是字段名，值才是 `'ApparenceModel'`；两者不要写反。
- 同名 `Apparence` / `Position` 还声明在 `TModuleGuidedMissileDescriptor`（class 226，3 个实例，值同为 `'ApparenceModel'` / `'Position'`，与 360/360 弹体的槽同名）——这是「字符串同单位模块槽寻址」的旁证（该深档），不是本类独有的字段。

### 1.2 两个实例的全量值

| launcher id | `_ShortDatabaseName` | `ControllerName` | `Handlers` | `Position` | `Apparence` | top | 直接入边 |
|---:|---|---|---|---|---|---|---:|
| **47341** | `FireModuleFxLauncherDescriptor` | `FireFxController` | `[59031, 59032]` | `Position` | `ApparenceModel` | True | 9 |
| **102854** | `SmokeModuleFxLauncherDescriptor` | `SmokeFxController` | `[108469, 108470, 108471, 108472]` | `Position` | `ApparenceModel` | True | 11 |

- 2/2 `top=True`；2/2 无 `ClassNameForDebug`；2/2 属性顺序为 813、814、815、816、817。
- `_ShortDatabaseName` 两个串在全库都只出现 **1 次**（即本字段自身），没有任何按名字的引用。
- `ControllerName` 两个串在全库也都只出现 **1 次**；没有任何 `TModuleSelector` 用它们做 controller 名。

**`Handlers` 指向的 6 条 `TFxHandler`（class 174）**

| # | TFxHandler | 所属 launcher → Handlers 下标 | Event → 事件对象 | `Fx` | `Action` |
|---:|---:|---|---|---|---:|
| 1 | 59031 | #47341 → [0] | `FxEvent_OnAddToWorld` → #81210 | `fx_fire` | 1 |
| 2 | 59032 | #47341 → [1] | `FxEvent_OnRemoveFromWorld` → #81211 | `fx_fire` | 4 |
| 3 | 108469 | #102854 → [0] | `FxEvent_OnAddToWorld` → #111213 | `fx_smoke` | 1 |
| 4 | 108470 | #102854 → [1] | `FxEvent_OnRemoveFromWorld` → #111214 | `fx_smoke` | 4 |
| 5 | 108471 | #102854 → [2] | `FxEvent_OnAddToWorld` → #111215 | `fx_smoke_sound` | 1 |
| 6 | 108472 | #102854 → [3] | `FxEvent_OnRemoveFromWorld` → #111216 | `fx_smoke_sound` | 4 |

- 6 条 handler 的入边**全部是 1 条**（各自只属于一个 launcher 的 `Handlers[i]`）；6 个 Event 对象也各入度 1；没有其它类引用它们。
- `#102854.Handlers` 的排列是 **[onAddVisual, onRemoveVisual, onAddSound, onRemoveSound]**：不是「add/remove 相邻成对」。要读 `TFxHandler.Event` + `Action`，不要按相邻下标猜。
- Action 与 Event 严格配对：3/3 OnAdd=1，3/3 OnRemove=4（Action 枚举语义未证，见 TFxHandler 深档）。
- 3 个 `Fx` token 的跨单位使用量（TFxHandler 深档）：`fx_fire` 全库 444 次（369 个模板 Actions key + 73 个导弹 `FxStartPropulsionToken` + 本类 2 次）；`fx_smoke` / `fx_smoke_sound` 各 13 次（11 个模板 Actions key + 本类 2 次）。它们不是 TRAN，也不是对象引用。

### 1.3 引用拓扑

```text
9 × TUniteDescriptor  Fire_*    (WorldIndex 7)
        │ Modules['FxModule']  (8 个在 Modules[5]；WargameFireForTestIA #115171 在 Modules[4])
        ▼
TModuleFxLauncherDescriptor #47341  _ShortDatabaseName='FireModuleFxLauncherDescriptor'
        │ ControllerName='FireFxController'  Position='Position'  Apparence='ApparenceModel'
        │ Handlers[0,1]
        ▼
TFxHandler #59031 (fx_fire, Action 1) ── Event → FxEvent_OnAddToWorld    #81210
TFxHandler #59032 (fx_fire, Action 4) ── Event → FxEvent_OnRemoveFromWorld #81211

11 × TUniteDescriptor Smoke_*   (WorldIndex 8)
        │ Modules['FxModule']  (10 个在 Modules[5]；WargameSmokeForTestIA #115176 在 Modules[4])
        ▼
TModuleFxLauncherDescriptor #102854 _ShortDatabaseName='SmokeModuleFxLauncherDescriptor'
        │ ControllerName='SmokeFxController'  Position='Position'  Apparence='ApparenceModel'
        │ Handlers[0..3]
        ▼
TFxHandler #108469 (fx_smoke,       Action 1) ── Event → #111213 FxEvent_OnAddToWorld
TFxHandler #108470 (fx_smoke,       Action 4) ── Event → #111214 FxEvent_OnRemoveFromWorld
TFxHandler #108471 (fx_smoke_sound, Action 1) ── Event → #111215 FxEvent_OnAddToWorld
TFxHandler #108472 (fx_smoke_sound, Action 4) ── Event → #111216 FxEvent_OnRemoveFromWorld
```

- 全库递归 `ObjectReference` 扫描：指向本类的直接入边**恰 20 条**，全部是 `TUniteDescriptor.Modules['FxModule']` 的 Map 项（9→#47341，11→#102854）；全库 `key='FxModule'` 的 Map 项也**恰 20 条**，与入边一一对应。**0 条**来自 `TModuleSelector`、`TUniteAuSolDescriptor` 或其它类。
- 直接出边**恰 6 条**，全部是 `Handlers` 列表元素 → `TFxHandler`。除 `Handlers` 外 4 个属性是 TableString，不产生对象出边。
- 20 个归属单位的 `Modules` 里**全部同时存在** `TypeUnit`、`Position`、`ApparenceModel`、`FxModule` 槽；`FxModule` **总是最后一项**（18 个在索引 5 / 6 槽；#115171、#115176 是 5 槽无 LinkTeam，索引 4）。
- 间接 handler–unit 关系 = 2×9 + 4×11 = **62** 条。

## 2. 20 个归属单位

### 2.1 9 个火焰实体（→ #47341，WorldIndex=7，全部 TUniteDescriptor）

| 单位 id | 名称（ClassNameForDebug） | `_ShortDatabaseName` | Modules 索引 | 外观模板（TDepictionTemplate） | `fx_fire` 动作对象 → TActionCall |
|---:|---|---|---:|---:|---:|
| 34434 | Fire_Incendie | Descriptor_Fire_Incendie | 5 | 81209 | 94140 → 102856 |
| 94570 | Fire_NapalmLeger | Descriptor_Fire_NapalmLeger | 5 | 111293 | 111966 → 112357 |
| 94874 | Fire_NapalmBuratino | Descriptor_Fire_NapalmBuratino | 5 | 111328 | 111992 → 112378 |
| 95915 | Fire_Napalm | Descriptor_Fire_Napalm | 5 | 111409 | 112037 → 112417 |
| 100861 | Fire_NapalmLourd | Descriptor_Fire_NapalmLourd | 5 | 111785 | 112215 → 112591 |
| 113261 | Fire_FireTest1 | Descriptor_Fire_FireTest1 | 5 | 113266 | 113267 → 113268 |
| 113269 | Fire_FireTest2 | Descriptor_Fire_FireTest2 | 5 | 113275 | 113276 → 113277 |
| 113283 | Fire_FireTest3 | Descriptor_Fire_FireTest3 | 5 | 113289 | 113290 → 113291 |
| 115171 | WargameFireForTestIA | ModernWarfareModularUnitFireDescriptorForTestIA | 4 | 115182 | 115184 → 115185 |

- 9 个单位用 **9 个互不相同**的模板（1:1）；每个模板的 `Actions` 只有 1 条 `['fx_fire']`（`TSequencingActionHappening`）。
- 9 个 `TActionCall` 的 Action 全是 `TRAN[171] FX_Prod_Batiment_Base_Smoke_33_Call`，`NamedParams` 都是 `parRadius`/`parHeight`/`parDensity`，各 3 个 `LocalVariables`（原文数据，名字看似错位，别「修正」）。样例外观：`#81209.Actions['fx_fire']` → `#94140` → `TActionCall #102856`（parRadius=Radius 2600×0.8、parHeight=5200、parDensity=0.5）——详见 TFxHandler 深档 §3.2。
- 火模板/动作对象/TActionCall 的入度都是 1（独占；`TPinnableValue`/常量可能共享，改前查）。

### 2.2 11 个烟幕实体（→ #102854，WorldIndex=8，全部 TUniteDescriptor）

| 单位 id | 名称（ClassNameForDebug） | `_ShortDatabaseName` | Modules 索引 | 模板 | `fx_smoke` 动作对象 → TActionCall | 声音 |
|---:|---|---|---:|---:|---:|---:|
| 94132 | Smoke_Fumi152mm | Descriptor_Smoke_Fumi152mm | 5 | 111212 | 111893 → 112323 | #108474 |
| 94209 | Smoke_Fumi122mm | Descriptor_Smoke_Fumi122mm | 5 | 111225 | 111912 → 112337 | #108474 |
| 94220 | Smoke_Fumi120mm | Descriptor_Smoke_Fumi120mm | 5 | 111225 | 111912 → 112337 | #108474 |
| 94234 | Smoke_Fumi203mm | Descriptor_Smoke_Fumi203mm | 5 | 111226 | 111913 → 112338 | #108474 |
| 94363 | Smoke_Fumi60mm | Descriptor_Smoke_Fumi60mm | 5 | 111268 | 111945 → 112348 | #108474 |
| 94377 | Smoke_Fumi105mm | Descriptor_Smoke_Fumi105mm | 5 | 111269 | 111946 → 112349 | #108474 |
| 94451 | Smoke_Fumi155mm | Descriptor_Smoke_Fumi155mm | 5 | 111212 | 111893 → 112323 | #108474 |
| 95156 | Smoke_Fumi81mm | Descriptor_Smoke_Fumi81mm | 5 | 111366 | 112012 → 112392 | #108474 |
| 96847 | Smoke_Fumi107mm | Descriptor_Smoke_Fumi107mm | 5 | 111269 | 111946 → 112349 | #108474 |
| 113378 | Smoke_FumiTest1 | Descriptor_Smoke_FumiTest1 | 5 | 113384 | 113385 → 113386 | #108474 |
| 115176 | WargameSmokeForTestIA | ModernWarfareModularUnitSmokeDescriptorForTestIA | 4 | 111366 | 112012 → 112392 | #108474 |

- 11 个单位映射到 **7 个唯一模板**：#111212（94132+94451）、#111225（94209+94220）、#111269（94377+96847）、#111366（95156+115176）各被 2 个单位共享；#111226、#111268、#113384 独占。
- 每个烟模板的 `Actions` 恰 2 条：`['fx_smoke']` → `TSequencingActionHappening`；`['fx_smoke_sound']` → `TSoundHappening #108474`（同一对象，**11 个烟模板共享**，入度 11）。
- 7 个 visual `TActionCall` 的 Action 全是 `TRAN[186] FX_Tir_ObusHE`，同样 3 个 NamedParams / 3 个 LocalVariables；样本 `#111212` → `#111893` → `#112323`（9100 / 13312 / 1.0，见 TFxHandler 深档）。

### 2.3 没有 FxModule 的火/烟实体（5 个）

- 火 10 个中的 `FireWithHighSpreadProba #115188` 只有 3 槽（无 `ApparenceModel` / `LinkTeam` / `FxModule`）。
- 烟 15 个中的 4 个没有 `FxModule`：`Smoke_FumiIncendie #59029`（模板 102855）、`Smoke_FumiNapalmleger #108760`（112356）、`Smoke_FumiNapalm #108802`（112377）、`Smoke_FumiNapalmlourd #109801`（112590）。
- 细节：这 4 个无 FxModule 的烟模板**也有** `['fx_smoke']` / `['fx_smoke_sound']` 两个 key，声音同样是 `#108474`，只是没有 handler 触发。**不要按 Fire_*/Smoke_* 名字假定一定有 FxModule**。

### 2.4 T-34：只是闭包间接可达

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor，本体没有 FxModule 槽)
  ├─ DeathExplosionAmmo #20901 (TAmmunition, FireTriggeringProbability=0.1) ─ FireDescriptor #34434
  └─ HE #87906 (TAmmunition, FireTriggeringProbability=0.1) ─────────────── FireDescriptor #34434
        Fire_Incendie #34434 (TUniteDescriptor, WorldIndex 7)
          └─ Modules['FxModule'] #47341 → Handlers[0]=#59031 / [1]=#59032
```

- `Unit_T34_85M #19914` 的 295 对象闭包含 `TModuleFxLauncherDescriptor #47341`、`TFxHandler #59031/#59032`；**0 个烟 launcher / 0 个烟 handler**；`TModuleFxLauncherDescriptor` 恰 1 个。
- **不要把「闭包可达」当作「T-34 自带 FxModule」**；给 T-34 加这个模块不是原版行为（全库 0 例普通地面单位带 FxModule）。

### 2.5 上游谁在用它（间接）

全库扫描（到 20 个火/烟实体的直接引用）：

| 上游字段 | 边数 | 分布 |
|---|---:|---|
| `TAmmunition.FireDescriptor` | 567 | **只统计 20 个 FxModule 单位内**的 5 个火实体：`Fire_Incendie #34434` 523，其余 11+13+2+18 在 4 个单位上；4 个测试火没有弹药入边。全类 568 条/6 个火实体：第 6 个 `FireWithHighSpreadProba #115188` 有 1 条（它没有 FxModule，不在本档 20 个单位内） |
| `TAmmunition.SmokeDescriptor` | 75 | 9 个烟实体（#94132 9、#94209 7、#94220 9、#94234 8、#94363 4、#94377 9、#94451 21、#95156 7、#96847 1）；2 个测试烟单位没有弹药入边 |
| `TFireModuleDescriptor.OverridenSpreadDescriptor` | 4 | → #34434 |
| `TFireModuleDescriptor.SmokeDescriptor` | 1 | #115174 → #115176 |

结论：这 20 个实体通常不是直接挂在武器上，而是「弹药 → FireDescriptor / SmokeDescriptor → 火/烟实体 → FxModule」链路；改一个 launcher 会沿所有权共享影响多个火/烟类弹药。

## 3. 它到底做什么（高置信推断）

### 3.1 模块角色

- 这是 `FxModule` 槽的模块描述符：单位加入/离开世界时，引擎按 `Handlers` 中各 `TFxHandler.Event` 触发对应动作（`FxEvent_OnAddToWorld` / `FxEvent_OnRemoveFromWorld` 决定时机）；`Fx` 是动作 token，`Action` 是动作代码（原版 OnAdd=1、OnRemove=4）。
- `ControllerName` 是模块控制器名（`FireFxController` / `SmokeFxController`），与所有模块描述符一样用于选择模块实现；没有 selector。
- `Position` / `Apparence` 给出同单位模块表的两个槽名：`'Position'`（`TPositionModuleDescriptor`）与 `'ApparenceModel'`（`TApparenceModelModuleDescriptor`）。20/20 单位都有同名槽；同名同值的字段也出现在 `TModuleGuidedMissileDescriptor`（3 实例）里且被该深档解读为槽名。**高置信推断**：launcher 用它们在宿主单位里找位置与外观（锚点/发射源），但无源码、未实测。

### 3.2 `Fx` token 的落点：20/20 对齐 TDepictionTemplate.Actions

实测（沿每个归属单位的 `Modules['ApparenceModel']`→`Depiction`→`TTimelyReceiverFactoryCarrier.DepictionTemplate`→`TDepictionTemplate.Actions`）：

| 组 | 单位 | 唯一模板 | Actions 的 1 段 key | 值 / 下游 |
|---|---:|---:|---|---|
| 火 | 9 | 9 | `['fx_fire']` | `TSequencingActionHappening` → `TActionCall`（`TRAN[171] FX_Prod_Batiment_Base_Smoke_33_Call`，9/9） |
| 烟 | 11 | 7 | `['fx_smoke']`、`['fx_smoke_sound']` | `TSequencingActionHappening` → `TActionCall`（`TRAN[186] FX_Tir_ObusHE`，7/7）；`TSoundHappening #108474`（11 模板共享） |

- `Handlers[i].Fx` 的 token 与该单位模板 Actions 的 key **20/20 同名、0 个 mismatch**：9 个火模板均只有 1 条 `fx_fire`；7 个带 FxModule 的烟模板均有 `fx_smoke` + `fx_smoke_sound` 两条。
- 因此**最高置信的结构推断**是：`TFxHandler.Fx` 按单位 `TDepictionTemplate.Actions` 的 1 段 key 查到真正的 Happening 并执行（FXH-T1 的实测由 lead 统一测试通道做；本档未启动游戏）。
- 直接下游样本：`#81209.Actions['fx_fire']`→`TSequencingActionHappening #94140`→`TActionCall #102856`（parRadius/parHeight/parDensity 3 键）；`#111212.Actions['fx_smoke']`→`#111893`→`TActionCall #112323`；`#111212.Actions['fx_smoke_sound']`→`TSoundHappening #108474`（`SFX_Looping_Smoke.wav` / `_LR.wav`，见 TFxHandler 深档）。
- **重要：本类没有引用任何 TDepictionTemplate，也没有引用动作对象**；对齐是 token 字符串的语义关联，不是 ObjectReference 边。

## 4. 运行时旁证（RTTI / EXE）

- `archive/shelved/reverse_engineering/re_rtti.txt:7268–7292` 出现：`TModuleFxLauncherDelay`、`FxDelay_MissileCollision`、`FxDelay_Constant`、`TModuleFxLauncherEvent`、`TModuleFxLauncherParameter`、`TFxHandler`、`TModuleFxLauncherDescriptor`、`FxEvent_OnAddToWorld` / `OnRemoveFromWorld` / `MissileStopPropulsion` / `MissileCollided`、`FxParameter_Float/Int/Bool/Float3/OnGround`、**`TModuleFxLauncherInstance`**、`TPropertyFastAndDumbReadWriteField<evector<refptr<TFxHandler>>>`。这些**不是** `n.classes` 里的 NDF 类（本库与 Fx 相关的类只有 5 个：`TGFxInstanceDirectRenderHandler` 49、`TModuleFxLauncherDescriptor` 143、`TFxHandler` 174、`FxEvent_OnAddToWorld` 205、`FxEvent_OnRemoveFromWorld` 206）。
- `data/orig/WarGame3.exe.orig` 文件偏移 **0x15aba70–0x15abbb4** 的字符串块：`TFxHandler`、`Event`、`Delay`、`TModuleFxLauncherDescriptor`、`Handlers`、**`Quiet`**、`Apparence`、`TModuleFxLauncherEvent`、`FxEvent_OnAddToWorld`、`FxEvent_OnRemoveFromWorld`、`FxEvent_MissileStopPropulsion`、`FxEvent_MissileCollided`、`TModuleFxLauncherParameter`、`FxParameter_*`。
- 用 capstone 只读核对 **0xB0ACD0–0xB0AD3C** 的运行时反射字段注册块（`Handlers` 的 NDF 属性名全库唯一，故该块就是本类的反射注册）：

```text
push 0x18 ; push 0 ; push 0x19ac6a8 ("Handlers")  ; call 0xb05c50   → Handlers   @ 0x18
push 0x28 ; push 0 ; push 0x19ac6b4 ("Quiet")     ; call 0x545460   → Quiet      @ 0x28   ← 只在运行时
push 0x34 ; push 0 ; push 0x193fc64 ("Position")  ; call 0xb05ad0   → Position   @ 0x34
push 0x38 ; push 0 ; push 0x19ac6bc ("Apparence") ; call 0xb05ad0   → Apparence  @ 0x38
```

- **`Quiet` 是 NDF schema 之外的运行时字段**：`n.properties` 无名为 Quiet 的属性（全表 grep 0 命中），2 个实例只 5 个属性，`schema_reference` 没有它。类型未从 NDF 判明（名字暗示静音/抑制，可能 bool，但无实例、无测试）。**不要把它当 NDF 字段填**；NDF「未设」≠ 0 / False。
- 其它 FX NDF 已复核：`data/orig/_ndfL_131544.orig` 抽出的 `gamefx.ndfbin`（95 类/7,411 对象）、`vfx_bank.ndfbin`（108/4,665）、`fxsystem.ndfbin`（6/6）都不声明 `TModuleFxLauncherDescriptor` / `TFxHandler`，也没有精确的 `fx_*` token。本类只存在于 `everything.ndfbin`。
- 旧抽样快照 `archive/shelved/bigmek_data/schema/class_schema.json:801–810` 也列 `unique_objects_in_samples=2`、`property_count=5`，字段/类型完全相同；旧 `editor_property_map.json` 的分类标签（weapon/gameplay/mobility）是自动分类，仅参考。
- Web 检索（2026-12-22）`TModuleFxLauncherDescriptor`、`FireModuleFxLauncherDescriptor`、`FxModule TFxHandler modding` 无本类说明；只找到通用工具/百科（如 [wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools)、[moddingSuite](https://github.com/is-consulting/moddingSuite)）。

## 5. 怎么用 / 怎么改

1. **找对层级**：`unit → Modules['FxModule'] → TModuleFxLauncherDescriptor → Handlers[i] → TFxHandler → Event`。只有 20 个火/烟实体带；**T-34 没有 FxModule 槽**，只在闭包中经 `DeathExplosionAmmo #20901` / `HE #87906` → `Fire_Incendie #34434` → `#47341` 可达。别去找 TModuleSelector（0 个）。
2. **选择模板**：火用 `Fire_Incendie #34434`（#47341 的 9 个火单位共享）；烟用 `Smoke_Fumi60mm #94363`（11 个烟单位共享 #102854；其外观模板 #111268）。原版 `#47341` 给 9 个单位、`#102854` 给 11 个单位——**要单改先 clone 整链**。
3. **最小 clone 链**（以烟为例，`#94363`）：clone `TUniteDescriptor #94363` → U′（连要改的兄弟模块一起：TypeUnit #103191、LinkTeam #81205、Position #103192、SmokeModule #103193、ApparenceModel #103194）；clone launcher `#102854` → L′（`_ShortDatabaseName` 改成不重复的非空名，`ControllerName` 保持 `'SmokeFxController'`）；clone 要用的 TFxHandler（如 #108469/#108471）与其 Event（#111213/#111215）；把 clone 的 handler 填进 `L′.Handlers`，把 `U′.Modules['FxModule']` 指向 L′。只读复用原 handler 会使其入度变 2（原版无先例，未测）；要改 handler 内容必须连 handler/Event 一起 clone。
4. **改视觉/声音**：真正要改的是 `TFxHandler.Fx` / `Action` / `Event` 与单位 `TDepictionTemplate.Actions` 的同名 key（20/20 对齐）。先 clone 模板（烟 4 个共享模板 111212/111225/111269/111366 各 2 单位；其余独占；火 9 个模板 1:1），保留旧 key 或加新 key 并同步新 token；也可以保留 key 名只 clone 改 `TSequencingActionHappening`→`TActionCall` 的值（#94140→#102856 火，或 #111893→#112323 烟）。**改 Fx 但模板无同名 key 预期无效**（未测）。
5. **改挂点**：`Position='Position'`、`Apparence='ApparenceModel'` 是字符串槽名，不是引用；20/20 单位有这两个槽。如果改单位模块槽键，要同步改这两值（未测）；不要删掉对应模块槽。
6. **改声音**：`fx_smoke_sound → TSoundHappening #108474`（被 11 个烟模板 Actions 共享）；`SoundDesc→#111218→TSoundStream #111896`（`SFX_Looping_Smoke.wav`），`SoundDescLR→#111219→#111898`（`_LR.wav`）。要换声必须 clone 整链并把模板 `Actions['fx_smoke_sound']` 指向 clone；不要改 #108474。
7. **不该改的**：共享 launcher #47341/#102854、共享 handler/Event、共享 TSoundHappening #108474 等；不要给普通单位硬加 FxModule（全库 0 例）；不要照 RTTI 把 `Quiet` 写进 NDF。
8. **要改数值**：烟半径/存活/高度 → `TSmokeModuleDescriptor`（Radius/TimeToLive/Altitude）；火蔓延/伤害/时长 → `TFireModuleDescriptor`；本类不控制这些。
9. 写回后按 §7 走 lead 的统一测试通道（本档 7 个实验全部 `not_run`）。

## 6. 坑（Pitfalls）

1. **不是「选择器」也不是「handler」**：本类是 `Modules['FxModule']` 的模块描述符（2 个共享实例）；`TFxHandler` 才是 `Handlers[i]` 的 6 条「事件→FX 动作」条目。别把 6 条 handler 当模块，也别把 `TModuleFxLauncherDescriptor` 填进 `Handlers`。
2. **共享雷区**：`#47341` 被 9 个火单位共享、`#102854` 被 11 个烟单位共享；原地改 `Handlers`（或引用它的 handler 的 Fx/Action/Event）会同时改 9/11 个单位。只改一个单位：clone 单位 → clone launcher → clone 要改的 handler/Event，再换 `U′.Modules['FxModule']`。
3. **别找 selector/别放到地面单位**：0 个 `TModuleSelector` 指向这 2 个 launcher；0 个 `TUniteAuSolDescriptor` 带 FxModule。`FireFxController`/`SmokeFxController` 两个串全库各只出现 1 次（都在本字段），不是 selector 的 controller 名。
4. **`Apparence`/`Position` 不是引用**：是 TableString 槽名，2/2 = `'ApparenceModel'` / `'Position'`；不是对象 id、类名或资源路径。字段名是 `Apparence`（无 Model），值是 `'ApparenceModel'`；别写反。
5. **`_ShortDatabaseName` 不按单位规律**：两值是 `'FireModuleFxLauncherDescriptor'` / `'SmokeModuleFxLauncherDescriptor'`，**没有 `Descriptor_` 前缀**也不带首 `T`；全库按名字的引用只有它自己 1 次。别套 `Descriptor_Fire_*`。
6. **`Handlers` 顺序不是成对**：`#102854` = [addVisual, removeVisual, addSound, removeSound]；要看 `TFxHandler.Event`+`Action`，不能按相邻下标猜 add/remove。
7. **`Handlers` 是 List，非 Map**：列表顺序/数量就是行为；原版 6 个 handler 入度都 1，没有 handler 共享。clone launcher 但沿用原 handler 再改 handler = 同时改原 launcher。
8. **`Quiet` 陷阱**：NDF class 143 只声明 5 个字段，没有 Quiet；EXE 的 Quiet 在偏移 0x28，只是运行时字段；2 个实例无此值。NDF 未设 ≠ False。`InitStage`/`Parameters`/`Delay` 也都不存在于本类 schema。
9. **ControllerName 不能写错**：本类用 `'FireFxController'` / `'SmokeFxController'`；不是 `'FireController'` / `'SmokeController'`（TFire/TSmoke），也不是 `'FireApparenceController'` / `'SmokeApparenceController'`（ApparenceModel）。
10. **只有 20 个火/烟实体带 FxModule**：火 10 个中 `FireWithHighSpreadProba #115188` 没有；烟 15 个中 `#59029/#108760/#108802/#109801` 没有（这 4 个烟模板里其实有 fx_smoke/fx_smoke_sound key，只是没有 handler）。别按名字假定。
11. **Fx token 不是 TRAN/对象引用**：它是 `TFxHandler.Fx` 的 TableString；必须与单位模板 `Actions` 的 1 段 key 同名（20/20）。只改 launcher 的 Handlers 不能凭空造出模板 key；只改模板 key 而 handler.Fx 不同名预期失效（未测）。
12. **别碰共享下游**：烟音 `TSoundHappening #108474` 被 11 个烟模板 Actions 共享（含 4 个无 FxModule 的烟模板）；4 个烟模板各被 2 个单位共享。原位改会波及多个单位；先查入度、先 clone。
13. **没有数值**：本类没有 Radius/TimeToLive/Altitude/SpreadProbability/Density；这些分别在 `TSmokeModuleDescriptor` / `TFireModuleDescriptor` 与下游 `TPinnableValue`。别在 launcher 上找「烟多久/多大」。
14. **别给普通单位硬加 FxModule**：全库 0 例；除 launcher 外还需要 `TDepictionTemplate.Actions` 有同名 key、同单位有 Position/ApparenceModel 槽，引擎是否接受未知。先 clone 火/烟实体做实验。
15. **T-34 只是间接可达**：T-34 本体没有 FxModule；`#19914` 的 295 对象闭包只有 `#47341`、`#59031/#59032`（0 个烟）。不要把 BFS 可达当成「T-34 自带特效发射器」。

## 7. 建议实验（全部 `not_run`，由 lead 统一测试通道执行）

| id | 实验 | 预期 / 判据 |
|---|---|---|
| **FXL-T1** | **FxModule / Handlers 必需性**（P0）：clone `Smoke_Fumi60mm #94363` 整链 U′（含 TypeUnit/LinkTeam/SmokeModule/Position/ApparenceModel）、clone 引用它的烟幕弹并令 `SmokeDescriptor→U′`（或测试通道直接生成 U′）。A=完整（FxModule 用 #102854 的 clone）；B=U′ 删 `Modules['FxModule']` 项（保留 ApparenceModel）；C=保留 FxModule 但 `Handlers=[]`。发烟，慢放/截图+录音。 | A 有烟柱+循环声；B 无烟无声（15 个烟的 ApparenceModel 网格是 `Rien.Ase2NdfBin` 空占位，TSmoke 深档）；C 同 B。若 B 仍出烟→另有第二 FX 路径；若 C 与 B 不同→空列表有特殊语义。 |
| **FXL-T2** | **Position / Apparence 槽名语义**（P0）：基于 FXL-T1 A 链。A=基线；B=`Apparence='NoSuchApparence'`；C=`Position='NoSuchPosition'`；D=`Apparence='SmokeModule'`（同单位错误槽名，或 TypeUnit）；E=只改单位 `Modules['ApparenceModel']` 的槽键、launcher.Apparence 保持原值。发烟对比粒子/声。 | 若为同单位模块槽查表：B/D/E 烟视觉消失或报错，C 位置缺失/丢 FX；A 正常。若全不变→可能只是 legacy/编辑器元数据。记录「无效槽名是模块不加载还是静默回退」。 |
| **FXL-T3** | **ControllerName dispatch**（P1）：基于 FXL-T1 A 链。A=`SmokeFxController` 基线；B=`NoSuchFxController`；C=`FireFxController`（另一 launcher 的值）；D=`SmokeController`（TSmokeModuleDescriptor 的值，属于别类）；E=`SmokeApparenceController`。发烟看粒子/声/加载日志。 | B/D/E 可能不实例化或无效果；C 是否仍按模板 Actions 查 `fx_smoke` 未定；A 正常。五臂都无差别→ControllerName 对直挂模块可能只做元数据/不做加载分派。记录硬校验/崩溃。 |
| **FXL-T4** | **共享隔离 + clone 写回**（P1）：A=clone `#94363`→U′、`#102854`→L′、clone 4 个 handler/Event 填回 L′.Handlers，L′ 接入 U′；仅把 L′.Handlers[0] 换成 clone 且 `Fx='fx_no_such_token'`。用烟幕弹分别生成 U′ 与原版 #94363 对比。B=另开存档直接改原 `#108469.Fx` 为不存在 token，发原版烟，看 11 个烟单位是否全失 visual。 | A 只 U′ 的 visual 变化（可能无烟但循环声仍在），原版与其他 10 个单位不受影响；B 11 个烟单位 visual 同时失效。A 波及原版→漏 clone（handler/Event/ApparenceModel/模板链）；B 只影响一个→共享关系理解错。 |
| **FXL-T5** | **Handlers 顺序 / 事件分派**（P2）：clone `#102854`→L′（4 handler 全 clone）。A=原序；B=倒序；C=[addVis, addSound, removeVis, removeSound]；D=末尾追加一个 clone 的 OnAdd visual handler（同 fx_smoke、Action 1）。挂 clone 烟单位发烟。 | A–C 应相同（按 Event 分派，不按 index）；D 若双份叠加/多触发一次→每个 handler 独立执行。若 B/C 出现 remove/add 错配→引擎按 index 配对，必须保持原序（未证）。 |
| **FXL-T6** | **`_ShortDatabaseName` 的作用/约束**（P2）：clone `#102854`→L′，A=原值；B=`MySmokeFx`；C=空串；D=另一实例的值 `FireModuleFxLauncherDescriptor`（重名）。挂 clone 烟单位发烟，检查加载/编辑器显示/存档重开。 | 预期只有显示受影响、FX 不变；若空串/重名导致加载失败或工具找不到→它是必需 ID。原版两值不重名且各用 1 次，仍应保持唯一非空。 |
| **FXL-T7** | **运行时字段 Quiet**（P2）：先试通过 NDF schema/编辑器给 clone launcher 加 Quiet 属性（任意类型）——预期无字段可填/被拒。若 lead 有内存/二进制补丁通道：在 clone launcher 的运行时实例 +0x28 试写 0/1（不动原版），发烟看是否静音。 | NDF 无法表达（无 property id、schema 无、实例无）；若 bool 且静音生效，只能列为运行时可选，不能写 NDF；若无效/崩溃→另有含义或需配对设置。 |

## 8. 不确定项（open questions）

1. **Quiet**：EXE 的运行时反射在 0x28 注册了它（同块有 Handlers/Position/Apparence），但 NDF 类/2 实例都没有，类型和默认值未知。它是不是「静音/抑制 FX」的 bool？运行时是否由代码按某条件填？别的版本 NDF 会有吗？
2. **Apparence / Position 的精确语义**：2/2 值与同单位模块槽键同名、20/20 单位确有这两个槽、`TModuleGuidedMissileDescriptor` 也有同名同值字段——但运行时是否真去 `Modules` 按字符串查槽、查到后用来做什么（位置锚点？粒子附着？仅校验？），无源码、无实验。
3. **ControllerName 的 dispatch 规则**：`'FireFxController'` / `'SmokeFxController'` 是否对应运行时 C++ 控制器类？改成不存在值会静默无效、报错还是崩溃？直挂模块是否根本不看 ControllerName？
4. **为什么烟 4 条 handler（视觉+声音、各 OnAdd/OnRemove）而火只有 2 条（无声音）？** handler 数量/是否带声音是自由配置，还是被模板 Actions 的两个 key 决定？给火加声音 key + 声音 handler 会有效吗？
5. **Handlers 的执行语义**：按 Event 过滤后全部调用，还是按 index 配对？列表顺序是否影响结果？同一 Event 配多个 handler 是否都触发（FXL-T5）？同一条 handler 被 2 个 launcher 共用会怎样？
6. **4 个无 FxModule 的烟实体**（#59029/#108760/#108802/#109801）模板里同样有 fx_smoke/fx_smoke_sound key、也指 #108474，却没有 handler——它们的烟/声从哪来？为什么这 4 个与 `FireWithHighSpreadProba #115188` 没有 FxModule，而测试烟 #115176 有？
7. **共享 launcher 的 per-instance 状态**：RTTI 有 `TModuleFxLauncherInstance`；共享的 9/11 个单位同时存在时，Action 1/4 是否互相干扰？是否每单位各一份实例？
8. **`_ShortDatabaseName` 的用途/约束**：全库没有任何按它的引用；可能是编辑器/调试名。是否必须唯一非空？改名后存档/加载/工具是否检查？
9. **能否给普通 `TUniteDescriptor` / `TUniteAuSolDescriptor` 单位新增 FxModule？** 全库 0 例；除 launcher 外还需要 `TDepictionTemplate.Actions` 同名 key 与 Position/ApparenceModel 槽，引擎是否接受、行为如何未知。
10. **RTTI 中但本库没有 NDF 类/实例的家族**：`TModuleFxLauncherInstance` / `TModuleFxLauncherEvent` / `TModuleFxLauncherParameter` / `TModuleFxLauncherDelay`、`FxDelay_Constant` / `FxDelay_MissileCollision`、`FxParameter_*`、`FxEvent_MissileStopPropulsion` / `FxEvent_MissileCollided`。是历史遗留、其它 FX NDF 数据（已查 gamefx/vfx_bank/fxsystem 均无），还是别的版本能力？
11. **命名规律**：为什么两个 `_ShortDatabaseName` 等于各自类名去 T，而不是单位的 `Descriptor_*` 规律（如 `Descriptor_Fire_Incendie`）？工具自动命名还是手工？
12. **改挂点字符串的风险**：只改 ControllerName/Position/Apparence 而不换单位模块、不 clone handler，是否比改共享 Handlers 更安全/更易失效？无实测。
13. **下游名字错位**（与 TFxHandler 深档共享）：火 `fx_fire`→`FX_Prod_Batiment_Base_Smoke_33_Call`、烟 `fx_smoke`→`FX_Tir_ObusHE`——为什么/是否靠 NamedParams 上下文而非名字决定外观？未实测前不能按名字「修正」。

## 9. 证据与来源

**核心计数（全部只读全量复算，`data/ndf/everything.ndfbin`，375 类 / 126,019 对象）：**

- `TModuleFxLauncherDescriptor`：class_id 143；2 对象（47341、102854）；5 个声明属性 prop id 813–817；2/2 全填、2/2 `top=True`、无 `ClassNameForDebug`。
- 入边 20（9+11），全部 `TUniteDescriptor.Modules['FxModule']`；0 selector、0 TUniteAuSolDescriptor；全库 `FxModule` key 恰 20 条。
- 出边 6 → 6 个 `TFxHandler`（59031/59032/108469/108470/108471/108472）；每个 handler 入度 1。
- 20 个单位的模板与 handler.Fx 20/20 对齐；9 火模板唯一、7 烟模板；4 个烟模板各被 2 单位共享；#108474 入度 11。
- T-34 闭包 295 对象，含 #47341 与 #59031/#59032，0 个烟 launcher/handler；路径 DeathExplosionAmmo #20901 → #34434 → #47341（HE #87906 同）。
- 上游（本档 20 个 FxModule 单位范围）：`TAmmunition.FireDescriptor` 567 条（5 火实体，#34434 523；全类 568 条/6 火实体，另 1 条→无 FxModule 的 #115188）；`TAmmunition.SmokeDescriptor` 75 条（9 烟实体）；`TFireModuleDescriptor.OverridenSpreadDescriptor` 4 条；`TFireModuleDescriptor.SmokeDescriptor` 1 条。
- `Quiet`：`n.properties` 0 命中、2 实例无；EXE 0xB0ACD0 注册块有（0x28）。`Handlers` 属性名全库唯一（用于确认注册块归属）。
- 其它 NDF：gamefx 95 类/7,411 对象、vfx_bank 108/4,665、fxsystem 6/6，均无本类。

**来源：**

- `docs/modules/DEEP_PLAN.md` §2（格式/验收）；`data/reports/schema_reference.json` → `TModuleFxLauncherDescriptor`
- `docs/UNIT_SCHEMA.md:477`；`docs/NDF_DATA_GRAMMAR.md`（§1 类型表、§4.2 Modules 为 MapList/直挂值）；`docs/modules/03-visual.md`、`docs/modules/00-overview.md`（grep `FxModule`/`FxLauncher`/`TModuleFxLauncherDescriptor`：无本类专条，只作 TDepictionTemplate.Actions 外观语境）
- 关联深档：[`TFxHandler`](../../../data/modules/deep/TFxHandler.json)（6 handler、Event/Fx/Action、20/20 Actions 对齐、T-34 可达、RTTI/EXE 背景）、[`TSmokeModuleDescriptor`](../../../data/modules/deep/TSmokeModuleDescriptor.json)（fx_visual：#102854、11/15 烟单位）、[`TFireModuleDescriptor`](../../../data/modules/deep/TFireModuleDescriptor.json)（#47341 9 单位；#34434 523 条 FireDescriptor）、[`TModuleGuidedMissileDescriptor`](../../../data/modules/deep/TModuleGuidedMissileDescriptor.json)（同名字段 Apparence/Position 的槽名对照）、[`FxEvent_OnAddToWorld`](../../../data/modules/deep/FxEvent_OnAddToWorld.json)、[`FxEvent_OnRemoveFromWorld`](../../../data/modules/deep/FxEvent_OnRemoveFromWorld.json)
- 社区/仓库：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:112`（`FxModule | TModuleFxLauncherDescriptor | 20 | 烟雾/火焰实体的特效驱动`）、`:228`；`README.md:176`；`logs/2026-12-05/smoke-trial-0.4.0/NOTES.md:15`（烟单位自带 SmokeModule 与 FxModule）
- Toolkit：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`、`visuals.md`（查 FxModule / FxLauncher / Quiet 无命中；只有通用特效/材质说明）
- 逆向：`archive/shelved/reverse_engineering/re_rtti.txt:7268–7292`（及 7255–7260）；`data/orig/WarGame3.exe.orig` 文件偏移 0x15aba70–0x15abbb4（字段名串）、0xB0ACD0–0xB0AD3C（反射注册，只读 capstone）；`data/orig/_ndfL_131544.orig` 抽出的三个 FX NDF
- 旧资料：`archive/shelved/bigmek_data/schema/class_schema.json:801–810`（旧快照：2 unique objects、同 5 字段）
- Web（2026-12-22）：`TModuleFxLauncherDescriptor` / `FireModuleFxLauncherDescriptor` / FxModule TFxHandler modding 无本类说明；仅通用工具（[wgrd-cons-tools](https://github.com/ev1313/wgrd-cons-tools)、[moddingSuite](https://github.com/is-consulting/moddingSuite)）与百科
- 自检脚本（`%TEMP%`，只读）：`fxlauncher_analyze.py` → `fxlauncher_analysis.json`（`core/ndf.py` 全量遍历）；另用只读 pefile/capstone 复核 EXE 注册块。**未改 NDF、未启动游戏。**

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- web_search（2026-12-22）："TModuleFxLauncherDescriptor" Wargame Red Dragon、"FireModuleFxLauncherDescriptor"、"FxModule TFxHandler modding" — 没有本类说明；仅通百科/工具（https://github.com/ev1313/wgrd-cons-tools 、https://github.com/is-consulting/moddingSuite 、https://www.pcgamingwiki.com/wiki/Wargame:_Red_Dragon），与字段语义无关
