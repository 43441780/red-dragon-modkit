# TMouvementHandler_BarycentreModuleDescriptor · 移动处理器·重心模块描述符（深度档案）

> 状态 **needs_test**　·　置信度 **确定**（结构 / 计数 / 字段 / 引用 / EXPR / BFS = 回库重算；native RTTI 与“坐标平均”= 只读静态检查）/ **未实测**（运行时行为）
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544；1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性）——2026-12-22 只读重算。
> 另做 `WarGame3.exe` 只读静态检查（字符串 / RTTI / capstone 反汇编）；**没有启动游戏、没有改 NDF；§7 全部是 not_run 实验规格。**
> 机器可读版：[TMouvementHandler_BarycentreModuleDescriptor.json](../../../data/modules/deep/TMouvementHandler_BarycentreModuleDescriptor.json)　·　作者 `deep-barycentre`　·　2026-12-22

---

## 0. 一句话

**UnitBarycentre #114238 专用的“重心”移动处理器描述符：全库只有 1 个实例 #114242，只声明 1 个属性 `ControllerName='MouvementHandlerController'`，没有任何速度 / 加速度 / 转向数值。它由唯一 `TUniteDescriptorBarycentre #114238.Modules['MouvementHandler']`（Modules[3]）直接引用（无 TModuleSelector）。原生 `TMouvementHandler_Barycentre` 的静态代码把一组单位的 x/y/z 取算术平均来设置位置——重心是 native 代码算出来的，不在 NDF 字段里；UnitBarycentre 0 入边、top、不在 TAllUnits，只由 EXPR 名 `$/GFX/Everything/Descriptor_Unit_UnitBarycentre` 暴露。**

### 数据速览

| 项 | 值（everything.ndfbin 回算） |
|---|---|
| 类 / class_id | `TMouvementHandler_BarycentreModuleDescriptor` / **276**；375 个 NDF 类之一 |
| 实例 | **1** 个：**#114242**，`top=false`（没有 ClassNameForDebug / _ShortDatabaseName / DescriptorId） |
| 声明属性 | **1** 个：`ControllerName`（prop_id 1587，TableString） |
| 填充 | **1/1 = 100%**；值恒 `'MouvementHandlerController'`（STRG #10434） |
| ObjectReference 出边 | **0**（唯一字段是 TableString） |
| 唯一入边 | `TUniteDescriptorBarycentre #114238.Modules[3]`，key `MouvementHandler` → #114242（**ObjectReference 直挂，无 selector**） |
| selector | **0/559** 个 `MouvementHandlerController` selector 指向本类（Land 211 / Helicopter 69 / Airplane 279） |
| 可达单位根 | **1 / 4,846**（2,204 `TUniteAuSolDescriptor` + 2,641 `TUniteDescriptor` + 1 `TUniteDescriptorBarycentre`） |
| T-34 | **不在链上**（T-34 #19914 → selector #22640 → `TMouvementHandlerLandVehicleDescriptor #36088`；BFS 295 个对象不含本类） |
| 父对象 | #114238 `TUniteDescriptorBarycentre`：top=True、**0 入边**、BFS 7 个对象、EXPR `$/GFX/Everything/Descriptor_Unit_UnitBarycentre` |
| TAllUnits / 编辑器 | 不在 `TAllUnits.PlayableUnits`（2,225 项）；不在 `data/editor/project.json`；`/unit` 的单位列表看不到它 |
| 数值字段 | **无**。没有 Maxspeed、MaxAcceleration、TempsDemiTour、Mass、转向等任何可调参数 |

**最该记住的 7 条：**

1. **以 schema 为准：本类没有可调数值。** 只有 `ControllerName` 一个 TableString（prop_id 1587），改它不能调机动；严格 schema 也不允许加 Maxspeed 之类的字段（NDF_DATA_GRAMMAR §1.3）。
2. **挂法是直挂 ObjectReference。** `#114238.Modules[3]` 直接 → #114242，没有 `TModuleSelector`、没有 Selection。不要套用陆 / 海 / 空的 selector 三跳；导弹（360 弹）也走直挂，但那是另一个类 `TMouvementHandler_GuidedMissileDescriptor`。
3. **不是普通单位移动数据表。** 559 个 `ControllerName='MouvementHandlerController'` 的 selector 的 Default 只到 Airplane 279 / Land 211 / Helicopter 69；0 个到本类或 GuidedMissile。全库只有 1 个 UnitBarycentre、只有 1 个本类实例。
4. **三个名字要分清：** 本类（模块描述符，NDF 1 个 #114242）≠ `TUniteDescriptorBarycentre`（单位描述符，NDF 1 个 #114238）≠ `TUniteBarycentre`（运行时类，NDF 无对象；RTTI 有）。
5. **父对象是命名根，不是被引用对象。** #114238 0 入边、top=True、EXPR `$/GFX/Everything/Descriptor_Unit_UnitBarycentre`；不在 TAllUnits / 编辑器 project。改它没有第二个实例可隔离；它自己的 4 个槽 = Flags / Position / ApparenceModel / MouvementHandler。
6. **“重心”在 native 里。** RTTI：`TMouvementHandler_Barycentre : TMouvementHandler : TModuleInstance`；实例 vtable 0x19AE694 的 0-based 第 33 项 0xB2A180 累加容器成员三个 float（+0x30/+0x34/+0x38），除以计数，把 (Σx/N,Σy/N,Σz/N) 交给 0xB23780。**这是静态反汇编读法，未实机验证。**
7. **不要原样接到普通单位上。** 没有 selector 指向本类，普通单位不走这个 handler；该 native 逻辑依赖 this+0x160 的成员容器（由 slot 11 / 脚本路线填），普通单位是否具备未知（BARY-T4 会做破坏性验证）。

