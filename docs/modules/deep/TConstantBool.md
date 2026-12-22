# TConstantBool · 布尔常量（深度档案）

> 状态：`needs_test`（静态数据 + 文档研究完成，未进游戏；空对象 = False 与两条轨迹参数的语义待测） · 置信度：**确定（结构/计数）**，空值语义为**强推断**
> 作者：`deep-constbool` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + 仓库文档 + 社区文档。
> **没有启动游戏；tests 全部是待执行实验规格（not_run）。**

---

## 0. 一句话

只装一个 `Bool` 的**常量叶子对象**：`TActionCall.NamedParams` 的布尔实参与 `TPinnableValue.InitialValue` 的布尔初值直接指向它；自身 0 条出引用、2/2 不是 top 对象。

- 实例 **2** 个（class_id **231**），唯一声明属性 `Value`（Bool，prop_id **1408**）：
  - **#103335**：`Value=True`，**297 条入边 / 179 个直接 owner**（177 个 `TActionCall` + 2 个 `TPinnableValue`）。
  - **#106674**：**0 属性空对象**，**82 条入边 / 71 个直接 owner**（70 个 `TActionCall` + 1 个 `TPinnableValue`）。
- **全库没有显式 `False`**。27,123 个显式 Bool 属性值**全部是 True**（58 类 / 143 个 Bool 属性声明；27,123 / 101,194 个可能槽位被写）；NDF 稀疏实例只写覆盖默认值的属性 → **空 #106674 强推断为 False**（未实测）。
- **379 条入边 / 191 个直接拥有者**（188 `TActionCall` + 3 `TPinnableValue`），**0 条出引用**：
  - `TActionCall.NamedParams` **376** 条 / **188** 个调用；只出现两键 **`parTirPhysic`** 与 **`parTirTendu`**，188 个调用每个两键都在。
  - `TPinnableValue.InitialValue` **3** 条：`#102817 parShotOnGround→#103335`、`#102823 parImpactOnGround→#103335`、`#112704 parShotOnGround→#106674`。
  - 没有 `TIntrinsicCall_2Param/3Param/NParam`、`TFunctionDeclaration`、`TAlias` 或模块字段直接引用它。
- 两个目标都高度共享：反向闭包 **#103335 15,729 对象（2,022 个 TUniteAuSolDescriptor）/ #106674 11,461 对象（1,256 个单位）**；交集 6,207、并集 20,983。
- **T-34-85M 只可达 #103335**（BFS 295 对象里 1 个 TConstantBool；8 条直接引用来自 2 个 PV + 3 个 `TActionCall`）；**#106674 不可达**。

---

## 1. 它做什么：求值树里的布尔叶子

类只声明 **1 个属性** `Value`（Bool）。没有 `_ShortDatabaseName`、`ExpectedType`、名字、指针、列表或 `DescriptorId`。它是纯叶子：**0 条出引用**，2/2 不是 top 对象。它和 `TConstantFloat` / `TConstantInteger` 一样，靠**引用它的槽位**获得类型和语义：

```text
TActionCall.NamedParams[parTirPhysic | parTirTendu]  ──→ TConstantBool
TPinnableValue.InitialValue (ExpectedType = bool)    ──→ TConstantBool
```

**引用槽位只有这两类**（全库 379 条入边逐条复核）：

| 槽位 | 条数 | 直接 owner | 目标 |
|---|---:|---:|---|
| `TActionCall.NamedParams`（map 值） | 376 | 188 个 `TActionCall` | #103335×295、#106674×81 |
| `TPinnableValue.InitialValue` | 3 | 3 个 PV | #103335×2、#106674×1 |
| **合计** | **379** | **191** | **#103335×297、#106674×82** |

**它不在求值表达式里**：全库没有 `TIntrinsicCall_2Param` / `TIntrinsicCall_3Param` / `TIntrinsicCall_NParam`、`TFunctionDeclaration.Code`、`TAlias` 指向它。`TIntrinsicCall_2Param` 深档的观察（布尔不走 2Param，而走 `TAlias inTheMoreTheBest:bool`）与本次扫描一致。

**Evaluable 身份是推断**：`archive/shelved/reverse_engineering/re_rtti.txt` 里 grep `TConstantBool` / `ConstantBool` 无结果（只有 `TUniformShaderParameterConstantFloat4`）；「Evaluable 家族叶子」只能由槽位属性（`TActionCall` 的 `refptr<TEvaluable>` 容器属性、`TPinnableValue@Evaluable@Eugen`）与无出引用间接支持，不能当 RTTI 直接证据。

