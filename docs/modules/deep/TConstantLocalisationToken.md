# TConstantLocalisationToken · 常量本地化哈希（本地化令牌常量）（深度档案）

> 状态：`needs_test`（静态数据 + 文档/RTTI/.dic 研究完成，未进游戏） · 置信度：**确定（结构 / 计数 / 文案）**；运行时消费路径为高可信推断 · 作者：`deep-constloc` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + 仓库/社区文档 + 本机 11 语言 `.dic`。
> **没有启动游戏；tests 全部是待执行规格（not_run）。**
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`。

---

## 0. 一句话

`TConstantLocalisationToken` 是 Evaluable 表达式树里的**本地化文本常量叶子**：唯一属性 `Value` 是 64 位 `LocalisationHash`，经 `.dic` 解出文案；自身 0 条出引用。

- **12 个实例**（class_id 273 / prop_id 1578），唯一声明属性 `Value`（`LocalisationHash`），**12/12 有值、0 个空对象**，全部 `top=false`。
- **30 条对象入边全部来自 `TIntrinsicCall_3Param`**：`Param1` 25 条 + `Param2` 5 条，涉及 **25 个不同 3Param 节点 / 12 个 token**；`12/12` 有入边，0 个无引用。
- 25 个节点只组成 **5 条线性 ifte 链**，根是 `TModernWarfareUnitDescriptorResource #113877` 的 5 个直连字段：`SizeTokenEvaluable`(4 节点)、`ECMTokenEvaluable`(5)、`StabilizerTokenEvaluable`(5)、`OpticsTokenEvaluable`(6)、`SealthTokenEvaluable`(5)。
- **12 个 hash 都不同、us 文案只有 11 种**：两个 `Medium` 分别是 `NORMAL`（#113949，rating 用，进颜色 map）和 `SIZE_N`（#113994，只 Size 用，不在 map）。按 moddingSuite 的 6-bit 打包法可把 12 个 hash 全部反解成 key（`SIZE_VB / BAD / NONE / … / EXCE`）。
- **不是模块**：不在任何单位 `Modules` 表；`data/editor/project.json` 0 个本类/3Param/#113877，`core/assemble_model.py` 无表达式 op；**T-34-85M 闭包 295 对象里 0 个本类**。
- 这批 hash 还以**裸 LocalisationHash** 出现在 #113877 的两张颜色 map（7+5 条 key，覆盖 7 个 rating hash）、`TTypeUnitModuleDescriptor.CIWS`（32 件，6 个 rating hash）与 `Training`（6 件，仅 NONE）；那些不是本类对象引用。

---

## 1. 它做什么：5 个 UI 评级 ifte 的文本叶子

`TConstantLocalisationToken` 在类表里只有 1 个声明属性 `Value`（`LocalisationHash`，NDF 类型 0x1D，u64），没有 `_ShortDatabaseName`、`ExpectedType`、名字或任何指针。它和 `TConstantFloat` / `TConstantInteger` / `TConstantBool` / `TConstantWideString` 一样是最小常量叶子；不同点是它装的是 **`.dic` 文本的键**，不是数值，也不是内联文本或对象引用。

RTTI 旁证（`archive/shelved/reverse_engineering/re_rtti.txt`）：

- `:15181` `TTypedIfThenElse<VTLocalisationToken@Eugen@@>@Evaluable@Eugen`
- `:15240` `TFixedTypeConstant<VTLocalisationToken@Eugen@@>@Evaluable@Eugen`
- `:15310` `TTypedEvaluableConstant<VTLocalisationToken@Eugen@@>@Evaluable@Eugen`
- `:14360–14361` `TTypedEvaluableMapFromConstants<TLocalisationToken>` / `TTypedEvaluableMap<TLocalisationToken>`

re_rtti **没有 `TConstantLocalisationToken` 的同名符号**；所以“它继承 Evaluable / 是类型化常量叶子”是按类型化模板 + 所在槽位推断的，不是 RTTI 直接证明（见 §10）。

### 1.1 宿主：唯一顶层资源 #113877

`TModernWarfareUnitDescriptorResource` 在全库只有 **1 个实例 #113877**：32 个属性、**TOPO 顶层（top=true）、0 条对象入边**（不是靠别人引用到达的）。它的对象图闭包有 **374 个对象 / 13 类**，包含全部 12 个 token：

```text
TModernWarfareUnitDescriptorResource #113877（32 属性，top=true，0 入边）
├─ SizeTokenEvaluable #113882 ─→ ifte 链 4 节点 ─→ 5 个 token 槽（Very big/Big/Medium/Small/Very small）
├─ ECMTokenEvaluable #113883 ─→ ifte 链 5 节点 ─→ 5 个 token（Bad/Medium/Good/Very good/Exceptional）
├─ StabilizerTokenEvaluable #113886 ─→ 5 节点 ─→ 6 个 token（None/Bad/Medium/Good/Very good/Exceptional）
├─ OpticsTokenEvaluable #113887 ─→ 6 节点 ─→ 7 个 token（None/Bad/Poor/Medium/Good/Very good/Exceptional）
├─ SealthTokenEvaluable #113888 ─→ 5 节点 ─→ 5 个 token（None/Bad/Good/Very good/Exceptional）
├─ MapStabilizerAndOpticsTokenToIndexColor（7 条 key） / MapSealthTokenToIndexColor（5 条 key）
└─ 另外 4 个 *IndexColorEvaluable（0..4 整数链）、5 个 TFunctionCall、4 个 float factor、12 个标签 hash 等
```

- 这 5 个字段是 **直连 `TIntrinsicCall_3Param`**（不是 `TFunctionCall`）；#113877 的另外 4 个整数色阶字段也是直连 3Param，5 个 TFunctionCall 里只有 4 个函数体有 3Param（UI 合计 114 个 3Param）。
- 25 个和 token 有关的 3Param 节点 = 上表 4+5+5+6+5；**每个节点的 Param1 都是 token**，其中 5 个节点的 Param2 也是 token。
- 5 个字段的 `getter`（上下文来源）分别为 `parSize #113942`、`parECM #113946`、`parStabilizer #114006` + `parPourcentageTirDirectEnMouvement #113958`、`parOptics #114009`（Name 字段写 `parStabilizer`，见 §7）、`parSealth #113965`。
- 这个 374 对象闭包里**没有 `TUniteAuSolDescriptor` / `TDepictionTemplate`**；`TConstantLocalisationToken` 也同样不在 T-34 的 295 对象闭包内。

