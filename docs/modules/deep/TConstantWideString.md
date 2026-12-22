# TConstantWideString · 宽字符串常量（深度档案）

> 状态：`needs_test`（静态数据、引用图、公式与 RTTI 查证完成；**未启动游戏**） · 置信度：**确定（结构 / 计数 / 引用映射）**；运行时语义为高可信推断 · 作者：`deep-constwidestring` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读解析 + `data/reports/schema_reference.json` + `archive/builds/pre-restore/everything_live.ndfbin`（对照）+ 仓库深档 + 社区文档/RTTI。
> **tests 全部是待执行规格（not_run）；没有启动游戏、没有改任何 NDF。**
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`。
> 对应 JSON：[data/modules/deep/TConstantWideString.json](../../../data/modules/deep/TConstantWideString.json)

---

## 0. 一句话

`TConstantWideString` 是 Evaluable 表达式树里的**内联宽字符串常量叶子**：9 个实例各只有 `Value` 一个 `WideString` 属性，9 个值互不相同（`ATGM / Artillery / SAM / Canon / Autocannon / Grenade / Bullet / LAW / Rocket`）；每个只被一个 `TIntrinsicCall_2Param` 的 `Param1` 引用，父节点是 `parAmmoType == '<值>'` 的 `==` 比较。

- **9 个实例**（class_id 274 / prop_id 1581），唯一声明属性 `Value`（`WideString`，0x08），**9/9 有值、0 个空对象**，全部 `top=false`。
- **入边只有 9 条 / 9 个不同父节点**，全是 `TIntrinsicCall_2Param.Param1`；**出边 0**。
- 9 个父 `==` 节点（Intrinsic 38，`BinopCall_"=="`）的 `Param0` 统一是 `TAlias #113931 parAmmoType`（`ExpectedType=estring`）。
- 这 9 个 `==` 节点入度合计 19（15 个 3Param.Param0 + 4 个 `|` 2Param 操作数），被 **3 个 TFunctionDeclaration** 当 ammoType 分支键：`RangeIndexColorEvaluator #113894`、`AmmoCapacityIndexColorEvaluator #113904` 用全 9 个，`AccuracyEvaluator #113899` 只用 `Artillery` 一个。
- 三个函数经 `TFunctionCall #113878/#113879/#113881` 挂在唯一顶层资源 **`TModernWarfareUnitDescriptorResource #113877`** 的 `RangeIndexColorEvaluable / AccuracyEvaluable / AmmoCapacityIndexColorEvaluable` 字段上；宿主 **374 对象 / 13 类**闭包含全部 9 个本类。
- **不是模块**：不在任何单位 `Modules`；`data/editor/project.json` 0 命中；**T-34 #19914 闭包 295 对象中 0 个本类**。

---

## 1. 它做什么：三个 UI 评估器的 ammoType 分支键

`TConstantWideString` 只有 1 个声明属性 `Value`；它不是 TableString（STRG 下标）、不是 LocalisationHash、不是对象引用。它出现在 `TIntrinsicCall_2Param` 的 `Param1`，与 `TAlias #113931 parAmmoType` 做 `==`。全库 18 个 `==` 2Param 中，只有这 9 个的右操作数是 `TConstantWideString`；另 9 个比较的是数值常量。

RTTI 旁证（`archive/shelved/reverse_engineering/re_rtti.txt`）：

- `:15301` `TTypedEvaluableConstant<TEugString<wchar_t>>@Evaluable@Eugen`
- `:15238` `TFixedTypeConstant<TEugString<wchar_t>>@Evaluable@Eugen`
- `:15197` `TAbstractTypedEvaluableConstant@Evaluable@Eugen`；`:15203` `TConstant@Evaluable@Eugen`

re_rtti **没有 `TConstantWideString` 的同名符号**，所以“Evaluable 字符串常量叶子”是按模板 + 引用槽位推断的（见 §10）。

### 1.1 9 个值 → 9 个 `==` → 17 个分支条件

每个 WideString 只有一个直接父（自己的 `==`），所以字符串值在对象层面不共享；**共享发生在 `==` 层**：8 个 `==` 被 Range + AmmoCapacity 两个函数共用，Artillery 的 `== #113982` 被 Range + Accuracy + AmmoCapacity 三个函数共用。

