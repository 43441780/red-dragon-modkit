# TAirplaneConstantesModernWarfareDescriptor · 现代战争·飞机常量（深度档案）

> 状态：**needs_test** ｜ 置信度：**确定**（数据结构 / 计数 / 值 / 引用 / EXE 静态调用链确定；字段精确玩法语义、单位与改值效果未实机）
> 作者：`deep-airplanemwconst` ｜ 更新：2026-12-22 ｜ 未启动游戏、未改 NDF（只读脚本在 `%TEMP%`）
> 数据：`data/ndf/everything.ndfbin`（Build 131544，1,578,004 B，sha256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,258 顶层 / 15,874 EXPR）
> EXE：`WarGame3.exe` 30,103,040 B，sha256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，imagebase 0x400000（只读静态反汇编）
> 机读版：[TAirplaneConstantesModernWarfareDescriptor.json](../../../data/modules/deep/TAirplaneConstantesModernWarfareDescriptor.json)

---

## 0. 一句话

**全库唯一实例 #1 的 top-level 全局常量单例**：0 条 NDF 引用、0 个 ObjectReference；靠 TOPO + EXPR 名 `$/GFX/Everything/AirplaneConstantesWargame` 暴露；5 个标量经 native `apply` 写入全局变量，供 279 架固定翼的**撤离航点（角度 25° / 高度 910000）**、**失目标超时（-1=关）**、**两次起飞间隔（0.6 s = 3 tick）**、**Winchester 弹尽判定（主武器全空=True）**使用。

```text
EXE native（vtable 0x19BE210 · slot 7 = 0xC2C330  apply）
        │  读 NDF 对象 #1 的 5 个标量，写 5 个全局
        ├─ 0x1DB6B70 EvacuationAngle   ─→ 0xD2D6B0 撤离航点构建 ─→ 0xD82350(…, angle)
        ├─ 0x1DB6B74 EvacuationAltitude─→ 0xD2D6B0（点的 z + 值）、0xD317C0（高度阈值判定）
        ├─ 0x204CDF4 TargetLostTime     ─→ 0xD177B0（elapsed vs floor(v×5)；<0 → return 1）
        ├─ 0x204CDF8 int(gap×5)         ─→ 0xCC4260（[ecx+0x10] = max(旧值+gap, 参数)）
        └─ 0x1DB6B78 Winchester bool    ─→ 0xBECD90（HasMainSalvo / SalvoIsMainSalvo → return 2）

NDF：TAirplaneConstantesModernWarfareDescriptor #1（class 索引 1；top=True；EXPR $/GFX/Everything/AirplaneConstantesWargame）
     ← 全库 0 条 ObjectReference 入边 / 0 条出边
```

---

## 1. 数据事实速览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TAirplaneConstantesModernWarfareDescriptor`（旧译「飞机现代战争描述符」；本档用 deep_state 的「现代战争·飞机常量描述符」） | `data/reports/schema_reference.json`、`data/modules/deep_state.json` |
| class_id / 类索引 | **1** / `n.classes[1]`（`n.classes[0]`=`TCurrentSavingVersion`） | `core/ndf.py` 只读重算 |
| 声明属性 | **5**：`EvacuationAngle`、`EvacuationAltitude`、`TargetLostTimeInSeconds`、`TempsEntreDeuxDecollagesEnSecondes`、`EvacWinchesterToutesLesArmesPrincipales`（prop_id 1–5） | §2.1 |
| 类型 | **4×Float32 + 1×Bool**（属性声明无其它类型） | `data/schema/unit_schema/class_schema_all.json` |
| 实例 | **1**：`#1`（OBJE offset 60），无第二个；无 `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId` / `InitStage` | `core/ndf.py` |
| 填充 | **5/5**（schema_reference：used=1 / total=1 / fill=1.0） | `schema_reference.json` |
| top-level | **True**（`n.top_objects` 30,258 个之一） | TOPO 集合 |
| EXPR 导出 | **1 条**：`$/GFX/Everything/AirplaneConstantesWargame`（15,874 条唯一路径之一） | EXPR 树 |
| ObjectReference | **出 0 / 入 0**（全部 126,019 对象递归扫 List / MapList / Map） | §3 |
| 全 VFS | 12,093 个 `.ndfbin` 全扫，类名/字段名只在 `pc\ndf\patchable\gfx\everything.ndfbin` 命中 | `vfs_index.json` + 全扫 |
| T-34 | **不在**（0 入边、对象图不可达；T-34 无固定翼模块） | §3.5 |
| 作用域 | **全局**：279 架固定翼 + 所有读这些全局的 native 状态机；没有 per-unit 分流 | §4、§5 |

**schema_reference 自动直译**（只作线索）：EvacuationAltitude「撤离高度」、EvacuationAngle「撤离角度」、EvacWinchesterToutesLesArmesPrincipales「撤离弹药耗尽全部武器主要」、TargetLostTimeInSeconds「目标丢失时间秒」、TempsEntreDeuxDecollagesEnSecondes「时间之间二起飞秒」。旧 `component_audit.json` 的 `zh_label` 把 TargetLostTimeInSeconds 写成「目标时间秒」（漏了 Lost），本档更正为「失目标超时」。

---

## 2. 唯一实例与五个字段

### 2.1 五字段全表

