# TModernWarfarePlayerXPCalculatorDescriptor — 现代战争玩家经验计算器描述符

> **一句话**：Red Dragon 的全局「玩家结算 XP」单例描述符——唯一实例 `#50`、16 个属性（11 个 Float32 倍率 + 5 个 `*Evaluable`），5 条编译表达式给出时长 / 胜利等级 / 连胜 / 奖励 / 总 XP 的公式。
>
> **状态**：`needs_test` · **置信**：`确定`（结构、计数、公式）/ 行为未实测 · **作者**：deep-playerxpcalc · 2026-12-22

## 0. 60 秒版

- **唯一实例 `#50`**（`class_id 15`，`top=True`，0 条 NDF 入边，object offset 4669）；EXPR 导出路径 **`$/GFX/Everything/WargamePlayerXPCalculatorDescriptor`**。
- **16 属性**：`XPMultiplierTotalVictory … XPMultiplierRanked` 11 个 **Float32**（7 个胜负结果档 + 4 个模式档）+ `GameDurationXPEvaluable / VictoryLevelXPEvaluable / WinstreakMultiplierEvaluable / BonusEvaluable / TotalXPEvaluable` 5 个 **ObjectReference → TFunctionCall**。
- **闭包 63 对象 / 11 类 / 86 边**：5 个 call → 5 个 `TFunctionDeclaration` → Code AST；13 个 `TGetFromContext_*` getter；12 个 `TAlias`；3 个 `TIntrinsicCall_3Param`、18 个 `TIntrinsicCall_2Param`；3 个 `TConstantInteger`、3 个 `TConstantFloat`。
- **5 条公式**（详见 §3）：
  - `GameDurationXP = min(100, 100·inGameDuration/35)`
  - `VictoryLevelXP = inGameDurationXP × inVictoryLevelMultiplier`
  - `WinstreakMultiplier = min(2, 1 + inWinstreak/10)`
  - `Bonus = (inGameDurationXP×inWinStreakMultiplier/1000) × (inTheMoreTheBest ? inPercent : 100−inPercent)`
  - `TotalXP = (inVictoryLevelXP+inKillsBonusXP+inCommandPointsBonusXP+inCasualtiesBonusXP) × inTotalXPMultiplier`
- **11 个 `XPMultiplier*` 不在任何表达式里**：NDF 引用图中是孤立标量；EXE 逐个登记成可读写 float 属性（字段偏移 `+0x1c..+0x44`），本地化有 “Victory level / Win streak / Campaign XP / Multiplayer XP / Ranked XP / Skirmish XP / XP Won Details”；具体 C++ 消费点**未定位** → 待测（§9）。
- **E-001 修正**：闭包内 13 个 `Variability`、21 个 `Intrinsic` 都是 `0x09+0xAAAAAAAA` **IMPR 引用**，不是 TRAN 下标。`Variability` 真实是 `$/Variability/Fx`（**不是旧档写的 `System`**）；`Intrinsic` 30–35 真实是 `$/System/EvaluableIntrinsics/{ifte,IntrinsicOperatorMul,…}`。见 §5。

---

## 1. 它是什么：唯一实例与定位

| 项 | 值 |
|---|---|
| 类 / class_id | `TModernWarfarePlayerXPCalculatorDescriptor` / **15** |
| 实例 | **仅 `#50`**（`top=True`；`n.objects[50].offset=4669`） |
| 属性 | **16/16** 填满；prop_id **110–125**；无 `_ShortDatabaseName` / `ClassNameForDebug` |
| 引用 | **出 5**（指向 5 个 `TFunctionCall`），**入 0**（126,019 对象全扫） |
| 导出 | EXPR `$/GFX/Everything/WargamePlayerXPCalculatorDescriptor`（闭包内唯一有 export path 的对象） |
| 闭包 | **63 对象 / 11 类 / 86 条内部边** |
| T-34-85M | 不可达（`Unit_T34_85M #19914` 的 295 对象闭包 0 命中；`data/editor/project.json` 相关串 0） |
| 编辑器入口 | `/unit` 不可见；通用表编辑器 `others` 有 1 条：`id=TModernWarfarePlayerXPCalculatorDescriptor, count=1, title="现代战争玩家经验计算器描述符"` |
| RTTI | `re_rtti.txt:8680 .?AVTModernWarfarePlayerXPCalculatorDescriptor@IA@Eugen@@`；`:8681` 是 `Eugen::Meta::TSingleton<…,0>` |
| 数据 | `data/ndf/everything.ndfbin`（1,578,004 B；126,019 对象 / 375 类 / 30,258 top-level / 16,219 TRAN / 328 IMPR slots）；pre-restore 副本同 id 同值 |