| 值 | WideString | `==` 2Param | 直接父 3Param.Param0 | OR 组节点 | 被哪些函数用 |
|---|---:|---:|---|---|---|
| `ATGM` | #114027 | #113979 | #113930 | #113988（Param0） | Range, AmmoCapacity |
| `Artillery` | #114033 | #113982 | #113933, #114079, #114091 | — | Range, Accuracy, AmmoCapacity |
| `SAM` | #114074 | #114030 | #113981 | #113988（Param1） | Range, AmmoCapacity |
| `Canon` | #114086 | #114039 | #113990 | #114077（Param0） | Range, AmmoCapacity |
| `Autocannon` | #114124 | #114089 | #114041 | #114077（Param1） | Range, AmmoCapacity |
| `Grenade` | #114163 | #114141 | #114118, #114127 | — | Range, AmmoCapacity |
| `Bullet` | #114186 | #114166 | #114143, #114152 | — | Range, AmmoCapacity |
| `LAW` | #114207 | #114189 | #114168, #114178 | — | Range, AmmoCapacity |
| `Rocket` | #114221 | #114209 | #114191, #114198 | — | Range, AmmoCapacity |

- 9 个 `==` 节点入度合计 **19**：15 条来自 `TIntrinsicCall_3Param.Param0`，4 条来自 `|` 2Param 的操作数（#113988 = #113979 ｜ #114030 → `ATGM ｜ SAM`，供 AmmoCapacity 根 #113940；#114077 = #114039 ｜ #114089 → `Canon ｜ Autocannon`，供 Range #114032）。
- 直接以 `==` 为 `Param0` 的 3Param 条件节点共 **17 个**：Range 8（#113930, #113981, #114032, #114079, #114118, #114143, #114168, #114191）；AmmoCapacity 8（#113940, #113990, #114041, #114091, #114127, #114152, #114178, #114198）；Accuracy 1（#113933）。
- 三函数并集 **192 对象**；并集 69 个 3Param 里只有这 17 个条件节点的子树含 `==`，其余 52 个是 then 里的阈值档位 3Param。

### 1.2 宿主与闭包

`TModernWarfareUnitDescriptorResource` 全库唯一实例 **#113877**：32 属性、`top=true`、**0 条入边**。三个字段各挂一个 `TFunctionCall`：

```text
TModernWarfareUnitDescriptorResource #113877（32 属性，top=true，0 入边）
├─ RangeIndexColorEvaluable   #113878 → Function #113894 RangeIndexColorEvaluator   (Code #113930)
├─ AccuracyEvaluable          #113879 → Function #113899 AccuracyEvaluator          (Code #113933)
└─ AmmoCapacityIndexColorEvaluable #113881 → Function #113904 AmmoCapacityIndexColorEvaluator (Code #113940)
        └─ 三个 call 的 EffectiveParams[0] = #113892 / #113895 / #113902（TGetFromContext_String，Name=parAmmoType）
```

- 宿主闭包 **374 对象 / 13 类**：TIntrinsicCall_2Param 130、TIntrinsicCall_3Param 114、TConstantFloat 46、TConstantInteger 21、TGetFromContext_Float 17、TConstantLocalisationToken 12、TAlias 9、**TConstantWideString 9**、TFunctionCall 5、TFunctionDeclaration 5、TGetFromContext_String 3、TGetFromContext_I32 2、TModernWarfareUnitDescriptorResource 1。
- 函数闭包：**Range #113894 = 121**（2Param 40 / 3Param 40 / TConstantFloat 24 / TConstantWideString 9 / TConstantInteger 5 / TAlias 2 / FD 1）；**Accuracy #113899 = 13**（2Param 4 / 3Param 1 / TAlias 4 / TConstantInteger 2 / TConstantWideString 1 / FD 1）；**AmmoCapacity #113904 = 87**（2Param 30 / 3Param 28 / TConstantInteger 17 / TConstantWideString 9 / TAlias 2 / FD 1）。
- 宿主闭包**没有** TUniteAuSolDescriptor / TDepictionTemplate；T-34 #19914 的 295 对象闭包中本类 = 0，宿主也不可达。

### 1.3 它不做什么

- 不是单位模块，不能从 `/unit` 的“添加模块”挂接；不参与 `TActionCall.NamedParams`、`TPinnableValue.InitialValue` 或任何直接数值参数。
- 不是显示字符串：不做本地化、不查 `.dic`；9 个值只在 `==` 比较里用（`Artillery` 等词在 `n.strings` 30,362 条 TableString 中一次都没有）。
- 不改变武器真实数值（字段全是 `*Evaluable` 的 UI 色阶 / 准确率评估器；是否同时参与逻辑计算未实测，见 §10）。

---

## 2. 声明属性（全部 1 个）与 9 个实例

| 属性 | 类型 | 填充 | 一句话 |
|---|---|---:|---|
| `Value` | `WideString`（0x08，内联 UTF-16） | **9 / 9** | 唯一声明属性；存字符串字面量本身（`ATGM`），不是下标/指针。 |

`data/reports/schema_reference.json` 条目：`objects: 9`，`props: [Value WideString used=9 total=9 fill=1.0 samples ["ATGM","Artillery","SAM"]]`，meaning 只有「值」；`ndf_dictionary.json`：`o=9`，`p=[["Value","WideString",100,"","值",["ATGM","Artillery"],"curated"]]`。

