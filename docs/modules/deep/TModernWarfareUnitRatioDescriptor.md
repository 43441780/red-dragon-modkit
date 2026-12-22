# TModernWarfareUnitRatioDescriptor — 现代战争单位比率描述符（单位信息面板色阶阈值表）深度档案

> 类 `TModernWarfareUnitRatioDescriptor` · **1 实例 `#115160`（class_id 323、top-level）** · **11 个声明属性**（10 个 `List<Float32>` + 1 个 `Float32`，共 47 个 float 标量） · **ObjectReference 出 0 / 入 0** · **无 EXPR 导出** · 11 个历史层逐值相同 · 状态 `needs_test`（静态深挖完成，8 条实机实验规格待 lead 统一测试通道）
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 30,258 top-level；2026-12-22 只读重算）；EXE：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B，SHA-256 `fe70e785…82ecde`；只读字符串扫描 + capstone 反汇编，未改 EXE、未启动游戏）。
> 机器可读档案：[data/modules/deep/TModernWarfareUnitRatioDescriptor.json](../../../data/modules/deep/TModernWarfareUnitRatioDescriptor.json)（本文件是它的展开版）。
> 图例：✅ = 本轮从 NDF / EXE 直接统计或反汇编（确定）；🔎 = 静态反汇编推断（未实机）；❓ = 未验证。

---

## 0. 核心结论（TL;DR）

1. **它是什么**：Wargame2 座舱（`UIWargame2Cockpit`）**单位信息面板**用的一张**全局颜色分档阈值表**，不是可挂载模块。11 个字段全部是 `*ColorStep`（数值→颜色档的阈值）、`JaugeColorStep*`（量表分段）和 `MaxAccuracyRatio`。既有理解里的 "UnitRatio（单位比率）" 在这里是指**把单位统计量折成 UI 颜色等级**的阈值，而不是兵种比例或伤害倍率。 🔎
2. **只有一份、纯叶子**：`#115160` 是全库唯一实例，11/11 属性填满，**0 条 ObjectReference 入边、0 条出边**，**无 EXPR 导出**；TOP0 里 `top=True`。对象图里谁都到不了它；它是靠 EXE 的 `Eugen::Meta::TSingleton<TModernWarfareUnitRatioDescriptor>` 类注册被创建的，全局实例指针 `[0x0204CF8C]`。 ✅
3. **它做什么（EXE 静态证据）**：8 个颜色查找函数把面板统计值换成颜色序号 —— `Strength`←`StrengthColorStep`、`SIZE`←`SizeColorStep`、`OPTICS`←`OptiqueSolColorStep`、`OPTICSSEA`←`OptiqueBoatColorStep`、`DETECAIR`←`OptiqueAirColorStep`、`RATETURN`←`RateOfTurnColorStep`、`TMOVETGT`←`TimeOverTargetColorStep`、`DISCRET`←`DiscretionColorStep`。调用方集中在单位信息行构造器 `0x11EA…–0x11EB…`。 🔎
4. **Jauge 两列**：`JaugeColorStepUnitInfo` 被 `TJauge`（`TJauge@UIWargame2Cockpit@Wargame@Eugen`）的构造器 `0x1176500` 整个向量拷入 `this+0x2A0`；`JaugeColorStepScore` 走 `0x1189959 → 0x117B370` 也被拷入 `TJauge+0x2A0`。它们是 **0..1 比例**的分段阈值（3 档 → 4 段颜色）。 🔎
5. **`MaxAccuracyRatio=0.65` 的消费者没找到**：只有属性注册（offset `0xDC`，float traits）；5 个单例消费点都没有直接读它。可能是反射式 UI 绑定、也可能当前版本未用。 ❓
6. **典型的「同库对照」**：`OptiqueSolColorStep` 的 6 个值 `[40,60,80,120,170,220]` 与 `TScannerConfigurationDescriptor.OpticalStrength` 的 6 个 distinct 值**逐个相同**（78 个非空值：40×5、60×21、80×17、120×19、170×11、220×5）；`OptiqueBoatColorStep` 是同一份列表（原版如此，不是抄错）。`OptiqueAirColorStep` 则不匹配 `OpticalStrengthAltitude` 的 12 个 distinct 值。 ✅
7. **怎么改**：只在表编辑器的 `others` 里改 `#115160`（`TableStore.set_cell`），List 写成 JSON 数组文本；**只影响颜色、不影响数字或战斗**。**单例全局**（改一个 = 所有单位同名字段换色），没有第二个实例可 clone 隔离；**RateOfTurnColorStep 是唯一降序数组**，别排序。改前先备份。 ✅
8. **不是 T-34 的东西**：`Unit_T34_85M #19914` 的 295 对象闭包 0 命中，`data/editor/project.json` 0 命中；任何单位都引用不到它（0 入边）。 ✅

---

## 1. 它是什么、在哪（数据面）

