# TModernWarfareArrivalFormationConstantes · 现代战争到达队形常量（深度档案）

> 状态：**needs_test** ｜ 置信度：**确定**（结构 / 值 / 引用 / 历史层 / EXE 静态）；字段精确玩法效果、触发场景与 raw→米 为**推断或未实机**
> 作者：`deep-arrivalformation` ｜ 更新：2026-12-22 ｜ 未启动游戏、未改 NDF（只读脚本在 `%TEMP%`）
> 数据：[everything.ndfbin](../../../data/ndf/everything.ndfbin)（1,578,004 B；sha256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,258 top / 15,874 EXPR）
> EXE：[WarGame3.exe.orig](../../../data/orig/WarGame3.exe.orig)（30,103,040 B；sha256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`；imagebase 0x400000；Build 131544；只读静态反汇编）
> 机读版：[TModernWarfareArrivalFormationConstantes.json](../../../data/modules/deep/TModernWarfareArrivalFormationConstantes.json)

---

## 0. 一句话

**全库唯一实例 #2、class_id 2 的顶层单例常量**（EXE RTTI 里有 `TSingleton<TModernWarfareArrivalFormationConstantes>`）：6 个 Float32 —— 公司级横向/纵深间距（陆上 `CompanySpacingWidth=21500` / `CompanySpacingDepth=8600`；舟艇 `CompanySpacingWidthBoats=43000` / `CompanySpacingDepthBoats=17200`）、单位横向间距 `UnitSpacingWidth=4300`、前沿最小尺寸 `FrontLineMinimalSize=10750`。全库 0 条 ObjectReference 入边/出边，靠 TOPO + EXPR `$/GFX/Everything/ArrivalFormationConstantesWargame` 暴露。EXE 的 apply `0xC85FC0`（vtable slot 7）把 6 个正值写进 6 个全局，另读一个 NDF **未声明**的第 7 字段 `DefaultFrontLineCompanyCount`（UInt32，默认 0）。

**最重要的 8 条：**

1. **唯一实例 #2、class_id 2、6/6 属性填满**；没有第二个实例。没有 `ClassNameForDebug` / `_ShortDatabaseName` / `DescriptorId`，只能按 id 2 或 class 枚举找。
2. **不是模块、0 条 NDF 引用**：126,019 对象里对 #2 0 入 0 出，不在 T-34 闭包；登记方式是 **TOPO + EXPR `$/GFX/Everything/ArrivalFormationConstantesWargame`**（15,874 条唯一路径之一）。克隆不会生效。
3. **6 个独立 Float32 标量（不是数组）**：21500 / 8600 / 43000 / 17200 / 4300 / 10750。原版都以 `UnitSpacingWidth=4300` 为公因子：×1 / ×2 / ×2.5 / ×4 / ×5 / ×10。
4. **apply 有 `>0` 守卫**：0、负值、NaN 会被跳过，**保留旧值**，不是置零。apply 没有任何长度 / 范围 / 比值校验，也没有告警文本。
5. **EXE 有第 7 个字段 `DefaultFrontLineCompanyCount`（+0x34，UInt32）**：NDF 的 PROP 表里完全没有它，工厂清 0，BSS 全局 `0x204D754` 也为 0；`.text` 里除 apply 外无其它写点 → 原版运行时始终 0。NDF 严格 schema 下不能写它。
6. **静态初值 ≠ NDF 值**：镜像 `.data` 里 5 个全局有非零初值 18275 / 5375 / 36550 / 10750 / 3225；CRT 静态初始化 `0x4A5CC0` 还会写 `FrontLineMinimalSize = UnitSpacingWidth×0.5`（=1612.5）。NDF apply 才把它们覆盖成 21500 / 8600 / 43000 / 17200 / 4300 / 10750。
7. **消费点是一整套『到达队形』几何**：`0xC81620→0xC81740`（4 个上层入口）、`0xC82600→0xC83390`（`0xC824D0` / `0xC82590` 传入 UnitSpacingWidth + CompanySpacingDepth），`0xABF460` 经 `0xAC1DC0` 用 FrontLineMinimalSize；`FrontLineMinimalSize` 另在 `0xAC56D0` / `0xBDD910` / `0xC4B130` 做平方距离阈值。Boats 两值在某个单位标志位命中时替换陆上两值（`0xC8361B–0xC83638`）。**具体触发场景（增援入场 vs 移动到达）未实机定位。**
8. **11 个历史层 + 当前全 VFS（12,093 个 ndfbin）只有这一份、值完全一致**：别期望补丁改过它。

---

## 1. 数据事实速览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TModernWarfareArrivalFormationConstantes`（deep_state 标题「现代战争到达队形常量」；`group=other`） | [deep_state.json](../../../data/modules/deep_state.json)、[schema_reference.json](../../../data/reports/schema_reference.json) |
| class_id / class 索引 | **2** / `n.classes[2]` | `core/ndf.py` 只读重算 |
| 声明属性 | **6**，prop_id **6–11**：CompanySpacingWidth、CompanySpacingDepth、CompanySpacingWidthBoats、CompanySpacingDepthBoats、UnitSpacingWidth、FrontLineMinimalSize | [class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) |
| 类型 | **6 × Float32**（type code 0x05）；**没有 List / 数组 / 字符串 / 引用** | NDF 值类型 + EXE 绑定 |
| 实例 | **1 个**：`#2`（OBJE offset **125** = 0x7D）；无第二个；无 ClassNameForDebug / _ShortDatabaseName / DescriptorId / InitStage | 全量重算 |
| 填充 | **6/6 = 1.0**（schema_reference 每项 used=1 / total=1） | schema_reference |
| top-level | **True**（`n.top_objects` 30,258 个之一；`#2 ∈ top`） | TOPO |
| EXPR 导出 | **1 条**：`$/GFX/Everything/ArrivalFormationConstantesWargame`（15,874 条唯一路径之一） | EXPR 树解析 |
| ObjectReference | **出 0 / 入 0**（全部 126,019 对象递归扫 List / MapList / Map） | §3 |
| 全包唯一 | `_ndfL_131544.orig` 的 2,664 个 `.ndfbin` 全解析（0 失败）：**只有** `pc\ndf\patchable\gfx\everything.ndfbin` 有本类，1 实例 | 全包扫描 |
| 全 VFS 唯一 | `core/game_data.py` 的 12,093 个 `.ndfbin` 全解析（0 失败，21 层 overlay）：仍只有 `everything.ndfbin` 1 实例 | §3.3 |
| 11 个历史层 | 48574→131544 **全部**：class_id 2、唯一 #2、offset 125、top、6 属性、**值逐项完全一致** | 11 个 `_ndfL_*.orig` |
| T-34 | **不在**（0 入边、0 出边、对象图不可达） | §3 |
| 作用域 | **全局**：所有走到达队形逻辑的公司/单位；没有 per-unit / per-map 覆盖 | §4–§5 |
| EXE 额外字段 | **1 个**（EXE-only、NDF 未声明）：`DefaultFrontLineCompanyCount`，+0x34，UInt32，默认 0 | §4.2 |

