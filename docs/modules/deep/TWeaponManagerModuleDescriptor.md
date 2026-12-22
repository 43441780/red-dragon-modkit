# TWeaponManagerModuleDescriptor · 武器管理器表（WeaponManager）

> **状态** `needs_test`（静态深度完成；关键待实测项见 §6） · **置信度** 确定（结构 / 引用 / 备弹索引）；`HasMainSalvo` 的运行效果为推测
> 实例 **2,008** · 声明属性 **6** · 作者 `deep-weaponmanager` · 2026-12-21
> 数据基线：`data/ndf/everything.ndfbin`（原版）。下列未注明来源的计数都是本轮 `ndf.load` 重算；只读脚本放在 `%TEMP%`，不写其他文件。
> 机器可读档案：[`data/modules/deep/TWeaponManagerModuleDescriptor.json`](../../../data/modules/deep/TWeaponManagerModuleDescriptor.json)

## 0. 一句话

**单位武器系统的总入口**：`TurretDescriptorList` 把全部炮塔 / 武器组按顺序挂起来，`Salves[29]` 是被挂载 `SalvoStockIndex` 选用的共享备弹池。它自己**不存**伤害、射程、射速——那些在 `TMountedWeaponDescriptor → TAmmunition` 里；它也不存外观与动画。

先记住六条：

1. **它是模块描述符**：永远经 `TModuleSelector.Default` 进入，位于单位 `Modules["WeaponManager"]` 槽；原版 0 条直接挂载。
2. **2008 个管理器 ⇔ 2008 个武装单位**，一一对应、互不共享（原版 manager / 炮塔 / 挂载都只被引用一次）。
3. **备弹按池不按炮塔**：等的是 `SalvoStockIndex`（缺省 = 0），不是 `TurretDescriptorList` 下标。T-34 主炮 AP + HE 两条挂载共池 `Salves[0]=38`。
4. **`Salves` 恒 29 项、`SalvoIsMainSalvo` 恒 4 项**；原版只用到 0–13 号池，`-1` = 不用，`0` 从未出现。
5. **`SalvoStockIndex_ForInterface` 只是界面显示组的别名**（`-1` 隐藏该行，有 45 个先例），不是库存；它不挡开火。
6. **`HasMainSalvo` / `SalvoIsMainSalvo` 只出现在飞机（258）与舰船（43）**，是“主齐射组”旗标；`HasMainSalvo` 就是 any(4 位表) 的摘要，原版从不写 False。

---

## 1. 它在引擎里做什么

### 1.1 调用链（自顶向下）

```text
TUniteAuSolDescriptor #19914 Unit_T34_85M
  └ Modules 是一个 List<Map>；键 "WeaponManager" → TModuleSelector #28612
       ControllerName "WeaponManagerController"
       Selection → TModuleSelectorFilter #34410 → TModuleSelectorCondition_OR #47305
                       = OR(ParamId 11 == 1, ParamId 11 == 2)
       Default   → TWeaponManagerModuleDescriptor #41579
            ├ _ShortDatabaseName  "WeaponDescriptor_Unit_T34_85M"
            ├ ControllerName      "WeaponManagerController"
            ├ TurretDescriptorList [ #53659, #53660 ]       ← 本类的唯一出边
            │    ├ TTurretTwoAxisDescriptor #53659
            │    │    └ MountedWeaponDescriptorList [ #70663, #70664 ]
            │    │         ├ #70663.Ammunition → TAmmunition #87905 (AP/HEAT)
            │    │         └ #70664.Ammunition → TAmmunition #87906 (HE)
            │    └ TTurretTwoAxisDescriptor #53660
            │         └ #70665.Ammunition → TAmmunition #81197 (MG)
            ├ Salves [38, 10, -1 × 27]
            ├ SalvoIsMainSalvo [False, False, False, False]
            └ (HasMainSalvo 未写)
```

两条边（全库扫描）：

| 方向 | 来源 / 目标 | 条数 | 说明 |
|---|---|---:|---|
| 入 | `TModuleSelector.Default` | 2,008 | 1 入度 / manager；无别的类、无别的属性指向本类 |
| 出 | `TTurretTwoAxisDescriptor` | 1,874 | 2 轴的“可转动炮塔” |
| 出 | `TTurretUnitDescriptor` | 807 | 固定/单轴炮座（航空炮架、导弹架等） |
| 出 | `TTurretInfanterieDescriptor` | 744 | 步兵武器组容器 |
| 出 | `TTurretBombardierDescriptor` | 94 | **第四类**：间接火力 / 曲射炮塔 |
| 合计 | `TurretDescriptorList` | **3,519** | 每个炮塔对象只被引用一次，无共享 |

- 2,204 个 `TUniteAuSolDescriptor` 中 **2,008 个** 有 `WeaponManager`，196 个没有：Factory 3 后勤 120、10 侦察 41、8 车辆 28、12 海军 4、11 直升机 2、9 坦克 1。没有任何单位拥有 >1 个 `WeaponManager` 槽。
- 2,008 个 selector 的 `ControllerName` 全是 `WeaponManagerController`，且与对应管理器的 `ControllerName` **2,008/2,008** 一致；selector 的模块槽键全是 **`WeaponManager`**（和控制器名差一个 `Controller`）。
- 2,008 个 selector 的 `Selection` **全部** 指向同一个 `TModuleSelectorFilter #34410`，其条件 `#47305 = OR(ParamId 11 == 1, ParamId 11 == 2)`。这是别处也用的共享 filter，**不要改**。

### 1.2 引擎何时 / 怎么用它

用数据、社区文档与逆向证据拼起来（凡加“推断”的未实机）：

