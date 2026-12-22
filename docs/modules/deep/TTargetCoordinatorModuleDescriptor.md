# TTargetCoordinatorModuleDescriptor · 目标协调模块表（Modules['TargetCoordinatorModule'] 槽）

> 状态 **needs_test** · 置信度 **推测**（结构 / 计数 / 字段 / 引用 / EXE 形状为确定；行为语义待 TC1–TC5）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a031…9dc2c8`）全库只读重算，2026-12-21。
> 旧档：`docs/modules/05-identity-logic.md:134–148`、`docs/modules/00-overview.md:28,98`、`docs/modules/NEEDS_USER.md:105–106`。
> 配套 JSON：`data/modules/deep/TTargetCoordinatorModuleDescriptor.json`（全部证据、来源与实验规格）。

## 一句话

单位 `Modules['TargetCoordinatorModule']` 的最终模块描述符：全库 **1 个对象 `#34412`**，唯一字段 `ControllerName='TargetCoordinatorController'`；经共享 selector **`#20861`** 被 **2,204 个可玩单位 + 23 个 FOB 建筑 = 2,227 处**引用。没有数值可调，但它**不是空壳**：EXE 里的运行期类 `TTargetCoordinatorModule` 是 0x28 B 的有状态对象（两组可序列化容器）；具体玩法语义尚未实测。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 | `TTargetCoordinatorModuleDescriptor`（NDF class_id 98） |
| 实例 | **1** 个：`#34412`（无 `ClassNameForDebug`、无 `_ShortDatabaseName`、无 `InitStage`） |
| 声明属性 | **1** 个：`ControllerName`（TableString，1/1 = `"TargetCoordinatorController"`，NDF strings[10421]，属性 pid 585） |
| 直接入边 | **1** 条：`TModuleSelector #20861.Default` |
| 间接入边 | `#20861` 被 **2,227** 处引用（2,204 单位 + 23 FOB）；没有其它直接/间接引用 |
| 出边 | 0（叶子描述符，只有字符串） |
| selector | `#20861`：`Selection=[#34410]`（共享 filter）、`Default→#34412`、无 `InitStage`、无 `_ShortDatabaseName` |
| filter | `#34410 → Condition #47305 = OR(ParamId11=1, ParamId11=2)`；无 `Descriptor`；共 3,741 个 selector 在用 |
| T-34 | `#19914` → `Modules[3]{TargetCoordinatorModule}` → `#20861` → `#34412` |
| 全库唯一性 | 375 个类名中只有它含 `Coord`；1,996 个属性名里没有含 `Coord` 的 |
| 同形近邻 | `TInflammableModuleDescriptor #34415`（也是 1 实例 1 字段、同 `#34410` filter）；但本类不是 Inflammable |

## 2. 对象与全部字段

```text
TTargetCoordinatorModuleDescriptor #34412
  ControllerName : TableString = "TargetCoordinatorController"   ; strings[10421]
```

- `schema_reference.json:9658–9675`：`objects = 1`，`props` 仅 `ControllerName`（used 1 / total 1，fill 1.0，sample `"10421"` 是字符串索引）。
- 没有数值、布尔、对象引用；没有 `_ShortDatabaseName`、`ClassNameForDebug`、`InitStage`。全库 1,996 个属性名里没有任何含 `Coord` 的。
- 全库只有 **2 个对象**用 strings[10421]：`TModuleSelector #20861.ControllerName` 和本对象 `#34412.ControllerName`（都恰为 `"TargetCoordinatorController"`）。槽位键则是另一个字符串 `TargetCoordinatorModule`（strings[5933]）。
- 声明属性之外，`Modules` 里的 key 与本类 ControllerName 的差异要记住：**槽 key `TargetCoordinatorModule` ↔ ControllerName `TargetCoordinatorController`**（多了 `Controller`）。

### 2.1 配对的 selector 与 filter（全库唯一一条链）

