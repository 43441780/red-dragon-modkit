# TCriticalEffect_DieDieDie · 致命伤·即死（直升机尾桨摧毁）（深度档案）

> 状态 **needs_test**（数据面与 EXE 静态接线：**确定**；游戏内“即死”的最终表现：**强静态推断，未实测** —— tests 全部 `not_run`）  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`）；标本 `Unit_AH1E_Cobra #20306`。  
> 机器可读版：[TCriticalEffect_DieDieDie.json](../../../data/modules/deep/TCriticalEffect_DieDieDie.json) · 作者 deep-diediedie · 2026-12-22

## 1. 一句话 & 在链上的位置

**直升机专属的“尾桨摧毁 → 即死”暴击。** 全库只有 1 个实例 `#55615`，只挂在 `TCriticalEffectModuleDescriptor #43694 CriticalEffectModule_Helico` 的 `EffectsOnRear[2]`；后方受击暴击掷出 `Roll {10:10}` 的 10 时触发。它没有 `TimeOut`，没有 `Damages`/`Multiplier`，是 **effect type 0 的立即效果**；EXE 静态显示 Apply 会把目标 `TModernWarfareDamageModule` 的 `MaxDamages`（`+0x194`）当伤害值发一条 `TIATakeDamageMessage`——**满额伤害 = 当场击毁**。

```text
Unit_AH1E_Cobra #20306  (TUniteAuSolDescriptor，262 架直升机之一)
 ├─ Modules["CriticModule"] → TModuleSelector #30794  (CriticalEffectController，Default)
 │    └─ TCriticalEffectModuleDescriptor #43694  CriticalEffectModule_Helico
 │         ├─ EffectsOnRear[0]  #55613 ReduceHelicoManiability  {3:6}   60s  ×0.25  "Collective malfunctioning"
 │         ├─ EffectsOnRear[1]  #55614 Disrupt                 {7:9}   10s         "Tail rotor damage"
 │         └─ EffectsOnRear[2]  #55615 DieDieDie               {10:10}          "Tail rotor destroy"   ← 本类（无 TimeOut = 立即）
 └─ Modules["MouvementHandler"] → TModuleSelector #30897 → TMouvementHandlerHelicopterDescriptor #43796
      └─ CriticalEffectModule → #43694（同一对象）
         CyclicManoeuvrability 130 · TorqueManoeuvrability 110 · TempsDemiTour 2 · UpwardSpeed 2600 · Maxspeed 14560
```

- **全库 1 个对象**：`#55615`，class_id **151**；15 个 `TCriticalEffect_*` 类共 133 个实例，本类与 `ReduceHelicoManiability`、`Disrupt` 同为最少（各 1 个）。
- **它是叶子**：2 个声明属性都是非引用类型（`Map` / `LocalisationHash`）；全库递归扫描 **0 条出边**，**唯一直接入边**是 `#43694.EffectsOnRear[2]`。
- **只有 2 个字段**：`Roll`、`Token`（prop id 897–898；实例 2/2 全填）。**没有 TimeOut / Damages / Multiplier / LossRatio 等任何强度或时长字段**。
- **覆盖**：`#43694` 有 70 条入边 = selector `#30794.Default`（262 个单位）+ 69 个 `TMouvementHandlerHelicopterDescriptor.CriticalEffectModule`；逐单位两条路 262/262 都是 `#43694`，0 mismatch。
- **和相邻 Token 分清**：本类 Token 是 `Tail rotor destroy`（10:10）；`Tail rotor damage` 是相邻 7–9 的 `Disrupt`（10 秒失控）；`Turbine failure` 是侧向 10:10 的 `LoseFuel 1.0`。

## 2. 声明属性（2/2，schema 与回库一致）

| 属性 | 类型 | 填充 | 一句话 | 唯一原值 | 改法 / 坑 |
|---|---|---:|---|---|---|
| **`Roll`** | `Map<Int32,Int32>`（单对 `{lo:hi}`，闭区间） | 1/1 | 在 CE 后向表里被抽中的区间 | **`{10:10}`** | 保持 1≤lo≤hi≤10、在 `Bounds {1:10}` 内；后表 {3:6}、{7:9} 已被占，别盲改重叠。见 §4.2 |
| **`Token`** | `LocalisationHash` | 1/1 | 暴击提示文本哈希（UI 文案） | **`59119659438274`** → `Tail rotor destroy` | 可换其它 hash；只是文案，不要用它反推机制。见 §6 |

> `schema_reference.json` 的 `objects=1`、`props=2`（各 used=1、fill=1.0、samples `None` / `Tail rotor destroy`）与回库一致；**`Roll` 的 sample `None` 只是 Map 类型的采样显示方式，实例真值是 `{10:10}`**。

### 2.1 为什么没有 `TimeOut`：type 0 的“立即效果”

本类没有 `TimeOut`。EXE 里它的 vtable（`0x19C11D0`）是这样的：

| slot | 地址 | 证据 / 含义 |
|---:|---|---|
| 10 | `0x556FE0` | `mov al,1; ret 4` → **适用性恒 true**，无任何车型门槛（与 AddDamages 共用） |
| 11 | `0xC5EBF0` | **Apply**：把目标的 `+0x194`（MaxDamages）当伤害发 `TIATakeDamageMessage` |
| 12 | `0x4D7EA0` | `ret 4` → **Remove 空操作**：没有状态要撤销 |
| 13 | `0x57A260` | `xor al,al; ret 4` → false：没有 Multiplier 比较 |
| 14 | `0x6B0A80` | `fldz; ret` → **返回 0.0**：没有 TimeOut |
| 15 | `0x4DE3B0` | `xor eax,eax; ret` → **效果类型枚举 0**（立即/非计时组） |
| 16 | `0xC5CC10` | 编辑器描述串：`0x19C1620` = `Die die die!` |