1. 单位创建时，模块系统按 `Modules["WeaponManager"]` 的 selector 选中这个描述符；控制器名决定它归入 `WeaponManagerController`。
2. 引擎遍历 `TurretDescriptorList` → 每座炮塔的 `MountedWeaponDescriptorList` → 每条挂载拿 `Ammunition`。伤害、射程、命中、射速等全在 `TAmmunition`（及 `HitRollRule`），本类不复制这些值。
3. 每条挂载的 `SalvoStockIndex` 选 `Salves` 的一个槽（缺省 0）；`Salves[k]` 是**基数 / 齐射数**，同槽的挂载共用存量。社区 WGRD Mod Toolkit 的 `mounts-loadouts.md` 描述为 “Mounts using the same pool consume it together”。**原版的共享只发生在同一炮塔内部**（跨炮塔共享 0 个）。
4. `SalvoStockIndex_ForInterface` 决定卡面 / 界面归到哪个显示组；`-1` 只隐藏显示。`SalvoIsMainSalvo[0..3]` 与 `HasMainSalvo` 标记哪些齐射组是“主武器”。
5. **运行期侧证（rd_mod 对本机固定 EXE 的逆向，不是本轮实测）**：`docs/FPV.md` 记录 `0xDA3490` = 「WeaponManager 按库存索引读取 0x50 字节记录，返回记录 +0/+4/+8 之和；库存数组指针位于模块 +0xc4」；`0xDAF890` = `(stock_index, float_delta)` 的原生库存修改；`0xDAF8F0` = 向逻辑数据发布武器状态。`tools/runtime/fpv/live.h` 又给出：WeaponManager vtable `0x19bf3a8`，数量 `+0xc8`，每条记录 `0x50` 字节，记录 `+0x18` 为 cost 单位的总容量，`0xDA3570` 取每发 cost；FPV 实机曾观察到库存记录 2→1→0。可见 29 个 NDF 槽在内存里是**按索引取用的记录数组**，`SalvoStockIndex` 是真索引，不是 UI 概念。
6. 2008 个管理器都**没有**子模块可继续点击（它只指向炮塔）；要改武器数值请继续钻到 `TAmmunition`。

---

## 2. 六个声明属性（全部）

| 属性 | 类型 | 写出的实例 | 核心作用 |
|---|---|---:|---|
| `_ShortDatabaseName` | TableString | 2008/2008 | 唯一内部短名（纯标识） |
| `ControllerName` | TableString | 2008/2008 | 固定 `WeaponManagerController` |
| `TurretDescriptorList` | List\<ObjectReference\> | 2008/2008 | 全部炮塔 / 武器组，四类目标 |
| `Salves` | List\<Int32\> | 2008/2008 | **恒 29 项**共享备弹池 |
| `SalvoIsMainSalvo` | List\<Bool\> | 2008/2008 | **恒 4 项**主齐射旗标 |
| `HasMainSalvo` | Bool | 301/2008 | 主齐射摘要；未写 = 无 |

### 2.1 `_ShortDatabaseName` · TableString · 2008/2008

- **值**：2,008 个全部不同。**2,008/2,008 = `WeaponDescriptor_` + 所属单位的 `ClassNameForDebug`**（不是单位自己的 `_ShortDatabaseName`）。
  - T-34 #41579 → `WeaponDescriptor_Unit_T34_85M`；单位 #19914 的 `_ShortDatabaseName` = `Descriptor_Unit_T34_85M`、`ClassNameForDebug` = `Unit_T34_85M`。
- **怎么改**：克隆后按同一规则改成新单位名字即可；它只是名字，**没有任何对象引用指向这个字符串**（引用全是数值 `ObjectReference`）。
- **不要**把它当成 `ControllerName` 或 `Modules` 的键。本轮无源码 / 逆向证据说引擎拿它查找对象；按“标识 / 调试名”对待。

### 2.2 `ControllerName` · TableString · 2008/2008

- **值**：2,008/2,008 = `WeaponManagerController`；对应 selector 的 `ControllerName` 也全部相同（2,008/2,008 匹配）。
- **三个不同字符串**，别混：
  - `Modules` 表项键：`"WeaponManager"`
  - `TModuleSelector.ControllerName` 与 `TWeaponManagerModuleDescriptor.ControllerName`：`"WeaponManagerController"`
- **怎么改**：保持它。若改 selector / manager 其中一个名字而另一个不同，模块选不中或校验失败；自创新控制器需要引擎注册（不要做）。

### 2.3 `TurretDescriptorList` · List\<ObjectReference\> · 2008/2008

**结构**：至少 1 项；目标为四种炮塔之一，可混用。**不是“三种”**：旧文少算了 `TTurretBombardierDescriptor` 94 个。

| 目标类 | 引用数 | 含义 |
|---|---:|---|
| `TTurretTwoAxisDescriptor` | 1,874 | 双轴可转动炮塔（T-34 用这类） |
| `TTurretUnitDescriptor` | 807 | 固定 / 单轴炮座、航空炮架、导弹发射架 |
| `TTurretInfanterieDescriptor` | 744 | 步兵武器组容器（无 Tag/角度/转速） |
| `TTurretBombardierDescriptor` | 94 | 曲射 / 轰炸类炮塔 |
| 合计 | 3,519 | 目标去重后 3,519，每个 1 引用，无共享 |

**长度分布（2008 个管理器）**：

| 长度 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 个数 | 822 | 935 | 228 | 4 | 6 | 6 | 3 | 2 | 1 | 1 |

**混类（141 个管理器）**：纯 TwoAxis 1,198、纯 Infanterie 372、纯 Unit 282、纯 Bombardier 15；混合 `TwoAxis+Unit` 64、`Bombardier+Unit` 74、`Bombardier+TwoAxis` 2、`Bombardier+TwoAxis+Unit` 1。含某一类的管理器：TwoAxis 1,265 / Unit 421 / Infanterie 372 / Bombardier 92。