**它不是单位模块**：无 `Modules` 槽、无 `TModuleSelector`、无 `TActionCall` 入边，`/unit` 也看不见它。它是 top-level 的全局描述符——一改就是所有模式、所有玩家的结算。游戏里它叫“玩家 XP”（账号等级/XP），不是单位老兵经验（那是 `TModernWarfareExperienceModuleDescriptor` / `TModernWarfareExperienceLevelDescriptor`）；官方手册 p.4 只说玩家等级随单人战役进展、多人/遭遇战战果增长，没有公式。

---

## 2. 16 个属性：值、类型、EXE 布局

### 2.1 11 个 Float32 倍率

对象顺序（= prop_id 升序 = EXE 注册顺序）：

| # | prop_id | 属性 | 值 | float bits | EXE 字段 | 读法（推断） |
|---:|---:|---|---:|---|---|---|
| 1 | 110 | `XPMultiplierTotalVictory` | **1.0** | `0x3f800000` | +0x1c | 结果档：完全胜利 |
| 2 | 111 | `XPMultiplierMajorVictory` | **0.9** | `0x3f666666` | +0x20 | 结果档：重大胜利 |
| 3 | 112 | `XPMultiplierMinorVictory` | **0.8** | `0x3f4ccccd` | +0x24 | 结果档：小胜 |
| 4 | 113 | `XPMultiplierTotalDefeat` | **0.4** | `0x3ecccccd` | +0x28 | 结果档：完全失败（7 档最低） |
| 5 | 114 | `XPMultiplierMajorDefeat` | **0.5** | `0x3f000000` | +0x2c | 结果档：重大失败 |
| 6 | 115 | `XPMultiplierMinorDefeat` | **0.6** | `0x3f19999a` | +0x30 | 结果档：小败 |
| 7 | 116 | `XPMultiplierDraw` | **0.7** | `0x3f333333` | +0x34 | 结果档：平局 |
| 8 | 117 | `XPMultiplierSkirmish` | **0.8** | `0x3f4ccccd` | +0x38 | 模式档：遭遇战（“Skirmish XP”） |
| 9 | 118 | `XPMultiplierCampaign` | **1.0** | `0x3f800000` | +0x3c | 模式档：战役（“Campaign XP”） |
| 10 | 119 | `XPMultiplierMulti` | **1.0** | `0x3f800000` | +0x40 | 模式档：多人（“Multiplayer XP”，字段名缩写） |
| 11 | 120 | `XPMultiplierRanked` | **1.2** | `0x3f99999a` | +0x44 | 模式档：排位（“Ranked XP”；4 个里唯一 >1） |

> 读法依据：字段名；US 本地化确有 `Victory level`、`Win streak`、`Campaign XP`、`Multiplayer XP`、`Ranked XP`、`Skirmish XP`、`XP Won Details : %1 pts`、`TOTAL XP WON`；EXE 把这 11 个名字登记为可读写 float（偏移 +0x1c..+0x44）。**但 NDF 里它们 0 出边（不在任何 evaluator 的 Code 中）；C++ 消费点未定位，“结果档 × 模式档”的乘法组合是强推断，未实测。**

### 2.2 5 个 `*Evaluable`（ObjectReference → TFunctionCall）

| prop_id | 属性 | 目标 | 函数 / Code | 形参（EffectiveParams） | EXE helper |
|---:|---|---|---|---|---|
| 121 | `GameDurationXPEvaluable` | #51 | #57 `GameDurationXPEvaluator` / #74 | `InGameDuration`(U32 #56) | `TEvaluableCallHelper<int,0>` |
| 122 | `VictoryLevelXPEvaluable` | #52 | #60 `VictoryLevelXPEvaluator` / #76 | `InGameDurationXP`(U32 #58), `InVictoryLevelMultiplier`(Float #59) | `TEvaluableCallHelper<int,0>` |
| 123 | `WinstreakMultiplierEvaluable` | #53 | #62 `WinstreakMultiplierEvaluator` / #79 | `InWinstreak`(U32 #61) | `TEvaluableCallHelper<float,0>`（唯一 float） |
| 124 | `BonusEvaluable` | #54 | #67 `BonusEvaluator` / #81 | `InGameDurationXP`(U32 #63), `InWinStreakMultiplier`(Float #64), `InPercent`(U32 #65), `InTheMoreTheBest`(Bool #66) | `TEvaluableCallHelper<int,0>` |
| 125 | `TotalXPEvaluable` | #55 | #73 `TotalXPEvaluator` / #85 | `InVictoryLevelXP`(U32 #68), `InKillsBonusXP`(U32 #69), `InCommandPointsBonusXP`(U32 #70), `InCasualtiesBonusXP`(U32 #71), `InTotalXPMultiplier`(Float #72) | `TEvaluableCallHelper<int,0>` |