调度（`TCriticalEffectModuleInstance::Add` `0xC50C50`）：先 call slot 10（参数为 module_instance+8），再 call slot 15 得 0 → **立即分支** call slot 11；它**不读 slot 14**，只把 caller 传入的浮点时间（arg3）+ `[0x194BEA0]`（= 5.0）与 effect 写到 instance+0x70 的某张表（用途未证）。只有 type≠0 的类才走“读 slot 14 排到期”的分支。所以本类不是限时 debuff；**不要照别的 `TCriticalEffect_*` 补写 `TimeOut`**。

## 3. 唯一实例 `#55615` 全字段

| 字段 | 类型 | 值 |
|---|---|---|
| 对象 | `TCriticalEffect_DieDieDie` | `#55615`（class_id 151；无 `ClassNameForDebug`） |
| `Roll` | `Map<Int32,Int32>` | `{10:10}`（raw `Int32 10 → 10`，闭区间，1 个面） |
| `Token` | `LocalisationHash` | `59119659438274` → en **`Tail rotor destroy`**；fr `Rotor queue détruit`；ru `Разрушение РВ`；tc `尾部螺旋槳損毀` |

**引用**：全库 126,019 个对象的 `ObjectReference / List / MapList / Map` 递归扫描 → 只有 1 条边指向 `#55615`：`TCriticalEffectModuleDescriptor #43694` 的 `EffectsOnRear[2]`。`#55615` 没有出边；Token 哈希 `59119659438274` 全库也只出现这一次。

## 4. 所在 CE `#43694`：直升机全表与后向 Roll 分区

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
| `EffectsOnRear` | 1 | 55614 | `Disrupt` | {7:9} | 10 | — | `Tail rotor damage` |
| **`EffectsOnRear`** | **2** | **55615** | **`DieDieDie`** | **{10:10}** | **—** | **—** | **`Tail rotor destroy`** |

### 4.2 后向 Roll 分区（`Bounds {1:10}`）

| Roll | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 效果 | 空 | 空 | ← #55613 → | | | | ← #55614 → | | | **#55615 本类** |

- 后表三条**互不重叠**；`{10:10}` 占 1 个整数。**若** Roll 是把 Bounds 1–10 均匀掷 d10（CE 档案的强推测，未实测），则后向暴击条件概率 = **1/10 = 10%**；1–2 空档 = 20%。
- 想算“每次命中的即死率”：还要乘弹药的 `MinimalCritProbability`（107 条 `TModernWarfareHitRollRule` 中 106 条 = 0.01，1 条 = 0.05；社区手册：基础 1%/命中），以及实际命中方位为后向的概率。那部分是暴击概率系统，不在本类。
- `#43694` 的 `EffectsFromTerrain` 缺省；地形暴击不经过它。
- 注意：本 CE 其它方向有重叠（Front 5–6 的两个 LimitPrecision；Sides 10:10 的 LoseFuel + AddDamages），但**后向没有**；本类原版无重叠样本。

## 5. 覆盖：262 架直升机、69 个 handler、70 条 CE 入边

### 5.1 CE #43694 的 70 条入边

- `TModuleSelector #30794.Default` × 1（#30794 的 ControllerName=`CriticalEffectController`，被 **262** 个 `TUniteAuSolDescriptor` 的 `Modules['CriticModule']` 引用）；
- `TMouvementHandlerHelicopterDescriptor.CriticalEffectModule` × **69**（69 个直升机 handler 全部 → `#43694`）。

`#43694` 没有其它类的入边；`#55615` 的直接入边只有 `#43694.EffectsOnRear[2]` 1 条。

### 5.2 逐单位演练（两条路）

| 路径 | 结果 |
|---|---|
| `Modules['CriticModule']` → selector → `Default` | 262 个单位 → `#43694` |
| `Modules['MouvementHandler']` → selector → Default（handler）→ `CriticalEffectModule` | 262 个单位 → `#43694`（**0 mismatch**） |
| 这 262 个单位的 `UnitMovingType` | 全 **6**（全库 `UnitMovingType=6` 共 541 = 262 直升机 + 279 固定翼） |
| 其余 1,942 个单位 | 不在链上（CE 分布：#34437 774 / #34411 436 / #34537 372 / #45192 279 / **#43694 262** / #35338 49 / #43401 12 / #43388 10 / #43434 10 = 2,204） |

- Factory 分布（262 架）：11=167、10=45、3=42、12=8。
- 共享的 handler 举例：#44228 23 单位、#44442 17、#43880 15、#44612 14、#44205 13、#43758 12、**#43796 11**、#43768 9、#44179 9。
- **样本链**：`Unit_AH1E_Cobra #20306` → CriticModule selector **#30794** → **#43694**；MouvementHandler selector **#30897** → handler **#43796** → `CriticalEffectModule` **#43694**。`#30794` 服务 262 单位；`#30897` 与 `#43796` 各服务 **11** 单位。另一个样本 `Unit_AH1_Cobra #20304` → MH selector #30885 → handler #43784；`Unit_AH64_Apache #20315` → MH selector #30955 → handler #43854。
- **Ka-50 / Ka-52 也在 262 架里**：`Unit_Ka_50 #20395`、`Unit_Ka_52_URSS #20396` 都走 #30794 → #43694（Fandom「Armor」说 Ka-50/52 的“后部装甲”代表没有尾桨弱点；数据没给它们单独的表，见 open_questions）。

### 5.3 T-34 不适用；但本类没有适用性门槛

全库唯一的 `#55615` 只在直升机 CE `#43694`。T-34 `#19914` → `CriticModule` selector `#20888` → CE `#34437 CriticalEffectModule_Chenilles`（774 单位，无本类）；T-34 的 `MouvementHandler` 是陆地 handler `#36088`。

**但是**：`TCriticalEffect_DieDieDie` 的 slot 10 是 `0x556FE0`（恒 true），不像 `EvacuateAirplane` 的 slot 10 有 `[obj+0x14]==4` 的固定翼门槛；它的 Apply 也只是通用“单位→伤害模块→TakeDamage 消息”。所以把本类硬加进 T-34 的 CE，**预期同样能把 T-34 打死**（DD-T4 未运行）。旧文“只对直升机有效”是对原版分布的描述，不是代码限制。

