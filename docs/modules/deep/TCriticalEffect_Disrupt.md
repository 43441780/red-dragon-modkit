# TCriticalEffect_Disrupt · 致命伤·扰乱 / 直升机尾桨受损（深度档案）

> 状态 **needs_test**（数据面与 EXE 静态接线：**确定**；实际行为语义：**强推测** —— 社区 `Tail Rotor Hit` 的定性一句 + 本轮 EXE 反汇编发现的移动状态机路径，尚未在游戏内实测；7 条实验全部 `not_run`）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`）；标本 `Unit_AH1E_Cobra #20306`。  
> 机器可读版：[TCriticalEffect_Disrupt.json](../../../data/modules/deep/TCriticalEffect_Disrupt.json) · 作者 deep-disrupt · 2026-12-21

## 1. 一句话 & 在链上的位置

**直升机专属的“尾桨受损”后向暴击。** 全库只有 1 个实例 `#55614`，只挂在 `TCriticalEffectModuleDescriptor #43694 CriticalEffectModule_Helico` 的 `EffectsOnRear[1]`；后方受击暴击掷中 `Roll {7:9}` 后，**10 秒**内进入“尾桨受损 / 失控”状态。社区 Wargame Fandom 的 Critical Hits 列表把这同一 Token 写成：

> **Tail Rotor Hit: Affected helicopter loses control and spins until the timer expires.**

本轮还从 EXE 找到机制（不是只有社区一句话）：`TCriticalEffect_Disrupt` 的效果类型枚举是 **12**；Apply 把 `TModernWarfareDamageModule` 实例的字节 **`+0x1D1` 置 1**，到期清 0；`TMouvementHandlerHelicopter` 的移动状态机读这个字节。**#43694 被全部 262 架直升机共用**；T-34 不在链上，不适用。

```text
Unit_AH1E_Cobra #20306  (TUniteAuSolDescriptor，262 架直升机之一)
 ├─ Modules["CriticModule"] → TModuleSelector #30794  (CriticalEffectController，Default)
 │    └─ TCriticalEffectModuleDescriptor #43694  CriticalEffectModule_Helico
 │         ├─ EffectsOnRear[0]  #55613 ReduceHelicoManiability  {3:6}   60s  ×0.25  "Collective malfunctioning"
 │         ├─ EffectsOnRear[1]  #55614 Disrupt                 {7:9}   10s         "Tail rotor damage"   ← 本类
 │         └─ EffectsOnRear[2]  #55615 DieDieDie               {10:10}          "Tail rotor destroy"（无 TimeOut = 即死）
 └─ Modules["MouvementHandler"] → TModuleSelector #30897 → TMouvementHandlerHelicopterDescriptor #43796
      └─ CriticalEffectModule → #43694（同一对象）
         CyclicManoeuvrability 130 · TorqueManoeuvrability 110 · TempsDemiTour 2 · UpwardSpeed 2600 · Maxspeed 14560
```

- **全库 1 个对象**：`#55614`，class_id **150**；15 个 `TCriticalEffect_*` 类共 133 个实例，本类与 `ReduceHelicoManiability`、`DieDieDie` 同为最少（各 1 个）。
- **它是叶子**：3 个声明属性全是 Map / Float32 / LocalisationHash，没有 `ObjectReference`；全库递归扫描 **0 条出边**，**唯一直接入边**是 `#43694.EffectsOnRear[1]`。
- **只有 3 个字段**：`Roll`、`Token`、`TimeOut`（prop id 894–896；类声明顺序 Roll, Token, TimeOut；实例 3/3 全填）。**没有 Multiplier / Damages / LossRatio 等任何强度字段**。
- **覆盖**：`#43694` 有 70 条入边 = selector `#30794.Default`（262 个单位）+ 69 个 `TMouvementHandlerHelicopterDescriptor.CriticalEffectModule`；逐单位两条路 262/262 都是 `#43694`，0 mismatch。
- **别名要分清**：Token 是 `Tail rotor damage`（社区称 Tail Rotor Hit）；相邻 10:10 的 `#55615` Token 是 `Tail rotor destroy`（即死）。旧中文译名「致命效果干扰」/「致命伤·中断」都太泛，本档案用「尾桨受损（短时失控）」。

## 2. 声明属性（3/3，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 唯一原值 | 改法 / 坑 |
|---|---|---:|---|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 1/1 | 在 CE 后向表里被抽中的区间 | **`{7:9}`** | 保持 1≤lo≤hi≤10、在 `Bounds {1:10}` 内；后表 {3:6}、{10:10} 已被占，别盲改重叠。见 §4.2 |
| **`Token`** | `LocalisationHash` | 1/1 | 暴击提示文本哈希（UI 文案） | **`59119659438273`** → `Tail rotor damage` | 可换其它 hash；只是文案，不要用它反推机制。见 §6 |
| **`TimeOut`** | `Float32` | 1/1 | 状态持续秒数 | **`10.0`** | 直接写秒；0/负值/缺省行为未知。EXE 的 slot 14 读的就是这个偏移 `[this+0x28]`。见 §6 |

> `schema_reference.json` 的 `objects=1`、`props=3`（各 used=1、fill=1.0、samples `None` / `10.0` / `Tail rotor damage`）与回库一致；**`Roll` 的 sample `None` 只是 Map 类型的采样显示方式，实例真值是 `{7:9}`**。

### 2.1 `TimeOut` 是唯一的“强度”旋钮

本类没有 `Multiplier`、`Damages`、`Limit*`、`LossRatio` 等任何数值字段；能调“效果”的只有：