- 数组顺序决定遍历 / 展示顺序，**不决定备弹池**（看挂载的 `SalvoStockIndex`）。
- **不要**把 `TTurretSkeletonModuleDescriptor`（130 个，位于单位 `Modules["TurretSkeleton"]`）塞进来：它不在本表目标中。
- T-34：[`#53659`, `#53660`]（都是 `TTurretTwoAxisDescriptor`；Tag `tourelle1` / `tourelle2`，TagIndex 1 / 2）。

### 2.4 `Salves` · List\<Int32\> · 2008/2008 · 恒 29 项

**是什么**：29 格**共享备弹池**，每格是“基数 / 齐射数”，不是单发数。未用槽写 `-1`。挂载的 `SalvoStockIndex` 选槽；缺省 = 0。

**全库分布**：

| 项目 | 数值 |
|---|---|
| 长度 | 2,008/2,008 都是 **29** |
| `-1` 格 | 54,387 |
| 正值格 | 3,845（每管理器 1–14 个） |
| `0` 格 | **0**（原版零先例） |
| 正值范围 | 1–400（61 种） |
| 众数 | 10:495、4:451、1:441、20:365、6:365、2:300、8:155、12:134、5:112、9:105 |
| 正槽所在槽号 | 0:1951、1:1013、2:635、3:192、4:20、5:13、6:7、7:5、8:3、9:2、10–13 各 1；**14–28 从未为正** |
| 正槽利用率 | 3,845 个正槽**全部**至少被一个挂载引用，无“空正槽” |

- 每个管理器正槽数分布：`1:740, 2:776, 3:468, 4:5, 5:6, 6:6, 7:2, 8:2, 9:1, 10:1, 14:1`。
- T-34 #41579：`[38, 10, -1×27]`；Unit_Najin #43513 用满 14 个正槽（有 400 的主炮池）。
- **数值换算（docs/NDF_WEAPONS.md 的用户核对）**：
  - 卡面总弹数 = `Salves[k] × AffichageMunitionParSalve × NbrProjectilesSimultanes`
  - 实际可打 = `Salves[k] × NbTirParSalves × NbrProjectilesSimultanes`
  - T-34 主炮（AP 或 HE）：`38 × 1 × 1 = 38`；机枪 #81197：`NbTir=10、Affichage=100` → 卡面 `10×100=1000`、实际 `10×10=100`。
- **怎么改**：永远保持 29 项；不用槽写 `-1`，**不要写 0**。新增池找最小空槽（原版只用过 0–13），写基数，然后让所有使用它的挂载 `SalvoStockIndex=k`。

#### 2.4.1 `SalvoStockIndex`（在挂载类上）的实测规则

| SalvoStockIndex | 未写 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10–13 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 挂载数（4,986） | 2,976 | 1,110 | 652 | 193 | 21 | 13 | 7 | 5 | 3 | 2 | 各 1 |

- **未写 = 0** 的静态证据（很强，但非源码 / 实机）：
  - 2,976 个未写 `SalvoStockIndex` 的挂载，解析为 0 后**全部**落在 `Salves[0] > 0` 的管理器上，0 个坏索引。
  - 有 **57 个管理器 `Salves[0] = -1`**（其余 1,951 个槽0>0）；这 57 个下面**没有任何**未写 `SalvoStockIndex` 的挂载（0 条）——如果缺省不是 0，就会看到反例。
  - 2,010 个显式值里**没有 0**（全是 1–13）。全部 4,986 个解析后的索引都指向 `Salves>0` 的槽。
- **池不是炮塔下标**：A-10 #45197 第 2 个炮塔的 Maverick 显式 `stock=2`；T-34 主炮塔里的 AP/HE 两条都未写→同取槽 0。旧 `docs/NDF_WEAPONS.md` §2.1 的“Salves 按炮塔索引”只在顺序恰好相同的样本上成立，已被 `01-weapons.md` 与本轮数据否定。
- **共享池**：3,845 个 (manager, slot) 中 2,705 个只挂 1 条，1,139 个挂 2 条，1 个挂 3 条（`ProtoBatal_OTAN #43590` 槽0：挂载 #74248 / #74249 / #74250 → 弹药 #81728 / #81729 / #81730）。1,140 个共享槽中 1,136 个含 >1 种弹药（典型是 AP/HE），4 个同弹；**全部共享都发生在同一个炮塔内，跨炮塔共享 0 个**。T-34 主炮的 AP/HE 共槽0 = 38 发基数；要分别独立弹量必须用不同槽。

### 2.5 `SalvoIsMainSalvo` · List\<Bool\> · 2008/2008 · 恒 4 项

- **它不是炮塔表**：4 位，位号 0–3 对应**齐射 / 界面显示组**。437 个 True 里 **179 个位号 ≥ 该单位的炮塔数**（例：F-15A #45661 只有 3 个炮塔却是 `TFTT`）。
- **只有飞机 / 舰船**有非 FFFF 的模式：301 个（固定翼 258 + 舰船 43）。其余 1,707 个全 False。

| 模式（位0..3） | FFFF | FFTF | TFTT | FTFF | TTFF | FFTT | TFTF | TFFF | TFFT | FFFT | FTTF |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 管理器数 | 1707 | 174 | 44 | 17 | 13 | 13 | 11 | 10 | 10 | 8 | 1 |

- True 总数 **437** / False 7,595；有 1 / 2 / 3 个 True 的管理器分别 209 / 48 / 44 个。
- 与数据的一致性：**299/301** 的 True 位集合 ⊆ 该单位实际用到的 `Salves` 槽 / 界面组。两个原版异常：
  - `Unit_F4J_Phantom_II #45923`：`[F,T,T,F]`，但实际只用槽 **2、3**（#57558→#78520 stock2；#57559→#78521 stock3）。
  - `Unit_Mig25P #46538`：`[F,F,T,T]`，但只有槽 **2** 有值（#58202→#79753 stock2）。
  - 说明原版数据本身有笔误 / 遗留；**别拿这两例当规范**。