直接解析：`class_id=274`，唯一 `prop_id=1581`，9 个实例每个恰 1 属性且顺序为 `[Value]`；无 `ClassNameForDebug`；无 0 属性实例；`top=false` 9/9；`n.top_objects` 中 0 个。

### 2.1 9 个实例全表

“子树含 == 的 3Param 数”= 该值所在函数的 3Param 节点中其（向下）闭包含该 `==` 的个数（Range / Accuracy / AmmoCapacity）；它是**祖先包含计数**（越靠后的分支，被越多外层 IF 节点包住）。

| #对象 | Value | `==` 2Param | 函数 | 子树含 `==` 的 3Param 数（R/A/C） | 合计 |
|---:|---|---:|---|---|---:|
| 114027 | `ATGM` | 113979 | Range + AmmoCapacity | 1 / 0 / 1 | 2 |
| 114033 | `Artillery` | 113982 | Range + Accuracy + AmmoCapacity | 4 / 1 / 4 | 9 |
| 114074 | `SAM` | 114030 | Range + AmmoCapacity | 2 / 0 / 1 | 3 |
| 114086 | `Canon` | 114039 | Range + AmmoCapacity | 3 / 0 / 2 | 5 |
| 114124 | `Autocannon` | 114089 | Range + AmmoCapacity | 3 / 0 / 3 | 6 |
| 114163 | `Grenade` | 114141 | Range + AmmoCapacity | 5 / 0 / 5 | 10 |
| 114186 | `Bullet` | 114166 | Range + AmmoCapacity | 6 / 0 / 6 | 12 |
| 114207 | `LAW` | 114189 | Range + AmmoCapacity | 7 / 0 / 7 | 14 |
| 114221 | `Rocket` | 114209 | Range + AmmoCapacity | 8 / 0 / 8 | 16 |

- 9 个值互不相同、全部 ASCII、首字母大写、无空白、无引号。**无空对象、无空串样本**（与 TConstantFloat #194 / TConstantInteger #160 / TConstantBool #106674 不同）。
- `archive/builds/pre-restore/everything_live.ndfbin` 也是 9 个/同 id/同值，逐项一致。

### 2.2 `estring` 与字符串从哪来

- `TAlias #113931` 的 `_ShortDatabaseName=parAmmoType`、`ExpectedType=estring`；它是三个函数 `Params[0]` 共用的同一个对象（Range #113894、Accuracy #113899、AmmoCapacity #113904）。
- 三个 call 的 `EffectiveParams[0]` 是三个不同对象 #113892 / #113895 / #113902（`TGetFromContext_String`，`Name` 都是 `parAmmoType`，`Variability=TRAN[29] System`）——**同名 ≠ 同对象**。
- 全库找不到这 9 个字符串的枚举定义或 TableString；`n.strings` 里查不到 `ATGM` 等任何一条，所有对象属性里等于这 9 个值的 `WideString` 只有本类 9 个 `Value`。**值域只能来自引擎在求值上下文里填的 `parAmmoType`**；具体由什么（弹药类别？武器主类？）生成未知。

---

## 3. 引用关系（全部实测）

### 3.1 直接入边：9 条，全在 `TIntrinsicCall_2Param.Param1`

| WideString | 值 | `==` 2Param | 该 `==` 的全部入边（19 条） |
|---:|---|---:|---|
| 114027 | ATGM | 113979 | `#113930.Param0`、`#113988.Param0` |
| 114033 | Artillery | 113982 | `#113933.Param0`、`#114079.Param0`、`#114091.Param0` |
| 114074 | SAM | 114030 | `#113981.Param0`、`#113988.Param1` |
| 114086 | Canon | 114039 | `#113990.Param0`、`#114077.Param0` |
| 114124 | Autocannon | 114089 | `#114041.Param0`、`#114077.Param1` |
| 114163 | Grenade | 114141 | `#114118.Param0`、`#114127.Param0` |
| 114166 | Bullet | 114166 | `#114143.Param0`、`#114152.Param0` |
| 114207 | LAW | 114189 | `#114168.Param0`、`#114178.Param0` |
| 114221 | Rocket | 114209 | `#114191.Param0`、`#114198.Param0` |

每个 `==` 的 `Param0` 都是 `TAlias #113931 parAmmoType`、`Intrinsic=38`、`_ShortDatabaseName=BinopCall_"=="`；`Param1` 就是上表 WideString。9 个 `==` 是**全库 18 个 `==` 2Param** 中仅有的 WideString 比较。

### 3.2 三条函数的 IF 链（按 Param2 连接；else 最后是空 #160）