### 1.2 文案如何从 hash 变成字

`Value`（u64）是 `pc/localisation/<lang>/localisation/interface_ingame.dic` 里 TRAD 表的键；该词典由 `TLocalisationDicoResource #115143`（DicoToken 20808250831，FileName `GameData:/Localisation/INTERFACE_INGAME.csv`）登记。本机 11 个受支持语言（us/fr/ger/ita/spa/pol/ru/ukr/jpn/kor/tc）全部 12/12 命中。实际文字按语言不同（us `Very good` / tc `極佳`），**同一 hash 在所有语言里是一个键**。

另外，原始 12 个 hash 可按 `moddingSuite.Util.Utils.CreateLocalisationHash` 的 **6-bit 打包**反解成年内标识（本档称 “key”，不是 NDF 存储的字段）：

```text
0-9 → 1..10   A-Z → 11..36   _ → 37   a-z → 38..63   （每字符 6 bit，左到右，最多 8 字符）
49870 → BAD      6395407 → NONE     4560462 → GOOD     541431374 → VGOOD     4072271 → EXCE
26196669142 → NORMAL                 31466781016 → SIZE_N      31466781004 → SIZE_B …
```

这解释了两个 `Medium` 为什么并存：它们的 key / hash 不同，不是重复对象，也不是同一文本的偶然复制。详见 §2.1。

### 1.3 它不做什么

- 不是单位模块，不能从 `/unit` 的“添加模块”挂接；不参与 `TActionCall.NamedParams`、`TPinnableValue.InitialValue` 或任何 `TIntrinsicCall_2Param` 的直接参数。
- 不作为字符串参与比较/拼接；`TConstantWideString` 才是内联 WideString。
- 自身无出引用；不控制数值，只作为 ifte 选中的评级文本标签（预期仅显示，未实测）。

---

## 2. 声明属性（全部 1 个）

| 属性 | 类型 | 填充 | 一句话 |
|---|---|---|---:|
| `Value` | `LocalisationHash`（0x1D，u64） | **12 / 12** | 唯一声明属性；存 `.dic` 文本键，不是文本本身。 |

`schema_reference.json` 的该条目：`objects: 12`，`props: [Value LocalisationHash used=12 total=12 fill=1.0 samples ["Very big","Bad","None"]]`；`data/reports/ndf_dictionary.json` 只有通用释义「值」。直接解析：`class_id=273`，唯一 `prop_id=1578`，12 个实例每个恰 1 属性；无 `ClassNameForDebug`，无 0 属性实例，全部 `top=false`。

### 2.1 12 个实例全表

字段列缩写：`Si=SizeTokenEvaluable`、`Ec=ECMTokenEvaluable`、`St=StabilizerTokenEvaluable`、`Op=OpticsTokenEvaluable`、`Se=SealthTokenEvaluable`。`入边` 的括号内是 `Param1/Param2` 边数。按 SIZE 5 个 + rating 7 个排列。

| #对象 | Value（u64） | 6-bit key（反解） | us 文案 | tc 文案 | 入边（总；P1/P2） | 字段 |
|---:|---:|---|---|---|---:|---|
| 113906 | 2013873985548 | `SIZE_VB` | Very big | 極大 | 1；1/0 | Si |
| 113944 | 31466781004 | `SIZE_B` | Big | 大 | 1；1/0 | Si |
| 113994 | 31466781016 | `SIZE_N` | Medium | 適中 | 1；1/0 | Si |
| 114045 | 31466781021 | `SIZE_S` | Small | 小 | 1；1/0 | Si |
| 114046 | 2013873985565 | `SIZE_VS` | Very small | 極小 | 1；0/1 | Si |
| 113917 | 6395407 | `NONE` | None | 無 | 3；3/0 | St, Op, Se |
| 113909 | 49870 | `BAD` | Bad | 不佳 | 4；4/0 | Ec, St, Op, Se |
| 114012 | 6919772 | `POOR` | Poor | 差勁 | 1；1/0 | Op |
| 113949 | 26196669142 | `NORMAL` | Medium | 適中 | 3；3/0 | Ec, St, Op |
| 113998 | 4560462 | `GOOD` | Good | 優秀 | 4；4/0 | Ec, St, Op, Se |
| 114049 | 541431374 | `VGOOD` | Very good | 極佳 | 4；4/0 | Ec, St, Op, Se |
| 114097 | 4072271 | `EXCE` | Exceptional | 非凡 | 6；2/4 | Ec, St, Op, Se |

- **12 个 u64 互不相同**：min `49870`（#113909）～ max `2013873985565`（#114046），16–41 bit，全部 < 2^48；LE 字节的完整表见 §8 与 JSON `distribution.tokens`。
- **us 文案只有 11 个不同值**：`Very big, Big, Medium, Small, Very small, None, Bad, Poor, Medium, Good, Very good, Exceptional`。两个 Medium 的 hash 分别 #113949 `NORMAL` 与 #113994 `SIZE_N`。**dev 词典里两者都是 `Normal`**；11 个正式语言两者文案都相同（us 为 Medium，tc 为 適中）。`NORMAL` 是 rating 的 key（注释上就是“正常”，正式翻译成 Medium）；`SIZE_N` 才是 size 的“中等”。
- 全部 12 个 hash 都是 3–7 字符（≤8）大写/下划线 key 的 6-bit 打包（例：`BAD` = 49870；`NORMAL` = 26196669142；`SIZE_N` = 31466781016；`EXCE` = 4072271）。反解函数出自 `archive/shelved/projects/_ref/moddingSuite-master/moddingSuite/Util/Utils.cs:112–138`，本档对 12/12 做过 encode→decode 往返验证。
- 没有空 token：12/12 有 `Value`，没有 `Value=0` 的样本。这与另有 0 属性空对象的 `TConstantFloat`（#194）、`TConstantInteger`（#160）、`TConstantBool`（#106674）不同。

### 2.2 `.dic` 在哪里、有哪些语言