> schema_reference 的自动直译（「连队间距深度」「连队间距宽度舰船」等）只是机械拆词，不是语义；以本档 §5 的字段结论为准。

---

## 2. 唯一实例与全部值

### 2.1 六字段全表

| prop_id | 字段 | 类型 | EXE 绑定偏移 | 全局地址 | 值（NDF 直读） | float bits |
|---:|---|---|---|---|---:|---|
| 6 | `CompanySpacingWidth` | Float32 | 0x1C | `0x1DB7A28` | 21500.0 | 0x46A7F800 |
| 7 | `CompanySpacingDepth` | Float32 | 0x20 | `0x1DB7A2C` | 8600.0 | 0x46066000 |
| 8 | `CompanySpacingWidthBoats` | Float32 | 0x24 | `0x1DB7A30` | 43000.0 | 0x4727F800 |
| 9 | `CompanySpacingDepthBoats` | Float32 | 0x28 | `0x1DB7A34` | 17200.0 | 0x46866000 |
| 10 | `UnitSpacingWidth` | Float32 | 0x2C | `0x1DB4A60` | 4300.0 | 0x45866000 |
| 11 | `FrontLineMinimalSize` | Float32 | 0x30 | `0x2047110` | 10750.0 | 0x4627F800 |

- 对象只写这 6 个属性；**没有** ClassNameForDebug / 空属性 / 嵌套对象 / ObjectReference。
- 属性声明顺序 = prop_id 6→11；OBJE 里存储顺序同。原始 OBJE 字节（offset 125）：
  `02 00 00 00 | 06 00 00 00 05 00 00 00 00 f8 a7 46 | 07 00 00 00 05 00 00 00 00 60 06 46 | 08 00 00 00 05 00 00 00 00 f8 27 47 | 09 00 00 00 05 00 00 00 00 60 86 46 | 0a 00 00 00 05 00 00 00 00 60 86 45 | 0b 00 00 00 05 00 00 00 00 f8 27 46 | ab ab ab ab`
- 所有值只有一份（唯一实例），没有分布/共享；每个 Float 一个独立标量。
- **EXE 额外绑定**：`DefaultFrontLineCompanyCount`（+0x34，UInt32，不是 NDF 声明属性；native 默认 0）。详见 §4.2。

### 2.2 以 UnitSpacingWidth=4300 为公因子的比例

| 字段 | 值 | ÷ 4300 | 关系 |
|---|---:|---:|---|
| `UnitSpacingWidth` | 4300.0 | 1.0 | **基准** |
| `CompanySpacingDepth` | 8600.0 | 2.0 | = 2× UnitSpacingWidth |
| `FrontLineMinimalSize` | 10750.0 | 2.5 | = 2.5× UnitSpacingWidth = 0.5× CompanySpacingWidth |
| `CompanySpacingDepthBoats` | 17200.0 | 4.0 | = 2× CompanySpacingDepth |
| `CompanySpacingWidth` | 21500.0 | 5.0 | = 2× FrontLineMinimalSize |
| `CompanySpacingWidthBoats` | 43000.0 | 10.0 | = 2× CompanySpacingWidth |

**船/陆两对恰为 2 倍**（43000=2×21500；17200=2×8600）；**FrontLineMinimalSize 恰为 CompanySpacingWidth 的一半**。这套整除关系看起来不是巧合，改单个值会破坏它。

### 2.3 若按全库距离口径 ×7/520 = 米（**推断，未实机**）

| 字段 | raw | ≈ 米 |
|---|---:|---:|
| CompanySpacingWidth | 21500 | 289.42 |
| CompanySpacingDepth | 8600 | 115.77 |
| CompanySpacingWidthBoats | 43000 | 578.85 |
| CompanySpacingDepthBoats | 17200 | 231.54 |
| UnitSpacingWidth | 4300 | 57.88 |
| FrontLineMinimalSize | 10750 | 144.71 |

> 全部不是整米（57.885 / 115.769 / 144.712 / 231.538 / 289.423 / 578.846）；原版数据本来如此，别为了「凑整」改它。换算可靠度与 caveat 见 §6。

---

## 3. 引用关系、登记、共享

### 3.1 不是模块、0 引用、top + EXPR

- **出边 0**：6 个属性全是 Float32 标量，没有 ObjectReference。
- **入边 0**：全库 126,019 个对象的每个属性递归扫 ObjectReference（含 List / MapList / Map）→ 指向 #2 的边 0。没有任何类、selector、单位或容器指向它。
- **TOPO**：`#2 ∈ n.top_objects`（30,258 个 top 之一）。
- **EXPR**：全树 15,874 条唯一路径 / 15,874 个不同 oid / 0 冲突；指向 #2 的唯一一条是 **`$/GFX/Everything/ArrivalFormationConstantesWargame`**。解析法见 [audit_j20_native.py:93–116](../../../archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py)。
- **RTTI**：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L8562 有 `.?AVTModernWarfareArrivalFormationConstantes@IA@Eugen@@`（0x1EE8DE0）；L8563 还有 **`.?AV?$TSingleton@VTModernWarfareArrivalFormationConstantes@IA@Eugen@@$0A@@Meta@Eugen@@`**（0x1EE8E20）——本类有 TSingleton 模板 RTTI（TFormationConstantes 没有）。工厂在 0xC8A392 把实例写进 `[0x204D8C0]`（单例指针）。
- **T-34 无关**：不在 #19914 闭包；`/unit` / `nest_graph` 从任何单位都到不了。T-34 若走到达队形，只能经 EXE 全局变量间接读到本类的值，NDF 层没有任何连接。
- **共享**：全局单例，所有引用同一份；没有 per-unit 覆盖。克隆无意义（无入边可重指，且不会获得 EXPR 路径/名字）。
- **全层唯一**：只 `pc\ndf\patchable\gfx\everything.ndfbin` 有本类（1 实例）；其它 2,663 个 `.ndfbin` 无类/无实例；全 VFS 12,093 个 ndfbin 复核一致。
- **历史**：11 个 `_ndfL_*.orig` 层都只有 #2、top、6 个属性、值完全一致（48574→131544）。

### 3.2 相邻顶层常量（同模式，仅作定位参考）

| id | 类 | EXPR 名 | 备注 |
|---:|---|---|---|
| 0 | `TCurrentSavingVersion` | `$/GFX/Everything/CurrentSavingVersion` | 存档 chunk 版本 32 |
| 1 | `TAirplaneConstantesModernWarfareDescriptor` | `$/GFX/Everything/AirplaneConstantesWargame` | 飞机撤离/起飞常量 |
| **2** | **`TModernWarfareArrivalFormationConstantes`** | **`…/ArrivalFormationConstantesWargame`** | **本档** |
| 3 | `TFormationConstantes` | `$/GFX/Everything/FormationConstantes` | 在阵/停驻队形的类别常量（9 属性，见 §7） |

### 3.3 跨层核对