| 项 | 值 | 证据 |
|---|---|---|
| class_id / 类名 | **323** / `TModernWarfareUnitRatioDescriptor` | `n.classes.index(...)`；schema_reference 一致 |
| 实例 | **1**，id **115160**，`top=True`，OBJE 解压后 offset **17391311** | 回库 |
| 声明属性 | **11**（1759–1769），全部 1/1 填充 | schema_reference；回库 |
| 类型 | `List<Float32>` ×10（长度 3/4/5/6）+ `Float32` ×1 | 回库；列表子项 type 均为 5=F32 |
| float 标量总数 | **47**（4+5+6+6+6+6+4+4+3+3 + 1） | 回库 |
| 出 / 入 ObjectReference | **0 / 0** | 全 126,019 对象递归扫 List / MapList / Map；按 id 115160 与 class_id 323 都 0 |
| EXPR 导出 | **无**（全树 15,874 条路径里没有 115160） | EXPR ReferenceTree |
| 前后邻居 | `#115159 TWargameShowRoomLogicIATo3D` → **#115160** → `#115161 TModernWarfareExperienceLevelDescriptor` | 对象 id 顺序 |
| 编辑器 | `others` / 表名「现代战争单位比率描述符」/ 1 行；`data/editor/project.json` **0** 命中 | TableStore / project |
| T-34 闭包 | 295 对象，**0** 命中 | BFS(`Unit_T34_85M #19914`) |
| 全 VFS | 12,093 个 `.ndfbin` 全解析（0 失败），仅 `pc\ndf\patchable\gfx\everything.ndfbin` 含本类，1 实例 | `core/game_data.py` + `ndf.Ndf` |
| 名称冲突 | 11 个属性名在 1,996 个属性名中**各只出现一次**（无同名兄弟类） | 回库统计 |

**它不是模块**：没有 `ControllerName`，没有 `_ShortDatabaseName` / `ClassNameForDebug`，没有 TModuleSelector / Modules / TActionCall 指向它。11 个字段都是普通 `Float32` 或 `List<Float32>`（不是引用、不是 map）。
它同样**不出现在任何单位的引用链里**：全库 0 条 OREF 入边意味着无法从单位/选择器/模块寻址。要打开它只能走「表编辑器 → others」或直接对象 id 115160（例 `python core/ndf_explore.py object 115160`）。

### 1.1 属性顺序（PROP id 顺序，按内存 offset 升序）

`1759 StrengthColorStep` → `1760 SizeColorStep` → `1761 DiscretionColorStep` → `1762 OptiqueSolColorStep` → `1763 OptiqueAirColorStep` → `1764 MaxAccuracyRatio` → `1765 OptiqueBoatColorStep` → `1766 TimeOverTargetColorStep` → `1767 RateOfTurnColorStep` → `1768 JaugeColorStepUnitInfo` → `1769 JaugeColorStepScore`。

> ⚠ EXE 属性注册函数 `0x135D0B0` 的登记次序与 PROP id 不同（`MaxAccuracyRatio` 在 `OptiqueBoatColorStep` 之前被 push），所以千万别拿「注册次序=属性 id 次序」去推理。按 offset：Strength 0x5C、Size 0x6C、Discretion 0x7C、OptiqueSol 0x8C、OptiqueAir 0x9C、OptiqueBoat 0xAC、TimeOverTarget 0xBC、RateOfTurn 0xCC、MaxAccuracyRatio 0xDC、JaugeUnitInfo 0xE0、JaugeScore 0xF0。

### 1.2 为什么叫 "UnitRatio"

类名是 `TModernWarfareUnitRatioDescriptor`（"现代战争单位比率描述符" 是 `zh_labels.json` 的直译）。实际字段里**没有**任何 ratio/百分比数值（除 `MaxAccuracyRatio` 0.65）。从 EXE 的用法看，它是 UI 上把「单位统计量 → 颜色档」的比率阈值表：字段名 `*ColorStep` 就说明用途；它服务的是单位信息面板（"unit info"）而不是游戏平衡。名字里的 "Ratio" 更接近「把数值折算成颜色档的比率/分档」而非「单位数量的比例」。 🔎

---

## 2. 11 个声明属性全表

> "偏移" = EXE 属性注册的 C++ 成员偏移；列表字段占 0x10 B，**begin 指针在 offset+0x8、count 在 offset+0xC**（见 §4.2 内存布局）。
> 值列的 Float32 尾差是 IEEE754 必然（0.1→0.10000000149…），写 `0.1` 即可；比较别用 `==`。

| # | prop id | 字段 | 类型 / 长度 | EXE offset | 值（唯一实例 #115160） | 查找函数 | UI 标签 |
|---:|---:|---|---|---:|---|---|---|
| 1 | 1759 | `StrengthColorStep` | List&lt;Float32&gt; [4] | 0x5C | `[1.0, 5.0, 10.0, 15.0]` | 0x135CC70 (+调用方 +1/clamp) | HSTRENGTH/TSTRENGTH/STRENGTH |
| 2 | 1760 | `SizeColorStep` | List&lt;Float32&gt; [5] | 0x6C | `[-0.1, -0.05, 0.0, 0.05, 0.1]` | 0x135CC20 | HSIZE/TSIZE/SIZE |
| 3 | 1761 | `DiscretionColorStep` | List&lt;Float32&gt; [6] | 0x7C | `[0.5, 1.0, 1.5, 2.0, 2.5, 3.0]` | 0x135CAF0 | HDISCRET/TDISCRET/DISCRET |
| 4 | 1762 | `OptiqueSolColorStep` | List&lt;Float32&gt; [6] | 0x8C | `[40, 60, 80, 120, 170, 220]` | 0x135CBB0 | HOPTICS/TOPTICS/OPTICS |
| 5 | 1763 | `OptiqueAirColorStep` | List&lt;Float32&gt; [6] | 0x9C | `[20, 40, 80, 150, 300, 500]` | 0x135CB30 | HDETECAIR/TDETECAIR/DETECAIR |
| 6 | 1764 | `MaxAccuracyRatio` | Float32 | 0xDC | `0.6499999761581421`（0.65） | **未找到消费者** | — |
| 7 | 1765 | `OptiqueBoatColorStep` | List&lt;Float32&gt; [6] | 0xAC | `[40, 60, 80, 120, 170, 220]` | 0x135CB70 | HOPTICSSEA/TOPTICSSEA/OPTICSSEA |
| 8 | 1766 | `TimeOverTargetColorStep` | List&lt;Float32&gt; [4] | 0xBC | `[60, 70, 80, 90]` | 0x135CCA0 | HTMOVETGT/TTMOVETGT/TMOVETGT |
| 9 | 1767 | `RateOfTurnColorStep` | List&lt;Float32&gt; [4] | 0xCC | `[700, 400, 200, 100]` **降序** | 0x135CBF0 | HRATETURN/TRATETURN/RATETURN |
| 10 | 1768 | `JaugeColorStepUnitInfo` | List&lt;Float32&gt; [3] | 0xE0 | `[0.3, 0.5, 0.7]` | 无查找函数，TJauge 拷贝 | —（量表） |
| 11 | 1769 | `JaugeColorStepScore` | List&lt;Float32&gt; [3] | 0xF0 | `[0.4, 0.6, 0.8]` | 无查找函数，TJauge 拷贝 | —（量表） |