---

## 1. 它做什么：唯一实例与挂接链

```text
UnitBarycentre #114238  (TUniteDescriptorBarycentre; top=True; 0 入边; EXPR $/GFX/Everything/Descriptor_Unit_UnitBarycentre)
  Modules = [4 项]  (List<Map<TableString,ObjectReference>>)
  ├─ [0] 'Flags'            → #114239 TFlagsModuleDescriptor        { ControllerName='FlagsController'; InitialFlagSet=[97] }
  ├─ [1] 'Position'         → #114240 TPositionModuleDescriptor     { ControllerName='PositionController'; GfxDescriptorPorteur→#18535; PorteurMustBeVisible=True }
  ├─ [2] 'ApparenceModel'   → #114241 TApparenceModelModuleDescriptor{ ControllerName='MainApparenceController'; GfxDescriptor→#113507 }
  └─ [3] 'MouvementHandler' → #114242 TMouvementHandler_BarycentreModuleDescriptor
                                                                      { ControllerName='MouvementHandlerController' }   ← 本类
```

- **本类在 NDF 里只有 1 个对象 #114242**。对象只有 1 个属性，`ControllerName`（TableString #10434）→ `'MouvementHandlerController'`；1/1 填充（100%）。它没有 `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId`，也**没有 ObjectReference 出边**。
- **入边只有 1 条**（全库按值反查所有 ObjectReference，含 List/Map/MapList）：`#114238.Modules[3]` 的值 → #114242；源对象 1 个。**没有 TModuleSelector**、没有 `TModuleSelectorFilter.Descriptor`、没有其它单位类引用它。
- **父对象 #114238** 全库唯一 `TUniteDescriptorBarycentre`（另一个 NDF 类，class_id 275）：top=True、0 入边、`_ShortDatabaseName='Descriptor_Unit_UnitBarycentre'`、`ClassNameForDebug='UnitBarycentre'`、`DescriptorId` 原始 16 字节 `0000000000000000000000000f000000`、`GfxDescriptorPorteur→#18535`。它不是 `TAllUnits` 里的（2,225 个可玩单位）也不是编辑器 project 条目。
- **EXPR 名**：解析 `EXPR` ReferenceTree 得到 `$/GFX/Everything/Descriptor_Unit_UnitBarycentre` → #114238（15,874 个命名 slot；`IMPR` 328）。因此引擎可**按名字**找它，而不是从别处对象引用到它；这条事实 + top=True 是“命名根”读法的基础。
- **BFS**：#114238 的 ObjectReference 前向闭包 7 个对象 = `{#114238, #114239, #114240, #114241, #114242, #113507, #18535}`；#114242 自身闭包只有自身。全库 4,846 个单位根里**只有 #114238 一个**能到达 #114242。
- **T-34 负链**：`Unit_T34_85M #19914 → Modules['MouvementHandler'] → TModuleSelector #22640 → TMouvementHandlerLandVehicleDescriptor #36088`；T-34 BFS 295 个对象里 0 个本类 / `TUniteDescriptorBarycentre` / UnitBarycentre 闭包成员。

### 1.1 NDF 字段 vs native 行为

| 问题 | 证据 / 答案 |
|---|---|
| schema 说它有哪些属性？ | **只有 `ControllerName`**（TableString）。`schema_reference.json`：objects=1，props=[ControllerName]，used/total=1/1，samples=['10434']。`class_schema_all.json` 同。 |
| 它有没有重心坐标 / 权重 / 跟随列表字段？ | **没有。** 全部 1 个字段就是 ControllerName。NDF 数据里没有“成员列表”“权重”“半径”“偏移”等参数。 |
| 那重心行为从哪里来？ | **native 代码** `TMouvementHandler_Barycentre`（见 §4）：把列表成员位置求平均；列表与过滤对象由 native 状态 + 脚本/引擎路线设置，不是本类 NDF 字段。 |
| 用 TModuleSelector 吗？ | **不用。** Modules[3] 的值直接是 #114242。`TModuleSelector` 559 个 `MouvementHandlerController` selector 的 Default 只到 Land/Heli/Airplane。 |
| 它能作为普通单位的移动处理器模板吗？ | 不推荐 / 未测。schema 无速度字段；它依赖 this+0x160 的成员容器，普通单位不一定有。见 BARY-T4。 |

---

## 2. Schema 与唯一实例（全量）

### 2.1 声明属性：1 个，1/1 填充

| 属性 | prop_id | 类型 | 填充 | 值（#114242） | 作用 |
|---|---:|---|---:|---|---|
| **`ControllerName`** | 1587 | `TableString` | 1/1 (100%) | `'MouvementHandlerController'`（STRG #10434） | 控制器分派键：告诉引擎这是 MouvementHandlerController 的模块描述符。**不是**槽键 `'MouvementHandler'`，也不是类名 / 对象引用。 |

- 类索引 276，对象数 1，全部 1 个对象都只带这 1 个属性；没有别的声明属性，没有数值、ObjectReference、import 或 TRAN 字段。
- `DEEP_ERRATA` E-001 / E-004 的 `0x09+0xAAAAAAAA` import 误读**不适用于本类**：`ControllerName` 的原始类型是 0x07 TableString（值 10434），不是 0x09 Reference，也不是 TRAN 下标。
- 全库同样写 `'MouvementHandlerController'` 的对象 **1,192 个**：`TModuleSelector` 559 + `TMouvementHandlerLandVehicleDescriptor` 211 + `TMouvementHandlerHelicopterDescriptor` 69 + `TMouvementHandlerAirplaneDescriptor` 279 + `TMouvementHandler_GuidedMissileDescriptor` 73 + 本类 1。这个串是 controller 分派名，不是槽键。