- **全包**：`core/edat.py` 读 `data/orig/_ndfL_131544.orig` 的 **2,664** 个 `.ndfbin` 全部 `core/ndf.py` 解析（0 失败）→ 只有 `pc\ndf\patchable\gfx\everything.ndfbin` 声明本类（1 实例 #2）。
- **全 VFS**：`core/game_data.py` GameData（21 个 overlay 层）的 **12,093** 个 `.ndfbin` 全部解析（0 失败）→ 同样只有 `everything.ndfbin` 命中（1 个 #2）。
- **11 个历史层** `data/orig/_ndfL_{48574,49125,49964,58710,59095,59638,68335,72352,116084,130278,131544}.orig`：逐层取 `everything.ndfbin` → 都是 class_id 2、唯一 #2、offset 125、top=True、6 属性、值与当前版逐项一致。

---

## 4. EXE 只读静态证据（Build 131544）

> 全部来自 `WarGame3.exe.orig` 的 capstone 反汇编 + 只读字节检查；**未运行游戏、未改 EXE/NDF**。地址为 VA（imagebase 0x400000）。
> 方法注：`re_xrefs.pkl` 对 `0x2047110 / 0x204D754 / 0x204D758 / 0x204D8C0` 缺条目，所以用 numpy 在 `.text` 里直接扫 4 字节常量补全（所有读点都在下面的表里）。

### 4.1 RTTI / 类注册 / 工厂 / vtable

| 项 | 证据 |
|---|---|
| RTTI 类型名 | `.?AVTModernWarfareArrivalFormationConstantes@IA@Eugen@@` @ 0x1EE8DE0；`TSingleton<…>` @ 0x1EE8E20（re_rtti.txt L8562–8563） |
| 类名串 | VA `0x19C2DCC`；紧随字段名簇 `0x19C2DF8…0x19C2E84`（含 EXE-only 的 `DefaultFrontLineCompanyCount`） |
| 类注册 | `0xC84FB3` 附近：`push 0`（flag）、`push 0x38`（对象大小）、`push 0x19C2DCC`（类名）、`push 0xC8A320`（工厂）、`push [0x2011CD4]`（classmgr）→ `call 0x54F140`（0xC84FC5）；classinfo 存 **[0x204D758]**（0xC84FCA） |
| 工厂 | `0xC8A320`：`0x556F90` 分配 **0x38** 字节 → `0x54EC90` 基类构造 → 中间态 vtable 0x19C2D94 → `[0x204D8C0]=edi`（0xC8A392）→ `[edi]=0x19C2D9C`、`[edi+0xC]=0x19C2DC8` → 把 **+0x1C..+0x34 的 7 个字段全写 0**（0xC8A3AE–0xC8A3D8） |
| vtable | `0x19C2D9C`：slot0 `0xC7F2F0`、slot1 `0x5690B0`、slot2 `0xC94650`、slot3 `0x557690`、slot4 `0x55AB50`、slot5 `0x55AC80`、slot6 `0x530B30`、**slot7 `0xC85FC0`（apply）**、slot8 `0x55D5D0`、slot9 `0x563B90`；随后是数据 `0x1BC3090` 与 this 调整 thunk `0xC7E956`（`sub ecx,0xC; jmp 0xC7F2F0`），再后就是类名串 |
| 属性绑定 | `0xC8BBD0`（classinfo=[0x204D758]）→ 见 §4.2 |

### 4.2 绑定了 7 个字段，NDF 只有 6 个 —— `DefaultFrontLineCompanyCount`

`0xC8BBD0` 先 `mov esi,[0x204D758]`，然后：

| # | 字段 | push 偏移 | binder | 结果属性类（RTTI） | NDF PROP |
|---:|---|---:|---|---|---|
| 1 | CompanySpacingWidth | 0x1C | 0x544860 | `TPropertyFastAndDumbReadWriteField<M>`（float） | 有（id 6） |
| 2 | CompanySpacingDepth | 0x20 | 0x544860 | 同上 | 有（id 7） |
| 3 | CompanySpacingWidthBoats | 0x24 | 0x544860 | 同上 | 有（id 8） |
| 4 | CompanySpacingDepthBoats | 0x28 | 0x544860 | 同上 | 有（id 9） |
| 5 | UnitSpacingWidth | 0x2C | 0x544860 | 同上 | 有（id 10） |
| 6 | FrontLineMinimalSize | 0x30 | 0x544860 | 同上 | 有（id 11） |
| 7 | **DefaultFrontLineCompanyCount**（串 @0x19C2E84） | **0x34** | **0x5447E0** | **`TPropertyFastAndDumbReadWriteField<I>`（无符号整型）** | **无**（全 PROP 表 / 字符串表都没有此名） |

- 这 7 个绑定调用后都走 `0x5658A0` 登记。
- NDF 的类定义 / schema_reference / class_schema_all 都**没有** `DefaultFrontLineCompanyCount`。工厂清 0 → native 默认 **0**；`0x204D754` 位于 `.data` 虚拟扩展区（超出 raw size）→ 加载零填；`.text` 里除 apply 外没有其它写点 → 原版运行时该全局始终 **0**。
- **apply 对它的处理**：`mov eax,[esi+0x34]; test eax,eax; mov ecx,[0x204D754]; cmovne ecx,eax; mov [0x204D754],ecx`（0xC8603B–0xC8604F）——非 0 才写。
- **运行时读路径**（2 条）：
  - `0xC81BDD`：`mov ecx,1; cmp [0x204D754],ecx; cmovb ecx,[0x204D754]` → `ecx = min(1,count)`；再算出 `xmm0 = ecx × CompanySpacingWidth` 作为间距参数传给 `0xABF460`。count=0 → 乘数 0；count≥1 → 乘数 1。
  - `0xC81C91`：`cmp [0x204D754],0; jne skip` → 只有 count==0 才走『把宽度按 CompanySpacingWidth 四舍五入成整倍数』的分支（0xC81C9E–0xC81D3E）。
- 结论：**EXE-only 的开关/计数**，纯 NDF 数据下走 count==0 一侧（乘数 0 + 取整分支）。NDF 严格 schema 下不要硬加第 7 个 PROP。

### 4.3 apply `0xC85FC0` 做了什么

1. `call 0x55D190`（基类 apply）。
2. 6 个 float 逐个：`movss xmm1,[esi+off]` → `xorps xmm0,xmm0` → `comiss xmm1,xmm0` → `jbe skip` → `movss [global],xmm1`。
   **即仅当 value > 0 才写全局**；0、负数、NaN（comiss 后 CF/ZF/PF 置位 → jbe 跳）都被跳过，旧值保留。
3. 第 7 字段：非 0 才写 `0x204D754`（见 §4.2）。
4. **没有任何校验/告警**（没有 TFormationConstantes 那种长度/比值/[0,1] 检查与法语文案）。函数尾 `ret 4`。

| 字段 | 写入点 | 全局 | 条件 |
|---|---|---|---|
| CompanySpacingWidth | 0xC85FD9 | `0x1DB7A28` | > 0 |
| CompanySpacingDepth | 0xC85FEB | `0x1DB7A2C` | > 0 |
| CompanySpacingWidthBoats | 0xC85FFD | `0x1DB7A30` | > 0 |
| CompanySpacingDepthBoats | 0xC8600F | `0x1DB7A34` | > 0 |
| UnitSpacingWidth | 0xC86021 | `0x1DB4A60` | > 0 |
| FrontLineMinimalSize | 0xC86033 | `0x2047110` | > 0 |
| DefaultFrontLineCompanyCount（EXE-only） | 0xC86049 | `0x204D754` | ≠ 0 |