**完整 float32 位**（写入/比较用；小端字节）：
`StrengthColorStep` `0000803f 0000a040 00002041 00007041`；`SizeColorStep` `cdccccbd cdcc4cbd 00000000 cdcc4c3d cdcccc3d`；`DiscretionColorStep` `0000003f 0000803f 0000c03f 00000040 00002040 00004040`；`OptiqueSolColorStep` `00002042 00007042 0000a042 0000f042 00002a43 00005c43`；`OptiqueAirColorStep` `0000a041 00002042 0000a042 00001643 00009643 0000fa43`；`MaxAccuracyRatio` `3f262666`；`OptiqueBoatColorStep` 同 Sol；`TimeOverTargetColorStep` `00007042 00008c42 0000a042 0000b442`；`RateOfTurnColorStep` `00002f44 0000c843 00004843 0000c842`；`JaugeColorStepUnitInfo` `9a99993e 0000003f 3333333f`；`JaugeColorStepScore` `cdcccc3e 9a99193f cdcc4c3f`。

### 2.1 每个字段的一句话语义（按 EXE 使用）

- **Strength / Size / Discretion / OptiqueSol / OptiqueAir / OptiqueBoat / TimeOverTarget / RateOfTurn**：单位信息面板对应行的**颜色分档边界**；查找函数把输入的统计量变成颜色序号（0..5 等），再由 UI 映射成具体颜色。阈值本身不改变面板显示的数字（数字来自别处的 evaluable）。 🔎
- **JaugeColorStepUnitInfo / JaugeColorStepScore**：**量表**（`TJauge`，一种带边框的进度条/量表 UI 控件）的分段颜色阈值，取值在 0..1 之间；UnitInfo 版供单位信息量表、Score 版供分数/得分量表。 🔎
- **MaxAccuracyRatio**：语意「最大命中率比率」0.65；与命中率/精度颜色的归一化有关的最可能候选，但静态没找到读取点。 ❓

---

## 3. 颜色查找的精确语义（EXE 静态反汇编）

方法都挂在单例对象上（`this` = `[0x204CF8C]`，即 `TModernWarfareUnitRatioDescriptor`），参数在 `[esp+4]`（float），返回 `eax` 颜色下标。下面的「阈值」指 `this` 对应字段（通过 offset+0x8 的 begin 和 offset+0xC 的 count 访问；阈值是 float32）。

| 字段 | 查找函数 VA | 算法（汇编还原） | 调用方得到的色号 / 分桶 |
|---|---:|---|---|
| `StrengthColorStep` | **0x135CC70** | `eax = 第一个 t>v 的下标`（若全 ≤v，`eax = count = 4`） | 调用方 `0x11EABE1` 做 `eax+1` 后 clamp 到 4：**v<1→1；1≤v<5→2；5≤v<10→3；v≥10→4**。阈值 15 在这条调用里永远到不了。 |
| `SizeColorStep` | **0x135CC20** | `v ≤ t0 → 0`；否则循环 `i=1..3`，**只在 v 精确等于 t[i] 时返回 i**（`ucomiss v,t; lahf; test ah,0x44; jnp`）；其余返回 count-1 = 4 | `0x11EACB8`；调用方同样 +1/clamp。**这是等值匹配，不是连续区间**；连续值几乎总落末档。❓需实测（URD-T3）。 |
| `DiscretionColorStep` | **0x135CAF0** | 第一个 `t ≥ v` 的下标（无则 count-1=5） | `0x11EB789` 查跳转表 `0x11EC06C`，把 0..6 映射为 **[1,1,2,3,3,4,0]**：v<1.0→1；[1,1.5)→2；[1.5,2)→3；[2,2.5)→3；[2.5,3)→4；≥3→4。 |
| `OptiqueSolColorStep` | **0x135CBB0** | 第一个 `t ≥ v` 的下标（无则 5） | `0x11EAEC7` / `0x11EB040` 直接用返回值：v≤40→0、≤60→1、≤80→2、≤120→3、≤170→4、≤220→5、>220→5。 |
| `OptiqueAirColorStep` | **0x135CB30** | 第一个 `t ≥ v` 的下标（无则 5） | `0x11EAF57`（带跳表 `0x11EC050`）/ `0x11EB17A`。 |
| `OptiqueBoatColorStep` | **0x135CB70** | 第一个 `t ≥ v` 的下标（无则 5） | `0x11EB0DD` 直接用（同 Sol 列表）。 |
| `TimeOverTargetColorStep` | **0x135CCA0** | 第一个 `t ≥ v` 的下标（无则 3） | `0x11EBA07` +1 后 clamp 到 4：≤60→1、≤70→2、≤80→3、>80→4。 |
| `RateOfTurnColorStep` | **0x135CBF0** | **第一个 `v ≥ t` 的下标**（阈值降序 700/400/200/100；无则 3） | `0x11EB536` +1/clamp：v≥700→1；400≤v<700→2；200≤v<400→3；100≤v<200→4；v<100→4。 |
| `JaugeColorStepUnitInfo` / `JaugeColorStepScore` | —（无查找） | 由 `TJauge` 拷贝后在 TJauge 其它方法中使用（本次未继续追） | 3 个阈值 → 4 段颜色（0..1 比例）。 |