| prop_id | 字段 | 类型 | native 偏移 | 原值（ndf.py 直读） | Float32 bits | 读数 / 换算 |
|---:|---|---|---|---:|---|---|
| 1 | `EvacuationAngle` | Float32 | `0x0C` | `0.4363323152065277` | `f366df3e` | **25.0000001°**（弧度值 25×π/180） |
| 2 | `EvacuationAltitude` | Float32 | `0x10` | `910000.0` | `002b5e49` | 910000.0（native 高度原值；单位未证） |
| 3 | `TargetLostTimeInSeconds` | Float32 | `0x14` | `-1.0` | `000080bf` | -1.0（按静态分支 = 关闭超时） |
| 4 | `TempsEntreDeuxDecollagesEnSecondes` | Float32 | `0x18` | `0.6000000238418579` | `9a99193f` | **0.6 s = 3 tick**（×5 → floor） |
| 5 | `EvacWinchesterToutesLesArmesPrincipales` | Bool | `0x1C` | `True` | —（1 字节 01） | True |

- 对象只写这 5 个属性；**没有** `_ShortDatabaseName`、`ClassNameForDebug`、空属性或嵌套对象。
- 声明顺序（PROP 表）：`EvacuationAngle` → `EvacuationAltitude` → `TargetLostTimeInSeconds` → `TempsEntreDeuxDecollagesEnSecondes` → `EvacWinchesterToutesLesArmesPrincipales`；与 EXE 属性注册顺序一致。
- 值顺序：原对象属性按 prop_id 1→5 存储（与声明顺序相同）。
- 五个值**互不相同**，全库各只有 1 个样本（没有第二实例可统计分布）。

### 2.2 精确读法 / 换算

| 字段 | 数学关系 | 备注 |
|---|---|---|
| EvacuationAngle | 0.4363323152065277 rad × 180/π = **25.0000001°**；25°→rad = 25×π/180 = 0.4363323129985824（Float32 舍入） | **弧度**，不是度。WGRD 的角度字段（如炮塔 `AngleRotationMax`）也用弧度。 |
| EvacuationAltitude | 910000.0（无换算证据；**不要** ÷52 或 ÷74.2857） | 与 `FlyingAltitude` 26000–52000 差 17.5 倍，不是同一量级。 |
| TargetLostTimeInSeconds | -1.0；非负时 tick 阈值 = floor(v×5.0)（2.0→10 tick） | 特殊分支：`v < 0` → return 1；不是按 0 秒处理。 |
| TempsEntreDeuxDecollagesEnSecondes | 0.6×5.0 = 3.0 → floor → **3 tick** | 5 tick/s（0.2 s/tick）；`0.1` 秒会被 floor 掉成 0 tick。 |
| EvacWinchesterToutesLesArmesPrincipales | Bool（1 字节） | True 的唯一原版值。 |

**NDF 加载前**（`.data` 静态初值，只作参考）：`0x1DB6B70` = `db0f493f` = **0.7853982 rad（45°）**；`0x1DB6B74` = `00e8fd47` = **130000.0**；`0x1DB6B78` = **1**。apply 后被 #1 的 25° / 910000 / True 覆盖。这说明 native 侧有默认/种子值，但数据是权威输入。

### 2.3 唯一实例全值

```json
{
  "id": 1,
  "class_id": 1,
  "top": true,
  "expr": "$/GFX/Everything/AirplaneConstantesWargame",
  "values": {
    "EvacuationAngle": 0.4363323152065277,
    "EvacuationAltitude": 910000.0,
    "TargetLostTimeInSeconds": -1.0,
    "TempsEntreDeuxDecollagesEnSecondes": 0.6000000238418579,
    "EvacWinchesterToutesLesArmesPrincipales": true
  }
}
```

---

## 3. 引用关系与登记方式

### 3.1 0 条出边

5 个属性全是标量（4×Float32，1×Bool），没有任何 `ObjectReference` / `List` / `MapList` / `Map` 值。**本类不引用任何对象**。

### 3.2 0 条入边（全库递归扫）

对 `data/ndf/everything.ndfbin` 的 **126,019 个对象**的每个属性递归扫 `ObjectReference`（含 `List` / `MapList` / `Map` 嵌套）：指向 `#1` 的边 **0 条**。没有任何类、`TModuleSelector`、`TUniteDescriptor` 或容器指向它。

→ **从任何单位 / 模块 / 对象图出发都到不了它**（T-34 闭包、固定翼对象图均无）。不要指望 `/unit` 或 `nest_graph` 里能点到它。

### 3.3 它靠 TOPO + EXPR 名登记（而不是 NDF 引用）

| 登记方式 | 事实 |
|---|---|
| TOPO（`top=True`） | `#1 ∈ n.top_objects`（全库 30,258 个顶层对象之一；`#0 TCurrentSavingVersion` 之后就是它） |
| EXPR 树导出 | 全树 15,874 条唯一路径中**恰 1 条**指向 `#1`：`$/GFX/Everything/AirplaneConstantesWargame`（`$`→`GFX`→`Everything`→名） |
| RTTI / EXE | `.?AVTAirplaneConstantesModernWarfareDescriptor@IA@Eugen@@` @ `0x1EE2024`（`re_rtti.txt:8330`）；类名字符串 @ `0x19BE238`；工厂 + vtable + apply 见 §4 |
| 对象名字段 | **无**。`ClassNameForDebug` = 0、`_ShortDatabaseName` = 0、`DescriptorId` = 0、`InitStage` = 0。只能靠 id `#1` 或类枚举（`core/ndf_explore.py class-objs TAirplaneConstantesModernWarfareDescriptor`）定位 |

**注意**：EXPR 路径保留的是 ALB 时代的名字 `AirplaneConstantesWargame`（不是 class 名）；EXE 里没有这个完整字符串（它是 EXPR 树里的 TRAN token）。WGRD 其它顶层常量也是这个惯例（见 §3.4）。