- **语义**：WARNO 数据字典（同 Eugen 家族引擎、同字段名）说 `HasMainSalvo` / `SalvoIsMainSalvo` 是飞机专属：`SalvoIsMainSalvo` “States which ammunition pool (Salves) makes the plane evac winchester when empty”。WGRD 唯一的 `TAirplaneConstantesModernWarfareDescriptor #1` 有 **`EvacWinchesterToutesLesArmesPrincipales = True`**（“所有主武器都 winchester 后撤离”），与这一解释吻合。**但 WGRD 把同一字段也写在 43 个舰船上**——舰船是否有对应行为 / 消费者，还是旧数据遗留，未实测（见 §8）。
- **怎么改**：保持 4 项；位号 0–3 是齐射 / 显示组，不是 `TurretDescriptorList` 下标。地面单位保持全 False 且不写 `HasMainSalvo`。

### 2.6 `HasMainSalvo` · Bool · 301/2008

- **出现**：301 个，**全部为 True**；1,707 个未写；**0 个 False**（稀疏省略，不是三态布尔）。
- **分布**：301 = Factory 7 固定翼 **258** + Factory 12 舰船 **43**。它 **完全等于** “`SalvoIsMainSalvo` 有任一 True”的 301 个（一致性 301/301；其余 1,707 个 4 位全 False）。
- **没有它的 24 个 Flight/Naval 单位**：6 架固定翼（`Unit_Carver_SA`、`Unit_Cheetah_C_SA`、`Unit_F104S_ASA1_ITA`、`Unit_F104S_ASA2_ITA`、`Unit_F104S_ITA`、`Unit_Mirage_III_CZ_SA`）；18 个海军（10 艘舰艇：`BAL_SSM`、`Berliet_Exocet`、`MOBA`、`Redut_SSM`、`Rubezh_SSM`、`Type_88_SSM`、`LCM_8`、`ProtoBatal_OTAN`、`ProtoBatal_PACT`、`Type_068_Yuqing`；8 架舰载直升机：`AS_332F_Super_Puma`、`AS56MBPanther`、`Ka_27PLP`、`Lynx_HAS2`、`Mi14PL`、`SH_60F_Sea_Hawk`、`SuperPuma_Plan`、`Z9C_CHI`）。这是原版现状，不必“补全”。
- **怎么改**：不是“有没有武器”的开关；只在 4 位表有 True 时写 True，同步维护。要关就**删字段**，不写 False。地面单位不要加。
- T-34：**未写**（`SalvoIsMainSalvo` 全 False）。

### 2.7 `SalvoStockIndex_ForInterface` 与所谓 “Saves”

> 任务消息里的 **`Saves` 不是字段**。全库声明属性里含 `Sav` / `Salv` 的只有：`Salves`、`SalvoIsMainSalvo`、`HasMainSalvo`、`SalvoStockIndex`、`SalvoStockIndex_ForInterface`、`TempsEntreDeuxSalves`、`NbTirParSalves`、`AffichageMunitionParSalve`、`TransportsNotToSave`。本档案按 `Salves` 解释（见 §8）。

`SalvoStockIndex_ForInterface` 在 **TMountedWeaponDescriptor** 上，属于界面层：

| 取值 | 未写 | -1 | 1 | 2 | 3 | 合计 |
|---|---:|---:|---:|---:|---:|---:|
| 挂载数 | 2,986 | 45 | 1,130 | 656 | 169 | 4,986 |

**stock（行） × ForInterface（列）交叉表**（4,986 条）：

| stock \\ iface | 未写 | -1 | 1 | 2 | 3 |
|---|---:|---:|---:|---:|---:|
| 0 | 2,976 | – | – | – | – |
| 1 | 1 | – | 1,109 | – | – |
| 2 | 2 | 5 | 1 | 644 | – |
| 3 | 4 | 13 | 6 | 1 | 169 |
| 4 | 2 | 7 | 8 | 4 | – |
| 5 | 1 | 5 | 5 | 2 | – |
| 6 | – | 3 | 1 | 3 | – |
| 7 | – | 3 | – | 2 | – |
| 8 | – | 3 | – | – | – |
| 9 | – | 2 | – | – | – |
| 10–13 | – | 4 | – | – | – |

- 显式与 stock 相同 **1,922**、不同 **78**（45 个 `-1` + 33 个正数改号）；78 条全部集中在 25 个海军单位。旧 `01-weapons.md` 的“88 个不一致” = 78 个显式不同 + 10 个 stock≠0 但 iface 未写。
- **只出现 -1 / 1 / 2 / 3**（显式 2,000 条）：`-1` 的 45 个先例全在海军（近防炮 / 副炮等，另 1 个烟幕）；例如 Perry 级 `Unit_Oliver_Hazard_Perry #43533` 的挂载 `#74158`：`SalvoStockIndex=3`、`SalvoStockIndex_ForInterface=-1`。社区 Toolkit 原话：“Counter alias. `-1` hides it”。**它只隐藏界面，不省弹、不挡开火**（旧 0.4.x 笔记也据此提议用它隐藏烟幕栏）。
- **缺省值：偏向 0 组，而不是 stock 索引。** 10 个 “stock≠0 且 iface 未写” 的挂载（Komar #43458、LCM_8 #43478、Najin #43513、Osa #43544 ×3、Pohang #43580、Sovremenny #43616、Luda #43643、Shangai #43676）全部是“与本管理器 group 0 主武器**同弹种**的第二挂载”；10/10 的弹药都出现在 group 0。若缺省 = stock，它们会被拆成独立显示组；若缺省 = 0，它们与主武器并组——后者更合数据。
  - 但社区编辑器 `archive/research/rd_mod-src/development/tools/editor/model.py` L358 用 `mount.get('SalvoStockIndex_ForInterface', slot)`（缺省→stock）；与本库这 10 例冲突，**不能当引擎规则**。
  - 因此本档案的模型是：**未写 ≈ 显示组 0；-1 隐藏；1–3 显式组号**。未实机（实验 WM-T3C）。