> 所有查找函数都用 `count = [this+offset+0xC]` 的循环上限；`count==0` 时会 `lea eax,[edx-1]` → 返回 -1。这是不要清空 List 的原因（未实测崩不崩）。❓

**从这些算法可直接推出的操作要点**：
- 升序是默认；`RateOfTurnColorStep` 单独是**降序**（高值=好=小下标 → 调用方 +1 之后色号小？注意：+1 之后 1..4，1 是最小色号，具体哪个颜色是"好"由 UI 调色板决定，本类不做解释）。
- `StrengthColorStep` 15 无作用（clamp 4：≥10 已到顶）。
- `SizeColorStep` 的「等值」语义要先验证；不能按连续阈值来设计。
- 调用方在 `0x11EA…/0x11EB…` 里用的都是固定 `0x1A0F…` 的字符串标签（H/T/无前缀 三份：标题、tooltip、行名）；这些是 UI 标签，不是本类字段。

---

## 4. 谁读它：EXE 静态消费者

### 4.1 单例是怎么出现的

| 步骤 | 证据（VA） |
|---|---|
| RTTI 类型名 | `.?AVTModernWarfareUnitRatioDescriptor@Eugen@@` → re_rtti.txt L14074，VA `0x01FAAC24`（Eugen 命名空间，不是 IA） |
| 单例 | `.?AV?$TSingleton@VTModernWarfareUnitRatioDescriptor@Eugen@@$0A@@Meta@Eugen@@` → L14075，VA `0x01FAAC60`；类层级 9 个基类，含 `TSingletonBase` |
| vtable / COL | vtable first entry `0x01A22698`；COL `0x01C44F18`；type descriptor `0x01FAAC1C` |
| TClass 元数据访问器（非实例 getter） | `0x135C820`：首次调用时 `new(0xAC)` 建 TClass，登记工厂 `0x135CDE0`、类名 `0x1A226C8`、对象大小 `0x108`；类名字符串在 `0x135C886` 被 push |
| 工厂 / 构造器 | 工厂 `0x135CDE0`：`new(0x108)` → 构造器 `0x135BA00` |
| 全局实例指针 | `[0x0204CF8C]`；构造器在 **0x135BA5E** 写入 `this` |
| 析构 | 两条清理路径 `0x135C07A..0x135C099` / `0x135C45C..0x135C47B` 把 `[0x0204CF8C]` 清零（不是消费者） |
| 属性注册 | 函数 `0x135D0B0`：逐属性 `push offset, push 0, push name_va`；List 用 traits ctor `0x545060`，float 用 `0x544860`；`call 0x5658A0` 登记。11 行见 §4.2 |

全 `.text` 原始扫描 32-bit 立即数 `0x0204CF8C`：**10 处** = 5 个消费函数 + 1 个构造器写 + 2 组各 2 处的析构清零。无其它读取点（所以「直接 C++ 读字段」的消费者数就是 5 个函数；`MaxAccuracyRatio` 不在其中）。

### 4.2 11 个属性的注册（offset → 名字 → 类型）

`0x135D0B0` 的 push 顺序（注意与 prop id 不同）：

| 注册顺序 | offset | 属性名 | name VA | traits ctor | 类型 |
|---:|---:|---|---|---|---|
| 1 | 0x5C | StrengthColorStep | 0x1A226EC | 0x545060 | List |
| 2 | 0x6C | SizeColorStep | 0x1A22700 | 0x545060 | List |
| 3 | 0x7C | DiscretionColorStep | 0x1A22710 | 0x545060 | List |
| 4 | 0x8C | OptiqueSolColorStep | 0x1A22724 | 0x545060 | List |
| 5 | 0x9C | OptiqueAirColorStep | 0x1A22738 | 0x545060 | List |
| 6 | 0xDC | **MaxAccuracyRatio** | 0x1A2274C | **0x544860** | Float32 |
| 7 | 0xAC | OptiqueBoatColorStep | 0x1A22760 | 0x545060 | List |
| 8 | 0xBC | TimeOverTargetColorStep | 0x1A22778 | 0x545060 | List |
| 9 | 0xCC | RateOfTurnColorStep | 0x1A22790 | 0x545060 | List |
| 10 | 0xE0 | JaugeColorStepUnitInfo | 0x1A227A4 | 0x545060 | List |
| 11 | 0xF0 | JaugeColorStepScore | 0x1A227BC | 0x545060 | List |

**列表内存布局**：每个 List 字段占 0x10 B；构造器把 `+0` 清 0、`+8`（begin 指针）清 0、`+0xC`（count）清 0（`+4` 不动）；列表数据是 float32 连续数组。例：Strength 的 begin=`+0x64`、count=`+0x68`；JaugeUnitInfo begin=`+0xE8`、count=`+0xEC`；JaugeScore begin=`+0xF8`、count=`+0xFC`。读写列表时工具按 (begin,count) 走；改长度=改 count 与重新分配数组（不建议手改二进制）。