```jsonc
// #114242 (TMouvementHandler_BarycentreModuleDescriptor; class_id 276; top=false; 1 prop)
{
  "ControllerName": "MouvementHandlerController"   // TableString STRG 10434
}
// 唯一父对象：#114238 TUniteDescriptorBarycentre.Modules[3] key "MouvementHandler" → #114242
```

### 2.2 父对象 UnitBarycentre #114238 的全部模块

| index | Modules key | 目标 | 类 | 关键值 / 备注 |
|---:|---|---:|---|---|
| 0 | `Flags` | #114239 | `TFlagsModuleDescriptor` | `ControllerName='FlagsController'`；`InitialFlagSet=[97]`（全库仅 UnitBarycentre 使用 97；见 `TFlagsModuleDescriptor` 深档） |
| 1 | `Position` | #114240 | `TPositionModuleDescriptor` | `ControllerName='PositionController'`；`GfxDescriptorPorteur→#18535`；`PorteurMustBeVisible=True`；没有 Radius/scan/InGeoDb/相机字段 |
| 2 | `ApparenceModel` | #114241 | `TApparenceModelModuleDescriptor` | `ControllerName='MainApparenceController'`；`GfxDescriptor→#113507`（`TGfxDescriptor`，`_ShortDatabaseName='GfxFeedbackPrincipal_Batiment'`，无 SousElements；不是 mesh/Depiction） |
| 3 | `MouvementHandler` | **#114242** | **`TMouvementHandler_BarycentreModuleDescriptor`** | `ControllerName='MouvementHandlerController'` — **本类唯一实例** |

- #114238 的 `GfxDescriptorPorteur→#18535`（`TGfxDescriptorPorteur`：`_ShortDatabaseName='GfxPorteurBatiment'`、`PlaqueSurLeSol=True`、`CreeSoundSlot=True`）；#114240 的 Position 也指 #18535。**#18535 全库有 4 个源**（TBaseUniteConstantes #18529、FOB 的 Position #34306、#114238、#114240），不是本类出边——改它会波及 23 个 FOB。
- UnitBarycentre **没有 TTypeUnit / Experience / Scanner / Damage / Fuel 模块**。它不是军械库 / 牌组单位（不在 TAllUnits），也不是 TUniteDescriptor 的实例（是另一个类 `TUniteDescriptorBarycentre`）。
- 对照：另外几个特殊单位 `UniteGhost #114236`（仅 Flags）、`BatimentGhost #114233`（Flags+Label）、`FakeTargetInGeoDB #114260` / `FakeTargetForShowRoom #115169`（Flags+Position+Visibility+ScannerConfiguration+Scanner）、`VictoryPoint #114261` 都**没有 MouvementHandler**。只有 UnitBarycentre 这 1 个带了本类的移动处理器。

### 2.3 全库“同类 controller 名”的分布

| 类 | 实例数 | 怎么接 | 有可调数值？ |
|---|---:|---|---|
| `TMouvementHandlerLandVehicleDescriptor` | 211 | TModuleSelector.Default（陆/步/舰） | 有：Maxspeed、MaxAcceleration、MaxDeceleration、TempsDemiTour、UnitMovingType、SpeedBonusOnRoad… |
| `TMouvementHandlerHelicopterDescriptor` | 69 | TModuleSelector.Default | 有：Maxspeed、UpwardSpeed、CyclicManoeuvrability、GFactorLimit、Mass… |
| `TMouvementHandlerAirplaneDescriptor` | 279 | TModuleSelector.Default | 有：Maxspeed、FlyingAltitude、MinimalAltitude、PhysicsConfiguration… |
| `TMouvementHandler_GuidedMissileDescriptor` | 73 | **直挂** `TUniteDescriptor.Modules['MouvementHandler']`（360 弹） | 有：Maxspeed、MaxAcceleration、AutoGyr、RangeChaos、失控扰动、FX token |
| **`TMouvementHandler_BarycentreModuleDescriptor`** | **1** | **直挂** `TUniteDescriptorBarycentre.Modules['MouvementHandler']`（1 条） | **无，只有 ControllerName** |
| 合计：写 `'MouvementHandlerController'` 的对象 | **1,192** | 559 selector + 211 + 69 + 279 + 73 + 1 | — |

- **559 个 selector 的分布**：Land 211、Airplane 279、Helicopter 69（合计 = 559）。0 个指向 GuidedMissile、0 个指向本类。
- 全库的 `TModuleSelector` 10,918 个；`MouvementHandlerController` 是唯一多目标类 controller（3 个 Default 类），与 `TModuleSelector` 深档吻合。
- 本类不是“7 把同型参数表”之一：它没有数值表，只有 native 算术。

---

## 3. 引用关系与全库分布

```text
(1) 唯一入边
TUniteDescriptorBarycentre #114238.Modules[3] key='MouvementHandler'
   ──ObjectReference 直挂，无 selector──▶ TMouvementHandler_BarycentreModuleDescriptor #114242
                                              ▲ 唯一实例，top=false，入边 1，出边 0

(2) 该单位（#114238）本身的入口
EXPR  $/GFX/Everything/Descriptor_Unit_UnitBarycentre  ──▶ #114238  (top=True)
   └─ 0 条 ObjectReference 入边；0 条 TModuleSelector；不在 TAllUnits / 编辑器 project
```