- 组号**不要求连续**：按“未写=0、-1 排除”统计出 12 种组集合：`(0)`703、`(0,1)`649、`(0,1,2)`348、`(0,2,3)`137、`(0,2)`98、`(2)`27、`(2,3)`15、`(0,3)`15、`(1)`10、`(1,2)`4、`(0,1,3)`1、`(3)`1。可见它是“别名 / 显示组”，不是稠密的第 0..3 行槽位。
- **它与 `SalvoIsMainSalvo`**：4 位旗标只在 0–3 范围，数字上正好能索引这些显示组 / 库存槽；299/301 下两者一致（见 §2.5），静态无法再区分。考虑到舰船大量 stock 4–13 被 iface 压进 1–3 或 -1、而 main 位只在 0–3，**“按界面齐射组”解释更自然**；WARNO 字典则直接写 “ammunition pool (Salves)” ——两种说法都列在未知项。

---

## 3. 数据全景（速查）

### 3.1 对象 / 引用 / 权重

| 项 | 数 |
|---|---:|
| 本类实例 | 2,008 |
| 有 WeaponManager 的 TUniteAuSolDescriptor | 2,008 / 2,204 |
| 入边（TModuleSelector.Default） | 2,008（1:1） |
| TurretDescriptorList 引用 | 3,519（四类，1:1 目标） |
| TMountedWeaponDescriptor（下一层） | 4,986（1:1 目标） |
| Salves 总格 | 58,232（2008×29） |
| 正槽 / -1 / 0 | 3,845 / 54,387 / 0 |
| HasMainSalvo True / 未写 / False | 301 / 1,707 / 0 |
| SalvoIsMainSalvo True / False | 437 / 7,595 |

### 3.2 工厂分布（WeaponManager 单位）

| Factory | 8 车辆 | 9 坦克 | 10 侦察 | 6 步兵 | 7 空军 | 11 直升机 | 12 海军 | 13 支援 | 3 后勤 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 管理器 | 370 | 231 | 202 | 294 | 264 | 165 | 61 | 323 | 98 |
| 其中 HasMainSalvo | – | – | – | – | **258** | – | **43** | – | – |

（工厂代号与旧的 0-13 页签一致：3 后勤、6 步兵、7 空军、8 车辆、9 坦克、10 侦察、11 直升机、12 海军、13 支援。）

### 3.3 T-34 / 对照样本

| 单位（manager） | 关键字段 | 读法 |
|---|---|---|
| `Unit_T34_85M` #19914 → #41579 | `Salves=[38,10,-1×27]`；two-axis #53659,#53660；main FFFF；无 HasMain | AP/HE 共槽0=38；MG 槽1=10；见 §1.1 |
| `Unit_A10_Thunderbolt_II` #45197 | `Salves=[3,-1,3,-1,…]`；main **FFTF**；#56839/#56840 两炮塔 | 主齐射位 2 = Maverick（#91319，3 基数），不是 30mm 机炮槽0；30mm 两挂载 #77143/#77144 同槽0 |
| `Unit_Chamsuri` #43393 | `Salves=[40,20,20,20,20]`；main **TTFF**；5 炮塔；iface 组 {0,1,2} | 舰船 5 个库存槽：主炮 group0，其余 4 个 stock 通过 iface 并成 1、2 两组（同弹可并组） |
| `Unit_Najin` #43513 | 14 个正槽（0–13）；main **TTFF**；iface 压成 {0,1,2} 并对若干挂载 -1 | 多池舰船：库存槽远多于界面组；被 -1 隐藏的挂载仍会扣自己的 stock |
| `Unit_F4J_Phantom_II` #45923 | `Salves=[-1,-1,4,4,…]`；main **FTTF**（异常）；仅槽2,3 | main 位号与库存不符：数据笔误 |
| `Unit_Mig25P` #46538 | `Salves=[-1,-1,1,-1,…]`；main **FFTT**（异常）；仅槽2 | 同上 |

---

## 4. 在对象页面式拼装里怎么用

> DEEP_PLAN §5 的对象页路线：**单位页 → 模块页 → 子模块页**逐层钻。本类是“单位页里 `Modules · WeaponManager` 指向的那张模块页”。

1. **打开单位页**（例：`Unit_T34_85M`）：模块表里找到 `WeaponManager` 行 → 点进去。看到的不是全表，而是该管理器的直属 6 个属性 + `TurretDescriptorList` 里的两座子炮塔引用；再把炮塔、挂载、弹药逐层点下去（面包屑：`Unit_T34_85M › 武器管理器 #41579 › 炮塔 #53659 › 挂载 #70663 › 弹药 #87905`）。
2. **新增 / 替换武器管理器**：用 `＋ 添加模块`（控制器 `WeaponManagerController`，模板选 T-34 #41579 或 A-10 #45197）。**必须保留 selector 包装**：单位 `Modules` 键 `WeaponManager` → `TModuleSelector`（controller=`WeaponManagerController`，Selection 保留共享 filter #34410，Default → 新管理器）。原版绝无直挂，直接用 `clone_module` 或克隆整个单位最稳。
3. **克隆清单**（原版每个对象 1:1 被引用，别只改共享对象）：管理器 → `TurretDescriptorList` 内每座炮塔 → 每座炮塔的 `MountedWeaponDescriptorList` → 每条挂载引用的 `TAmmunition`（若改数值）。原版管理器/炮塔/挂载不共享，但弹药大量共享（786/1794 个弹药被 ≥2 单位使用）。
4. **改身份字段**：`_ShortDatabaseName` = `WeaponDescriptor_Unit_<新单位ClassNameForDebug>`（保持唯一）；`ControllerName` 保持 `WeaponManagerController`；selector 不要改控制器名。
5. **接炮塔**：`TurretDescriptorList` 至少 1 项；可混四类炮塔。新炮塔需另有自己的 `MountedWeaponDescriptorList`、`Tag`/`TagIndex`（绑定外观骨骼）等字段（那是炮塔类档案的事）。
6. **配弹池**（最易错）：
   - 给新武器选**空闲槽** `k`（原版用过 0–13；29 项里 14–28 从未用），写 `Salves[k]=基数`（>0；-1 只用于未用槽，**不要写 0**）。
   - 把同一炮塔下所有使用该池的挂载 `SalvoStockIndex=k`（槽0 可缺省；原版从不显式写 0）。AP/HE 要分别弹量就各用独立槽；要共池就同槽。
   - 卡面计数：需要 `SalvoStockIndex_ForInterface` = 1..3 或 -1（隐藏）；缺省按 0 组解释（见 §2.7）。同显示组的挂载共享卡面行；**显示组 ≠ 库存组**。
   - `SalvoIsMainSalvo` 保持 4 项；一般地面单位全 False；飞机 / 舰船照模板，并让 `HasMainSalvo` 与“任意 True”保持一致（有 True 才写 True，不写 False）。