- **`TimeOut`**：失控持续多久（原版 10 秒）。EXE 里 `TCriticalEffect_Disrupt` vtable slot 14 = `0x532910` 是 `fld dword ptr [ecx+0x28]; ret`，正是返回本字段；`TCriticalEffectModuleInstance` 把它加到当前时间上排到期。
- **`Roll`**：多大概率抽中（原版 `{7:9}`）。
- **`Token`**：提示文案，不影响行为。

所以**不能在 NDF 里调“打转更猛/更弱”**；要有强度差，只能改引擎代码，或换别的效果类（例如 `ReduceHelicoManiability` 的 0.25 倍操控、60 秒）。

### 2.2 `TimeOut` 对应的运行时状态

`TCriticalEffectModuleInstance` 的添加路径 `0xC50C50` 会：用 slot 15（`GetEffectType`）得到类型 12 → 用 slot 14 得到 TimeOut → 把 `当前时间 + TimeOut` 写进活动效果表；`tick 0xC5F920` 到期后调 `0xC597E0` 移除。本类的 slot 11 把 `TModernWarfareDamageModule` 的 `+0x1D1` 置 1、slot 12 清 0 —— 所以 `TimeOut` 是“**这个布尔旗保持多久**”，不是伤害、不是每跳间隔。

## 3. 唯一实例 `#55614` 全字段

| 字段 | 类型 | 值 |
|---|---|---|
| 对象 | `TCriticalEffect_Disrupt` | `#55614`（class_id 150；无 `ClassNameForDebug`） |
| `Roll` | `Map<Int32,Int32>` | `{7:9}`（raw `Int32 7 → 9`，闭区间，3 个面） |
| `Token` | `LocalisationHash` | `59119659438273` → en **`Tail rotor damage`**；fr `Dégâts rotor queue`；ru `Повреждение РВ`；tc `尾部螺旋槳受損` |
| `TimeOut` | `Float32` | `10.0` 秒 |

**引用**：全库 126,019 个对象的 `ObjectReference / List / MapList` 递归扫描 → 只有 1 条边指向 `#55614`：`TCriticalEffectModuleDescriptor #43694` 的 `EffectsOnRear[1]`。`#55614` 没有出边。

## 4. 所在 CE `#43694`：直升机后向表与概率分区

### 4.1 `#43694` 全表（回库）

`_ShortDatabaseName = 'CriticalEffectModule_Helico'`，`ControllerName = 'CriticalEffectController'`，`Bounds {1:10}`，`TerrainCriticalEffectTimer 5.0`，**无 `EffectsFromTerrain`（属性缺省，不是空列表）**。

| 方向 | 索引 | id | 类 | Roll | TimeOut | 其它 | Token |
|---|---:|---:|---|---|---|---|---|
| `EffectsOnFront` | 0 | 55605 | `LimitPrecision` | {5:6} | 60 | Limitation 0.05 | `Targeting system hit` |
| `EffectsOnFront` | 1 | 55606 | `LimitPrecision` | {5:6} | 60 | Limitation 0.05, LimitOnMG=True | （无） |
| `EffectsOnFront` | 2 | 55607 | `RemoveAmmo` | {7:9} | — | LossRatio 0.5 | `Ammo box hit` |
| `EffectsOnFront` | 3 | 55608 | `DisableShoot` | {10:10} | 60 | — | `Fire control malfunctioning` |
| `EffectsOnSides` | 0 | 55609 | `ReduceSpeed` | {4:6} | 60 | Multiplier 0.5 | `Transaxial hit` |
| `EffectsOnSides` | 1 | 55610 | `LoseFuel` | {7:9} | 60 | LossRatio 0.25 | `Fuel leak` |
| `EffectsOnSides` | 2 | 55611 | `LoseFuel` | {10:10} | — | LossRatio 1.0 | `Turbine failure` |
| `EffectsOnSides` | 3 | 55612 | `AddDamages` | {10:10} | — | Damages 2.0 | （无） |
| `EffectsOnRear` | 0 | 55613 | `ReduceHelicoManiability` | {3:6} | 60 | Multiplier 0.25 | `Collective malfunctioning` |
| **`EffectsOnRear`** | **1** | **55614** | **`Disrupt`** | **{7:9}** | **10** | — | **`Tail rotor damage`** |
| `EffectsOnRear` | 2 | 55615 | `DieDieDie` | {10:10} | — | — | `Tail rotor destroy` |

### 4.2 后向 Roll 分区（`Bounds {1:10}`）

| Roll | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 效果 | 空 | 空 | ← #55613 → | | | | ← **#55614 本类** → | | | #55615 |

- 后表三条**互不重叠**；`{7:9}` 占 3 个整数。**若** Roll 是把 Bounds 1–10 均匀掷 d10（CE 档案的强推测，未实测），则后向暴击条件概率 = **3/10 = 30%**（假设暴击已发生）。
- 1–2 是**空档**：后向暴击掷到 1–2 时什么也不发生（或至少没有对应效果；按 CE 档案的读法）。
- `#43694` 的 `EffectsFromTerrain` 缺省；地形暴击不经过它。

## 5. 覆盖：262 架直升机、69 个 handler、70 条 CE 入边

### 5.1 CE #43694 的 70 条入边

- `TModuleSelector #30794.Default` × 1（#30794 的 ControllerName=`CriticalEffectController`，被 **262** 个 `TUniteAuSolDescriptor` 的 `Modules['CriticModule']` 引用）；
- `TMouvementHandlerHelicopterDescriptor.CriticalEffectModule` × **69**（69 个直升机 handler 全部 → `#43694`）。
- `#43694` 没有其它类的入边；`#55614` 的直接入边只有 `#43694.EffectsOnRear[1]` 1 条。