**另一个 Bool 字面量类**：`TEugBBoolean` 只有 1 个实例 `#125788`（top，`Value=True`，0 入边/0 出边）。它是独立的类，与本类的 2 个引用图互不相连，**不要混淆或互换**。

---

## 2. 声明属性 & 全部取值

### 2.1 唯一声明属性

| 属性 | 类型 | prop_id | 填充 | 一句话 |
|---|---|---:|---:|---|
| `Value` | `Bool` | 1408 | **1 / 2**（fill 0.5） | 布尔字面量的值；#103335 写 True，#106674 整个属性缺失。 |

`schema_reference.json` 条目：`objects: 2`、`props: [{prop: "Value", type: "Bool", used: 1, total: 2, fill: 0.5, samples: ["True"]}]`。

直接解析一致：class_id 231，prop_id 1408。

### 2.2 两个实例（全值）

| 对象 | Value | 入边 | 直接 owner | 构成 |
|---|---:|---:|---:|---|
| **#103335** | `True` | 297 | 179 | 177 `TActionCall` + 2 `TPinnableValue`（#102817、#102823） |
| **#106674** | **∅（无属性）** | 82 | 71 | 70 `TActionCall` + 1 `TPinnableValue`（#112704） |

原始字节（OBJE，`0xABABABAB` 为 END_MARK）：

```text
#103335 @ 0xfdd7aa: e7000000 80050000 00000000 01 abababab
                     class=231 prop=1408 type=Bool(0x00) value=1 END
#106674 @ 0x1005058: e7000000 abababab
                     class=231 END   ← 0 个属性
```

两个对象的 OBJECTREF 第二字段（class id）全部是 231；入边逐条统计 = 297 + 82 = 379。

### 2.3 空 #106674：为什么强推断是 False

**数据证据（本次全库扫描）**：

- `schema_reference.json` 里有 **58 个类、143 个 Bool 属性声明**；`used` 合计 **27,123**，`total` 合计 **101,194**（填充率 26.8%）。
- 直接解析 `everything.ndfbin` 得到的 **27,123 个 Bool 属性值全部为 True，0 个 False**；schema 的 143 个 Bool 属性 `samples` 也全是 `["True"]`。
- 126,019 个对象中有 **27 个 0 属性对象**；三个空常量 `#160 TConstantInteger`、`#194 TConstantFloat`、`#106674 TConstantBool` 都在其中。
- `docs/NDF_DATA_GRAMMAR.md` §1.3 第 3 条：「**稀疏实例：只写需要覆盖默认值的属性**」。Bool 的默认值就是 False；全库没有任何 Bool 属性显式写 0。
- 语义上，#106674 被原版用作两个「假」端：`parTirTendu` 的 68 个调用用它（另 120 个用 True）、`parShotOnGround` 的 PV #112704 的 InitialValue 用它（同类 PV #102817/#102823 用 True）。

→ **推断：0 属性的 `TConstantBool` 就是 False；False 在 NDF 里以「省略属性」表示，而不是 `Value=0`。** 这属于强推断，**没有进引擎验证**。

**保留意见**：WGRD Mod Toolkit《Value controls》说「Unset removes an explicit value. It is different from zero, false, or empty text. The game's fallback depends on the field.」（[values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md) 第 30–34 行）。那是编辑控件的语义；Evaluable 叶子的 Value 缺失会不会按字段回退、还是按类型默认 False，未实测。见 §9 / §10。

### 2.4 Bool 的存储形态

- NDF `Bool` 是类型码 **0x00**、1 字节；#103335 的值字节为 `01`。
- 全库只发现两个类声明 `Value: Bool`：`TConstantBool`（2 个）、`TEugBBoolean`（1 个，#125788=True，top）。
- **没有** `Value=False`、没有 `Value=0`、没有 `Value` 为 Unset 的样本；#106674 是 `props=[]`。
- 显式写 `false` 是否被接受、序列化时是否又被省略、引擎是否把它当 False：未知（T-CB-02）。

---

## 3. 引用关系

### 3.1 直接入边总表

| 目标 | 入边 | 直接 owner | TActionCall | TPinnableValue | 反向闭包对象 | 闭包内 TUniteAuSolDescriptor |
|---|---:|---:|---:|---:|---:|---:|
| #103335 (True) | 297 | 179 | 177 | 2 | 15,729 | 2,022 |
| #106674 (空≈False) | 82 | 71 | 70 | 1 | 11,461 | 1,256 |
| **合计（两目标并集去重）** | **379** | **191** | **188** | **3** | 并集 20,983（交集 6,207） | — |

两个目标都没有 top 对象；所有入边都是 `ObjectReference` 指向 class 231。

### 3.2 `TActionCall.NamedParams`（376 条 / 188 调用）