7. **校验 / 回读**：所有挂载的解析池号（未写=0）必须命中 `Salves>0` 的槽；`Salves` 必须仍 29 项、`SalvoIsMainSalvo` 仍 4 项；`TurretDescriptorList` 每个 id 存在且类型是四类炮塔之一；不要动共享 filter #34410 / condition #47305。

### 4.1 一页操作对照

| 想做的事 | 改哪里 | 注意 |
|---|---|---|
| 加一条新武器 | 克隆炮塔→挂载→弹药；改 `MountedWeaponDescriptorList` / `Ammunition` / `EffectTag` | 属下游类，本类只负责接炮塔 |
| 给新武器独立弹量 | `Salves[新槽]=基数` + 挂载 `SalvoStockIndex=新槽` | 需同 `SalvoStockIndex_ForInterface` 决定显示组 |
| 改现有武器总弹量 | 改 `Salves[stock]` | 同槽所有挂载共享；改弹药 `NbTirParSalves` 只改每轮发数 |
| 把某武器从卡面隐藏 | 挂载 `SalvoStockIndex_ForInterface=-1` | 只隐藏显示，不省弹（45 先例） |
| 设“主武器” | `SalvoIsMainSalvo[位]=True` + `HasMainSalvo=True` | 只对飞机/舰船；位号不是炮塔号 |
| 改管理器的名字 | `_ShortDatabaseName` | 纯标识；不决定引用 |

---

## 5. 坑（按踩坑概率排序）

1. **直接往 `Modules["WeaponManager"]` 塞管理器** → 原版 0 条；一定要 selector 包装（2,008/2,008）。
2. **把 `WeaponManager`（槽键）、`WeaponManagerController`（controller 名）混写** → 三个位置（unit Modules key / selector.ControllerName / manager.ControllerName）分别是 `WeaponManager` / `WeaponManagerController` / `WeaponManagerController`。
3. **把 `Salves` 长度缩成炮塔数、把 `SalvoIsMainSalvo` 缩成炮塔数** → 原版恒 29 / 恒 4；缩了会出界或丢槽。
4. **`Salves` 写 0 / 不是 29 项 / 用 -1 之外的占位** → 原版 0 个 0；-1 是唯一未用槽写法。
5. **把 `Salves` 当“每炮塔一份弹”** → 错；索引由挂载 `SalvoStockIndex` 决定；T-34 的 AP/HE 共用槽 0，A-10 的 Maverick 是槽 2 不是槽 1。
6. **以为同池只影响界面** → 同池是共享消耗；要独立就分槽。反过来，界面分组（iface）只影响显示，别混。
7. **给地面单位加 `HasMainSalvo=True`** → 不是“有武器”开关；原版 301 个全是飞机/舰船。也不写 False。
8. **把 `SalvoIsMainSalvo` 当炮塔下标** → 437 个 True 中 179 个位号 ≥ 炮塔数；例：F-15A `TFTT`、A-10 `FFTF`。
9. **照抄两个异常样本的主齐射位号** → F4J #45923 与 Mig25P #46538 的位号与所用槽不一致（原版数据缺陷），不要当规范。
10. **ForInterface 缺省直接按 stock 索引处理** → 数据 10 例显示它更像“缺省组 0”；社区 `model.py` 的 `get('…', slot)` 不可当引擎规则。
11. **把 `SalvoStockIndex_ForInterface=-1` 当“去掉武器/不耗弹”** → 只是隐藏显示；真正库存仍按 `SalvoStockIndex` 扣。
12. **往 `TurretDescriptorList` 写 `TTurretSkeletonModuleDescriptor` 或只认识三种炮塔** → 本类合法目标 4 种（另有 Bombardier 94 个）；TurretSkeleton 是另一个模块。
13. **改共享 filter #34410 / #47305** → 2,008 个 selector 共用；会影响全库模块选择。克隆 selector 时保留 Selection。
14. **不深克隆就改弹药** → 786 / 1,794 个被挂载的弹药被 ≥2 单位使用；会连锁改别的卡。
15. **忘了 `_ShortDatabaseName` 唯一性 / 与单位名对应** → 原版 2,008/2,008 = `WeaponDescriptor_` + 单位 `ClassNameForDebug`；重名不影响指针但是坏卫生。
16. **旧说“Salves 按炮塔索引”** → `docs/NDF_WEAPONS.md` §2.1 已过时；以 `SalvoStockIndex` 选池为准（本档案 §2.4.1）。
17. **把 `Saves` 当字段去搜** → 全库没有；只存在 `Salves` 等（§2.7）。

---

## 6. 实验规格（子 Agent 不启动游戏；全部 `not_run`，交 lead 统一通道）