- 5 个 call 的 `_ShortDatabaseName` 全是模板短名 **`BinopCall_"[]"`**（STRG 13），**不是函数名**；真函数名在上面“函数”一列（`TFunctionDeclaration._ShortDatabaseName`）。
- 5 个 call 的 `EffectiveParams` 与 5 个声明 `Params` 的槽位 **13 槽逐位对齐**（`InGameDurationXP` 的 2 个 getter #58/#63 共用形参 #77）。
- EXE 的 evaluable 字段偏移是 `+0x48`(121)、`+0x54`(122)、`+0x60`(123)、`+0x6c`(124)、`+0x78`(125)，每个 12 字节；其余 4 个是 int helper，只有 `WinstreakMultiplierEvaluable` 是 float helper。

---

## 3. 五条 XP 公式（由 63 对象 AST 重建）

约定：`inGameDuration` 等是 `TAlias` **形参名**；`#N` 是 `everything.ndfbin` 对象 id。算子语义以 IMPR 解码为准（§5）：30=`ifte`、31=`IntrinsicOperatorMul`、32=`IntrinsicOperatorGreater`、33=`Add`、34=`Sub`、35=`Div`。

### 3.1 GameDurationXPEvaluator（#51 → #57 → Code #74，3Param/ifte）

```
#74 = IF(#93 > 100) { 100 } ELSE { #93 }
#93  = #100 × 100
#100 = 1 − #106
#106 = #111 / 35.0
#111 = 35.0 − inGameDuration        # inGameDuration:unsigned
⇒ min(100, 100.0 × inGameDuration / 35.0)
```

- 节点：#74 Param0=#91，Param1=#92(100)，Param2=#93；#91 = #93 > #92；#100 = #102(1) − #106；#111 = #112(35.0) − #75；#106 = #111 / #112。
- 35.0 常量 **#112** 是闭包私有（两入边 #106.Param1 / #111.Param0 全在闭包内）；100 常量 #92、1 常量 #102 都另有闭包外父节点。

### 3.2 VictoryLevelXPEvaluator（#52 → #60 → Code #76，2Param/Mul）

```
#76 = inGameDurationXP × inVictoryLevelMultiplier
```

- 形参 #77 `inGameDurationXP:unsigned`、#78 `inVictoryLevelMultiplier:float`；Code = #77 × #78。
- 注意**形参名是 `inGameDurationXP`**（不是 `inVictoryLevelXP`）：这一项把时长 XP 与胜利等级倍率相乘。推测对应结算页的 “Victory level” 行。

### 3.3 WinstreakMultiplierEvaluator（#53 → #62 → Code #79，3Param/ifte → float）

```
#79 = IF(#96 > 2) { 2 } ELSE { #96 }
#96 = (#80 / 10.0) + 1
⇒ min(2.0, 1.0 + inWinstreak / 10.0)        # 结果 helper 为 float（唯一）
```

- #79 Param0=#94，Param1=#95(2)，Param2=#96；#94 = #96 > #95；#96 = #101 + #102(1)；#101 = #80 / #107(10.0)。
- 若 `inWinstreak` 是整数连胜数：0→1.0、1→1.1、…、10→2.0 封顶（推断）。常量 #107/#95/#102 都另有闭包外父节点。

### 3.4 BonusEvaluator（#54 → #67 → Code #81，3Param/ifte）

```
#81 = IF(inTheMoreTheBest) { #97 } ELSE { #98 }
#97 = #103 × inPercent
#98 = #103 × (100 − inPercent)        # 100 = #92, inPercent = #83
#103 = #108 / 1000.0                   # 1000.0 = #109
#108 = inGameDurationXP × inWinStreakMultiplier
⇒ base = (inGameDurationXP × inWinStreakMultiplier) / 1000.0
  Bonus = base × (inTheMoreTheBest ? inPercent : 100 − inPercent)
```

- 布尔来源 #84 `inTheMoreTheBest:bool`（`EffectiveParams[3]` 是 #66 `TGetFromContext_Bool`，`Name=InTheMoreTheBest`），既是 #67.Params[3] 形参，也是 #81.Param0 条件。`inPercent` 来自 #65（`Name=InPercent`，U32）。
- `base` 的分母 1000.0 与 `100−inPercent` 的 100 都是闭包外共享常量；不要就地改（§4.1）。

### 3.5 TotalXPEvaluator（#55 → #73 → Code #85，2Param/Mul）

```
#85 = #99 × inTotalXpMultiplier        # #90, float
#99 = #105 + inCasualtiesBonusXP       # #89, #71
#105 = #110 + inCommandPointsBonusXP   # #88, #70
#110 = inVictoryLevelXP + inKillsBonusXP   # #86/#68 + #87/#69
⇒ (inVictoryLevelXP + inKillsBonusXP + inCommandPointsBonusXP + inCasualtiesBonusXP) × inTotalXPMultiplier
```

- **重要**：`TotalXPEvaluator` 的求和里**没有** `WinstreakMultiplierEvaluator` 与 `BonusEvaluator` 的输出。这两项以及 11 个倍率如何被 C++ 并入最终 XP，未知（`needs_test`）。不要把 `TotalXPEvaluable` 直接当结算页的最终数字。

### 3.6 数字示例（说明性，不是游戏实测）