| 计数（2026-12-22 重算） | 值 |
|---|---:|
| 本类对象 | 1（#114242） |
| 本类声明的 ObjectReference 字段 / 出边 | 0 / 0 |
| #114242 入边（含嵌套 map/list 值） | 1 |
| #114242 入边源 | 1（#114238） |
| 指向本类的 TModuleSelector.Default | 0 |
| 指向本类的 TModuleSelectorFilter.Descriptor | 0 |
| 全库写 `'MouvementHandlerController'` 的对象 | 1,192 |
| 全库 unit roots（AuSol + TUnite + TUniteDescriptorBarycentre） | 4,846 |
| 可达 #114242 的 unit roots | 1（#114238） |
| #114238 的前向 BFS 对象数 | 7 |
| TAllUnits.PlayableUnits 含 #114238？ | 否（2,225 项中 0） |
| data/editor/project.json 含 UnitBarycentre / 114238 / 114242？ | 否（0 命中） |

- **T-34 不在链上**：`Unit_T34_85M #19914 → Modules['MouvementHandler'] → TModuleSelector #22640 → TMouvementHandlerLandVehicleDescriptor #36088`。T-34 的 BFS 295 个对象不含本类；T-34 的 25 个模块也无 UnitBarycentre 相关对象。
- **没有共享**：本类实例只有 1 个，引用它的只有 #114238；不能通过“共享 handler”影响多个单位。相反，**父对象是全局唯一根**（单例式）：原地改它虽只命中 1 个对象，但它是唯一模板，影响所有运行时使用它的逻辑。
- **不经 TModuleSelector**：全库 559 个 `MouvementHandlerController` selector 没有 1 个指向本类；本类也没有任何 selector wrapper。想“把本类换到另一个单位”不能走 selector 覆盖，只能改某个 Modules 槽的 ObjectReference 或加 selector（后者非原版做法）。
- **TUniteDescriptor 家族**：2,641 个 TUniteDescriptor 中 360 个 Missile_* 的 `MouvementHandler` 直挂 GuidedMissile；FOB 等其他 TUniteDescriptor 没有移动 handler；`TUniteDescriptorBarycentre` 是独立类，不计入 TUniteDescriptor。

---

## 4. 原生证据：“重心”到底在哪里

### 4.1 RTTI / 继承（re_rtti.txt + COL/CHD 解析）

| 项 | 值 |
|---|---|
| 实例类 | `TMouvementHandler_Barycentre`（re_rtti.txt **L7351**，`01EBA628`；RTTI 名以 `.?AV` 开头） |
| 描述符类 | `TMouvementHandler_BarycentreModuleDescriptor`（**L7352**，`01EBA660`） |
| 实例继承 | `TMouvementHandler_Barycentre → TMouvementHandler → TModuleInstance` |
| 描述符继承 | `TMouvementHandler_BarycentreModuleDescriptor → TMouvementHandlerDescriptor → TModuleDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → …` |
| 相关类 | `TUniteBarycentre`（L6598）、`TUniteDescriptorBarycentre`（L7872）、`TBaseUniteListWithEvent<TUniteBarycentre, OnKilledEvent>` + pool + singleton（L7873 / L7886 / L7887） |
| 实例 vtable | **0x19AE694**，连续 39 个 `.text` 指针（基类 `TMouvementHandler` 0x19ADD90 = 28） |
| 描述符 vtable | **0x19AE734**，21 个（基类 `TMouvementHandlerDescriptor` 0x19ADD38 = 19） |
| 字符串 | `0x19AE788` = "TMouvementHandler_BarycentreModuleDescriptor"；RTTI 名 `.?AVTMouvementHandler_BarycentreModuleDescriptor@IA@Eugen@@` 等 |

### 4.2 虚表关键槽（0-based，静态反汇编）

| instance vtable slot | 地址 | 做了什么（静态读法） |
|---:|---|---|
| **11** | `0xB2A650` | 先调基类 `0xB22BF0`；随后扫描输入数组（`[arg+8]` 指针，`[arg+0xC]` 计数，元素 **0xB4** 字节）找 `dword0==0x2D` / `0x2E` 且 `dword4==-1` 的条目，把 `entry+8` 写入 **this+0x160** / **this+0x164**，并清 **this+0x168**。 |
| **19** | `0xB2A160` | 调基类 `0xB08D90`，然后 `this+0x160 = 0`（初始化/清空）。 |
| **33** | `0xB2A180` | **重心算术**（见下）；`ret 8`，即两个参数。 |
| 1–8 | `0xB256F0`、`0xB289D0`、`0xB288F0`、`0xB28960`、`0xB289E0`、`0xB28960`、`0xB28A50`、`0xB28960` | slot 1 是析构（先设 vtable 0x19AE694 再调基类清理 0xB121C0）；2–8 多以“调基类”为主，例如 slot 2 `0xB289D0` 直接 `jmp 0xB1E340`；这些像属性/构造管线，没有第二个数据表。 |

**0xB2A180 的伪代码（按指令读）：**