| id | 状态 | 做什么 | 预期 / 判读 |
|---|---|---|---|
| **WM-T1** | not_run | 复制 `Unit_T34_85M`，克隆 manager #41579，`Salves[0]` 38→4，接回 selector；分别用 AP(#87905) / HE(#87906) 开火 | AP 与 HE 两行都显示 4；合计只能打 4 轮（同池）。若两行各自独立 4 发 → 共享池不成立，仅是界面合并 |
| **WM-T2** | not_run | 克隆 T-34 机枪挂载 #70665，删 `SalvoStockIndex`（原1）与 `SalvoStockIndex_ForInterface`；对照显式写 0 | 删后机枪读 `Salves[0]=38` 并与主炮共池 → 缺省=0；否则重审 2,976 例解释 |
| **WM-T3** | not_run | A) T-34 #70665 iface 1→-1；B) #70663 iface 缺省→2；C) Chamsuri #73879（stock3, iface1）删 iface | A：行/计数隐藏但照常开火扣 `Salves[1]`。B：仅显示分组变化。C：若显示 40（并入 group0）→缺省=0；若 20（自己 stock3）→缺省=stock |
| **WM-T4** | not_run | 复制 A-10 #45197，克隆 manager，把 `SalvoIsMainSalvo [F,F,T,F]` 改全 False 并删 `HasMainSalvo`；用完挂载看是否仍自动 evac winchester | WARNO 字典 + WGRD 全局 `EvacWinchesterToutesLesArmesPrincipales=True` 预测：不再因该池空而自动撤离。若无变化 → WGRD 不消费或语义不同 |
| **WM-T5** | not_run | 复制 Chamsuri #43393，克隆 manager，main 全 False 并删 HasMainSalvo；看舰船 UI / 自动交战 / Fire Pos / 撤离等 | 确认 43 艘舰上这两个字段是否还有消费者；无变化 → 更像遗留复制 |
| **WM-T6** | not_run | 复制 T-34，只把 `TurretDescriptorList` 顺序改 `[#53660,#53659]`（不动挂载与 stock） | 机枪仍读槽1=10、主炮仍读槽0=38 → 证明池号不是炮塔下标；顺带看调序后的 Tag / FX 是否错位 |
| **WM-T7** | not_run | 克隆 T-34 管理器，加一个新挂载用槽 14（`Salves[14]=5`、`SalvoStockIndex=14`、iface=-1），对照槽 28 | 原版只用 0–13；若 14/28 可用 → 29 槽全是硬上限；若无效/报错 → 实际只启用 14 个槽的保守规则 |

（相关的挂载类实验见 `TMountedWeaponDescriptor` 档案的 MWD-T4/T5/T8：它们从弹药/挂载侧验证 ForInterface 与 stock 缺省，本档案的 WM-T1/T2/T3 从管理器侧独立复核。）

---

## 7. 来源

**仓库内文档 / 数据**

- [`docs/modules/DEEP_PLAN.md`](../DEEP_PLAN.md) §2–§4（档案结构、子 Agent 规则）
- `data/reports/schema_reference.json` → `TWeaponManagerModuleDescriptor`（used/total、类型、样例）
- [`docs/modules/01-weapons.md`](../01-weapons.md)（前轮浅层分析；本轮逐项复核，结论大体一致，旧“按炮塔索引”一句已在其后文改正）
- [`docs/modules/00-overview.md`](../00-overview.md)（全库不变量 / T-34 速查）
- [`docs/NDF_WEAPONS.md`](../../NDF_WEAPONS.md) §2.1、§5.2（用户逐项核对的卡片弹数公式；§2.1 的“按炮塔索引”为旧说，本档案已订正）
- [`docs/UNIT_AUTHORING_GUIDE.md`](../../UNIT_AUTHORING_GUIDE.md) §3.4 武器链
- [`docs/NDF_DATA_GRAMMAR.md`](../../NDF_DATA_GRAMMAR.md)（Modules / TModuleSelector / ObjectReference 语法）
- [`docs/UNIT_SCHEMA.md`](../../UNIT_SCHEMA.md)（TWeaponManagerModuleDescriptor、TAirplaneConstantesModernWarfareDescriptor）

**社区资料（archive 内）**

- [`mounts-loadouts.md`](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md)：`SalvoStockIndex` 选共享池、`SalvoStockIndex_ForInterface` 是 counter alias / -1 hides、`Salves` 是 pool stock
- [`weapons.md`](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md)：`salvoPeriod = (NbTirParSalves−1)×TempsEntreDeuxTirs + TempsEntreDeuxSalves`、显示 RPM 公式
- [`DATA_MODEL.md`](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) §4（`Salves[29]` / 四种炮塔）
- [`FPV.md`](../../../archive/research/rd_mod-src/development/docs/FPV.md) §原生调查证据 L88–105：`0xDA3490` / `0xDAF890` / `0xDAF8F0` / 库存数组 `+0xc4`
- [`live.h`](../../../archive/research/rd_mod-src/development/tools/runtime/fpv/live.h) L79–106、L134–147：WeaponManager vtable `0x19bf3a8`、`+0xc4/+0xc8`、`0x50` 记录、`+0x18` 容量、`0xDA3570` cost
- [`model.py`](../../../archive/research/rd_mod-src/development/tools/editor/model.py) L352–359：社区编辑器把 ForInterface 缺省写成 stock slot（与本库 10 例冲突）
- [`missile.md`](../../../archive/research/rd_mod-src/missile.md) L891–895：只确认 main salvo 标记“标记主要库存”，**不能**宣称等同 Fire Pos 优先级
- [`NOTES.md`（2026-12-06 ztz100-smoke-restore）](../../../archive/research/rd_mod-src/development/logs/2026-12-06/ztz100-smoke-restore/NOTES.md)：45 个 iface=-1 先例、界面组/库存组差异
- [`NOTES.md`（2026-12-05 controller-restore-repair）](../../../archive/research/rd_mod-src/development/logs/2026-12-05/controller-restore-repair/NOTES.md)：Perry #74158（stock3 / iface-1）的例子