- **所有 12 条都在 `pc/localisation/<lang>/localisation/interface_ingame.dic`**（US 该文件 909 个 TRAD 条目）；它由 `TLocalisationDicoResource #115143` 的 `GameData:/Localisation/INTERFACE_INGAME.csv` 登记。**不是** `unites.dic`。
- **11 个受支持语言**：us / fr / ger / ita / spa / pol / ru / ukr / jpn / kor / tc；每语言 325 个 `.dic`，每个 11,992 个唯一键。这 11 个语言全部 12/12 命中。
- `dev` 目录 325 个 `.dic` 也 12/12 命中（两条 Medium 都是 `Normal`；不在 SupportedLanguages 列表）；`deprecated` 目录每语言只有 1 个键，0/12 命中。
- `chi`、`da`、`fin`、`nor`、`swe`、`hol`、`anz`、`can`、`rfa`、`isr` 在本机**没有** `.dic` 目录（`schema_audit.LANGS` 的 21 项名单不可当作实际语言目录）。旧 `UNIT_AUTHORING_GUIDE.md:397` 写“12 种语言”，按 `TLocalisationDicoResource` 深档与本机 VFS 应为 **11 个受支持语言 + dev + deprecated**。
- 改文案：`.dic` 是 `TRAD` 表（`TRAD` magic、u32 条数、每条 `{u64 hash, u32 offset, u32 length}`，文本 UTF-16LE）。修改已有 hash 的文本会影响**所有**消费者（见 §3.3）；要只影响某个评级，就要新建独立 hash/条目。

---

## 3. 引用关系（全部实测）

### 3.1 直接对象引用：30 条，全在 3Param 的 Param1/Param2

| 来源属性 | 边数 | 不同父节点 | 不同 token | 说明 |
|---|---:|---:|---:|---|
| `TIntrinsicCall_3Param.Param1` | **25** | 25 | 11 | 每条边对应一个 then 分支；25 个节点的 Param1 全是 token |
| `TIntrinsicCall_3Param.Param2` | **5** | 5 | 2 | #114046 ×1（#113995.P2）；#114097 ×4（#114050/#114056/#114061/#114102.P2） |
| **合计** | **30** | **25** | **12** | 0 个其它类；全部非 top；0 条出边 |

- **按 token 总入边**：#114097 **6**（4 个不同节点：ECM #114050 的 P1+P2、Stabilizer #114056.P2、Optics #114102.P2、Sealth #114061 的 P1+P2）；#113909、#113998、#114049 各 **4**；#113917、#113949 各 **3**；#113906、#113944、#113994、#114045、#114046、#114012 各 **1**。
- **按 Param1 / Param2 分**：Param1 的 25 条 = #113906 1、#113909 4、#113917 3、#113944 1、#113949 3、#113994 1、#113998 4、#114012 1、#114045 1、#114049 4、#114097 2；Param2 的 5 条 = #114097 4 + #114046 1。
- **5 个节点两个分支都是 token**：#113995（#114045 → #114046）、#114050（#114097 → #114097）、#114056（#114049 → #114097）、#114061（#114097 → #114097）、#114102（#114049 → #114097）。
- **25 个 3Param 节点自身全部入度 1、互不共享**：5 个根由 #113877 的 5 个字段指入，另 20 个是上一级 Param2。**共享只发生在 token 叶子**（以及阈值常量上，另有档案）。要只换一处标签，克隆 token 后重指该唯一父节点即可；只有要改条件/阈值时才涉及对应的 `TConstantFloat`/`TConstantInteger`。
- 无 `TActionCall`、`TPinnableValue`、`TIntrinsicCall_2Param`、`TFunctionDeclaration` 等类的直接边；所有 12 个 token 都有入边，无孤儿。
- 宿主的 374 对象闭包（13 类）及全部 12 token 都在其中。反向看：token 的祖先只在这条宿主闭包内，不进任何单位或模板。

### 3.2 五条 ifte 链的完整条件

下面的 `p` / `s` / `pct` 是各 getter 读到的 `TGetFromContext_Float` 值；条件是从原始 `TIntrinsicCall_2Param` 节点复核的 `_ShortDatabaseName` 运算符（ifte 语义见 `TIntrinsicCall_3Param` 深档）。阈值都是 float32。

**SizeTokenEvaluable #113882 — getter `parSize` #113942**

```text
#113882: p >= 0.1                              → #113906 Very big        else #113907
#113907: (0.1 > p) & (p >= 0.05)               → #113944 Big             else #113945
#113945: (0.05 > p) & (p > -0.05)              → #113994 Medium (SIZE_N) else #113995
#113995: (-0.05 >= p) & (p > -0.1)             → #114045 Small           else #114046 Very small
有效：p>=0.1 Very big；0.05<=p<0.1 Big；-0.05<p<0.05 Medium；-0.1<p<=-0.05 Small；else（含 p<=-0.1、NaN）Very small
```

**ECMTokenEvaluable #113883 — getter `parECM` #113946**

```text
#113883: p >= -0.1  → #113909 Bad          else #113910
#113910: p >= -0.2  → #113949 Medium       else #113950
#113950: p >= -0.3  → #113998 Good         else #113999
#113999: p >= -0.4  → #114049 Very good    else #114050
#114050: p >= -0.5  → #114097 Exceptional  else #114097 Exceptional
有效：p>=-0.1 Bad；-0.2<=p<-0.1 Medium；-0.3<=p<-0.2 Good；-0.4<=p<-0.3 Very good；
      p<-0.4（含 NaN）Exceptional；末条 >=-0.5 两分支相同，是冗余守卫。
```

**StabilizerTokenEvaluable #113886 — `pct`=parPourcentageTirDirectEnMouvement #113958，`s`=parStabilizer #114006**

```text
#113886: pct == 0.05f   → #113917 None       else #113918
#113918: s > 2          → #113909 Bad        else #113960
#113960: s >= 1.25      → #113949 Medium     else #114008
#114008: s >= 1.15      → #113998 Good       else #114056
#114056: s < 1.15       → #114049 Very good  else #114097 Exceptional
有效：pct==0.05f → None（float32 精确比较，优先）；否则 s>2 Bad；1.25<=s<=2 Medium；
      1.15<=s<1.25 Good；s<1.15 Very good；NaN → else Exceptional（有限实数下 Exceptional 不可达）。
```

