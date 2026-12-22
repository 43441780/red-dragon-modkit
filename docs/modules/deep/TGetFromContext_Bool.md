# TGetFromContext_Bool · 从上下文获取·布尔（深度档案）

> 类名 `TGetFromContext_Bool` · class_id **20** · **1 个实例** · **2 个声明属性**（Name / Variability） · `_ShortDatabaseName` **0/1**
> 状态 **needs_test**（数据/引用图/公式重建确定；Name 查找规则、bool 值来源、TConstantBool 能否替换、Variability 语义未测） · 作者 `deep-ctx-bool` · 2026-12-22
> 对应 JSON：[data/modules/deep/TGetFromContext_Bool.json](../../../data/modules/deep/TGetFromContext_Bool.json)

**一句话**：它不是单位模块，而是 `Eugen::Evaluable` 的**布尔「从求值上下文取值」叶子**——只有 `Name=InTheMoreTheBest` 与 `Variability=TRAN[29] System` 两个标量，无 Value、无出引用；唯一实例 `#66` 只作 `TFunctionCall #54.EffectiveParams[3]` 的实参，经 `TAlias #84 inTheMoreTheBest:bool` 直接作 `#81` IF 的 `Param0`，决定 `BonusEvaluator` 取 `inPercent` 还是 `100 − inPercent` 因子。

**目录**