### 3.4 同族全局常量（同模式，非引用）

| id | 类 | EXPR 名 | 说明 |
|---:|---|---|---|
| 0 | `TCurrentSavingVersion` | `…/CurrentSavingVersion` | 存档版本 32 |
| **1** | **本类** | **`…/AirplaneConstantesWargame`** | 本文 |
| 2 | `TModernWarfareArrivalFormationConstantes` | `…/ArrivalFormationConstantesWargame` | 6 个编队间距 Float32；RTTI 有 `TSingleton<…>` |
| 3 | `TFormationConstantes` | `…/FormationConstantes` | 9 个阵型表 |
| 18 | `TEvaluationMenaceConstantesDescriptor` | `…/EvaluationMenaceConstantes` | `CercleMenace=26000.0` |
| 23 | `TStrategicActionConstantsDescriptor` | `…/StrategicActionConstants` | 43 个战略行动常量 |
| 18515 / 18517 / 18529 | `TBase_Apparence_Constante` / `TParamShaderModifier_Constante` / `TBaseUniteConstantes` | `…/Base_Apparence_Constante` 等 | 顶层常量 |
| 114243 / 114259 / 115029 | `TUniteDescriptorConstantes` / `TModernWarfareUniteDescriptorConstantes` / `TWorldConstantes` | （略） | 顶层常量 |

（都只顺带核对：0 引用是本类已证；其它仅同样在顶层，未逐一全查入边。）

### 3.5 全 VFS 唯一 / T-34 无关

- `data/reports/vfs_index.json` 的 **12,093 个 `.ndfbin`** 全部解压扫描：只有 `pc\ndf\patchable\gfx\everything.ndfbin` 命中本类名或字段名（其它 12,092 个 0 命中）。
- **T-34 不在链上**：`Unit_T34_85M #19914` 的单位与公司模块没有 `AttacheAeroport` / `Airplane` 槽，且 #1 全库 0 入边 → 任何 BFS 都到不了。本类只影响 **279 架固定翼**。
- 所有 `TAirplaneConstantes*` 类名里，NDF 只有本类一个（class 名搜索）；不存在第二个常量持有者。

### 3.6 这些容易混淆的东西（都不是本类）

| 对象 | 是什么 | 与本类关系 |
|---|---|---|
| `TAirplaneModuleDescriptor #77121` | 公司级 Airplane 槽的唯一描述符：`ControllerName='AirplaneController'`、`EvacuationTime=8.0`（279 家公司直挂） | 无 NDF 引用；公司级「撤离时长」，EXE 另有未声明的 `TravelDuration`（+0x1C）。见 [TAirplaneModuleDescriptor.md](TAirplaneModuleDescriptor.md) |
| `TMouvementHandlerAirplaneDescriptor`（279）→ `TAirplanePhysicsConfiguration`（284 / 279 在用） | 单位级飞行：Maxspeed、FlyingAltitude/MinimalAltitude、气动几何与操纵 | 无引用；`FlyingAltitude` 26000–52000 与本类 EvacuationAltitude 910000 不是一个量级 |
| `TPositionModuleDescriptor.LowAltitudeFlyingAltitude` | 单位位置模块里的低空飞行高度副本 | 无关（278/279 与 handler 的 FlyingAltitude 相等） |
| `TWeaponManagerModuleDescriptor` 的 `HasMainSalvo`（+0x118）、`SalvoIsMainSalvo`（+0x108） | 逐机「哪些弹药池空了会让飞机 evac winchester」 | **互补**：本类是全局开关，EXE 的 0xBECD90 同时读二者。见 [TWeaponManagerModuleDescriptor.md](TWeaponManagerModuleDescriptor.md) |
| `TCriticalEffect_EvacuateAirplane`（2 实例，挂在 Airplane CE #45192） | 暴击「Turbine failure」强制立刻撤离 | 独立机制；无引用 |
| `TAirplaneConstantesWargame` | ALB 旧类名（cr173 截图里有 EvacuationAngle/EvacuationAltitude 两个同值字段） | 不是 WGRD NDF 里的类；本类 EXPR 名还用它 |
| WARNO 的 `AirplaneConstantes.ndf` | 续作同名数据文件（`AltitudeMax` 等引用，schema 不同） | 不同引擎版本，不可直接照搬 |

---

## 4. EXE 只读静态证据（本轮最重要的新发现）

> 本节全部来自 `WarGame3.exe` 的 `capstone` 反汇编 + 只读字节检查；**没有运行游戏、没有改 EXE/NDF**。地址为 VA（imagebase 0x400000）。

### 4.1 类、工厂、vtable

| 项 | 证据 |
|---|---|
| RTTI 类型名 | `.?AVTAirplaneConstantesModernWarfareDescriptor@IA@Eugen@@` @ `0x1EE2024`（`re_rtti.txt:8330`） |
| 类名字符串 | `0x19BE238`（文件 0x15BD638）；`.text` 里唯一的 imm32 引用在 `0xC2B994` |
| 类注册 | `0xC2B930`：分配 0xAC 字节 class info（`0x54F140`）→ 存 `[0x204CDFC]`；参数 `push 0; push 0x20; push 0x19BE238; push 0xC31610`（大小 0x20、工厂 0xC31610） |
| 工厂 | `0xC31610`：`0x556F90(0x20)` 分配；`mov [esi], 0x19BE210`（vtable）；清零 `[esi+0x0C..0x18]` 与 `byte [esi+0x1C]` → **0x20 字节 POD** |
| 属性绑定 | `0xC32ED0`（class info `[0x204CDFC]`）：Float binder `0x544860` 依次登记 `EvacuationAngle`→+0x0C、`EvacuationAltitude`→+0x10、`TargetLostTimeInSeconds`→+0x14、`TempsEntreDeuxDecollagesEnSecondes`→+0x18；Bool binder `0x545460` 登记 `EvacWinchesterToutesLesArmesPrincipales`→+0x1C |
| vtable | `0x19BE210`（10 个有效槽）；**slot 7 = `0xC2C330`** = apply（见 §4.2） |
| 字段名出现次数 | 每个字段名在 EXE 里各 **1 次**（就在 `0x19BE264…0x19BE2C4` 这组属性名字符串里）；类名 2 次（这组字符串 + RTTI） |