**OpticsTokenEvaluable #113887 — getter `parOptics` #114009（`_ShortDatabaseName=parOptics`；`Name` 字段是 `parStabilizer`）**

```text
#113887: (p >= #194 空 float ≈0) & (p < 40) → #113917 None  else #113920
#113920: p < 60    → #113909 Bad        else #113964
#113964: p < 80    → #114012 Poor       else #114013
#114013: p < 120   → #113949 Medium     else #114059
#114059: p < 170   → #113998 Good       else #114102
#114102: p < 220   → #114049 Very good  else #114097 Exceptional
有效（若空 #194=0.0）：0<=p<40 None；p<60（含 p<0）Bad；p<80 Poor；p<120 Medium；p<170 Good；
      p<220 Very good；else（p>=220、NaN）Exceptional。首档之后只有 <T、没有 >=0，负值会落 Bad。
```

**SealthTokenEvaluable #113888 — getter `parSealth` #113965（原拼写 Sealth，不是 Stealth）**

```text
#113888: p == 1     → #113917 None         else #113922
#113922: p == 1.5   → #113909 Bad          else #113967
#113967: p == 2     → #113998 Good         else #114016
#114016: p == 2.5   → #114049 Very good    else #114061
#114061: p == 3     → #114097 Exceptional  else #114097 Exceptional
有效：只有精确 ==1 / 1.5 / 2 / 2.5 / 3 命中；其余（含 2.2、NaN）→ Exceptional；没有 Medium 档。
```

说明：#113919 的 `p >= #194` 用的是 0 属性 `TConstantFloat #194`（同类 `TConstantFloat` 档案记为空≈0.0，未在游戏实测）；Sealth 的 `==1/2/3` 对比 `TConstantInteger #102/#95/#178`，1.5/2.5 对比 `TConstantFloat #114014/#114103`。`#114009` 的 Name/SDN 冲突见 §7。

### 3.3 颜色 map 与同值裸 hash（不是对象引用）

`#113877` 的两张 map 的 key 都是原始 `LocalisationHash`，value 是 `UInt32`（0..4 色阶索引）：

| Map | 条目（key hash → index） |
|---|---|
| `MapStabilizerAndOpticsTokenToIndexColor`（7 条） | `6395407`→0（None）、`49870`→1（Bad）、`6919772`→1（Poor）、`26196669142`→2（NORMAL Medium）、`4560462`→3（Good）、`541431374`→3（Very good）、`4072271`→4（Exceptional） |
| `MapSealthTokenToIndexColor`（5 条） | `6395407`→0（None）、`49870`→1（Bad）、`4560462`→2（Good）、`541431374`→3（Very good）、`4072271`→4（Exceptional） |

- **Size/ECM 没有本地 map**。Sealth 的 map 没有 POOR/NORMAL（Sealth 本来也没用这两 token）；`GOOD` 在 Stab/Optics=3、Sealth=2，`VGOOD` 两边都是 3。
- 这 12 个 hash 中，7 个 rating hash 的**裸 LocalisationHash** 还出现在：`TTypeUnitModuleDescriptor.CIWS` **32 件**（6395407 None×15、26196669142 Medium×6、4560462 Good×4、541431374 Very good×3、49870 Bad×3、4072271 Exceptional×1）；`Training` **6 件**（6395407 None×6）；两张 map 的 12 条 key。合计全库这些 hash **62 次原始出现** = 12 个 token.Value + **50 次外部使用**；5 个 SIZE_* hash 不做这些外用途。
- 这些外部出现**不是**对 token 对象的引用；改 token.Value 不会动它们，改 `.dic` 文本则会一起动。`#113877` 还另有 12 个自己的标签 hash（NAToken、SpeedKmPerHToken、ArmorsToken…），与本类无关。

### 3.4 与 T-34、单位图的关系

`Unit_T34_85M #19914` 的全对象图 BFS 为 **295 个对象**：**0 个 TConstantLocalisationToken**，也不含宿主 #113877。12 个 token 的反向闭包只在 #113877 的 374 对象闭包中，没有 `TUniteAuSolDescriptor` / `TDepictionTemplate`。因此 T-34、模块表、`/unit` 的对象页都不会显示这些 token。

---

## 4. 典型样本

```text
#113906 TConstantLocalisationToken
  Value = 2013873985548 (0x1D4E43E580C；LE 字节 0C583EE4D4010000)
  → 6-bit key SIZE_VB → us .dic "Very big" / tc "極大"
  → 唯一入边：SizeTokenEvaluable #113882.Param1（parSize >= 0.1 的 then）

#114012 TConstantLocalisationToken
  Value = 6919772 → key POOR → us "Poor"
  → 唯一入边：Optics #113964.Param1（#113920 的 else；p<80 且前面 40/60 未命中）

#114097 TConstantLocalisationToken
  Value = 4072271 → key EXCE → us "Exceptional"
  → 6 条边 / 4 节点：ECM #114050.Param1+Param2（同节点两分支都是它）、
     Stab #114056.Param2、Optics #114102.Param2、Sealth #114061.Param1+Param2

#113949 vs #113994（都显示 Medium）
  #113949 Value=26196669142 → key NORMAL，rating 用（ECM/Stab/Optics），颜色 map→2
  #113994 Value=31466781016 → key SIZE_N，仅 Size #113945.Param1，不在颜色 map
```

最简读取（只读；不需要启动游戏）：

```python
import sys; sys.path.insert(0, "core")
import ndf, game_data, schema_audit
n = ndf.load("data/ndf/everything.ndfbin")
o = next(x for x in n.objects if x.id == 113906)
v = o.props[0][1].value                       # 2013873985548
g = game_data.GameData()
dic, _ = schema_audit.load_dic_index(g, "us")
print(v, dic[v])                               # 2013873985548 Very big
```

---

## 5. 兄弟常量类对照

| 类 | 实例 | Value 类型 | 有 Value | 0 属性空对象 | 备注 |
|---|---:|---|---:|---|---|
| `TConstantBool` | 2 | Bool | 1 | #106674 | True #103335；空对象当 False 的用法未实测 |
| `TConstantInteger` | 72 | Int32 | 71 | #160 | 数值/阈值/档位 |
| `TConstantFloat` | 115 | Float32 | 114 | #194 | 数值/阈值/档位；#194 被当空 float 0 用 |
| `TConstantWideString` | 9 | WideString | 9 | 无 | 内联字符串，可参与 2Param == 比较（ATGM/Artillery/…） |
| **`TConstantLocalisationToken`** | **12** | **LocalisationHash** | **12** | **无** | 本档；只做显示文本键 |