```text
RangeIndexColorEvaluator #113894  Code #113930
  #113930  ATGM          → then=ATGM 阈值子链 ; else #113981
  #113981  SAM           → ...               ; else #114032
  #114032  Canon|Autocannon (Param0=#114077) → ... ; else #114079
  #114079  Artillery     → ...               ; else #114118
  #114118  Grenade       → ...               ; else #114143
  #114143  Bullet        → ...               ; else #114168
  #114168  LAW           → ...               ; else #114191
  #114191  Rocket        → ...               ; else 空 TConstantInteger #160

AmmoCapacityIndexColorEvaluator #113904  Code #113940
  #113940  ATGM|SAM (Param0=#113988) → ... ; else #113990
  #113990  Canon       → ... ; else #114041
  #114041  Autocannon  → ... ; else #114091
  #114091  Artillery   → ... ; else #114127
  #114127  Grenade     → ... ; else #114152
  #114152  Bullet      → ... ; else #114178
  #114178  LAW         → ... ; else #114198
  #114198  Rocket      → ... ; else 空 TConstantInteger #160

AccuracyEvaluator #113899  Code #113933
  IF (parAmmoType == 'Artillery') { parRange / (parDispersionAngle * 100000) }
  ELSE { parHitProbability * 20 }
```

**Range（parRange，返回色阶 0..4；0 档为 `parRange >= <none> 且 < 首阈值`，`<none>` 推测 0）**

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

**AmmoCapacity（parCapacity）**

| parAmmoType | 0 档 | 1 档 | 2 档 | 3 档 | 4 档 |
|---|---|---|---|---|---|
| ATGM 或 SAM | <2 | 2–4 | 4–6 | 6–8 | ≥8 |
| Canon | <10 | 10–20 | 20–30 | 30–40 | ≥40 |
| Autocannon | <500 | 500–1000 | 1000–2000 | 2000–3000 | ≥3000 |
| Artillery | <10 | 10–20 | 20–30 | 30–40 | ≥40 |
| Grenade | <3 | 3–4 | 4–5 | 5–6 | ≥6 |
| Bullet | <500 | 500–1000 | 1000–1500 | 1500–2000 | ≥2000 |
| LAW | <3 | 3–4 | 4–5 | 5–6 | ≥6 |
| Rocket | <3 | 3–4 | 4–5 | 5–6 | ≥6 |
| 其它 | `<none>` | | | | |

（阈值表的来源：`TIntrinsicCall_2Param.md` 附录 B 的公式重放，本档用原始对象复核了每个条件节点的值归属；Canon 与 Artillery 在 AmmoCapacity 共用阈值节点 #114040，Grenade/LAW/Rocket 共用 #114151——阈值常量也一样共享。）

### 3.3 与 T-34 / 其他对象的关系

- T-34 #19914 的 295 对象 BFS 闭包：**TConstantWideString 0**、不含宿主 #113877、不含三个函数。T-34 的模块链不经过本类。
- 本类不在任何 `Modules`、`TActionCall`、`TPinnableValue`、`TDepictionTemplate` 里；只在 #113877 的 3 个 `*Evaluable` 子图里。
- 不是 `TEugBWideString`（2,658 个动态宽字符串值，另一套类）、不是单位 `AliasName`（WideString 显示别名）。

---

## 4. 典型样本

1. **#114033 `Artillery` — 最高耦合**。`==` #113982 直接作 3 个 3Param 的 Param0：Range #114079、Accuracy #113933、AmmoCapacity #114091。改它一个 `Value` 会同时改三个函数的 Artillery 分支。其 `==` 被 3 个函数用（其余 8 个各被 2 个）。
2. **#114027 `ATGM` — Range 根 + Ammo 根**。Range 根 #113930 的 Param0 是 #113979；同时 #113979 经 `|` #113988 进 Ammo 根 #113940（`ATGM ｜ SAM`）。Range 阈值 6500/7000/7500/8000；AmmoCapacity 阈值 2/4/6/8。
3. **#114086 `Canon` — 两函数结构不同**。Range 里与 Autocannon 经 `|` #114077 合并成 #114032（阈值 4000/4500/5000/5500 共用）；AmmoCapacity 里单独一支 #113990（10/20/30/40）。同样地 #114124 `Autocannon` 在 AmmoCapacity 单独 #114041（500/1000/2000/3000）。
4. **#114221 `Rocket` — IF 链最深**。Range #114191、AmmoCapacity #114198 都是最后一个分支（else 为空 #160）；子树含它的 3Param 数最多（16）。阈值：Range 1000/2000/3000/4000；AmmoCapacity 3/4/5/6。
5. **#114074 `SAM` — 合并方向相反**。Range 单独 #113981（7000/8000/9000/10000）；AmmoCapacity 与 ATGM 合并（2/4/6/8，经 #113988）。

---

## 5. 兄弟常量类对照