### 4.4 全局读点（静态，raw imm32 全 `.text` 反查）

| 字段 | 全局 | 读点数 | 读点 |
|---|---|---:|---|
| CompanySpacingWidth | 0x1DB7A28 | 4 | 0xC81C06、0xC81CA6、0xC82AD1、0xC83507 |
| CompanySpacingDepth | 0x1DB7A2C | 3 | 0xC824EB、0xC825AB、0xC8351D |
| CompanySpacingWidthBoats | 0x1DB7A30 | 1 | 0xC83630 |
| CompanySpacingDepthBoats | 0x1DB7A34 | 1 | 0xC83620 |
| UnitSpacingWidth | 0x1DB4A60 | 7 | 0x4A5CC0、0xAA371B、0xB20095、0xC824E3、0xC825A3、0xC83B8C、0xC83CF6 |
| FrontLineMinimalSize | 0x2047110 | 4 | 0xAC1E2B、0xAC579B、0xBDD995、0xC4B43A |
| DefaultFrontLineCompanyCount（EXE-only） | 0x204D754 | 3 | 0xC81BDD、0xC81BE6、0xC81C91 |

（写点只有 apply 的 6+1 处 + 静态初始化 0x4A5CD0 一处；见 §4.5。）

### 4.5 静态初值（.data）与 CRT 初始化 `0x4A5CC0`

- `.data` raw 范围 0x197A400–0x1BDC000，虚拟范围延伸到 0x219DCF8；**超出 raw 的地址加载时零填充**。据此核对：

| 全局 | 加载初值（NDF apply 前） | 备注 |
|---|---:|---|
| 0x1DB7A28（CompanySpacingWidth） | **18275.0** | .data raw 区内，确为加载值 |
| 0x1DB7A2C（CompanySpacingDepth） | **5375.0** | 同上 |
| 0x1DB7A30（CompanySpacingWidthBoats） | **36550.0** | 同上 |
| 0x1DB7A34（CompanySpacingDepthBoats） | **10750.0** | 同上 |
| 0x1DB4A60（UnitSpacingWidth） | **3225.0** | 同上 |
| 0x2047110（FrontLineMinimalSize） | 0（BSS 零填） | 静态初始化后被 0x4A5CC0 写入 |
| 0x204D754（DefaultFrontLineCompanyCount） | 0（BSS 零填） | 无其它写点 |
| 0x204D758（classinfo） | 0（BSS） | 注册时赋值 |
| 0x204D8C0（singleton 指针） | 0（BSS） | 工厂时赋值 |

- CRT 启动在 0x1814811 做 `push 0x192DE90; push 0x1921CBC; call 0x18163BA`（静态初始化函数指针区间，约 0x1921CBC–0x192DE90）。该表里有 `0x4A5CC0`（一个无帧小函数）：`movss xmm0,[0x1DB4A60]; mulss xmm0,[0x194A07C](=0.5); movss [0x2047110],xmm0; ret` → **main 前**把 FrontLineMinimalSize 写成 `UnitSpacingWidth×0.5`（用 .data 初值 3225 → **1612.5**）。
- 随后 NDF 加载并 apply：6 个 float 全 >0 → 覆盖为 NDF 值 **21500 / 8600 / 43000 / 17200 / 4300 / 10750**。所以「静态初值 18275/5375/…/3225 / 1612.5」只是 pre-apply 值；最终态应看 NDF。
- 未动态验证 apply 的调用时刻与次数；静态顺序是 CRTS 静态初始化（main 前）→ main → 加载 NDF → apply。如果某次 apply 早于静态初始化，则 FrontLineMinimalSize 的中间值不同，但 apply 之后仍是 10750。

### 4.6 消费簇：这些值怎样进入『到达队形』几何

**两个大 `worker` 簇**（都由 `0xC81620→0xC81740` 或 `0xC82600→0xC83390` 组成）：

| 代码 | 读的字段 / 值 | 观测到的行为 |
|---|---|---|
| `0xC81620`（包装） | — | 读列表/标志，调用 `0xC81740`（13 个参数）。4 个上层调用：0xC841F5（函数 0xC83FB0）、0xC9125C（0xC91160）、0xC9DAA6（0xC9D9D0）、0xD4E6CF（0xD4DFA0）；这 4 个函数又由 0xD2C2B0 / 0xD2DC70 / 0xD2FAE0 / 0xD30F70 / 0xD47ED0 等脚本/命令注册块的回调链调用。 |
| `0xC81740`（主 worker，871 条指令） | CompanySpacingWidth、DefaultFrontLineCompanyCount | 算列表包围盒/中心；`0xC81C06` `min(1,count)×CompanySpacingWidth` → 0xABF460 的 spacing；`0xC81C91–0xC81D3E`（flag 真且 count==0）：`[ebp+0x4C] ÷ CompanySpacingWidth` → `floor(x±0.5)+1` → ×回 → `[ebp+0x28]`，再以一半为中心扩盒（x/y 分别用 [ebp+0x20]/[ebp+0x24]）。之后调 0xC82140、0xC83390。 |
| `0xC82600`（大 worker，559 行） | CompanySpacingWidth、UnitSpacingWidth、CompanySpacingDepth | 由 `0xC824D0` / `0xC82540` / `0xC82590` 小包装进入：`0xC824E3` / `0xC825A3` 把 **UnitSpacingWidth（xmm0）** 与 **CompanySpacingDepth（xmm1）** 成对压参；`0xC82AD1` 用 `(2 或 10)×CompanySpacingWidth` 的一半扩矩形（2/10 由 byte [ebp-0x65] 决定，疑似船标志）；之后调 0xC83390。调用者在 0xBD8BC0 / 0xBDEA29 / 0xBE11C8 / 0xBE15B1 一带。 |
| `0xC83390`（单位排布 worker，≥0xE00） | 全部 6 个 | `0xC83507` / `0xC8351D` 取陆上宽/深为默认值；`0xC83620` / `0xC83630` 在单位标志（掩码 0x4000 位）命中时把宽/深换成 **Boats** 两值；`0xC836CE–0xC836F5`：`1.5×测得宽度` 与纵深比较，不足则纵深=`1.55×测得宽度`；网格 x 取 `max(2×最大深度, 宽度)`；`0xC83CF6` 用 `(n−1)×UnitSpacingWidth` 做行内偏移；`0xC83B8C` 还把它传给 0xAC43E0。 |
| `0xABF460`（到达区矩形 helper，195 条指令） | FrontLineMinimalSize（经 0xAC1DC0） | 输入点 A/B/C、spacing、计数 → 输出 11 个 float 的矩形/朝向结构。`0xABF496` 调 `0xAC1DC0`；若 useOrientation 且点在阈值内 → 按方向向量构造带朝向矩形；否则轴对齐矩形。 |