五个类都只声明 `Value` 一个属性；本类是其中唯一存 `.dic` 键、且 12/12 全有值的。它的 id 与 `TConstantWideString` 等一样落在现代战争 UI 的 113xxx–114xxx 区块。

---

## 6. 怎么用 / 怎么改

**它不是模块**：`/unit` 的模块表、`data/editor/project.json`（0 个本类/3Param/#113877）和 `core/assemble_model.py` 都没有它；没有“添加模块/克隆模块”的现成路径。只能在 NDF 对象层读/写（通用表编辑器/导入链），或等后续表达式编辑支持。

1. **找槽**：从 `#113877` 的 5 个字段 → 3Param 链 → `Param1`/`Param2` 的 token 叶子；例如 `SizeTokenEvaluable #113882.Param1 → #113906 Very big`，`OpticsTokenEvaluable #113964.Param1 → #114012 Poor`。每条分支的节点/条件见 §3.2；每个 token 的精确引用槽见附录 A。
2. **先判文本**：取 `Value`（u64），用 `GameData()` + `schema_audit.load_dic_index(g, "us")` 查（如 §4 的只读片段）。US 12 条全在 `pc/localisation/us/localisation/interface_ingame.dic`（909 行）；11 个受支持语言都齐全。不要写错到 `unites.dic`。
3. **只换某一档标签**：从单引用的 token 克隆（最省事是 `#114012` Poor 或 `#114046` Very small；它们只有 1 条入边），克隆后改 `Value`，再把唯一父 3Param 的 `Param1`/`Param2` 指向克隆。例：克隆 `#114012`，把 `Value` 改为 `49870`（BAD），重指 `#113964.Param1` → 只有 Optics 的 60≤p<80 档由 Poor 变 Bad（两色索引都=1，颜色不变）。25 个 3Param 节点每个入度 1，无需为“只换标签”克隆整条链。
4. **改全局语义**：直接改共享 token 的 `Value` 会影响所有引用（#114097 6 边/4 字段；#113909、#113998、#114049 各 4 字段；#113917、#113949 各 3 字段）。要只动一处，务必先克隆 token 再重指；不要直接改共享叶子的 `Value`。改到别的已有 hash 时，文字会变，颜色索引也会按新 hash 在 map 中的映射变（若新 hash 不在 map 中，颜色行为未测）。
5. **改 `.dic` 文本（不是改 NDF）**：改 `pc/localisation/<lang>/localisation/interface_ingame.dic` 的 TRAD 行（u64→UTF-16LE），11 个受支持语言都改（需要 dev 另改 dev）；同时重打包。改已有 hash 的文案会连带同样使用该 hash 的 `CIWS`（32 件）和 `Training`（6 件），不只是本类。**若只想改评级文案**：给新文案造新的唯一 u64 hash（原版 12 个是 6-bit 旧式短键；rd_mod 新建用 `sha256[:8]&((1<<60)-1)`），把 `.dic` 行和 token/分支都指向它；Stabilizer/Optics/Sealth 还要在相应颜色 map 中加新 hash（Size/ECM 无本地 map）。
6. **改颜色档**：改 #113877 的两张 map 的 value（UInt32 0..4）。只换标签、不动 map 时，原本共用 map 的 token 颜色不变；换成未登记 hash 时颜色可能缺失（未测）。map key 是 raw hash，不是 token 对象引用。
7. **改阈值/数值**：改的是 3Param 条件中的 `TConstantFloat`/`TConstantInteger`（阈值可能被别的树共享，先查共享）或 map 的 UInt32；不是改 `TConstantLocalisationToken`。**`Value` 不是数值。**
8. **新建 token**：可以克隆任意一个现有 token 作为模板，改 `Value` 为目标 hash（可为已有或新生成的 key）；只重指需要的分支；不必把 token 加进 TOPO（原版 12 个都 top=false）。是否要让新 hash 同步出现在 11 个 `.dic` 文件里，以及 map 是否必须补 key，见 §9/§10。
9. **编辑器语法**：`core/unit_editor.py` 的 `parse_value` 支持 `hash:<十进制 u64>`（LocalisationHash 专用）；project JSON 里是 `$hash` 字段。但当前 project 没有本类与表达式宿主，此语法只能说明 `value` 的编码方式，并不表示 `/unit` 可编辑这些 token。

---

## 7. 坑（TL;DR）