### 4.2 apply：5 个字段 → 5 个全局

`0xC2C330`（vtable slot 7；`ret 4` 带一个参数，先调 `0x55D190` 的基类逻辑）按顺序：

| 源偏移 | 目标全局 | 操作 | 值（原版） |
|---|---|---|---:|
| `[esi+0x0C]` | `0x1DB6B70` (float) | `movss` 原样 | 0.4363323（25°） |
| `[esi+0x10]` | `0x1DB6B74` (float) | `movss` 原样 | 910000.0 |
| `[esi+0x14]` | `0x204CDF4` (float) | `movss` 原样 | -1.0 |
| `[esi+0x18]` | `0x204CDF8` (**int**) | `× [0x194BEA0]=5.0` → `call 0x1816246`（floor/取整）→ `call 0x1813DC0`（float→int） | **3**（0.6 s→3 tick） |
| `[esi+0x1C]` | `0x1DB6B78` (**byte**) | 读 1 字节 | 1（True） |

`.data` 的 apply 前种子：`0x1DB6B70`=0.7853982（45°）、`0x1DB6B74`=130000.0、`0x1DB6B78`=1；写入后变成 NDF 的 25° / 910000 / True。

### 4.3 消费点（按全局地址反查出来的全部引用）

用 4 字节地址在全 `.text` 搜 imm32，再逐个用 capstone 确认：

| 全局 | 读它的函数 | 函数做什么（读到的指令） |
|---|---|---|
| `0x1DB6B70` EvacuationAngle | `0xD2D6B0`（唯一读点 `0xD2D786`） | **撤离航点/参数构建**；`0xD2D6B0` 被 `0xBE906D` 的固定翼状态机在 `0xBE907F` 调用。它取一批候选点、把 `0x1DB6B70` 作为 **angle 实参**传给 `0xD82350`（写入新 waypoint 结构 +0x10） |
| `0x1DB6B74` EvacuationAltitude | `0xD2D6B0`（`0xD2D740`/`0xD2D786`）+ `0xD317C0`（`0xD31870`） | `0xD2D6B0`：把 **EvacuationAltitude 直接加到所选点的 z 上**（`0xD2D872`：`[点.z] + [0x1DB6B74]`），随后把 (x,y,z+值) 与 angle 送进 `0xD82350`；`0xD317C0`：`EvacuationAltitude − [候选+0x38] − 100.0 > 0` 的候选判定（100.0 @0x1940808） |
| `0x204CDF4` TargetLostTimeInSeconds | `0xD177B0`（`0xD1786D` / `0xD17893`） | **失目标超时判定**；调用者 `0xD19AEF`、`0xD285EE`（目标/攻击处理循环）。仅在条目 `+0xE4` 的 id == 传入目标 id 时进入；`<0` → return 1；否则 `elapsed ≥ floor(v×5)` → return 0（超时），否则写 `*out=1` 并 return 1 |
| `0x204CDF8` int(gap×5) | `0xCC4260`（唯一读点，`0xCC4263`） | 7 条指令的小函数：`eax=[ecx+0x10]+[0x204CDF8]; if (参数 > eax) eax=参数; [ecx+0x10]=eax; ret 4` → **下一次最早 = 上次 + 间隔，且不早于请求值**（排队/排程式） |
| `0x1DB6B78` Winchester bool | `0xBECD90`（`0xBED003`） | **弹尽/撤离状态判定**：调用者 `0xBE7F8F`、`0xBE906D`；返回码 0/1/2/4/5。循环弹药池（见 §4.4），满足时 **return 2** |

辅助常量：`[0x194BEA0]=5.0`（秒→tick）、`[0x194B460]=0.0`（TargetLost 的符号比较）、`[0x1940808]=100.0`（高度阈值扣减）。调用约定为 MSVC 32-bit thiscall（`ecx`=this）。

### 4.4 Winchester 判定（0xBECD90）静态读法

```
HasMainSalvo = byte [wm+0x118]               ; 0xDB0929 的属性绑定证实：HasMainSalvo → +0x118
每池 main 标记数组 = dword [wm+0x110]        ; 对应 SalvoIsMainSalvo 列表（属性绑定 +0x108 → 0xB9ACB0）
bl = 1;  bh = HasMainSalvo;  anyMainEmpty = 0
for i in 0..池数:
    if not 0xDAD520(wm,i): continue           ; 池有效吗（值 != -1 的判定）
    ammo = 0xDA7400(wm,i)                     ; 池弹药合计（条目 +0/+4/+8 三个 int 相加）
    isMain = byte [array + i]
    if isMain:
        if ammo != 0: bh = 0                  ; 还有主池没空 → 主池全空=false
        if ammo == 0: anyMainEmpty = 1
    bl &= (ammo == 0)                         ; 全池空
if 0xB7C4C0(...) != 0:
    if HasMainSalvo == 0:                return 2 if bl
    elif 全局 bool == True:              return 2 if bh        ; 全部主池空
    else:                                return 2 if anyMainEmpty ; 任一主池空
```