### 4.3 5 个消费函数

| VA | 所在（识别） | 读什么 | 备注 |
|---:|---|---|---|
| `0xC2C61B` | `0xC2C3C0` 起的方法（单位统计/评价值回调） | `desc+0x1C`（map/表）、`desc+0x54/+0x58`（min/max 缓存，**写**）、`desc+0x100/+0x104`（min/max 缓存，**写**） | 不调用 8 个查找函数；它把本类当共享缓存对象。代码里还有 `A` / `Erreur` 的日志字符串。 |
| `0x1176695` | **`TJauge::TJauge`（0x1176500）** | `JaugeColorStepUnitInfo`：`[desc+0xE8]` begin、`[desc+0xEC]` count → 拷进 `this+0x2A0` | TJauge 的 RTTI = `TJauge@UIWargame2Cockpit@Wargame@Eugen`（COL `0x1C1E32C`） |
| `0x1189959` | `0x11898C0` 的函数（配置 TJauge 的路径） | `JaugeColorStepScore`：把 `desc+0xF0`（包装指针）传给 `TJauge` 方法 `0x117B370`；后者 `[eax+8]`=begin、`[eax+0xC]`=count，拷到 `TJauge+0x2A0` | 与上一条共用 `+0x2A0` 槽，但入口不同 |
| `0x11EAB6F` | `0x11EAA66…` 单位信息行构造器 | 通过 8 个 lookup 方法读 8 个 ColorStep 字段 | 标签 STRENGTH/SIZE/OPTICS/OPTICSSEA/DETECAIR/RATETURN/TMOVETGT/DISCRET；另外还有 TRAINING、BOATCIWS、SPEEDON、ACCURACY 行（ACCURACY 由别的 evaluable ×100 得到，不读 MaxAccuracyRatio） |
| `0x11EC3FD` | `0x11EC3BE` 起的路径（单位统计/评价值） | `desc+0x1C` map、`desc+0x54/+0x58`、`desc+0x100/+0x104`（**读**） | 与 `0xC2C61B` 同一组缓存的读侧 |

**8 个 lookup 的调用点（都在单位信息行构造器里）**：

| VA | lookup | 字段 | 标签（H/T/无前缀 三份字符串） |
|---:|---:|---|---|
| 0x11EABE1 | 0x135CC70 | StrengthColorStep | HSTRENGTH 0x1A0FB4C / TSTRENGTH 0x1A0FB58 / STRENGTH 0x1A0FB64 |
| 0x11EACB8 | 0x135CC20 | SizeColorStep | HSIZE 0x1A0FB84 / TSIZE 0x1A0FB8C / SIZE 0x1A0FB94 |
| 0x11EAEC7, 0x11EB040 | 0x135CBB0 | OptiqueSolColorStep | HOPTICS 0x1A0FB9C / TOPTICS 0x1A0FBA4 / OPTICS 0x1A0FBAC |
| 0x11EAF57, 0x11EB17A | 0x135CB30 | OptiqueAirColorStep | HDETECAIR 0x1A0FBD8 / TDETECAIR 0x1A0FBE4 / DETECAIR 0x1A0FBF0 |
| 0x11EB0DD | 0x135CB70 | OptiqueBoatColorStep | HOPTICSSEA 0x1A0FBB4 / TOPTICSSEA 0x1A0FBC0 / OPTICSSEA 0x1A0FBCC |
| 0x11EB536 | 0x135CBF0 | RateOfTurnColorStep | HRATETURN 0x1A0FC44 / TRATETURN 0x1A0FC50 / RATETURN 0x1A0FC5C |
| 0x11EB789 | 0x135CAF0 | DiscretionColorStep | HDISCRET 0x1A0FCAC / TDISCRET 0x1A0FCB8 / DISCRET 0x1A0FCC4 |
| 0x11EBA07 | 0x135CCA0 | TimeOverTargetColorStep | HTMOVETGT 0x1A0FD1C / TTMOVETGT 0x1A0FD28 / TMOVETGT 0x1A0FD34 |

> 标签的 "H/T/无前缀" 分别应该是 Hint/Tooltip/行名（同一行同时要三份文本）；`H` 和 `T` 的英文语义是推断。字符串在 `.rdata` 连续区（VA 0x1A0FB4C 起）。此外 `HBOATCIWS` 0x1A0FC68、`HSPEEDON` 0x1A0FC8C、`HTRAINING` 0x1A0FC2C、`ACCURACY` 0x1A0FA8C 也在这个函数里，但不对应本类字段。

### 4.4 颜色号 → 真正的颜色？

**不在本类**：11 个字段只有阈值，没有 Color32/Color128 调色板、没有颜色表。查找函数只返回下标（0..5 / 1..4 等），调色板应在 UI 代码/贴图或其它资源里（未定位）。所以改阈值能改「哪一档」，但「每档是什么色」不在这里。 ❓

---

## 5. 运行时隐藏字段（不是 NDF 属性，不能从表编辑器改）

类对象大小 `0x108`（264 B），而属性只覆盖到 `0xF0` 的列表（0x100）。构造器还初始化了 4 个 **-1.0f（0xBF800000）** 的 float，并在静态反汇编里看到消费函数更新/读取它们：