```text
TModuleSelector #20861
  ControllerName : "TargetCoordinatorController"
  Selection      : [ TModuleSelectorFilter #34410 ]
  Default        : -> TTargetCoordinatorModuleDescriptor #34412
  （无 InitStage；无 _ShortDatabaseName）

#20861.Selection[0] = TModuleSelectorFilter #34410
  Condition -> #47305 TModuleSelectorCondition_OR
      A: #47302 ParamEquals_Integer(ParamId=11, ParamValue=1)
      B: #47303 ParamEquals_Integer(ParamId=11, ParamValue=2)
  （无 Descriptor）
```

- `#34410` 是被 **3,741 个 selector / 21 种 ControllerName** 共用的通用“两个上下文都通过”filter（其中 `TargetCoordinatorController` 只占 1 个）。不是本类专用。
- 因此两个 `ParamId11` 上下文都落回 `Default`，没有覆盖描述符。`ParamId 11=1/2` 到底谁是军械库/战场仍未钉死，见 `docs/modules/deep/TModuleSelector.md`。
- `#20861` 没有 `InitStage`（全库只有 IAStratController 的 78 个 selector 写 `InitStage=2`），也没有 `_ShortDatabaseName`。

## 3. 引用关系

### 3.1 入边（全库 ObjectReference 递归重算）

| 来源 | 路径 | 条数 |
|---|---|---:|
| `TUniteAuSolDescriptor`（可玩单位） | `Modules[3].TargetCoordinatorModule → #20861` | **2,204 / 2,204**（0 缺失，全部 0 基索引 3） |
| `TUniteDescriptor`（FOB 建筑） | `Modules[10].TargetCoordinatorModule → #20861` | **23** |
| `TModuleSelector #20861` | `Default → #34412` | **1**（`#34412` 唯一入边） |

- 23 个 FOB = `Building_FOB_ANZ #20835`、`Building_FOB_CAN #20836`、`Building_FOB_CHINE #20837`、`Building_FOB_CZ #20838`、`Building_FOB_DK #20839`、`Building_FOB_FIN #20840`、`Building_FOB_FR #20841`、`Building_FOB_HOL #20842`、`Building_FOB_ISR #20843`、`Building_FOB_ITA #20844`、`Building_FOB_JAP #20845`、`Building_FOB_NK #20846`、`Building_FOB_NOR #20847`、`Building_FOB_OTAN #20848`、`Building_FOB_POL #20849`、`Building_FOB_RDA #20850`、`Building_FOB_RFA #20851`、`Building_FOB_ROK #20852`、`Building_FOB_SA #20853`、`Building_FOB_SWE #20854`、`Building_FOB_UK #20855`、`Building_FOB_Varsovie #20856`、`Building_FOB_YUG #20857`。
- 合计 selector 入边 **2,227 = 2,204 + 23**。没有任何对象直挂 `TTargetCoordinatorModuleDescriptor`，没有第二个 selector；`#20861` 与 `#34412` 没有别的引用。
- 2,204 个 owner 覆盖全部 `TUniteAuSolDescriptor` 的 `UnitMovingType` 分布 `{1:372, 2:49, 3:293, 5:516, 6:541, 7:143, 8:258, 9:32}`（合计 2,204），即不分步兵 / 车辆 / 直升机 / 飞机 / 舰艇。

### 3.2 T-34 的哪一槽

`Unit_T34_85M #19914` 的 `Modules` 有 25 项（20 selector + 5 直挂），**第 4 项（0 基索引 3）** 是 `TargetCoordinatorModule`：

```text
Unit_T34_85M #19914
  └ Modules[3]{TargetCoordinatorModule} → TModuleSelector #20861 → Default → TTargetCoordinatorModuleDescriptor #34412
        ↑ Selection=[#34410] → #47305 OR(11=1, 11=2)
```

5 个 T-34 变体全都同链（索引 3 → `#20861`）：`Unit_T34B #19913`、`Unit_T34_85M #19914`、`Unit_T34_85M1 #19915`、`Unit_T_34_NK #19992`、`Unit_T_34_URSS #19993`。

### 3.3 谁没有 / 边界