1. **不是模块**：project.json 0 个本类/3Param/#113877，`assemble_model` 无表达式 op，`/unit` 模块表看不到；只有对象层。
2. **`Value` 是 hash，不是文本**：不要写 `Bad` / 英文；要改文字，改 `.dic`；合法值是 u64（CLI `hash:<u64>`）。
3. **两个 Medium 不是重复**：#113949 = `NORMAL`（ECM/Stab/Optics，颜色 map→2）；#113994 = `SIZE_N`（仅 Size，不在颜色 map）。us 都显示 Medium、dev 都显示 Normal；按文案去重/互换会踩颜色。
4. **共享叶子很热**：#114097 6 边/4 字段，#113909/#113998/#114049 各 4 字段，#113917/#113949 各 3 字段；改 Value 前克隆，只重指目标槽。
5. **但 25 个 3Param 节点不共享**：每个入度 1、5 条线性链；只换标签只需克隆 token 并重指唯一父节点，不必克隆整条链。阈值常量（TConstantFloat/TConstantInteger）另当别论。
6. **颜色按 raw hash**：`MapStabilizerAndOpticsTokenToIndexColor` / `MapSealthTokenToIndexColor` 的 key 是 u64 值不是 token 对象；`GOOD` 在 Stab/Optics=3 而 Sealth=2；Size/ECM 无 map。换新 hash 时颜色可能缺失；换旧 hash 时颜色会变。改 map 是改 UInt32。
7. **改 `.dic` 是全局的**：7 个 rating hash 全部是 Stab/Optics map 的 key（5 个也在 Sealth map 中），其中 6 个（除 POOR）还裸出现在 CIWS（32 件），NONE 还裸出现在 Training（6 件）；改 49870 的 US 文案会一起改四字段的 Bad 与 3 艘 CIWS=Bad 舰。
8. **改 token.Value 不影响 CIWS/Training**：它们持裸 hash，不是 token 引用；反之 `.dic` 改文案会同时影响它们。
9. **没有空 token / 0 值样本**：12/12 有 `Value`；不要照搬 #194/#160/#106674 空常量写法；缺 `Value` 的行为未测。
10. **不是字符串常量**：`TConstantWideString` 才是内联 WideString、可做 `==`；本类只当显示键。
11. **语言是 11 个不是 21/12 个**：us/fr/ger/ita/spa/pol/ru/ukr/jpn/kor/tc；dev 额外也在（Medium→Normal），deprecated 只有 1 键；`chi` 等在本机没目录。
12. **文件是 interface_ingame.dic**：不是 unites.dic；US 909 行；TLocalisationDicoResource #115143 INTERFACE_INGAME.csv 登记。
13. **Stabilizer/Sealth 反常**：Stab 先 `pct==0.05f`→None，然后 `s>2`→Bad（越大越差），`>=1.25` Medium、`>=1.15` Good、`<1.15` Very good，末尾 Exceptional 只在 NaN 等非实数可达；Sealth 只精确 `==1/1.5/2/2.5/3`，其余全 Exceptional，**原版没有 Medium 档**。
14. **Optics 的负值与名字冲突**：首档 `(p>=#194空float) & (p<40)`，后续只有 `<60` 等 → 负值落 Bad；#114009 `_ShortDatabaseName=parOptics` 但 `Name=parStabilizer`，若引擎读 Name，Optics 实际读的是 stabilizer（疑原版 bug，未测）。
15. **Sealth 拼写照抄**：字段/参数/map 都是 `Sealth`，不是 Stealth。
16. **RTTI 无同名类**：只能用 `TTypedIfThenElse<TLocalisationToken>` / `TTypedEvaluableConstant<TLocalisationToken>` / `TFixedTypeConstant<TLocalisationToken>` 旁证；不要把模板类名当作已验证的 C++ 对应。

---

## 8. 证据与来源（摘要）

**硬数字（全部由 `data/ndf/everything.ndfbin` 只读解析复算，2026-12-21）**

- schema_reference：`objects=12`；唯一属性 `Value` `LocalisationHash`，used=12 / total=12 / fill=1.0；samples `["Very big","Bad","None"]`。`class_id=273`，`prop_id=1578`；12 对象各恰 1 属性、无 debug 名、全 top=false、无空对象。
- 12 个 Value：见 §2.1。min 49870 / max 2013873985565，16–41 bit，12 个全不同；LE 字节：`#113906 0C583EE4D4010000`、`#113909 CEC2000000000000`、`#113917 0F96610000000000`、`#113944 4CF9905307000000`、`#113949 D672711906000000`、`#113994 58F9905307000000`、`#113998 4E96450000000000`、`#114012 5C96690000000000`、`#114045 5DF9905307000000`、`#114046 1D583EE4D4010000`、`#114049 4E96452000000000`、`#114097 4F233E0000000000`。
- 6-bit 反解：12/12 与 `CreateLocalisationHash` 往返一致：`SIZE_VB`↔2013873985548、`BAD`↔49870、`NONE`↔6395407、`SIZE_B`↔31466781004、`NORMAL`↔26196669142、`SIZE_N`↔31466781016、`GOOD`↔4560462、`POOR`↔6919772、`SIZE_S`↔31466781021、`SIZE_VS`↔2013873985565、`VGOOD`↔541431374、`EXCE`↔4072271。
- `.dic`：`GameData()` 的 us 索引 325 文件 / 11,992 键，12/12 全命中且 12 条全在 `pc\localisation\us\localisation\interface_ingame.dic`（909 行）；11 个受支持语言各 12/12；dev 12/12（两 Medium 都为 `Normal`），deprecated 0/12。`TLocalisationDicoResource #115143`（DicoToken 20808250831，`GameData:/Localisation/INTERFACE_INGAME.csv`）登记。
- 引用：30 条 = Param1 25 + Param2 5；25 个不同 3Param；全部来自 `TIntrinsicCall_3Param`；12/12 有入边；0 出边；0 top。各 token 边数见 §3.1。5 个节点两分支都 token（113995、114050、114056、114061、114102）。25 节点全部入度 1（5 根←#113877 字段，20 嵌套←上一级 Param2）。
- 字段：Size 4 节点/5 边；ECM 5/6；Stabilizer 5/6；Optics 6/7；Sealth 5/6。完整链与条件见 §3.2（已与 `TGetFromContext_Float` 深档附录 A、`TIntrinsicCall_3Param` 深档 §5.3 交叉核对）。
- 宿主 #113877：唯一实例、32 属性、top=true、0 入边；对象闭包 374 个 / 13 类：TIntrinsicCall_2Param 130、TIntrinsicCall_3Param 114、TConstantFloat 46、TConstantInteger 21、TGetFromContext_Float 17、**TConstantLocalisationToken 12**、TAlias 9、TConstantWideString 9、TFunctionCall 5、TFunctionDeclaration 5、TGetFromContext_String 3、TGetFromContext_I32 2、TModernWarfareUnitDescriptorResource 1。
- T-34 #19914 BFS：295 个对象，0 个本类，宿主不可达。
- 颜色 map：见 §3.3；裸 hash 使用：CIWS 32 件（None 15/Medium 6/Good 4/Very good 3/Bad 3/Exceptional 1）、Training 6 件（None 6）、map key 7+5；合计 62 = 12 token.Value + 50 外部。
- RTTI：未检到 TConstantLocalisationToken 同名符号；15181/15240/15310/14360–14361 是 `TLocalisationToken` 的类型化 Evaluable 模板。
- 兄弟常量：Bool 2（1 值，空 #106674）、Integer 72（71，空 #160）、Float 115（114，空 #194）、WideString 9（9，无空）、LocalisationToken 12（12，无空）；都仅 `Value`。
- 编辑面：`data/editor/project.json` 相关字符串计数全 0；`assemble_model.py` 无 IntrinsicCall/Evaluable/Localisation op；`unit_editor.py` 有 `hash:<u64>` 语法但无本类宿主。
- 交叉核对：`TConstantFloat.md:254/259` 的 12 对象、30 引用（Param1 25 / Param2 5）一致；`TIntrinsicCall_3Param.md` 附录 B（491–509 行）的 12 hash/文案与 map 值一致；`TGetFromContext_Float.md:415–419` 的 5 字段公式一致；`TTypeUnitModuleDescriptor.md:75–76,232` 的 CIWS 32 件/六种 hash 一致（Good=`4E96450000000000`、Medium=`D672711906000000`）；社区 TK3600 cheat sheet 的 CIWS 原始 hash 与本库一致。
- 检索：WGRD Mod Toolkit / rd_mod 文档全文 grep 相关类名/Evaluable = 0；`web_search` 关键词（TConstantLocalisationToken、EvaluableIntrinsics、SIZE_VB、Wargame Red Dragon token modding 等）无字段级社区结果。旧 `03-visual.md` 没有本类专节（只在 TConstantFloat 节提到 12/30）。