## 6. 语义：EXE 静态分析 + 社区证据（本轮新增）

### 6.1 先给结论

| 问题 | 答案 | 证据强度 |
|---|---|---|
| 它是干什么的？ | 直升机被后向暴击命中、Roll=10 时，**立即**以目标 MaxDamages 为伤害击杀 | 类名 + Token + EXE Apply；**未实机** |
| 有持续时间吗？ | 没有。type 0，slot 14 恒 0.0；不是 10 秒 | EXE vtable + 调度 |
| 有强度字段吗？ | 没有。只有 Roll / Token | 2 个声明属性 |
| 伤害是多少？ | 目标 `TModernWarfareDamageModule` 的 `+0x194`（MaxDamages 读法，= 满血） | 构造器 + 多处 HP 算式，**强推断** |
| 哪些单位？ | 原版全部 262 架直升机（只后向） | 回库 262/262 |
| 是否只对直升机？ | 代码没有门槛（slot10 恒 true）；跨车型待 DD-T4 | 反汇编 |

### 6.2 vtable：DieDieDie 的 effect type = 0，与 AddDamages 同槽

- RTTI：`.?AVTCriticalEffect_DieDieDie@IA@Eugen@@` @ `0x1EE641C`（`archive/shelved/reverse_engineering/re_rtti.txt:8466`）；TD `0x1EE6414`；COL `0x1BC0D1C` → **vtable `0x19C11D0`**（17 个槽，0..16）。构造器 `0xC57770`（alloc `0x28`），由类工厂 `0xC5495F..0xC5497A`（push 类名 `0x19C1604`、ctor `0xC57770`、size `0x28`）注册。EXE 里本类唯一的说明字符串是 **`Die die die!`**（`0x19C1620`）。
- **slot 15（offset `0x3C`）= `0x4DE3B0`：`xor eax,eax; ret` → 效果类型枚举 0**。同类兄弟的 slot 15：ReduceSpeed=1、ReduceRotation=2、LimitPrecision=3/4（按 `[this+0x30]` 字节分支）、ReduceHelicoManiability=5、LoseFuel=6（TimeOut>0 时）、IncreaseFuelConsumption=7、LimitVision=8、ReduceIdentification=9、DisableShoot=10、DisableShootInMotion=11、Disrupt=12；**AddDamages / DieDieDie / EvacuateAirplane / RemoveAmmo = 0**（非计时、立即）。
- **slot 10** = `0x556FE0` `mov al,1; ret 4` → 恒 true（和 AddDamages 共用）；**slot 12** = `0x4D7EA0` `ret 4`；**slot 13** = `0x57A260` false；**slot 14** = `0x6B0A80` 0.0。
- 这 6 个槽的地址与 `TCriticalEffect_AddDamages`（vtable `0x19C10B0`）**完全相同**，只有 slot 11（Apply）和 slot 16（描述串）不同。

> 这张“slot 15 = 类型枚举”的表是逐类读 vtable 得到的经验映射，与 `TCriticalEffectModuleInstance` 里 `call [vtable+0x3C]` 后的分支相吻合；没有 RTTI enum 名，是强静态证据。 

### 6.3 Apply `0xC5EBF0` 做了什么：把目标的 MaxDamages 当伤害发出去

1. **解析目标**：`[0x202E330]+0x38` → 表 `0x2036BA0` 里的对象 → 调它的 vtable+`0x3C` 填两组单位指针数组 → 用参数 `[arg]` 的 word 下标取出目标单位指针。取不到时各字段保持初值（坐标 0、float 0）。
2. **读字段**：`[unit+0x208]`、`[unit+0x210]`、`[unit+0x214]`（坐标）与 **`[unit+0x194]`（float，MaxDamages 读法）**。
3. **构造消息**：在栈上构造 `TIAMessage`（vtable `0x19A7220`）→ `TIATakeDamageMessage`（vtable `0x19AA5A0`）。字段：`+8 = arg[0]`；**`+0xC = [unit+0x194]`**；`+0x10 = 2`；`+0x14/+0x18/+0x1C = 坐标`。随后 `0xC50B10` 把它 copy 进 `[arg+4]` 的 vector（这就是“入队”）。
4. 另外调用 `0xB04460(arg)`：按 16-bit 句柄查单位表、检查 `[unit+0x2C]==1`，返回目标指针——但**返回值被紧跟的 `call 0xAD96D0` 覆盖，实际被丢弃**；目的未明。
5. 函数返回；**没有直接做 `[dmg+0x19C] += x`**，只发上面那条消息。消息的消费者未逐条追到（见 §6.7）。

**为什么说这等于即死**：`TIATakeDamageMessage` 是带 float 伤害值的消息（`+0xC`）。**AddDamages 的 Apply `0xC5EA20` 用同一套模板**，只是伤害值取它自己的 `[this+0x28]`（`Damages` 属性，官方/社区已证明它扣血）；本类把它换成目标满血值 `[unit+0x194]`。所以本类相当于“伤害 = 目标 MaxDamages 的 AddDamages” → 满血目标也为 0 HP，即当场击毁。

### 6.4 为什么把 `+0x194` 读作 `MaxDamages`

- `TModernWarfareDamageModule`（vtable `0x19C43A8`，构造器 `0xC9DF9C` 写 vtable）在 **`0xC9DFB7`**：`movss xmm0,[edi+0x1C]; movss [esi+0x194],xmm0`（把 descriptor 的 float 抄入 `+0x194`）；同处 `+0x19C` 置 0（`0xC9DFD5` 起清 `+0x19C..+0x1A8`）。
- 之后多处把 `[dmg+0x194] − [dmg+0x19C]` 当**剩余 HP**：
  - `0xCA39BF`：`movss xmm0,[edi+0x194]; subss xmm0,[edi+0x19C]`（再用 minss 上限，用于伤害结算）；
  - `0xC40CB6`：先减 `+0x19C`，再 `maxss 1.0`（`0x19407B8`=1.0，防除零）；
  - `0xC99CCA`：`[edi+0x19C] / [edi+0x194]`（比例；对应掉血百分比）。