**FrontLineMinimalSize 的 4 个平方距离阈值**：

| 函数 | 地址 | 判定（`xmm0=size²` vs `xmm1=dist²`） | 用途线索 |
|---|---|---|---|
| `0xAC1DC0` | 0xAC1E2B–0xAC1E3A | `size² > dist²` → 返回 true（点对距离 < size；向量为 +inf 时特判 true） | 被 `0xABF460` 用来选『带朝向 / 轴对齐』矩形 |
| `0xAC56D0` | 0xAC579B–0xAC57AA | x/y 跨度平方和 > size² → true | 4 个调用者：0xD1CA28 / 0xD1CC6E / 0xD2C82E / 0xD2F951（D1/D2 开头的脚本/命令函数区） |
| `0xBDD910` | 0xBDD995–0xBDD9A4 | 距离 > size² → true（≤ 时 false） | 大量调用链未追 |
| `0xC4B130` | 0xC4B43A–0xC4B449 | 候选点到 `[ebp+0x6C]` 的距离门限 | 大函数（≥0x500B），同类判定出现多处 |

**UnitSpacingWidth 的其它读点**：

- `0xAA3680` 的 `0xAA371B`：某计数 × UnitSpacingWidth 作除数，算出一个比例，`maxss`/`minss` 夹在 1.0 以内 → 后续 0xB49540 / 0xB4C7B0 路径（完整语义未追完）。
- `0xB1FB10`（大函数）的 `0xB20095`：`(index−1)×UnitSpacingWidth` 存 `[esp+0x24]`，随后做 0x34 字节记录数组的筛选/步进（像队列/车队/选点间距）。

### 4.7 交叉核对 / 负结果

- 六个属性名在 1,996 个 PROP 声明里**各只出现 1 次**，都属于 class 2。`DefaultFrontLineCompanyCount` 不在任何 PROP、也不在 n.strings 里，只在 EXE 中有。
- `.text` 里除 apply 的 0xC86049 外没有写 `0x204D754` 的指令；`0x204D758`（classinfo）与 `0x204D8C0`（singleton 指针）只在注册/工厂/析构/引用管理里出现，没有业务读点。
- 全库/全包 grep 没找到其它声明本类的文件；没有名为 ArrivalFormation 的另一种类；`TArrivalZonePriority` / `TFrontLineManager` 只出现在 RTTI（IAStrat 的战略层），和本类的直接关系未证。
- `0xC83390` 的 `(2 或 10)` 是否专指船未完全确认；`0xC8361B–0xC83638` 的掩码逻辑与 0x4000 位的来源也未解码（船是从字段名 + 2 倍关系推断）。
- 没有找到 apply 的直接 `call 0xC85FC0`（只有 vtable slot 7）→ 调用时机未证；TSingleton 的 getter 也没追到。

---

## 5. 逐字段详解

> 共通：所有 raw Float32 的米换算均为 §6 的推断；EXE 绑定偏移见 §2.1，读点见 §4.4。

### 5.1 `CompanySpacingWidth`（Float32，21500.0）

- **是什么**：公司级（连级）到达队形的**横向**间距基数。
- **EXE 用法**：0xC81C06 `min(1, DefaultFrontLineCompanyCount) × 本值` → 0xABF460 的 spacing；0xC81CA6 `[ebp+0x4C] ÷ 本值` → `floor(x±0.5)+1` ×回 → `[ebp+0x28]`，随后用其一半扩包围盒；0xC82AD1 `(2 或 10)×本值` 的一半扩矩形；0xC83507 与 CompanySpacingDepth 做网格间距下限。
- **典型值**：唯一 21500.0（≈289.42 m）；= UnitSpacingWidth×5 = FrontLineMinimalSize×2 = WidthBoats÷2。
- **怎么改**：raw Float32 直接改；0/负数被 apply 跳过（保留旧值）。改它只影响到达队形；先备份、隔离副本、逐项读回。想整体缩放请与其余 5 值同比例改。
- **证据**：读 0xC81C06 / 0xC81CA6 / 0xC82AD1 / 0xC83507；写 0xC85FD9；绑 0x1C；串 0x19C2DF8。

### 5.2 `CompanySpacingDepth`（Float32，8600.0）

- **是什么**：公司级到达队形的**纵深（前后）**间距。
- **EXE 用法**：0xC824EB / 0xC825AB 与 UnitSpacingWidth 成对（x=UnitSpacingWidth，y=CompanySpacingDepth）传入 0xC82600；0xC8351D 读为纵深下限；0xC836CE–0xC836ED 拿 `1.5×测得宽度` 与它比较，不足则把纵深抬到 `1.55×测得宽度`。
- **典型值**：唯一 8600.0（≈115.77 m）；= UnitSpacingWidth×2 = DepthBoats÷2 = CompanySpacingWidth×0.4。
- **怎么改**：raw；单独改会改变横纵比例。0/负数被 apply 跳过。AF-T3。
- **证据**：读 0xC824EB / 0xC825AB / 0xC8351D；写 0xC85FEB；绑 0x20；串 0x19C2E0C。

### 5.3 `CompanySpacingWidthBoats`（Float32，43000.0）

- **是什么**：舟艇 / 水上到达时的 CompanySpacingWidth **替代值**。
- **EXE 用法**：`0xC8361B–0xC83638` 的掩码判定命中后，把局部宽度 [ebp-0x98] 从 0x1DB7A28 换成 0x1DB7A30（同时把纵深换成 0x1DB7A34）。
- **典型值**：唯一 43000.0（≈578.85 m）；= CompanySpacingWidth×2 = UnitSpacingWidth×10。
- **怎么改**：只影响被判定为船的目标；陆上到达不用它。没有水上场景可测时别改。原版恰为陆上 2 倍；可只改水上这一侧。0/负数被 apply 跳过。
- **证据**：读 0xC83630；写 0xC85FFD；绑 0x24；串 0x19C2E20。

### 5.4 `CompanySpacingDepthBoats`（Float32，17200.0）

- **是什么**：舟艇 / 水上到达时的 CompanySpacingDepth **替代值**。
- **EXE 用法**：与 WidthBoats 同一分支（0xC8361B–0xC83638），命中时把纵深 [ebp-0xA4] 换成 0x1DB7A34。
- **典型值**：唯一 17200.0（≈231.54 m）；= CompanySpacingDepth×2 = UnitSpacingWidth×4。
- **怎么改**：同 5.3：仅水上标志命中时用；原版是陆上纵深 2 倍。0/负数被 apply 跳过。
- **证据**：读 0xC83620；写 0xC8600F；绑 0x28；串 0x19C2E3C。

### 5.5 `UnitSpacingWidth`（Float32，4300.0）