**主要来源**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json`（本类与宿主）；`data/ndf/everything.ndfbin`（只读）。
- `docs/UNIT_SCHEMA.md:394,411`；`docs/modules/03-visual.md:246–259`；`docs/modules/00-overview.md` §3；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/UNIT_AUTHORING_GUIDE.md` §1.4、§2.2、§3.8。
- 深档：`TIntrinsicCall_3Param.md` §2–3、§5.3、附录 B；`TGetFromContext_Float.md` §3.2、附录 A；`TConstantFloat.md`、`TConstantInteger.md` 的兄弟段；`TTypeUnitModuleDescriptor.md:75–76,226–232`；`TLocalisationDicoResource.md:48–57,160–166,206`；`TWargameLabelModuleDescriptor.md §7.2`（新 hash 的 sha256 / extend_dictionary 路线）。
- `archive/shelved/reverse_engineering/re_rtti.txt:15181,15240,15310,14360–14361`；`archive/shelved/projects/_ref/moddingSuite-master/moddingSuite/Util/Utils.cs:112–138`；`archive/shelved/bigmek_data/schema/class_schema_all.json`（12/1/Value×12）。
- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/text-settings.md`、`parameters/interface.md:35`、`guides/translations.md`（翻译字段/语言行；无 Evaluable 专条）。
- 社区：<https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets>（CIWS hash 原始字节与 Good/Medium 对应；本库 #113998/#113949 的 LE 字节一致）。
- 本机 `.dic`：`pc/localisation/{us,fr,ger,ita,spa,pol,ru,ukr,jpn,kor,tc}/localisation/interface_ingame.dic` + `dev` 目录；`core/game_data.GameData()` + `core/schema_audit.load_dic_index`。

---

## 9. 实验规格（全部 `not_run`，交 lead 统一测试通道）

| id | 规格（测试副本/不启动游戏） | 期望 |
|---|---|---|
| `T-CLT-01` | 克隆 #114012（Poor，仅 `#113964.Param1` 引用），把克隆 `Value` 改成 49870（BAD），只把 `#113964.Param1` 指过去；向 Optics 链喂 `parOptics=70`（60≤p<80）。 | Optics 该档 Poor→Bad；两色索引都是 1，颜色不变。验证 `Value`→`.dic` 文案、单档可改。 |
| `T-CLT-02` | 只把 #113909.Value 由 49870 改成 4560462（GOOD），不 clone、不改分支；分别喂命中首档 Bad 的输入：ECM p=0、Stab p=2.5（pct≠0.05）、Optics p=50、Sealth p=1.5；再查 CIWS=Bad 的舰。 | 四字段 Bad→Good（Stab/Optics 可能 1→3、Sealth 1→2；ECM 无 map 待观察）；CIWS=Bad 仍 Bad。验证共享叶与裸 hash 分离。 |
| `T-CLT-03` | 把 Stab `#113960.Param1` 的 #113949（NORMAL，26196669142）改为克隆的 #113994（SIZE_N，31466781016，同为 Medium，不在 map）；喂 `s=1.3`（pct≠0.05）。 | 文案仍 Medium；若色索引 2 变缺失/默认，证明按 raw hash 查 map；若仍 2 需查。证明两个 Medium 不能按文案合并。 |
| `T-CLT-04` | 只改测试副本 US `interface_ingame.dic` 中 49870 的文本 Bad→TESTBAD（不动 NDF）；看四评级 Bad 档、3 艘 CIWS=Bad 舰、tc。 | 四字段 Bad 与 3 艘 CIWS 都→TESTBAD；tc 不变；其它文案不变。验证 `.dic` 是全局文本层。 |
| `T-CLT-05` | 6-bit 生成新 key `TESTBAD`=2078184882894；在 US（及 tc）`interface_ingame.dic` 加 hash→`Test label`；克隆 #114012 改 `Value`=该值并重指 `#113964.Param1`；喂 p=70。B 变体：同时在 Stab/Optics map 加该 hash→1。 | A 显示 Test label，色索引未登记（缺失/默认，记录）；B 显示同文案且色=1。验证新 key/新 token 路径与 map 同步。 |
| `T-CLT-06` | 克隆 #114012 两个变体：A 删 `Value`（0 属性）；B `Value=0`（无 `.dic`）。分别重指 Optics 60–80 / 80–120 档并喂对应 p。 | 观察空白/回退/报错/崩溃；原版无空 token、无 0 值，决定新建对象能否省 Value。 |
| `T-CLT-07` | 边界 token 流向：Size p=-0.1,-0.05,0.05,0.1；Optics p=-1,0,39.99,40,59.99,60,80,120,170,220；Sealth p=1,1.5,2,2.2,2.5,3；Stab pct=0.05 与 s=1.0,1.15,1.25,2.0,2.5,NaN。 | 按 §3.2：Size -0.1→Very small、-0.05→Small、0.05→Big、0.1→Very big；Optics -1→Bad、0/39.99→None、40/59.99→Bad、60→Poor、80→Medium、120→Good、170→Very good、220→Exceptional；Sealth 1→None、1.5→Bad、2→Good、2.2→Exceptional、2.5→Very good、3→Exceptional；Stab pct=0.05→None，pct≠0.05 时 s=1.0→Very good、1.15→Good、1.25→Medium、2.0→Medium、2.5→Bad、NaN→Exceptional。不符则修 §3.2。 |