- 结论：`+0x194` **读作 MaxDamages（满血值）**、`+0x19C` 是累计伤害。这里没有符号名，属于强静态推断；DD-T3 可改 MaxDamages 验证。

### 6.5 与 AddDamages 的差别（同一模板）

| 项 | AddDamages (`0xC5EA20`) | DieDieDie (`0xC5EBF0`) |
|---|---|---|
| 伤害值来源 | `[this+0x28]` → 自己的 `Damages` 属性 | `[unit+0x194]` → 目标的 MaxDamages |
| 消息 | 同样 `TIATakeDamageMessage`，`+0x10=2`，同坐标字段 | 同 |
| slot 10/12/13/14/15 | `0x556FE0 / 0x4D7EA0 / 0x57A260 / 0x6B0A80 / 0x4DE3B0` | **完全相同** |
| 额外调用 | — | `call 0xB04460(arg)`（返回值丢弃） |
| 是否有字段可调 | 有 `Damages` | **无** |

`AddDamages` 的 `TCriticalEffect_AddDamages` 档案明确写“真正的‘立即击毁’是另一个类 `TCriticalEffect_DieDieDie`（全库 1 条 #55615，Helico EffectsOnRear[2] {10:10}，Token 'Tail rotor destroy'）”，本轮把它补全。

### 6.6 社区与官方资料

- **Wargame Fandom「Damage」→ List of Critical Hits**（本机 fetch 超时；经搜索摘要 + GitHub `ozkriff/zoc` issue #233 评论 244720655 的 2016-09-05 全文转录互证）:
  > **Tail Rotor Hit: Affected helicopter loses control and spins until the timer expires.**
  > **Turbine Failure: Causes the affected helicopter to crash regardless of remaining hit points.**
  > Collective Malfunction: Affected helicopter changes altitude randomly until the timer expires. …
  
  **这份清单没有 “Tail rotor destroy”/“DieDieDie” 这一条**。Tail Rotor Hit 对应 `#55614`（10s Disrupt）；Turbine Failure 对应侧向 10:10 的 `#55611`（LoseFuel 1.0）。因此本类缺乏直接的社区行为描述。
- **Eugen 官方 Damage 页**（<http://www.wargame-rd.com/en/rd-gameplay-damage.html>，本次 fetch）：非穷举列表只有 Stabilizer hit、Fuel leak、Critical hit、Ammunition hit、Faulty optics、Jammed weapon、Crew KO、**Turbine hit（减速）**、**Faulty turbine（helicopter crashes）** 等，**没有 tail rotor destroy**。
- **Wargame Fandom「Armor」**（搜索摘要）：`Ka-50 and Ka-52 helicopters have armor covering front, sides and also the rear to represent their lack of tail rotor weakness.` 数据上它们仍是同一个直升机 CE（262 架之一）。
- **查过但没找到本类专文**：WGRD-Mod-Toolkit `parameters/units.md` 无 Critical Effects 段；`effects.md` 是粒子视觉；`rd_mod` 只有 `DATA_MODEL.md:93` 的 `CriticModule → TCriticalEffectModuleDescriptor`；EXE 无 `Tail rotor` 字面量（Token 文案只在 `.dic`）。搜索 `"Tail rotor destroy"`、`"DieDieDie"`、WGRD DieDieDie 等也没有直接结果。

### 6.7 到这里仍不能确定的

- `TIATakeDamageMessage` **到底由谁消费**、是否把 `+0xC` 的 float 扣到 `+0x19C`、何时扣（同帧/下一 tick）；我们只追到入队。
- `0xB04460(arg)` 的返回被丢弃，为什么还调用；type 0 分支把 `(arg3 时间 + 5.0, effect)` 写入 instance+0x70 的表是什么用途（防重入？冷却？仅日志？）。
- “即死”的可见表现：爆炸/坠毁/消失、乘员是否跳伞、击杀/经验/分数、残骸、是否走正常死亡流程。
- Ka-50/52 无尾桨却共享同一 CE 的实际表现。
- 伤害是否会受减伤/护甲/过杀上限、是否被别的效果（如同时的 AddDamages）影响。

## 7. 怎么用 / 怎么改

### 7.1 模板

`#55615` 是唯一原版模板，挂在 `#43694.EffectsOnRear[2]`。**原版只对直升机后向表有意义**（因为只有它带了本效果）；但代码本身没有机型门槛（见 §5.3）。

### 7.2 NDF 级最小改法（只影响一架；例 `Unit_AH1E_Cobra #20306`）

1. clone CE `#43694` → `CE'`；clone `#55615` → `D'`；改 `D'.Roll` / `D'.Token`（本类没有别的字段）。
2. 把 `CE'.EffectsOnRear[2]` 的引用换成 `D'`。要“后向暴击必触发”的隔离实验：先把 `CE'.EffectsOnRear` 清到只剩 `D'`，再设 `D'.Roll {1:10}`（保留 `#55613` / `#55614` 时不要盲改重叠）。
3. CriticModule：clone `TModuleSelector #30794` → `S1'`（`Default=CE'`），把 `#20306` 的 `Modules['CriticModule']` 换成 `S1'`。
4. MouvementHandler：clone handler `#43796` → `H'`（`CriticalEffectModule=CE'`），clone selector `#30897` → `S2'`（`Default=H'`），把 `#20306` 的 `Modules['MouvementHandler']` 换成 `S2'`。
5. `python core\unit_editor.py check`（或你们的校验命令）。

**不要原地改** `#43694` / `#55615` / `#30794` / `#43796` / `#30897`：分别涉及 262 / 262 / 262 / 11 / 11 个单位（#43694 服务全部 262 架）。两条入边都指向同一 CE；只换一条会不一致（哪条驱动战斗暴击未证，见 CM-T1 / DD-T8）。

### 7.3 调参