- **2,204 个 `TUniteAuSolDescriptor` 全部有**，没有任何可玩单位缺槽，也没有单位重复挂。
- 2,641 个 `TUniteDescriptor` 中只有上述 23 个 FOB 有（在 `Modules[10]`）。其它 2,618 个没有：2,227 个公司（`Company_*`）、360 个 Missile、14 个 Smoke、8 个 Fire，以及 9 个其它测试 / 幽灵 / 胜利点 / fake-target 对象。
- 因此本类的引用集合与公司级 `TTargetManagerModuleDescriptor` 的 2,204 家公司 **完全不相交**。不要看数量接近就以为同类同覆盖（见 §4）。
- **FOB 没有 `WeaponManager` 槽**（23 个 FOB 的 23 条模块表里没有武器），却 100% 有 `TargetCoordinatorModule`。所以它不能被解释成“只给武器用的模块”。

### 3.4 槽位索引

- `TUniteAuSolDescriptor`: 全部 2,204 个都在 `Modules[3]`（第 4 项，`CriticModule` 之后、`Position` 之前）。
- `TUniteDescriptor` 的 23 个 FOB：全部在 `Modules[10]`（第 11 项，`Damage` 之后、`Visibility` 之前；FOB 共 23 条模块）。
- 未见第二种槽序，也未见重复槽。是否“顺序有语义”未测，但抄模板时别错位。

## 4. 与 TargetManager 的对照（最关键的同名陷阱）

| 项 | **TTargetCoordinatorModuleDescriptor（本类）** | **TTargetManagerModuleDescriptor** |
|---|---|---|
| 对象 | `#34412`（1 个） | `#81172`（1 个） |
| ControllerName | `TargetCoordinatorController`（strings[10421]） | `TargetManagerController`（strings[19795]） |
| selector | `#20861` | `#58981` |
| filter / 门槛 | `#34410` → `OR(P11=1, P11=2)`；两个上下文都生效 | `#81171` → `P11=2` **only**（`#47303`） |
| 宿主 / 槽 key | `TUniteAuSolDescriptor` 的 `Modules['TargetCoordinatorModule']`（2,204，索引 3）+ 23 FOB（索引 10） | `TUniteDescriptor` 公司对象的 `Modules['TargetManager']`（2,204，索引 2 有 1,917 / 索引 3 有 287） |
| 谁没有 | 公司、导弹、火/烟、幽灵等都没有 | 单位、FOB、导弹等没有；**23 个 FOB 公司**（`Company_FOB_ANZ #58912` … `Company_FOB_YUG #58978`）没有 |
| 运行期类 / 大小 | `TTargetCoordinatorModule`，`0x28 B`（21 槽 vtable @VA `0x19cca20`） | `TTargetManagerModule`，`0x74 B`（21 槽 vtable @VA `0x19ccbd8`） |
| 描述符 vtable[10]（构造） | `0xd7c680` | `0xd7c730` |

- 全库 2,227 个 `Company_*` 中，恰好 2,204 个有 `TargetManager`；缺的 23 个正是 `Company_FOB_*`。所以“2,204”这个数在两个类里都出现，但对象集合完全不同。
- **旧公司档需校正的一处**：`docs/modules/deep/TCompanyUnitModuleDescriptor.json` / `.md` 有一句把 `TargetManager` 写成挂在“全部非 FOB 的 `TUniteAuSol` 单位 / `TUniteAuSol` 单位再加 TargetManager”。本次全库 ObjectReference 重算显示 `#58981` 的 2,204 条入边全部来自 `TUniteDescriptor` 公司实例（`ClassNameForDebug` 以 `Company_` 开头），`TUniteAuSolDescriptor` **0 条**；这与该档正文的“2,204 家公司”计数一致，只是那几句单位/公司混写了。引用 TargetManager 时以 NDF 数据为准。
- 另一条无关线索：rd_mod 的 FPV 实测说 `TargetManager +0x10` 是状态数据，不是目标 UID（`archive/research/rd_mod-src/development/docs/FPV.md:42`）；不要拿公司 TargetManager 的内存当“目标字段”用。

## 5. EXE 侧证据（只读扫描，未运行游戏）

