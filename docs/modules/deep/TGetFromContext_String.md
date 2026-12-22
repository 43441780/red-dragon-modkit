# TGetFromContext_String · 从上下文获取·字符串（深度档案）

> 类名 `TGetFromContext_String` · class_id **272** · **3 个实例** · **2 个声明属性**（Name / Variability） · `_ShortDatabaseName` **0/3**
> 状态 **needs_test**（数据/引用图确定；运行时的 Name 查找、estring/ewstring 比较、Variability 语义未测） · 作者 `deep-ctx-string` · 2026-12-22
> 对应 JSON：[data/modules/deep/TGetFromContext_String.json](../../../data/modules/deep/TGetFromContext_String.json)

**一句话**：它不是单位模块，而是 `Eugen::Evaluable` 的**窄字符串（estring）「从求值上下文取值」叶子**——没有 Value、没有出引用；3 个对象一律 `Name=parAmmoType` / `Variability=TRAN[29] System`，分别作 `TModernWarfareUnitDescriptorResource #113877` 三个 UI `TFunctionCall` 的 `EffectiveParams[0]`（RangeIndex / Accuracy / AmmoCapacity），经共享 `TAlias #113931 parAmmoType:estring` 与 9 个 `TConstantWideString` 比较，决定弹药类型分支。

**目录**