即：**`EvacWinchesterToutesLesArmesPrincipales=True` → 有 `HasMainSalvo` 的飞机要「所有 main 池都空」才 Winchester 撤离；改 False → 变成「任一 main 池空」就触发；HasMainSalvo=0 的（如未写主池标记的机/舰）走「所有池都空」。** 该函数由两个调用者按返回码当作状态使用；`return 2` 的「字面」是否就是 UI 里的 Winchester，静态没有字符串/日志能钉死（见未决问题）。

### 4.5 负结果 / 边界

- **没有** `TSingleton<TAirplaneConstantesModernWarfareDescriptor>` RTTI（而 `TModernWarfareArrivalFormationConstantes`、`TWorldConstantes` 等有）→ 它不被当作模板单例包装来取；如何取得 #1 的指针未追到（EXPR 名解析 / top-level 枚举二者之一，见 ACMW-T7）。
- 类名在 EXE 仅 2 次：属性名簇（0x19BE238）与 RTTI（0x1EE2024）；没有 `TPropertyTraits<TAirplaneConstantes…>` 专属项。
- `0x1DB6B70` / `0x1DB6B74` / `0x204CDF4` / `0x204CDF8` / `0x1DB6B78` 的引用全部列在上表（分别 2 / 3 / 3 / 2 / 2 处含写点），没有别的读点。
- `0xCC4260` 没有直接 `call` 引用（很可能是内联/虚方法），`0xD2D6B0` 有唯一调用者 `0xBE906D`；`0xD177B0` 两处直调；`0xBECD90` 两处直调。
- 所有「消费」是**引用全局 + 分支结构**层面的证据：能证明字段被读取并进入逻辑，但不能代替实机确认（尤其 0xBECD90 的 return 2 字面、angle 的几何含义、altitude 的单位）。

---

## 5. 逐字段详解

> 共通：prop_id / 类型 / native 偏移 / 全局地址见 §2.1、§4.2。以下「静态」均来自 §4。

### 5.1 `EvacuationAngle` — 撤离角度（25°，弧度）

- **是什么**：撤离相关的一个角度。静态：apply→`0x1DB6B70`；`0xD2D6B0` 读它作为 angle 实参给「建航点 / 建运动参数」的 `0xD82350`（落进新结构 +0x10）；函数由固定翼状态机 `0xBE906D` 调。**是转向角、爬升角还是航点朝向**：静态只看得出「一个角度实参」，未定。
- **典型值**：唯一 25.0000001°（0.4363323152 rad）。apply 前 `.data` 种子 = 45°（0.7853982 rad）。**写弧度**。
- **怎么改**：`deg×π/180`。10°→0.1745329、25°→0.4363323、30°→0.5235988、45°→0.7853982、90°→1.5707963。全局生效，不能单机。
- **证据**：§4.1/§4.2/§4.3；命名 + 弧度换算刚好等于 25°（非巧合）。
- **未知**：几何含义（ACMW-T1）；是否有范围 clamp（静态无）。

### 5.2 `EvacuationAltitude` — 撤离高度（910000）

- **是什么**：native 三维坐标高度量纲的「撤离高度 / 抬高量」。静态：`0xD2D6B0` 直接把值加到所选撤离点的 **z** 上（`0xD2D872`），并把新点送给 `0xD82350`；`0xD317C0` 用 `EvacuationAltitude − [候选+0x38] − 100.0 > 0` 做候选判定。可能是「撤离航点要爬到的目标高度」或「相对点的抬高量」，未定。
- **典型值**：910000.0；`.data` 种子 130000.0；与 `FlyingAltitude` 26000–52000 差 17.5 倍。**不要套 ÷52 / ÷74.2857**。
- **怎么改**：按倍数小步对照（455000 / 1820000），或保持原值。全机生效。ACMW-T2。
- **证据**：§4.3 的两个读点（0xD2D740、0xD31870）与 0xD2D872 的加法。
- **未知**：单位/基准/目标高度 vs 抬高量/为什么这么大。

### 5.3 `TargetLostTimeInSeconds` — 失目标超时（-1 = 关闭）

- **是什么**：目标/攻击处理里的超时秒数。静态：`0xD177B0`（调用者 `0xD19AEF`、`0xD285EE`）只在条目的 `+0xE4` id == 传入目标 id 时进入：`<0` → 直接 return 1；否则先调 `0xD3C880`，再把 `当前 tick − 起始 tick` 与 `floor(值×5)` 比较：超过 → return 0，否则写 `*out=1` 并 return 1。**-1 的合理语义 = 不设超时**。
- **典型值**：-1.0（唯一）。2.0 → 10 tick；10.0 → 50 tick。
- **怎么改**：正秒数即启用；**0 不是关闭**（elapsed≥0 永远真 → 立刻失效）；-1 才是关闭。ACMW-T3。
- **证据**：§4.3；0.0 @0x194B460、5.0 @0x194BEA0 的比较/乘法序列。
- **未知**：目标丢失的准确触发事件、起始 tick 是哪件事、是否被 0xD3C880 的其它条件覆盖。

### 5.4 `TempsEntreDeuxDecollagesEnSecondes` — 两次起飞间隔（0.6 s）