```text
arg1 = 第 1 个参数（该函数以 ecx=this, [esp+4]=arg1, [esp+8]=arg2 调用）
list = this->0x160
if list == null: return
if list->0x30 == 0: return
S = (0,0,0); N = 0
for item in iterate(list):                          # container iterator: 0x514700
    if this->0x164 != null and 0xA77520(item, this->0x164): continue   # 跳过条件（语义未定）
    st = (item->0xE4) & ~3
    S += st[0x30], st[0x34], st[0x38]               # 三个 float
    call 0xA765F0(item, tmp)                        # 另取 +0x3C/+0x40/+0x44 三元组；不在 S 的累加里
    N += 1
if N == 0: return
this->0x168 = N                                      # 记计数
q = (S.x/N, S.y/N, S.z/N)                            # 除法用 edi=计数
call 0xB23780(arg1, q)                               # 写入/设置位置的目标函数
```

- 用于均值的是 `item+0xE4 → +0x30/+0x34/+0x38` 三个 float；`0xA765F0` 额外复制的 `+0x3C/+0x40/+0x44` 三元组**没有**进入 S 的累加（用途未定）。`0xB23780` 对 `arg1` 调用 `0x978360` 写一块结构；可以确定的是：**算术上的结果就是三个坐标的算术平均**。
- `this+0x164` 经 `0xA77520(item, filter)` 的谓词决定跳过；它可能是“排除的对象/组”，但语义未证。`N==0` 直接返回，不会写位置。
- **这属于静态反汇编，不是实机行为验证**。把 +0x30/34/38 叫作“位置”是依据偏移模式（`0xA765F0` 从 +0x3C/+0x40/+0x44 取另一组、`0x978360` 写结构）与类名推断；没有源码/PDB 的名字证实。

### 4.3 脚本/运行时旁证（EXE 字符串）

| 字符串 / RTTI | 位置（VA） | 推断 |
|---|---|---|
| `CreateUniteBarycentre` | 0x1DAFFE0 | 与 `TVariableUnitGroup` 方法名簇相邻（同簇还有 `CreateBaseUniteFromSave`、`CreateUnitFromPython`、`cpp_*`），推断是 `TVariableUnitGroup` 的 Python 方法 |
| `ChangeListUnitToFollow` | 0x1DAF634 | 与 `TUniteBarycentre` 相邻，推断是 `TUniteBarycentre` 的 Python 方法（“改变要跟随的单位列表”） |
| `ComputeBarycentreForUnitList` | 0x1DA3AC0 | 附近是 `ReinitHud` / `CreateHudElements` 等界面方法名簇 → 推断为 HUD / 界面侧计算单位列表重心的方法 |
| `UniteBarycentre` | 0x199BC68 / 0x1D95F5C | 单位 flag/名称字符串簇；可能对应 `#114239.InitialFlagSet=[97]`（未证） |
| `TVariableUnitGroup`、`TVariableUnitGroupManager`、`TVariableUnitGroupListener` | re_rtti 6605 / 7921 / 7922 / 7926 | 脚本侧（`ScriptLD`）的变量单位组类型；`CreateUniteBarycentre` 的上下文 |
| `TBaseUniteListWithEvent<TUniteBarycentre, OnKilledEvent>` + pool + `TSingleton<…>` | re_rtti L7873 / 7886 / 7887；`_sPoolStorage` mangled 名 0x1D69183 | 全局 TUniteBarycentre 单位列表的单例 / 池；存在 OnKilledEvent |
| TUniteBarycentre 的类字符串 | 0x1EA3784（RTTI）；0x19A2C6C（`_unite.TUniteBarycentre`） | Python 暴露类型 `_unite.TUniteBarycentre` |

- 这些名字说明**另有一条脚本/动态路线在创建和操作 TUniteBarycentre**；NDF 里看不到这条线的调用者。已解码全部 26 个出货 `.xyz`（Python 2.7 字节码）的 code objects，**没有任何 Barycentre 字符串**；因此调用点不在这些导出脚本里（可能在 C++、动态战役 native 逻辑或未导出资源；未证）。
- **没有任何一条证据支持**本类参与普通单位的寻路/速度/转向；它的 NDF 字段也没有这些数据。

---

## 5. 怎么用 / 怎么改

### 5.1 典型问题 → 该去哪

| 你想做的事 | 该去哪里 | 不要做什么 |
|---|---|---|
| 调一辆陆战单位的机动 | `TMouvementHandlerLandVehicleDescriptor`（如 T-34 的 #36088，经 selector #22640） | 不要改本类（没有可调字段） |
| 调直升机 / 固定翼 | `TMouvementHandlerHelicopterDescriptor` / `TMouvementHandlerAirplaneDescriptor`（均经 selector） | 同上 |
| 调导弹飞行 | `TMouvementHandler_GuidedMissileDescriptor`（360 弹直挂；见同桌深档） | 本类无 Maxspeed/AutoGyr 等字段 |
| 让一个单位“落在某个重心/平均值” | 本类 + native 的成员容器；脚本路线名 `CreateUniteBarycentre` / `ChangeListUnitToFollow` | NDF 字段里没有列表/权重/坐标可写 |
| 看 UnitBarycentre 的外形/反馈 | `#114241.ApparenceModel.GfxDescriptor→#113507`（`GfxFeedbackPrincipal_Batiment`）；`#114238.GfxDescriptorPorteur→#18535`；Position #114240 的 GfxDescriptorPorteur 也是 #18535 | 本类不是外观；也不要原地改 #18535（4 个源、23 个 FOB 共用） |
| 看/改它的 flag 或坐标 | `#114239.InitialFlagSet=[97]` / `#114240` Position | 不在本类 |
| 从游戏里点开它 | 不能。TAllUnits / 编辑器 project / `/unit` 列表没有它；只能 `ndf_explore.py object 114238` 或按 class_id 276 查 | 不要为了让它出现而加到 TAllUnits（那是可玩单位名单） |

### 5.2 操作步骤（只读优先）