`inGameDuration=20, inVictoryLevelMultiplier=0.9, inWinstreak=5, inPercent=60, inTheMoreTheBest=true, inKillsBonusXP=30, inCommandPointsBonusXP=40, inCasualtiesBonusXP=20, inTotalXPMultiplier=1.0`：

`GameDurationXP=57.1429 → VictoryLevelXP=51.4286；WinstreakMultiplier=1.5；Bonus=5.1429；Total=(51.4286+30+40+20)×1.0=141.4286`（取整/截断未计）。

---

## 4. 闭包与引用关系

`#50` 的 out 5 条 → 5 个 `TFunctionCall`。每个 call 的 `Function` → 1 个声明；`EffectiveParams` → getter；声明 `Params` → TAlias、`Code` → 表达式根。全闭包 **63 对象 / 11 类 / 86 条内部边**，**没有出闭包的边**（只有 5 个共享常量另有外部父节点）。

| 类 | 个数 | 对象 id |
|---|---:|---|
| TModernWarfarePlayerXPCalculatorDescriptor | 1 | 50 |
| TFunctionCall | 5 | 51,52,53,54,55 |
| TFunctionDeclaration | 5 | 57,60,62,67,73 |
| TGetFromContext_U32 | 9 | 56,58,61,63,65,68,69,70,71 |
| TGetFromContext_Float | 3 | 59,64,72 |
| TGetFromContext_Bool | 1 | 66 |
| TAlias | 12 | 75,77,78,80,82,83,84,86,87,88,89,90 |
| TIntrinsicCall_3Param | 3 | 74,79,81 |
| TIntrinsicCall_2Param | 18 | 76,85,91,93,94,96,97,98,99,100,101,103,104,105,106,108,110,111 |
| TConstantInteger | 3 | 92,95,102 |
| TConstantFloat | 3 | 107,109,112 |

- **入边 0**：#50 不被任何对象引用；它是 top-level（`top=True`）且有 EXPR 导出，由引擎加载。闭包内只有 #50 有导出路径。
- **1 对 1**：5 个 call 各 1 入边（#50 的 5 个字段）；5 个声明各 1 入边（对应 call）；13 个 getter 各 1 个 EffectiveParams 槽（无共享）；`#58`/`#63` 是两个独立的同名 `InGameDurationXP` getter。
- **TAlias 共享**：#77 入度 4（#60.Params[0]、#67.Params[0]、#76.Param0、#108.Param0）；#83 入度 3；其余 10 个别名入度 2。
- **闭包内共享**：#93、#96、#103 各 2 入边（条件与分支各读一次）。

### 4.1 闭包外共享常量（改前必看）

| id | 常量 | 总入度 | 闭包外父节点 |
|---:|---|---:|---|
| 92 | `TConstantInteger 100` | 5 | `#100292 TActionCall.NamedParams` |
| 95 | `TConstantInteger 2` | 32 | 30 条（`#113939..#114229` 等 `TIntrinsicCall_*`、`#100175..#100351` `TActionCall.NamedParams`） |
| 102 | `TConstantInteger 1` | 36 | 34 条（`#148/#152` 2Param、6 个 `TPinnableValue.InitialValue`、`TActionCall.NamedParams`、`#1139xx..#1142xx` 等） |
| 107 | `TConstantFloat 10.0` | 2 | `#102821 TPinnableValue.InitialValue` |
| 109 | `TConstantFloat 1000.0` | 3 | `#113977`、`#114204` 的 `TIntrinsicCall_2Param.Param1` |
| 112 | `TConstantFloat 35.0` | 2 | 无（两入边 #106/#111 全在闭包内，**唯一私有常量**） |

---

## 5. E-001 / IMPR 重新解码（本档的重要修正）

`0x09 + 0xAAAAAAAA` 在 NDF 线格式里是 **import 引用**（payload 为 u32 IMPR slot），不是 TRAN 下标。旧工具 `ndf.py` / `schema_reference` 把它显示成 `TransTableReference` → `n.trans[slot]` 的名字，是误读。按 `DEEP_ERRATA.md` E-001 的 `IMPR` ReferenceTree 解析（节点 `token,slot,childCount` 三个 u32，子偏移相对 node+12；`n.trans[token]` 只用于拼路径）：

