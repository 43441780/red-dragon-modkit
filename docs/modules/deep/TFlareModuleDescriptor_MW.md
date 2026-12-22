# TFlareModuleDescriptor_MW · 现代战争热焰弹（干扰弹）模块（深度档案）

> 深度档案（[DEEP_PLAN.md](../DEEP_PLAN.md) §2）· 2026-12-21 · 作者 `deep-flare` · 状态 **needs_test** · 置信度 **确定**（结构 / 数值 / 计数 / 引用 = 只读全量重算；触发时机与运行时语义 = Toolkit + EXE 静态证据，未实机）
>
> 机器可读版：[TFlareModuleDescriptor_MW.json](../../../data/modules/deep/TFlareModuleDescriptor_MW.json)
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65…9DC2C8`；126,019 对象 / 375 类 / 1,996 属性）+ `data/reports/schema_reference.json` + 已有深档 + WGRD Mod Toolkit / rd_mod + EXE 只读字符串/交叉引用 + 社区搜索。
> **本轮没有启动游戏、没有改 NDF、也没有改其它文件；tests 全部 `not_run`。** 统计脚本只在 `%TEMP%` 读数据。

## 0. 速览

| 项目 | 结论 |
|---|---|
| 类 | `TFlareModuleDescriptor_MW`（class id 91） |
| 实例 | **2**：`#30474`（舰船/两栖驳船）、`#32312`（固定翼） |
| 声明属性 | **7**：ControllerName、ProjectileSpeed、DistanceActivation、TimeBetweenFlare、MinimalTimeBetweenFlare、BonusTimeBetweenFlareByProjectile、SweepAngle |
| 引用形态 | `TUniteAuSolDescriptor.Modules["FlareModule"]` **直挂**本类对象，不是 selector |
| 覆盖 | **315** 个 `TUniteAuSolDescriptor` = 279 固定翼 + 32 舰船 + 4 两栖驳船；没有 selector/filter/其它类引用 |
| 填充 | 6 个属性 2/2；`ProjectileSpeed` 1/2（仅 #30474） |
| 动作绑定 | 307/315 个使用者的 `ApparenceModel` 模板有 `Actions["fx_flare"]`；8 个没有 |
| 同现 | `Flags.InitialFlagSet` 含 21：315/315，且全库只有这 315 个有 21（集合完全相等，因果未证） |
| 一句话 | **自动热焰弹的触发半径 + 间隔/下限/多来袭加速 + 视觉扫掠参数；不是玩家技能、不含弹药/次数/冷却。** |

**它是什么、不是什么：**

- 是：贴在单位上的自动热焰弹（法语 `leurre`，干扰弹）**行为/节奏/视觉**描述符。`DistanceActivation` 是触发半径；`TimeBetweenFlare`、`MinimalTimeBetweenFlare`、`BonusTimeBetweenFlareByProjectile` 是间隔与下限；`SweepAngle`、`ProjectileSpeed` 是视觉扫掠/发射向量输入（WGRD Mod Toolkit 的 Flares 节原文）。
- 不是：武器/弹药；没有 `Ammunition`、`Salvo`、次数、冷却、按键、开关、目标或 ECM 概率字段。命中掷骰的 ECM 修正是单位 `TUniteAuSolDescriptor.HitRollECMModifier`（-0.1…-0.6），不在本类里。
- 未证：本模块是否影响导弹命中/失锁，还是纯视觉；Toolkit 只把 SweepAngle/ProjectileSpeed 归为“visual”，把时间归为“sent to the flare effect”。社区有“ECM 越高 flare 越多”和“flares 只是 cosmetic”两派，无法当字段证据，必须实测（FLR-T6）。

## 1. 对象图：它在哪

```text
Unit_A10_Thunderbolt_II #20557 (TUniteAuSolDescriptor；T-34 没有本模块)
 └ Modules["FlareModule"] ── 直挂 ──▶ TFlareModuleDescriptor_MW #32312
      ControllerName                    = FlareController
      DistanceActivation                = 208000.0            (~2800 m)
      TimeBetweenFlare                  = 0.4000000059604645  (0.4 s)
      MinimalTimeBetweenFlare           = 0.05000000074505806 (0.05 s)
      BonusTimeBetweenFlareByProjectile = 0.05000000074505806 (0.05 s)
      SweepAngle                        = 0.0872664600610733  (5°)
      ProjectileSpeed                   = （不写）
      │
      │ 视觉（间接，不是 ObjectReference 边）：
      ▼
 ApparenceModel #32299 → Depiction → TDepictionTemplate #56838
   Actions['fx_flare'] → TSequencingActionHappening #73876   (ActionDescriptor=#89562, SousMobile=fx_leurre)
     → TActionCall #99992  (TRAN 120 FX_Tir_Rocket_S5)
         NamedParams: parIntensite #99986, parTaille #99987, parInitialSpeed #99988,
                      parTimeBetweenFlare #99990, parSweepAngle #99991
```