188 个带布尔常量的 `TActionCall` **每个都同时有** `parTirPhysic` 与 `parTirTendu` 两键，每键都直接指向 TConstantBool（无其它类型）。

| 键 | → #103335 True | → #106674 空 | 合计 |
|---|---:|---:|---:|
| `parTirPhysic` | 175 | 13 | 188 |
| `parTirTendu` | 120 | 68 | 188 |
| **合计** | **295** | **81** | **376** |

**调用级组合** `(parTirPhysic, parTirTendu)`：

| 组合 | 调用数 | 代表 Action（次数） |
|---|---:|---|
| (True, True) | 118 | FX_Prod_Batiment_Base_Smoke_100_Call 40、FX_Prod_Batiment_Base_Gyro_Call 28、FX_Dest01_Batiment_Base_33_100_Call 19、FX_Dest01_Batiment_Base_66_100_Call 11、SFX_Tir_CanonAP_3_Instant_04_LR 9（共 10 种） |
| (True, 空) | 57 | FX_Dest01_Batiment_Base_00_100_Call 23、FX_Capture_Batiment_Base_Gyro_Call 7、FX_Tir_Rocket_Rockeye/Zuni/Mk82 各 2（共 24 种） |
| (空, 空) | 11 | 全部是 FX_Dest01_Batiment_Base_33_100_Call |
| (空, True) | 2 | #109276 FX_Tir_Bushmaster、#113307 FX_Tir_Rocket_MLRS |

→ 被「False」的键：`parTirPhysic` 只见于 13 个调用，`parTirTendu` 见于 68 个调用；`parTirPhysic` **主要是 True**（175/188）。

### 3.3 `TPinnableValue.InitialValue`（3 条 / 3 PV）

| PV | `_ShortDatabaseName` | ExpectedType | InitialValue | 直接引用 | 说明 |
|---|---|---|---|---:|---|
| #102817 | `parShotOnGround` | `bool` | **#103335 (True)** | 580（358 描述符 + 222 TActionCall） | T-34 及大量开火描述符的共享变量 |
| #102823 | `parImpactOnGround` | `bool` | **#103335 (True)** | 580（358 描述符 + 222 TActionCall） | 同上 |
| #112704 | `parShotOnGround` | `bool` | **#106674 (空)** | 10（5 个 TActionCall × 2 处） | 唯一「空布尔」默认值 |

**#112704 的 10 条直接引用**：5 个 `TActionCall` **#112328 / #112332 / #112336 / #112346 / #112362**，每个同时在自己的 `LocalVariables[1]` 与 `NamedParams.parShotOnGround` 中指向 #112704。5 个调用的 Action 全是 **`FX_Tir_Rocket_Katyusha`**，其 top 祖先分别是 `TUniteDescriptor`：

- #94153 `Descriptor_Missile_SAM_9M336_salvex3`
- #94179 `Descriptor_Missile_SAM_9M311M_Tunguska`
- #94182 `Descriptor_Missile_SAM_9M311_Tunguska`
- #94342 `Descriptor_Missile_SAM_9M38_salvex4`
- #94596 `Descriptor_Missile_SAM_FIM43_Redeye`

这 5 个 SAM 导弹发火特效把 `parShotOnGround` 的默认值设成空（≈False），是原版中唯一不默认 True 的一类，可用来测空布尔语义（T-CB-04）。

### 3.4 描述符层复用：188 调用 ≠ 358 描述符用途

同一个 `TActionCall` 会被多个 `TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch` 共享——358 个 13 参描述符共用到 **188 个不同调用**。

| `(parTirPhysic, parTirTendu)` | 不同 TActionCall | 13-key 描述符用途 |
|---|---:|---:|
| (True, True) | 118 | 231 |
| (True, 空) | 57 | 109 |
| (空, 空) | 11 | 13 |
| (空, True) | 2 | 5 |
| **合计** | **188** | **358** |

按描述符计：`parTirPhysic` True **340** / 空 **18**；`parTirTendu` True **236** / 空 **122**。这和按调用数（175/13、120/68）不矛盾，是**口径不同**。引用这两组数字时务必带上口径。

### 3.5 共享规模（全库反向闭包）

| 目标 | 关闭对象 | 主要类别 |
|---|---:|---|
| #103335 | 15,729 | 2,022 TUniteAuSolDescriptor、2,194 TDepictionTemplate、741 TCompositeHappening、372 TWeaponModelHolder、197 TSequencingActionHappening、161 TFiringHappening、34 TBombHappening；top 祖先 5,617 |
| #106674 | 11,461 | 1,256 TUniteAuSolDescriptor、680 TDepictionTemplate、723 TWeaponManagerModuleDescriptor、360 TUniteDescriptor、360 TAmmunition、205 TCompositeHappening、129 TSequencingActionHappening；top 祖先 4,126 |