| 类 | 实例 | 唯一 Value 类型 | 入边 | 空对象 | 备注 |
|---|---:|---|---:|---|---|
| TConstantWideString | 9 | WideString (0x08) | 9（全部 2Param.Param1） | 无 | 本类；Evaluable 分支键 |
| TConstantLocalisationToken | 12 | LocalisationHash (0x1D) | 30（3Param.Param1/2） | 无 | .dic 文本键；不做字符串比较 |
| TConstantFloat | 115 | Float32 | 556 | 有 #194 | 阈值/数值字面量；0 属性空对象可作 0 |
| TConstantInteger | 72 | Int32 | 283 | 有 #160 | 阈值/数值字面量；0 属性空对象可作 0 |
| TConstantBool | 2 | Bool | 379 | 有 #106674 | — |

五个类都只声明 1 个 `Value`；**只有 TConstantWideString 存内联字符串**（可用于 `==` 比较），TConstantLocalisationToken 存的是 .dic 键、不是文本。

---

## 6. 怎么用 / 怎么改

1. **定位**：`TModernWarfareUnitDescriptorResource #113877` → 三个字段 → TFunctionCall → TFunctionDeclaration.Code → IF 链条件 3Param.Param0 → `==` 2Param.Param1 → WideString。例：`#113930.Param0=#113979 → Param1=#114027 ATGM`。数据里没有单位模块/项目对象指向它，`/unit` 模板库无本类，`core/assemble_model.py` 无表达式 op。
2. **看/改入口**：通用表编辑器把本类列在 **others 313 类**里（`TableStore.tables()`：`{'id':'TConstantWideString','count':9,'title':'宽字符串常量'}`）。`Value` 的 JSON 形态是 `{"$widestr":"ATGM"}`（`table_store.value_json`），编辑框写 `json:{"$widestr":"ATGM"}`（`parse_text` 没有 `$widestr` 专用前缀；`edit_text` 回显 `json:{...}`）。`TYPE_CHECKS['WideString']` 要求 dict 含 `$widestr`。**不要用 `str:`**（那是 TableString）。NDF 文本写法才是 `Value "ATGM"`（数据值本身不带引号）。
3. **只改某 ammo 类型在某函数的判定**：克隆该分支条件的整条条件子树（`==` 2Param；`Canon`/`Autocannon` 还要带 `|` #114077，`ATGM`/`SAM` 要带 `|` #113988）→ 把该 3Param.Param0 指向克隆条件 → 克隆 WideString 并让克隆 `==.Param1` 指向它 → 改克隆 `Value`。**只克隆 WideString 不够**：共享的 `==` 仍指旧对象。
4. **直接改共享 `==`（不克隆）会波及该 ammo 类型的所有函数**：`Artillery` 3 个函数，其余 8 个值 2 个函数。不同 ammo 类型是不同对象，彼此不牵连（除非改成重复字符串）。
5. **改阈值/档位不要动本类**：分支 then 里的阈值是 TConstantFloat（Range）或 TConstantInteger（AmmoCapacity）；同样先判共享再克隆。例：Range ATGM 6500/7000/7500/8000；AmmoCapacity Canon 10/20/30/40。
6. **改分支键语义**：Value 必须与引擎给的 `parAmmoType` 全字一致。改成不存在的字符串 → 该 ammo 掉 else（Range/AmmoCapacity → `<none>`/空 #160；Accuracy → `parHitProbability*20`）。新增分支 = 新 WideString + 新 `==` + 新 3Param 插进 IF 链 + 克隆 then 子树；但 parAmmoType 的来源/域未知，不能保证引擎会发出新字符串（§10）。
7. **不要**给对象加 `ExpectedType` / `_ShortDatabaseName`（未声明属性），不要删 `Value` / 造空对象（原版无样本）；这些行为未测。

---

## 7. 坑（TL;DR）

