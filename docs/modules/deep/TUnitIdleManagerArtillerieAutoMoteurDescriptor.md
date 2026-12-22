# TUnitIdleManagerArtillerieAutoMoteurDescriptor · 单位待机管理器炮兵自动引擎描述符

| 项 | 值 |
|---|---|
| 类名 | `TUnitIdleManagerArtillerieAutoMoteurDescriptor`（单位待机管理器炮兵自动引擎描述符；自行/间瞄炮兵待机） |
| 规模 | **1** 个实例（#59014）；**0** 个声明属性（没有任何可调字段）；无未声明属性 |
| 状态 | `needs_test`（档案完成；8 条实验规格 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **确定**（结构/计数/引用/vtable/RTTI 来自全量数据复算 + `WarGame3.exe.orig` 只读静态反汇编）；行为语义来自静态推断、未实机 |
| 档案 JSON | [TUnitIdleManagerArtillerieAutoMoteurDescriptor.json](../../../data/modules/deep/TUnitIdleManagerArtillerieAutoMoteurDescriptor.json) |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-idle-artillerie` · 2026-12-22 |

## 0. 一句话

**间瞄炮兵专用的“炮塔待机管理器”**：全库唯一对象 `#59014`，**NDF 里声明 0 个属性**（所以没有 Spread/Wait/倍率可改）；静态反汇编显示它空闲时**不随机扫视**，只把炮管俯仰驱动到“**移动中 = 0°，静止 = AngleRotationBasePitch**”的目标，**偏航不经本类改动**。全库 165 个自行火炮/迫击炮/火箭炮单位 100% 使用它，另有 6 个 SSM 与 1 个 FSV 用它；共 251 座双轴炮塔 / 172 个单位 / 23 国。

## 1. 它做什么、引擎何时用它

它是 `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor` 引用的子对象（不是模块、也不在 `TurretDescriptorList` 里），只参与炮塔空闲时的姿态更新。

```text
TUniteAuSolDescriptor.Modules["WeaponManager"]
  → TModuleSelector.Default
    → TWeaponManagerModuleDescriptor.TurretDescriptorList[i]
      → TTurretTwoAxisDescriptor
          └ UnitIdleManagerDescriptor → TUnitIdleManagerArtillerieAutoMoteurDescriptor #59014  ← 本类
```

**数据事实（全量复算，2026-12-22）**

- 全库 126,019 个对象里，本类恰 **1** 个对象 **#59014**；**声明 0 个属性**；入边 **251** 条，全部来自 `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor`；出边 **0**。
- 251 座炮塔 → 172 个 `TWeaponManagerModuleDescriptor` → **172 个单位**（每单位 1 个 WM；93 个单位 1 座双轴塔、79 个单位 2 座塔）；**23 个国家**。
- 251/1,874 座双轴炮塔 = 13.4%；172/2,204 个单位 = 7.8%；1,709 条已填 `UnitIdleManagerDescriptor` 中 251 条 = 14.7%（其余 WatchForward 1,291 + DCA 167）；1,232 个“有任一 idle manager”的单位中 172 = 14.0%。
- 这 172 个单位的 `TypeUnitValue`：**Self-Propelled Artillery 76、Mortar Carrier 46、Multiple Rocket Launcher Vehicle 43**、无值 6、Fire Support Vehicle 1。**全库 TypeUnitValue=22 的 76/76、=23 的 43/43、=26 的 46/46 个单位都使用本类**；无值 6 个全是 SSM（BAL_SSM、Berliet_Exocet、MOBA、Redut_SSM、Rubezh_SSM、Type_88_SSM）；FSV 的 41 个单位里只有 `Unit_AR76_FIROS_ITA` 用。
- 不是 NDF 继承体系的一部分；WarGame3.exe 的 MSVC RTTI 显示本类**直接继承 `TUnitIdleManagerDescriptor`**（抽象基类，无 NDF 类/实例；与 WatchForward 是兄弟，DCA 才继承 WatchForward）。

### 1.1 引擎怎么用它（只读静态反汇编；未实机）

`TTurretTwoAxis` 运行时对象在 `+0x2A4` 存 `UnitIdleManagerDescriptor` 指针。初始化/刷新函数 `0xDABB60` 在 `0xDABCB0` 读 `desc+0x64`，`0xDABCB3` 写 `[turret+0x2A4]`（与 WatchForward 相同）。之后，TTurretTwoAxis 运行时 vtable `0x19CD834` 的 **第 22 槽（+0x58，函数 0xDA45A0）** 会在运行中驱动这份管理器：

```text
TTurretTwoAxis::updateIdle 0xDA45A0（各字段由反汇编读出）
  if (0xD90100(this)==0 && bl && arg2==0 && state.type==0) state.type = 1;   // 0xD93B40
  ...
  idx = 0xD93C10(this)            // 返回 [this+0xB8]+0x20（−1=无）
  if (idx == -1) return;
  if ([this+0x2A4] == 0) return;
  [this+0x2A9] = [this+0x2A8];
  rec = 全局表查询(idx);
  读 float rec+0x3C / rec+0x40 / rec+0x44；
  [this+0x2A8] = (x*x + y*y + z*z) > 0.0;          // 0xDA4782..0xDA4785
  desc = [this+0x2A4];
  desc->vtable[0x2C](&this[0x2A0], dt, &this[0x2AC], this);  // 0xDA478A
```

`+0x2A0` 的控制块（本档按代码用法命名）：`+0x2A4` = 本类描述符指针，`+0x2A8` = 上面算出的 byte 标志（旧值备份在 `+0x2A9`），`+0x2AC` = 4 字状态机结构（WF/DCA 用的 type/yaw/pitch/wait；**本类不读也不写**）。`arg2` 是 float，量纲为时间步长 dt（因为下游把速度乘以它）；`arg3` 是状态机指针。

**本类唯一的行为覆盖：vtable +0x2C（索引 11）→ `0xDB6E60`**（`ret 0x10`，4 个参数）：