- 交集 **6,207**、并集 **20,983**（按对象 id 去重）。
- 直接 owner 高扇入：PV `#102817` / `#102823` 各 **580**；`TActionCall #103423` 26、`#103479` 16+16、`#103445` 15+15、`#104752` 13、`#105849` 12、`#103449` 12、`#103522` 10 等。
- 结论：这是**全局级共享常量**，不是某个单位私有的参数。改之前先克隆整条引用链。

### 3.6 典型样本（直接引用与宿主）

| 样本 | 路径 / 值 | 说明 |
|---|---|---|
| T-34 tag1 #102835 | Unit_T34_85M #19914→…→#94119→#102835；parTirPhysic/parTirTendu → #103335 | 两键同指 True；Action=`FX_Dest01_Batiment_Base_33_100_Call` |
| T-34 tag1 PV 默认 | #94119.LocalVariables[0] #102817.InitialValue → #103335 | parShotOnGround=True |
| T-34 tag1 PV 默认 | #94119.LocalVariables[6] #102823.InitialValue → #103335 | parImpactOnGround=True |
| #100767（True/空） | TActionCall #100767 ← TBombHappening #91332 ← TCompositeHappening #77161（top）；Action=`SFX_Tir_CanonAP_5_Instant_04_LR` | parTirPhysic=True、parTirTendu=空 #106674 |
| #113319（空/空） | `FX_Dest01_Batiment_Base_33_100_Call`；parPower 4.0、parFluidFriction 空 #194、parTirPhysic/parTirTendu 均空 | 与 19 个 True/True 的同名 Action 并存 |
| #109276（空/True） | ← 描述符 #105679 ← top #99034 `TSequencingActionHappening`；Action=`FX_Tir_Bushmaster` | 反向组合之一；既不在 T-34 闭包、也不挂单位 |
| #113307（空/True） | ← 4 个描述符 #113304/#113310/#113312/#113314；Action=`FX_Tir_Rocket_MLRS` | 反向组合之二；top #113303 等 |
| #112328（空 bool PV） | ← #111903 TSequencingActionHappening ← … ← #94153 Descriptor_Missile_SAM_9M336_salvex3 | parShotOnGround 默认 = #106674（空） |

---

## 4. T-34-85M 用到的 TConstantBool（仅 1 个）

`Unit_T34_85M #19914` 的全对象图 BFS：**295 个可达对象**（max depth 11），其中 **1 个 TConstantBool：#103335**（depth 8）。**#106674 不可达**。

可达的**直接**引用共 **8 条 / 5 个 owner**：

| 直接 owner | 位置 | 目标 |
|---|---|---|
| PV #102817 | `InitialValue`（由 3 个描述符 #94119/#94674/#94121 的 `LocalVariables[0]` 及 3 个 call 的 `NamedParams.parShotOnGround` 引用） | #103335 |
| PV #102823 | `InitialValue`（同 3 描述符 `LocalVariables[6]` 及同 3 调用的 `NamedParams.parImpactOnGround` 引用） | #103335 |
| TActionCall #102835 | `NamedParams.parTirPhysic` 与 `parTirTendu`（2 条） | #103335 |
| TActionCall #103352 | `NamedParams.parTirPhysic` 与 `parTirTendu`（2 条） | #103335 |
| TActionCall #102842 | `NamedParams.parTirPhysic` 与 `parTirTendu`（2 条） | #103335 |

三个调用（tag1/tag2/tag3）就是 3 个开火动作调用，全部 **True/True**：

- #102835 — `FX_Dest01_Batiment_Base_33_100_Call`（tag1）
- #103352 — `FX_Prod_Batiment_Base_Gyro_Call`（tag2）
- #102842 — `FX_Dest01_Batiment_Base_66_100_Call`（tag3）

T-34 的 11 个可达 `TActionCall` 里只有这 3 个带布尔常量；T-34 的 `parShotOnGround`/`parImpactOnGround` 两个 bool 变量默认值均为 True。**不是** #106674。

> 浅层 [03-visual.md](../03-visual.md) 第 212 行已提到「`parTirPhysic`/`parTirTendu`/`parImpactOnGround` 共用 `TConstantBool #103335=True`」；本次补上 `parShotOnGround`（经 #102817）并列出 8 条直接引用。

---

## 5. 社区 / 工具书证据与语义边界