### 5.2 逐单位演练（两条路）

| 路径 | 结果 |
|---|---|
| `Modules['CriticModule']` → selector → `Default` | 262 个单位 → `#43694` |
| `Modules['MouvementHandler']` → selector → Default（handler）→ `CriticalEffectModule` | 262 个单位 → `#43694`（0 mismatch） |
| 这 262 个单位的 `UnitMovingType` | 全 **6**（全库 `UnitMovingType=6` 共 541 = 262 直升机 + 279 固定翼） |
| 其余 1,942 个单位 | 不在链上（CE 分布：#34437 774 / #34411 436 / #34537 372 / #45192 279 / **#43694 262** / #35338 49 / #43401 12 / #43388 10 / #43434 10 = 2,204） |

**样本链**：`Unit_AH1E_Cobra #20306` → CriticModule selector **#30794** → **#43694**；MouvementHandler selector **#30897** → handler **#43796** → `CriticalEffectModule` **#43694**。`#30794` 服务 262 单位；`#30897` 与 `#43796` 各服务 **11** 单位。另一个样本 `Unit_AH1_Cobra #20304` → MH selector #30885 → handler #43784。

### 5.3 T-34 不适用

全库唯一的 `#55614` 只在直升机 CE `#43694`。T-34 `#19914` → `CriticModule` selector `#20888` → CE `#34437 CriticalEffectModule_Chenilles`（774 单位，无本类）；T-34 的 `MouvementHandler` 是陆地 handler `#36088`，不读 `+0x1D1`。即使把本类硬加进 T-34 的 CE（会写 T-34 的 `TModernWarfareDamageModule` 字节），没有直升机移动状态机消费者，**预期无可见效果**（DR-T6 待验）。

## 6. 语义：EXE 静态分析 + 社区证据（本轮新增）

### 6.1 先给结论

| 问题 | 答案 | 证据强度 |
|---|---|---|
| 它是干什么的？ | 直升机被后方暴击命中后，**10 秒**“尾桨受损 / 失控打转”状态 | 社区原文 + EXE 移动状态机路径；**未实测** |
| 会直接禁止开火吗？ | 没有找到武器管理器直接读它；**不支持**“直接停火”读法（但需注意 slot 22/23 的通用“不可用”谓词） | EXE：slot 11 只写 `+0x1D1`；直接读它的是移动状态机 + 伤害模块的两个虚谓词 |
| 会直接扣血/下坠/击毁吗？ | 没有伤害字段；是否因失控丢高度、坠毁未知 | 无直接证据；需 DR-T1/T3 |
| 有没有强度值？ | 没有；只有布尔旗 + 10 秒 | 3 个声明属性，无 Multiplier |
| 哪些单位？ | 全 262 架直升机（只后向） | 回库 262/262 |

### 6.2 vtable：Disrupt 的 effect type = 12

- RTTI：`.?AVTCriticalEffect_Disrupt@IA@Eugen@@` @ `0x1EE63EC`（`archive/shelved/reverse_engineering/re_rtti.txt:8465`；TD `0x1EE63E4`）；COL `0x1BC0CB8` → **vtable `0x19C1188`**（17 个槽，0..16）。构造器 `0xC57950`（alloc `0x30`），由类工厂 `0xC54B10`（`0xC54B73` push 类名 `0x19C15E0`）注册。EXE 里本类唯一的说明字符串是 **`Disrupt.`**（`0x19C15F8`）。
- **slot 15（offset `0x3C`）**：`0x5438C0` = `mov eax,0xC; ret` → **效果类型枚举 12**。同类兄弟的 slot 15 值：ReduceSpeed=1、ReduceRotation=2、LimitPrecision=3/4（按 `[this+0x30]` 字节分支）、ReduceHelicoManiability=5、LoseFuel=6（TimeOut>0 时）、IncreaseFuelConsumption=7、LimitVision=8、ReduceIdentification=9、DisableShoot=10、DisableShootInMotion=11；**AddDamages / DieDieDie / EvacuateAirplane / RemoveAmmo = 0**（非计时，立即效果）。
- **slot 14**：`0x532910` = `fld dword ptr [ecx+0x28]; ret` → 返回 `TimeOut`（10.0）。
- **slot 13**：`0x57A260` = `xor al,al; ret 4` → 本类没有 `Multiplier` 比较（有 Multiplier 的类用 `0xC582D0` 比较 `[arg+0x2C]` 与 `[this+0x2C]`）。
- **slot 10**：`0xC512D0` → 添加前的适用性检查（bool）。
- **slot 11 = Apply**：`0xC5EFF0`；**slot 12 = Remove/reset**：`0xC59D20`。

> 这张“slot 15 就是类型枚举”的表是逐类读 vtable 得到的经验映射，与 `TCriticalEffectModuleInstance` 里 `call [vtable+0x3C]` 后的分支相吻合；没有 RTTI enum 名，所以是“强静态证据”，不是源码级证明。

### 6.3 Apply/Remove：写的是 `TModernWarfareDamageModule` 的字节 `+0x1D1`