**文件**：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`（2026-12-21 只读）。本机 `Data\PC` 下 10 个 `WarGame3.exe` 全部含 5 处 `TargetCoordinator` 字符串和对应 RTTI 名，跨版本存在性一致。

> 地址约定：**VA = 文件偏移 + 0x400C00**（.text vaddr 0x1000 / raw 0x400；.rdata vaddr 0x1521000 / raw 0x1520400）。`archive/shelved/reverse_engineering/re_rtti.txt` 的地址与这条一致（如 `0x1efecb4`）。绝对地址只属于这个 EXE 构建，别的构建地址会漂移。

### 5.1 字符串

| 字符串 | VA（file offset） |
|---|---|
| `TargetCoordinatorControllerName` | `0x19a68f4`（`0x15a5cf4`） |
| `TargetCoordinatorModuleName` | `0x19ad67c`（`0x15aca7c`） |
| `TTargetCoordinatorModuleDescriptor` | `0x19ccac4`（`0x15cbec4`） |
| 对照 `TargetManagerControllerName` | `0x19a6914` |
| 对照 `TargetManagerModuleName` | `0x19ad664` |
| 对照 `TTargetManagerModuleDescriptor` | `0x19ccc2c` |

### 5.2 RTTI 与继承

- `re_rtti.txt:9095–9107`：`TTargetFinder`、`TTargetCoordinatorModule`（VA `0x1efecb4`）、`TTargetCoordinatorModuleDescriptor`（VA `0x1efee30`）、`TTargetAirplane`、`TTargetFinderComportementAuto`、`TTargetHelico`、`TTargetManagerModuleDescriptor`（`0x1efeecc`）、`TTargetManagerModule`（`0x1efef04`）。
- 解码 RTTI ClassHierarchy：
  - `TTargetCoordinatorModule` → **`TModuleInstance`**（`TTargetCoordinatorModule` 自己的 nbase=2）；
  - `TTargetCoordinatorModuleDescriptor` → **`TModuleDescriptor`** → `TBaseClass` → `TAbstractBaseClass` → …（与 `TInflammableModuleDescriptor` 完全同构）。

### 5.3 vtable、构造函数与“不是空壳”的证据

- `TTargetCoordinatorModule` 的 vtable 在 VA **`0x19cca20`**（file `0x15cbe20`；前面 file `0x15cbe1c` 的 COL 指针 = `0x1bced40`），**21 个槽**。
- `TTargetCoordinatorModuleDescriptor` 的 vtable 在 VA **`0x19cca78`**（file `0x15cbe78`；COL = `0x1bcefb8`），**19 个槽**。它的**第 10 槽 = `0xd7c680`**，正是 `TTargetCoordinatorModule` 的构造函数。对照 `TTargetManagerModuleDescriptor` 的 vtable（VA `0x19ccb88`）第 10 槽 = `0xd7c730` = 其运行期模块构造函数（分配 `0x74 B`）——这是同构模式，支持“描述符槽 10 创建运行期模块”。
- **模块构造函数 `0xd7c680`**：`0x529250` 分配 **0x28 B (40 B)**，调基类 `0xb05f60`，写 vptr=`0x19cca20`，然后清零 `[esi+0x10] / [esi+0x18] / [esi+0x1c] / [esi+0x20] / [esi+0x24]`；析构 `0xd78cc0` 释放对象（对照 `TInflammableModule` 只有 `0x14 B`，说明本类的状态明显更多）。
- **两组可序列化容器**（vtable 槽 2/3/5/7 与 4/6/8 的例程，`0xd84ce0 / 0xd84be0 / 0xd84e70 / 0xd84ef0 / 0xd84c60`）：
  1. **0x1c B / 元素** 的表：`0xd737c0`（写）/ `0xd74040`（读）按模块对象 `+0x18` 的数据指针、`+0x1c` 的计数遍历（调用时传 `&module+0x10`）；每条记录在归档里依次写 **3 个 float（+0,+4,+8，经 `0x98e0c0` 循环 3 次）**、**3 个 float（+0xc,+0x10,+0x14）**、**1 个 int（+0x18）**。读端先分配并清零 `0x1c × count`，再读 3+4 个 dword。合计 **6 个 float + 1 个 int**。
  2. **8 B / 元素** 的表：`0xc148a0` / `0xd72b00` 遍历，元素 `+4` 处读/写 int；`0xaceca0` 遍历释放。
  - vtable 槽 17/18（`0xd88250` / `0xd88230`）对第二容器调用 `0xd73cd0` / `0xaceca0`（疑似清空/释放）。
- **限制**：上述字段**没有任何名字/类型元数据**；把 6 个 float 认作“位置+速度”、把 int 认作 targetId 都是推测。我们只确定“运行期类存在、0x28 B、两个容器可归档/释放”。没有公开资料、没有反编译符号名给出方法语义。EXE 只证明结构，不能证明“删槽会怎样”。

## 6. 怎么用 / 怎么改

### 6.1 克隆单位

- `TargetCoordinatorModule` 这一项**原样保留**（→ 共享 `#20861` → `#34412`）。**不要为新建单位克隆 `#20861` / `#34412`**：全库 2,227 处在共用；克隆只是制造无收益的私有副本，改了还会与别人分流。
- 本类**没有可调数值/开关**。想调“目标”相关行为，去别的类找：`TWeaponManagerModuleDescriptor` → `TTurret*Descriptor` → `TMountedWeaponDescriptor` → `TAmmunition`；探测/观瞄：`TScannerConfigurationDescriptor` / `TModernWarfareScannerModuleDescriptor`；目标资格：`TFlagsModuleDescriptor.InitialFlagSet`、`TModernWarfareDamageModuleDescriptor.IsTargetableAsBoat`；当前订单/目标：`TStateEngineModuleDescriptor` 对应的订单参数（`TAttackOrderParameters`）。**别在 TTargetCoordinatorModuleDescriptor 里找 TargetSelection / 权重**：它没有这些字段。