- **是什么**：到达队形里**单个单位之间的横向间距**；也是 FrontLineMinimalSize 的静态派生来源。
- **EXE 用法**：0x4A5CC0（main 前）写 `FrontLineMinimalSize = 本值×0.5`；0xC824E3 / 0xC825A3 与 CompanySpacingDepth 成对传给 0xC82600；0xC83B8C 传 0xAC43E0；0xC83CF6 用 `(n−1)×本值` 排一行单位；0xB20095 用 `(idx−1)×本值` 作队列间距；0xAA371B 用作分母做比例限幅。
- **典型值**：唯一 4300.0（≈57.88 m）；= CompanySpacingWidth÷5 = CompanySpacingDepth÷2；**六值的公因子**（原版其余值都是它的 1/2/2.5/4/5/10 倍）。
- **怎么改**：改动会波及多个几何量与比例（0xAA371B 的分母、0xC83CF6 的行距），比改 Boat 值风险大。**别指望改它自动同步 FrontLineMinimalSize**：静态派生的 1612.5 会被 apply 的 10750 覆盖。0/负数被 apply 跳过。
- **证据**：读 0x4A5CC0 / 0xAA371B / 0xB20095 / 0xC824E3 / 0xC825A3 / 0xC83B8C / 0xC83CF6；写 0xC86021；绑 0x2C；串 0x19C2E58。

### 5.6 `FrontLineMinimalSize`（Float32，10750.0）

- **是什么**：前沿最小尺寸 / **距离门限**（EXE 里用平方距离比较）。
- **EXE 用法**：0xAC1DC0 `dist² < 本值² → true`（被 0xABF460 用来决定『按方向向量构造带朝向矩形』还是『轴对齐矩形』）；0xAC56D0 `跨度² > 本值² → true`；0xBDD910 `dist² > 本值² → true`；0xC4B130 里的候选点距离门限。0x4A5CC0 静态初始化先写 `UnitSpacingWidth×0.5`（.data 初值 3225 时=1612.5），apply 后为 10750。
- **典型值**：唯一 10750.0（≈144.71 m）；= CompanySpacingWidth÷2 = UnitSpacingWidth×2.5。
- **怎么改**：4 个函数共用阈值；改一次同时影响多个判定，建议小步（×0.5 / ×2）。不是「线宽」，也没有发现单独的分配校验。0/负数被 apply 跳过。AF-T6 专门找阈值翻转。
- **证据**：读 0xAC1E2B / 0xAC579B / 0xBDD995 / 0xC4B43A；写 0x4A5CD0（静态初值）、0xC86033（apply）；绑 0x30；串 0x19C2E6C。

---

## 6. 单位 / 量纲

- 现状：**raw Float32**；本类没有文档直接声明单位。按全库『距离』口径（[NDF_WEAPONS.md](../../NDF_WEAPONS.md)、[00-overview.md](../00-overview.md) L66、Toolkit [values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md) L12）：
  - **米 ≈ raw × 7/520 = raw ÷ 74.2857142857**
  - raw ≈ 米 × 74.2857142857
- 旁证：
  1. 消费代码直接把这些 raw 值与几何量相加/相除（如 0xC81CAE 直接 `divss` 一个长度到 CompanySpacingWidth；0xC83CF6 直接乘 `count−1`），没看到额外缩放；
  2. 字段名带 Width/Depth/Size，是长度量；数值量级与全库距离（射程等）同源。
- **必须保留的 caveat**：Toolkit 也提醒换算只适用于采用该口径的字段；本类需用 AF-T1 实测。按此换算原版不是整米（57.885 / 115.769 / 144.712 / 231.538 / 289.423 / 578.846），**不要为了凑整改数据**。

---

## 7. 相似的常量 / 类（不要混）

| 对象 | 是什么 | 与本类关系 |
|---|---|---|
| `TFormationConstantes #3` | 9 个属性：`OrdreCategory` + 7 个按类别枚举码索引的 Float32 List + `PositionTyranLargeur`；按类别码给横向/纵深节距与线宽（静止+移动两套） | 相邻 top 常量，字段名无一相同、互不引用。**不是本类的数组版**；不要拿它的下标/长度/告警规则测试本类 |
| `TUnitListCompanyModuleDescriptor.EspaceEntreMembreCompany` | 4000 / 8000 的公司成员间距；每公司模板字段 | 另一个机制（NDF 内有正常引用）；没有证据表明等于本类 |
| `TUnitListCompanyModuleDescriptor.CompanyMergeRadius` 等 | 合并半径（26000 / 19500 / 5720 …） | 另一个机制 |
| `TFormationAlignDescriptor` / `TFormationAlignDescriptorManager` / `TFormationPseudoMouvementHandler*` | 只在 EXE 串/RTTI 的队形对齐类；NDF 无类无实例 | 另一套/遗留，关系未证 |
| `TUniteAuSolDescriptor.Category` | Int32，值 1/2/3/5/6 的遗留枚举 | 与队形无关 |
| `TModernWarfareOrderableModuleDescriptor.CanFollowFormation` 等 | 公司级命令布尔 | 不是常量 |
| `TArrivalZonePriority` / `TFrontLineManager` | 仅见于 RTTI（IAStrat 战略层） | 名字像但未见与本类直接相连；关系未证 |
| schema_reference 的自动直译 | 「连队间距深度舰船」等 | 机械拆词，不是官方语义 |

---

## 8. 怎么用 / 怎么改

### 8.1 定位

```text
python core\ndf_explore.py class-objs TModernWarfareArrivalFormationConstantes   → 只列 #2
python core\ndf_explore.py object 2 --depth 1                                    → 6 个属性全值
```

或 `n.objects[2]`、`n.classes[2]`、class_id=2。没有名字字段可搜；`/unit`、`nest_graph` 从 T-34 或任何单位都到不了。表编辑器按 **object id 2** 打开。

### 8.2 不要克隆

0 入边 + 0 出边 + 靠 TOPO/EXPR 名登记 → 克隆件没有 EXPR 名、没有引用者，不会被使用；core 也没有 EXPR 写 helper（要重定向需手改 EXPR 树并重算 TOC，风险高）。要改就直接改唯一的 #2（隔离副本）。

### 8.3 改值步骤

1. 备份 `data/ndf/everything.ndfbin`。
2. 在隔离副本里只改 #2 的一个字段；**Float32 按 raw 写浮点**（不要写米数，不要写字符串/整数文本）。
3. 读回：6/6 属性、类型、值；`top=True`、EXPR 路径仍在。
4. **行为约束（重述）**：
   - apply 只在 value **> 0** 时写全局；0、负数、NaN 会被跳过（保留旧值）。
   - 原版比例以 UnitSpacingWidth=4300 为基准（1/2/2.5/4/5/10 倍）；整体改请同比例。
   - 没有范围/比值/长度校验，也没有告警；写坏了不一定有提示。
   - 第 7 字段 `DefaultFrontLineCompanyCount` 不在 NDF；不要加 PROP。
5. 启动进退局观察到达队形（AF-T1…T6）；异常即回滚。
6. 用 §10 的 AF-T1…T8 验证。

“21500 改 43000 / 10750” 之类的小步对照最稳；一次改一个字段。

### 8.4 只想影响一个单位？

别走本类（全局）。可选局部参数：公司模板的 `UnitListCompany.EspaceEntreMembreCompany` / `CompanyMergeRadius`（另一个机制）、单位的 Position/Behaviour 等，或克隆整单位链。但**不能**保证局部参数和本类有相同的队形语义。