- **Apply**：Disrupt 的 slot 11 = `0xC5EFF0`，先通过 `[0x202e330]+0x38` 的注册表解析出目标单位的运行时对象，再在 **`0xC5F0AA`：`mov byte ptr [eax+0x1D1], 1`**。
- **Remove**：slot 12 = `0xC59D20`，在 **`0xC59DDA`：`mov byte ptr [eax+0x1D1], 0`**。
- **目标对象是 `TModernWarfareDamageModule`**（不是 descriptor）：该字节在 `TModernWarfareDamageModule` 的 vtable slot 11 = `0xCA4900`（状态复制函数，`0xCA4C32` 逐字节复制 `+0x1D1`）里被复制；其序列化器 `0xC96650`（由该类的 slot 5 / slot 7 在 `0xCA2813` / `0xCA28F3` 调用）也读写 `+0x1D1`；本次 `.text` 线性反汇编扫描中，显式写 `+0x1D1` 的指令只有 Disrupt 的 `0xC5F0AA` 与 `0xC59DDA`。
- **调度**：`TCriticalEffectModuleInstance`（vtable `0x19C1708`）的添加 `0xC50C50` 与到期 `0xC597E0` 都会调用 per-effect slot 12（复位基线）→ 再对同类型存活条目调 slot 11（置为生效）。添加时把 `当前时间 + slot 14 的 10.0` 写进活动表；`tick 0xC5F920` 到期。
- 这个 flag 是**布尔**：没有层数、没有倍率；两次 Disrupt 同时存在也还是把同一字节置 1。重复触发是刷新还是延长，见 DR-T5。

### 6.4 消费者：`TMouvementHandlerHelicopter` 的移动状态机

- `TMouvementHandlerHelicopter`（RTTI vtable `0x19C8C9C`，58 方法）的 **slot 31 = `0xCF55E0`** 在开头 `0xCF562A` 调 helper **`0xCDB080`**。
- `0xCDB080` 用同一注册表解析出单位的 `TModernWarfareDamageModule`，然后：
  - `0xCDB0FE` 比较 `[dmg+0x1C7]`、`0xCDB107` 比较 **`[dmg+0x1D1]`**；任一非 0 → `bl=1`；
  - 按 `[handler+0x160]` 的状态号（2..11，jump table `0xCDB4C8`）切换：
    - **状态 2** 且 `bl=1` → **状态 4**（`bl=0` 时保持 2，或按某字段去 11）；
    - **状态 4** 且 `bl=1` → 保持 4；`bl=0` → 2；
    - **状态 5** 且 `bl=1` → 保持 5；`bl=0` → 3。
- 另一个 helico helper `0xCF0CD0`（被 `0xCF28C1` / `0xCF3270` 调用）也在 `0xCF18AB` 读 `[dmg+0x1D1]` 并选状态。
- 其余读 `+0x1D1` 的代码有 `TModernWarfareDamageModule` 的序列化（`0xC96650`/`0xC96xxx`）、重置（`0xCA1EA0` 的 `0xCA1EF5`）与状态复制（`0xCA4C32`），以及 **`TModernWarfareDamageModule` 自己的两个虚谓词**：**slot 22 = `0xC99B60`** 与 **slot 23 = `0xC999F0`**。两者把 `+0x1D1` 与 `+0x1C6`、`+0x1C7` 三个字节放在一起判断：slot 23 只在三者**全为 0** 时返回 true（任一非 0 → false）；slot 22 也是任一非 0 就返回 false，全 0 时再算别的条件。**没有发现武器、视野、精度、伤害管理器直接读该字节**；但其它子系统可能通过这两个虚谓词间接受影响——所以“是否禁射”不能只凭直接读者下结论，必须 DR-T3 实测。

> 解读：这是一种“尾桨/飞控扰动”式的**移动控制状态**（10 秒）。状态号 4/5 没有符号名（RTTI 里也没有状态枚举），所以“状态 4 就是打转”只能从社区描述推，不能从静态代码直接命名。

### 6.5 社区与官方资料

- **Wargame Fandom「Damage」→ List of Critical Hits**（本机 fetch 超时；经搜索摘要 + GitHub `ozkriff/zoc` issue #233 评论 244720655 的 2016-09-05 全文转录互证）:
  > **Tail Rotor Hit: Affected helicopter loses control and spins until the timer expires.**
  > Collective Malfunction: Affected helicopter changes altitude randomly until the timer expires.
  > Turbine Hit: Affects helicopters, reducing their speed until the timer expires. …
  > Turbine Failure: Causes the affected helicopter to crash regardless of remaining hit points.
  
  同列表的 Turbine Hit / Turbine Failure / Ammo Box Hit / Collective Malfunction 分别对得上 `#55609` / `#55611` / `#55607` / `#55613` 的 Token，所以 Tail Rotor Hit = `#55614` 的对应关系很可靠。
- **Eugen 官方 Damage 页**（<http://www.wargame-rd.com/en/rd-gameplay-damage.html>，本次 fetch）：非穷举列表只有 Stabilizer hit、Fuel leak、Critical hit、Restarting firing computer、Ammunition hit、Faulty optics、Jammed weapon、Crew KO、**Turbine hit（减速）**、**Faulty turbine（坠毁）** 等，**没有 Tail rotor 条目**。`ResidentMario` 的 Values Manual §6.6 只讲暴击概率（每次命中基础 1%、步兵除外），没有本类的公式/时长。
- **查过但没找到本类专文**：WGRD-Mod-Toolkit `parameters/units.md` 与 `movement-sensors.md` 没有 Critical Effect / Disrupt / Tail rotor 段（`movement-sensors` 只有 Fuel 的 LossRatio/TimeOut 公式）；`rd_mod` 只有 `DATA_MODEL.md:93` 的 `CriticModule → TCriticalEffectModuleDescriptor`；EXE 内不存在 ASCII/UTF-16 的 `Tail rotor` 文本，Token 文案只在 `.dic`。

### 6.6 到这里仍不能确定的