1. **裸字符串**：Value 存 `ATGM` 五个字符，不带引号；NDF 文本的 `"..."` 是渲染，不是值的一部分。别抄成 `'ATGM'`。
2. **不是模块**：不在 Modules、不在 project.json、不在 T-34；只能通用表编辑器或原始 NDF 编辑。
3. **0 出边、0 top、无空值**：9/9 只有 Value 1 个属性；别按 #160/#194 的空常量套路造空对象/补默认值。
4. **直入度 1 ≠ 不共享**：唯一父 `==` 被 2–3 个函数/多个分支用；改 `Artillery` 的 Value 同时改三个函数。
5. **Canon/Autocannon 在 Range 合并，在 AmmoCapacity 分开**；**ATGM/SAM 在 AmmoCapacity 合并，在 Range 分开**。阈值不能跨函数套用。
6. **Accuracy 只认 Artillery**：`IF(parAmmoType == 'Artillery'){parRange/(parDispersionAngle*100000)}ELSE{parHitProbability*20}`；其余 8 个字符串与它无关，但改 Artillery 的 Value 会连它一起变。
7. **首匹配**：Range 顺序 ATGM→SAM→Canon/Autocannon→Artillery→Grenade→Bullet→LAW→Rocket→else；AmmoCapacity 顺序 ATGM/SAM→Canon→Autocannon→Artillery→Grenade→Bullet→LAW→Rocket→else。重复字符串会让后一支不可达（如 Artillery 改 ATGM）。
8. **else 的 `<none>` 是空 TConstantInteger #160（0 属性，推测 = 0，未实测）**，不是字符串；未知 ammo 时 Range/AmmoCapacity 得它，Accuracy 得 `parHitProbability*20`。
9. **不是 TEugBWideString / AliasName / LocalisationToken**：只是 Evaluable 的字符串常量；RTTI 无同名，模板是 `TTypedEvaluableConstant<wstring>` / `TFixedTypeConstant<wstring>`。
10. **parAmmoType 来自引擎**：三个 TGetFromContext_String（#113892/#113895/#113902）只是读它；9 个词在 n.strings 中一次都不出现，NDF 无枚举。
11. **18 个 `==` 中只有这 9 个比 WideString**；另 9 个比 maxBattalion*、parSealth、parPourcentageTirDirectEnMouvement 与数值常量。
12. **大小写/空白/全等、空值、重复值都没样本、都没测**（cws_t02/t03/t07/t08）。
13. **它只挂在 UI 评估器字段上**（`*IndexColorEvaluable` / `AccuracyEvaluable`）；不保证影响真实武器数值（未测）。

---

## 8. 证据与来源（摘要）

**关键数字（全部由 `data/ndf/everything.ndfbin` 只读解析复算，2026-12-21）**

- `class_id=274`，9 个实例 id 见 §2.1；每个恰 1 属性 `[Value]`，`prop_id=1581`，类型 0x08 WideString；fill 1.0；无空对象；top 0；无 debug 名。
- 9 个值互异；`schema_reference` objects=9 / used=9 / total=9；`ndf_dictionary` o=9。
- 全量引用图（所有对象全部属性，递归 List/Map/MapList）：入边 9 条（全是 `TIntrinsicCall_2Param.Param1`）、出边 0 条；父节点集合与 9 值映射见 §3.1。
- 9 个 `==`：`BinopCall_"=="`、Intrinsic 38、Param0=TAlias #113931（parAmmoType、estring）。9 个 `==` 共 19 条入边（15 3Param.Param0 + 4 `|` 操作数：2 个 `|` 节点）。
- 17 个含 `==` 的条件 3Param（Range 8 + AmmoCapacity 8 + Accuracy 1）；三函数并集 192 / 69 3Param；闭包 121 / 13 / 87。宿主 #113877：唯一实例、32 属性、top、0 入边、374 对象 / 13 类。
- T-34 #19914：295 对象、本类 0、宿主不可达。
- `archive/builds/pre-restore/everything_live.ndfbin`：同 9 id 同值。
- n.strings 30,362 条中无这 9 个词；全部属性的同值 WideString 只有本类 9 个 Value。

**主要来源**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json`（本类 + 宿主）；`data/reports/ndf_dictionary.json`；`data/ndf/everything.ndfbin`（只读）；`archive/builds/pre-restore/everything_live.ndfbin`（对照）。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（WideString=0x08、ObjectReference、稀疏实例）；`docs/UNIT_SCHEMA.md:411`（TConstantWideString | 9 | 1 | Value）；`docs/modules/03-visual.md` / `00-overview.md`（grep 0 命中，旧浅层无本类）。
- 深档交叉：`TIntrinsicCall_2Param.md:129,134,142,329,343,365–393`（9 值 / 9 个 `==` 跨 2–3 函数 / Range+AmmoCapacity 分档表 / WideString 不带引号）；`TIntrinsicCall_3Param.md:229,262–264`；`TAlias.md:115,276,339`；`TFunctionDeclaration.md:111,136–137,255` 及公式段；`TFunctionCall.md:149,201–203,241,324–337`；`TGetFromContext_Float.md:82,263,345`；`TConstantFloat.md:253,258,308`；`TConstantInteger.md:277,333`；`TConstantLocalisationToken.md:264,267,298`；`TEugBWideString.md:259–266,300`。
- RTTI：`archive/shelved/reverse_engineering/re_rtti.txt:15197,15203,15226–15240,15301`（`TTypedEvaluableConstant<wstring>`、`TFixedTypeConstant<wstring>`、`TConstant@Evaluable`）。
- 工具/编辑面：`core/table_store.py:139–140,453–454,567–590`；`core/unit_model.py:190–191,347`；`data/editor/project.json`（0）；`core/assemble_model.py`（无表达式 op）；`data/modules/deep_state.json`（researching, count 9, group other）。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md`（通读，粒子/开火特效覆盖，无本类/Evaluable）；`archive/research/rd_mod-src/development/docs/*.md` 全 grep（Evaluable / TFunctionDeclaration / parAmmoType / estring = 0）。
- `web_search`：`"TConstantWideString" Wargame Red Dragon`；`Wargame Red Dragon parAmmoType OR RangeIndexColorEvaluable`；`Wargame Red Dragon Evaluable TFunctionDeclaration modding`；`Eugen NDF TConstantWideString estring` —— 无字段级相关结果（只返回一般 WGRD modding 工具/弹药表）。