- [0. 一句话 / 结论摘要](#0-一句话--结论摘要)
- [1. 它做什么：Evaluable 的布尔上下文取值叶子](#1-它做什么evaluable-的布尔上下文取值叶子)
- [2. 声明属性（全部 2 个）](#2-声明属性全部-2-个)
- [3. 唯一实例全值](#3-唯一实例全值)
- [4. 引用关系](#4-引用关系)
- [5. 布尔语义：BonusEvaluator 的二选一](#5-布尔语义bonusevaluator-的二选一)
- [6. 怎么用 / 怎么改](#6-怎么用--怎么改)
- [7. 坑（TL;DR）](#7-坑tldr)
- [8. 证据与来源](#8-证据与来源)
- [9. 实验规格（全部 not_run）](#9-实验规格全部-not_run)
- [10. 未决问题](#10-未决问题)
- [附录 A · 1 实例 / 调用 / 闭包 / exe 键速查](#附录-a--1-实例--调用--闭包--exe-键速查)

---

## 0. 一句话 / 结论摘要

| 问题 | 结论 | 证据强度 |
|---|---|---|
| 它是什么 | `Eugen::Evaluable` 的**布尔**上下文 getter 叶子；RTTI `TGetFromContextWithExpectedType<_N>`（`_N=bool`），exe 类名 `TGetFromContext_Bool` | RTTI + exe 类名 + 槽位；高可信，未反编译 |
| 有多少 | **1 个**：`#66` | 全库只读解析，确定 |
| 声明属性 | 只有 `Name`（TableString，136）与 `Variability`（TransTableReference，137）；**无** `_ShortDatabaseName`、无 Value、无 debug 名 | 全量复核，确定 |
| 唯一值 | `Name=InTheMoreTheBest`（STRG 23）、`Variability=TRAN[29] System` | 全量复核，确定 |
| 在哪 | 唯一 top-level 宿主 `TModernWarfarePlayerXPCalculatorDescriptor #50`（16 属性、0 入边、63 对象闭包） | BFS，确定 |
| 怎么被用 | 1 条入边：`#54 TFunctionCall.EffectiveParams[3]` → `#67 BonusEvaluator.Params[3]` `TAlias #84 inTheMoreTheBest:bool` → `#81.Param0`（IF 条件） | 入边穷举 + 槽位对齐，确定 |
| 出引用 | **0**（两个属性全是标量） | 确定 |
| 下游 | `#81 IF(cond){#97}else{#98}`；`#97=(#103×#83)`、`#98=(#103×#104)`；`#103=(#108÷#109)`、`#108=(#77×#82)`、`#109=1000.0`、`#104=(#92−#83)`、`#92=100` | 表达式树重建，确定（IF/运算符按既有 errata） |
| 共享 | getter 本身不共享（入度 1）；`TAlias #84` 被两处引用（`#67.Params[3]` + `#81.Param0`） | 确定 |
| T-34 / `/unit` | `Unit_T34_85M #19914` 的 295 对象闭包 **0** 个本类（`TGetFromContext_*` 全 0）；project.json 0；表编辑器 `others` 可见（1 个） | BFS + 文件计数，确定 |
| 运行时 | 是否按名读、大小写/缺键/类型规则、bool 值由谁产生、`TConstantBool` 能否替换 **未测** | needs_test |

> 状态：**needs_test**。静态事实（1 实例 / 1 入边 / 0 出边 / 值 / 公式 / T-34=0 / exe 12 键逐字一致）均已按 `data/ndf/everything.ndfbin` 只读重解析复核；运行时语义只有间接证据。

---

## 1. 它做什么：Evaluable 的布尔上下文取值叶子

`TGetFromContext_Bool` 是 `Eugen::Evaluable` 求值树里的叶子节点，按名字从当前求值上下文读一个 **bool**。它不持有值、不做运算、不引用对象。

### 1.1 RTTI 与 exe 类名

`archive/shelved/reverse_engineering/re_rtti.txt`：

| 行 | 符号 | 说明 |
|---|---|---|
| 15206 | `TGetFromContext@Evaluable@Eugen` | 基类：从 Evaluable 求值上下文取值 |
| 15251 | `TGetFromContextWithExpectedType<_N>@Evaluable@Eugen` | **bool** 特化（`_N` = bool）→ 对应 NDF 类 `TGetFromContext_Bool` |
| 15263–15264 | `TTypedEvaluableGetFromContext<_N,$00/$0A>@Evaluable@Eugen` | bool 的两个缓存特化（与其它类型成对出现，既有档读作立即/缓存版本） |
| 666 | `TVariability@Evaluable@Eugen` | Variability 标签类型 |
| 15189–15192、15297 | `PBVTVariability` property traits | 同上 |
| 14110–14112 / 14465 / 14477 | `TIntrinsicCall_1/2/3Param`、`TTernaryIntrinsic`、`TIfThenElse` | 下游 IF 条件节点的旁证 |

`data/orig/WarGame3.exe.orig` 只读字节扫描（未反编译）：

- `TGetFromContext_Bool` @ **23257216**（类名表最后一项）。
- 同表前面依次是 `TGetFromContext` @23256320、`_Float` @23256408、`_Float2/3/4`、`_I32` @23256728、`_U32` @23256804、`_String` @23256880、`_WString` @23256960、`_FileName` @23257040、`_LocalisationToken` @23257124。
- 类型名区从 22329756 起：`bool` @22329756、`u8`、`int`、`unsigned`、`i64`、`u64`、`i16`、`u16`、`float`、`double`、`estring` @22329816、`ewstring` @22329824。
- exe 类名表有更多同族类（`_Float2/3/4`、`_FileName`、`_LocalisationToken`、`_WString`），NDF 只用了 5 个：Float / I32 / U32 / String / Bool。

### 1.2 唯一宿主与整条链

```
TModernWarfarePlayerXPCalculatorDescriptor #50   （top-level、0 入边、该类唯一）
  BonusEvaluable ──────────────► TFunctionCall #54
      _ShortDatabaseName = BinopCall 方括号形式（STRG 13，不是函数名）
      EffectiveParams = [ #63 U32 InGameDurationXP,       slot 0
                          #64 Float InWinStreakMultiplier, slot 1
                          #65 U32 InPercent,               slot 2
                          #66 Bool InTheMoreTheBest ]      slot 3  ◄── 本类
      Function ─────────────────► TFunctionDeclaration #67 "BonusEvaluator"
          Code ─────────────────► TIntrinsicCall_3Param #81 (IF)
              Param0 ───────────► TAlias #84 inTheMoreTheBest:bool  ◄── 同一 bool，直接作条件
              Param1 ───────────► TIntrinsicCall_2Param #97
              Param2 ───────────► TIntrinsicCall_2Param #98
          Params = [ #77 inGameDurationXP:unsigned,
                     #82 inWinStreakMultiplier:float,
                     #83 inPercent:unsigned,
                     #84 inTheMoreTheBest:bool ]              slot 3
```

- `#67.Params` 与 `#54.EffectiveParams` **4/4 槽位对齐**；bool 在槽 3，`getter.Name=InTheMoreTheBest` 与 `TAlias._ShortDatabaseName=inTheMoreTheBest` 只差首字母大小写（45 槽里 12 个 exact、33 个 case-only 的常态）。
- `#84` 不是仅仅声明的死形参：它同时被 Code 根 `#81.Param0` 引用（入度 2）。
- 全库 **1 个 bool TAlias、1 个 bool 槽、1 个 bool getter**，全部在这一条链上。

### 1.3 宿主 #50 的 16 个属性

| 类型 | 值 |
|---|---|
| 11 个 `XPMultiplier*` Float32 | `XPMultiplierTotalVictory` 1.0、`MajorVictory` 0.9、`MinorVictory` 0.8、`TotalDefeat` 0.4、`MajorDefeat` 0.5、`MinorDefeat` 0.6、`Draw` 0.7、`Skirmish` 0.8、`Campaign` 1.0、`Multi` 1.0、`Ranked` 1.2 |
| 5 个 `*Evaluable` ObjectReference | `GameDurationXPEvaluable`→#51、`VictoryLevelXPEvaluable`→#52、`WinstreakMultiplierEvaluable`→#53、`BonusEvaluable`→#54、`TotalXPEvaluable`→#55 |

这 11 个浮点**没有出现在** 5 个 Evaluable 的 Code 树里（可能由 C++ 侧读取）；本类只沿 `BonusEvaluable` 链影响 `#54`。

### 1.4 exe 里的 12 个 XP 上下文键名（重要旁证）

`WarGame3.exe.orig` 22789712–22789943 连续存放 12 个 4 字节对齐的字符串，恰好是 #50 闭包内 12 个不同 `getter.Name`（13 个 getter，`InGameDurationXP` 两处）：

`InGameDuration`、`InGameDurationXP`、`InVictoryLevelMultiplier`、`InWinstreak`、`InWinStreakMultiplier`、`InPercent`、**`InTheMoreTheBest` @22789824**、`InVictoryLevelXP`、`InKillsBonusXP`、`InCommandPointsBonusXP`、`InCasualtiesBonusXP`、`InTotalXPMultiplier`。

**12/12 逐字相同**（不是仅大小写）。这强烈支持「`Name` 就是引擎登记的求值上下文键」；但看不到值的生产者，也不能证明按名查找的细则。

### 1.5 它不是什么

- 不是模块（不在任何 `Modules`）、不是单位字段、不是 `TConstantBool`、没有 Value / 默认值 / `_ShortDatabaseName`。
- **不经过 `TIntrinsicCall_2Param`**：没有 `bool == true` 之类的比较节点；布尔作为 `TAlias #84` 直接喂给 `#81.Param0`。`TConstantBool` 两个实例全库只被 `TActionCall`/`TPinnableValue` 引用，不在任何 Evaluable 表达式里。
- 不是只属于某个单位：宿主是全局 top-level 单例。

---

## 2. 声明属性（全部 2 个）

| 属性 | prop_id | 类型 | 填充 | 一句话 |
|---|---:|---|---:|---|
| `Name` | 136 | TableString | **1/1** | 求值上下文键名 = `InTheMoreTheBest`（STRG 23） |
| `Variability` | 137 | TransTableReference | **1/1** | `TRAN[29] System` 标签（不是数值 29，也不是变化幅度） |

对象形状固定：1/1 都是 `[Name, Variability]`，无其它属性；无 `_ShortDatabaseName`（0/1）；无 `ClassNameForDebug`。

### 2.1 `Name` — 上下文键（不是显示名）

- 1/1 = **`InTheMoreTheBest`**（STRG 索引 23）。字符串 23 在全库只出现 1 次属性单元格，正是 `#66.Name`。
- 与 `TAlias #84._ShortDatabaseName` = `inTheMoreTheBest`（STRG 40）**只差首字母大小写**。
- 它在 `#54.EffectiveParams[3]` 作第 4 个实参，交给 `#67.Params[3]` 的 `bool` 形参。
- **schema_reference 的「名称（直译）」与旧 component_audit 的「本地化名称 token（弹药名）」都是误标**；类型是 TableString，值是程序参数名，不是本地化 token。
- 改法：`TableStore.set_cell(66,'Name','str:新键')`；`NdfEditor.set_scalar` 不支持 TableString。改它只换 `#54` 的第 4 个实参（getter 唯一入边），但新键必须真由引擎以 bool 注入——全库没有第二个 bool 键可抄（其余 XP 键是 float/unsigned）。

### 2.2 `Variability` — `System` 标签

- 原始值 29 → `n.trans[29]="System"`。`n.trans` 邻位：27=`Variability`（枚举表名）、28=`Fx`、29=`System`、30=`EvaluableIntrinsics`、31=`ifte`。
- 全库 5 个 `TGetFromContext_*` 类 55/55 都是 `System`。本类 1/1。
- 不是「变化幅度」，不要写 `tran:Variability`，也不要写成数字 29。引擎是否读它未知；删除/换 `Fx` 未测（`ctxbool_t08`）。

---

## 3. 唯一实例全值

| id | 类 | Name | STRG | Variability | 属性顺序 | top | 入度 | 出边 |
|---:|---|---|---:|---|---|---:|---:|---:|
| **66** | TGetFromContext_Bool | `InTheMoreTheBest` | 23 | `TRAN[29] System` | Name, Variability | False | **1** | **0** |

调用 / 槽位 / 别名：

| 字段 | 值 |
|---|---|
| host | `#50 TModernWarfarePlayerXPCalculatorDescriptor`（唯一实例，top-level，0 入边） |
| host field | `BonusEvaluable` |
| call | `#54 TFunctionCall`（`_ShortDatabaseName`=STRG 13 `BinopCall_…[]`） |
| slot | **3**（0 起） |
| function | `#67 TFunctionDeclaration "BonusEvaluator"` |
| code | `#81 TIntrinsicCall_3Param`（IF/ifte；raw Intrinsic 30） |
| alias | `#84 TAlias`：`_ShortDatabaseName=inTheMoreTheBest`（STRG 40）、`ExpectedType=bool`（STRG 41） |
| Name ↔ alias | **case_only**（`InTheMoreTheBest` vs `inTheMoreTheBest`） |
| 槽位映射 | `#63 U32 InGameDurationXP` ↔ #77；`#64 Float InWinStreakMultiplier` ↔ #82；`#65 U32 InPercent` ↔ #83；**`#66 Bool InTheMoreTheBest` ↔ #84** |

---

## 4. 引用关系

### 4.1 出引用 = 0

- 两个属性都是标量：`Name`=TableString，`Variability`=TransTableReference。没有任何 ObjectReference / List / Map。
- 不指向 TAlias、TConstantBool、TConstant* 或任何 Evaluable。

### 4.2 入引用 = 1 条

| 父对象 | 类 | 属性 | 槽位 |
|---|---|---|---:|
| `#54` | TFunctionCall | `EffectiveParams` | **[3]** |

- 递归遍历全库 126,019 个对象的所有引用字段：只有这一条父边；无 2Param/3Param/TAlias/TPinnableValue 直接引用 `#66`。
- `#66` 无 top-level、无孤儿、无共享。
- 入边相关：`#84` 有 2 条（`#67.Params[3]` + `#81.Param0`）；`#81` 入度 1（`#67.Code`）；`#67` 入度 1（`#54.Function`）；`#54` 入度 1（`#50.BonusEvaluable`）；`#50` 入度 0。

### 4.3 与 TAlias 的配对

`#54.EffectiveParams` 与 `#67.Params` 4/4 按槽位和类型对齐（Float 20 / U32 11 / I32 10 / String 3 / **Bool 1** 是全库 45 槽的构成）。本类是唯一 bool 槽：槽 3，`Name=InTheMoreTheBest` 对应 `#84 inTheMoreTheBest:bool`（仅大小写差异）。

**注意方向**：`#66` 只提供 `#54` 的第 4 个实参；表达式里 `#81.Param0` 引用的是 `TAlias #84`，不是 `#66`。改 `#66.Name` 改的是「条件读到什么」，改 `#84` / `#81.Param0` 改的是「条件本身」。

### 4.4 共享与闭包

- getter 不共享（唯一布尔槽）。
- `TAlias #84` 共享于 Params 声明与 IF 条件（2 条入边）。
- 闭包（BFS 含根）：`#66`=1；`#54`=18；`#67`=13；`#81`=12；`#97`=7；`#98`=9；`#50`=63。
- `#50` 闭包 63 对象：宿主 1、TFunctionCall 5、TGetFromContext_U32 9、TFunctionDeclaration 5、TGetFromContext_Float 3、**TGetFromContext_Bool 1**、TIntrinsicCall_3Param 3、TAlias 12、TIntrinsicCall_2Param 18、TConstantInteger 3、TConstantFloat 3。

### 4.5 T-34 与编辑器可见性

- `Unit_T34_85M #19914` 的 295 对象可达闭包：`TGetFromContext_*` 全 0（Bool 0）、TAlias 0；`#50`/`#54`/`#66`/`#84` 都不在闭包。
- `data/editor/project.json` 中 `TGetFromContext_Bool`、`InTheMoreTheBest`、`TModernWarfarePlayerXPCalculatorDescriptor`、`BonusEvaluator`、`BonusEvaluable`、`TGetFromContext` 计数均 0；`/unit` 无入口。
- `core/table_store.py` 的 `TableStore().tables()['others']` 有 `{id:'TGetFromContext_Bool', count:1, title:'从上下文获取·布尔', title_source:'hand'}`——只能在通用表编辑器看/改。
- `core/assemble_model.py` 没有表达式 op；`/unit` 不能造表达式树。
- 静态不可达 ≠ 运行时无关：`#50` 是 top-level 唯一实例、0 入边，引擎可能按类取用（XP 结算）；是否在 T-34 对局触发未测（`ctxbool_t11`）。

---

## 5. 布尔语义：BonusEvaluator 的二选一

Code `#81` 的树（只读 dump）：

```
#81 TIntrinsicCall_3Param  IF (raw Intrinsic 30 = ifte)
├─ Param0 → #84 TAlias inTheMoreTheBest:bool
├─ Param1 → #97 TIntrinsicCall_2Param  *   (raw 31)
│            ├─ Param0 → #103 TIntrinsicCall_2Param  /  (raw 35)
│            │            ├─ Param0 → #108 TIntrinsicCall_2Param  *  (raw 31)
│            │            │            ├─ Param0 → #77 TAlias inGameDurationXP:unsigned
│            │            │            └─ Param1 → #82 TAlias inWinStreakMultiplier:float
│            │            └─ Param1 → #109 TConstantFloat 1000.0
│            └─ Param1 → #83 TAlias inPercent:unsigned
└─ Param2 → #98 TIntrinsicCall_2Param  *   (raw 31)
             ├─ Param0 → #103
             └─ Param1 → #104 TIntrinsicCall_2Param  −  (raw 34)
                          ├─ Param0 → #92 TConstantInteger 100
                          └─ Param1 → #83 TAlias inPercent:unsigned
```

还原：

```
IF(inTheMoreTheBest) {
    (((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * inPercent)
} ELSE {
    (((inGameDurationXP * inWinStreakMultiplier) / 1000.0) * (100 - inPercent))
}
```

- **true → 乘 `inPercent`；false → 乘 `100 − inPercent`。**
- `#81` 的运算符按 `_ShortDatabaseName`/既有 3Param errata 读作 IF；`#97/#98/#108` 的 `Intrinsic` raw=31 读作 Mul、`#103` raw=35 读作 Div、`#104` raw=34 读作 Sub。**raw 是 EvaluableIntrinsics 内码，不是 `n.trans` 下标**（按 `n.trans` 读会把 `*` 读成 `ifte`、`/` 读成 `IntrinsicOperatorSub`）。
- `#77/#82/#83` 被多处共享：`#77` 入度 4（#60 与 #67 的 Params[0] + #76/#108 两处 2Param）、`#82` 入度 2（#67.Params[1] + #108.Param1）、`#83` 入度 3（#67.Params[2] + #97.Param1 + #104.Param1）。改它们时先数父。
- `inTheMoreTheBest` 的**名字语义未证**：只能确定分支方向。它由谁置真/假、与模式/胜负/连胜/时长有什么关系，均未知（见 §10）。

---

## 6. 怎么用 / 怎么改

### 6.1 找槽（先定位）

`#50.BonusEvaluable → #54 → Function #67 BonusEvaluator → Code #81 → Param0 #84`；`#54.EffectiveParams[3] = #66`，`#67.Params[3] = #84`。别把 `#54._ShortDatabaseName` 当函数名（它是通用 `BinopCall` 模板名）。

### 6.2 改法（影响面从小到大）

1. **换上下文键**：改 `#66.Name`。全库没有第二个 bool 键；其余 11 个 XP 键不是 bool。测试时克隆 `#66`、改 Name、只重指 `#54.EffectiveParams[3]`。
2. **固定/翻转条件**：改 `#81.Param0`（把 `#84` 换成 `TConstantBool #103335`=True 或 `#106674`=False），或交换 `#81.Param1`(#97)/`Param2`(#98)。TConstantBool 原版只用于 TActionCall/TPinnableValue，能否被 IF 接受未测。
3. **改公式**：`#97/#98/#103/#104/#108` 的常量/操作数（`#92=100`、`#109=1000.0`），`#83` 的两个使用点。它们共享度高（见 §5）。
4. **新增 bool 形参**：`#67.Params` 末尾加 TAlias（`ExpectedType=bool`）、`#54.EffectiveParams` 同槽加 `TGetFromContext_Bool`（Name 对齐）、Code 里引用；不要重排原 4 槽。
5. **Variability**：保持 `tran:System`；不要写数字。

### 6.3 写值格式 / 工具

- `Name` 是 TableString：`NdfEditor.set_scalar` 不支持；用 `TableStore.set_cell(66,'Name','str:InTheMoreTheBest')`（`parse_text` 的 `str:` 语义）。
- `Variability`：`tran:System`（同样不是 `set_scalar` 支持的类型）。
- 克隆对象/加字符串：`core/ndf_build.py` 的 `clone_object(cont, doc, oid)` / `add_string(cont, text)`。
- 只做测试副本，先备份；不要改原版 `data/ndf/everything.ndfbin`，也不要改全局 STRG 表。

### 6.4 隔离 / 验证

- `#50` 是全局 top-level 单例（唯一实例、0 入边）：就地改会影响所有走该 XP 计算器的结算，不是 T-34 私有。隔离需整链克隆（`#50 → #54 → #67 …` 并改宿主字段指向克隆）；`/unit` 没有表达式 op。
- NDF 启动时加载，改完需重启游戏（本档案不启动游戏，所有运行时实验为 `not_run`）。

---

## 7. 坑（TL;DR）

1. **schema 自动释义与旧档误标**：Name 不是「名称（直译）」/「本地化名称 token（弹药名）」；Variability 不是「变化幅度」。见 §2。
2. **只有 2 个声明属性**，没有 `_ShortDatabaseName`（0/1），也没有 `ClassNameForDebug`。不要照抄 Float（9/29）/ I32（1/11）。
3. **拼写**：`InTheMoreTheBest`（不是 Better）；alias 是 `inTheMoreTheBest`（小写 i）。只差大小写是常态，不要统一大小写。
4. **Variability raw 29** 是 TRAN 下标 → `System`；`n.trans[27]` 才是枚举表名 `Variability`，28=`Fx`。不是数值 29。
5. **唯一实例/唯一 bool 槽/唯一 bool 上下文键**：全库只有 `#66`；不要找第二个样本。
6. **getter 不共享，TAlias 共享**：`#66` 入度 1；`#84` 入度 2（Params[3] + IF 条件）。改 `#84` 会同时动声明与条件；改 `#66.Name` 只改读入值。
7. **bool 不走 2Param**：没有 `bool == true`；`#81.Param0` 指向 TAlias `#84`，不是 `#66`。别去 2Param 里找本类。
8. **TConstantBool 不在表达式里**：`#103335`(True)、`#106674`(False) 只被 TActionCall/TPinnableValue 引用。替换 #66 或 #84 是未测假设。
9. **`#54._ShortDatabaseName` 是 `BinopCall…[]`**，不是函数名；函数名在 `#67`。
10. **Intrinsic raw 是枚举内码**：30=ifte、31=Mul、34=Sub、35=Div、38=Equal…；别按 `n.trans[raw]` 读（会错位）。
11. **4 槽对齐**：bool 固定槽 3；别与槽 2 的 U32 InPercent 交换。
12. **`#50` 是全局单例**：就地改影响所有使用该 XP 计算器的结算，不是 T-34 私有，也不是单位模块。
13. **T-34 闭包 0 / project.json 0 / `/unit` 看不到** ≠ 运行时无关；top-level 单例会由引擎按类取用（未测）。
14. **没有 Value/默认值**：不是 TConstantBool；删 Name/空 Name 时回退/报错未知，别靠删属性「关闭」。
15. **Name 是 TableString**：`set_scalar` 不支持；用 `TableStore.set_cell` + `str:`；别改全局 STRG。
16. **语义未证**：只能证明 true→inPercent、false→100−inPercent；不知道什么状态把 `inTheMoreTheBest` 设为真。
17. **宿主的 11 个 XPMultiplier* 浮点不在 Code 树里**；不要认为 bool 分支影响它们。
18. **别把兄弟类字段套过来**：全族仅 5 个类有 Variability（55/55 System），只有 Float/I32 少数实例带 SDN。
19. **exe 的 12 键逐字一致**只支持「Name 是登记键名」，不证明查找细则或值来源；未反编译。
20. **模式归属未证**：`TModernWarfarePlayerXPCalculatorDescriptor` 是否就是某具体模式（现代战争/标准多人/战役）的 XP 结算、是否 T-34 对局触发，NDF 无入边。
21. **别混淆 TRAN 名字**：`System`、`EvaluableIntrinsics` 只是枚举项；Variability 属性全族只有 raw 29。
22. **旧浅层档不收录本类**（`03-visual.md` / `00-overview.md` grep 0），旧 component_audit 的 Name 释义错。
23. **别混淆近名 bool 类**：`TConstantBool`（2 个：`#103335` True、`#106674` False）、`TEugBBoolean`（1 个：`#125788`，只有 Value=True）、`TModuleSelectorCondition_ParamEquals_Boolean`（1 个：`#108459`，只有 ParamId=23，模块选择条件）都不是求值 getter，也都与 `#66` 无引用关系。

---

## 8. 证据与来源

### 8.1 数据（只读复核）

- `data/reports/schema_reference.json → TGetFromContext_Bool`：objects=1；props 仅 `Name`（TableString，used 1/1，fill 1.0，samples `[23]`，meaning「名称（直译）」）与 `Variability`（TransTableReference，used 1/1，fill 1.0，samples `[TRAN System]`，meaning「变化幅度」）。
- 只读重解析 `data/ndf/everything.ndfbin`：126,019 对象 / 375 类 / 30,258 top；`class_id=20`；仅 `#66`；2 属性、顺序 `[Name, Variability]`、prop_id 136/137；top=False；出边 0。
- 值：Name 字符串下标 23 → `InTheMoreTheBest`（全库只此 1 个单元格）；Variability 29 → `System`。
- 入边穷举：`#66` ← `#54.EffectiveParams[3]`（1 条）；`#84` ← `#67.Params[3]` 与 `#81.Param0`（2 条）。
- 链：`#50.BonusEvaluable`→#54；`#54.Function`→#67；`#67.Code`→#81；`#81.Param0`→#84、`Param1`→#97、`Param2`→#98；`#81` 内 `#97=(#103×#83)`、`#98=(#103×#104)`、`#103=(#108÷#109)`、`#108=(#77×#82)`、`#109=1000.0`、`#104=(#92−#83)`、`#92=100`。
- 槽位 4/4 对齐（`#63/#64/#65/#66` ↔ `#77/#82/#83/#84`）；槽 3 的 getter Name 与 alias 名 case-only。
- 闭包：`#66`=1、`#54`=18、`#67`=13、`#81`=12、`#97`=7、`#98`=9、`#50`=63（构成见 §4.4）；全族 55 个 `TGetFromContext_*` 全为 `System`；45 个 EffectiveParams 槽中 bool 1。
- `Unit_T34_85M #19914` 闭包 295 对象：本类 0、`TGetFromContext_*` 0、TAlias 0；project.json 相关字符串全 0。
- pre-restore：`archive/builds/pre-restore/everything_live.ndfbin` 同 126,019 / 375，`#66/#50/#54/#67/#81/#84` 同值。
- `core/table_store.py`：`tables()['others']` 有 TGetFromContext_Bool / count 1 / 从上下文获取·布尔；`parse_text` 支持 `str:`/`tran:`；`set_cell` 支持 TableString。`core/ndf_edit.py` 的 `set_scalar` 只支持数值/Bool。`core/assemble_model.py` 无表达式 op。
- `TConstantBool`：2 个实例 `#103335` True、`#106674` False，只有 Value 属性；只被 TActionCall / TPinnableValue 引用，未被任何 Evaluable 表达式引用。

### 8.2 RTTI / exe

- `archive/shelved/reverse_engineering/re_rtti.txt`：15206、15251、15263–15264、666、15189–15192、15297、14110–14112、14465、14477。
- `data/orig/WarGame3.exe.orig`（只读字节搜索，未反编译）：`TGetFromContext_Bool` @23257216；类名表 23256320–23257216；**12 个 XP 上下文键名连续表 22789712–22789943**（与 #50 的 12 个不同 getter.Name 逐字相同；`InTheMoreTheBest` @22789824）；类型名区 22329756 起（`bool` @22329756、`estring` @22329816、`ewstring` @22329824）。

### 8.3 已有深档交叉

`TAlias`（#84 inTheMoreTheBest:bool、45 槽/41 别名）、`TFunctionCall`（#54 4 槽、bool 槽 3）、`TFunctionDeclaration`（#67 四参、公式 #81）、`TIntrinsicCall_3Param`（#81.Param0=#84，全库唯一非 2Param 条件）、`TIntrinsicCall_2Param`（Intrinsic errata）、`TGetFromContext_Float/U32`（#50 闭包 63、3 Float/9 U32/1 Bool）、`TConstantBool`（不在表达式）均一致。

### 8.4 社区 / 文档检索（查过什么）

- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/effects.md`：通读/grep，只有特效参数，无 GetFromContext / Evaluable / InTheMoreTheBest。
- `archive/research/rd_mod-src/development/docs/*.md`：grep GetFromContext / Evaluable / InTheMoreTheBest / TFunctionDeclaration = 0。
- `archive/research` 全树（*.md、*.cs、*.ts、*.py、*.json、*.txt）grep `GetFromContext|InTheMoreTheBest|TFunctionDeclaration|Evaluable` = 0 命中。
- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`：无 GetFromContext 命中。
- `web_search`：`Wargame Red Dragon InTheMoreTheBest`、`Wargame Red Dragon TGetFromContext_Bool`、`TModernWarfarePlayerXPCalculatorDescriptor`、`Wargame Red Dragon NDF Evaluable TAlias TFunctionCall`、Wargame Red Dragon XP formula winstreak bonus —— 均无字段级相关公开结果。
- **来源清单**（完整见 JSON `sources`）：`docs/modules/DEEP_PLAN.md §2`、`data/reports/schema_reference.json`、`data/ndf/everything.ndfbin`、`archive/builds/pre-restore/everything_live.ndfbin`、`docs/UNIT_SCHEMA.md:500`、`docs/NDF_DATA_GRAMMAR.md §1.2–1.4`、上述各深档、`re_rtti.txt`、`WarGame3.exe.orig`、`archive/shelved/bigmek_data/schema/component_audit.json`（反例）、`core/table_store.py`、`core/ndf_edit.py`、`core/ndf_build.py`。

---

## 9. 实验规格（全部 not_run）

| id | 做什么 | 未运行 / 判读 |
|---|---|---|
| `ctxbool_t01_name_is_context_key` | 克隆 #66，Name 改不存在键 `InNoSuchBoolKey`，只重指 `#54.EffectiveParams[3]`，比 `BonusEvaluable`。 | 恒 false/0/报错 → Name 是按名读取的键；仍原分支 → 另有绑定/缓存。 |
| `ctxbool_t02_name_case_sensitivity` | Name 改小写 alias 名 `inTheMoreTheBest`，再试全大写；只重指 `#54[3]`。 | 仍原分支 → 大小写不敏感；落 false/报错 → 区分。 |
| `ctxbool_t03_name_type_mismatch` | Name 改 U32 键 `InPercent`（槽的 ExpectedType 仍 bool）。 | 报错/恒 false → 类型检查；被真值化 → 不按类型隔离。 |
| `ctxbool_t04_constant_bool_effective_param` | `#54.EffectiveParams[3]` 换 `TConstantBool #103335`(True) / `#106674`(False) 两份。 | A/B 分别落 inPercent / 100−inPercent → 槽接受任意 bool Evaluable；加载失败 → 槽要求 getter 类。 |
| `ctxbool_t05_constant_bool_condition` | `#81.Param0` 由 `#84` 换 `TConstantBool` True/False；不动 #66。 | 输出固定到对应分支 → IF 条件槽接受 TConstantBool；报错/恒 false → 条件槽更窄。 |
| `ctxbool_t06_swap_if_branches` | 交换 `#81.Param1`(#97) 与 `Param2`(#98)，选 inPercent 明显≠50 的状态。 | true 时变成 100−inPercent → 证实 Param1=真分支、Param2=假分支，也是反转手段。 |
| `ctxbool_t07_alias_name_vs_getter_name` | 只改 `#84._ShortDatabaseName` 为 `inTheMoreTheBestX`，不动 #66.Name 等。 | 不变 → TAlias 名只是标签、按槽绑定；变/报错 → 名字参与解析。 |
| `ctxbool_t08_variability_effect` | 克隆 #66：A 删 `Variability`；B 改 TRAN[28] `Fx`；分别重指 `#54[3]`。 | 都不变 → 仅元数据；加载/求值异常或分支变 → 引擎读取它。 |
| `ctxbool_t09_required_properties` | 克隆 #66：A 删 `Name`；B `Name=""`；分别重指 `#54[3]`。 | 加载失败 → Name 必需；成功但恒 false/0 → 回退；仍原值 → 固化/另有机制。 |
| `ctxbool_t10_runtime_condition_source` | 不改数据，记录多场结算的 5 个输出与对局状态（时长/胜负/连胜/模式），用 inPercent 与补数差反推 bool 分支。 | 与某状态稳定相关 → 得到触发条件；始终同支 → 硬编码/未使用。 |
| `ctxbool_t11_t34_global_runtime` | T-34 参与会产生该 XP 结算的对局；或测试副本把 `#50.BonusEvaluable` 指到显眼常量，看 T-34 场是否变。 | 变 → 全局单例在该模式被使用；不变 → 该模式不用它或 XP 另有来源。 |

---

## 10. 未决问题

1. **`inTheMoreTheBest` 由谁产生**？哪个模式/界面/胜负/连胜/时长/玩家设置把它设为 true 或 false？NDF 无生产者，exe 里只有键名（22789824），未反编译。
2. **名字语义**：直译「越多越好」；是否只是方向开关（true→inPercent，false→补数）？`inPercent` 的值域是否 0..100、补数是否可能为负？
3. **Name 是否确为按名查找的键**？exe 12 键与 12 个 getter.Name 逐字一致、STRG 23 只被 #66 使用，支持但未实测（t01–t03）。
4. 查找的**大小写/缺键/空串/类型不匹配**行为；是否要求 Name 与 TAlias 名忽略大小写一致（t02/t03/t07/t09）。
5. **TConstantBool 能否替换** `#54.EffectiveParams[3]` 或 `#81.Param0`？不能的话有没有别的 bool 常量机制（t04/t05）。
6. **Variability=System 的语义**（缓存域？可变性？）及引擎是否读取；为什么只有 5 个 getter 类有该属性、为什么 55/55 全是 System。
7. 为什么全库**只有 1 个 bool getter、没有第二个 bool 键**？bool 形参的 getter 是否与其他类型一样由编译器自动生成？
8. 没有 `_ShortDatabaseName` 是否表示该属性可选；补一个会不会被读取或影响绑定？
9. `TFunctionCall.EffectiveParams` 是否 **eager 求值**（bool 为真时 else 分支是否仍求值）；求值顺序/缓存/短路未知。
10. **求值时机**：XP 计算器是对局结束调用一次，还是每帧/每事件？同一个 #50 的上下文值在调用之间是否变？
11. **#50 何时被取用、用于哪种模式**（ModernWarfare 是现代战争模式、标准多人还是战役）？T-34 的对局是否走它？
12. 宿主上的 **11 个 XPMultiplier*** 是否参与这五个 Evaluable 的公式？Code 树里没有引用；可能是 C++ 侧使用。
13. 为什么 bool 由 `#81.Param0` 直接消费 TAlias（全库唯一）而不用 2Param 比较？是编译器对 bool 条件的特化还是手写？
14. `#81` 的 IF 语义（raw 30=ifte）与 2Param 内码映射只由既有 errata 与公式重建支持，**未反编译/未运行**。
15. exe 的 12 键连续表是否确实为本 evaluator 的上下文注册表（而非别处同名表）？相关性极强但未反编译。
16. 这个描述符是否只用于战后/对局结算，还是也用于 HUD/预览？
17. 是否还有未导出的/其它版本 NDF 的更多 bool 键或 bool getter？本次只读 everything 与 pre-restore。
18. `#67` 的入度 1（`#54.Function`），当前只有 `BonusEvaluable` 一个调用者；若增参/改 Code 的波及面应据此评估（其余调用者若存在于运行时则未知）。

---

## 附录 A · 1 实例 / 调用 / 闭包 / exe 键速查

```
#50 TModernWarfarePlayerXPCalculatorDescriptor   (top-level 单例, 0 入边, 16 属性)
├─ 11 × XPMultiplier* (Float32)                  ← 不在 Code 树内
├─ GameDurationXPEvaluable → #51 → #57 GameDurationXPEvaluator
├─ VictoryLevelXPEvaluable  → #52 → #60 VictoryLevelXPEvaluator
├─ WinstreakMultiplierEvaluable → #53 → #62 WinstreakMultiplierEvaluator
├─ BonusEvaluable → #54 TFunctionCall
│    EffectiveParams: [ #63 U32 InGameDurationXP → #77,
│                       #64 Float InWinStreakMultiplier → #82,
│                       #65 U32 InPercent → #83,
│                       #66 TGetFromContext_Bool InTheMoreTheBest → #84 ]   ◄── 唯一实例
│    Function → #67 BonusEvaluator
│        Code → #81 3Param IF
│           Param0 → #84 TAlias inTheMoreTheBest:bool   (入度 2: Params[3] + 本条件)
│           Param1 → #97 = (#103 × #83 inPercent)
│           Param2 → #98 = (#103 × #104 = 100 − #83)
│           #103 = (#108 ÷ 1000.0), #108 = (#77 × #82)
└─ TotalXPEvaluable → #55 → #73 TotalXPEvaluator
```

| 维度 | 值 |
|---|---|
| 类 id / 实例 | 20 / #66（唯一） |
| prop_id | Name 136、Variability 137 |
| 值 | Name=InTheMoreTheBest（STRG 23）、Variability=TRAN[29] System |
| 入边 / 出边 | 1（#54.EffectiveParams[3]）/ 0 |
| 别名 | #84 `inTheMoreTheBest:bool`（入度 2） |
| 闭包 | #66=1、#54=18、#67=13、#81=12、#50=63 |
| T-34 闭包 | 295 对象，本类 0（GetFromContext_* 0） |
| 全族 | Float 29 / I32 11 / U32 11 / String 3 / Bool 1 = 55；55/55 System |
| 45 槽构成 | Float 20 / U32 11 / I32 10 / String 3 / Bool 1 |
| exe 类名 | TGetFromContext_Bool @23257216 |
| exe 12 个 XP 键 | 22789712–22789943；InTheMoreTheBest @22789824 |
| 状态 | needs_test（数据确定；运行时未测） |