- **是什么**：两次起飞之间的间隔（秒）。静态：apply 做 `×5.0 → floor → int`，写 `0x204CDF8`（=3 tick）；`0xCC4260` 用 `[ecx+0x10] = max([ecx+0x10]+gap, 参数)` 做排程更新。最合理读法：**起飞（takeoff）排程的最小间隔**（全机共享）。
- **典型值**：0.6 s（Float32 = 0.60000002384；3 tick）。
- **怎么改**：秒；整 tick 用 0.2 的倍数。0.6→2.0 / 0.0 对照 ACMW-T4。0.1 秒会 floor 成 0。
- **证据**：§4.2、§4.3；0x194BEA0=5.0；`0xCC4260` 只有 7 条指令。
- **未知**：`this` 是哪个类/哪条排队（地图外飞入 / 机场再起飞 / AI 编队）；是否还有其它 clamp。

### 5.5 `EvacWinchesterToutesLesArmesPrincipales` — 「所有主武器打空才 Winchester 撤离」开关

- **是什么**：全局 Bool 开关。静态：apply→`0x1DB6B78`；`0xBECD90` 弹尽/撤离状态判定读它，与 `HasMainSalvo`(+0x118) 和每池 main 标记（[wm+0x110]，对应 `SalvoIsMainSalvo`）共同决定「弹尽」（§4.4）。
- **读法**：True（原版）+ HasMainSalvo → **所有 main 池都空**才 return 2；False → **任一 main 池空**就 return 2；HasMainSalvo=0 → **所有池都空**。与 WARNO 数据字典「SalvoIsMainSalvo 说明哪个弹药池空会让飞机 evac winchester」一致。
- **典型值**：True。
- **怎么改**：True→False 做 ACMW-T5；要配合 WeaponManager 的 `HasMainSalvo`/`SalvoIsMainSalvo` 看（A-10 #20557 的 WM #45197）。Bool 只写 True/False。
- **证据**：§4.4（0xBECD90 的指令级数据流）；0xDB0929 的字段绑定确认 HasMainSalvo 在 +0x118。
- **未知**：return 2 的字面含义；无 main 标记却 HasMainSalvo=True 的边界（bh 初值=HasMainSalvo，可能立刻满足）；43 艘舰写这些字段的影响。

---

## 6. 怎么用 / 怎么改

1. **读**：`python core\ndf_explore.py class-objs TAirplaneConstantesModernWarfareDescriptor` → `#1`；或表编辑器直接打开 object id **1**。没有名字可搜（无 ClassNameForDebug）。
2. **不要克隆**：没有 NDF 入边可重指；clone 没有 EXPR 名、不会自动被用。要改就**备份 `data\ndf\everything.ndfbin` 后在隔离副本改 #1**（全局生效）。
3. **一次只改一个字段**：
   - `EvacuationAngle`：弧度；25°=0.4363323，先试 30°/45°。
   - `EvacuationAltitude`：native 高度原值；先试 455000 / 1820000。
   - `TargetLostTimeInSeconds`：-1 关；试 2.0 / 10.0。
   - `TempsEntreDeuxDecollagesEnSecondes`：秒；试 0.6→2.0 / 0.0。
   - `EvacWinchesterToutesLesArmesPrincipales`：True→False。
4. **改后**：读回确认类型（Float32/Bool、不要写成整数串）；重载 NDF 或重启游戏（apply 的时点未定）；用 ACMW-T1…T5 对照原版。任何异常立刻回滚。
5. **只想改一架飞机**：不要通过 #1；改该机的 `TAirplanePhysicsConfiguration` / `TMouvementHandlerAirplaneDescriptor` / `TWeaponManagerModuleDescriptor`（HasMainSalvo/SalvoIsMainSalvo），或整机克隆（见对应深档）。
6. **验证清单**：类/实例 = 1、5/5 属性、无入/出边；改后 5 个属性值一致 + 类型合法；TOPO/EXPR 未破坏；EXE 消费点（可选对照）不改动。

---

## 7. 坑

1. **不是模块**：无 ControllerName、无 ObjectReference；挂不进任何 `Modules` 表；不要在 `/unit` 的场景里找它。
2. **0 入边 ≠ 死数据**：它 top=True + EXPR 名 + EXE RTTI/工厂/vtable/apply/4 个消费点都有；入口是全局注册（EXPR 还是 top 枚举未定）。别按「对象图不可达」判无用。
3. **无名字**：`find` 搜不到；只能 `#1` 或 class 枚举（`n.classes[1]`、`class_id=1`）。
4. **改 = 全库**：279 架固定翼 + 所有读全局的状态机；没有 per-unit 覆盖。单机请改有关本机对象。
5. **克隆无用（预期）**：没有入边可重指；clone 无 EXPR 名。EXPR 重定向需写 EXPR 树（当前 core 无 helper），见 ACMW-T7。
6. **单位陷阱**：Angle 是弧度不是度；Altitude 是 native 高度原值，不要 ÷52 / ÷74.2857，也不是 FlyingAltitude 量级；两个时间字段都是秒（×5 转 tick，5 tick/s）。
7. **-1 才是关闭**：TargetLostTimeInSeconds 的 -1 是特殊分支（直接 return 1），不是非法值；**0 会立刻超时**。
8. **Winchester 开关的含义别按字面直觉**：按静态读法，True=所有 main 池空（晚），False=任一 main 池空（早）。逐池由 WeaponManager 的 HasMainSalvo/SalvoIsMainSalvo 决定。
9. **别混淆**：`TAirplaneModuleDescriptor.EvacuationTime=8.0`（公司级、279 份共享）/ `TAirplanePhysicsConfiguration` / `TMouvementHandlerAirplaneDescriptor` / `TPositionModuleDescriptor.LowAltitudeFlyingAltitude` / `TCriticalEffect_EvacuateAirplane` / WARNO 的 AirplaneConstantes.ndf 都不是本类。
10. **现代战争 / Wargame 只是历史命名**：class 名有 ModernWarfare、EXPR 名有 Wargame；没有模式开关含义。
11. **EXE 静态只是证据不是验收**：尤其 return 2 字面、angle 几何角色、altitude 单位仍是推断。不要当官方文档。
12. **严格 schema**：属性注册由 0xC32ED0 逐条绑定；不要凭空加未声明属性。
13. **重载/生效时点未知**：apply 的调用时点与次数未证；改完要重启/重载。`everything.ndfbin` 写坏会全局起不来——先备份、用现有写工具读回。
14. **全 VFS 只有这一份**：不要只改某个地图/场景的 ndfbin（没有第二份）；也不要在别的 `.ndfbin` 找副本。