```c
// ecx = this（描述符）；栈：[esp+4]=ctrl, [esp+8]=dt, [esp+C]=state, [esp+10]=turret
if (ctrl->byte[8] != 0) targetPitch = 0.0;
else                    targetPitch = 0xDAFF80(turret);   // 读 [turret+0x200]，初值来自 AngleRotationBasePitch
0xDAF130(turret, dt, targetPitch, 0);                      // 俯仰 setter；夹到 MinPitch..MaxPitch（+0x1F8/+0x1FC）并写 [turret+0x204]
// 没有调用 0xDAF930（偏航 setter）！
```

要点：

- **不随机扫视**：没有 WatchForward 的随机角函数（槽 12）、没有等待计时（槽 11 的状态机 1/2/3）、没有 `Spread` / `Wait*` / 倍率字段。
- **不控偏航**：`0xDB6E60` 只调俯仰 setter `0xDAF130`；偏航 setter 是 `0xDAF930`（写 `+0x20C`、读 `desc+0x50 AngleRotationMax` 与 `desc+0x54 AngleRotationBase`），本类槽 11 没有调用它。**不要把它读成“永远不会转炮塔”**——只说明待机管理器的这条路径不发偏航目标；战斗瞄准/其它系统仍会驱动炮塔。
- **俯仰目标分两档**：移动标志（ctrl byte +8）真 → **0.0 rad（水平）**；假 → **BasePitch**（`0xDAFF80`）；`AngleRotationBasePitch` 缺省时该值为 0。
- **倍率 = 1.0**：本类不覆盖槽 +0x28 的速度 getter，仍是基类 `0xC9FB70`（`fld1; ret`）。`0xDA9900`（俯仰/偏航 setter 内部调用的转速计算）最终乘 `desc+0x48 VitesseRotation`；故 Artillerie 的俯仰过渡按满转速走，不是 WatchForward 的 0.25×。
- “移动”语义是**推断**：`0xDA45A0` 把某单位记录 `+0x3C/+0x40/+0x44` 三 float 的平方和>0 写进 ctrl byte+8（最像速度向量非零=移动中）；实机验证见 AR-T2。

### 1.2 与基类 / 兄弟类的对照

| 类 | NDF 属性 | vtable 槽数 | 槽 10（速度 getter） | 槽 11 待机 tick | 槽 12/13 |
|---|---:|---:|---|---|---|
| `TUnitIdleManagerDescriptor`（基类，仅 RTTI） | 0（NDF 无类） | 12 | `0xC9FB70`=1.0 | `0xDB6EB0`：yaw→AngleRotationBase + pitch→BasePitch | — |
| **`TUnitIdleManagerArtillerieAutoMoteurDescriptor`** | **0** | **12** | **`0xC9FB70`=1.0（未覆盖）** | **`0xDB6E60`：pitch→(移动?0:BasePitch)，不动 yaw** | **—** |
| `TUnitIdleManagerWatchForwardDescriptor` | 7 | 14 | `0x6DAC90`（字段） | `0xDB6F10`（随机环视状态机） | `0xDAEDD0` 算角 / `0xDA9C90` |
| `TUnitIdleManagerDCADescriptor` | 5 | 14 | `0x6DAC90`（0.5） | `0xDB6F10`（同 WF） | `0xDAEC50` / `0xDA9C70` |

- 本类 vtable `0x19CD944` 全 12 槽（0..11）：`0xD9E020, 0x5690B0, 0xDB6980, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x55D190, 0x55D5D0, 0x563B90, 0xC9FB70, 0xDB6E60`。与基类 `0x19CD8D4` 相比只差 **槽 0（dtor）/槽 2（从 `[0x2050934]` 取类描述符的 getter）/槽 11（行为）**。
- 基类槽 11 `0xDB6EB0` 的流程：`call [turret.vtable+0x44]`（`0xD9F730`：读 `desc+0x54` = AngleRotationBase）→ `0xDAF930(turret, dt, AngleRotationBase, 0)` → `0xDAFF80` 得 BasePitch → `0xDAF130(turret, dt, BasePitch, 0)`。**基类=回默认姿态；本类=只回俯仰且多了“移动→0”的分支、不回 yaw**。这就是为什么本类字段为 0 也有可观察行为。
- **命名注意**：`ArtillerieAutoMoteur` 的法文词义像 “自行（automotrice）火炮（artillerie）”，中文档案题名“炮兵自动引擎”是直译。它不是“自动引擎（auto engine）”；本档证据支持“间瞄炮兵的待机管理器”的读法（数据侧所有炮/迫/火箭炮 100% 使用它），但该词义并非官方说明。

### 1.3 它不是什么

- **不是可配置的参数表**：0 个字段；任何 `Spread/Wait/倍率/垂直角` 都**不属于本类**（那是 WatchForward / DCA 的字段）。往本类加未声明属性会被严格 schema 拒绝。
- **不是 WatchForward 的子类**：RTTI 上本类与 WF 平级；DCA 才是 WF 的子类。三者的 vtable 长度与槽位也不同。
- **不是侦察/探测模块**：没有视野/探测/命中/射速字段；不被 Scanner/Visibility 引用。是否影响发现时间（纯姿态）仍需 AR-T6/WF 系列同型验证。
- **不是 `TStateEngineModuleDescriptor` 的 UnitIdle 状态机**；不是 `TUniteBehaviourDescriptor.IdleLookProba`；不是 `TTurretTwoAxisDescriptor.VitesseRotation`；不是 `TCriticalEffect_ReduceRotation` 的倍率。名字撞词，消费者不同。
- **不是 `TUnitIdleManagerDescriptor` 的空壳**：虽然是 0 字段，vtable 槽 11 的 0xDB6E60 与基类 0xDB6EB0 不同，行为可区分。

## 2. 实例、schema 与分布

### 2.1 唯一实例