| offset | 初值 | 静态证据 | 解释（推断） |
|---:|---|---|---|
| `0x54` | -1.0f | `0xC2C8DD..0xC2C911` 读/写；`0x11ECA52` 读 | 与 0x58 成对的 **min/max** 缓存；更新源 x = `[obj+0x9C]`，条件 `[obj+0xF1]==0` 且 `[obj+0xEC]!=4` |
| `0x58` | -1.0f | 同上（成对） | max 缓存 |
| `0x100` | -1.0f | `0xC2CA39..0xC2CA8D` 读/写；`0x11ECF54` 读 | 成对 min/max；更新源 x = `(eax-0x22)*[obj+0xAC]`，其中 `eax=[obj+0xE8] ∈ [0x22,0x40]` |
| `0x104` | -1.0f | 同上 | max 缓存 |

它们**不在 NDF 对象记录里**（schema_reference 没这 4 项），是运行时扫描单位时填的缓存。`-1` 是「未初始化」哨兵；`ucomiss + lahf` 的比较逻辑就是拿 -1 做“尚未有值”。每次重进/重新加载时重新累积。修改它们没有意义（会重算）；写 NDF 时不要试图加这 4 个属性（NDF 的类声明没有它们）。 🔎

> 为什么 singleton 需要 min/max 缓存：这是一张全局表，UI 的「索引颜色」需要一个全库可比的范围；两个成对缓存就是两类比值在扫描单位时积累的极值。具体量（0x54 的量与 0x100 的量）没有追到最终语义——见 open questions。

---

## 6. 怎么用 / 怎么改

### 6.1 打开

- 表编辑器 → `others` → `TModernWarfareUnitRatioDescriptor`（中文「现代战争单位比率描述符」），唯一一行 `#115160`。
- 或代码：`python core\ndf_explore.py object 115160`；`TableStore().row_detail(115160)` 看全列。
- `/unit` 对象页：**不适用**（它不是任何 Modules / ObjectReference 的子对象；从单位页钻不进去）。

### 6.2 改

```python
# 概念示例（本轮没有执行任何写入）
from table_store import TableStore
ts = TableStore()
ts.set_cell(115160, "StrengthColorStep", "[1, 5, 10, 15]")   # List → JSON 数组文本
ts.set_cell(115160, "MaxAccuracyRatio", "0.65")               # Float32 → 数字文本
# 之后走现有写回通道保存/打包 everything.ndfbin（不是本档做的）
```

- **改前备份** `data/ndf/everything.ndfbin`（或按 lead 的统一备份/回滚流程）。
- `List` 的文本必须是 **JSON float 数组**（`[1, 5, 10, 15]`）；`Float32` 直接写数字。
- 列表长度可改（运行时按 count 循环），但调用方假设的档数有限（§7），不要随意扩。
- **不存在 clone/隔离的办法**：全库只有 1 实例，而且引擎用的是类名 TSingleton。想「只让某个单位换色」做不到。

### 6.3 会改什么 / 不会改什么

- 会改：单位信息面板对应行、两个量表（TJauge）的**颜色档**（以及可能被反射读 UI 的精度条）。
- 不会改：显示的数字、实际命中率/光学/隐蔽/强度/速度、战斗结果、AI、任何游戏平衡。改阈值只改「第几档颜色」。

---

## 7. 坑（改前先读）

1. **不是模块**：不要往 `/unit` 的 Modules 里加；无 ControllerName、无槽名；0 入边、0 EXPR。
2. **全局单例**：全库只有 `#115160` 一个实例；改它 = 所有单位同名字段的颜色一起变。没有第二个对象可 clone。
3. **只改颜色不改数字**：名字带 ColorStep。数字来自 `TModernWarfareUnitDescriptorResource` 的 evaluables / `TScannerConfigurationDescriptor` 等。
4. **别写 65 当 0.65**；Jauge 也是 0..1（0.3 不是 30）。float32 有尾差，比较用容差。
5. **顺序**：只有 `RateOfTurnColorStep` 是降序 `[700,400,200,100]`；其余原版升序。查找是 `first ≥ v` / `count ≤ v`。
6. **`StrengthColorStep` 的 15 是死值**：调用方 `0x11EABE1` 是 `+1` 后 clamp 到 4，≥10 已是最高档；要动最高档边界改 10。
7. **`SizeColorStep` 的相等语义**：0x135CC20 是 `v<=t0→0; v==t[i]→i; else→last`；连续值几乎总落 4。别按常规阈值去调（先实测 URD-T3）。
8. **不要清空 List**：count=0 时 lookup 返回 -1，caller+1→0（或可能越界读，未测）。不要删元素/改成非 float。
9. **长度限制**：Discretion 调用方 `switch` 是 0..6；三列 Optique 直接用 0..5；原版长度 3/4/5/6。扩到 >6 未验证。
10. **拼写是法语 Optique**（OptiqueSol/Air/Boat），不是 OpticalStrengthColorStep；表编辑器按 Optical 搜不到。
11. **四个 -1.0f 隐藏缓存**（+0x54/+0x58、+0x100/+0x104）不是 NDF 属性，表里改不到；每次运行重算。
12. **无 EXPR / 无 `_ShortDatabaseName`**：按名字路径/名字导出找不到它；只有类名注册表 + 对象 id 115160。
13. **`MaxAccuracyRatio` 是未闭环字段**：静态只知道 0.65 被注册；值对不对、有没有用，需 URD-T6。
14. **本次未启动游戏**：所有 tests 都是 `not_run`；本文的 "会/不会改什么" 是静态推断。

---

## 8. 证据与复算

### 8.1 数据（回库）

- `schema_reference.json` → `TModernWarfareUnitRatioDescriptor`: `objects=1`；11 个 props 全部 `used=1/total=1`（fill 1.0）。
- `core.ndf.load('data/ndf/everything.ndfbin')`: 126,019 对象 / 375 类 / 30,258 top-level / 1,996 props / 16,219 TRAN。
  - `cid = n.classes.index('TModernWarfareUnitRatioDescriptor')` → **323**；
  - `[o.id for o in n.objects if o.class_id==cid]` → **[115160]**；`n.objects[115160].offset` = **17391311**；`top=True`。
  - `class_id 323` 对象 1 个；OBJECT 记录里 prop id 1759..1769，11/11；List 子项 type=5（Float32）。