---

## 8. 实验规格（全部 not_run）

| id | 做什么（只动隔离副本、先备份） | 判读 |
|---|---|---|
| **ACMW-T1** `evac-angle-25-vs-45` | #1.EvacuationAngle 25°→45°(0.7853982)（A）与 5°(0.0872665)（B），C 原版。A-10 #20557 平地图低空 EVAC（或 Winchester 自动撤），量转向方向/半径、爬升角、离场位置与耗时 | 轨迹随角度单调变 → 字段参与撤离航迹；不变 → 未走该路径。可顺带判「转向角 vs 爬升角」 |
| **ACMW-T2** `evac-altitude-910000` | EvacuationAltitude 910000→455000（A）/1820000（B）；A-10 与 Tornado 各做一次 EVAC，量爬升高度、离场时刻 | 更低/更早 vs 更高/更晚 → 是撤离高度/抬高量；不变 → 非玩家常走路径 |
| **ACMW-T3** `targetlosttime--1-to-2` | TargetLostTimeInSeconds -1→2.0（A）/0.0（B）；攻击机攻击可被击毁目标，目标中途消失，记后续行为与延迟；再做 2.0→10.0 | 2.0 约 10 tick（2 s）后放弃、0.0 立即 → 秒×5 tick、-1=关闭；无差异 → 不消费该分支或触发不同 |
| **ACMW-T4** `takeoff-gap-0.6-to-2` | TempsEntreDeuxDecollagesEnSecondes 0.6→2.0（A）/0.0（B）；多架整备固定翼连续起飞/回场再出击，量相邻起飞间隔 | 间隔随值变 → 是起飞排程最小间隔；不变 → 另一个场景 |
| **ACMW-T5** `evac-winchester-false` | EvacWinchester… True→False（A）；A-10：只打空所有主池 / 一个主池 / 全部池，看自动撤离；加 C：克隆 WM 并 HasMainSalvo=False 做对照 | True 全部主池空才撤、False 任一主池空、无 HasMainSalvo 全池空 → 开关证实；否则不消费 |
| **ACMW-T6** `global-scope-cross-aircraft` | #1.EvacuationAngle=45° 后用 A-10、Tornado、第三型各 EVAC 一次 | 同步变 → 全局；只有某型变 → 有 per-unit 覆盖（推翻全局） |
| **ACMW-T7** `expr-registry-clone`（需 EXPR 写工具） | clone #1 成新 id 并只入 TOPO；再把 EXPR `$/GFX/Everything/AirplaneConstantesWargame` 的 oid 改指 clone、clone.angle=45° | 仅 clone 无效果 → 非「按类取全部 top」；改 EXPR 生效 → EXPR 名是入口；失败/崩溃 → 另有绑定 |

---

## 9. 未决问题

1. `EvacuationAngle` 的几何角色：转向角 / 爬升角 / 航点朝向？（0xD82350 收到 angle 后写入 +0x10，其消费未追完）→ ACMW-T1。
2. `EvacuationAltitude` 的单位与参照：原生 z 加值；910000 是多少米？绝对高度还是抬升量？为何 17.5× FlyingAltitude？→ ACMW-T2。
3. 「Evacuation」指哪段：EVAC 命令掉头/爬升、离场消失阈值、还是自动 Winchester 的航路？`0xBECD90` 返回码 0/1/2/4/5 与 `0xD2D6B0` 设的状态 4/2 字面未证。
4. `TargetLostTimeInSeconds` 的目标丢失事件定义与「起始 tick」是哪件事；`-1`（<0）真的永远有效？0.0 是否等于立即失效？ACMW-T3。
5. `TempsEntreDeuxDecollagesEnSecondes` 的 `this` 属哪个类/哪张表（0xCC4260 无直接 call，像内联/虚方法）；管的是地图外飞入、机场再起飞还是 AI 编队？ACMW-T4。
6. `EvacWinchester…` False 时「任一 main 池空」的读法；HasMainSalvo=True 但 SalvoIsMainSalvo 全 False 的边界（bh 初值=1 → 可能立即满足）；return 2 是否真的是 Winchester。
7. 43 艘舰艇的 HasMainSalvo/SalvoIsMainSalvo 与 18 海军单位/6 机没有标记——在本全局开关下会怎样？
8. 引擎如何拿到 #1：EXPR 名解析、top-level 枚举还是别的？RTTI 无 TSingleton；ACMW-T7 才能区分。
9. 为什么 EXPR 名仍是 `AirplaneConstantesWargame`、class 名是 ModernWarfareDescriptor？ALB 截图只见 EvacuationAngle/EvacuationAltitude，其余 3 字段是否 WGRD 新增？没有 ALB 完整数据。
10. apply 前 `.data` 种子 45° / 130000 / true：历史缺省还是其它用途？apply 的调用时点和次数（启动一次？每局？）？
11. 有没有未被我们反汇编到的读点（例如以基址+偏移读取全局的间接访问）？目前是全 `.text` imm32 反查 + 逐个确认。
12. `0xD317C0` 的候选对象 `+0x38` 是什么量（高度？距离？）？它的真正语义（准入判定？）未追。
13. `TempsEntreDeuxDecollagesEnSecondes` 的 floor 取整有无最小 1 tick 夹取（静态未见 clamp）。
14. `TAirplaneModuleDescriptor.EvacuationTime=8.0`、本类 EvacuationAngle/Altitude、`TCriticalEffect_EvacuateAirplane` 是同一状态机的哪几段？整体状态机（0xBE906D 附近）未读懂。