| id | 属性数 | 入边（炮塔） | WM | 单位 | 国家 | 备注 |
|---:|---:|---:|---:|---:|---:|---|
| **59014** | **0** | **251** | 172 | 172 | 23 | 无 ClassNameForDebug；共享；全库唯一 |

### 2.2 “0 个属性”的口径（为什么 schema_reference 没有它）

- 直接数 `data/ndf/everything.ndfbin` 中 `property.class_id==167`（本类索引）：**0** 条；实例 `#59014` 的 `props` 也是 **0**。
- `data/reports/schema_reference.json` 有 **365** 个类 = 375 个类 − **10 个 0 属性类**（本类是那 10 个之一：`TWargameResourcesAccesser`、`TDebugDepictionSelector`、`TCosmeticSetToPoseOperatorDesc`、`TUnitIdleManagerArtillerieAutoMoteurDescriptor`、`FxEvent_OnAddToWorld`、`FxEvent_OnRemoveFromWorld`、`TMissileCarriageConnoisseurHandler`、`TLabelTransformScaleAsInterface`、`TSequenceCondition_CmdInDeck`、`TBaseClass`）。所以查不到不是丢数据。
- `data/reports/schema_classes.json`（375 类全表）有本类；`docs/UNIT_SCHEMA.md` 只列有属性的类（本类没有行）。`data/reports/schema_audit.json` 也没有它（同因 0 属性）。
- 结论：**本类的 `key_fields` = [] 是完整的“全部声明属性”覆盖**；不存在遗漏的字段。要调本类行为只能改宿主炮塔字段或换 `UnitIdleManagerDescriptor` 的指向（§4）。

### 2.3 覆盖分布（全库）

| 指标 | 值 |
|---|---:|
| 对象数 | 1（#59014） |
| 声明属性 / 实例属性 | 0 / 0 |
| 入边总数 | **251**（全部 `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor`） |
| 引用它的双轴炮塔 | **251 / 1,874 = 13.4%** |
| 引用它的 WM | 172（每 WM 1 台，无共享 WM） |
| 使用它的单位 | **172 / 2,204 = 7.8%** |
| 有任一 idle manager 的单位 | 1,232；本类 172（14.0%） |
| 已填 `UnitIdleManagerDescriptor` 的双轴炮塔 | 1,709（Artillerie 251 / 14.7%；WatchForward 1,291；DCA 167）；165 未填 |
| 单位内双轴塔数 | 1 座：93 单位；2 座：79 单位（251 座总） |
| 非双轴炮塔 / 混合 idle 目标 | 0 / 0 |

**角色分布（`TTypeUnitModuleDescriptor.TypeUnitValue`；与 WatchForward 深档同一口径）**

| 本类用户 | 单位数 | 该角色全库总数 | 占比 |
|---|---:|---:|---:|
| Self-Propelled Artillery（22） | **76** | 76 | 100% |
| Mortar Carrier（26） | **46** | 46 | 100% |
| Multiple Rocket Launcher Vehicle（23） | **43** | 43 | 100% |
| 无 TypeUnitValue | 6 | 813 | — |
| Fire Support Vehicle（25） | 1 | 41 | 2.4% |
| **合计** | **172** | | |

- 无值 6 个：`Unit_BAL_SSM`、`Unit_Berliet_Exocet`、`Unit_MOBA`、`Unit_Redut_SSM`、`Unit_Rubezh_SSM`、`Unit_Type_88_SSM`（全是 SSM/远程导弹发射车）。
- 唯一的 Fire Support Vehicle 用户是 `Unit_AR76_FIROS_ITA`（1976，ITA；FIROS 火箭发射车，被归为 FSV）。
- 其余 40 个 FSV（ASU-85、M42A1 Duster、ZSU-57-2、M163A2 VADS 等）中 38 个用 `WatchForward #59092`，1 个 `#59048` DCA，1 个无 manager。

**国家分布（23 国）**：URSS 16、ITA 11、ISR 10、HOL 9、RDA 9、US 9、FIN 9、FR 8、NK 8、CHI 8、SA 8、ROK 8、RFA 8、UK 7、JAP 7、YUG 7、TCH 6、POL 6、NOR 5、CAN 4、DAN 4、SWE 3、ANZ 2。

**其它**：年份 1945–1996；`UnitMovingType` 5 履带 80、3 轻型轮式 50、8 两栖履带 37、7 两栖轮式 5；`Category` 3 占 110、1 占 26、6 占 20、2 占 13、5 占 3。

### 2.4 宿主炮塔（`TTurretTwoAxisDescriptor`）字段分布——间接可调项

这些不是本类属性，而是 251 座引用塔上取值；因为本类行为会读它们，故列出（度/秒已从 rad 换算，仅便于阅读；NDF 里写的是 rad）：

| 字段 | 251 座塔的分布 |
|---|---|
| `Tag` / `TagIndex` | `tourelle1` 172（每台单位的第 1 塔）/ `tourelle2` 79（第 2 塔）；TagIndex 同样的 1:172 / 2:79 |
| `AngleRotationMax`（水平总弧） | 360°:171、180°:44、15°:34、90°:1、5°:1 |
| `AngleRotationBase` | **251 座全部未写（=0）**——本类不读它 |
| `AngleRotationBasePitch` | 10°:166、2°:1、未写:84（缺省 0）。主塔：10°×155、未写×16、2°×1；第二塔：10°×11、未写×68 |
| `VitesseRotation` | 30°/s:166、150°/s:78、80°/s:7。主塔 30°/s×156/172；第二塔 150°/s×68/79 |
| `AngleRotationMinPitch` | 未写:165（按 0）；−10°:86。第二塔 −10°×69/79 |
| `AngleRotationMaxPitch` | 75°:172、45°:78、89°:1 |
| `NbFX` | 1:235、12:6、10:4、4:3、16:1、20:1、24:1 |
| `MountedWeaponDescriptorList` | 1 项:121、2 项:104、3 项:26（无 4 项） |
| `TargetPositionPhysicalPropertyName` / `FlyingTimeAndHitPhysicalPropertyName` | 各 79/251 有值（`…Turret2`/`…2` 69，`…Turret1`/`…1` 10）；其余 172 未写；成对 |