---

## 9. 实验规格（全部 `not_run`，交 lead 统一测试通道）

| id | 规格（测试副本，不改原版） | 期望 |
|---|---|---|
| `cws_t01_baseline_dispatch` | 不改 NDF：9 种 ammo 的单位卡读数对照 Range/AmmoCapacity 阈值表（§3.2），并看 Accuracy 是否只在 Artillery 走 `parRange/(parDispersionAngle*100000)`。 | 与 §3.2 一致 → 9 个字符串值确为分支键，`<none>` 为 0 档。 |
| `cws_t02_case_sensitive_exact` | 克隆 #113982→eq′、#114033→w′，w′.Value=`artillery`；只把 Range 的 #114079.Param0 改指 eq′（Accuracy #113933、Ammo #114091 仍指 #113982）。喂 parAmmoType=Artillery、parRange=31000。 | 若 Range 落 else（0）而 Accuracy/Ammo 不变 → 大小写敏感、克隆隔离可行；若仍 1 → 归一化。 |
| `cws_t03_trailing_char_exact` | 同 t02 克隆，但 Value 改成 `Artillery ` 或 `ArtilleryX`，只改 Range Artillery 分支。测 parRange=29999 / 31000 / 120000。 | 若全落 else → 全字精确、不 trim；否则有截断/前缀匹配。 |
| `cws_t04_else_fallback_unknown_ammo` | 把 Range 的 #114079.Param0 换成新克隆 `==`（Param0=#113931，Param1=新克隆 WideString，Value=`UnknownAmmoX`）。给 parAmmoType=Artillery、parRange 各临界值。 | Range 全落 else（空 #160，若为 0 → 0 档）；Accuracy 仍走 Artillery 公式（条件未改）；不报错。 |
| `cws_t05_shared_artillery_three_functions` | 直接改共享 #114033.Value：Artillery→`ArtilleryX`（不克隆、不重指）。给 Artillery 弹药：Range parRange=31000、AmmoCapacity parCapacity=12、Accuracy 同组参数。另看非 Artillery 对照。 | 三项同时变：Range→else 0、AmmoCapacity→else 0、Accuracy→`parHitProbability*20`；其它 ammo 不变 → 证实 3 函数共享。 |
| `cws_t06_cloned_branch_isolation` | 只克隆 Range Artillery 条件：克隆 #113982→eq′、#114033→w′，w′.Value=`ArtilleryX`；#114079.Param0 改指 eq′，Accuracy/Ammo 不动。 | 只有 Range 的 Artillery 变 else；Accuracy 与 AmmoCapacity 仍原样 → 克隆条件节点可隔离一支（只克隆 WideString 不够）。 |
| `cws_t07_duplicate_string_shadowing` | 直接把 #114033.Value 改成 `ATGM`（重复）。给 Artillery 弹药 parRange=31000、parCapacity=12；看 ATGM 弹药是否也拿到 Artillery 的 Accuracy 公式。 | 预期首匹配：Artillery 走 ATGM 阈值（Range 4 档、Ammo 4 档）；后一个 Artillery 分支不可达；Accuracy 的条件变成 ATGM → 重复字符串合法。若报错 → 引擎禁止重复。 |
| `cws_t08_missing_or_empty_value` | 低优先（可能崩）：克隆 #114027→w′，只把（克隆的）`==` 的 Param1 指向 w′；A 删 w′.Value（0 属性）；B Value 写空串；C 写 `ATGM `。喂 ATGM 弹药。 | 原版无空/空串样本；观察落 else、当空串比较、报错或崩溃 → 决定能否新建空值。 |
| `cws_t09_parAmmoType_domain_probe` | 对 9 个值各一次独立测试：只把该 WideString.Value 改成 `__ZZZ__`（条件不动），找一类本应匹配的弹药看 Range/AmmoCapacity 是否一起掉 0 档。 | 各类都掉 else → 9 个字符串就是引擎实际发出的 ammoType 全集；某类不变 → 值域/来源与静态假设不符。 |

---

## 10. 未决问题