- **WGRD Mod Toolkit `parameters/effects.md` 第 55–61 行**（[本地](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md) / [发布页](https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/effects/)）：`parTirPhysic`, `parTirTendu` = **"Physical/flat trajectory choices for the effect"**。这是对这两个效果参数唯一的直接社区说明，**没有给 True/False 的方向**，也没提类名。
- **同工具 `parameters/weapons.md` 第 91 行**：`FX_vitesse_de_depart`、`FX_frottement`、`FX_tir_tendu`、`FX_tir_sans_physic` 控制视觉弹体运动/阻力/弹道。这些是 **`TAmmunition` 层的 Bool/数值字段**，不是 `parTirTendu`/`parTirPhysic`，不要混（[weapons.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md)）。
- **rd_mod 的旁证**：`missile.md` 第 881–945 行记录 `FX_tir_sans_physic=True` 让引擎跳过物理解算走直线解（**弹药字段**）；`ztz100-smoke-analysis/NOTES.md` 第 28 行称保留 `FX_tir_tendu=True` 直飞。它们能帮助理解「物理/平直」两个词，但**不是本类 `parTirPhysic`/`parTirTendu` 的直接证据**。
- **`TBombHappening` 深档第 225–235 行的成组观察**：`parTirTendu=True` 的 13 个 bomb 调用多配 `parFluidFriction=0.01` + `parInitialSpeed=120000/180000`；`parTirTendu=空` 的 21 个多配 `0.15–0.45` + `30000`。像「直射/抛物线」两组，但**True 对应哪边未测**，不能外推。
- **WGRD Mod Toolkit `values-and-ownership.md` 第 30–34 行**：Unset 与 zero/false/empty text 不同、fallback 依字段。这是 §2.3「空=False」推断的反方提醒，必须保留。
- **WRG-Patcher `GraphEquivalence.h` 第 74–100 行**：CopySafe 白名单列了 `TConstantBool`（与 `TActionCall`、`TPinnableValue`、`TConstantFloat`、`TConstantInteger` 同列）；并要求对象不含 `DescriptorId`（本类没有）。
- **web_search**：`"parTirPhysic" "parTirTendu" Wargame Red Dragon`、`"TConstantBool" Wargame Red Dragon NDF`、`"parTirTendu" Wargame effect` 没有字段级结果；只有 Wikipedia、ModDB、WGRD Mod Manager、[TK3600 modding wiki 的 cheat sheet](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（抓取后也没有 `TConstantBool` / `parTir` 条目）。

---

## 6. 怎么用 / 怎么改（编辑器与拼装）

### 6.1 先找槽位

- 直接布尔参：`TActionCall.NamedParams` 的 `parTirPhysic` / `parTirTendu` → `TConstantBool`。
- 变量默认值：`TPinnableValue.InitialValue`（`ExpectedType=bool`）→ `TConstantBool`；真实原版变量名是 `parShotOnGround`（#102817/#112704）与 `parImpactOnGround`（#102823）。
- **不是** `parShotOnGround`/`parImpactOnGround` 直接放 `TConstantBool`：原版 188 个调用里这两个键都指 `TPinnableValue`。

### 6.2 改引用，不改共享值

- True → **#103335**；False / 空 → **#106674**。
- 先**整链克隆**（`TActionCall` → 父 `TActionDescriptorLaunchEffetOnSousMobile` → `TSequencingActionHappening` → 模板 `Actions` 键；只 clone `TActionCall` 会留下原 descriptor 仍指旧调用），再改副本的 `NamedParams`。
- `NamedParams` 是 `MapList`，`unit_editor` 的 `set` 必须**整表写回**（`json:{"$map":[[{"$str":"parPower"},{"$ref":"..."}],...]}`），不能按 key 单 set。
- 不要 `set tconstantbool_103335 Value false`：它被 177 个调用 + 2 个 PV 共用；反向闭包 15,729 对象、2,022 个 `TUniteAuSolDescriptor`。
- 不要给 #106674 补 `Value` / 不要 `set` 它：会被 70 个调用 + 1 个 PV 共用，同样会波及 1,256 个单位。
- 改 PV 默认值要先克隆 PV，再改 `InitialValue`，并把引用 PV 的描述符/调用一起克隆重指。#102817/#102823 各被 580 处引用。

### 6.3 在 `data/editor/project.json` 里

当前项目：206 个 modules，只有 **1 个 `TConstantBool` 模块 `tconstantbool_103335 {Value: true}`**；它被 8 处引用（2 个 PV #102817/#102823 + 3 个调用 #102835/#103352/#102842 的两键）；**没有 #106674**；units 只有 `Unit_T34_85M`。

```powershell
# 看项目里现有的布尔常量
python core\unit_editor.py list --modules --class TConstantBool

# 建一个 0 属性的空对象（结构等价于 #106674）—— 不给 --prop
python core\unit_editor.py new-module TConstantBool --id tconstantbool_false

# 克隆 True 常量（会带上 Value=true）
python core\unit_editor.py clone-module tconstantbool_103335 --id tconstantbool_true_v2

# 要显式 false（原版无样本，先按 T-CB-02 测）
python core\unit_editor.py new-module TConstantBool --id tconstantbool_false_explicit --prop Value=false
```

新建/克隆模块**不会**自动改任何引用。要把某个克隆调用的 `NamedParams.parTirTendu` 改指 `@tconstantbool_false`，请用整表写回（`set <call> NamedParams 'json:{"$map":[...]}'`），并把该调用接回克隆的父描述符。

### 6.4 与编辑器的关系

`/unit` 模块页若把 `TConstantBool` 当子模块显示，应该把它标成**共享常量叶子**：没有子模块，只有 `Value` 一个可编辑属性；改 `Value` 的影响是全局的，页面应引导“克隆引用者 + 指到另一个值”，而不是直接改共享对象。

---

## 7. 坑（TL;DR）

1. **全库只有 2 个 TConstantBool，没有显式 False**。全库 27,123 个显式 Bool 属性值全为 True；需要 False 先指 `#106674`。别把空对象当坏引用删掉，也别给它补 Value。
2. **共享巨大**：#103335 297 条入边 / 179 owner → 2,022 个单位；#106674 82 条 / 71 owner → 1,256 个单位。不要原地改 `Value`。
3. 三个空对象别混：`#160 TConstantInteger`（38）、`#194 TConstantFloat`（19）、`#106674 TConstantBool`（82）。类型不同、对象不同。
4. NamedParams 里只有 `parTirPhysic` / `parTirTendu` 是直接 TConstantBool；`parShotOnGround` / `parImpactOnGround` 走 PV #102817/#102823，不在 NamedParams 直接放常量。
5. 同调用两键常共指 #103335（118 个真/真调用，如 T-34 #102835）；只改一维语义时要克隆后分别改。
6. 188 个 TActionCall vs 358 个 13 参描述符用途：两个口径，别混（175/13、120/68 vs 340/18、236/122）。
7. 别按名字猜 True 的方向：Toolkit 只说 "Physical/flat trajectory choices"；数据里 `parTirTendu=True` 组多配低摩擦/高初速，是相关不是因果。
8. 2 个反向组合 #109276 / #113307 是空/True；别当 bug 批量“修成” True/True。
9. 编辑器项目只含 `tconstantbool_103335`；`clone-module` 它只得到 True；要 False 新建空 TConstantBool 或导入 #106674。
10. 原版 CNDF 从无显式 Bool False；`set ... Value false` 解析器能读，但写回/引擎是否接受未测（T-CB-02）。
11. 「空=False」是全库推断，不是实测；《Value controls》Unset≠false 仍要留意。
12. `FX_tir_tendu` / `FX_tir_sans_physic` 是 `TAmmunition` 的 Bool 字段，不是本类的 `parTirTendu` / `parTirPhysic`。

---

## 8. 证据与来源（摘要）

- **数据**：`data/ndf/everything.ndfbin` —— 2 个实例（class_id 231）、1 个属性（prop_id 1408）；#103335 True / #106674 0 属性；379 条入边 / 191 个直接 owner；0 出引用、2/2 非 top；T-34 BFS 295 对象只达 #103335；全库 27,123 个 Bool 属性值全 True、27 个 0 属性对象。全部计数由本次只读 Python 重算（`core/ndf.py`）；对象原始字节见 §2.2。
- **Schema / 语法**：`data/reports/schema_reference.json`（objects=2, Value Bool used=1/2, fill=0.5）；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) 第 483 行；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.2–1.3；[03-visual.md](../03-visual.md) 第 210–212、240–241 行；[00-overview.md](../00-overview.md) 第 3–5、60 行。
- **同类深档**：[TActionCall.md](TActionCall.md)（376 / 188 调用两键、空常量的提示）、[TActionDescriptorLaunchEffetOnSousMobile.md](TActionDescriptorLaunchEffetOnSousMobile.md)（358 描述符 / 340·18 / 236·122）、[TPinnableValue.md](TPinnableValue.md)（3 个 bool 初值 / #112704）、[TBombHappening.md](TBombHappening.md)（True/空 与 friction/speed 的成组观察）、[TConstantFloat.md](TConstantFloat.md) / [TConstantInteger.md](TConstantInteger.md)（同族）、[TIntrinsicCall_2Param.md](TIntrinsicCall_2Param.md)（不引用本类）。
- **社区**：[effects.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md) 第 53–61 行（[发布页](https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/effects/)）；[weapons.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md) 第 91 行；[values-and-ownership.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md) 第 30–34 行；WRG-Patcher `GraphEquivalence.h` 第 74–100 行；rd_mod `missile.md` 第 576、881–945 行（弹药层 Bool，类比）。
- **工具**：`data/editor/project.json`；`core/unit_editor.py`；`core/ndf.py`。
- **未找到**：web_search / TK3600 wiki 里没有字段级的 TConstantBool / parTir 文档（只找到通用模组资料）。