### 8.5 验证清单

- [ ] `class-objs TModernWarfareArrivalFormationConstantes` 仍只有 #2；6 属性全在；OBJE offset 125、class 2、top=True。
- [ ] `expr #2 == $/GFX/Everything/ArrivalFormationConstantesWargame`。
- [ ] 对象 0 入 0 出未变。
- [ ] 改的字段是 Float32、>0、未引入 NaN/Inf；读回 6/6。
- [ ] 没有误改到 TFormationConstantes 或 EspaceEntreMembreCompany（§7）。

---

## 9. 坑（重点）

1. **不是模块**：没有 ControllerName、没有 ObjectReference，挂不进任何 `Modules` 表，也不在 selector 链上。
2. **0 入边 ≠ 死数据**：top=True、有 EXPR 名、EXE 有 TSingleton RTTI/工厂/vtable/apply 和 12 个读点。用 `nest_graph` 找不到它是正常的。
3. **没有名字字段**：无 ClassNameForDebug / _ShortDatabaseName / DescriptorId；只能 class 枚举或 id **2**。
4. **全局单例**：改 #2 影响所有走到达队形逻辑的公司/单位；无 per-unit 覆盖。克隆没用。
5. **apply 的 `>0` 守卫**：0、负数、NaN 不写全局 → 不会「关掉」间距，而是保留旧值（镜像初值 18275/5375/36550/10750/3225 或上次 apply 的值）。要很小就写一个很小的正数。
6. **6 个值共因子 4300**（1/2/2.5/4/5/10 倍）。只改一个会打破 船=陆×2、FrontLine=Width÷2 等关系。
7. **FrontLineMinimalSize 不会被 UnitSpacingWidth 自动带动**：静态初始化确实写它 = UnitSpacingWidth×0.5（1612.5），但 apply 用 NDF 的 10750 覆盖。
8. **EXE-only 的 `DefaultFrontLineCompanyCount`**（+0x34，UInt32）：NDF 未声明、PROP 表无此名，严格 schema 不能加；原生 0。它不是「启不启用本表」的开关——它决定 `min(1,count)×CompanySpacingWidth` 与是否走宽度取整分支。
9. **不是 TFormationConstantes**：那边 9 属性、按 OrdreCategory 类别码索引的 7 个 Float32 数组 + PositionTyranLargeur。本类是 6 个标量、没有类别、没有数组。别照搬它的下标记法/长度约束/告警。
10. **别混 `EspaceEntreMembreCompany`（4000/8000）**：它是每公司模板字段、有正常 NDF 引用，不是本类全局常量。
11. **没有告警**：本类 apply 不做任何检查；NaN 会被 comiss 跳过且无提示。改完要逐项读回、进游戏对照。
12. **raw ≠ 米**：米≈raw×7/520；直接写 300 当 300 m 会小 74 倍。原版不是整米，别凑整。
13. **11 个历史层全同值**（48574→131544）：别期望补丁改过它；要测就自己改。
14. **EXE 地址只对 Build 131544**（`WarGame3.exe.orig`）；别把 0xC85FC0 / 0x1DB7A28 等套到别的版本。
15. **TSingleton RTTI 存在 ≠ 有可直接调用的 getter**：没追到 getter/调用；NDF 层也没有任何连接。

---

## 10. 实验规格（全部 not_run；由 lead 统一测试通道执行）

| id | 做什么（只动隔离副本、先备份） | 判读 |
|---|---|---|
| **AF-T1** `baseline-arrival-layout` | 原版 #2 不变。训练/遭遇战调一个 ≥4 辆的 company（如 Company_T34_85M）从集结点/增援处到达，录屏量到达瞬间各单位中心间距、行列数；另用一艘登陆艇/舟艇载具作 Boats 基线。 | 量到 ≈289 m / ≈116 m（或至少随 AF-T2 线性变）→ 本类确实走这条到达队形；全不接近 → 可能别的队形系统，或换算不是 7/520。 |
| **AF-T2** `company-spacing-width` | 只改 CompanySpacingWidth：21500→43000（×2）与 →10750（÷2），C 原版；量公司/车辆簇的横向间距、排布宽度、首排单位数。 | 横向间距/排宽按比例翻倍/减半或可容单位数变化 → 公司级横向间距；无变化 → 该路径不消费它。 |
| **AF-T3** `company-spacing-depth` | 只改 CompanySpacingDepth：8600→17200（×2）或 4300（÷2，>0），C 原版；量前后行距/纵深；看 1.5×/1.55× 规则是否非线性。 | 纵深成比例 → 是纵深间距；若只在宽度足够时才变化 → 与 0xC836D9 的比较一致。 |
| **AF-T4** `boats-spacing` | 在能『舟艇/水上到达』的场景：只改 WidthBoats 43000→86000（A）与 DepthBoats 17200→34400（B），C 原版；对比水上与陆上到达是否分别变化。 | 只有水上随改值变化、陆上不变 → Boats 两值只在船标志命中时用（0xC8361B–0xC83638）；陆上也变 → 标志/解释错。 |
| **AF-T5** `unit-spacing-width` | 只改 UnitSpacingWidth：4300→8600（A）或 2150（B），C 原版；多单位公司到达稳定后量同排相邻单位中心距；看 0xAA371B 的比例、0xB20095 的队列是否也变。 | 同排单位间距线性变 → 单位间距；若宽/深不变而只单位间变 → 与 CompanySpacing* 区分开。 |
| **AF-T6** `frontline-threshold` | 只改 FrontLineMinimalSize：10750→21500（A）、5375（B）、1.0（C），原版对照。构造单点/近点/远点/长条队列到达；把目标点放在相距 ≈145 m 附近扫描，看是否有『朝向/轴对齐』或分组的突变。 | 行为在 ≈144.7 m 附近翻转 → 是几何阈值；完全无感 → 该场景没走 4 个谓词。此字段不一定有直接可见的间距。 |
| **AF-T7** `zero-negative-skip` | 只改 CompanySpacingWidth 为 0（A）、−1（B）、NaN（C）；另测 6 个全 0。启动进局，看是否回退到初值 18275（而非 0/异常）。 | 行为等同 18275 → 验证 >0 守卫；崩溃/异常 → 有其它读取或初始化顺序不同，推翻推断。 |
| **AF-T8** `hidden-company-count` | NDF 写不了 DefaultFrontLineCompanyCount。可选：只读内存/调试器把 [0x204D754] 改 1/2/3，看 0xC81BDD 的 min(1,count) 与 0xC81C91 分支的效果（超范围实验）；或核对 NDF 中不存在该属性。 | count≠0 → 乘数变 1、取整分支被跳过；看到不同到达宽度 → 证明该 EXE-only 字段的作用。NDF 写不了它，只用来说明纯数据下为何不生效。 |

---

## 11. 未决问题