### 6.2 从零拼装

- 在 `Modules`（键→值列表）里加一项，key 精确写 **`TargetCoordinatorModule`**；值直接复用 **`#20861`** 最稳。
- 若必须自建：`TModuleSelector{ ControllerName='TargetCoordinatorController', Selection=[#34410], Default→#34412 }`，并让 selector 与描述符的 `ControllerName` 同名；要改选择条件就必须**同时克隆 selector 与 filter**（`#34410` 被 3,741 个 selector 共用），`#47302/#47303/#47305` 只读复用。
- 槽序：地面单位放索引 3（`CriticModule` 后 `Position` 前），FOB 放索引 10（`Damage` 后 `Visibility` 前）；**随模板位置抄**。

### 6.3 当前 `/unit` 编辑器

- `data/editor/project.json:639–645` 有扁平对象 `ttargetcoordinatormoduledescriptor_34412`（`ControllerName="TargetCoordinatorController"`）；T-34 附近的扁平 link（L4082 左右）是：
  `{controller:"TargetCoordinatorController", default:{$ref:"ttargetcoordinatormoduledescriptor_34412"}, selection:[{$ref:"tmoduleselectorfilter_34410"}]}`。
- 它和 TModuleSelector 的“selector 层”在扁平模型里已合并成 link；没有专属字段可编辑。**在克隆单位上删/加该 link 只改该单位的模块表**（link 在 unit 上）；直接改 `#34412` 或 `#34410` 对象则会影响全库引用者。在 NDF 导出路径未打通前，别把扁平 link 当已落盘。

## 7. 坑