完整来源（22 条）与逐条证据（17 条）见同目录的 [TConstantBool.json](../../../data/modules/deep/TConstantBool.json)。

---

## 9. 实验规格（全部 `not_run`，交 lead 统一测试通道）

| id | 要测什么 | 做法（独立克隆，不改共享对象） | 判据 / 预期 |
|---|---|---|---|
| **T-CB-01** | 空 #106674 是否 = False | 克隆 T-34 tag1 全链（#19914→#28611→#41578→#53658→#59858→#81182→#94119→#102835）。A 保持 True/True；B 只把副本的 parTirTendu 改指 #106674；C 两键都指 #106674；D 把 B 的 #106674 换成一个 `Value=false` 的新 TConstantBool。慢放比较。 | 若 B≡D≠A、C 与 B 同向 → 空 #106674 = False；若 D 报错/不等价 → 空不是普通 False。 |
| **T-CB-02** | 显式 `Value=false` 的写回/引擎合法性 | 独立项目副本：`new-module TConstantBool --id tconstantbool_false --prop Value=false`；另 `new-module TConstantBool --id tconstantbool_empty`（无 prop）。检查 project.json、CNDF 写回解析（1408 Bool 值 0 还是属性省略）、再接入 T-CB-01 的 B 链。 | 原版 0 样本；看写回器是否省略 false、引擎是否接受并与空同效。 |
| **T-CB-03** | `parTirPhysic` / `parTirTendu` 四组合语义 | 选可观察的开火调用（建议 #100767 `SFX_Tir_CanonAP_5_Instant_04_LR`，原 True/空；或 `FX_Tir_ObusAP` / `FX_Tir_Rocket_Mk82`），整链克隆，做 (True,True)、(True,空)、(空,True)、(空,空) 四组，其余全同。慢放弹道/命中/消失时间。 | effects.md 只说 "Physical/flat trajectory choices"；观察哪键控制弧线/平直、同真是否叠加。 |
| **T-CB-04** | PV #112704 的空 `parShotOnGround` | 克隆 #112328（FX_Tir_Rocket_Katyusha；…→#94153 SAM_9M336）所在链；副本 parShotOnGround 改指 #102817(True)，或克隆 PV 的 InitialValue 改 #103335；对照原版空。看发射特效是否贴地/离地。 | 若空=False，改 True 应有可见变化；若空只是未设置，可能回退默认。 |
| **T-CB-05** | `unit_editor` 克隆/新建路径（纯数据） | 在项目副本验证 clone tconstantbool_103335 得 Value=true；new-module 空 TConstantBool 得 0 prop；把克隆 call 的 NamedParams.parTirTendu 指向它们，检查 JSON/引用计数/`unit_editor check`。 | 0 属性 TConstantBool 应被接受（#106674 同形），能引用，check 无错。 |
| **T-CB-06** | 2 个反向组合调用的可触发性 | 跟踪 #109276（top #99034，FX_Tir_Bushmaster）与 #113307（top #113303 等，FX_Tir_Rocket_MLRS）的运行入口（不在 T-34 BFS）；若能触发，克隆后把 parTirPhysic 改回 #103335 比较。 | 确认它们是否刻意设置、是否只是特殊动作。 |