1. **查**：`python core\ndf_explore.py object 114242 --depth 1`（看本类）或 `object 114238 --depth 1`（看父对象与 4 个槽）；或 `class-objs TMouvementHandler_BarycentreModuleDescriptor`。
2. **确认 schema**：本类唯一可写属性 `ControllerName`（prop_id 1587）。**保持原值** `'MouvementHandlerController'`；没有可安全替换的第二个原版值。
3. **要实验**：备份 `everything.ndfbin`，做副本。想单独改模块时：**clone #114242**（新 id），只把 `#114238.Modules[3]`（键 `MouvementHandler`）的 ObjectReference 改成 clone；不要碰 #114238 的其它槽。因为 #114238 是 0 入边命名根，**clone #114238 不会自动注册第二个 EXPR 名**，除非引擎/脚本会按新名或新引用取它；原版唯一活跃模板就是 #114238。
4. **不要挂到普通单位**：没有 selector 指向本类；普通单位的 `MouvementHandler` 走 selector → Land/Heli/Airplane。要测“硬挂本类”请只在副本做（BARY-T4），并预期可能静止/崩溃。
5. **脚本路线**：`TVariableUnitGroup.CreateUniteBarycentre()` 与 `TUniteBarycentre.ChangeListUnitToFollow(...)` 只在 EXE 字符串中见到（推断的 owner），未找到官方调用样例；不能当作已验证 API。
6. **实验后**还原副本；`tests` 全部 not_run，结果需回写。
7. **不要**往本对象添加 `Maxspeed` / `Mass` 等字段：严格 schema 会拒绝；若编辑器显示旧的 TRAN 或“跨类字段”，以 `schema_reference`/`class_schema_all` 的声明为准。本类不涉及 0x09+0xAAAAAAAA import。

---

## 6. 换算 / 公式 / 族内边界

- **NDF 数值换算：无。** 本类 0 个 Float32；不存在 `km/h=raw/52`、`m/raw74.2857` 等换算。不要套用导弹 / 陆战 handler 的公式。
- **native 的重心公式（静态推断）**：`position ≈ (Σx_i/N, Σy_i/N, Σz_i/N)`；`N` = 未被 `+0x164` 谓词跳过的成员数；`N==0` → 早退不写；计数另写 `this+0x168`。此公式来自 0xB2A180 反汇编，**未实机验证**。
- **“重心/质心”的语义边界**：名字是 barycentre，静态算术确实是平均坐标；但它是否是“镜头/队形/AI 的锚点”、是否每帧更新、是否带权重/插值，都没有证据。UnitBarycentre 没有 Damage/Scanner/TypeUnit 模块，因此它不像可战斗单位（不过不能排除引擎对它特判）。
- **族内区分**：本类是 375 个 NDF 类里 5 个 `TMouvementHandler*Descriptor` 之一（另 4 个：Land 211、Helicopter 69、Airplane 279、GuidedMissile 73）。本类唯一实例、无数据表。EXE RTTI 还见到 `TMouvementHandlerDynamicCampaignUnit(Descriptor)`、`TMouvementHandlerMimeticBattleGroup(Descriptor)`、`TFormationPseudoMouvementHandler(Descriptor)`、`TMouvementHandlerCinematicPathFinder` 等名字，但它们不在 `everything.ndfbin` 的 375 类里、没有 NDF 实例（是否在其它 ndfbin 未逐个核）。

---

## 7. 实验规格（全部 **not_run**；本 Agent 不启动游戏）

| ID | 要验证什么 | 做法（副本） | 未执行时的判读 |
|---|---|---|---|
| **BARY-T1** | 重心 = 成员坐标算术平均 | 在支持脚本的动态战役/场景中放 2–4 个可移动单位，调用 `CreateUniteBarycentre()`（实际绑定签名待确认）并用 `ChangeListUnitToFollow` 设成员；每 0.2 s 读 barycentre 位置，对比同刻成员的平均；N=2、N=3、移动成员各一组 | 若 = (Σx/N,Σy/N,Σz/N) → 支持 0xB2A180 读法；若不等 → 有插值/权重或只算部分成员，回到 +0x164 |
| **BARY-T2** | ControllerName 是否必需 | 副本把 #114242.ControllerName 改为不存在的 `'MouvementHandlerController_Test'`（或删属性）；运行会创建 UnitBarycentre 的动态战役（CampDyn_*），看日志/是否生成/崩溃 | 若失败/崩溃 → 分派键且必要；若照常 → 该路径可能未用此模块或可缺省（需先确认 UnitBarycentre 出现） |
| **BARY-T3** | 模块是否必需 | 副本删 #114238.Modules[3]（MouvementHandler→#114242），保留 3 槽；同场景创建 barycentre，看创建/位置/日志 | 崩溃 → 必需；创建但不动 → 位置更新确来自此 handler；无差 → 未用或另有实现 |
| **BARY-T4** | 能否硬挂普通单位（破坏性） | 副本克隆 T-34 #19914（或只改 selector #22640），把 T-34 的 MouvementHandler 直挂 #114242（或 selector.Default→#114242）；开一局，选中 T-34 下移动令，看是否移动/跳变/崩溃 | 静止不响应 → 只在有成员容器时写位置；崩溃 → 不可替代普通 handler；不要作为发布改法 |
| **BARY-T5** | 读 this+0x160/+0x164 与计数 | 在会创建 barycentre 的场景断 0xB2A650 / 0xB2A180，看 +0x160 容器、+0x164、+0x168、edi 与当时单位列表；调用 ChangeListUnitToFollow 前后对比 | +0x160 应指向含成员的容器；+0x164 语义（过滤/排除）待确认 |
| **BARY-T6** | flag 97 与 `UniteBarycentre` 字符串 | 副本把 #114239.InitialFlagSet 由 [97] 改为 [] 或别的值；运行同场景，看 unit 的 `UniteBarycentre` flag/标签或脚本分支是否随改 | 只影响按 flag 名查询的脚本分支，不直接证明本类代码；可判读 97 与字符串是否同一映射 |