1. **parAmmoType 值从哪来**：三个 `TGetFromContext_String` 只写 Name=parAmmoType（Variability=System）；NDF 内无这 9 个词的枚举/TableString/其它字段。引擎按弹药/武器的什么属性（TAmmunition.ProjectileType？TypeArme？）生成这些字符串、9 个是否封闭全集，未知。
2. **`==` 对 estring 的语义**：大小写敏感？全字精确（是否 trim）？按 interned 指针还是内容？只有正常大小写样本，未测（cws_t02/t03）。
3. **`estring` 是什么**：仅 parAmmoType 一个形参是 estring；NDF/RTTI 无该类型定义。是“枚举字符串（封闭域）”还是 Evaluable 的字符串标签，未知；运行时是否强制 ExpectedType 未测。
4. **9 个字符串是否是完整枚举/域**：三个函数都有 else 分支；其它值走 else 还是报错/日志，未知（cws_t04）。
5. **重复字符串是否允许**：理论上照常比较（首匹配），无重复样本，未测（cws_t07）。
6. **Value 缺失 / 空串 / 0 属性对象**：原版无空样本（与 TConstantFloat #194 不同）；删除或清空的行为未知（cws_t08）。
7. **Accuracy 为什么只特判 Artillery**：是历史公式还是刻意只给炮兵算精度，未知；其余 8 个值不进此函数。
8. **三个 `*Evaluable` 在哪些界面/模式被读**：宿主叫 TModernWarfareUnitDescriptorResource、唯一顶层、0 入边，应被引擎/UI 按资源直接读取；NDF 里没有 consumer 引用，未实测。
9. **按弹种还是按武器主类型**：多武器单位（坦克炮+机枪+ATGM）用哪个 parAmmoType 来算 Range/AmmoCapacity 色阶，未知。
10. **RTTI 对应关系**：`TTypedEvaluableConstant<wstring>` 与 `TFixedTypeConstant<wstring>` 哪个对应运行时的 TConstantWideString（re_rtti 无同名符号），继承/求值路径未反编译。
11. **是否还有别的 .ndfbin 实例**：只扫描了 everything.ndfbin 与 pre-restore 存档 build；全 VFS 12,093 个 .ndfbin 未逐一扫描。
12. **引擎是否还有硬编码的同义字符串**（如 `Missile`、`ATG Missile` 等）能命中这些分支；静态看不到。
13. **是否影响实际数值**（不只是面板色阶）：字段名像 UI，但 AccuracyEvaluator 的公式用真实 parRange/parDispersionAngle/parHitProbability；是否也用于真实命中率计算未测。

---

## 附录 A · 9 个 `==` 节点的 19 条入边

| `==` 节点 | 对应值 | 入边 |
|---:|---|---|
| 113979 | ATGM | `#113930.Param0`（Range）、`#113988.Param0`（OR 节点） |
| 113982 | Artillery | `#113933.Param0`（Accuracy）、`#114079.Param0`（Range）、`#114091.Param0`（AmmoCapacity） |
| 114030 | SAM | `#113981.Param0`（Range）、`#113988.Param1`（OR 节点） |
| 114039 | Canon | `#113990.Param0`（AmmoCapacity）、`#114077.Param0`（OR 节点） |
| 114089 | Autocannon | `#114041.Param0`（AmmoCapacity）、`#114077.Param1`（OR 节点） |
| 114141 | Grenade | `#114118.Param0`（Range）、`#114127.Param0`（AmmoCapacity） |
| 114166 | Bullet | `#114143.Param0`（Range）、`#114152.Param0`（AmmoCapacity） |
| 114189 | LAW | `#114168.Param0`（Range）、`#114178.Param0`（AmmoCapacity） |
| 114209 | Rocket | `#114191.Param0`（Range）、`#114198.Param0`（AmmoCapacity） |

## 附录 B · 最小复算

```python
import sys, collections
sys.path.insert(0, "core")
import ndf, ndf_explore as E
m = E.Model(); n = m.n; pname = m.pname
cid = n.classes.index("TConstantWideString")
objs = [o for o in n.objects if o.class_id == cid]
assert len(objs) == 9
assert sorted(o.id for o in objs) == [114027, 114033, 114074, 114086, 114124,
                                      114163, 114186, 114207, 114221]
for o in objs:
    assert len(o.props) == 1
    pid, v = o.props[0]
    assert pname[pid] == "Value" and v.type == ndf.T_WIDESTRING and v.value
print({o.id: o.props[0][1].value for o in objs})
# 9 条入边：TIntrinsicCall_2Param.Param1（9 个 == 父节点）
# 每个 == 的 Param0 都是 TAlias #113931 parAmmoType；Intrinsic == 38
# 8 个 == 被 Range #113894 + AmmoCapacity #113904 共用；#113982 另被 Accuracy #113899 用
# 宿主 #113877：32 属性、top、0 入边；闭包 374 / 13 类
```

> 全部 tests 为 `not_run`；本次未启动游戏、未改任何 NDF / 其它文件。