---

## 10. 未决问题

1. 空 `#106674` 是否真的等价 False？（全库 Bool 只存 True、稀疏实例只写覆盖默认、原版拿它当 parTirTendu/parShotOnGround 的假端都是强证据；但未实测，Toolkit 还说 Unset≠false。）
2. 显式 `Value=False` 能否写、能否被引擎当 False、是否会被写回器省略（T-CB-02）。
3. `parTirPhysic` / `parTirTendu` 的精确语义、True 到底对应哪边、同真/同假行为、是否有优先级（T-CB-03）。
4. `parTirTendu=True` ↔ 低摩擦/高初速、空 ↔ 高摩擦/低初速的成组相关是因果还是作者约定？单独改一项是否无效。
5. 两个反向组合调用（#109276、#113307）是刻意设置还是遗留异常；它们挂 top `TSequencingActionHappening`，运行时如何被使用未知。
6. 同一 Action `FX_Dest01_Batiment_Base_33_100_Call` 既有 19 个 True/True 调用又有 11 个 空/空 调用（后者 parPower 4.0、friction 空 #194、初速/等待不同）：空/空 是否只是一种更重的变体？
7. `TConstantBool` 是否继承 Evaluable：`re_rtti.txt` 无符号；目前只靠槽位与无出引用推断。
8. `TEugBBoolean #125788`（Value=True、top、0 入/出引用）与 TConstantBool 的关系/用途；是否也是表达式字面量、能否互换。
9. 其它 NDF（`ndfscripting.ndfbin` / gamefx）是否有额外 TConstantBool 或引用；本档案只统计 `data/ndf/everything.ndfbin`。
10. TPinnableValue #112704（ExpectedType=bool、InitialValue=空）运行时是否回退到 bool 默认 False 而非“未设置”（T-CB-04）。
11. 「全库 Bool 只存 True」是本版本（project meta schema `wargame-rd-131544`）的序列化约定还是全系列通用。
12. NamedParams 里是否只可能有 parTirPhysic / parTirTendu 两个 bool 直连键；其它布尔参数是否只能走 PV/TAlias。
13. `TAmmunition.FX_tir_tendu` / `FX_tir_sans_physic` 与 effect 的 `parTirTendu` / `parTirPhysic` 是否同源或可类比（前者有 rd_mod 反汇编线索，后者没有）。
14. `TModuleSelectorCondition_ParamEquals_Boolean #108459` 只有 `ParamId=23`（Integer 变体有 `ParamValue`）：布尔比较是否恒为 True / 缺失即 false？与本类无引用关系，但同属 Bool 语义。