- 10 秒里到底是**绕哪根轴打转**、掉不掉高度、能不能开火、到期后是否一定恢复；社区原文只说 “loses control and spins until the timer expires”。
- 状态号 4/5 的语义；`bl` 如何转成实际旋转/下坠（只看到状态切换，没有看到直接的角速度常量）。
- 重复触发/两个 Disrupt 同时存在时的刷新或叠加（布尔旗本身不叠加，但调度路径可能刷新计时）。
- `+0x1C7` 是另一个被 OR 的 flag（由 `TModernWarfareDamageModule` 的 `0xCA2F60` 设置）；它的来源/语义未解，可能让别的效果也进入同一状态切换。

## 7. 怎么用 / 怎么改

### 7.1 模板

`#55614` 是唯一原版模板，挂在 `#43694.EffectsOnRear[1]`。**只对直升机后向表有意义**；不要在 T-34 的 Chenilles 表里照抄。

### 7.2 NDF 级最小改法（只影响一架；例 `Unit_AH1E_Cobra #20306`）

1. clone CE `#43694` → `CE'`；clone `#55614` → `D'`；改 `D'.Roll` / `TimeOut` / `Token`。
2. 把 `CE'.EffectsOnRear[1]` 的引用换成 `D'`。要做“后向暴击必触发”的隔离实验：先把 `CE'.EffectsOnRear` 清到只剩 `D'`，再把 `D'.Roll` 设 `{1:10}`（保留 `#55613` / `#55615` 时不要盲改重叠）。
3. CriticModule：clone `TModuleSelector #30794` → `S1'`（`Default=CE'`），把 `#20306` 的 `Modules['CriticModule']` 换成 `S1'`。
4. MouvementHandler：clone handler `#43796` → `H'`（`CriticalEffectModule=CE'`），clone selector `#30897` → `S2'`（`Default=H'`），把 `#20306` 的 `Modules['MouvementHandler']` 换成 `S2'`。
5. `python core\unit_editor.py check`（或你们的校验命令）。

**不要原地改** `#43694` / `#55614` / `#30794` / `#43796` / `#30897`：分别涉及 262 / 262 / 262 / 11 / 11 个单位（#43694 服务全部 262 架）。两个入边（CriticModule selector 与 handler.CriticalEffectModule）都指向同一 CE；只换一条会不一致（哪条驱动战斗暴击未证，见 CM-T1 / MH-T6）。

### 7.3 调参

| 想做什么 | 改什么 | 注意 |
|---|---|---|
| 更久/更短的失控 | `TimeOut` 10 → 20/30 或 2–5 | 秒；0/负/缺省未知 |
| 更容易/更难被抽中 | `Roll` {7:9} → 更宽/更窄区间 | 别撞 `{3:6}`、`{10:10}`；重叠语义未知 |
| 换提示文案 | `Token` 换别的 LocalisationHash | 纯 UI，不影响机制 |
| 调整“严重程度” | **没有字段可调** | 不能写 Multiplier/Damages |

### 7.4 禁用、移除、放到别处

- **禁用一条**：在克隆 CE 的 `EffectsOnRear` 中删掉 `D'`（列表 3→2）。不要只把 `Roll` 改到空档 1–2 —— 那只会把触发区挪到 1–2，并不是禁用。
- **要全部 262 架改**：才直接在 `#43694` 的列表上改（并且 69 个 handler 与 selector `#30794` 两路共用同一 CE，不需要另接）；通常先克隆更安全。
- **当前 project / `/unit` 页**：`data/editor/project.json`（92,988 字符）只有 T-34 草稿，不含 43694 / 55614 / Disrupt；要在 `/unit` 页面编辑，得先导入直升机模块，或走上面的 NDF 克隆链路。
- **放到 T-34 / 陆地 CE**：不建议。slot 11 只是在 T-34 的 `TModernWarfareDamageModule` 里写 `+0x1D1`；陆地 handler 不读它，预期无效果（DR-T6 验证）。

## 8. 坑（必须记住）

1. **共享极重**：`#55614` 虽然只有 1 条直接入边，但它所在的 `#43694` 服务全部 262 架直升机；`#30794` 服务 262 单位；`#43796` / `#30897` 各服务 11 单位。改前 clone 全套。
2. **两条入边都要接**：`CriticModule` 的 selector 与 `handler.CriticalEffectModule` 都指向 `#43694`；只接一条可能表没换到 / 两套效果混用。
3. **它不是 DisableShoot**：正面的 `#55608` 才是停火类（60 秒 `Fire control malfunctioning`）。本类除非实测，不要给单位当“禁射”用。直接读 `+0x1D1` 的没有武器管理器路径，但 `TModernWarfareDamageModule` 的 slot 22/23 把 `+0x1D1` 与 `+0x1C6`/`+0x1C7` 一起做“不可用”谓词，其它系统可能间接受影响。
4. **没有强度字段**：只有 Roll / TimeOut / Token；不要补 `Multiplier` 等别的类的字段（未声明）。
5. **只在后向表**；后表 1–2 是空档；`{7:9}` 不要随手改成 `{1:10}` 而不清 `#55613` / `#55615`（否则不是“必出 Disrupt”，而是可能同时触发别的效果）。
6. **只有 1 个实例、无缺省样本**：TimeOut 10.0、Roll {7:9}。0 / 负数 / 删除 TimeOut 的行为未知；“把 Roll 改到空档”不是禁用。
7. **布尔旗、无叠层**：slot 11 只是置 1、slot 12 清 0；重复触发是否刷新/延长未测；没有“2 次更严重”。
8. **T-34 / 陆地不适用**；`EffectsFromTerrain` 本 CE 缺省。
9. **Token 只是 UI**；`Tail rotor damage` ≠ 相邻 `#55615` 的 `Tail rotor destroy`（10:10 即死）。
10. **官方页没列 Tail rotor**；社区（Fandom / 2016 GitHub 转录）是唯一直接描述；不要把 “spins” 当作官方公式。
11. `Roll` 的 schema_reference sample `None` 不是缺值（回库 `{7:9}`）。
12. 旧表 `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:112` 的 **561 units 是过计数**，本轮 262；旧 `02-defense.md` 置信度“不确定”已收窄。
13. EXE 地址只对当前 build（131544，30,103,040 B）；换版本会变。本次为只读静态分析，**没有启动游戏、没有改 EXE/NDF**。
14. `data/editor/project.json` 当前没有直升机模块。