| 想做什么 | 改什么 | 注意 |
|---|---|---|
| 更容易/更难被抽中 | `Roll` {10:10} → 更宽/更窄区间 | 别撞 `{3:6}`、`{7:9}`；重叠语义未知 |
| 换提示文案 | `Token` 换别的 LocalisationHash | 纯 UI，不影响机制 |
| 把即死改成延时/部分伤害 | **没有字段可调** | 没有 TimeOut/Damages/Multiplier；请改用别的效果类 |
| 改“严重程度” | **没有字段可调** | 伤害恒为目标的 MaxDamages（静态推断） |

**想“必死”**：在克隆 CE 的后表里把其它条目删掉，只留 `D'`，`Roll {1:10}`。**只看概率**：保持原表 `{10:10}`（10% 后向暴击）或改成不重叠的更宽区间。**想要更低概率**：缩到 `{10:10}` 已经最窄（1 面）；可换到 `{1:1}` 等空档（但会占掉原本空档）。

### 7.4 禁用、移除、放到别处

- **禁用一条**：在克隆 CE 的 `EffectsOnRear` 中删掉 `D'`（列表 3→2；10 变空档）。不要只把 `Roll` 改到空档 1–2——那只会把即死挪到 1–2，不是禁用。
- **要全部 262 架改**：才直接在 `#43694` 的列表上改（69 个 handler 与 selector `#30794` 两路共用同一 CE，不需要另接）；通常先克隆更安全。
- **放到别的 CE**：把 `D'` 加进目标 CE 的 `EffectsOnFront/Sides/Rear/Terrain` 列表，设不与其它条目重叠的 `Roll`；同时 clone 目标 CE、selector、handler 并接线。因 slot 10 恒 true、Apply 通用，预期任何单位都能被杀（DD-T4/T5 待验）。Terrain 表需要地形概率/ timer 系统，原 Helico CE 没有 `EffectsFromTerrain`。
- **当前 project / `/unit` 页**：`data/editor/project.json`（92,988 字符）只有 T-34 草稿，不含 43694 / 55615 / 30794；要在 `/unit` 页面编辑，得先导入直升机模块，或走上面的 NDF 克隆链路。
- **替代方案**：要“非必定击杀”的暴击伤害，用 `TCriticalEffect_AddDamages`（有 `Damages` 字段，可调）；要“10 秒失控”用相邻 `#55614 Disrupt`；要“燃油清空坠毁”用侧向 `#55611 LoseFuel 1.0`。不要拿本类当可调伤害或限时 buff。

## 8. 坑（必须记住）

1. **共享极重**：`#55615` 虽然只有 1 条直接入边，但它所在的 `#43694` 服务全部 262 架直升机；`#30794` 服务 262 单位；`#43796` / `#30897` 各服务 11 单位（以 AH1E 为例）。改前 clone 全套。
2. **两条入边都要接**：`CriticModule` 的 selector 与 `handler.CriticalEffectModule` 都指向 `#43694`；262/262、0 mismatch；只接一条可能表没换到 / 两套表混用。
3. **它不是限时 debuff**：type 0 立即，没有 `TimeOut`；不要照别的 `TCriticalEffect_*` 补写 `TimeOut`（schema 未声明、check 会告警、引擎不读）；slot 12 空、slot 14 恒 0.0。
4. **没有强度字段**：只有 `Roll` / `Token`。不能调伤害量、不能改成“只掉一半血/延迟死亡”；静态证据是“伤害 = 目标 MaxDamages”→ 满额伤害。部分伤害请用 `TCriticalEffect_AddDamages`。
5. **别把 `Tail rotor destroy` 和 `Tail rotor damage` 搞混**：`59119659438273` 是相邻 {7:9} 的 `Disrupt`（10 秒失控）；`59119659438217` 的 `Turbine failure` 是侧向 10:10 的 `LoseFuel 1.0`。三者对象、Token、机制都不同。
6. **`Roll {10:10}` 不是 100% 命中**，而是 d10 的一面（若均匀 → 后向暴击的 10%）；后向 1–2 空档、3–6 `ReduceHelicoManiability`、7–9 `Disrupt`。不要把它改为 `{1:10}` 还保留其它条目（重叠语义未知）。
7. **禁用要删列表项**，不要只改 `Roll` 到 1–2（那只是把触发区挪进空档）；删掉后 10 变空档。
8. **只挂在 `EffectsOnRear`**；Front / Sides / Terrain 都没有本类。不要假设它从正面或地形也能触发（DD-T5 待验）。
9. **T-34 不在链上**（T-34 → #34437 Chenilles），但本类没有 `EvacuateAirplane` 那种机型门槛（slot10 恒 true）；硬加进 T-34 CE 可能真能击杀 T-34（DD-T4）。
10. `schema_reference` 的 `Roll` samples `None` 是 Map 的显示，不是缺值；真实值 `{10:10}`。类只声明 2 个属性，别给本类补写别的字段。
11. **旧数据 561 units 是过计数**；本轮回库为 262。旧中文名“致命效果死亡死亡死亡”是直译；旧 `02-defense.md` 没有它的独立段，只有范围提醒。
12. `data/editor/project.json` 只有 T-34（92,988 字符），无 43694/55615/30794；`/unit` 编辑前先导入直升机模块链。
13. **别把静态结论当已测**：tests 全部 `not_run`；伤害消息是否真的扣 HP、过杀/计分/死亡动画/残骸等未实机。
14. type 0 分支在 0xC50C50 后还会把 `(arg3 时间 + 5.0, effect)` 记入 instance+0x70 的表（`0x194BEA0`=5.0）；用途未证，不要当冷却或持续时间。
15. Apply 会先调用 `0xB04460`（按 16-bit 句柄查单位、校验 `[unit+0x2C]==1`）但返回被弃；不解其意，不要当安全保证。
16. 原表本就有重叠（Helico 侧 10:10 有 LoseFuel + AddDamages 两条；Front 5–6 有两条 LimitPrecision），说明“重叠 = 都生效还是择一”未证；不要拿它推断本类改宽后的结果。
17. Token 只影响 UI；编辑器描述 `Die die die!` 也只是描述串，不是机制说明。
18. EXE 地址只对当前 build（131544，30,103,040 B）；换版本会变。本次只读静态分析，**没有启动游戏、没有改 EXE/NDF**。