> 主塔常见画像：`tourelle1`、360°、`AngleRotationBasePitch=10°`、`VitesseRotation=30°/s`、`MaxPitch=75°`、1–3 个挂载；第二塔常见 `150°/s`、−10°..45°、无 BasePitch——很像主炮 + 高射机枪/副武器。**35 个主塔的 `AngleRotationMax` 是 15° 或更窄**（15°×34 + 5°×1）、180°×43，使用本类时它们和 360° 主塔一样不扫视（本类根本没有 Spread）。窄弧的原始用途（转塔限位/导弹/火箭炮发射架）未在本档深究。
>
> TagIndex ≠ TurretDescriptorList 下标的本类例外有 2 座：`Unit_M87_Orkan #19476` 的列表是 [#51492（[0]，TagIndex 2，tourelle2）, #51493（[1]，TagIndex 1，tourelle1）]（两塔顺序颠倒）；其余 249 座一致。

## 3. 它怎么工作：逐段静态证据

> 以下地址均为 `data/orig/WarGame3.exe.orig` 的 VA（file offset = VA − 0x400C00）。`0x19CDxxx` 为 .rdata 的字符串/vtable。

### 3.1 注册、构造、vtable

- 类名串 `0x19CDDD8`（在 0x19CDCEC 起的连续类名块：TUnitIdleManagerDescriptor … WatchForward … DCA … **Artillerie**）。
- 类注册函数 **`0xDA2CD0`**：先确保父类 `[0x205092C]`（TUnitIdleManagerDescriptor）已注册（否则调 0xDA2E30）；以父类、类名 `0x19CDDD8`、ctor `0xDAE6A0`、实例大小 **0xC**、…（class global）创建；结果存 **`[0x2050934]`**。**没有字段注册函数**。
- 构造函数 **`0xDAE6A0`**：分配 0xC、调基类构造 `0x54EC90`、写 vptr = **`0x19CD944`**。实例只有 vptr + 8 字节（本类不用它们；没有 NDF 属性）。
- RTTI：TD **`0x1F010C8`**（名字 `0x1F010D0`，`.?AVTUnitIdleManagerArtillerieAutoMoteurDescriptor@IA@Eugen@@`）、COL **`0x1BD076C`**、vtable **`0x19CD944`（12 槽）**；紧邻其后的 `0x19CD974` 是 DCA 的 COL（`0x1BD07D0` → TD `0x1F01110`）。
- 邻居类注册函数：`0xDA2E30` 基类、`0xDA2EE0` WatchForward、`0xDA2D80` DCA。**看门牌别只看名字**：`0xDA2CD0` 是本类入口（WF 旧档写的 `0xDA2CE0` 是函数中部）。

**vtable 对照表**（只列有差异/关键槽）

| 槽 | 基类 0x19CD8D4 | **本类 0x19CD944** | WatchForward 0x19CD908 | DCA 0x19CD978 |
|---:|---|---|---|---|
| 0 dtor | 0xD9E140 | **0xD9E020** | 0xD9E1D0 | 0xD9E0B0 |
| 2 类描述符 getter | 0xD95D40 | **0xDB6980**（取 [0x2050934]） | 0xDB69A0 | 0xDB6990 |
| 7 | 0x55D190 | 0x55D190 | 0x5A0F10 | 0x5A0F10 |
| 10 速度 getter | 0xC9FB70（1.0） | **0xC9FB70（1.0，未覆盖）** | 0x6DAC90（字段） | 0x6DAC90（0.5） |
| 11 待机 tick | 0xDB6EB0 | **0xDB6E60** | 0xDB6F10 | 0xDB6F10 |
| 12 算待机角 | — | **—** | 0xDAEDD0 | 0xDAEC50 |
| 13 垂直角/收炮 | — | **—** | 0xDA9C90 | 0xDA9C70 |
| 槽数 | 12 | **12** | 14 | 14 |

### 3.2 本类槽 11 = 0xDB6E60（逐指令）

```text
0xDB6E60  mov eax,[esp+4]              ; arg1 = ctrl（&turret[0x2A0]）
0xDB6E64  cmp byte ptr [eax+8],0       ; ctrl byte +8 = 移动/标志
0xDB6E68  je  0xDB6E6F
0xDB6E6A  xorps xmm0,xmm0              ; flag!=0 → targetPitch = 0.0
0xDB6E6D  jmp 0xDB6E82
0xDB6E6F  mov ecx,[esp+0x10]           ; arg4 = turret runtime
0xDB6E73  call 0xDAFF80                ; → BasePitch 运行时值（读 [turret+0x200] + 一点修正）
0xDB6E78  fstp dword ptr [esp+4]
0xDB6E7C  movss xmm0,[esp+4]
0xDB6E82  mov ecx,[esp+0x10]           ; turret
          push 0; sub esp,8           ; args: (dt, targetPitch, 0)
          movss [esp+4], xmm0
          movss xmm0,[esp+0x14]       ; arg2 = dt
          movss [esp], xmm0
0xDB6E9C  call 0xDAF130               ; 俯仰 setter
0xDB6EA1  ret 0x10
```

- `0xDAF130`（`ret 0xC`）读俯仰限位 `0xDB00C0`（`turret+0x1F8`，来自 `AngleRotationMinPitch`）/`0xDB0020`（`turret+0x1FC`，来自 `AngleRotationMaxPitch`），把目标夹紧后写 `[turret+0x204]`（当前 pitch），并通过 `0xDA9900`（转速）推进；它**不碰 yaw**。
- `0xDAF930`（`ret 0xC`）才是偏航 setter：读 `[turret+0x20C]`（当前 yaw），读 `desc+0x50 AngleRotationMax` 与 `[desc+0x54]`（经 `vtable+0x44 → 0xD9F730`），写 `[turret+0x20C]` 与 `[turret+0x210]`。**`0xDB6E60` 没调用它**。
- `0xDAFF80`：读 `[turret+0x200]`（初始由 `AngleRotationBasePitch` 写入，`0xDABBB4→0xDABBB9`），再按 `0xD93C10` 查得对象经 `0xB54210` 取一个 float 做减法（动态修正）。所以“静止俯仰 = AngleRotationBasePitch”是近似（修正量未细读）。

### 3.3 谁在什么时候调本类：0xDA45A0

- `0xDA45A0` 是 **TTurretTwoAxis 运行时 vtable 0x19CD834 的第 22 槽（+0x58）**；`0x19CD88C` 存的就是它。它接受 `(float dt, byte arg2)`，`ret 8`，返回 bool。
- 开头（0xDA467B）调 `0xD90100(this)`；当它返回 0、`bl` 真、`arg2==0`、`[this+0x2AC]==0` 时，`0xD93B40` 把状态 type 置 1（进入 idle）。后面 `0xDA4683` 起若条件不满足，`0xD8B1C0` 把 type 清 0。
- 0xDA46C4 调 `0xD93C10` 取 `[this+0xB8]+0x20`（unit 索引；−1 则跳过）；再查 `[0x202E330]+0xAC` 下方 `0x2036BA0` 的全局表，从记录 `+0x3C/+0x40/+0x44` 读三个 float，平方和 >0 写 `[turret+0x2A8]`；0xDA478A 调描述符 `[vtable+0x2C]`，参数 `(&turret[0x2A0], dt, &turret[0x2AC], turret)`。
- 这段的 `bl`、`0xD90100()`、`arg2` 的完整语义尚未逐类解出（见 §7）。但**本类槽 11 不依赖状态机 type，也不改它**：进入状态 1 后每次调用都只做上面那段 pitch 过渡。

### 3.4 转速与倍率

- `0xDA9946` 在 TTurretTwoAxis 的转速计算里读取 `[turret+0x2A4]`（=描述符）并 `call [vtable+0x28]`；本类该槽 = 基类 `0xC9FB70`（`fld1; ret`）= **1.0**。所以 `0xDAF130`/`0xDAF930` 内的 `0xDA9900` 用满 `desc+0x48 VitesseRotation`（不是 0.25×/0.5×）。
- 数据上主塔多数 30°/s（0.523599 rad/s），第二塔 150°/s（2.617994 rad/s）。10° 的俯仰回位理论约 0.33 s（未实测，AR-T5）。

## 4. 怎么用 / 怎么改

1. **看**：单位 → `Modules['WeaponManager']` → TModuleSelector.Default → `TWeaponManagerModuleDescriptor` → `TurretDescriptorList[i]`（TTurretTwoAxisDescriptor）→ `UnitIdleManagerDescriptor` → #59014 对象页。本类 **0 字段、0 出边**：没有可编辑属性也没有子模块。
2. **原版默认**：全部 165 个 TypeUnitValue=22/23/26 的间瞄炮兵单位都用它；不要为了“看起来像坦克”把它换成 WatchForward。它 = 不扫视、保持 yaw、炮管回 BasePitch（多数 10°）/移动中压平。
3. **新炮兵单位**：复制同类单位的 `TTurretTwoAxisDescriptor` 链，`UnitIdleManagerDescriptor` 继续指 `#59014`（共享即可，不要 clone 后期待能调参）。
4. **复制/克隆的真相**：`#59014` 是单对象共享（251 塔/172 单位）。本类没有字段，**clone 它不会得到任何行为差异**；只在你想把新对象的类换成别的类型（需要工具支持改类）时才有意义。克隆单位/炮塔**不会**克隆这个共享 manager（仍指原 #59014）。
5. **要改行为只能**：
   - **换指向**：把目标炮塔的 `UnitIdleManagerDescriptor` 改指 `WatchForward #59092`（80°/1–4 s/0.25）或 `#59363`（180°/2–4 s）/DCA #59048（180°/2–4 s/0.5/10°）。这是不同的类，行为/字段全变；原版炮兵没有这种混合样本，未测。
   - **改宿主炮塔**：`AngleRotationBasePitch`（静止俯仰目标，rad；例如 0.174533→0.0872665 把 10°改 5°、0 为水平）、`AngleRotationMinPitch`/`AngleRotationMaxPitch`（夹紧）、`VitesseRotation`（过渡速度）。`AngleRotationBase` 与 `AngleRotationMax` 本类**不读**（它们只被其它系统/偏航用）。
   - **删引用**：把 UnitIdleManagerDescriptor 清空 → 控制 idle 俯仰过渡的代码路径停用（预期炮管留在当前角，战斗不受影响；AR-T6）。不要直接删共享 #59014 对象。
6. **不要**：往本类加 `Spread/WaitMin/Max/倍率/UseCustomVerticalAngles/VerticalAngle*`（未声明，严格校验会拒）；不要把“0 字段”当成“所有字段缺省”而补 0；不要把它当状态机/侦察模块；不要就地“调”共享对象。
7. **参数化替代**：如果只是想让炮兵炮塔也随机扫视，把 UnitIdleManagerDescriptor 指向一个 WF 克隆（并理解其字段）；如果只是想让静止炮管角度变，改 `AngleRotationBasePitch` 就够（省得换 manager）。

## 5. 引用关系、共享与覆盖

| 方向 | 来源/目标 | 条数 | 说明 |
|---|---|---:|---|
| **入** | `TTurretTwoAxisDescriptor.UnitIdleManagerDescriptor` | **251** | 每个炮塔恰好 1 次；251 个唯一 id；无其它类/字段 |
| **出** | — | **0** | 0 属性 → 无任何 ObjectReference/List |

- **共享**：单对象 `#59014` 服务 251 塔 / 172 单位 / 23 国；93 单位 1 塔、79 单位 2 塔。**同一单位所有双轴塔都指 #59014**（原版中 0 个混合目标，0 个部分覆盖，0 个非双轴塔）。
- **单位级一致**：`UnitIdleManagerDescriptor` 的 1,709 条已填引用分布在 4 个对象（#59092 1010、#59363 281、#59014 251、#59048 167）；165 座双轴塔未填。不要把 1,709 全算本类。
- **数据联动（不是引用）**：`TTypeUnitModuleDescriptor.TypeUnitValue` 与 manager 选类 100% 重合于 22/23/26，但两者没有 ObjectReference 关系；引擎按指针 vtable 分派（数据事实 ≠ 引擎按角色选）。
- **同批 DCA 对照**：DCA 是 WF 子类（14 槽），不是本类的子类；它有自己的 5 个字段（属性 id 1078–1082）。本档 DCA 对照来自 `schema_reference.json` + RTTI/反汇编（写档时同批 DCA 深档尚未落盘）。

## 6. 样本与链路

```text
样本 A（自行火炮，2 塔）
Unit_2S19_MstaS #18638（URSS, TypeUnitValue 22, 1989, 履带）
  → WeaponManager selector #20932 → WM #34479（WeaponDescriptor_Unit_2S19_MstaS）
    ├ TurretDescriptorList[0] #47385（tourelle1，360°，BasePitch 10°，30°/s，3 挂载，NbFX 1）→ UnitIdleManagerDescriptor #59014
    └ TurretDescriptorList[1] #47386（tourelle2，360°，−10°..45°，150°/s，2 挂载，NbFX 1）→ UnitIdleManagerDescriptor #59014

样本 B（自行火炮，2 塔）
Unit_M109_A6_Paladin #19330（US, 22, 1992）→ selector #25236 → WM #38454 → #50823(tourelle1,360°,10°,30°/s,3 mounts) / #50824(tourelle2,360°,−10..45°,150°/s,1 mount) → 都 #59014

样本 C（火箭炮）
Unit_M270_MLRS #19399（US, 23, 1986）→ selector #25597 → WM #38815 → #51134（tourelle1，180°，10°，30°/s，1 mount）→ #59014

样本 D（迫击炮车）
Unit_2S9_Nona #18647（URSS, 26, 1981）→ selector #20987 → WM #34533 → #47427（tourelle1,360°,10°,30°/s,3 mounts）→ #59014

样本 E（重火箭炮，NbFX 12）
Unit_TOS1_Buratino #19991（URSS, 23, 1988）→ selector #29021 → WM #41988 → #54047（tourelle1，180°，10°，30°/s，NbFX 12）→ #59014

样本 F（FSV 异类）
Unit_AR76_FIROS_ITA #18702（ITA, 25, 1976）→ selector #21412 → WM #34928 → #47718（tourelle1，180°，10°，30°/s）→ #59014

样本 G（无角色 SSM）
Unit_BAL_SSM #18738（URSS, 无 TypeUnitValue, 1994）→ selector #21634 → WM #35135 → #47884（tourelle1,360°,80°/s,无BasePitch）→ #59014
```

**与 T-34 的边界**：`Unit_T34_85M #19914 → #28612 → WM #41579 → #53659/#53660 → #59092`（WatchForward），**不是本类**。本类对 T-34 不存在任何自然引用；把它硬挂到 T-34 炮塔上的测试见 AR-T7。

**社区先例**：`archive/research/rd_mod-src/.../XJU9_ZTZ_99A_CHI.unit.wsd` 等 WSD 只内联 `TUnitIdleManagerWatchForwardDescriptor`（80/1/4/0.25）；`archive/research` 没有 `ArtillerieAutoMoteur` 的社区用例/字段说明。也就是说这个类没有公开的 mod 样例。

## 7. 坑（16 条）

1. **0 字段**：不要寻找/添加 Spread、WaitMinInSeconds、WaitMaxInSeconds、TurretRotationSpeedMultiplier、UseCustomVerticalAngles、VerticalAngle*；它们不是本类的。严格 schema 会拒未声明属性。
2. **schema_reference 查不到它是正常的**：365 个有属性类里没有它；`schema_classes.json`/live NDF 里有。375−10 个 0 属性类被省略。
3. **#59014 单例共享 251 塔/172 单位**：不能就地改（也无字段可改）；克隆它不产生新行为，只多一个同行为对象。
4. **不是 WF 子类**：RTTI 上 Artillerie 与 WF 平级，DCA 才继承 WF；vtable 12 vs 14 槽。不要套用 WF 字段或“0.25 倍率”的预期。
5. **“移动→0°”是静态推断**：标志来自 ctrl byte +8 ← 记录 +0x3C..+0x44 的平方和>0；具体是速度/移动/其它未实机验证（AR-T2）。
6. **不控 yaw ≠ 永不转**：只说明本类槽 11 不调用 `0xDAF930`。战斗瞄准/其它系统仍可能驱动偏航；不要据此改 `AngleRotationBase` 期待 idle 变化（本类不读）。
7. **静止俯仰是 `AngleRotationBasePitch`（rad）**，不是本类字段；10°=0.174533 rad。缺省 84 座未写 → 0；不要写 10（会被当 10 rad）。
8. **`VitesseRotation` 是 rad/s**，30°/s=0.523599。本类速度倍率 1.0，所以俯仰过渡也吃它；调它同时影响战斗水平转速。
9. **别把 `AngleRotationMax` 当“本类 Spread”**：本类不扫视；`AngleRotationMax` 只由偏航 setter（本类不调）和其它系统用。
10. **角色 100% 重合只是数据相关**：引擎看指针/vtable；无 TypeUnitValue→manager 引用。把 #59014 挂到别的炮塔按同一代码跑（AR-T7）。
11. **7 个异常单位**：无值 6 个是 SSM，1 个 FSV 是 AR76_FIROS_ITA。别把“炮兵只=22/23/26”写死。
12. **1,709 不等于本类**：填了 idle 的双轴塔 1709 = WF 1291 + DCA 167 + Artillerie 251；还有 165 未填。
13. **新增炮兵单位要连炮塔一起复制**：只复制 unit 不改 chain，其炮塔的 idle 引用仍是原共享 #59014；要私有 manager 时（其实没必要）也要克隆。
14. **同名 `VerticalAngleMax` 在 DCA（10°）** 属另一个类（属性 id 1082、DCA 5 字段）——不要抄到本类。
15. **不要与 `TStateEngineModuleDescriptor.UnitIdle` / `IdleLookProba=0.03` / `TCriticalEffect_ReduceRotation` 混**。
16. **只扫了 everything.ndfbin 与 WarGame3.exe.orig**；DLC/其它 ndfbin、脚本按名引用未扫；未启动游戏。

## 8. 静态证据（WarGame3.exe.orig，只读；未运行）

`data/orig/WarGame3.exe.orig` = 30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；`data/ndf/everything.ndfbin` = 1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`（126,019 对象 / 375 类 / 1,996 属性）。

**注册/结构**

- 类名 `0x19CDDD8`；注册函数 **0xDA2CD0**（parent `[0x205092C]`、name `0x19CDDD8`、ctor `0xDAE6A0`、size **0xC**、类描述符存 `[0x2050934]`）。无字段注册。
- ctor `0xDAE6A0`（vptr `0x19CD944`）；RTTI TD `0x1F010C8`/名字 `0x1F010D0`、COL `0x1BD076C`、vtable `0x19CD944` 12 槽（后随 DCA 的 COL `0x1BD07D0`）。
- 基类 `0xDA2E30`、WatchForward `0xDA2EE0`、DCA `0xDA2D80`；基类 vtable `0x19CD8D4`（12），WF `0x19CD908`（14），DCA `0x19CD978`（14）。
- vtable 差异：本类仅改槽 0/2/11；槽 10 仍基类 `0xC9FB70`（1.0）；没有槽 12/13。

**行为**

- `0xDB6E60`（本类槽 11）：`ctrl[+8] != 0 → 0.0`，否则 `0xDAFF80`；`0xDAF130(turret, dt, target, 0)`；不调 `0xDAF930`（=偏航 setter，写 +0x20C，读 desc+0x50/+0x54）。
- `0xDAF130` 用 `0xDB00C0`/`0xDB0020` 读 +0x1F8/+0x1FC（Min/MaxPitch），写 `[turret+0x204]`；`0xDAFF80` 读 `[turret+0x200]`（=AngleRotationBasePitch 的运行时副本），以 `0xD93C10`+`0xB54210` 作一点修正。
- 基类槽 11 `0xDB6EB0`：`vtable+0x44`（0xD9F730 读 desc+0x54 AngleRotationBase）→ `0xDAF930(dt, AngleRotationBase)` → BasePitch → `0xDAF130(dt, BasePitch)`。本类删去 yaw 回正、把 pitch 增加“移动→0”分支。
- `0xDA45A0`（TTurretTwoAxis vtable `0x19CD834` 槽 +0x58/index 22）：`0xD90100` 结果 + `bl` + arg2 + state 判定设 `[this+0x2AC]=1`；`0xD93C10` 取 `[this+0xB8]+0x20`；`0xDA46F5..0xDA4751` 读单位记录 +0x3C/+0x40/+0x44 平方和，`0xDA4785` 写 `[this+0x2A8]`；`0xDA478A` 调 `[desc+0x2C]`（arg1=`&this[0x2A0]`，arg2=dt，arg3=`&this[0x2AC]`，arg4=this）。
- `0xDABB60`：`desc+0x58/+0x5C/+0x60` → `[this+0x1F8/+0x1FC/+0x200]`；`desc+0x64` → `[this+0x2A4]`（读 `0xDABCB0`，写 `0xDABCB3`）。
- `0xDA9946`：读 `[this+0x2A4]` 的 vtable+0x28（速度倍数）；本类=基类 1.0；乘 `[desc+0x48]` VitesseRotation。
- 未细读：`0xD90100`/`bl`/arg2 的完整语义；`0xDAFF80` 的 `0xB54210` 修正量；`0xDA9900` 内由 0xA76AA0 决定的因子。

**社区/文档检索**：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/mounts-loadouts.md`、`movement-sensors.md` 无 UnitIdleManager 条目；`archive/research/rd_mod-src/...` 的 docs 与 WSD 只有 WatchForward（无 ArtillerieAutoMoteur）；WARNO-DATA Data-Dictionary 无 UnitIdleManager；web_search `TUnitIdleManagerArtillerieAutoMoteurDescriptor` / `ArtillerieAutoMoteur` / `UnitIdleManagerDescriptor` 无有效结果。

## 9. 待验证实验（全部 `not_run`；详情见 JSON `tests`）

| id | 优先级 | 测什么 | 预期（若静态结论成立） |
|---|---|---|---|
| **AR-T1** | P0 | 基线空闲：2S19 / M109A6（BasePitch 10°）静止无目标 ≥60 s；再攻击→取消目标，看 yaw/pitch。 | yaw 不变、不随机扫视；pitch 停在 ~10°；取消目标后 yaw 保持当前角度，不回 0。 |
| **AR-T2** | P0 | 移动 vs 静止：静止→移动→停下，读 pitch；另用 M270/TOS-1。 | 静止 ~10°；移动中 0°；停下回 ~10°。若不符，则 byte+8 不是移动标志或 idle 未进入。 |
| **AR-T3** | P0 | 克隆主塔把 `AngleRotationBasePitch` 从 10°(0.174533) 改 5°/0；待机读 pitch。 | 静止 pitch 随其变；移动仍 0°；证明 0xDAFF80 来源。 |
| **AR-T4** | P1 | 把主塔 UnitIdleManagerDescriptor 改指 WatchForward #59092；待机 ≥60 s。 | 变成 ±40° 随机扫视、1–4 s 停顿、0.25× 转速；与 #59014 基线全不同。 |
| **AR-T5** | P1 | 量俯仰回位时间；改克隆炮塔 VitesseRotation（×4/×0.25）再量。 | 角速度≈VitesseRotation×1.0；10°约 0.33 s；改转速时间反比变化；非 0.25×。 |
| **AR-T6** | P1 | 删 UnitIdleManagerDescriptor 引用；比较待机 pitch 与战斗瞄准/射击/命中。 | 待机不再自动回俯仰；战斗不变；若删除后仍回正，说明另有机制。 |
| **AR-T7** | P2 | 把 T-34 主塔 #53659 改指 #59014；待机看是否不再 ±40° 扫视、yaw 是否保持。 | 行为只由类决定：不扫视、yaw 不动、pitch 留 0°（T-34 BasePitch 缺省 0）。 |
| **AR-OFF1** | P1 离线 | clone #59014→N（0 props）→改一条引用→临时 ndfbin 往返/校验；试加 `Spread` 被拒。 | 新对象 0 属性、反射一致；原 #59014 不变；加字段报未声明。未启动游戏。 |

## 10. 未知项（open questions）

1. ctrl `[turret+0x2A8]` byte 的真实语义（当前按“单位记录 +0x3C..+0x44 三 float 平方和>0 = 速度非零/移动”理解），需 AR-T2。
2. `0xDA45A0` 的调用时机/两个参数来源未逐一定位；`arg2==0` 是进入 idle type=1 的条件之一。谁在什么节奏调它未明。
3. `0xD90100(this)` 的返回值、`bl`（由 `[unit+0x20]` 查表对象 vtable+0x5C 决定）分别代表什么（目标？存活？）未确认；它们决定 idle 状态进出。
4. `0xDAFF80` 的“BasePitch 动态修正”是什么（`0xD93C10` 查对象 → `0xB54210` 的 float 相减；后座/动画/地形？）未细读，实测 pitch 可能略异于 AngleRotationBasePitch。
5. 本类忽略 WF 状态机（+0x2AC type/yaw/pitch/wait），也从不写状态；状态长期停在 type=1 是否影响其它消费方，静态只看到 da45a0 的 `type!=0` 判断，尚无其它消费点被追到。
6. 为什么全部 165 个 TypeUnitValue=22/23/26 都用本类（制作组统一配置？按角色批量赋？）；引擎无 TypeUnitValue→manager 引用，无直接代码联系。
7. 6 个无值 SSM 与 1 个 FSV（AR76_FIROS_ITA）是否被算作炮兵；其余 40 个 FSV 大多用 WF #59092（ASU-85、M42A1 Duster 等）。角色枚举与 manager 选取不等价，制作意图未明。
8. “不控 yaw”在实机是否等价于待机不归正、其它瞄准系统 idle 时是否仍发 yaw 指令——未验证。
9. 换到非炮兵炮塔是否被 gate（静态槽 11 不查角色，只读 ctrl 与宿主俯仰限位）；AR-T7。
10. `0xDAF130 → 0xDA9900` 里由 `0xA76AA0` 决定的因子在 idle 下是否恒 1.0 未确认（AR-T5 测净效果）。
11. 只扫 `everything.ndfbin`；DLC/其它 ndfbin、场景/脚本按名引用未扫。`ArtillerieAutoMoteur` 词义“自行火炮”是推断，非官方说明。
12. 社区零资料：无本类说明/字段/用例；rd_mod WSD 全部使用 WatchForward 模板。

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式/验收）
- `data/reports/schema_classes.json`（375 类，含本类索引 167）；`data/reports/schema_reference.json` 无本类（只收 365 个有属性类）；`data/reports/schema_reference.json` → `TUnitIdleManagerWatchForwardDescriptor` / `TUnitIdleManagerDCADescriptor`（兄弟对照）
- `docs/modules/01-weapons.md` §TTurretTwoAxisDescriptor（UnitIdleManagerDescriptor 三型、ArtillerieAutoMoteur 251、WatchForward 1291、DCA 167）
- `docs/modules/deep/TTurretTwoAxisDescriptor.md` / `.json`（父链深档：13 属性、idle 四对象、T-34 用 #59092）
- `docs/modules/deep/TUnitIdleManagerWatchForwardDescriptor.md` / `.json`（兄弟深档：RTTI/层级、3 实例 7 字段、#59092/#59363/#114670）
- `docs/modules/04-move-sense.md`（检索：无 UnitIdleManager 条目）
- `docs/UNIT_SCHEMA.md`（只有 WF L457 / DCA L539 的行；本类 0 属性无行）
- `docs/NDF_DATA_GRAMMAR.md` §4.4 / `docs/SCHEMA_AUDIT.md` §1.1（TypeUnitValue 角色枚举）
- `docs/UNIT_AUTHORING_GUIDE.md` L272–279（UnitIdleManagerDescriptor→watchforward 59092 示例）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md`、`movement-sensors.md`（无 idle 条目；AngleRotationMax/Base/VitesseRotation 说明）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` L752–759/L780（及 Type_85_III_CHI 等；只出现 WatchForward 模板）
- `archive/shelved/reverse_engineering/re_rtti.txt` L9143–9174（TUnitIdleManager* RTTI）
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`）只读：类注册 0xDA2CD0、ctor 0xDAE6A0、vtable 0x19CD944、0xDB6E60、0xDA45A0、0xDAF130/0xDAF930、0xDAFF80、0xDABB60、0xDA9946 等（§8）
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…9DC2C8`；126,019 对象 / 375 类 / 1,996 属性）全量复算
- web：<https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary>（读过，无 UnitIdleManager）；web_search `TUnitIdleManagerArtillerieAutoMoteurDescriptor`、`ArtillerieAutoMoteur`、`UnitIdleManagerDescriptor`、WGRD 炮兵 idle turret 无有效结果（查过）