## 9. 证据清单

- **回库**：`TCriticalEffect_Disrupt` class_id **150**，唯一对象 **#55614**；3 个属性 id **894 Roll / 895 Token / 896 TimeOut**，3/3 全填；值 `{7:9}` / `59119659438273` / `10.0`。无 `ClassNameForDebug`。与 `schema_reference.json` 一致。
- **引用**：126,019 对象递归扫描 → 指向 `#55614` 的边 **1 条** = `#43694.EffectsOnRear[1]`；出边 0。
- **CE #43694**：`CriticalEffectModule_Helico`，Front 4 / Sides 4 / Rear 3（见 §4.1），`Bounds {1:10}`，`TerrainCriticalEffectTimer 5.0`，无 `EffectsFromTerrain`。
- **入边**：`#43694` 共 **70** 条 = selector `#30794.Default` 1 + 69 handler `CriticalEffectModule`；两条逐单位路径 **262/262**，0 mismatch；262 个单位 `UnitMovingType=6`（全库 541 个 6 = 262 直升机 + 279 固定翼）。
- **样本**：`Unit_AH1E_Cobra #20306` → `#30794` → `#43694`；`#30897` → `#43796` → `#43694`；`#30794` 262 单位、`#30897` / `#43796` 各 11 单位。
- **Token**：`59119659438273` → us `Tail rotor damage`、fr `Dégâts rotor queue`、ru `Повреждение РВ`、tc `尾部螺旋槳受損`（`load_dic_index`，各 325 .dic / 11,992 条）。
- **EXE 字符串/RTTI**：`TCriticalEffect_Disrupt` @0x19C15E0；`Disrupt.` @0x19C15F8；RTTI @0x1EE63EC；TD 0x1EE63E4；COL 0x1BC0CB8；vtable 0x19C1188；构造器 0xC57950；注册 0xC54B10/0xC54B73。
- **EXE vtable**：slot 15 = 0x5438C0 → 12；slot 14 = 0x532910 → `TimeOut`；slot 13 = 0x57A260 → false；slot 11 = 0xC5EFF0 → `+0x1D1 = 1` @0xC5F0AA；slot 12 = 0xC59D20 → `+0x1D1 = 0` @0xC59DDA；slot 10 = 0xC512D0（适用性检查）。
- **EXE 目标/调度**：`TModernWarfareDamageModule` 的字节 `+0x1D1`（复制 0xCA4C32、序列化 0xC96650、重置 0xCA1EF5）；`TCriticalEffectModuleInstance` 添加 0xC50C50、到期 0xC597E0、tick 0xC5F920。
- **EXE 消费者**：`TMouvementHandlerHelicopter` vtable 0x19C8C9C；slot 31 = 0xCF55E0 → 0xCDB080（0xCDB0FE/0xCDB107 读 +0x1C7/+0x1D1；0xCDB4C8 状态跳表）；helper 0xCF0CD0 @0xCF18AB 也读。
- **EXE 伤害模块谓词**：`TModernWarfareDamageModule` vtable slot 22 = `0xC99B60`、slot 23 = `0xC999F0`；两者都读 `+0x1C7/+0x1D1/+0x1C6`，slot 23 仅三者全 0 时返回 true（任一非 0 → false），slot 22 任一非 0 → false、全 0 时再算别的条件。未发现武器管理器直接读 +0x1D1，但这些“不可用”谓词可能被其它子系统间接调用。
- **社区**：Fandom「Damage」List of Critical Hits（`Tail Rotor Hit: Affected helicopter loses control and spins until the timer expires.`）；GitHub ozkriff/zoc #233 评论 244720655 全文转录。
- **官方**：Eugen Damage 页（无 Tail rotor）；ResidentMario Values Manual §6.6（只有暴击概率）。
- **旧档**：`docs/modules/02-defense.md` L200–206 / L258 / L274（旧浅层；数据对，置信度“不确定”）；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:112`（561 过计数）；`archive/shelved/projects/editor/zh_labels.json:1512`（“致命效果干扰”）。
- **project**：`data/editor/project.json` 无 43694/55614。

## 10. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

### DR-T1-basic-tailrotor-spin-10s — 基本定性（替代旧 D25）

复制 `Unit_AH1E_Cobra #20306`：clone CE `#43694`→`CE'`；clone `#55614`→`D'`；`CE'.EffectsOnRear` 清到只剩 `D'`，`D'.Roll={1:10}`、`TimeOut` 留 10。clone CriticModule selector `#30794`→`S1'`（`Default=CE'`）并换 `#20306.Modules['CriticModule']`；clone MouvementHandler selector `#30897`→`S2'`，clone handler `#43796`→`H'`（`CriticalEffectModule=CE'`），`S2'.Default=H'`，换 `#20306.Modules['MouvementHandler']`。用高射速武器（或提高暴击率的克隆弹药）从正后方打到后向暴击，出现 `Tail rotor damage` 后录像 10+ 秒：高度、偏航/朝向、速度、对玩家指令的响应、能否开火、约 10 秒后是否恢复。原版作对照。  
**预期**：后向暴击 100% 出现 `Tail rotor damage`，直升机失控打转约 10 秒并恢复；若完全无反应或改成停火则修正语义。**结果**：未运行（not_run）。