1. **共享不可原地改**：只有 1 个描述符 `#34412`、1 个 selector `#20861`，却服务 2,227 处；filter `#34410` 更服务 3,741 个 selector。要试就从克隆单位的 `Modules` 里 **unlink `TargetCoordinatorModule` 项**，共享对象不要碰。
2. **别与 `TTargetManagerModuleDescriptor` 混淆**：`#81172`（`TargetManagerController`）经 `#58981` → `#81171`（P11=2）只给 2,204 个**公司**；FOB 公司没有。本类 `#34412` 经 `#20861` → `#34410`（OR 1|2）给 2,204 单位 + 23 FOB。两个 owner 集合不相交。
3. **单实例 + 唯一字段 ≠ 无作用**：EXE 里运行期类有 21 槽 vtable、0x28 B 状态和两容器序列化路径。数据只证明“NDF 没有可调参数”，不证明“删掉无所谓”。
4. **2,227 = 2,204 单位 + 23 FOB**，不是 2,227 个可玩单位。同样，`TargetManager` 的 2,204 是公司不是单位。别把两个 2,204 当成同一批对象。
5. **索引不是都在 3**：地面单位 `Modules[3]`；23 个 FOB `Modules[10]`。按模板抄。
6. **FOB 没有武器也有它**：不要把“目标协调”理解成“只给有武器单位配”。FOB 的 23 条模块里没有 `WeaponManager`。
7. **filter `#34410` 是通用的 OR(11=1|2)**，不是本类专用；不要改它，也不要按“11=2 才是战场”删掉 11=1 分支。`ParamId11` 的 1/2 本身仍未解。
8. **不要和 TTargetFinder / TTargetManager 混同**：虽然 RTTI 把它们排在相邻地址，类间关系没有任何证据。`TTargetCoordinatorController`、`TTargetManagerController` 是两个不同的 controller 名。
9. **改 `ControllerName` 无意义且危险**：全库没有第二个本类实例、没有第二个 controller 名可换；改成 `TargetManagerController` 或把 Default 换别的描述符，结果未测。
10. **克隆同链没有收益**：CLONE `#20861` + `#34412` 唯一效果是生成一套相同对象（若 cloned chain 能被引擎接受）；没有字段可改，只增加维护负担。若为了做 TC4 的负向对照再克隆，注意同时克隆 Default 并保持 ControllerName 同名。
11. **旧公司档的单位/公司混写**：`TCompanyUnitModuleDescriptor` 深档有一句“全部非 FOB 的 TUniteAuSol 单位都有 TargetManager”，与全库重算（TargetManager 只在 TUniteDescriptor 的 `Company_*` 上，2,204 条）不符；以 NDF 数据为准（§4）。
12. **地址会漂移**：本档的 VA 只对 SHA-256 `fe70…ecde` 的这个 `WarGame3.exe`。跨构建只能引用“10 个 EXE 都含对应字符串/RTTI 名”，别拿地址去别的版本下断点。
13. **容器布局只是形状**：0x1c B = 6 float + int 的结论来自 `movss`/归档读写顺序，不是字段名；别说成“已确认的坐标/速度/targetId 结构”。

## 8. 实验规格（全部 `not_run`，待 lead 统一测试通道）