- [0. 一句话 / 结论摘要](#0-一句话--结论摘要)
- [1. 它做什么：Evaluable 的窄字符串上下文取值叶子](#1-它做什么evaluable-的窄字符串上下文取值叶子)
- [2. 声明属性（全部 2 个）](#2-声明属性全部-2-个)
- [3. 3 个实例全表](#3-3-个实例全表)
- [4. 引用关系](#4-引用关系)
- [5. 下游：parAmmoType 的 9 个分支](#5-下游parammotype-的-9-个分支)
- [6. 怎么用 / 怎么改](#6-怎么用--怎么改)
- [7. 坑（TL;DR）](#7-坑tldr)
- [8. 证据与来源](#8-证据与来源)
- [9. 实验规格（全部 not_run）](#9-实验规格全部-not_run)
- [10. 未决问题](#10-未决问题)
- [附录 A · 3 实例 / 调用 / 闭包速查](#附录-a--3-实例--调用--闭包速查)

---

## 0. 一句话 / 结论摘要

| 问题 | 结论 | 证据强度 |
|---|---|---|
| 它是什么 | `Eugen::Evaluable` 的**窄字符串**上下文 getter 叶子；RTTI `TGetFromContextWithExpectedType<TEugString<char>>` | RTTI + 引擎类名表 + 槽位；高可信，未反编译 |
| 有多少 | **3 个**：`#113892 / #113895 / #113902` | 全库只读解析，确定 |
| 声明属性 | 只有 `Name`（TableString）与 `Variability`（TransTableReference）；**无** `_ShortDatabaseName`、无 Value、无 debug 名 | 全量复核，确定 |
| 3 个值 | **全部相同**：`Name=parAmmoType`（STRG 29542）、`Variability=TRAN[29] System` | 全量复核，确定 |
| 在哪 | 全部在唯一 top-level 宿主 `TModernWarfareUnitDescriptorResource #113877`（32 属性、0 入边、374 对象闭包） | BFS，确定 |
| 怎么被用 | 3 个都是 `TFunctionCall.EffectiveParams[0]`（每个 1 条入边）：`#113878 / #113879 / #113881` → 函数 `#113894 / #113899 / #113904` | 入边穷举，确定 |
| 出引用 | **0**（两个属性全是标量） | 确定 |
| 下游 | 经共享 `TAlias #113931 parAmmoType:estring`；9 个 `==` 2Param 比 9 个 `TConstantWideString`：ATGM / Artillery / SAM / Canon / Autocannon / Grenade / Bullet / LAW / Rocket | 引用复核，确定 |
| 共享 | 3 个 getter 互不共享（各入度 1）；`#113931` 被 3 个函数声明共享（12 条入边） | 确定 |
| T-34 / `/unit` | `Unit_T34_85M #19914` 的 295 对象闭包 **0** 个本类（GetFromContext_* 全 0）；project.json 0；表编辑器 others 可见（3 个） | BFS + 文件计数，确定 |
| 运行时按什么查值 | 本类只有 `Name` 可作键（无 SDN 冲突）；是否确按名读、大小写、缺键、类型规则**未测** | needs_test |

> 状态：**needs_test**。静态事实（3 实例 / 3 入边 / 0 出边 / 值 / 引用图 / 下游 9 分支 / T-34=0）均已按 `data/ndf/everything.ndfbin` 只读重解析复核；运行时语义（Name 是否真正是查找键、estring 与 ewstring 比较、Variability 是否被读）只有间接证据。

---

## 1. 它做什么：Evaluable 的窄字符串上下文取值叶子

### 1.1 RTTI 与引擎元类型：estring = `TEugString<char>`

`archive/shelved/reverse_engineering/re_rtti.txt`：

| 行 | 符号 | 说明 |
|---|---|---|
| 15206 | `TGetFromContext@Evaluable@Eugen` | 基类：从 Evaluable 求值上下文取值 |
| 15247 | `TGetFromContextWithExpectedType@V?$TEugString@D...@Evaluable@Eugen` | **窄字符串**（`TEugString<char>`）特化 → 对应 NDF 类 `TGetFromContext_String` |
| 15248 | `TGetFromContextWithExpectedType@V?$TEugString@_W...@Evaluable@Eugen` | 宽字符串特化 → 对应 exe 类名表的 `TGetFromContext_WString`（NDF **0** 实例） |
| 15271–15272 | `TTypedEvaluableGetFromContext<TEugString<char>, $00/$0A>` | 带缓存的窄字符串 getter 两个特化 |
| 15269–15270 | 同上的宽字符串版本 | 旁证两套并存 |
| 666 | `TVariability@Evaluable@Eugen` | `Variability` 属性的类型（traits 见 15189–15192、15297） |

`data/orig/WarGame3.exe.orig` 的字符串（只读字节搜索，**未反编译**）：

| 偏移 | 内容 | 说明 |
|---|---|---|
| 23256320 / 23256880 / 23256960 | `TGetFromContext` / `TGetFromContext_String` / `TGetFromContext_WString` | 引擎的 NDF 类名注册表 |
| 23256408–23257216 | `TGetFromContext_Float`（含 Float2/3/4）、`_I32`、`_U32`、`_String`、`_WString`、`_FileName`、`_LocalisationToken`、`_Bool` | 同族类名；本 NDF 只出现 5 类（Float 29 / I32 11 / U32 11 / String 3 / Bool 1） |
| 22329816–22329824 | `estring`、`ewstring` | 引擎元类型名：**窄 / 宽** `TEugString`，不是枚举类型名 |
| 23256068 / 23256140 | `TConstantString` / `TConstantWideString` | 类名表成对出现；本 NDF 只有 `TConstantWideString`（9 实例） |

结论：**`TGetFromContext_String` 就是「按 Name 从求值上下文读一个窄字符串」的 Evaluable 叶子**。它没有 Value 字段，不能直接写字面量；没有出引用，也没有子表达式。其 `Name` 是上下文变量名，不是显示名或本地化 token。

### 1.2 唯一宿主：TModernWarfareUnitDescriptorResource #113877

- 宿主类 `TModernWarfareUnitDescriptorResource` 全库**唯一实例** `#113877`，**32 个属性**，`top=True`，**0 条入边**；可达闭包 **374 个对象 / 13 类**（含本类 3 个）。
- 闭包构成：TIntrinsicCall_2Param 130、TIntrinsicCall_3Param 114、TConstantFloat 46、TConstantInteger 21、TGetFromContext_Float 17、TConstantLocalisationToken 12、TAlias 9、TConstantWideString 9、TFunctionCall 5、TFunctionDeclaration 5、**TGetFromContext_String 3**、TGetFromContext_I32 2、宿主 1。
- 宿主有 5 个 `TFunctionCall` 字段（`RangeIndexColorEvaluable #113878`、`AccuracyEvaluable #113879`、`AmmoCapacityIndexColorEvaluable #113881`、`SpeedEvaluable #113884`、`FuelCapacityIndexColorEvaluable #113890`）与 9 个直连 `TIntrinsicCall_3Param` 字段。**只有前 3 个 call 用本类**；Speed / FuelCapacity 的 EffectiveParams 全是 Float；9 个直连字段用 Float / I32，不用 String。
- 该宿主是 top-level、0 入边：NDF 图里**没有任何单位或模块指向它**；它很像由引擎按类 / 资源名取用的 UI 求值资源（rd_mod 的 `tools/audit/build.py:69` 注释称其为 "HUD lookup expression trees"，非正式文档）。

### 1.3 三条调用链（值 → 形参 → 分支）

```
TModernWarfareUnitDescriptorResource #113877 (top-level, 32 props, 0 in-edges, 374-object closure)
├─ RangeIndexColorEvaluable (#113878 TFunctionCall)
│    EffectiveParams[0] = #113892 TGetFromContext_String {Name: parAmmoType, Variability: TRAN[29] System}
│    Function (#113894 TFunctionDeclaration "RangeIndexColorEvaluator", Code #113930)
│      Params[0] = #113931 TAlias parAmmoType:estring   (共享)
│      Params[1] = #113932 TAlias parRange:float
│
├─ AccuracyEvaluable (#113879 TFunctionCall)
│    EffectiveParams[0] = #113895 TGetFromContext_String {Name: parAmmoType, ...}
│    Function (#113899 TFunctionDeclaration "AccuracyEvaluator", Code #113933)
│      Params[0] = #113931 TAlias parAmmoType:estring   (同一对象)
│      Params[1] = #113934 parHitProbability:float
│      Params[2] = #113932 parRange:float
│      Params[3] = #113935 parDispersionAngle:float
│
└─ AmmoCapacityIndexColorEvaluable (#113881 TFunctionCall)
     EffectiveParams[0] = #113902 TGetFromContext_String {Name: parAmmoType, ...}
     Function (#113904 TFunctionDeclaration "AmmoCapacityIndexColorEvaluator", Code #113940)
       Params[0] = #113931 TAlias parAmmoType:estring   (同一对象)
       Params[1] = #113941 TAlias parCapacity:int
```

值流：`TGetFromContext_String`（按 Name 取上下文 estring）→ `TFunctionCall.EffectiveParams[0]`（求值）→ 按槽位 0 传给 `TFunctionDeclaration.Params[0]` 的 `TAlias #113931`（`parAmmoType:estring`）→ 函数体内 9 个 `TIntrinsicCall_2Param`（`BinopCall_"=="`，Intrinsic=38）以 `#113931` 为 Param0 比较 9 个 `TConstantWideString` → 三个函数各自的分档 / 公式。

### 1.4 它不是什么

- **不是单位模块**：不在任何 `Modules`；`assemble_model.py` 没有表达式 op；`/unit` 的 T-34 闭包 0 个。
- **不是 `TConstantWideString`**：后者是宽字符串字面量（9 个），挂在 `==` 的 Param1；本类是窄字符串的上下文读取器，挂在 `TFunctionCall.EffectiveParams[0]`。
- **不是 `TAlias`**：`TAlias #113931` 是函数形参（在 Params 与 9 个 == 里）；本类只在 3 个 call 的 EffectiveParams。
- **不在 2Param / 3Param 里直接出现**：9 个 `parAmmoType == '...'` 的 Param0 是 **TAlias #113931**；本类没有一条 2Param / 3Param 入边。它是通过 TAlias 间接参与分支。
- **不是 top-level 对象**：3/3 `top=False`；没有 `ClassNameForDebug`；没有 `_ShortDatabaseName`。
- **不是全局唯一键的拥有者**：`parAmmoType` 这条 TableString 还被共享 TAlias 的 `_ShortDatabaseName` 引用（同一 STRG 29542），但那是两个对象、两个属性。

---

## 2. 声明属性（全部 2 个）

### 2.1 `Name` — 求值上下文键（不是显示名）

| 项 | 值 |
|---|---|
| NDF 类型 | `TableString`（STRG 下标） |
| prop_id | 1576 |
| 填充 | 3/3，fill 1.0 |
| 3 个值 | 全部 `parAmmoType`（STRG 索引 **29542**，`n.strings[29542]`） |
| 与 TAlias 关系 | `#113931._ShortDatabaseName` 也指向 STRG 29542；3/3 与对应 TAlias 名**精确相同** |

- 含义：**Evaluable 求值上下文里的变量名**。求值时 `TGetFromContext_String` 按这个名字从当前求值上下文取一个窄字符串（estring）。它**不是**「名称（直译）」的表显示名，**不是**本地化 token（类型也不是 LocalisationHash），**不是**对象调试名（无 `ClassNameForDebug`）。
- 典型值：本类只有 **1 个不同值** `parAmmoType`（3 次）；它是本库唯一的 estring 上下文键。兄弟类对照：Float 用 `parRange` / `parSize` / `parSpeed` / `parStabilizer`…；I32 用 `parNumber` / `parCapacity`；U32 用 `InGameDuration…`；Bool 1 个。
- 证据：3/3 `Name` 与对应 `TAlias._ShortDatabaseName` 精确相同（同一 STRG 29542），且 3 个 `TFunctionCall` 的 `EffectiveParams[0]` 槽与 `TFunctionDeclaration.Params[0]` 的 alias 槽 3/3 对齐。`Name` 是 **唯一可解释“读哪个上下文值”的字段**（本类没有 `_ShortDatabaseName`，也无其他引用）。
- 改法：要换上下文键就改这个 TableString。改前确认新键确实由引擎上下文提供且类型是 estring——**本库没有别的 estring 键，也没有枚举 / 映射表**可以查；未知字符串的行为（回退 0 / 空串 / 异常 / 崩溃）未测。原版与对应 TAlias 同名，修改时最好同步 alias，否则是否仍绑定未知。
- 工具：`NdfEditor.set_scalar` **不支持 TableString**；通用表编辑器用 `TableStore.set_cell(oid, 'Name', 'str:parAmmoType')`（`parse_text` 的 `str:` 语法，类型检查要求 `{"$str": ...}`）。不要改 n.strings 的全局字符串——STRG 29542 被 3 个 getter + 1 个 TAlias 共用；按对象单元格改才只影响该 getter。
- 改一个 Name 的影响面（静态）：例如只改 `#113892.Name` 只影响 `#113878` 这个 call（即 `RangeIndexColorEvaluable` 字段）；另两个 UI 字段不会变；但该函数可能因读不到 `parAmmoType` 而落 else / 空 / 报错。

### 2.2 `Variability` — 可变性标签（不是「变化幅度」）

| 项 | 值 |
|---|---|
| NDF 类型 | `TransTableReference`（TRAN 下标） |
| prop_id | 1577 |
| 填充 | 3/3，fill 1.0 |
| 3 个值 | 全部 **TRAN[29] `System`**（原始值 29） |
| 枚举上下文 | `n.trans[27]='Variability'`（表名）、`[28]='Fx'`、`[29]='System'`、`[30]='EvaluableIntrinsics'` |

- 含义：Evaluable 的 variability / 缓存域标签，来自名为 `Variability` 的枚举；原版 3/3 = `System`。**不是数值 29，也不是「变化幅度」**；不要把 `TRAN[27]='Variability'` 当属性值。
- 全族：只有 5 个 `TGetFromContext_*` 类带 `Variability` 属性，共 **55/55 = System**（Float 29、I32 11、U32 11、String 3、Bool 1）；没有别的类实例带名为 `Variability` 的属性。（另有 `MeshMaterial` 属性引用 TRAN[27]='Variability' 与 TRAN[28]='Fx' 各 1 条，说明这两个 token 在别处也作枚举值；但没有别的 `Variability` 属性。）
- RTTI 旁证：`TVariability@Evaluable@Eugen`（:666）、`TPropertyTraits<PBVTVariability>`（:15189–15192）、`TPropertyFastAndDumbReadWriteField<PBVTVariability>`（:15297）。exe 里另有 `TVariability` 枚举的 Constant / GameMap / GraphicsDevice / Frame / RenderLayer / Pinnable / Spawner / Always / ParticleAlways… 字符串（:22348397 附近）；NDF 里用到的 `Fx` / `System` 不在那一组里，是否同一枚举仍未知。
- 改法：**照原样保持 TRAN[29] System**。删掉 / 改成 TRAN[28] Fx 会否影响引擎未知（`ctxstr_t06`）；它是否被读取（缓存 / 可变性判定）未证。

### 2.3 没有 `_ShortDatabaseName`

- 本类声明（及数据）只有 **Name / Variability** 两个属性；3/3 都没有 `_ShortDatabaseName`，也没有 `ClassNameForDebug`。
- 兄弟对比：Float 的 `_ShortDatabaseName` 填充 9/29、I32 1/11；U32 0/11、Bool 0/1；本类 0/3。**有 SDN 的 getter 通常是直连 2Param 操作数**，本类全是 EffectiveParams，因此无 SDN 与兄弟规律一致。不要给本类补 SDN（未测）。
- 因为本类没有 SDN，**不存在 Float `#114009` 那种 Name 与 SDN 冲突**；`Name` 是唯一查找键候选。

---

## 3. 3 个实例全表

| id | Name | Variability | 宿主字段（#113877） | call | slot | 函数 (Code) | 入边 |
|---|---|---|---|---|---|---|---|
| **113892** | parAmmoType | TRAN[29] System | `RangeIndexColorEvaluable` | #113878 | 0 | #113894 RangeIndexColorEvaluator (#113930) | 1 |
| **113895** | parAmmoType | TRAN[29] System | `AccuracyEvaluable` | #113879 | 0 | #113899 AccuracyEvaluator (#113933) | 1 |
| **113902** | parAmmoType | TRAN[29] System | `AmmoCapacityIndexColorEvaluable` | #113881 | 0 | #113904 AmmoCapacityIndexColorEvaluator (#113940) | 1 |

每个实例的属性顺序均为 `[Name, Variability]`，prop_id 1576 / 1577；3 个全部 `top=False`、0 出边。

各调用槽位：

| call | EffectiveParams | Params（TAlias） |
|---|---|---|
| #113878（Range） | [0] #113892 **String** parAmmoType；[1] #113893 Float parRange | [0] #113931 parAmmoType:estring；[1] #113932 parRange:float |
| #113879（Accuracy） | [0] #113895 **String** parAmmoType；[1] #113896 Float parHitProbability；[2] #113897 Float parRange；[3] #113898 Float parDispersionAngle | [0] #113931 parAmmoType:estring；[1] #113934 parHitProbability:float；[2] #113932 parRange:float；[3] #113935 parDispersionAngle:float |
| #113881（AmmoCapacity） | [0] #113902 **String** parAmmoType；[1] #113903 I32 parCapacity | [0] #113931 parAmmoType:estring；[1] #113941 parCapacity:int |

**3 个对象是 3 个不同 id，但内容完全相同**（同 STRG 29542、同 TRAN 29、同 2 个属性）——**同名 ≠ 同对象**。

---

## 4. 引用关系

### 4.1 出引用：0

3 个实例只有两个标量属性（TableString / TransTableReference），**没有任何 ObjectReference、List、Map**；不指向常量、TAlias 或其它 Evaluable。

### 4.2 入引用：3 条（每个 getter 恰 1 条）

| 目标 getter | 父对象.属性 | 父类 | 宿主字段 | 函数 |
|---|---|---|---|---|
| #113892 | **#113878.EffectiveParams[0]** | TFunctionCall | #113877.RangeIndexColorEvaluable | #113894 RangeIndexColorEvaluator |
| #113895 | **#113879.EffectiveParams[0]** | TFunctionCall | #113877.AccuracyEvaluable | #113899 AccuracyEvaluator |
| #113902 | **#113881.EffectiveParams[0]** | TFunctionCall | #113877.AmmoCapacityIndexColorEvaluable | #113904 AmmoCapacityIndexColorEvaluator |

递归遍历全库所有对象的 ObjectReference / List / MapList / Map 之后，**只有这 3 条**；无 2Param / 3Param / TAlias / TPinnableValue / 其它类别入边。3 个父 `_ShortDatabaseName` 都是通用的 `BinopCall_"[]"`（函数名在 TFunctionDeclaration 上）。

### 4.3 与 TAlias 的配对（3/3 精确同名，按槽位 0）

- 3 个 getter 都作为 EffectiveParams[0] 对应到同一个 **TAlias #113931**：`_ShortDatabaseName=parAmmoType`、`ExpectedType=estring`（STRG 29558）；被 3 个 TFunctionDeclaration 的 `Params[0]` 共享（#113894 / #113899 / #113904）。
- 3/3 getter.Name 与 #113931 名**完全相同**（同 STRG 29542；不是“仅大小写”）。
- `#113931` 的入边共 **12** = 3 条 `TFunctionDeclaration.Params[0]` + 9 条 `TIntrinsicCall_2Param.Param0`。这三个 call 共 8 个 EffectiveParams 槽；本类占其中 3 个 String 槽，都指向这一 alias；其余 5 个槽是 Float（4 个：#113893、#113896、#113897、#113898）与 I32（1 个：#113903）的兄弟 getter。
- 全族 45 个 EffectiveParams 与 45 个 Params 槽按位对齐（TAlias 深档）；本类 3 个槽均 `Name == alias`；全族 45/45 类型相符。

### 4.4 与 2Param / 3Param 的关系（间接，经 TAlias #113931）

本类 **没有**直接的 2Param / 3Param 入边。9 个 `==` 2Param 的 Param0 全是 **TAlias #113931**（不是 3 个 getter），Param1 是 9 个 `TConstantWideString`：

| `==` 节点 | Param1 值（id） | Range #113894 | Accuracy #113899 | AmmoCapacity #113904 |
|---|---|---|---|---|
| #113979 | ATGM (#114027) | ✓ |  | ✓ |
| #113982 | Artillery (#114033) | ✓ | ✓ | ✓ |
| #114030 | SAM (#114074) | ✓ |  | ✓ |
| #114039 | Canon (#114086) | ✓ |  | ✓ |
| #114089 | Autocannon (#114124) | ✓ |  | ✓ |
| #114141 | Grenade (#114163) | ✓ |  | ✓ |
| #114166 | Bullet (#114186) | ✓ |  | ✓ |
| #114189 | LAW (#114207) | ✓ |  | ✓ |
| #114209 | Rocket (#114221) | ✓ |  | ✓ |

- 9 个 == 都是 `_ShortDatabaseName=BinopCall_"=="`、`Intrinsic=38`；它们也是全库 18 个 == 2Param 中仅有的 WideString 比较（另 9 个是数值比较）。
- 函数覆盖（本次 BFS 复核）：`#113894` Range 闭包含 **9** 个 == / 8 条条件（Canon|Autocannon 合并）；`#113899` Accuracy 只含 **1** 个（Artillery）；`#113904` AmmoCapacity 含 **9** 个 / 8 条条件（ATGM|SAM 合并）。
- 共享：8 个 == 被 Range + AmmoCapacity 共用；`#113982` Artillery 被 3 个函数共用；2 个 `|` 2Param（#113988 = ATGM|SAM；#114077 = Canon|Autocannon）也被共用。所以**改 WideString 的 Value 会同时影响 2–3 个函数**；这与只改一个 getter.Name（只影响 1 个 call）不同。

### 4.5 共享与闭包

- **getter 无共享**：每个入度 1，3 个互不相同；3 个 `TFunctionCall` 各自单父（宿主字段），3 个 `TFunctionDeclaration` 各自单父（call.Function）。
- **共享的是 TAlias #113931**：3 个函数声明共用同一对象；它带 9 个 == 引用。改 alias 名 / ExpectedType 会同时影响 3 个 UI 求值。
- 闭包（BFS，含根）：
  - 宿主 `#113877`：**374 对象 / 13 类**（构成见 §1.2；含本类 3）。
  - call `#113878 / #113879 / #113881`：**124 / 18 / 90** 个对象。
  - 函数 `#113894 / #113899 / #113904`：**121 / 13 / 87**；对应 Code `#113930 / #113933 / #113940`：**120 / 12 / 86**。

### 4.6 T-34 与编辑器可见性

- `Unit_T34_85M #19914`（TUniteAuSolDescriptor）的 **295** 对象可达闭包中：**TGetFromContext_String 0**、TGetFromContext_* 全 0、TAlias 0；宿主 #113877 与三个函数都不在闭包。
- `data/editor/project.json`：`TGetFromContext_String` / `TGetFromContext` / `parAmmoType` / `TFunctionCall` / `TAlias` / `TConstantWideString` / `113877` 的字符串计数全部 **0**；`/unit` 看不到本类。
- 通用表编辑器 `TableStore.tables()['others']` **可见**：`{id:'TGetFromContext_String', count:3, title:'从上下文获取·字符串'}`（others 313 类之一）。单元格编辑支持 TableString（`str:`）。
- **静态不可达 ≠ 运行时绝不影响**：#113877 是 top-level、0 入边的单例，可能由引擎按类 / 资源取用；如果把一个现代战争 UI 单位放进游戏，其 UI 求值仍可能用到这些字段。但 `/unit` 看不到、project.json 0 个是确定的。

---

## 5. 下游：parAmmoType 的 9 个分支

`parAmmoType` 的取值就是 9 个 `TConstantWideString` 的 Value（全部单 token、英语、无空格、首字母按原样）：`ATGM`、`Artillery`、`SAM`、`Canon`、`Autocannon`、`Grenade`、`Bullet`、`LAW`、`Rocket`。NDF 中**没有任何枚举 / TableString / 注释定义**这 9 个词；它们只作为 `TConstantWideString.Value` 存在（`n.strings` 中一条都没有）。9 个是否封闭全集、引擎按什么产生 `parAmmoType` 未知。

三个函数怎么用这个值：

- **RangeIndexColorEvaluator #113894**（Code #113930）：按 ammoType 选 8 条条件（9 值、Canon|Autocannon 合并）；每条用 `parRange` 的 4 个阈值分 0..4 色阶；其它 ammoType → else（空 TConstantInteger #160）。
- **AccuracyEvaluator #113899**（Code #113933）：`IF(parAmmoType == 'Artillery') { parRange / (parDispersionAngle * 100000) } ELSE { parHitProbability * 20 }`；9 个值里只认 Artillery。
- **AmmoCapacityIndexColorEvaluator #113904**（Code #113940）：按 ammoType 选 8 条条件（9 值、ATGM|SAM 合并）；每条用 `parCapacity` 的 4 个阈值分 0..4 色阶；其它 ammoType → else（空 #160）。

**Range 阈值（parRange，转引 TConstantWideString 深档 §3.2 / TIntrinsicCall_3Param 深档）**

| parAmmoType | 0 档 | 1 档 | 2 档 | 3 档 | 4 档 |
|---|---|---|---|---|---|
| ATGM | <6500 | 6500–7000 | 7000–7500 | 7500–8000 | ≥8000 |
| SAM | <7000 | 7000–8000 | 8000–9000 | 9000–10000 | ≥10000 |
| Canon 或 Autocannon | <4000 | 4000–4500 | 4500–5000 | 5000–5500 | ≥5500 |
| Artillery | <30000 | 30000–80000 | 80000–100000 | 100000–120000 | ≥120000 |
| Grenade | <500 | 500–700 | 700–900 | 900–1200 | ≥1200 |
| Bullet | <1000 | 1000–2000 | 2000–3000 | 3000–5000 | ≥5000 |
| LAW | <1000 | 1000–1500 | 1500–2000 | 2000–2500 | ≥2500 |
| Rocket | <1000 | 1000–2000 | 2000–3000 | 3000–4000 | ≥4000 |
| 其它 | `<none>` | | | | |

**AmmoCapacity 阈值（parCapacity）**

| parAmmoType | 0 档 | 1 档 | 2 档 | 3 档 | 4 档 |
|---|---|---|---|---|---|
| ATGM 或 SAM | <2 | 2–4 | 4–6 | 6–8 | ≥8 |
| Canon / Artillery | <10 | 10–20 | 20–30 | 30–40 | ≥40 |
| Autocannon | <500 | 500–1000 | 1000–2000 | 2000–3000 | ≥3000 |
| Grenade / LAW / Rocket | <3 | 3–4 | 4–5 | 5–6 | ≥6 |
| Bullet | <500 | 500–1000 | 1000–1500 | 1500–2000 | ≥2000 |
| 其它 | `<none>` | | | | |

（以上阈值表从 `TConstantWideString.md` / `TIntrinsicCall_3Param.md` 转引；本档已复核的是 9 个 == 的归属、3 个函数的覆盖数与闭包，不是每个阈值的数值。具体每支的阈值常量及其对象 id 见那两篇深档。）

---

## 6. 怎么用 / 怎么改

### 6.1 找槽（先定位）

不是模块，不能 `add_unit_module`；也不在 `data/editor/project.json`。路径固定：

1. 宿主 `TModernWarfareUnitDescriptorResource #113877`（唯一 top-level 资源；32 属性）。
2. 3 个 `TFunctionCall` 字段：`RangeIndexColorEvaluable #113878` / `AccuracyEvaluable #113879` / `AmmoCapacityIndexColorEvaluable #113881`。
3. 每个 call 的 `EffectiveParams[0]` 分别是 `#113892 / #113895 / #113902`。
4. 对应函数 `#113894 / #113899 / #113904`，Code `#113930 / #113933 / #113940`，共享 alias `#113931`。
5. 9 个 == 与 9 个 `TConstantWideString` 是分支键；阈值是 Float / Int 常量。

### 6.2 怎么改（按影响面从小到大）

1. **只改某弹药类型的显示档位 / 阈值 / 输出** → 不动 getter：改 `TConstantWideString.Value`（分支键）、`TConstantFloat` / `TConstantInteger` 阈值或 then/else 返回值；改前先看共享（`#113982` Artillery 等 == 被 2–3 个函数共用；阈值常量也常跨支共用）。详见 TConstantWideString / TIntrinsicCall_3Param 深档。
2. **只让一个 UI 字段换上下文键（或改坏做实验）** → 改该 call 对应的那一个 getter 的 `Name`：`#113892` 只影响 Range、`#113895` 只影响 Accuracy、`#113902` 只影响 AmmoCapacity。这是本类最细粒度的隔离，**不用动共享 TAlias #113931**。单元格写 `str:新键名`。但未知键的行为（返回空、落 else、报错）未测，改后该字段会读不到原值。
3. **要让三个字段一起换键 / 换类型** → 改共享 `TAlias #113931._ShortDatabaseName` / `ExpectedType`，并同步 3 个 getter 的 `Name` / 类。注意 #113931 被 3 个函数声明共享，动它同时影响 3 个 UI 求值；只影响一个函数时要连 `TFunctionDeclaration.Params[0]` 和函数体内 9 个 == 引用一起克隆 / 重指（见 TAlias 深档）。
4. **换类型**：原版 45/45 对齐（estring ↔ `TGetFromContext_String`）。要读 float / int / unsigned / bool 键时，应同时改 `TAlias.ExpectedType` 和同一 `EffectiveParams` 槽的 `TGetFromContext_Float / I32 / U32 / Bool`（例如 `parRange` 用 Float getter），并保持槽位不变；只改一边未测。
5. **新增形参**：在 `TFunctionDeclaration.Params` 末尾加 TAlias（名 + ExpectedType），在同位 `TFunctionCall.EffectiveParams` 加对应 `TGetFromContext_*`（Name 与之对应），再在函数体引用新 alias；不要重排现有 Params / EffectiveParams（按 index 对齐，原版 45/45）。
6. **Variability**：保持 TRAN[29] System；不要当数值改，也不要删；是否参与逻辑未知（`ctxstr_t06`）。
7. **字面量替换**：本库没有 `TConstantString`（exe 类名表有，NDF 0 实例）；现有 `TConstantWideString`（ewstring）能否填进 estring 槽未知（`ctxstr_t07`）。不要假设能做。

### 6.3 编辑工具与格式

- **通用表编辑器**：`TableStore.tables()['others']` 有本类（3 个）；`TableStore.set_cell(oid, 'Name', 'str:parAmmoType')`、`set_cell(..., 'Variability', 'tran:System')`（TableStore 的 `parse_text` 语法支持 `str:`、`tran:`；type check 要求 `{"$str":...}` / `{"$tran":"System"}`）。本类属性只有 Name、Variability；`set_cell` 对未声明属性会拒绝（不要写 `_ShortDatabaseName`）。
- **`NdfEditor.set_scalar`**：只处理 FLOAT / INT / BOOL 等数值 / Bool，**不能改 TableString**；不能拿来改 `Name`。
- **克隆新对象 / 新字符串**：`core/ndf_build.py` 有 `clone_object`、`add_string`（以及 deep_clone / ndf.py 等），用于构造测试副本；**不要破坏原库**。改完需要重启（NDF 启动时加载）。
- **加表达式节点 / 新类**：`core/assemble_model.py` 没有表达式 op；当前没有 UI 支持本类的新增 / 挂载。只能对测试副本做 NDF 级编辑。

### 6.4 不能做 / 未验证（不要当作已成立）

- 未验证 `Name` 修改后引擎真的会去读新键；未验证按名 vs 按槽位；未验证大小写、空串、缺键、类型不匹配行为。
- 未验证把 EffectiveParams[0] 换成 `TConstantWideString` / `TConstantString` / 共享 getter 是否安全。
- 未验证 `Variability` 被读 / 删除 / 改值的影响。
- 未验证 `TAlias.ExpectedType` 是否被运行时校验；未验证 `TAlias._ShortDatabaseName` 是否必须同名。
- 未验证这 3 个 getter 之外的上下文变量来源；不要臆造新 parAmmoType 值并以为引擎会发出。

---

## 7. 坑（TL;DR）

1. **schema 的 auto 释义全不能照字面**：`Name` 不是「名称（直译）」/显示名/本地化 token，而是上下文键；`Variability` 不是「变化幅度」数值，而是 Variability 枚举标签 `System`。旧 bigmek 的「本地化名称 token（弹药名）」也是错的。
2. **本类只有 2 个属性**：Name、Variability；**没有 `_ShortDatabaseName`**（0/3）、没有 ClassNameForDebug。不要从 Float/I32 兄弟照搬 SDN（Float 9/29、I32 1/11 有 SDN；U32/Bool 也没有）。
3. **3 个 getter 是 3 个不同对象、值完全一样**（同一 STRG 29542，同 TRAN 29），不是共享引用；每个入度 1。改 `#113892.Name` 在静态图上只影响 `#113878`（Range 字段）；另两个 UI 字段不受影响。
4. **9 个 `parAmmoType == '...'` 的父是 TAlias #113931，不是这三个 getter**。不要到 2Param 里找本类；也不要只改 TAlias 名或只改 getter 名而不管另一边（原版 3/3 与 TAlias 名完全相同；是否强制同名未测）。
5. **`#113931` 被 3 个函数声明共享**（12 入边 = 3 Params[0] + 9 ==.Param0）；动它会连带 9 个条件 / 3 个函数。只针对一个字段就改该 call 的 getter，或克隆函数 + 新 alias。
6. **`/unit` 看不到、project.json 0、T-34 闭包 0 ≠ 运行时无影响**：#113877 是 top-level、0 入边的唯一实例，很可能由引擎按类 / 资源取用；静态图 0 条边不能证明运行时不参与。
7. **不要改全局字符串索引 29542**：它被 3 个 getter 的 Name + TAlias #113931 的 `_ShortDatabaseName` 共用。按对象单元格改（`TableStore.set_cell`）才只影响该 getter。
8. **`Variability` 是 TransTableReference 值 29 = System**，不是数字 29，也不是 `TRAN[27]='Variability'`（表名；28=Fx、29=System）。全族 55/55 = System，只有 5 个 GetFromContext 类用它。
9. **`estring` 不是枚举类型**：exe 元类型表与 `ewstring` 并列（22329816），它是引擎的窄 `TEugString<char>` 类型名；`TAlias.ExpectedType=estring` 全库只有 `#113931` 一个（3 函数共享）。9 个标签只是 `TConstantWideString.Value`，NDF 里没有枚举 / TableString 定义。
10. **原版把 estring（窄）getter 与 ewstring（宽）常量做 `==`**；是否隐式转换 / 归一化、大小写与空白规则未知。不要因为类型不同就断定加载失败（原版能加载）。
11. **这是窄字符串 getter**；exe 同族还有 `TGetFromContext_WString`（宽）、`_FileName`、`_LocalisationToken`、`_Bool` 等，NDF 里只有 String/Float/I32/U32/Bool 五类实例，**没有 WString**。需要宽字符串形参时别假定可用本类；`TAlias.ExpectedType` 里也没有 ewstring。
12. **TFunctionCall 的 `_ShortDatabaseName` 是通用的 `BinopCall_"[]"`**（3 个 call 都是）；函数名在 `TFunctionDeclaration._ShortDatabaseName`（RangeIndexColorEvaluator / AccuracyEvaluator / AmmoCapacityIndexColorEvaluator）。别把 call 名当函数名。
13. **三个 call 的 EffectiveParams 长度不同**：Range 2、Accuracy 4、AmmoCapacity 2；槽位 0 都是 String。不要重排 / 少槽（声明 Params 长度也恰好 2/4/2）。注意 Accuracy 的 `parRange` 在 slot2、`parHitProbability` 在 slot1。
14. **`Intrinsic=38` 的 == 由 `_ShortDatabaseName=BinopCall_"=="` 证实**；不要按 `n.trans[38]` 的 `round` 解释 Intrinsic（那是枚举内码，不是 TRAN 下标；见 TIntrinsicCall_2Param 深档 errata）。
15. **9 个 == 多函数共享**：8 个被 Range+AmmoCapacity 共用，`#113982` Artillery 被 3 个共用；改 WideString 值会牵动 2–3 个函数。改 getter.Name 只动 1 个 call。
16. **全库只有 3 个本类实例**，pre-restore 副本同 id 同值；不要假设其它版本相同（本次只查这两个 ndfbin）。
17. **宿主 32 属性里只有 5 个 TFunctionCall + 9 个直连 3Param**；另两个 call（Speed #113884、FuelCapacity #113890）全是 Float，不用本类；它也不是全局字符串上下文读取器。
18. **`parAmmoType` 在 n.strings 中只有索引 29542 一条**，只出现在 3 个 getter.Name + TAlias #113931._ShortDatabaseName（4 个属性单元格）；没有别处定义 / 枚举可查。

---

## 8. 证据与来源

**数据（2026-12-22 只读重解析）**

- `data/reports/schema_reference.json → TGetFromContext_String`：objects=3；Name TableString used 3/3 fill 1.0 samples `["29542"]`；Variability TransTableReference used 3/3 fill 1.0 samples `["TRAN System"]`。`n.strings[29542]='parAmmoType'`、`n.trans[29]='System'`；**samples 是下标**。
- `data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 30,258 top_objects）：class_id=**272**；3 个对象 `#113892 / #113895 / #113902`；每个恰 2 属性，顺序 `[Name, Variability]`，prop_id 1576 / 1577；`top=False` ×3；无 SDN / ClassNameForDebug；0 出边、3 入边。
- 3/3 值：`Name='parAmmoType'`（STRG 29542，唯一 entry）、`Variability` 原始 29 → System。`TAlias #113931._ShortDatabaseName` 同指 29542；`ExpectedType` 另见 STRG 29558 = `estring`。
- 全库 5 个 `TGetFromContext_*`：Float 29 / I32 11 / U32 11 / String 3 / Bool 1 = 55；55/55 `Variability` = TRAN[29] System，只有这 5 类有 Variability 属性。
- 入边穷举：`113892 ← #113878.EffectiveParams[0]`、`113895 ← #113879.EffectiveParams[0]`、`113902 ← #113881.EffectiveParams[0]`；每目标 1 条；父类均 TFunctionCall；无其它入边。3 个 call 的 `_ShortDatabaseName=BinopCall_"[]"`。
- 宿主：`TModernWarfareUnitDescriptorResource #113877`：唯一、32 属性、top=True、0 入边；374 对象 / 13 类闭包（String 3 / Float 17 / I32 2 / TAlias 9 / WideString 9 / FC 5 / FD 5 / 2Param 130 / 3Param 114 / Float 常量 46 / Int 常量 21 / LocalisationToken 12 / 宿主 1）。三个 call 闭包 124 / 18 / 90；三个函数闭包 121 / 13 / 87；三个 Code 闭包 120 / 12 / 86。
- 槽位：`#113878.EffectiveParams = [#113892 String, #113893 Float]` ↔ `#113894.Params = [#113931 parAmmoType:estring, #113932 parRange:float]`；`#113879 = [#113895 String, #113896 Float parHitProbability, #113897 Float parRange, #113898 Float parDispersionAngle]` ↔ `#113899.Params=[#113931, #113934, #113932, #113935]`；`#113881 = [#113902 String, #113903 I32 parCapacity]` ↔ `#113904.Params=[#113931, #113941 parCapacity:int]`。3/3 getter.Name 与 alias 名精确相同。
- `TAlias #113931` 12 入边 = 3 个 `TFunctionDeclaration.Params[0]` + 9 个 `TIntrinsicCall_2Param.Param0`（#113979、#113982、#114030、#114039、#114089、#114141、#114166、#114189、#114209）；9 个均 `BinopCall_"=="`、`Intrinsic=38`，Param1 分别指向 9 个 `TConstantWideString`（ATGM 114027 / Artillery 114033 / SAM 114074 / Canon 114086 / Autocannon 114124 / Grenade 114163 / Bullet 114186 / LAW 114207 / Rocket 114221）。
- 函数覆盖（BFS）：#113894 含 9 个 == / 40 个 2Param / 40 个 3Param；#113899 含 1 == / 4 2Param / 1 3Param；#113904 含 9 == / 30 2Param / 28 3Param。9 个 == 中 8 个被 Range+AmmoCapacity 共用，#113982 被 3 个共用。
- T-34-85M #19914 的 295 对象闭包：本类 0、GetFromContext_* 0、TAlias 0；`data/editor/project.json`：全部相关键 0 命中。
- `archive/builds/pre-restore/everything_live.ndfbin`：同 126,019 / 375，同 3 个 id 同值。
- RTTI：`re_rtti.txt:15206` TGetFromContext@Evaluable@Eugen；`:15247` 窄 `TEugString<char>` 特化；`:15248` 宽；`:15271–15272` 窄 `TTypedEvaluableGetFromContext<…,$00/$0A>`；`:15269–15270` 宽；`:666` TVariability；`:15189–15192`, `:15297` TVariability traits。
- exe 字符串（只读字节搜索，未反编译）：`:23256320` TGetFromContext，`:23256880` TGetFromContext_String，`:23256960` TGetFromContext_WString；`:22329816` estring，`:22329824` ewstring；`:23256068/23256140` TConstantString / TConstantWideString。
- 与既有深档一致：TGetFromContext_Float（29 实例、64 入边、9 直连）、I32（11、10 EffectiveParams + 1 直连）、U32（11）、TAlias（45 槽、41 alias、#113931 shared 3 函数）、TFunctionCall（45 getter、String 3）、TFunctionDeclaration（三函数原型 / 公式）、TConstantWideString（9 值 / 9 ==）、TIntrinsicCall_2Param（19 条 == 入边 / WideString 9）。
- 可见性 / 工具：`TableStore.tables()['others']` 有本类 count 3 title「从上下文获取·字符串」；`core/ndf_edit.py` set_scalar 不支持 TableString；`core/table_store.py` parse_text 支持 `str:` / `tran:`、set_cell 接受 TableString；`core/assemble_model.py` 无表达式 op。

**来源 / 检索**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → TGetFromContext_String；`data/ndf/everything.ndfbin`；`archive/builds/pre-restore/everything_live.ndfbin`。
- `docs/UNIT_SCHEMA.md:463`（3 | 2 | Name, Variability）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（TableString=STRG 下标、TransTableReference=TRAN 下标、稀疏实例、严格 schema）。
- `docs/modules/deep/TGetFromContext_Float.md/.json`、`TGetFromContext_I32.md/.json`、`TGetFromContext_U32.md/.json`、`TAlias.md/.json`、`TFunctionCall.md/.json`、`TFunctionDeclaration.md/.json`、`TConstantWideString.md/.json`、`TIntrinsicCall_2Param.md/.json`、`TIntrinsicCall_3Param.md/.json`。
- `archive/shelved/reverse_engineering/re_rtti.txt`（上述行）；`data/orig/WarGame3.exe.orig`（上述字节偏移；只读字符串搜索）。
- `archive/research/rd_mod-src/development/tools/audit/build.py:69`（"Preserve … HUD lookup expression trees" 注释，非正式文档）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`（通读：只有粒子 / 开火特效参数，无 `GetFromContext`/`Evaluable`/`parAmmoType`）；`archive/research/rd_mod-src/development/docs/*.md` 全 grep `GetFromContext` / `Evaluable` / `TFunctionDeclaration` / `parAmmoType` / `estring` = 0；`docs/modules/03-visual.md`、`docs/modules/00-overview.md` grep `GetFromContext` = 0。
- `web_search`：`Wargame Red Dragon NDF "TGetFromContext"`、`"TGetFromContext_String"`、`Wargame Red Dragon "parAmmoType"`、`Eugen Evaluable "TAlias" NDF` —— 无字段级相关公开结果。
- `data/editor/project.json`、`core/table_store.py`、`core/assemble_model.py`、`core/ndf_edit.py`、`core/ndf_build.py`（当前可用的查看 / 编辑面）。

---

## 9. 实验规格（全部 not_run）

| id | 怎么做（测试副本） | 看什么 / 判读 |
|---|---|---|
| `ctxstr_t01_name_is_lookup_key` | 克隆 `#113892`，Name→`parNoSuchAmmoType`，重指 `#113878.EffectiveParams[0]`（其余不动）；对已知 ammoType / parRange 的单位看 `#113877.RangeIndexColorEvaluable`。 | 降 else/空 #160/0 → Name 是按名查找键且 call 级隔离可行；不变 → Name 不参与读值；加载/报错 → unknown key 行为。 |
| `ctxstr_t02_name_case_sensitivity` | 克隆 `#113895`，Name→`PARAMMOTYPE`（或 `parammotype`），重指 `#113879.EffectiveParams[0]`；用 Artillery 且三 float 已知的单位比较 Accuracy 原公式 `/` 与 else `*20`。 | 仍走 Artillery → 大小写不敏感；变 `parHitProbability*20`/空 → 区分大小写；报错 → 严格查找。 |
| `ctxstr_t03_name_type_mismatch` | 克隆 `#113902`，Name→同宿主已有但类型为 float 的上下文键 `parRange`，重指 `#113881.EffectiveParams[0]`（槽仍期望 estring）；看 AmmoCapacity 档位 / 报错。 | 报错 / 空 / 落 else → 运行时做类型检查或取不到 estring；仍按原值 → 按槽位绑定或名字类型不参与。 |
| `ctxstr_t04_alias_name_not_binding` | 只改 `TAlias #113931._ShortDatabaseName`：`parAmmoType`→`parAmmoTypeX`（不动 3 个 getter.Name、9 个 ==、Params/EffectiveParams）；比较 3 个 UI 字段。 | 全不变 → alias 名只是可读标签，按槽位 index 绑定；变/报错 → getter 与 alias 的名字匹配也参与绑定。本实验同时影响 3 个函数。 |
| `ctxstr_t05_share_one_getter` | 把 `#113879.EffectiveParams[0]` 与 `#113881.EffectiveParams[0]` 都重指 `#113892`，3 个 call 共用 1 个 String getter；比较 3 个 UI 字段并跨单位 / 多次求值看稳定性。 | 全一致 → getter 无状态、可共享 / 去重；部分变/报错 → 每 call 需独立 getter（或按对象身份绑定 / 缓存）。 |
| `ctxstr_t06_variability_effect` | 克隆 `#113892`：A 删除 Variability；B 把 TRAN[29] System 改成 TRAN[28] Fx；分别重指 `#113878.EffectiveParams[0]`。 | 都不变 → Variability 仅元数据；报错/值变 → 引擎读它；删除无效 → 必需；仅某值可用 → 枚举约束。 |
| `ctxstr_t07_replace_with_wide_constant` | 克隆 call `#113878` 得 call′（Function 仍 `#113894`）；克隆 `TConstantWideString #114027`（Value=ATGM）；把 call′.EffectiveParams[0] 由 String getter 换成 w′；宿主 Range 字段重指 call′；用 ammoType=ATGM 的单位比较。 | 能加载且 ATGM 分支生效 → 槽接受 ewstring 字面量 / 隐式转换；加载失败或恒 else → estring 槽不接受 WideString，仍需 String getter 或 TConstantString（NDF 无实例）。 |
| `ctxstr_t08_alias_expectedtype` | 把 `#113931.ExpectedType` 由 `estring` 改成 `float`（或 `ewstring`），不动 getter / 比较；比较 3 个 UI 字段 / 看加载报错。 | 无影响 → ExpectedType 只是提示 / 不校验；失败或求值变 → 参与校验 / 分派。 |
| `ctxstr_t09_getter_required_properties` | 克隆 `#113892`：A 删除 Name；B Name 改为空串 `""`；分别重指 `#113878.EffectiveParams[0]`；看加载与 Range 求值。 | 加载失败 → Name 必需；加载但恒 else/空 → 缺失 / 空键有回退；仍读原值 → Name 可能在编译期固化 / 另有机制。 |
| `ctxstr_t10_context_source_domain_probe` | 不改数据。挑 9 类弹药代表单位（ATGM / Artillery / SAM / Canon / Autocannon / Grenade / Bullet / LAW / Rocket）与多武器单位，记录 3 个 UI 字段，反推引擎给的 parAmmoType 值、看是否超出 9 标签 / 多武器取哪个。 | 分组与 9 标签一致 → 分支表旁证；都落 else → 可能另有字符串 / 输入。只观察，不能单独证明键名机制。 |

> 子 Agent 不启动游戏、不改 NDF；以上仅测试规格，等待 lead 的统一测试通道。

---

## 10. 未决问题

1. **`Name` 是否确为按名查找的上下文键**：本类没有 `_ShortDatabaseName`，Name 是唯一候选；未反编译 / 未实测。待 `ctxstr_t01` / `t02` / `t09`。
2. **`parAmmoType` 的值由什么引擎属性产生**（`TAmmunition.ProjectileType`？`TypeArme`？武器主类型？UI 弹种？）；多武器单位给一个还是多个值；9 个标签是否封闭全集？NDF 只有 3 个 Name + 9 个 WideString 常量，没有枚举 / 映射。
3. **`estring`（窄）与 9 个 `ewstring` 的 `TConstantWideString` 如何 `==`**：有隐式转换吗？大小写敏感、尾随空白、Unicode 归一化？未测。
4. **缺键 / 空串 / 类型不匹配时行为**：返回空串、落 else、报错日志还是崩溃？三个函数的 else（空 #160 / `parHitProbability*20` / 空 #160）会不会掩盖错键？
5. **`Variability=System` 的语义**（缓存域？求值可变性？）以及引擎是否读取；为什么只有 5 个 `TGetFromContext_*` 类有它、为什么 55/55 都是 System，而枚举里还能见 Fx？
6. **为什么 3 个内容完全相同的 getter 不共用一个对象**（编译器每 call 生成？手写？）；共享同一 getter 是否安全（对象身份是否参与上下文绑定 / 缓存）？待 `ctxstr_t05`。
7. **`TAlias._ShortDatabaseName` 是否必须与 getter.Name 一致**：原版 3/3 精确一致，但可能只是命名约定；改一边会怎样（`ctxstr_t04`）？
8. **为什么本类没有 `_ShortDatabaseName`** 而 9/29 Float、1/11 I32 有？是否两类编译器产物（旧式 / 新式）；String 类是否也支持 SDN（会不会被忽略）？未测。
9. **三个宿主字段求值是否共享同一个 context 对象 / 同一个 parAmmoType 值**，还是各自构建（不同 UI 页 / 数据）？NDF 看不出来。
10. **`TModernWarfareUnitDescriptorResource #113877` 何时、如何被引擎取用**（哪个模式 / 哪张 UI 卡 / 是否 3 个 String 字段都显示）；它是 top-level 无入边，静态图找不到调用者。
11. **为什么 `parAmmoType` / `parRange` 等键名不在 exe 字符串里**（字节搜索 0）：在别处生成（Packed NDF / 运行时反射 / 动态拼接）还是有其它数据文件？本次只查了 exe 与 everything.ndfbin。
12. **值域是否有第 10 种**：9 个标签只是静态分支；引擎可能发其它字符串（Range / Accuracy / AmmoCapacity 落 else）；是否有未导出的 ammoType 需要补分支？
13. **本类在别的 NDF / 版本 / DLC 是否有更多实例**：只核对了 `data/ndf/everything.ndfbin` 与 pre-restore（3/3 同值）；其它未查。
14. **能否使用 `TGetFromContext_WString` / `TConstantString`**（exe 类名表有、NDF 0 实例）做宽字符串 / 窄字面量对象；当前 375 类的 NDF 是否允许创建本库未出现的同族类？未试。
15. **求值结果是否缓存，ammoType 变化（换武器 / 升级）是否刷新**；`Variability` 是否与此有关？

---

## 附录 A · 3 实例 / 调用 / 闭包速查

```
#113892  TGetFromContext_String  Name=parAmmoType  Variability=TRAN[29] System  ->  #113878.EffectiveParams[0]
   #113878 TFunctionCall  host=#113877.RangeIndexColorEvaluable  ->  #113894 RangeIndexColorEvaluator  Code #113930
   closure: call 124 / function 121 / code 120
#113895  TGetFromContext_String  Name=parAmmoType  Variability=TRAN[29] System  ->  #113879.EffectiveParams[0]
   #113879 TFunctionCall  host=#113877.AccuracyEvaluable  ->  #113899 AccuracyEvaluator  Code #113933
   closure: call 18 / function 13 / code 12
#113902  TGetFromContext_String  Name=parAmmoType  Variability=TRAN[29] System  ->  #113881.EffectiveParams[0]
   #113881 TFunctionCall  host=#113877.AmmoCapacityIndexColorEvaluable  ->  #113904 AmmoCapacityIndexColorEvaluator  Code #113940
   closure: call 90 / function 87 / code 86

host #113877 TModernWarfareUnitDescriptorResource: top=True, 32 props, 0 in-edges, out=0, closure 374 objects / 13 classes
shared TAlias #113931: _ShortDatabaseName=parAmmoType, ExpectedType=estring; in=12 (3 Params[0] + 9 ==.Param0)
9 == (BinopCall_"==", Intrinsic=38; Param0=#113931; Param1=TConstantWideString):
  113979 ATGM, 113982 Artillery, 114030 SAM, 114039 Canon, 114089 Autocannon,
  114141 Grenade, 114166 Bullet, 114189 LAW, 114209 Rocket
T-34 #19914 closure 295: TGetFromContext_String=0; GetFromContext_*=0; TAlias=0
```

**2 个声明属性**：`Name`（TableString，prop 1576，3/3 = `parAmmoType` / STRG 29542） · `Variability`（TransTableReference，prop 1577，3/3 = TRAN[29] `System`）。无 `_ShortDatabaseName`。