| IMPR slot | 真实路径 | 字段 | #50 闭包计数 | 语义 |
|---:|---|---|---:|---|
| 29 | `$/Variability/Fx` | getter `Variability` | **13** | 13 个 getter 的 Variability = **Fx**；全库 55 个 TGetFromContext_* 同此 |
| 30 | `$/System/EvaluableIntrinsics/ifte` | 3Param `Intrinsic` | 3 | 三目条件（#74/#79/#81） |
| 31 | `$/System/EvaluableIntrinsics/IntrinsicOperatorMul` | 2Param `Intrinsic` | 6 | 乘法（#76,#85,#93,#97,#98,#108） |
| 32 | `$/System/EvaluableIntrinsics/IntrinsicOperatorGreater` | 2Param `Intrinsic` | 2 | 大于（#91,#94） |
| 33 | `$/System/EvaluableIntrinsics/IntrinsicOperatorAdd` | 2Param `Intrinsic` | 4 | 加法（#96,#99,#105,#110） |
| 34 | `$/System/EvaluableIntrinsics/IntrinsicOperatorSub` | 2Param `Intrinsic` | 3 | 减法（#100,#104,#111） |
| 35 | `$/System/EvaluableIntrinsics/IntrinsicOperatorDiv` | 2Param `Intrinsic` | 3 | 除法（#101,#103,#106） |

- 闭包 import 字段合计 **34**（13 Variability + 21 Intrinsic）；全库 import 引用 13,043（含嵌套），IMPR 328 slots 全部使用。**本类自己的 16 个字段没有一个 import 字段**（11 Float32 + 5 OREF）。
- 旧 `n.trans` 读法为何“看起来错位”：`n.trans[29]='System'`、`[30]='EvaluableIntrinsics'`、`[31]='ifte'`、`[32]='IntrinsicOperatorMul'`、`[33]='IntrinsicOperatorGreater'`、`[34]='IntrinsicOperatorAdd'`、`[35]='IntrinsicOperatorSub'`…… 恰好整体错一位。**不要把旧显示名当作字段语义**；真实语义在 IMPR 路径里。
- 文本 WSD 旁证：`archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd:1068–1072` 的 `TIntrinsicCall_NParam ( … Intrinsic : t09 = $/System/EvaluableIntrinsics/ToVector )` —— 文本形态也是 `t09` + 路径。
- **因此旧档需改的句子**：`TGetFromContext_Bool/Float/I32/U32/String` 中 “Variability=TRAN[29] 'System'（55/55）”→“IMPR[29] `$/Variability/Fx`（55/55）”；`TIntrinsicCall_*` 中 “EvaluableIntrinsics 枚举内码（推断）”→建议写明 “IMPR slot，解析为 `$/System/EvaluableIntrinsics/<name>`”。数字→语义表本身恰好一致。

---

## 6. EXE 只读旁证（`data/orig/WarGame3.exe.orig`，30,103,040 B）

- **RTTI**：`re_rtti.txt:8680` 有类名 `.?AVTModernWarfarePlayerXPCalculatorDescriptor@IA@Eugen@@`；`:8681` 有 `Eugen::Meta::TSingleton<…,0>`（单例）。
- **类注册**：类名字符串 @ file `0x15c4a60` / VA `0x19c5660`；VA `0xcad190` 处 `push 0x84`（对象大小 132 B）、push 类名、call `0x54f140`，指针存到 `[0x204dd20]`。`0x84 = 28 + 11×4 + 5×12`。
- **属性注册**：VA `0xcb1470`（file `0x8b0870`）按顺序 `push offset, 0, 属性名VA` → `call 0x5658a0`（16 次）。11 个 float 偏移 0x1c–0x44（类型 helper `0x544860` → `TPropertyFastAndDumbReadWriteField<float>`）；5 个 evaluable 偏移 0x48/0x54/0x60/0x6c/0x78：`0x824720` → `<TEvaluableCallHelper<int,0>>`（4 个），`0x60a730` → `<TEvaluableCallHelper<float,0>>`（#53 Winstreak）。
- **xref**：类名只有 1 条代码 xref（`0xcad1f6 push 0x19c5660`，注册函数）；16 个属性名各只有注册函数里 1 条 push；**没有找到直接读取数值的 C++ 消费点**。
- **12 个上下文键名**（.rdata 连续区 file `0x15bbe50–0x15bbf37`，VA `0x19bca50–0x19bcb37`）与 #50 闭包 13 个 getter 的 12 个不同 `Name` 逐字一致：

  `InGameDuration`(0x15bbe50) · `InGameDurationXP`(0x15bbe60) · `InVictoryLevelMultiplier`(0x15bbe74) · `InWinstreak`(0x15bbe90) · `InWinStreakMultiplier`(0x15bbe9c) · `InPercent`(0x15bbeb4) · `InTheMoreTheBest`(0x15bbec0) · `InVictoryLevelXP`(0x15bbed4) · `InKillsBonusXP`(0x15bbee8) · `InCommandPointsBonusXP`(0x15bbef8) · `InCasualtiesBonusXP`(0x15bbf10) · `InTotalXPMultiplier`(0x15bbf24)

- **US 本地化（.dic，经 core/game_data.py + core/schema_audit.read_dic）**：`XP Won Details : %1 pts`、`Victory level`、`Win streak`、`TOTAL XP WON`、`Campaign XP`、`Multiplayer XP`、`Ranked XP`、`Skirmish XP`。它们支持 7 结果档 + 4 模式档的命名读法，但不是公式证据。
- **官方手册 p.4**：仅说玩家等级随单人战役进展、多人/遭遇战战果增长；无公式。