---

## 10. 来源与查过什么

**仓库内文档 / 数据**
- [DEEP_PLAN.md](../DEEP_PLAN.md) §2；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L491；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.2–1.4 / §5；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md)。
- [schema_reference.json](../../../data/reports/schema_reference.json)（objects=1；5 props）；[class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json)（类型）；[component_audit.json](../../../archive/shelved/bigmek_data/schema/component_audit.json) L7704–7825（旧 label）；[zh_labels.json](../../../archive/shelved/projects/editor/zh_labels.json)。
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L8330（类）；同文件查 TSingleton；[re_hits.txt](../../../archive/shelved/reverse_engineering/re_hits.txt)（无命中）。
- 邻档：[TAirplaneModuleDescriptor.md](TAirplaneModuleDescriptor.md)（EvacuationTime=8.0、TravelDuration）、[TAirplanePhysicsConfiguration.md](TAirplanePhysicsConfiguration.md)、[TMouvementHandlerAirplaneDescriptor.md](TMouvementHandlerAirplaneDescriptor.md)、[TWeaponManagerModuleDescriptor.md](TWeaponManagerModuleDescriptor.md) L178 / L321、[TCriticalEffect_EvacuateAirplane.md](TCriticalEffect_EvacuateAirplane.md)。
- `docs/modules/04-move-sense.md` §TAirplanePhysicsConfiguration；`docs/modules/00-overview.md`（共享=常态）；`archive/research/WGRD-Mod-Toolkit-src/.../parameters/units.md` L91（floor(value×5) game ticks）；`movement-sensors.md` / `values-and-ownership.md`（查过：无本类字段）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L231（CanAirplane*）；WSD 文本无 #1 引用。
- 数据：`data/ndf/everything.ndfbin`（计数全部本轮重算）；`data/reports/vfs_index.json` + 12,093 个 `.ndfbin` 全扫。

**EXE（只读）**
- `WarGame3.exe` Build 131544：RTTI 0x1EE2024；类名 0x19BE238；工厂 0xC31610；vtable 0x19BE210；apply 0xC2C330；消费 0xD2D6B0 / 0xD317C0 / 0xD177B0 / 0xCC4260 / 0xBECD90；字段绑定 0xC32ED0；HasMainSalvo 绑定 0xDB0929。全部见 §4。

**社区 / 网络（外部，未信任；只取字段语义线索）**
- [WARNO Data Dictionary — dreamfarer/WARNO-DATA](https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary)（镜像 [github-wiki-see](https://github-wiki-see.page/m/dreamfarer/WARNO-DATA/wiki/Data-Dictionary)）：`SalvoIsMainSalvo`「哪个 pool 空会让飞机 evac winchester」；`EvacuationTime`/`TravelDuration`；`AltitudeMax`→`AirplaneConstantes.ndf`（续作不同 schema）。
- [战争游戏空地一体战 mod 修改工具截图文字（cr173）](https://www.cr173.com/soft/83311.html)：ALB 的 `TAirplaneConstantesWargame` / `EvacuationAngle=0.4363323` / `EvacuationAltitude=910000`（同值，说明沿用）。
- [WGRD v61 更新公告（2014-04-09，Steam）](https://steamcommunity.com/games/251060/announcements/detail/1495501080092032900)：加入关闭自动「Winchester」撤离的 Gameplay 选项（planes will ONLY evacuate when ordered）。
- [Steam 指南（俄文）](https://steamcommunity.com/sharedfiles/filedetails?id=589975255)：弹尽自动 evac winchester、撤离时飞机朝自己的 air corridor 转向并开始爬升。
- [WGRD 新機能まとめ（wikiwiki）](https://wikiwiki.jp/wargame-rd/WG%EF%BC%9ARD%E6%96%B0%E6%A9%9F%E8%83%BD%E3%81%BE%E3%81%A8%E3%82%81)、[Wargame Wiki — Time Over Target](https://wargame.fandom.com/wiki/Time_Over_Target)（区分 TOT / EvacuationTime，不是本类字段）。
- 搜索关键词：`TAirplaneConstantesModernWarfareDescriptor`、`AirplaneConstantes`、`AirplaneConstantesWargame`、`EvacWinchesterToutesLesArmesPrincipales`、`EvacuationAngle`、`EvacuationAltitude`、`TargetLostTimeInSeconds`、`TempsEntreDeuxDecollagesEnSecondes`、WARNO `AirplaneConstantes.ndf`、WGRD evac winchester。**没有**找到 WGRD 5 字段的公开字段文档；社区只有玩法级（Winchester/撤离/爬升）与 ALB 截图旁证；grep.app API 被 429 拦。

---

> **一句话结论**：这是一个「靠 EXPR 名 + top-level 注册、0 条引用的全局飞机常量单例」，字段语义在 EXE 里能对到 5 个全局与 4 个消费函数；改它就是改全库 279 架固定翼的撤离/接敌/起飞节奏。所有游戏内效果尚待 `ACMW-T1..T7` 实测。