> `T-CLT-07` 的边界以 §3.2 为准；这里强调要单独验 **Size 边界归属**（-0.1→Very small、-0.05→Small、0.05→Big、0.1→Very big）、**Optics 负值→Bad** 和 **Sealth 无 Medium**。

---

## 10. 未决问题

1. **NDF 类与 C++ RTTI 的精确对应**：re_rtti 没有 `TConstantLocalisationToken` 同名符号；`TFixedTypeConstant<TLocalisationToken>`（15240）与 `TTypedEvaluableConstant<TLocalisationToken>`（15310）哪个是运行时类型、是否继承 Evaluable，需反编译/运行验证。
2. **运行时显示路径**：是否 UI 直接用 `Value` 查 `.dic`、颜色是否按 raw hash 查两张 map（而非按 token 对象/文案），未实测。
3. **Size/ECM 的颜色来源**：#113877 只有 Stabilizer/Optics 与 Sealth 两张 map；Size/ECM 的 token 无本地 map，可能来自 UI 代码硬编码/别处规则，未找到。
4. **Value 缺失/非法/未登记 hash**：原版无空 token、无 Value=0；新 hash 不在 `.dic` 时是空白/回退/报错/取 hash 本身，未知。
5. **两个 Medium 的语义**：6-bit 反解为 `NORMAL`（rating）与 `SIZE_N`（size），dev 都写 Normal、正式 us 都写 Medium；引擎是否只按 hash 查文本/map，是否会区分 key 语义，未知。
6. **宿主 UI 场景**：#113877 是 TOPO 顶层、0 入边单例；它在哪些界面/模式读取这 5 个 TokenEvaluable（单位信息面板？军械库？仅现代战争模式？）未知。
7. **#114009 `_ShortDatabaseName=parOptics` vs `Name=parStabilizer`** 哪个被引擎读：若 Name 权威，Optics 整条链实际读 stabilizer；TGetFromContext_Float 的 `gfcf_t01` 已列，本类无法自证。
8. **标签是否纯显示**：#113877 是 UI 资源、字段名是 `*TokenEvaluable`，但没有运行证据证明不影响逻辑/排序/评分。
9. **链的不对称是否有意**：Stabilizer 末尾 Exceptional 对有限实数不可达、`>2→Bad` 反直觉、`pct==0.05f` 精确比较；Sealth 无 Medium、只接受精确 1/1.5/2/2.5/3；ECM 末条两分支同 token、>=-0.5 冗余。是否另有运行时特例未知。
10. **扫描范围**：只查 `data/ndf/everything.ndfbin`；全 VFS 另有 12,093 个 `.ndfbin`（含场景脚本），是否还有别的 token 实例/宿主未扫描；EXE 硬编码 token/颜色未查。
11. **新建 token 的注册**：原版 12 个都 top=false、仅对象引用；新建未引用叶子是否被引擎接受、是否必须进 TOPO/注册表，未测。
12. **`.dic` 缺语言回退**：11 个受支持语言都命中 12/12；只改一种语言或新 hash 只加一种语言时的显示/回退未测。
13. **hash 生成**：原版 12 个与 6-bit `CreateLocalisationHash` 完全吻合；游戏查表本身只看 u64。rd_mod 新 token 用 `sha256[:8]&((1<<60)-1)`；新键是否能与旧 6-bit 命名空间并存未验证。

---

## 附录 A · 每个 token 的精确引用槽（30 条）

| token | key / us | 3Param 引用槽（`节点.字段`） |
|---:|---|---|
| 113906 | SIZE_VB / Very big | Size `#113882.Param1` |
| 113944 | SIZE_B / Big | Size `#113907.Param1` |
| 113994 | SIZE_N / Medium | Size `#113945.Param1` |
| 114045 | SIZE_S / Small | Size `#113995.Param1` |
| 114046 | SIZE_VS / Very small | Size `#113995.Param2` |
| 113917 | NONE / None | Stabilizer `#113886.Param1`；Optics `#113887.Param1`；Sealth `#113888.Param1` |
| 113909 | BAD / Bad | ECM `#113883.Param1`；Stabilizer `#113918.Param1`；Optics `#113920.Param1`；Sealth `#113922.Param1` |
| 114012 | POOR / Poor | Optics `#113964.Param1` |
| 113949 | NORMAL / Medium | ECM `#113910.Param1`；Stabilizer `#113960.Param1`；Optics `#114013.Param1` |
| 113998 | GOOD / Good | ECM `#113950.Param1`；Stabilizer `#114008.Param1`；Optics `#114059.Param1`；Sealth `#113967.Param1` |
| 114049 | VGOOD / Very good | ECM `#113999.Param1`；Stabilizer `#114056.Param1`；Optics `#114102.Param1`；Sealth `#114016.Param1` |
| 114097 | EXCE / Exceptional | ECM `#114050.Param1`、`#114050.Param2`；Stabilizer `#114056.Param2`；Optics `#114102.Param2`；Sealth `#114061.Param1`、`#114061.Param2` |

## 附录 B · 最小复算

```python
import sys, collections
sys.path.insert(0, "core")
import ndf
n = ndf.load("data/ndf/everything.ndfbin")
pn = {p.id: p.name for p in n.properties}
cid = n.classes.index("TConstantLocalisationToken")
objs = [o for o in n.objects if o.class_id == cid]
assert len(objs) == 12 and all(len(o.props) == 1 for o in objs)       # 12 × 1 属性
assert all(pn[o.props[0][0]] == "Value" for o in objs)
assert not any(o.top for o in objs)                                    # 0 top
# 12 个入边全来自 TIntrinsicCall_3Param.Param1/Param2（独立 walker 复核）
# 25 个不同节点；5 个 Size/ECM/Stabilizer/Optics/Sealth 字段；30 条边
# 12 个 hash → key：49870=BAD、26196669142=NORMAL、31466781016=SIZE_N、4072271=EXCE …
# us .dic 12/12 命中，路径 pc\localisation\us\localisation\interface_ingame.dic
```

> 全部 tests 为 `not_run`；本次未启动游戏、未改任何 NDF/.dic/其他文件。