## 9. 证据清单

- **回库**：`TCriticalEffect_DieDieDie` class_id **151**，唯一对象 **#55615**；2 个属性 id **897 Roll / 898 Token**，2/2 全填；值 `{10:10}` / `59119659438274`。无 `ClassNameForDebug`。与 `schema_reference.json` 一致。
- **引用**：126,019 对象递归扫描 → 指向 `#55615` 的边 **1 条** = `#43694.EffectsOnRear[2]`；出边 0；Token 哈希只在 #55615 出现一次。
- **族**：15 个 `TCriticalEffect_*` 类共 133 个实例；`DieDieDie` 1、`ReduceHelicoManiability` 1、`Disrupt` 1 为最少。
- **CE #43694**：`CriticalEffectModule_Helico`，Front 4 / Sides 4 / Rear 3（见 §4.1），`Bounds {1:10}`，`TerrainCriticalEffectTimer 5.0`，无 `EffectsFromTerrain`；后向 1–2 空、3–6/7–9/10 三条互不重叠。
- **入边**：`#43694` 共 **70** 条 = selector `#30794.Default` 1 + 69 handler `CriticalEffectModule`；两条逐单位路径 **262/262**，0 mismatch；262 个单位 `UnitMovingType=6`（全库 541 个 6 = 262 直升机 + 279 固定翼）。Factory 11=167 / 10=45 / 3=42 / 12=8。
- **样本**：`Unit_AH1E_Cobra #20306` → `#30794` → `#43694`；`#30897` → `#43796` → `#43694`；`#30794` 262 单位、`#30897` / `#43796` 各 11 单位。`Unit_Ka_50 #20395` / `Unit_Ka_52_URSS #20396` 也在链上。
- **Token**：`59119659438274` → us `Tail rotor destroy`、fr `Rotor queue détruit`、ru `Разрушение РВ`、tc `尾部螺旋槳損毀`（`load_dic_index`，各 325 .dic / 11,992 条）。邻项 `59119659438273`=`Tail rotor damage`、`59119659438217`=`Turbine failure`。
- **暴击概率**：`TModernWarfareHitRollRule.MinimalCritProbability` 107 条：106×0.01、1×0.05；Values Manual §6.6：基础 1%/命中。
- **EXE 字符串/RTTI**：`TCriticalEffect_DieDieDie` @0x19C1604；`Die die die!` @0x19C1620；RTTI @0x1EE641C；TD 0x1EE6414；COL 0x1BC0D1C；vtable 0x19C11D0；构造器 0xC57770；注册 0xC5495F..0xC5497A。
- **EXE vtable**：slot 10 = `0x556FE0`（true）；slot 11 = `0xC5EBF0`（Apply）；slot 12 = `0x4D7EA0`（空）；slot 13 = `0x57A260`（false）；slot 14 = `0x6B0A80`（0.0）；slot 15 = `0x4DE3B0`（0 → 立即）；slot 16 = `0xC5CC10`（描述串）。
- **EXE Apply**：`0xC5EBF0` 解析目标后读 `[unit+0x194]`，构造 `TIATakeDamageMessage`（`+0xC`=该 float、`+0x10`=2、坐标）→ `0xC50B10` 入队 `[arg+4]`。与 `AddDamages 0xC5EA20` 同模板；差别是伤害来源 `[this+0x28]` vs `[unit+0x194]`，以及多一次 `0xB04460`（返回丢弃）。
- **EXE 字段语义**：`TModernWarfareDamageModule`（vtable `0x19C43A8`）构造器 `0xC9DFB7` 把 descriptor+0x1C 抄入 `+0x194`；`0xCA39BF` / `0xC40CB6` 用 `[0x194]−[0x19C]` 算剩余 HP；`0xC99CCA` 用 `[0x19C]/[0x194]` 比值 → `+0x194` 读作 MaxDamages。
- **EXE 调度**：`0xC50C50` type 0 分支 call slot11 后 `addss [0x194BEA0]`（5.0）把 `(arg3 时间 + 5.0, effect)` 记入 instance+0x70；不读 slot14。
- **社区**：Fandom「Damage」List of Critical Hits（经 GitHub `ozkriff/zoc` #233 评论 244720655 全文转录）有 Tail Rotor Hit / Turbine Failure，**没有** Tail rotor destroy；Eugen 官方 Damage 页也没有。
- **旧档**：`docs/modules/02-defense.md` L53/L108（仅范围提醒）；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:109`（561 units 过计数）；`archive/shelved/projects/editor/zh_labels.json:1509`（旧译名）；`core/class_gloss.py:75`（致命效果·即死）。
- **project**：`data/editor/project.json`（92,988 字符，仅 T-34；43694 / 55615 / 30794 / Tail rotor 均 0 次）。

## 10. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

### DD-T1-basic-instant-kill-fullhp — 基本定性：满血直升机是否当场被摧毁

复制 `Unit_AH1E_Cobra #20306`：clone CE `#43694`→`CE'`；clone `#55615`→`D'`；`CE'.EffectsOnRear` 清到只剩 `D'`，`D'.Roll={1:10}`。clone CriticModule selector `#30794`→`S1'`（`Default=CE'`）并换 `#20306.Modules['CriticModule']`；clone MouvementHandler selector `#30897`→`S2'`，clone handler `#43796`→`H'`（`CriticalEffectModule=CE'`），`S2'.Default=H'`，换 `#20306.Modules['MouvementHandler']`。用高射速机炮（必要时 clone 该弹药的 `TModernWarfareHitRollRule` 把 `MinimalCritProbability` 调到 1.0）从正后方把满血 AH1E 打到后向暴击；重复多次。记录：出现 `Tail rotor destroy` 提示的同时，满血直升机是否瞬间毁伤（HP 归零/爆炸/残骸）、是否还能操作/开火、是否记击杀与经验；并留原版 CE 对照。  
**预期**：后向暴击必出 `Tail rotor destroy`，满血直升机立即被摧毁（无 10 秒窗口）；若只是掉血/无效果，则静态语义读法需要修正。**结果**：未运行（not_run）。