**外部（web，已抓取对照）**

- [WARNO Data Dictionary — dreamfarer/WARNO-DATA](https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary)（镜像：[github-wiki-see](https://github-wiki-see.page/m/dreamfarer/WARNO-DATA/wiki/Data-Dictionary)）：`Salves` = ammunition pools；`SalvoStockIndex` 选池且 AP/HE 可同池；`HasMainSalvo` / `SalvoIsMainSalvo` = 飞机主齐射池打空 → evac winchester
- [ResidentMario/wargame-data](https://github.com/ResidentMario/wargame-data)：WGRD 数据导出的 README，称 `Salves` / `SalvoIsMainSalvo` “included in the export in error, and may be safely ignored”。这说明社区对该字段用途也有分歧（“可忽略”只对数据导出成立，不能否定游戏内逻辑）

**本轮重算（只读脚本，`%TEMP%`）**：`wm_stats.py` / `wm_stats2.py` / `wm_stats3.py` / `wm_stats4.py` + 数段一次性统计（未写回数据）。所有数字可用 `core/ndf_explore.py` 复核。

---

## 8. 未知项与旧文档订正

### 8.1 还没钉死的

1. **ForInterface 缺省**：数据偏向“缺省 = 显示组 0”（10/10 同弹第二挂载），但无源码 / 实机；社区编辑器按“缺省 = stock”处理。组号为什么不连续（{0,2,3} 有 137 个）也不明白。→ WM-T3C。
2. **主齐射字段的消费者**：WARNO 字典 + WGRD `EvacWinchesterToutesLesArmesPrincipales=True` 支持飞机语义；WGRD 却也在 43 艘舰上写（18 个海军单位 / 6 架飞机没写）。舰船是相同逻辑、UI 标志，还是遗留数据？未实机。
3. **两个原版异常**（F4J #45923、Mig25P #46538）：位号与库存槽不一致，是笔误还是引擎另有解释（比如 1 基）？若按 0 基严格消费，F4J 的位 1 指向 `Salves[1]=-1`、Mig25P 的位 3 指向 `Salves[3]=-1`，实际是否为 bug 未知。
4. **共享池的记账细节**：同池不同弹种共用基数时，卡面两行是各显示 38 还是合计 38？`0xDA3490` 返回记录 `+0/+4/+8` 三桶之和、`+0x18` 为 cost 单位总容量（`live.h`）；三桶是否对应齐射/弹种分类、每发如何按 cost 扣，未确认。注意 `docs/NDF_WEAPONS.md` 的 T-80 公式是单弹种。
5. **29 槽边界**：原版只用 0–13，14–28 恒 -1。29 是固定数组（schema）但引擎是否真支持槽 14–28 未知（WM-T7）；`Salves=400` 的语义、-1 在运行期是否也生成记录未知。
6. **24 个 Flight/Naval 单位没有 HasMainSalvo**：6 架固定翼 + 18 个海军（10 舰 + 8 舰载直升机）是有意（无主武器 / 直升机不撤离）还是遗漏？数据不能判定。
7. **`Saves`**：全库无此声明属性；任务消息里可能是 `Salves` 的笔误（或口误）。若另有所指请 lead 澄清。
8. **`_ShortDatabaseName` / `ControllerName` 的引擎用途边界**：前者 2,008/2,008 唯一且与单位 debug 名对应，但没有任何指针指向它，推测只是标识/调试名；后者只验证到 selector/manager 一致 + 2,008 个 selector 共用 filter #34410。本轮没有源码级的消费点证据。

### 8.2 旧文档订正清单

| 旧说法 | 订正 | 依据 |
|---|---|---|
| `docs/NDF_WEAPONS.md` §2.1 “`Salves[29]` ← 按炮塔索引” | 错：按挂载 `SalvoStockIndex` 选池（缺省 0）；只有 T-34 这样顺序恰好相同的样本看似按炮塔 | 本轮 4,986 挂载全量；A-10 #45197、T-34 #41579；01-weapons 也已改口 |
| `01-weapons.md` 概览“TurretDescriptorList 三种炮塔类型” | 实为 **四种**：TwoAxis 1,874、Unit 807、Infanterie 744、**Bombardier 94** | 本轮直接统计目标类；`DATA_MODEL.md` 也写 4 种 |
| `01-weapons.md` “88 个挂载与库存索引不同” | = 78 个**显式**不同（45 个 -1 + 33 个正数改号）+ 10 个 stock≠0 但 iface 未写；与 `TMountedWeaponDescriptor` 档案一致 | 本轮交叉表；旧 88 的来源拆解 |
| `01-weapons.md` “`HasMainSalvo` 与 `SalvoIsMainSalvo` 有 True 完全一致” | 正确（301 = 301）；补：只在 258 固定翼 + 43 舰上，且 `SalvoIsMainSalvo` 的 True 位号不是炮塔位 | 本轮一致性；WARNO 字典 + 全局 Evac 常量 |
| `01-weapons.md` “`Salves` 正值众数 10(495)、4(451)、1(441)” | 正确；另 20 与 6 同为 365、2 为 300；正值 61 种、最大 400 | 本轮重算 |
| `schema_reference` 的 `Salves` 含义“各武器备弹/连发数（按 SalvoStockIndex 取）” | 方向正确但不完整：是**共享**池（同池挂载一起消耗），数值是基数；索引缺省=0 | 本轮统计 + Toolkit mounts-loadouts.md |

---

*本档案与 `data/modules/deep/TWeaponManagerModuleDescriptor.json` 同步生成；所有实验均为 `not_run`，需 lead 的统一测试通道执行。*