---

## 7. 怎么用 / 怎么改

### 7.1 看

```python
import sys; sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TModernWarfarePlayerXPCalculatorDescriptor')   # 15
o = [x for x in n.objects if x.class_id == cid][0]                      # #50
print(o.top, o.offset)     # True 4669
# 5 个入口 → #51..#55；函数 #57/#60/#62/#67/#73；Code #74/#76/#79/#81/#85
```

`/unit` 看不到；通用表编辑器 / `TableStore` 的 `others` 把它列为标题 **“现代战争玩家经验计算器描述符”**、count=1。

### 7.2 改倍率（最便宜）

11 个 `XPMultiplier*` 是 4 字节 Float32，可原位改：

- `TableStore.set_cell(50, 'XPMultiplierSkirmish', '1.6')`（覆盖层，测试用）
- 或 `NdfEditor(raw).set_scalar(ed.doc.objects[50], 'XPMultiplierSkirmish', 1.6)` → `to_bytes()`

**注意**：这些字段是否被引擎读尚未证实（PXP-T01/T02）；全局单例，改动影响所有玩家/模式，务必在测试副本做。

### 7.3 改公式（先克隆闭包）

- 5 个 `*Evaluable` 的值是 `ObjectReference`（8 字节 `class_id,obj_id`），**不能写数字**。
- 要改公式：克隆对应子树（例：`#54 → #67 → #81` 的 18 个对象），再让 `#50.BonusEvaluable` 指向克隆出的 call。`core/ndf_build.py` 的 `clone_object` 只复制记录、不会自动重指；照 `deep_clone.py` 的做法按 `val.off` 把克隆记录内的 u32 目标 id 改成 remap 后的 id。
- 常量慎改：**#92/#95/#102/#107/#109 在闭包外共用**（见 §4.1 表）；**#112=35.0 是唯一私有常量**。要么只改私有常量，要么整条 63 对象闭包一起克隆后再改。
- 改完用 `ndf.load` 重解析确认：`class_id 15`、`#50` 16 属性、5 个 OREF 目标还在、CHNK/TOPO/OBJE 自洽。

### 7.4 写回

NDF 在启动时加载；改完要重启游戏。先备份 `data/ndf/everything.ndfbin`，只改测试副本并用统一测试通道。

### 7.5 位置速查

- `#50` 对象记录在 `n.data`（解压数据，含 **40B header**）偏移 **4669**；`NdfEditor` body 相对偏移 = 4629。
- 11 个 float 的 value 在 doc 偏移 **4681,4693,…,4801**（步长 12；对应 body 偏移 4641 起）。
- 5 个 OREF 的 value 在 doc 偏移 **4817,4837,4857,4877,4897**（`NdfEditor` body 相对再 −40）。
- 直接改字节时保持 4B float / 8B OREF（`class_id,obj_id`）格式。

---

## 8. 坑（必读）