### DD-T2-roll-d10-and-gap — Roll 与空档

先用原版 `#43694` 后表，统计 ≥50 次后向暴击的 Token/结果分布（{3:6} Collective malfunctioning、{7:9} Tail rotor damage、{10:10} Tail rotor destroy、1–2 无效果）。再 clone CE′ 做隔离臂：A 只剩 D′ 且 Roll={10:10}；B 只剩 D′ 且 {1:1}；C 只剩 D′ 且 {1:10}。各 ≥30 次后向暴击。  
**预期**：原表 ≈40%/30%/10%/20%；A≈10%、B≈10%、C≈100%。若偏离，则均匀 d10/闭区间读法错。**结果**：未运行。

### DD-T3-maxdamages-not-fixed — 是否真的“伤害=目标 MaxDamages”

取高 HP 直升机（如 CH-47/Mi-26，先查 MaxDamages）与低 HP 直升机（AH1E 等）各做 DD-T1 隔离接线；再 clone 一只直升机的 `TModernWarfareDamageModule` 把 `MaxDamages` 改大/改小（需同步 descriptor 与运行时实例），接回后触发 D′；另外把目标先打到残血（1 HP）再触发。  
**预期**：任何 MaxDamages 的目标都一击摧毁（伤害 = MaxDamages，不是固定 10 点），残血同样死；若高 HP 直升机不死，则 +0x194 不是 MaxDamages/消息不结算。**结果**：未运行。

### DD-T4-cross-class-t34 — 跨车型：T-34 是否也被本类杀死

复制 `Unit_T34_85M #19914`；clone CE `#34437`→`CE'`，clone `#55615`→`D'` 放进 `CE'.EffectsOnRear`（清空后表只留 D'，Roll={1:10}）；两条入边接 `CE'`（clone selector `#20888` 换 CriticModule；clone handler `#36088` 与 selector `#22640` 换 MouvementHandler）。提高暴击率后从后方把 T-34 打到暴击。  
**预期**：因为 slot10 恒 true、Apply 走通用『单位→伤害模块』，T-34 也应被立即摧毁（或至少掉到 0 HP）；若完全无效/崩溃，说明还有未发现的机型门槛或消费者。**结果**：未运行。

### DD-T5-direction-placement — 方向表归属（和地形表）

clone CE `#43694`→`CE'`，把 D′ 分别只放进 `CE'.EffectsOnFront`（清空其余）或 `EffectsOnSides`，Roll={1:10}；对应从正面/侧面打暴击，看是否也即死。Terrain 臂：借一个带 `EffectsFromTerrain` 的 CE（如 `#34437`）把 D′ 放入其地形表，在森林/泥地行驶触发地形暴击看是否即死（原 Helico CE 没有 `EffectsFromTerrain`）。  
**预期**：放进哪个方向表就由哪个方向触发（slot11 只读目标，不读方向）；地形表依赖地形概率/timer。**结果**：未运行。

### DD-T6-remove-vs-gap — 禁用与空档

clone CE `#43694`→`CE'`，保留其余后向两条，只把 `#55615` 从 `EffectsOnRear` 删除；从后方打 ≥30 次暴击，看 10 是否变成无任何效果。对照臂：保留 `#55615` 但把 `Roll` 改到 `{1:1}`（原空档）：期望不是禁用，只是把即死挪到 1。  
**预期**：删条目后滚到 10 无效果；改 Roll 只改触发区。**结果**：未运行。

### DD-T7-token-ui-only — Token 只是文案

clone `#55615`→`D''`，只把 `Token` 换成 `59119659438273`（`Tail rotor damage`，相邻 Disrupt 的哈希）或 `59119659438340`（`Critical incendiary`）；其余同 DD-T1 隔离接线。触发后观察提示文案是否显示新文本、而目标是否仍然即死。  
**预期**：提示文本变成新哈希文案，行为仍然即死；Token 不决定机制。**结果**：未运行。

### DD-T8-two-incoming-paths — 哪条入边驱动战斗暴击（CM-T1 的直升机版）

以 AH1E `#20306` 为基础：A 臂只换 CriticModule 的 selector（`#30794`→`CE'`），MouvementHandler 仍指旧 `#43694`；B 臂只换 MouvementHandler→handler（`#43796`→`CE'`），CriticModule 仍指旧 `#43694`；C 臂两路都换。`CE'` 后向只留 D′ `{1:10}`（旧 `#43694` 仍原版）。从后方各打 ≥20 次暴击，记录哪种臂出现 `Tail rotor destroy`。  
**预期**：未知。若只有两路都换才触发，说明两条表需要一致；若任一单路就触发，则该路是战斗暴击读取路径。**结果**：未运行。

## 11. 未决问题