| id | 状态 | 做什么 / 判读 |
|---|---|---|
| **TC1-remove-slot** | not_run | 克隆 `Unit_T34_85M #19914`：A 原样对照，B 在其 Modules 里删掉整个 `TargetCoordinatorModule` 项（共享 `#20861/#34412` 不动）。同图各一辆：能否加载、兵牌/选中/移动；手动攻击、A-move 自动搜敌、停下再交战是否开火；看日志/崩溃。B 进图即崩 → 槽是硬性；能玩但自动/手动选敌失效 → 支持目标协调；A/B 一样 → 非必需或仅冗余。 |
| **TC2-multiweapon-allocation** | not_run | 选一个 WeaponManager 有 ≥2 个可独立开火炮塔/挂载的地面单位（如通古斯卡类自行防空 / 多武器步战车），A 对照 / B 删槽。两个敌人同时进射程（一近一远/两方向），重复 5 次，记录各武器是否分工选不同目标、是否总集火同一个、目标死后的重选时序、弹药/击杀时间。若 B 中武器各自为战或协调消失 → 支持“单位内多武器目标协调”；若 A 本来也各打各的 → 假说弱化。 |
| **TC3-add-slot-to-company-or-missile** | not_run | 给没有该槽的对象临时加：A=克隆公司 `Company_T34_85M`（TUniteDescriptor，有 TargetManager 无 TargetCoordinator），在 Modules 里加 `TargetCoordinatorModule→#20861`；B=给一个无槽的 TUniteDescriptor（如 32 个反舰导弹 Missile_* 之一，或 Fire/Smoke 实体）加同一项。看能否加载、公司命令/AI/目标分配是否变、是否报错。若被拒绝/忽略 → 宿主类有作用域限制；若生效 → 更通用。 |
| **TC4-selector-gate-and-clone** | not_run | A：克隆 `#20861`+`#34412`（ControllerName 同名）并把 T-34 的槽指向克隆链（验证同构克隆可接受）；B：克隆 selector 的 Selection=[]；C：Selection=[#34407]（仅 P11=1）；D：克隆 selector.Default 改指 TInflammable #34415，或把描述符 ControllerName 改成 TargetManagerController。逐组在军械库/实战对照原版：能否加载、模块是否缺失、日志报错/崩溃。回答 selector 是否必须、OR filter 是否真代表两个上下文、ControllerName 是否要匹配。 |
| **TC5-save-load-state** | not_run | 利用两容器的序列化路径：让对照/删槽 T-34 接敌（有自动选敌/已开火）→ 保存遭遇战 → 读档，比较是否崩溃、目标/交战状态是否延续、读档后还能否搜索目标开火。若删槽导致存档/读档异常或目标状态丢失 → 它是存档目标状态的一部分；若完全一样 → 两容器只在特定模式用。 |

## 9. 未知项

- **具体行为**：单位内多武器目标分配 / 目标记忆（最后位置+速度）/ 编队共享 / 去重 / 别的？无公开资料、无符号名、TC1–TC5 未跑。
- **两容器语义**：0x1c B（6 float + int）是否两组 xyz（位置+速度/前后位置）+ targetId？8 B 表（两个 int）是什么？没有字段名/类型元数据，当前只有布局。
- **为什么 FOB（无武器）也有**、且 23/23 全挂：模板硬塞，还是 FOB 也需目标协调？
- **删槽后果**：加载期崩溃？自动搜敌失效？手动攻击/目标切换/多武器协同/存档读档异常？全未测。
- **是否硬性要求**：只知全勤，不知是否必需。与 Inflammable 等全勤模块同性质待判。
- **与公司 TargetManager 的运行时关系**：是否公司 TargetManager 把目标下发给单位 TargetCoordinator（串联/分工/互不依赖）？数据上没有直接引用。
- **vtable 槽 17/18 是否清空/重置**、何时被谁调用；槽 11/12/15 等共享方法名与作用。
- **两容器何时被填充**（自动选敌 / 玩家指定攻击 / 制导更新？）与 TargetFinder / target-search / `TAttackOrderParameters` 如何衔接。
- **Selector 的 OR(11=1,2)** 是否意味着无论军械库还是战场都创建该模块；删槽后缺的是哪一上下文的行为（TC4）。
- **直挂描述符、用空 Selection、改 ControllerName** 的引擎反应（TC4）。
- **是否曾有可调字段**（当前只有 ControllerName）：EXE 运行期有 0x28 B 状态，但无历史版本可查。
- **旧公司档混写**是否影响其它文档/工具，需 lead 决定是否回改旧档。

## 10. 证据与来源（摘要）

**数据**（`core/ndf.py` 读 `data/ndf/everything.ndfbin`，全库重算；SHA-256 `6b829a65…9dc2c8`）

- `TTargetCoordinatorModuleDescriptor`：1 个对象 `#34412`；1 个属性（pid 585，`ControllerName` = `"TargetCoordinatorController"`，strings[10421]）；0 出边；无 `_ShortDatabaseName`。
- `#34412` 唯一入边：`#20861.Default`。`#20861`：`ControllerName` 同值、`Selection=[#34410]`、`Default→#34412`、无 InitStage。
- `#34410` → `#47305 OR(#47302 11=1, #47303 11=2)`，无 Descriptor；`#34410` 入边 3,741（21 种 ControllerName）。
- `#20861` 入边 2,227 = `TUniteAuSolDescriptor` 2,204（全部 `Modules[3]`）+ 23 FOB（全部 `Modules[10]`，`#20835–#20857`）。2,204 个单位 `UnitMovingType` 分布 `{1:372,2:49,3:293,5:516,6:541,7:143,8:258,9:32}`。
- T-34 `#19914` Modules 25 项，索引 3 → `#20861` → `#34412`；5 个 T-34 变体全同。FOB 实例：23 条模块、索引 10、无 WeaponManager。
- 全库唯一性：类名含 `Coord` 只有本类；属性名无 `Coord`；strings 里含 `TargetCoordinator` 的只有槽名（5933，作 key 2,227 次）与控制器名（10421，2 处）。
- 对照：`TTargetManagerModuleDescriptor #81172`，selector `#58981`，filter `#81171`=仅 P11=2，2,204 个 `Company_*` 公司（23 个 FOB 公司没有；TUniteAuSolDescriptor 0 条）；槽 key `TargetManager`，索引 2/3。

**EXE**（只读，未运行；`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B，SHA-256 `fe70e785…ecde`；VA=file+0x400C00）

- 字符串：`TargetCoordinatorControllerName` @`0x19a68f4`、`TargetCoordinatorModuleName` @`0x19ad67c`、`TTargetCoordinatorModuleDescriptor` @`0x19ccac4`。
- RTTI：`TTargetCoordinatorModule` @`0x1efecb4`（→`TModuleInstance`）、`TTargetCoordinatorModuleDescriptor` @`0x1efee30`（→`TModuleDescriptor`）；`re_rtti.txt:9095–9107`。
- vtable：模块 @`0x19cca20`（21 槽）、描述符 @`0x19cca78`（19 槽；[10]=`0xd7c680` 模块构造函数）。
- 构造 `0xd7c680` 分配 `0x28 B`、设 vptr、清零 5 个字段；析构 `0xd78cc0`。
- 序列化：0x1c B 元素表（`0xd737c0`/`0xd74040`；6 float + int）、8 B 元素表（`0xc148a0`/`0xd72b00`）；槽 17/18 疑似清空/释放；**字段语义未命名**。
- 本机 `Data\PC` 下 10 个 EXE 均有 5 处 `TargetCoordinator` 字符串（存在性跨版本一致）。

**社区 / 项目文档**

- 3DM《战争游戏：空地一体战 - mod修改工具moddingSuite(简单介绍和使用)》：搜索摘要有一行 **`TargetCoordinatorModule : constant among all unit instances.`**（<https://bbs.3dmgame.com/thread-4176597-12-1.html>；页面正文抓取为空，只能引摘要）。
- `archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md:98` 把 `TTargetManagerModuleDescriptor / TTargetCoordinatorModuleDescriptor` 并列为“目标管理 / 原生目标管理实现”；`DATA_MODEL.md:91,94` 记 `TargetCoordinatorModule … 2,227 / 辅助`、`TargetManager … 2,204 / 目标管理`。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd:100–104`：导出 wsd 内联 `TModuleSelector` + `TTargetCoordinatorModuleDescriptor`，ControllerName 同名；同文件 1246–1253 的 `TargetManager` 是另一类。
- `docs/modules/00-overview.md:28,98`；`docs/UNIT_AUTHORING_GUIDE.md:211,244,259`；`docs/NDF_DATA_GRAMMAR.md:250–259`；`docs/UNIT_SCHEMA.md:526,543`；`docs/modules/05-identity-logic.md:134–148`（旧浅层；计数与本次一致）。
- 查过但没找到：web_search 的 `TargetCoordinatorController` / `TTargetCoordinatorModuleDescriptor` / `TargetCoordinatorModule` / `TTargetCoordinatorModule` / `TargetCoordinator`+Wargame/Eugen / `TargetManager`+`TargetCoordinator` / 中文“红龙 目标协调 模块”等；WGRD-Mod-Toolkit 参数文档与 rd_mod 仓库 grep 无字段级/行为说明；grep.app 被 429 挡。**没有该类行为级公开资料。**