1. **不是模块**：0 入边、T-34 不可达、`/unit` 无入口。不要挂 Modules；改一处 = 全局 XP。
2. **11 个倍率不在表达式里**：NDF 只有孤立标量；EXE 只证到属性注册。不要拿“已改倍率”当已验证事实（先做 PXP-T01/T02）。
3. **`TotalXPEvaluator` 不包含 `WinstreakMultiplierEvaluator` / `BonusEvaluator` 的输出**：不要把它当最终结算值；C++ 如何合并未知。
4. **`*Evaluable` 是 OREF**：不能当数值写；克隆子树后重指。
5. **`_ShortDatabaseName` 是模板短名 `BinopCall_"[]"`**：真名在 `Function`→声明的 `_ShortDatabaseName`。
6. **E-001**：`Variability` raw 29 是 IMPR[29] **`$/Variability/Fx`**，不是 `System`；`Intrinsic` 30–35 是 IMPR 的 `.../EvaluableIntrinsics/<name>`。不要用 `n.trans[slot]` 名字下语义结论。
7. **共享常量**：`#92/#95/#102/#107/#109` 有闭包外父节点；`#102` 入度 36、`#95` 入度 32。只有 `#112` 私有。就地改会波及战略自动结算 / 现代战争 UI 等别的系统。
8. **两个 `InGameDurationXP` getter**：#58 给 `VictoryLevelXPEvaluable`，#63 给 `BonusEvaluable`，是两个独立对象；改一个 Name 只影响对应函数。
9. **`inVictoryLevelXP` (#68) 是上下文入参**；不要与 #58 的 `InGameDurationXP`、#59 的 `InVictoryLevelMultiplier` 混淆。
10. **Name/ExpectedType 是 TableString**（STRG 索引），不是 LocalisationHash / import。改 `Name`/`ExpectedType` 用 `set_cell(..., 'str:...')` 或 `ndf_build.add_string`，不是 `NdfEditor.set_scalar`。
11. **`Intrinsic` 字段改动**必须保留 `09 00 00 00 AA AA AA AA` 头，只改最后的 u32 slot（例：#97 31→33 = 乘变加，PXP-T04）。
12. **不要动原件**；先备份、只做测试副本、NDF 启动时加载 → 重启。
13. **#50 是唯一 top-level**，有 EXPR 导出；删除或添加第二个同类 top-level 实例的引擎行为未知。

---

## 9. 测试规格（全部 `not_run`；由 lead 统一测试通道执行）

| id | 做法 | 判读 |
|---|---|---|
| **PXP-T01** | 副本：把 7 个结局倍率（Total/Major/Minor × Victory/Defeat + Draw）全部改成 0.01（float 4B）；同设置打一局单机 Skirmish，记录 `XP Won Details` / `TOTAL XP WON` / 档案 XP；与原版基线比 | 总 XP 大幅下降且 “Victory level” 变 → 结局档被 C++ 消费；完全不变 → 未消费或另有条件（继续 T02/T03） |
| **PXP-T02** | 副本 A：`XPMultiplierSkirmish` 0.8→1.6；B：`XPMultiplierCampaign` 1.0→2.0；分别打 Skirmish / Campaign | 只在对应模式 XP 变化（约 2×）→ 模式倍率按模式被读；否则映射/消费方式不同 |
| **PXP-T03** | 副本：只把私有常量 `#112` 35.0→70.0；打两局同设置、不同时长的 Skirmish | 同时长时长项约减半 → GameDurationXPEvaluator 被用；不变 → 该 evaluator 未参与或 #112 不是时长常量（`inGameDuration` 单位未知） |
| **PXP-T04** | 副本：只把 `#97.Intrinsic` import slot 31(Mul)→33(Add)，保留 09+AA 头；只改 #97 不改 #98；打一局 | Bonus 真分支变化 → BonusEvaluator / ifte 真分支被引擎执行；不变 → 该分支未走或 Bonus 未参与 |
| **PXP-T05** | 加载冒烟：改值副本重解析一致 → edat_write 到独立测试层 → 启动到主菜单 → 进 Skirmish → 还原 | 每次实验的前置验证；不计语义结论 |
| **PXP-T06**（可选，需排位） | `XPMultiplierRanked` 1.2→2.4；打一局排位对比 | 验证 Ranked 档及与 Multi 是否叠加 |

---

## 10. 未知项（open_questions）

1. 11 个 `XPMultiplier*` 的 C++ 消费点没找到（只有类/属性注册 xref）——如何组合（结果档×模式档？分别喂 `inVictoryLevelMultiplier` / `inTotalXPMultiplier`？）未反编译、未实测。
2. 12 个上下文键由谁填：`inGameDuration` 单位（秒/分？35.0 是否分钟）、`inPercent` 范围、`inTheMoreTheBest` 何时为真、`inWinstreak` 计数口径。
3. 5 个 evaluator 的运行时顺序/是否全部被调用；`WinstreakMultiplierEvaluator`/`BonusEvaluator` 如何并入最终 XP（Total 求和里没有它们）。
4. 4 个 evaluator 的 helper 是 int，但公式里混 float（VictoryLevel、GameDuration、Total）；取整/溢出/类型转换未知。
5. 两个同名 `InGameDurationXP` getter（#58 给 VictoryLevel、#63 给 Bonus）是否被引擎填同一个数值；`inGameDurationXP` 是否就是 `GameDurationXPEvaluable` 的输出。
6. EXPR 导出 `$/GFX/Everything/WargamePlayerXPCalculatorDescriptor` 是否就是引擎取用该单例的键；是否有其它 ndfbin 的路径引用（本轮只查 everything + EXE）。
7. `Variability` 真实 IMPR 目标是 `$/Variability/Fx`；Fx 在求值/缓存里起什么作用、是否可换别的 Variability 值。
8. 倍率取 0 / 负数 / NaN / 极大时的行为；`XPMultiplierRanked=1.2` 是否只在排位生效。
9. `inPercent` 与 `inTheMoreTheBest` 的玩法语义（是否分配一个奖池）；社区无字段级资料。
10. 添加/删除第二个 top-level 同类实例的引擎行为（不要贸然做）。
11. 其它 ndfbin（UI 层）是否通过路径字符串读该单例（本轮 UI 相关文件未搜到，未全量加载 12,093 个 ndfbin）。

---

## 11. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md §2`；`docs/modules/DEEP_ERRATA.md` **E-001**（IMPR 修正）。
- `data/reports/schema_reference.json` 的 TModernWarfarePlayerXPCalculatorDescriptor 条目（objects=1, 16 props）。
- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65…`）与 `archive/builds/pre-restore/everything_live.ndfbin`；原始数据全量只读复核。
- 已读深档：`TGetFromContext_Bool`（batch35，XP 闭包/12 键/BonusEvaluator 公式；其 Variability 句按 E-001 修正）、`TGetFromContext_Float/I32/U32/String`、`TFunctionCall`、`TFunctionDeclaration`、`TAlias`、`TIntrinsicCall_1Param/2Param/3Param/NParam`。
- `docs/NDF_DATA_GRAMMAR.md`、`docs/UNIT_SCHEMA.md:499`、`docs/UNIT_AUTHORING_GUIDE.md`、`docs/modules/05-identity-logic.md`、`docs/modules/00-overview.md`。
- `archive/research/WRG-Patcher-src/src/ndf/composition/wire/{NativeValueLayout.h,DocumentReader.h,ReferenceTree.h}`（经 DEEP_ERRATA 转引）；`archive/research/rd_mod-src/.../XJU9_J20_CHI.unit.wsd:1068–1072`（文本 `Intrinsic : t09 = $/System/EvaluableIntrinsics/ToVector`）。
- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/*.md`、`archive/research/rd_mod-src/development/docs/*`：grep 无 PlayerXP / Evaluable 字段级内容。
- `archive/shelved/reverse_engineering/re_rtti.txt:8680–8681`；`data/orig/WarGame3.exe.orig` 只读字符串/地址 xref/capstone 反汇编（未反编译、未写 EXE）。
- 本机游戏 US `.dic`（经 `core/game_data.py` + `core/schema_audit.read_dic`）：`XP Won Details : %1 pts`、`Victory level`、`Win streak`、`TOTAL XP WON`、`Campaign XP`、`Multiplayer XP`、`Ranked XP`、`Skirmish XP`。
- 官方手册（Steam 托管 PDF，p.4 “PROGRESSION IN THE GAME / PLAYER LEVEL”）：https://media.st.dl.bscstorage.net/steam/apps/251060/manuals/WARGAME_RED-DRAGON_manuel_INT-digital.pdf
- Steam 讨论 “Level of player”（玩家称玩家等级无属性/解锁效果）：https://steamcommunity.com/app/251060/discussions/0/558751813235251132
- `web_search`：Wargame Red Dragon player XP multiplier / win streak bonus / XPMultiplier / TModernWarfarePlayerXPCalculatorDescriptor / InTheMoreTheBest / InGameDurationXP —— 无字段级公开结果（2026-12-22）。

---

## 附录 A · 入口 → 声明 / Code 速查

| evaluable | call | 函数 | Code | 3Param/2Param | EffectiveParams |
|---|---:|---|---:|---|---|
| GameDurationXPEvaluable | 51 | 57 GameDurationXPEvaluator | 74 | 3Param(ifte) | 56 InGameDuration |
| VictoryLevelXPEvaluable | 52 | 60 VictoryLevelXPEvaluator | 76 | 2Param(Mul) | 58 InGameDurationXP, 59 InVictoryLevelMultiplier |
| WinstreakMultiplierEvaluable | 53 | 62 WinstreakMultiplierEvaluator | 79 | 3Param(ifte) | 61 InWinstreak |
| BonusEvaluable | 54 | 67 BonusEvaluator | 81 | 3Param(ifte) | 63 InGameDurationXP, 64 InWinStreakMultiplier, 65 InPercent, 66 InTheMoreTheBest |
| TotalXPEvaluable | 55 | 73 TotalXPEvaluator | 85 | 2Param(Mul) | 68 InVictoryLevelXP, 69 InKillsBonusXP, 70 InCommandPointsBonusXP, 71 InCasualtiesBonusXP, 72 InTotalXPMultiplier |

## 附录 B · 最小复现片段

```python
import sys, struct; sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TModernWarfarePlayerXPCalculatorDescriptor'); print(cid)  # 15
L = [o for o in n.objects if o.class_id == cid]; print([o.id for o in L], L[0].top, L[0].offset)  # [50] True 4669
pn = {p.id: p.name for p in n.properties}
print([(pn[pid], ndf.TYPE_NAMES[v.type], v.value) for pid, v in L[0].props])

# IMPR ReferenceTree
off, size = n.section('IMPR'); blob = n.data[off:off+size]; imp = {}
def walk(o, path, vis):
    if o in vis: return
    vis.add(o); tok, slot, count = struct.unpack_from('<III', blob, o)
    if tok != 0xFFFFFFFF: path = path + [n.trans[tok]]
    if slot != 0xFFFFFFFF: imp[slot] = '/'.join(path)
    for k in range(count):
        walk(o + 12 + struct.unpack_from('<I', blob, o + 12 + 4*k)[0], path, vis)
walk(0, [], set())
print(imp[29], imp[30], imp[31])  # $/Variability/Fx ; $/System/EvaluableIntrinsics/ifte ; .../IntrinsicOperatorMul

# EXE
data = open('data/orig/WarGame3.exe.orig', 'rb').read()
print(hex(data.find(b'TModernWarfarePlayerXPCalculatorDescriptor')))  # 0x15c4a60; VA=+0x400C00
```