- 315 个单位的值**全部是直接 ObjectReference**：`#32312` 279 条、`#30474` 36 条；每单位恰 1 条 `FlareModule`。
- 全库递归扫描 126,019 个对象：除 `TUniteAuSolDescriptor.Modules` 外没有别的类/属性引用这两个描述符。没有 `TModuleSelector.Default` 指向、没有 `TModuleSelectorFilter.Descriptor`、没有 `TUniteDescriptor` 引用。
- 全库 10,918 个 `TModuleSelector` 中，`ControllerName='FlareController'` 的为 **0**——原版没有用 selector 选热焰弹模块。
- 两个描述符都没有 `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId`，不能靠调试名找，按对象 id（Build 131544）或按类枚举。

## 2. 声明与两个实例的全值

声明属性（NDF 顺序，prop id）：`ControllerName` 546、`ProjectileSpeed` 547、`DistanceActivation` 548、`TimeBetweenFlare` 549、`MinimalTimeBetweenFlare` 550、`BonusTimeBetweenFlareByProjectile` 551、`SweepAngle` 552。

| 属性 (prop id) | 类型 | `#32312`（固定翼 ×279） | `#30474`（舰船/驳船 ×36） | 备注 |
|---|---|---|---|---|
| `ControllerName` (546) | TableString | `FlareController` | `FlareController` | 2/2 同值；字符串索引 12445 |
| `ProjectileSpeed` (547) | **Vector** | **（未写）** | **(20000.0, 20000.0, 20000.0)** | 1/2；3 个 Float32 |
| `DistanceActivation` (548) | Float32 | 208000.0 | 208000.0 | 208000×7/520 = **2800 m** |
| `TimeBetweenFlare` (549) | Float32 | 0.4000000059604645 | 0.10000000149011612 | 0.4 s / 0.1 s |
| `MinimalTimeBetweenFlare` (550) | Float32 | 0.05000000074505806 | 0.05000000074505806 | 0.05 s |
| `BonusTimeBetweenFlareByProjectile` (551) | Float32 | 0.05000000074505806 | 0.05000000074505806 | 0.05 s |
| `SweepAngle` (552) | Float32（弧度） | 0.0872664600610733 | 0.6981316804885864 | **5° / 40°** |

两个模板只在 3 个字段上不同：`TimeBetweenFlare`（0.4 vs 0.1）、`SweepAngle`（5° vs 40°）、`ProjectileSpeed`（无 vs (20000,20000,20000)）。`DistanceActivation`、两个下限/加成、`ControllerName` 完全相同。