> 以上为实验规格，**全部 not_run**；结果与判读由 lead 的统一测试通道回写。

---

## 8. 坑

1. **别把本类当 UnitBarycentre 描述符**：`TMouvementHandler_BarycentreModuleDescriptor`（#114242，模块）≠ `TUniteDescriptorBarycentre`（#114238，单位）≠ `TUniteBarycentre`（运行时类，NDF 无对象）。
2. **别加数值字段**：严格 schema 只有 ControllerName；`Maxspeed` 等属其它 handler；加了也不会被 schema 接受。
3. **别抄 selector 三跳**：本类与 GuidedMissile 是直挂 ObjectReference；Land/Heli/Airplane 才是 `TModuleSelector`。T-34 的链不经过本类。
4. **别用 selector 找本类**：559 个 MouvementHandlerController selector 0 个指向本类；本类没有 Selector/Default 包装。
5. **别挂给普通单位**：没有 selector、没有列表、没有数据；BARY-T4 未做，可能静止/崩溃。
6. **别乱改 ControllerName**：它是唯一字段、唯一原版值；删除/改串可能让模块分派失败。
7. **别只 clone 父对象**：#114238 是 0 入边、top=True、EXPR 命名根；clone #114238 不会自动注册新名；编辑器 project / TAllUnits 都不含它，/unit 列表看不到。
8. **别把 #18535 / #113507 当本类出边**：它们是 #114238 / #114240 / #114241 的引用；#18535 还有 TBaseUniteConstantes、FOB Position #34306 等入边（4 源），原地改会波及 23 FOB。
9. **别把 InitialFlagSet=[97] 当通用 flag**：全库仅 UnitBarycentre 使用 97（TFlags 深档）。
10. **静态≠实机**：0xB2A180 的坐标平均、+0x164 的跳过谓词、N==0 之后的行为、是否每帧运行，均未实测；测试全部 not_run。
11. **E-001 不适用本类**：ControllerName 是 0x07 TableString（10434），不是 0x09+0xAAAAAAAA import，也不是 TRAN 下标；但不要反向将别的类的 TRAN 读法套进来。

---

## 9. 未知项（open_questions）

1. 哪些官方脚本 / 地图调用 `TVariableUnitGroup.CreateUniteBarycentre` 与 `TUniteBarycentre.ChangeListUnitToFollow`？26 个出货 .xyz 中无 Barycentre 命中；动态战役（CampDyn_*）的调用点可能 native 或在未解码脚本中。
2. 0xB2A650 扫描的 **0xB4 字节条目数组**是什么（dword0==0x2D / 0x2E、dword4==-1 取出的两个条目）？是 TVariableUnitGroup、模块表，还是策略对象？
3. 0xB2A180 中 **+0x164** 的过滤谓词 0xA77520 是什么语义（排除自己 / 阵亡 / 队长 / 只取队内成员）？N==0 时位置保持什么状态？
4. **UnitBarycentre 实际用途**：动态战役 / 脚本锚点、镜头取景（`ComputeBarycentreForUnitList` 旁证）、队形跟随、AI，还是开发者内测对象？它没有 Damage/Scanner/TypeUnit 模块，是否会影响目标选取未知。
5. `InitialFlagSet=[97]` 是否就是 EXE 字符串 `'UniteBarycentre'` 的 flag id？在 0x9EC4D9 的 flag 名 if 链里看到该字符串，但未证明映射。
6. `TBaseUniteListWithEvent<TUniteBarycentre, OnKilledEvent>` 单例的职责（全局查找 / 池 / 事件广播）；barycentre 单位是否存档、重载是否重生。
7. 改 ControllerName / 删模块 / 硬挂普通单位的真实后果（BARY-T2 / T3 / T4）。
8. `TUniteDescriptorBarycentre.DescriptorId` 16 字节中末 4 字节 `0x0F` 的意义（仅 1 个实例，无法比较）。
9. EXE RTTI 中另外的移动类（DynamicCampaignUnit / MimeticBattleGroup / FormationPseudo / CinematicPathFinder）不在 everything 的 375 类里，也没有 NDF 实例；它们是否由其它 ndfbin 提供，未逐个文件核。
10. 是否有 UI 可观测（本类 / 该单位在 /unit、军械库都不显示）；是否仅供脚本/内部使用。

---

## 10. 证据与来源

**关键证据（详见 JSON `evidence` / `native_evidence`）：**