1. **TIATakeDamageMessage 的消费者**：Apply 入队后到底由谁把 `[msg+0xC]` 的伤害扣到 `TModernWarfareDamageModule` 的 `+0x19C` 上？需 DD-T1 实测。
2. **`+0x194` 是否严格等于 `MaxDamages`**：`0xC9DFB7` 从 descriptor+0x1C 抄入、多处 `[0x194]−[0x19C]` 算式支持，但 descriptor 的 offset 只是按字段语义推的；可 DD-T3 验证。`+0x19C` 是否就是累计伤害也要确认。
3. **死亡细节**：是当场消失/爆炸还是坠毁动画；是否记击杀/经验/分数；乘员是否跳伞；残骸/回收如何；与正常击毁是否完全一致。
4. **Roll 精确语义**：是否 Bounds {1:10} 均匀 d10、闭区间、空档=无效果、重叠=全部生效还是随机择一；本 CE 后向没有本类处的重叠样本，均未实测。
5. **type 0 分支的 5 秒表**：0xC50C50 把 `(arg3 时间 + 5.0, effect)` 记入 instance+0x70 的表，作用未知（防重入/冷却/日志？）。
6. **`0xB04460(arg)` 的用途**：返回被丢弃，为何还调用？它按 16-bit 句柄查 unit 并校验 `[unit+0x2C]==1`。
7. **跨车型适用性**：slot10 恒 true；把本类放进 T-34/舰船/飞机的 CE 是否也能杀？DD-T4。
8. **两条入边哪条驱动战斗暴击**：CriticModule→#30794→#43694 与 handler.CriticalEffectModule→#43694；只改一条会怎样（CM-T1）。
9. **Ka-50/Ka-52**：没有尾桨（Fandom Armor 说后部装甲代表没有尾桨弱点），但数据里 `#20395/#20396` 仍是 `#30794→#43694` 的 262 架之一：它们被 Roll 10 命中时是否同样因 `Tail rotor destroy` 即死？
10. **对满血/残血、不同 MaxDamages 的直升机**是否都一击必死？伤害=MaxDamages 是否会受减伤/护甲/过杀上限影响（DD-T3）。
11. **Token 真的会显示给玩家吗**？`Tail rotor destroy` 不在官方/Fandom 列表里，是否只是内部提示/从未显示？需在 DD-T1 观察 UI 文本。
12. **为什么 Fandom/官方 critical hits 列表没有 `Tail rotor destroy` 条目**？是极稀有、被漏写，还是旧版残留；没有版本史/源代码可查。
13. **重复触发/多效果同 Roll 的结算顺序**：原版后向 10 只有本类；若与 AddDamages 等同时命中会怎样（后向无样本）。
14. **存档/读档、复制状态**是否保留“已即死”/正在处理的伤害消息；暂停时消息队列是否照走。
15. **与别的即死机制（弹药库爆炸 50 点、Turbine failure 燃油清空坠毁）的死亡流程是否相同**，还是本类走专属分支？

## 12. 来源

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → `TCriticalEffect_DieDieDie`
- `data/schema/unit_schema/class_schema_all.json` → `TCriticalEffect_DieDieDie`（objects 1；properties Roll, Token）
- `docs/modules/02-defense.md` L53、L108（范围提醒 / 133 效果 1 入边）；L202（Disrupt 段提及相邻 10:10 DieDieDie）
- [TCriticalEffectModuleDescriptor.json](../../../data/modules/deep/TCriticalEffectModuleDescriptor.json) / [.md](TCriticalEffectModuleDescriptor.md)
- [TCriticalEffect_Disrupt.json](../../../data/modules/deep/TCriticalEffect_Disrupt.json) / [.md](TCriticalEffect_Disrupt.md)
- [TCriticalEffect_ReduceHelicoManiability.json](../../../data/modules/deep/TCriticalEffect_ReduceHelicoManiability.json) / [.md](TCriticalEffect_ReduceHelicoManiability.md)
- [TCriticalEffect_AddDamages.json](../../../data/modules/deep/TCriticalEffect_AddDamages.json) / [.md](TCriticalEffect_AddDamages.md)
- [TCriticalEffect_EvacuateAirplane.json](../../../data/modules/deep/TCriticalEffect_EvacuateAirplane.json) / [.md](TCriticalEffect_EvacuateAirplane.md)（type 0 / EXE 方法参照）
- `docs/modules/00-overview.md` §3；`docs/UNIT_AUTHORING_GUIDE.md` §3.2 L210、§3.6 L351；`docs/NDF_DATA_GRAMMAR.md` §4.2 L265；`docs/UNIT_SCHEMA.md` L533
- `archive/shelved/reverse_engineering/re_rtti.txt:8466`（RTTI）；`re_xrefs.pkl`
- **WarGame3.exe**（`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B，只读）：类名 `0x19C1604`、`Die die die!` `0x19C1620`、TD `0x1EE6414`、COL `0x1BC0D1C`、vtable `0x19C11D0`；slot 10/11/12/13/14/15/16 = `0x556FE0` / `0xC5EBF0` / `0x4D7EA0` / `0x57A260` / `0x6B0A80` / `0x4DE3B0` / `0xC5CC10`；`0xC50B10`；`TModernWarfareDamageModule` vtable `0x19C43A8`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md`、`effects.md`；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:93`
- [GitHub ozkriff/zoc issue #233 comment 244720655](https://github.com/ozkriff/zoc/issues/233#issuecomment-244720655)（2016-09-05 全文转录 WGRD Critical Hits）
- [Wargame Fandom「Damage」List of Critical Hits](https://wargame.fandom.com/wiki/Damage)（本机 fetch 超时；经搜索摘要 + 上条转录互证；无 tail rotor destroy）
- [Eugen 官方 Wargame Red Dragon Damage system 页](http://www.wargame-rd.com/en/rd-gameplay-damage.html)（本次 fetch；无 tail rotor destroy）
- [Wargame Fandom「Armor」](https://wargame.fandom.com/wiki/Armor)（搜索摘要：Ka-50/52 后部装甲 / 无尾桨弱点）
- [Wargame: Red Dragon Values Manual（ResidentMario/wargame）](https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.pdf) §6.6 Critical Hits
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:109`（旧 561 过计数）；`archive/shelved/projects/editor/zh_labels.json:1509`（“致命效果死亡死亡死亡”）；`core/class_gloss.py:75`
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py` / `core/schema_audit.py` / `core/schema_reference.py`（本轮 %TEMP% 只读全库重算）；`data/editor/project.json`（仅 T-34，92,988 字符）
- 搜索关键词（未找到本类专文）：`TCriticalEffect_DieDieDie`、`"DieDieDie"`、`"Tail rotor destroy"`、`Tail rotor destroyed Wargame`、`Wargame Red Dragon tail rotor critical`、`Wargame Red Dragon helicopter rear critical`、红龙 尾桨 暴击、WGRD DieDieDie —— 只得到 Fandom/zoc 的 Tail Rotor Hit（10s）与 Turbine Failure（crash）描述。