1. **触发场景未定位**：本类是增援入场（从地图边进场）的队形、移动命令到达目标点的队形，还是两者共用？0xC81620 的 4 个上层入口（0xC83FB0 / 0xC91160 / 0xC9D9D0 / 0xD4DFA0）由脚本/命令回调链（0xD2C2B0 等）调用；没有在游戏里观察过。
2. **0xC81740 / 0xC83390 的完整算法**：只读到全局读点与若干公式（取整、max、1.5×/1.55×）；带朝向矩形构造、行列数规则、怎样最终变成单位位置未完全反推。
3. **FrontLineMinimalSize 的『front line』到底指什么**：4 个距离谓词语义方向不完全一致（near / span> / far / 候选点）；也许是不同的筛选/合并判定，哪一个用于哪一步未定。
4. **DefaultFrontLineCompanyCount 的作用**：只静态知道 count==0 走取整分支、非 0 时用 min(1,count)×CompanySpacingWidth；为什么 NDF 声明缺失、有没有别处（脚本/存档/调试）写 [0x204D754]？全 .text 未发现其它写点。
5. **Boats 标志**：0xC8361B–0xC83638 的掩码与 0x4000 位的来源未解码（从字段名+2 倍关系推断是船）；哪些单位/到达类型会命中、是否也影响 0xC82600 的 (2 或 10) 分支未证。
6. **单位换算**：raw×7/520≈米 是全库口径推断，本类没有文档直接写；是否还有额外缩放未实测。
7. **静态初值 18275/5375/36550/10750/3225 与 NDF 值不同**：它们是否只是 pre-apply 默认？是否所有路径都在 apply 之后使用？未动态验证。（CRT 初始化的 1612.5 也不是最终值。）
8. **apply 的调用时机/次数未证**：vtable slot7 是间接调用（没找到直接 call 0xC85FC0）；可能由 top 常量 apply 遍历或 EXPR 名解析触发。TSingleton 的 getInstance 也未追到。
9. **UnitSpacingWidth 的其它使用点**（0xAA371B 的比例限幅、0xB20095 的队列）属于哪个子系统？只读局部，不知道是否与到达成队共享场景。
10. **0xC82600 的 (2 或 10)×CompanySpacingWidth**：2/10 与 Boats 相关还是别的标志？只见 byte [ebp−0x65]（由 0xCC39B0 对对象标志求值而来），未确认是船。
11. **TSingleton 与 TFormationConstantes 的『无 TSingleton』差异**意味着什么？是否只有本类会被模板单例取用？未追到实际取用点。
12. **其它构建/更新层**：本轮扫了工作区内 11 个历史层 + 当前 VFS 12,093 个 ndfbin；其它安装版本未检查。

---

## 12. 来源与查过什么

**仓库内数据 / 文档**

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（档案字段）、§3（只读子 Agent 规则）
- [schema_reference.json](../../../data/reports/schema_reference.json) → TModernWarfareArrivalFormationConstantes（objects=1；6 props，used=1/total=1/fill=1.0；sample 8600.0 / 17200.0 / 21500.0 / 43000.0 / 10750.0 / 4300.0；自动直译仅作线索）
- [class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) → 6 × Float32；无 DefaultFrontLineCompanyCount
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) 的 TModernWarfareArrivalFormationConstantes 行（1 实例 / 6 属性）
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.1–1.4（CLAS/PROP/OBJE/TOPO/EXPR、严格 schema、Float32）
- [DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001（本类没有 Reference/import 字段，未受 0x09+0xAAAAAAAA 误读影响）
- [everything.ndfbin](../../../data/ndf/everything.ndfbin)（sha256 见页首；本轮全量重算：375 类 / 126,019 对象 / 1,996 属性 / 30,258 top / 15,874 EXPR）
- [WarGame3.exe.orig](../../../data/orig/WarGame3.exe.orig)（sha256 见页首；Build 131544；只读 capstone 反汇编）
- 11 个历史 NDF 层 `data/orig/_ndfL_{48574,49125,49964,58710,59095,59638,68335,72352,116084,130278,131544}.orig`（逐层读 `pc\ndf\patchable\gfx\everything.ndfbin` 复核：同值）
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L8562–8563（`TModernWarfareArrivalFormationConstantes` 与 `TSingleton<...>`）
- [re_xrefs.pkl](../../../archive/shelved/reverse_engineering/re_xrefs.pkl)（旧 xref 索引；本类 globals 的查漏以 raw imm32 扫描补全）
- 邻档：[TFormationConstantes.md](TFormationConstantes.md)（同型顶层队形常量深档；§4.1 相邻常量表、§5 的 EXE 技巧）、[TAirplaneConstantesModernWarfareDescriptor.md](TAirplaneConstantesModernWarfareDescriptor.md)（同型 top 常量、EXE 分析范式）、[TCurrentSavingVersion.md](TCurrentSavingVersion.md)（同型 top-level 常量）
- [audit_j20_native.py](../../../archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py) L93–116（EXPR 树遍历方法）
- [00-overview.md](../00-overview.md) L66、[NDF_WEAPONS.md](../../NDF_WEAPONS.md)（全库距离换算 raw×7/520=米）
- [values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md) L12（metres = raw / 74.2857142857；并提醒换算只适用于对应 control）
- rd_mod 文档：`archive/research/rd_mod-src/development/docs/`（grep 本类/字段 0 命中）

**社区 / 网络（外部，未信任；只取线索）**

- 2026-12-22 web_search 检索：`TModernWarfareArrivalFormationConstantes`、`ArrivalFormationConstantesWargame`、`CompanySpacingWidth CompanySpacingDepth Wargame Red Dragon`、`FrontLineMinimalSize Wargame`、`Wargame Red Dragon arrival formation company spacing`、`Wargame Red Dragon modding formation constants` → **无直接命中**；未找到公开字段文档。
- 社区资料（仅线索，均未直接覆盖本类）：[ResidentMario/wargame](https://github.com/ResidentMario/wargame)（Wargame 单位数值手册）、[ResidentMario/wargame-data](https://github.com/residentmario/wargame-data)、[TK3600 Wargame-Red-Dragon-modding-wiki 的 cheat sheet](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)。
- 本地全库 grep（`ModernWarfareArrivalFormationConstantes|ArrivalFormation|CompanySpacing|FrontLineMinimalSize|UnitSpacingWidth`）：除本档/相邻档案/schema/字典/coverage 外没有其它说明。

**工具**：`core/ndf.py`、`core/ndf_explore.py`、`core/edat.py`、`core/game_data.py`；本轮只读脚本在 `%TEMP%`，未写入仓库其它位置。

---

> **一句话结论**：`TModernWarfareArrivalFormationConstantes #2` 是 6 个 Float32 的全局『到达队形』常量表——CompanySpacingWidth/Depth（21500/8600）、Boats 对应值（43000/17200，2 倍）、UnitSpacingWidth（4300，公因子）与 FrontLineMinimalSize（10750）——EXE 的 apply 0xC85FC0 按 `>0` 写入 6 个全局，消费簇 0xC81620→0xC81740 / 0xC82600→0xC83390 把它用于到达编队几何；还有一个 NDF 未声明、原生为 0 的 `DefaultFrontLineCompanyCount`。所有游戏内效果尚待 AF-T1…T8。