- **OREF 0/0**：全对象递归（List、MapList 的 key/value、Map）按 target=115160 与 class_id=323 两种方式扫都是 0；#115160 自身发出的 OREF 也 0。
- **EXPR**：`n.section('EXPR')` 的 ReferenceTree（节点 `(u32 token, u32 oid, u32 child_count)`，子节点相对偏移在 node+12）遍历得 15,874 条唯一路径，**无 115160**（top-level 有 30,258 个，14,384 个无 EXPR）。
- **12,093 VFS `.ndfbin`**：`core.game_data.GameData()` 读 → `ndf.Ndf` 逐文件解析（0 失败）；只有 `pc\ndf\patchable\gfx\everything.ndfbin` 含本类（→ #115160）。
- **T-34 #19914 闭包**：295 对象，不含 115160（BFS）；`data/editor/project.json` 0 命中。
- **11 个历史层**（`data/orig/_ndfL_*.orig` → `core.edat.EdatContainer` → `everything.ndfbin`）：层/实例 id 对照 =
  `48574→104567`、`49125→104567`、`49964→104567`、`58710→109639`、`59095→109840`、`59638→109842`、`68335→109842`、`72352→109842`、`116084→109842`、`130278→115160`、`131544→115160`。**全部 11 字段逐值相同**（float32 位也相同）。

### 8.2 EXE（只读；全部 VA 以 image base 0x400000 计）

- 文件 `WarGame3.exe` 30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`（与 `data/orig/WarGame3.exe.orig` 相同）。
- RTTI：`re_rtti.txt` L14074/L14075（VA `0x01FAAC24` / `0x01FAAC60`）；vtable `0x01A22698`，COL `0x01C44F18`（`pTypeDescriptor=0x01FAAC1C`）。
- 类注册：TClass 元数据访问器 `0x135C820`；类名字符串 `0x1A226C8` 被 `0x135C886` push；工厂 `0x135CDE0`（`new(0x108)`）；构造 `0x135BA00`；`0x135BA5E` 写 `[0x0204CF8C]`。
- 属性注册 `0x135D0B0`：见 §4.2 全表（offset + name + traits ctor）。
- 8 个 lookup VA 和 5 个消费点见 §3、§4.3。
- 4 个隐藏 float 缓存见 §5。
- 原始扫描 `struct.pack('<I',0x204CF8C)` in `.text` → 10 处：`0xC2C61B`、`0x1176695`、`0x1189959`、`0x11EAB6F`、`0x11EC3FD`（消费）+ `0x135BA5E`（ctor 写）+ `0x135C07A`、`0x135C09B`、`0x135C45C`、`0x135C47D`（析构清零）。

### 8.3 最小复现脚本（%TEMP%，只读）

```python
import sys, struct
sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TModernWarfareUnitRatioDescriptor')          # 323
lb = [o for o in n.objects if o.class_id == cid]                     # [115160]
pn = {p.id: p.name for p in n.properties}
for pid, v in lb[0].props:
    print(pn[pid], ndf.TYPE_NAMES[v.type],
          [x.value for x in v.items] if v.items else v.value)
# OREF: 递归 walk 全部 props -> 0；EXPR: n.section('EXPR') 递归 ReferenceTree -> 无 115160
# VFS: g=game_data.GameData(); 12,093 个 .ndfbin 全 ndf.Ndf -> 只有 everything 含本类
# 历史: for f in data/orig/_ndfL_*.orig: edat.EdatContainer(f).read(everything) -> 11 层同值
```

统计快照：`objects=1`、`props=11`、`List lengths=[4,5,6,6,6,6,4,4,3,3]`、`float scalars=47`、`OREF out/in=0/0`、`EXPR=None`、`top=True`、`class_id=323`、`offset=17391311`。

---

## 9. 测试规格（全部 `not_run`，由 lead 统一测试通道执行；子 Agent 不启动游戏）

| id | 状态 | 做什么 | 看什么 / 回答什么 |
|---|---|---|---|
| **URD-T1** | not_run | 备份 NDF；**只改** `#115160.StrengthColorStep` → `[100,200,300,400]`；看一个步兵与一个坦克的单位信息面板 STRENGTH 行颜色（原值 [1,5,10,15] 对照）。 | 颜色是否随阈值变；是否所有单位一起变（全局单例）。证明字段与 STRENGTH 行绑定。 |
| **URD-T2** | not_run | Strength：A `[0,0,0,0]`，B `[1000000,1000000,1000000,1000000]`；另做 C 只把 15 改成 3（不改 10）。 | A/B 是否到两端；C 是否无变化（若按静态语义 +1/clamp，15 为死值、改 10 才有用）。 |
| **URD-T3** | not_run | Size：把 `SizeColorStep` 改成 `[-1,-0.5,0,0.5,1]` 或全 0；观察 SIZE 行颜色。 | 是连续阈值还是只有离散相等才命中（0x135CC20 的 ucomiss/lahf 语义）；顺带回答 SIZE 的量来自哪里。 |
| **URD-T4** | not_run | Discretion：升序 [0.5..3] 改成降序 [3,2.5,2,1.5,1,0.5]；另设 6 个 1.0。 | 色阶是否反转/异常；验证 first≥v 与跳表 [1,1,2,3,3,4,0]。 |
| **URD-T5** | not_run | Optique：Sol 改 `[0,0,0,0,0,0]` 与 `[10000,...]`，对照 OpticalStrength=40/220 的单位；再分别改 Boat / Air。 | OPTICS/OPTICSSEA/DETECAIR 是否独立响应；OptiqueAir 的输入到底是不是 OpticalStrengthAltitude。 |
| **URD-T6** | not_run | 表编辑器打开 #115160；`JaugeColorStepUnitInfo→[0.1,0.2,0.3]`、`JaugeColorStepScore→[0.1,0.5,0.9]`；`MaxAccuracyRatio 0.65→0.1 / 1.0`；找单位信息量表/分数表观察。 | 两个 Jauge 是否分别改不同量表；MaxAccuracyRatio 有没有可见效果（消费者是否存在）。 |
| **URD-T7** | not_run | 健壮性（副本）：Strength `[]`；Strength `[1,2]`；Discretion 写 8 项；写负数/NaN；重启看错误或崩溃。 | count=0 → -1；caller+1→0 或越界？List 长度/排序约束。 |
| **URD-T8** | not_run | 同一单位同屏记录 STRENGTH/SIZE/OPTICS/… 数字与颜色；改阈值后对比数字。 | 数字应不变、仅颜色变（验证只影响显示色号）。 |