---

## 附录 A · 2 个实例全表

| # | class_id | props | 值 | 入边 | owner |
|---:|---:|---|---|---:|---:|
| 103335 | 231 | `Value` (1408, Bool) | True | 297 | 179 |
| 106674 | 231 | （无属性，0 个） | ∅（推断 False） | 82 | 71 |

## 附录 B · 188 个 TActionCall 的 Action 分布（按 bool 组合）

**(True, True) — 118 个 / 10 种 Action**

| Action | 调用数 |
|---|---:|
| FX_Prod_Batiment_Base_Smoke_100_Call | 40 |
| FX_Prod_Batiment_Base_Gyro_Call | 28 |
| FX_Dest01_Batiment_Base_33_100_Call | 19 |
| FX_Dest01_Batiment_Base_66_100_Call | 11 |
| SFX_Tir_CanonAP_3_Instant_04_LR | 9 |
| MultiRenderTypeMaterialPack_Damage | 4 |
| SFX_Tir_CanonAP_3_Instant_03_LR | 2 |
| SFX_Tir_CanonAP_5_Instant_01_LR | 2 |
| SFX_Tir_CanonAP_5_Instant_02_LR | 2 |
| Fx_Flare | 1 |

**(True, 空) — 57 个 / 24 种 Action**

| Action | 调用数 |
|---|---:|
| FX_Dest01_Batiment_Base_00_100_Call | 23 |
| FX_Capture_Batiment_Base_Gyro_Call | 7 |
| FX_Binder_Avion_Reacteur_Smoky | 2 |
| FX_Capture_Batiment_Base_Circle_Call | 2 |
| FX_Tir_Rocket_Mk82 | 2 |
| FX_Tir_Rocket_Rockeye | 2 |
| FX_Tir_Rocket_Zuni | 2 |
| FX_Binder_Avion_Reacteur | 1 |
| FX_Binder_Avion_Vortex | 1 |
| FX_Binder_Chaleur | 1 |
| FX_Binder_Rotor | 1 |
| FX_Tir_Artillerie | 1 |
| FX_Tir_Bullet_SFX | 1 |
| FX_Tir_ObusAP | 1 |
| FX_Tir_Rocket_BL755_Cluster | 1 |
| FX_Tir_Rocket_FFAR_70 | 1 |
| FX_Tir_Rocket_Hydra_70 | 1 |
| FX_Tir_Rocket_Mk77 | 1 |
| FX_Tir_Rocket_Mk83 | 1 |
| FX_Tir_Rocket_S13_122 | 1 |
| FX_Tir_Rocket_S24 | 1 |
| FX_Tir_mitrailleuse | 1 |
| SFX_Tir_CanonAP_3_Instant_04_LR | 1 |
| SFX_Tir_CanonAP_5_Instant_04_LR | 1 |

**(空, 空) — 11 个 / 1 种 Action**：`FX_Dest01_Batiment_Base_33_100_Call` ×11

**(空, True) — 2 个**：`FX_Tir_Bushmaster`（#109276）、`FX_Tir_Rocket_MLRS`（#113307）