### DR-T2-timeout-boundaries — 时长与边界

在 DR-T1 隔离接线上只改 `D'.TimeOut`：**2 / 30 / 0 / −1 / 删除** 五臂（Roll {1:10} 固定）。每臂至少触发一次，记录实际失控秒数、是否瞬间恢复、是否永久不恢复/报错；再用 `TimeOut=30` 观察暂停、悬停、静止时计时是否照走。  
**预期**：持续≈TimeOut 秒；0/负值/缺省未知，必须实测。**结果**：未运行。

### DR-T3-what-is-lost-axes-fire-altitude — 到底丢了什么

DR-T1 触发后分项记录：悬停 / 巡航 / 高速三种状态各一次；10 秒内的偏航角速度与方向响应、俯仰/滚转/高度/垂直速度、速度、对移动/待机/攻击指令的响应、主炮/机炮/火箭/导弹能否发射、瞄准是否跟随、是否掉血/坠地/坠毁；未中暴击的同操作对照。  
**预期（社区 + 静态）**：主要症状是操控失效并旋转；武器没有直接禁用路径，但旋转可能让瞄准失效；是否丢高度/坠毁待实测。**结果**：未运行。

### DR-T4-roll-frequency-gap — Roll 与空档

原版后表（{3:6} #55613、{7:9} #55614、{10:10} #55615、1–2 空）克隆 CE'，统计 ≥30 次后向暴击：`Tail rotor damage` 出现率是否≈3/10、1–2 是否无效果。再 A 臂只留 D' 且 Roll {7:9}（其他空）、B 臂 {1:10}，各 ≥30 次。  
**预期**：原表≈30%；隔离 {7:9}≈30%；{1:10}≈100%；1–2 无提示。**结果**：未运行。

### DR-T5-repeat-refresh-stack — 重复触发

DR-T1 隔离 CE（只留 D'），TimeOut=10、Roll {1:10}。第一次触发后约 3 秒再触发一次：总持续时间 ≈10 秒（不刷新）、≈13 秒（刷新），还是其它；多次触发观察布尔旗是否只是保持 1。可再试两份 TimeOut 不同的 Disrupt（5s / 15s）。  
**预期（静态）**：+0x1D1 是布尔字节，无 Multiplier 可叠加；但添加/到期路径会 slot12→slot11 重应用同类型条目，可能刷新/延长。**结果**：未运行。

### DR-T6-cross-class-t34-inert — T-34 不适用

复制 `Unit_T34_85M #19914`；clone CE `#34437`→`CE'`，clone `#55614`→`D'` 放进 `CE'.EffectsOnRear`（清空后表后只留 D'，Roll {1:10}）；两条入边接 `CE'`（clone `#20888`→`S'` 换 CriticModule；clone `#36088`→`H'`、`H'.CriticalEffectModule=CE'`，clone `#22640`→`S2'` 换 MouvementHandler）。提高暴击率，后方机炮打到暴击，看是否出现 `Tail rotor damage`、T-34 是否动作/减速/停火/报错。  
**预期**：可能有提示，但陆地 handler 不读 +0x1D1，T-34 行为不变；若异常/崩溃，说明还有未知消费者。**结果**：未运行。

### DR-T7-direction-placement — “后向”是否只是表位置

把 D' 分别只放进 `EffectsOnFront` 或 `EffectsOnSides`（后表清空），Roll {1:10}；从前/侧打暴击，看是否也失控打转；再放进 `EffectsFromTerrain`（原 CE 缺省此属性）看能否地形触发。  
**预期**：放在哪个方向表就由哪个方向触发（slot 11 只写字节，不读方向）；地形表需要地形概率/timer，无原版样本。**结果**：未运行。

## 11. 未决问题