> **文档勘误**：[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L471 写“2 实例 / 7 属性”，但字段列表只列了 6 个（漏 `ProjectileSpeed`）。`schema_reference.json` 与类声明一致：7 个；`ProjectileSpeed` 的 used/total=1/2，其余 6 个=2/2。

## 3. 每个字段：含义、单位、典型值、改法

### 3.1 `DistanceActivation` —— 触发半径

- WGRD Mod Toolkit 的说明（按语义重述）：正值的 3D 激活半径会围绕被跟踪物体起作用；被跟踪物体进入半径时触发。
- 2/2 = `208000.0`。WGRD 距离换算：`米 = 原始值 × 7/520`（等价 `÷74.2857`，见 [UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) L311–312）→ **2800 m**。
- 它**不是**武器射程/视野。常见换算：700 m = 52000，1400 m = 104000，2800 m = 208000，3500 m = 260000。
- Toolkit 只讲了正值。`0`/负值是否等价“关闭”未测；不要猜。

### 3.2 间隔三件套与 Toolkit 公式

Toolkit（唯一找到的字段级社区文档，`movement-sensors.md` L78–93）：

- `TimeBetweenFlare`, `MinimalTimeBetweenFlare` — “Base and minimum interval sent to the flare effect”
- `BonusTimeBetweenFlareByProjectile` — “Interval reduction per additional activation”

\[
\text{interval} = \max\left(\text{TimeBetweenFlare} - (N-1)\times\text{BonusTimeBetweenFlareByProjectile},\ \text{MinimalTimeBetweenFlare}\right)
\]

N 是正值时的 “activation count”；**原文没有说 N 从哪来**（不能直接断言 = 来袭弹数，也不能断言 = ECM 档位；见 FLR-T2）。

代入两个原版模板（**按公式计算，未实测**）：

| N | #32312 固定翼 | #30474 舰船/驳船 |
|---:|---:|---:|
| 1 | 0.40 s | 0.10 s |
| 2 | 0.35 s | 0.05 s（触底） |
| 3 | 0.30 s | 0.05 s |
| 4 | 0.25 s | 0.05 s |
| 5 | 0.20 s | 0.05 s |
| 6 | 0.15 s | 0.05 s |
| 7 | 0.10 s | 0.05 s |
| 8 | 0.05 s（触底） | 0.05 s |
| ≥9 | 0.05 s | 0.05 s |

改法要点：`TimeBetweenFlare` 是基础；`MinimalTimeBetweenFlare` 是下限（调大把高频钳住）；`Bonus…` 为 0 时多来袭不加速。改前先克隆（影响 279 或 36 个单位）。单位按 Toolkit 读作秒；未做游戏内计时。

### 3.3 `SweepAngle` / `ProjectileSpeed` —— 视觉二件套

| 字段 | 原版值 | 解释 |
|---|---|---|
| `SweepAngle` | 固定翼 **0.0872664600610733 rad ≈ 5°**；舰/驳船 **0.6981316804885864 rad ≈ 40°** | Toolkit：Visual sweep input；EXE 同块参数 `parSweepAngle`；#99992 默认 `parSweepAngle`=0。**弧度**，deg→rad = ×π/180。不是射界/瞄准角。 |
| `ProjectileSpeed` | 仅 #30474 = **(20000.0, 20000.0, 20000.0)**；#32312 未写 | Toolkit：Visual launch-vector input；EXE 同块参数 `parInitialSpeed`；#99992 默认 `parInitialSpeed`=(0,0,0)（float3）。类型是 **Vector**；三分量相同。Toolkit `effects.md` 对 Initial speed 说 “Physical unit unconfirmed”。 |

- 只改 `SweepAngle` 是否就能改视觉，取决于引擎是否把本类字段注入 appearance 的 `fx_flare` 参数（FLR-T1）。外观链里 `parTimeBetweenFlare` 的默认值是 0.5、`parSweepAngle` 是 0，和本类的 0.4/0.1、5°/40° 并不相等——这是一条“必须由引擎覆盖”的强提示；EXE 中有同块字符串支持，但未反编译到公式级。
- 不要把 `ProjectileSpeed` 当成 m/s 或 km/h 换算；也不要给 279 个固定翼“补”这个字段（原版不写，默认未知）。

### 3.4 `ControllerName`

- 2/2 = `FlareController`（TableString）。它是 controller 分派名，不是模块表槽名 `FlareModule`，不是类名。
- 由于本类实例全部直挂，原版没有 selector 需要与它同名；全库 `ControllerName='FlareController'` 的 selector = 0。
- 改名/拼错的后果未测；不要改。

## 4. 覆盖：315 个单位到底是谁

全库 **2,204** 个 `TUniteAuSolDescriptor`、**2,641** 个 `TUniteDescriptor`（公司 / FOB / 导弹 / ghost 等内部实体）。有 `Modules["FlareModule"]` 的恰 **315** 个，全部是 `TUniteAuSolDescriptor`；`TUniteDescriptor` 中 0 个。

| 子集 | 数量 | 使用 | 定义 / 证据 |
|---|---:|---|---|
| 全部固定翼 | **279** | `#32312` | = 全部带 `AttacheAeroport` 的 279 个单位（Factory 7 = 264，Factory 12 = 15）；都是 `UnitMovingType=6`；例 `Unit_A10_Thunderbolt_II #20557`、`Unit_F15A_Baz` |
| 全部舰船 | **32** | `#30474` | 全部 `UnitMovingType=9`（全部 Factory 12）；例 `Unit_Chamsuri #20261` |
| 两栖驳船 | **4** | `#30474` | Factory 12 的 `UnitMovingType=7/8`：`Unit_Barge_OTAN #20259`、`Unit_Barge_PACT #20260`、`Unit_ProtoBatal_OTAN #20281`、`Unit_ProtoBatal_PACT #20282` |
| **合计** | **315** | | 279 + 32 + 4 = 315（占 2,204 的 14.3%） |

集合恒等式：`{FlareModule} = {AttacheAeroport}(279) ∪ {UnitMovingType=9}(32) ∪ {4 个驳船}`。

**反例与分母（防止把“固定翼”和 moving6 混为一谈）：**

- `UnitMovingType=6` 共 **541** 个 = 279 固定翼 + **262 架直升机**；262 架直升机全都没有 FlareModule。
- `UnitMovingType=7/8` 共 **401** 个（143 + 258，很多是两栖车辆/BMP 之类），只有 4 个 Factory 12 驳船有。
- Factory 12 共 65 个单位（32 moving9 + 23 moving6 + 6 moving3 + 2 moving7 + 2 moving8）；36 个有本模块。
- 全部 2,204 − 315 = **1,889** 个 `TUniteAuSolDescriptor` 没有本模块。
- `Flags.InitialFlagSet` 含 21：**315/315**，并且全库 flag 21 的集合与 FlareModule 集合完全相等（`TFlagsModuleDescriptor` 深档 L94/L159）。因果未证。
- `HitRollECMModifier` 为 0 或缺省的 **94/315**（73 固定翼 + 17 moving9 + 4 驳船；其中 89 个仍有 `fx_flare` 动作，5 个没有）；其余 221 个为 −0.1…−0.6。所以“有热焰弹”不等于“ECM>0”。

## 5. 引用、共享与间接链

### 5.1 静态引用

- 出边：**0**（7 个属性都是 TableString / Float32 / Vector，无对象引用）。
- 入边：只有 `TUniteAuSolDescriptor.Modules` 的 `FlareModule` 键：315 条。`#30474` 36 条；`#32312` 279 条。
- selector / filter / 其它类：**0**。全库控制器为 `FlareController` 的 selector：**0/10,918**。
- 与武器/弹药/Salvo 无直接引用：本类没有 `Ammunition`、`Salvo`、`Tir`、次数或 `Weapon` 字段。热焰弹不是从 `TWeaponManagerModuleDescriptor` / `TAmmunition` 的弹药池扣除的。

### 5.2 `fx_flare` 外观链（间接，307/315）

对每个单位沿 `ApparenceModel → Depiction → TTimelyReceiverFactoryCarrier.DepictionTemplate → Actions` 查：

| 分组 | 单位数 | 模板键 | SousMobile | 说明 |
|---|---:|---|---|---|
| `fx_leurre` | 300（270 固定翼 + 30 舰） | `['fx_flare']` → `TSequencingActionHappening #73876` | `fx_leurre` | ActionDescriptor `#89562` |
| `fx_leurre_1` | 7（F-15 七变体） | `['fx_flare']` → `#77978` | `fx_leurre_1` | ActionDescriptor `#91901`；F15A_Baz、F15C_Akef、F15C_Eagle、F15E_Striker_Eagle、F15I_Raam、F15J_JAP、F15_Eagle |
| **无 `fx_flare` 键** | **8** | — | — | 2 架 `Unit_Shenyang_J8C_CHI #20791`、`Unit_Shenyang_J8IIB_CHI #20792`；2 个 moving9 `Unit_Type_037_II #20287`、`Unit_Zippo #20294`；4 个驳船 `Unit_Barge_OTAN/PACT`、`Unit_ProtoBatal_OTAN/PACT` |

- 8 个“无动作”单位仍有 FlareModule + flag 21；它们模板里有其它武器/烟/残骸动作键，只是没有 `fx_flare`。是否仍抛撒、是否只是无视觉，未知（FLR-T5）。
- 两个 ActionDescriptor 与 `TActionCall #99992`、`TPinnableValue #99986–#99991` 是共享的；改其中任何一个会波及 300 或 307 个单位的视觉。

**`#99992` 的 NamedParams 与初值：**

| key | 指向 | 初值 |
|---|---|---|
| `parIntensite` | TPinnableValue #99986 | TConstantInteger #102 = 1 |
| `parTaille` | #99987 | TConstantInteger #102 = 1 |
| `parInitialSpeed` | #99988 | float3；`TIntrinsicCall_NParam #106161`（Intrinsic `FX_Binder_Deplacement_Roues`，3 个 `#160`=0）→ (0,0,0) |
| `parTimeBetweenFlare` | #99990 | TConstantFloat #106163 = **0.5** |
| `parSweepAngle` | #99991 | TConstantInteger #160（无 Value，默认 0） |

- 两个描述符的 `LocalVariables` 里还声明了 **`parColor` #99989**（float3→(1,1,1)，Intrinsic #106162），但 **#99992 的 NamedParams 没引用它**（5 个键，6 个变量）。不要假定“声明了就生效”。
- TActionCall #99992 的 `Action` 是 **TRAN 120 `FX_Tir_Rocket_S5`**，不是 TRAN 132 `Fx_Flare`——后者被 `#100786`（`TBombHappening #91359`，7 个 F-84F/F-86F/J35FS 等旧机的模板）使用，是另一套炸弹爆闪，不是干扰弹。不要按名字猜链；也不能因为 Action 叫 Rocket 就以为本模块在发射火箭弹（它只有 5 个视觉参数，无弹药/伤害引用）。
- 相关既有深档：[TActionDescriptorLaunchEffetOnSousMobile.md](TActionDescriptorLaunchEffetOnSousMobile.md) L130、L151、L289、L352、L408（fx_leurre 的动作链/参数/共享计数）。

### 5.3 EXE 静态证据（只读，不是公式级证明）

`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…2ECDE`）：

- `.rdata` 的反射字符串块从 VA **0x19C2520** 开始：`TFlareModuleDescriptor_MW`、7 个属性名（ProjectileSpeed@0x19C253C、DistanceActivation@0x19C254C、TimeBetweenFlare@0x19C2560、MinimalTimeBetweenFlare@0x19C2574、BonusTimeBetweenFlareByProjectile@0x19C258C、SweepAngle@0x19C25B0），紧接着是 **`fx_flare`@0x19C25BC**、`parIntensite`@0x19C25C8、`parTaille`@0x19C25D8、`parInitialSpeed`@0x19B80F8、`parTimeBetweenFlare`@0x19C25E4、`parSweepAngle`@0x19C25F8。
- `.text` 引用（capstone 只读反汇编）：`push 0x19C25BC` @ **0xC6F5D1**（fx_flare）；`push 0x19C25C8` @ 0xC6FCCA；0x19C25D8 @ 0xC6FD0D；0x19B80F8 @ 0xC6FD50；0x19C25E4 @ 0xC6FD93；0x19C25F8 @ 0xC6FDD6；`ProjectileSpeed` 字符串在属性登记函数中 @ 0xC70DBB。
- RTTI：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L8528–8529 有 `TFlareModuleDescriptor_MW` 与运行时类 `TFlareModule_MW`。
- 这些说明 C++ 侧确实使用了 `fx_flare` 与这 5 个命名参数；但未反编译出“哪个 descriptor 字段写给哪个参数、何时触发、命中是否受影响”。仅此而已，不要过度解读。

## 6. 触发与运行时：数据 + Toolkit 推断（未实机）

1. **存在性**：单位 `Modules` 里 key=`FlareModule` 的值是本类对象；原版 315 个全有 flag 21；307 个有 `fx_flare` 外观动作。
2. **自动激活**：按 Toolkit，`DistanceActivation` 是“Positive 3D activation radius around tracked objects”。有被跟踪目标进入该 3D 半径时自动触发；不是按键技能，不需要武器管理器参与。NDF 没有给出“tracked objects”的严格定义，也没有说是否只对 IR 导引头（见 open questions）。
3. **抛撒节奏**：以基础间隔、下限、每多一个 activation 的减量按公式给出 `interval`。N 的语义未定。
4. **视觉效果**：`SweepAngle`、`ProjectileSpeed` 是视觉扫掠/发射向量输入；307/315 的模板有 `fx_flare` → SousMobile 节点名 `fx_leurre`/`fx_leurre_1` → `TActionCall #99992`（默认参数 0.5/0）。引擎是否把本类数值覆盖动作默认值，由 FLR-T1 检验。
5. **ECM 是另一条链**：单位 `HitRollECMModifier`（-0.1…-0.6）进入命中掷骰（Toolkit `units.md` L36 只写 “ECM contribution to hit calculation”；`TModernWarfareHitRollRule` 深档有讨论）。本类与它没有引用边；94/315 个热焰弹单位的 ECM 为 0/缺省却仍有模块与动作。是否完全不影响命中，未测。
6. **重复触发/上限**：没有字段表明次数、弹药或冷却；不知道是一次交战只放几发还是每枚来袭弹都触发（外观动画的 parShotCount 在 #99992 的 NamedParams 里也不是本类字段；不要拿它当抛撒次数）。

## 7. 怎么用 / 怎么改

### 7.1 模板选择

| 目标 | 克隆模板 | 样例单位 | 共享数 | 字段 |
|---|---|---|---:|---|
| 固定翼 | **#32312** | `Unit_A10_Thunderbolt_II #20557` | 279 | 0.4 s / 5° / 无 ProjectileSpeed |
| 舰船、4 个两栖驳船 | **#30474** | `Unit_Chamsuri #20261`；`Unit_Barge_OTAN #20259` | 36 | 0.1 s / 40° / ProjectileSpeed (20000,20000,20000) |

### 7.2 只改一个单位（推荐，未实测）

1. 深克隆原描述符（`#32312` 或 `#30474`）成新对象；只改新对象。
2. 在该单位的 `Modules` 列表里找到 `key='FlareModule'` 的那一项，把它的 ObjectReference 改为新描述符。
3. 无需 selector（原版没有 `FlareController` selector）；**不要**用 `link FlareController …` 生成一层 TModuleSelector。直接改 Modules 条目或整单位克隆最接近原版。
4. 校验：槽 key 仍是 `FlareModule`；新描述符的 ControllerName 仍是 `FlareController`；没有把别的单位一起改到。

### 7.3 给一个原版没有热焰弹的单位加（未测，旧 E14 的扩展）

- 例如 T-34（无 FlareModule、无 flag 21、无 fx_flare）或任何直升机。
- 需要哪些配套未知。按原版同现集合，至少准备：克隆 `#32312`/`#30474` → 在单位 `Modules` 增加 `FlareModule` 直挂；克隆该单位 `Flags` 并把 **21** 加入 InitialFlagSet；若要视觉，深克隆它的 appearance 模板并加入 `Actions['fx_flare']` 链（happening #73876/#77978 → ActionDescriptor #89562/#91901 → TActionCall #99992 → PV）。
- 这些分别做到哪一步才有效，由 FLR-T4 判定。不要断言“加一个模块就一定能放热焰弹”。

### 7.4 改视觉链（只有当 7.2 的 FLR-T1 证明引擎不读本类字段时）

- 共享链：`#73876`（300 单位）或 `#77978`（7 架 F-15）→ `#89562`/`#91901` → `TActionCall #99992` → `TPinnableValue #99986–#99991`。
- 要单个单位不同：深克隆从 TDepictionTemplate 的 Actions 键开始一直到底的整条链；只克隆描述符不够。
- 调 `parTimeBetweenFlare`（默认 0.5）或 `parSweepAngle`（默认 0）会改**全部**使用该模板的单位；不要原地改。
- #99992 的 Action 是 `FX_Tir_Rocket_S5`（视觉 effect 名）；这名字是原版遗留/复用，改效果时不要误换成 `Fx_Flare`。

### 7.5 移除 / 关闭

- 原版无“关闭”字段。删除单位的 `FlareModule` 表项、或把 DistanceActivation 设 0 的后果未测（0 不一定是关闭）。
- flag 21 是否应同步删、是否会影响其它系统，未知。建议只改克隆单位，保留原共享对象。

### 7.6 改法快查

- 距离：原始单位 ×7/520=米；2800 m=208000，1400 m=104000，700 m=52000。
- 角度：弧度；5°=0.08726646，40°=0.69813168，45°=0.7853982，30°=0.5235988。
- 时间：0.4/0.1/0.05 s，Float32 存储为 0.4000000059604645 / 0.10000000149011612 / 0.05000000074505806。
- `ProjectileSpeed` 是三元 Vector；原版只有 (20000,20000,20000)，物理单位未确认。

## 8. 坑（必须记住）

1. **共享**：#32312 被 279 个单位用、#30474 被 36 个单位用；原地改→大范围改动。必须克隆。
2. **无 selector**：值就是描述符本体；全库没有 `ControllerName='FlareController'` 的 TModuleSelector，也没有 selector/filter 指向它；`link` 会生成原版不存在的形态。
3. **flag 21 同现**：315/315，全库只有这 315 个有；是否门控未知。给新单位加时建议同步 21，不要把它当装饰。
4. **有模块≠有视觉**：8 个单位缺 `fx_flare`（2 机、2 舰、4 驳船），都仍有模块 + flag 21；是否无视觉/仍有效未知。另：307 个有 `fx_flare` 的也不都是 ECM>0。
5. **ECM 是另一个字段**：`HitRollECMModifier`（−0.1…−0.6，可 0/缺省）；94/315 个热焰弹单位 ECM 为 0/缺省（其中 89 个仍有 fx_flare 动作）。不要把本模块写成命中率/ECM。
6. **外观链共享且默认值不同**：`parTimeBetweenFlare` 默认 0.5、`parSweepAngle` 默认 0、`parInitialSpeed` 默认 (0,0,0)，`parColor` 声明未用；#99992 与 6 个 PV 是两个描述符共用的。只克隆描述符是否生效取决于引擎注入（FLR-T1）；要改视觉链必须深克隆整条。
7. **`FX_Tir_Rocket_S5` 不是火箭弹发射**：TActionCall #99992 的 Action name；`Fx_Flare`（#132）是 #100786 TBombHappening 的炸弹爆闪。不要按名字认错。
8. **单位与类型**：`DistanceActivation` 是原始距离不是米；`SweepAngle` 是弧度；`ProjectileSpeed` 是 Vector 不是 Float；`ProjectileSpeed` 的物理单位未确认、只有 #30474 写。
9. **不要“补齐”**：固定翼 #32312 缺 ProjectileSpeed 是原版事实；舰 40°/0.1 s 与固定翼 5°/0.4 s 是原版有意区分，别互抄。
10. **不是武器/技能**：没有弹药、次数、冷却、按键、开关、目标引用，也不在武器管理器/弹药/Salvo 里扣任何东西。
11. **覆盖不是“全 2204”或“全 moving6”**：315 = 279 固定翼（有 AttacheAeroport）+ 32 艘 moving9 + 4 个 moving7/8 驳船；262 架直升机等 1,889 个 AuSol 无；没有 TUniteDescriptor。
12. **公式 N 未定义**：Toolkit 只写 “activation count / per additional activation”，没有说等于来袭弹数或 ECM 值；单弹时=N=1（基础值），Bonus 只在 N>1 时起作用。这是推断，不是实测。
13. **旧口径**：UNIT_SCHEMA L471 漏列 ProjectileSpeed；rd_mod DATA_MODEL L102 把 315 说成“热焰弹（飞机）”（实为 36 个舰/驳）；bigmek 旧 `units_using=1367` 不要用。
14. **没有调试名**：两对象都无 ClassNameForDebug/_ShortDatabaseName/DescriptorId；`ndf_explore find` 找不到，按 id 或按类枚举。
15. **EXE 只到字符串级**：类名/7 属性/fx_flare/5 参数相邻 + .text 引用，不等于已证明哪个字段写哪个参数或何时触发；不要当实机验证。

## 9. 未知项

1. **是否影响命中判定**：Toolkit 把 SweepAngle/ProjectileSpeed 写成 visual，把时间写成 sent to the flare effect；ECM 项来自 `HitRollECMModifier`；但本模块是否让导弹失锁/降低命中，还是纯视觉，未测（FLR-T6）。社区两派冲突。
2. **N 是什么**：“positive activation count”没有定义。是同时来袭弹数、激活源数量、ECM 档位、内部计数器？FLR-T2。
3. **DistanceActivation 的参照对象/几何**：“tracked objects”指谁？是对来袭弹的 3D 距离、对发射者，还是单位半径？0/负值是什么？未测（FLR-T3）。
4. **8 个无 fx_flare 的单位**：仍有模块+flag21 的它们是否抛撒、只是看不见，还是完全没有热焰弹？缺失是原版遗漏还是另有兜底？（FLR-T5）
5. **flag 21 的作用**：功能门控、UI/AI 标记还是随域打的标签？只加模块给 T-34 / 直升机够不够？（FLR-T4）
6. **只克隆描述符够不够**：引擎会否用本类字段覆盖 `fx_flare` 动作里的 parTimeBetweenFlare=0.5/parSweepAngle=0，还是只认外观链？（FLR-T1）
7. **ProjectileSpeed 语义/单位**：为何只有舰船/驳船有？缺省是不写=0、引擎兜底还是别处默认？三分量同 20000 是速度大小还是 XYZ？（FLR-T7）
8. **加入非原版域的完整条件**：是否还依赖 Flags 2/100/101/110、StateEngine、AttacheAeroport、UnitMovingType 等隐藏条件？（FLR-T4）
9. **导弹导引头范围**：是否区分 IR / radar / SACLOS / 激光？NDF 内并无对应字段；社区说法不能当证据。
10. **ECM 与抛撒频率/数量**：社区有“ECM 越高掉得越多”和“纯 cosmetic”两派；数据里 94/315 个单位 ECM 为 0/缺省却仍有模块/动作（FLR-T6）。
11. **TModuleSelector 包装**：原版 0 个 FlareController selector；用 `/unit` 的 link 生成扁平 selector 是否被引擎接受？（FLR-T8）
12. **EXE 消费细节**：0xC6F5D1 附近的函数如何读取本类 7 字段并写入 fx_flare 参数，需反编译/动态调试。
13. **两个模板域差异的由来**：固定翼 0.4 s/5°/无 ProjectileSpeed vs 舰 0.1 s/40°/有 ProjectileSpeed，是视觉取舍还是历史遗留？不影响数据事实。

## 10. 实验规格（全部 `not_run`，交 lead 统一测试通道）

| ID | 优先级 | 做什么（摘要） | 看什么 / 结论 |
|---|---|---|---|
| **FLR-T1-time-sweep** | P0 | 克隆 A-10 #20557 与 #32312；TimeBetweenFlare 0.4→2.0、Bonus 0.05→0、SweepAngle→45°，挂在 clone 上；IR SAM 攻击录屏。 | 间隔约 2 s、扇形约 45° → 引擎确实把字段传给 fx_flare。若仍 0.4 s / 5° 或 0.5 s / 0°，说明只认 appearance 链里 PV 的默认值，需改链。 |
| **FLR-T2-bonus-n-formula** | P0 | clone #32312：Time 0.4→1.0、Bonus 0.05→0.2，1/2/3 枚同时来袭；Bonus=0 对照。 | 按公式应 1.0/0.8/0.6 s（下限 0.05）；多弹不变 → N 不是简单弹数；单弹 0.8 → N 起点不是 1。 |
| **FLR-T3-distance-activation** | P0 | clone #32312 的 DistanceActivation → 52000（≈700 m）/260000（≈3500 m）/0，用远程 IR SAM；录首枚 flare 距离。 | 700/3500 m 首次抛撒 → 字段是半径；三组同 2800 m → 未消费/另有隐藏半径；0 仍抛 → 0 不是关闭。 |
| **FLR-T4-add-to-ground-or-heli** | P1 | 克隆 T-34：A 只加 FlareModule（#32312 clone）；B + flag21；C + 克隆 appearance 的 fx_flare 链；D 只加 flag21。ATGM 打靶；也可直升机重复。 | 至少要模块才有效？flag21 是否门控？C 才有视觉？全都无效 → 还有域条件。也回答旧 E14。 |
| **FLR-T5-missing-fx-flare-units** | P1 | 用 J8C #20791、Type_037_II #20287 等 8 个无 fx_flare 的 FlareModule 单位接导弹；再给它们深克隆补 A-10 的 fx_flare 链。 | 原版无视觉 → fx_flare 是必要外观键；仍有视觉 → 另一条效果路径。补后出现 → 确认；仍无 → 查 SousMobile 骨骼。 |
| **FLR-T6-ecm-vs-flare** | P1 | 克隆 A-10，只改 HitRollECMModifier −0.2→0/−0.6；对比 flare 数量/频率与命中率。另组 ECM 不变、TimeBetweenFlare 0.4→5.0。 | ECM 组：只动命中率不动节奏（若纯视觉）；Time 组：只动节奏不动命中率。若 ECM 改节奏 → “flare 数量取决于 ECM”部分成立；若 Time 改命中 → 本类参与命中。 |
| **FLR-T7-projectile-speed-vector** | P2 | 克隆 Chamsuri 的 #30474，ProjectileSpeed 分别 →(0,0,0)/(10000×3)/(60000×3)，反舰弹录屏；A-10 clone 的 #32312 补写 20000 三轴对照。 | 0 组不动/变慢、60000 组更快更远 → parInitialSpeed/视觉初速；对命中无影响；0=默认/不显示 → 缺省等价/兜底。 |
| **FLR-T8-minimal-clamp-and-selector-shape** | P2 | clone #32312：Time 0.4、Bonus 0.05、Minimal 0.3，1–4 枚同时来袭。另一组用 `link FlareController` 包 TModuleSelector（选择空）对照。 | 间隔 0.4/0.35/0.30/0.30 → 下限钳制成立；selector 包装能工作 → 引擎按 controller 分派；不工作 → 直挂是原版必需形态。 |

> 每条 `what/result` 的完整文本见 JSON `tests`；全部 `status: not_run`。本轮只做只读数据/文档/静态 EXE 证据，未启动游戏、未写 NDF。

## 11. 证据与来源

**数据（本轮全库重算）**

- `data/ndf/everything.ndfbin`：126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 翻译；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`。
- 类 id 91；2 个实例 `#30474`、`#32312`；7 个属性（546–552）；填充：ControllerName、DistanceActivation、TimeBetweenFlare、MinimalTimeBetweenFlare、BonusTimeBetweenFlareByProjectile、SweepAngle 均 2/2，ProjectileSpeed 1/2。
- 所有值：`#30474` 见 §2（7 个属性，Time 0.10000000149011612、Sweep 0.6981316804885864、ProjectileSpeed (20000,20000,20000)）；`#32312` 6 个属性（Time 0.4000000059604645、Sweep 0.0872664600610733，无 ProjectileSpeed）；两者 DistanceActivation 均 208000.0，Minimal/Bonus 均 0.05000000074505806，ControllerName 均 FlareController。
- 递归引用扫描：`#30474` 入边 36、`#32312` 入边 279，全部只来自 `TUniteAuSolDescriptor.Modules`；无 selector/filter/其它类/TUniteDescriptor。`FlareModule` 键共 315 条，每单位 1 条，值类型全部 TFlareModuleDescriptor_MW。全库 `ControllerName='FlareController'` 的 selector = 0。
- 覆盖：279 固定翼（= AttacheAeroport 集合，Factory7 264 + Factory12 15，moving6）+ 32 moving9 + 4 驳船（moving7/8，Factory12） = 315；分母 2,204 AuSol；moving6 541（262 直升机无）；moving7/8 401（只有 4）；Factory12 65（36 有）。flag21 集合 = FlareModule 集合 = 315。HitRollECMModifier 为 0/缺省：94/315（73+17+4；89 个仍有 fx_flare）。
- 外观：307/315 有 `fx_flare`；300（270 机 + 30 舰）走 #73876/#89562/`fx_leurre`，7（F-15）走 #77978/#91901/`fx_leurre_1`，8 无（J8C、J8IIB、Type_037_II、Zippo、4 驳船）。参数：parIntensite=1、parTaille=1、parInitialSpeed→ToVector(#160×3)、parTimeBetweenFlare=0.5、parSweepAngle=0；parColor 声明但不在 NamedParams。TActionCall #99992 的 Action=TRAN 120 `FX_Tir_Rocket_S5`。
- 详见 JSON `evidence` 17 条。

**EXE 只读（字符串/xref 级）**

- `data/orig/WarGame3.exe.orig`：SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；字符串块 VA 0x19C2520 起（类名、7 属性、fx_flare、parIntensite/parTaille/parInitialSpeed/parTimeBetweenFlare/parSweepAngle）；.text 引用 0xC6F5D1（fx_flare）、0xC6FCCA/0xC6FD0D/0xC6FD50/0xC6FD93/0xC6FDD6（参数名）、0xC70DBB（ProjectileSpeed 属性登记）。RTTI 见 `re_rtti.txt` L8528–8529。未反编译出公式/消费者。

**文档 / 社区**

- [WGRD Mod Toolkit · movement-sensors.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md) L78–93（Flares 全节 + 公式）；`units.md` L36（HitRollECMModifier = ECM contribution to hit calculation）；`effects.md` L20–21（Initial speed 物理单位未确认）。
- [rd_mod · DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) L102/L230（FlareModule 315）；`XJU9_J20_CHI.unit.wsd` L1063–1092、L1565–1572（mod 样例 fx_flare 参数 0.5/0 与 6 字段 #32312 型 FlareModule）。
- [TActionDescriptorLaunchEffetOnSousMobile.md](TActionDescriptorLaunchEffetOnSousMobile.md)（fx_leurre 链/参数/共享）、[TFlagsModuleDescriptor.md](TFlagsModuleDescriptor.md)（flag 21↔FlareModule 315）、[TMouvementHandlerAirplaneDescriptor.md](TMouvementHandlerAirplaneDescriptor.md) L184（A-10/279 固定翼）。
- [06-misc.md](../06-misc.md) L158–178（旧浅层；2 实例/315/数值/直挂无 selector 均复核一致；“36 艘舰艇/两栖驳船”细分为 32 舰 + 4 驳船）；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L471（漏 ProjectileSpeed）；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) L251/L311–312；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) L257。
- 外部搜索（**只拿到搜索摘要，`web_fetch` 全文均超时，未读正文**）：[Wargame Fandom · Electronic countermeasure](https://wargame.fandom.com/wiki/Electronic_countermeasure)（“the amount of flares released depends on the value of the jet aircraft's ECM”）；[Steam · How does ECM work](https://steamcommunity.com/app/251060/discussions/0/2534848209927014345/)（玩家：ECM 越高掉越多，“flares are just visual indicators”）；[Steam · How do airplanes with AR missiles work?](https://steamcommunity.com/app/251060/discussions/0/616189106735443857/)（玩家：flare 是 IR 防御、chaff 对 radar）；[Something Awful 玩家帖](https://forums.somethingawful.com/showthread.php?threadid=3626494&userid=0&perpage=40&pagenumber=67)（玩家：flares cosmetic）。互相矛盾，**不能当字段证据**。
- 旧/错的数字：`bigmek_data/schema/property_classification.json` L3600–3670 的 `units_using=1367` 是旧口径，勿用；`rd_mod DATA_MODEL` 把 315 标成“飞机”不准确。

**旧浅档复核**：`06-misc.md` TFlareModuleDescriptor_MW 节的 2 实例、7 字段、315 覆盖、数值（208000、0.1/0.4、0.05、0.05、40°/5°、ProjectileSpeed），以及“无 selector”全部重现。新增修正：具体 32 舰 + 4 驳船；7 架 F-15 用 `fx_leurre_1`；8 个单位无 `fx_flare`；94 个 ECM=0/缺省；EXE 字符串；公式数值表；本轮未做实验。