- **数据计数**：本类 class_id 276，1 个对象 #114242（top=false）；1 个声明属性 `ControllerName`（prop_id 1587，TableString #10434 `'MouvementHandlerController'`）；填充 1/1 = 100%；ObjectReference 出边 0。全库 375 类 / 126,019 对象 / 1,996 属性。
- **引用**：全库唯一入边 #114238.Modules[3]（key `MouvementHandler`）→ #114242，直挂无 selector；#114238 0 入边、top=True、EXPR `$/GFX/Everything/Descriptor_Unit_UnitBarycentre`；BFS 7；不在 TAllUnits（2,225 项）与 `data/editor/project.json`。
- **分布**：全库 `ControllerName='MouvementHandlerController'` 1,192 个 = 559 selector + 211 Land + 69 Heli + 279 Airplane + 73 GuidedMissile + 1 本类；559 个 selector 的 Default 只到 Land/Airplane/Heli，0 个到本类/GuidedMissile。4,846 个单位根仅 #114238 可到 #114242。
- **T-34 负链**：#19914 → selector #22640 → Land #36088；T-34 BFS 295 不含本类。
- **RTTI**：`TMouvementHandler_Barycentre : TMouvementHandler : TModuleInstance`；描述符 `… : TMouvementHandlerDescriptor : TModuleDescriptor`；实例 vtable 0x19AE694（39 项）、描述符 0x19AE734（21 项）；re_rtti.txt L7351-7352、6598、7872-7873、7886-7887。
- **native 重心**：0xB2A180（vtable[33]）累加 this+0x160 容器成员的 +0x30/+0x34/+0x38 float，除以计数 edi，交 0xB23780；0xB2A650（vtable[11]）准备 +0x160/+0x164/+0x168；0xB2A160（vtable[19]）清 +0x160。均为 capstone 静态反汇编。
- **脚本旁证**：EXE 字符串 `CreateUniteBarycentre`（0x1DAFFE0）、`ChangeListUnitToFollow`（0x1DAF634）、`ComputeBarycentreForUnitList`（0x1DA3AC0）、`UniteBarycentre`；RTTI TVariableUnitGroup（ScriptLD）、TVariableUnitGroupManager/Listener、TBaseUniteListWithEvent<TUniteBarycentre, OnKilledEvent> 单例；26 个出货 .xyz 中无 Barycentre。

**已查来源 / 工具：**

- `data/ndf/everything.ndfbin`（Build 131544，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）；`data/reports/schema_reference.json`；`data/schema/unit_schema/class_schema_all.json`、`unit_inventory.csv`、`units_index.json`。
- `docs/modules/DEEP_PLAN.md §2`、`docs/modules/DEEP_ERRATA.md`（E-001/E-004 已查，不适用）、`docs/NDF_DATA_GRAMMAR.md §1.3`、`docs/UNIT_SCHEMA.md` L570-571。
- 旧浅档 `docs/modules/04-move-sense.md`（只写 4 个主移动 handler，未收录本类）；对照深档：`TMouvementHandler_GuidedMissileDescriptor.md` L56、`TMouvementHandlerLandVehicleDescriptor.md`、`TModuleSelector.md §1-2`、`TModuleSelectorFilter.md`、`TFlagsModuleDescriptor.md`、`TGfxDescriptor.md`、`TGfxDescriptorPorteur.md`、`TPositionModuleDescriptor.md`、`TApparenceModelModuleDescriptor.md`、`TUniteDescriptor.md`、`TUniteAuSolDescriptor.md/.json`。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6598 / 7351-7352 / 7872-7873 / 7886-7887；`archive/research/WRG-Patcher-src/src/ndf/composition/wire/ReferenceTree.h`（EXPR 解析）。
- `WarGame3.exe`（30,103,040 B）只读：字符串 VA 0x19AE788 / 0x19AE694 / 0x19AE734 / 0x1DAFFE0 / 0x1DAF634 / 0x1DA3AC0；RTTI/COL/CHD 解析；capstone 反汇编 0xB2A650 / 0xB2A180 / 0xB2A160 / 0xB23780 / 0xA77520 / 0xA765F0。**未启动游戏。**
- 社区检索：`web_search` 查询 “Wargame Red Dragon UnitBarycentre / TUniteBarycentre / CreateUniteBarycentre / Barycentre modding” 未得到 Wargame 专属结果；`archive/research`（rd_mod、WGRD-Mod-Toolkit、WRG-Patcher）无 `Barycentre` 命中。**没有外部社区字段释义可用**；本档的 native 结论来自静态检查。

---

## 11. 与前档对账

- **旧浅档**：`docs/modules/04-move-sense.md` 的总览表与正文只列 Land / Helicopter / Airplane / GuidedMissile 四个移动 handler，**没提本类**——不是矛盾，是覆盖缺口；本档补上第 5 个。
- **既有深档**均已重算相符：
  - `TMouvementHandler_GuidedMissileDescriptor.md` L56：提到 `TUniteDescriptorBarycentre #114238 → TMouvementHandler_BarycentreModuleDescriptor #114242` 是另一条直挂 controller（本轮确认为 1 条入边）。
  - `TModuleSelector.md §2`：`MouvementHandlerController` 559 个 selector 的 Default = Land 211 / Heli 69 / Airplane 279；`MouvementHandler` 槽键 ↔ `MouvementHandlerController` controller 名的区分（本轮再算）。
  - `TFlagsModuleDescriptor.md`：#114239 `InitialFlagSet=[97]` 仅 UnitBarycentre。
  - `TGfxDescriptor.md` / `TGfxDescriptorModifyLevelBuild.md` / `TApparenceModelModuleDescriptor.md`：UnitBarycentre BFS 7、#113507 `GfxFeedbackPrincipal_Batiment`、#114241 的 GfxDescriptor 支路。
  - `TPositionModuleDescriptor.md`：#114240 三属性（ControllerName/GfxDescriptorPorteur/PorteurMustBeVisible）。
  - `TGfxDescriptorPorteur.md`：#18535 的四入边与 `GfxPorteurBatiment`。
- **没有发现旧档冲突**；本轮已用全量对象图重新验证。若以后有实验（BARY-T1..T6），以 `needs_test` 状态回写。