1. **10 秒里到底发生什么**：旋转轴/角速度、是否丢高度、能否被操控、到期是否立即恢复，还是已经坠毁/掉血。社区只说 loses control and spins；需 DR-T1/T3。
2. **是否直接禁用开火**：直接读 `+0x1D1` 的是直升机移动状态机与 `TModernWarfareDamageModule` 的 slot 22/23 虚谓词（slot 23 只在 `+0x1C6/+0x1C7/+0x1D1` 全 0 时返回 true）；没有发现武器管理器直接读它。按此推断不直接停火，但旋转或那两个谓词的间接调用方可能让瞄准/射击受阻。需 DR-T3。
3. **状态号 2..11（尤其 4、5）的语义**：`bl=1` 时 2→4、4/5 被保持、4 在 `bl=0` 时才回 2；没有 RTTI/字符串给状态名，无法从静态确定 4 就是“打转”。
4. **`+0x1C7` 是什么**：与本类 `+0x1D1` 做 OR；由 `TModernWarfareDamageModule` 的 `0xCA2F60` 设置。是否另一个 crit / 眩晕、是否会共用同一状态切换，未知。
5. **重复触发**：布尔旗无叠层，但调度路径会对同类型存活条目重新 slot 11；第二次是刷新 10 秒、延长还是无影响？多份 Disrupt 同时存在如何？需 DR-T5。
6. **TimeOut 边界与时钟**：0 / 负 / 缺省时立刻恢复、永久保持还是报错；暂停/悬停/低速是否照走；死亡/离场/跳伞后旗是否清除。原版只有 10.0 一个样本。
7. **能否用于非直升机**：slot 10/11 的查表看起来是通用“单位伤害模块”解析，可能在任何 CE 上把 `+0x1D1` 置 1；但只有 `TMouvementHandlerHelicopter` 读它。DR-T6 验证是否无可见效果。
8. **Roll 语义**：1–10 闭区间、均匀 d10、空洞=无效果、重叠=都生效还是择一，都未实测；本类 `{7:9}` 的 30% 是条件读法。
9. **两条入边谁驱动受击暴击**：`CriticModule→#30794→#43694` 与 handler `CriticalEffectModule→#43694` 两条都指同一 CE；只改一条会怎样？（CM-T1 / MH-T6，未运行）
10. **`Disrupt` 命名的来历**：EXE 只有类名和 `Disrupt.`，Token 叫 `Tail rotor damage`；是否旧版/占位名，有无更 generic 的 disrupt 语义，没有版本史可查。
11. **版本泛化**：地址/状态机来自 Build 131544（EXE 30,103,040 B）；别的版本是否同构未知。
12. **存读档/复制**：`0xCA1EA0`（`0xCA1EF5` 清旗）与 `0xCA4C32`（复制 +0x1D1）已在静态代码里，但是否在所有保存/载入/生成情形都正确清/复制旗，未实测。
13. **slot 22/23 虚谓词的语义和调用方**：`TModernWarfareDamageModule` 的 `0xC99B60` / `0xC999F0` 把 +0x1D1 与 +0x1C6/+0x1C7 一起判断，但不知它们分别叫什么、被谁调用（虚调用没有直接 call xref）。它们可能让 Disrupt 间接触发更多“不可用”逻辑，需在 DR-T3 观察。

## 12. 来源

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → `TCriticalEffect_Disrupt`
- `docs/modules/02-defense.md` §TCriticalEffect_Disrupt（L200–206）、§TCriticalEffect_ReduceHelicoManiability、§TCriticalEffectModuleDescriptor、§口径与不确定项（L269–274）、D25（L258）
- [TCriticalEffectModuleDescriptor.json](../../../data/modules/deep/TCriticalEffectModuleDescriptor.json) / [.md](TCriticalEffectModuleDescriptor.md)（同族 CE：#43694、两条入边、Roll/Bounds、CM-T1）
- [TCriticalEffect_ReduceHelicoManiability.json](../../../data/modules/deep/TCriticalEffect_ReduceHelicoManiability.json) / [.md](TCriticalEffect_ReduceHelicoManiability.md)（本轮新出的兄弟档案；社区 Collective Malfunction / Tail Rotor Hit 对照）
- [TMouvementHandlerHelicopterDescriptor.json](../../../data/modules/deep/TMouvementHandlerHelicopterDescriptor.json) / [.md](TMouvementHandlerHelicopterDescriptor.md)（69 handler / 262 单位）
- [TCriticalEffect_ReduceSpeed.json](../../../data/modules/deep/TCriticalEffect_ReduceSpeed.json) / [.md](TCriticalEffect_ReduceSpeed.md)（同族格式/克隆流程）
- `docs/modules/00-overview.md` §3 与 L95；`docs/UNIT_AUTHORING_GUIDE.md` §3.2 L210、§3.6 L351；`docs/NDF_DATA_GRAMMAR.md` §4.2 L265；`docs/UNIT_SCHEMA.md` L532
- `archive/shelved/reverse_engineering/re_rtti.txt:8465`（RTTI）；`archive/shelved/reverse_engineering/re_xrefs.pkl`
- **WarGame3.exe**（`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B，只读）：类名 `0x19C15E0`、`Disrupt.` `0x19C15F8`、TD `0x1EE63E4`、COL `0x1BC0CB8`、vtable `0x19C1188`；slot 10/11/12/13/14/15 = `0xC512D0` / `0xC5EFF0` / `0xC59D20` / `0x57A260` / `0x532910` / `0x5438C0`；helper `0xCDB080` / `0xCF0CD0`；flag `+0x1D1`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md` §Aircraft and helicopters、§Fuel；`units.md`（无 Critical Effects 段）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`；`WRECKAGE_CLEARANCE.md:40`
- [GitHub ozkriff/zoc issue #233 comment 244720655](https://github.com/ozkriff/zoc/issues/233#issuecomment-244720655)（2016-09-05 全文转录 WGRD Critical Hits）
- [Wargame Fandom「Damage」List of Critical Hits](https://wargame.fandom.com/wiki/Damage)（本机 fetch 超时；经搜索摘要 + 上条转录互证）
- [Eugen 官方 Wargame Red Dragon Damage system 页](http://www.wargame-rd.com/en/rd-gameplay-damage.html)（本次 fetch；非穷举，无 Tail rotor）
- [Wargame: Red Dragon Values Manual（ResidentMario/wargame）](https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.pdf) §6.6 Critical Hits
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:112`（旧 561 过计数）；`archive/shelved/projects/editor/zh_labels.json:1512`（“致命效果干扰”）
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py` / `core/schema_audit.py` / `core/schema_reference.py`（本轮 %TEMP% 只读全库重算）；`data/editor/project.json`（仅 T-34）
- 搜索关键词（未找到本类专文）：`TCriticalEffect_Disrupt`、`DisruptController`、`Disrupt critical effect`、`Tail rotor damage`、`Tail Rotor Hit`、`Wargame Red Dragon tail rotor`、`WGRD Disrupt`、`Wargame Red Dragon critical hits list`、红龙 尾桨 暴击 —— 只得到 Fandom/zoc 的定性一句与通用 critical-hit 说明。