---

## 10. 未知项 / open questions

1. **`MaxAccuracyRatio` 的消费者是谁？** 静态只到属性注册（offset 0xDC）；5 个单例消费点都不直接读它。可能是反射式 UI 绑定；也可能当前版本不用。
2. **Jauge 两列的比例量是什么**：HP 余量？胜率？分数？只证明被拷进 `TJauge+0x2A0`，没追比较逻辑；`TTypeUnitModuleDescriptor.UnitInfoJaugeType`（1..5）与两套 Jauge 如何对应未知。
3. **Strength 的输入 v** 来自 `[obj+0xB8]` 的 getter `0xB9FFF0`；是兵员数（2/5/10/15）还是 HP（MaxDamages 1/2/5/10/15）或合成值？未证。
4. **SizeColorStep 的等值语义**是设计（离散 token）还是实现缺陷？连续值会不会平滑？需 URD-T3。
5. **Discretion** 对应英语 stealth 还是别的隐蔽量？[0.5..3] 的单位/来源？
6. **OptiqueAir** 的来源量：与 `OpticalStrengthAltitude` 的 12 个 distinct 值只有部分重合；不是它的话是什么？
7. **TimeOverTarget / RateOfTurn** 的单位（秒 / 度每秒 / 其它）与来源字段。
8. **颜色号→颜色的调色板** 在哪儿（没有 Color32 字段）；0 号色是否存在/何义。
9. **4 个隐藏缓存** 分别存哪两类比值、跨局是否清零；初始化 -1 的「无效」比较逻辑未逐条实证。
10. **改 List 长度 >6** 是否安全（caller switch 只到 6）；`count==0` 是否越界。
11. **Strength 的 15 是否为历史遗留死值**（+1/clamp 4 导致 ≥10 已到顶）。
12. 其它 ndfbin 没有本类（已全扫）；模式/DLC 无覆盖实例。

---

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案规格）、§3（子 Agent 规则）
- `docs/modules/DEEP_ERRATA.md` E-001/E-004（`0x09+0xAAAAAAAA` 是 IMPR import）——本类 11 字段全为 Float32/List&lt;Float32&gt;，**没有 import 字段**，不受影响
- `data/reports/schema_reference.json` → `TModernWarfareUnitRatioDescriptor`（objects=1、11 props、全 fill）
- `data/ndf/everything.ndfbin`（class_id 323 / #115160）；`archive/builds/pre-restore/everything_live.ndfbin`（同 1 实例同值）
- `data/orig/_ndfL_*.orig` ×11（经 `core/edat.py` 读 NDF_Win 容器里的 `pc\ndf\patchable\gfx\everything.ndfbin`）
- `docs/UNIT_SCHEMA.md` L610 附近（1 实例/11 属性）；`docs/modules/DEEP_COVERAGE.md` L318
- `archive/shelved/reverse_engineering/re_rtti.txt` L14074–14075
- `WarGame3.exe` 只读字符串扫描 + capstone 反汇编（`archive/shelved/tools_legacy/re_pe.py`）；工作脚本在 `%TEMP%`（`u*.py`），未入仓库
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L325（其 `FiringUnitRatio` 是 `TUniteBehaviourDescriptor` 的步兵开火概率，**不是本类**）；全库搜 'UnitRatio' 只命中该语境
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（units/visuals/weapons/mounts-loadouts/values-and-ownership）：ColorStep / MaxAccuracyRatio / UnitRatioDescriptor **0 命中**
- `docs/modules/05-identity-logic.md`、`docs/modules/00-overview.md`、`docs/NDF_DATA_GRAMMAR.md`、`docs/UNIT_AUTHORING_GUIDE.md`（口径/换算；无本类专条）
- web_search（2026-12-22）：「TModernWarfareUnitRatioDescriptor」「MaxAccuracyRatio ColorStep Wargame」「JaugeColorStepScore OR JaugeColorStepUnitInfo」「WARNO UnitRatio ColorStep」→ **无相关命中**（WARNO Data Dictionary 无这些字段）。本档证据主要来自游戏 EXE 静态分析
- 未启动游戏、未改 NDF/EXE；本档只写 `data/modules/deep/TModernWarfareUnitRatioDescriptor.json` 与 `docs/modules/deep/TModernWarfareUnitRatioDescriptor.md`。
