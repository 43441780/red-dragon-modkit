# TModernWarfareUnitDescriptorResource · 现代战争单位描述符资源（深度档案）

> 类名 `TModernWarfareUnitDescriptorResource` · class_id **271** · **1 个实例** · **32 个声明属性**（全部 32/32 填充） · `top=True` · EXPR 导出 **`$/GFX/Everything/WargameUnitDescriptorResource`**
> 状态 **needs_test**（静态/数据全部复核；引擎在哪个界面、用什么上下文值消费它未测） · 作者 `deep-unitdescriptorresource` · 2026-12-22
> 对应 JSON：[data/modules/deep/TModernWarfareUnitDescriptorResource.json](../../../data/modules/deep/TModernWarfareUnitDescriptorResource.json)

**一句话**：它是现代战争/单位卡 UI 的 **top-level `TSingleton` 求值资源**——唯一实例 `#113877` 里装了 14 个 Evaluable 根（5 个 `TFunctionCall` + 9 个直连 `TIntrinsicCall_3Param` ifte 树）、4 个「假系数」、12 个本地化格式串和 2 张 token→0–4 色索引表；没有 NDF 对象引用它，但它是 `top=True` 的导出资源。

**目录**

- [0. 结论速览](#0-结论速览)
- [1. 它做什么](#1-它做什么)
- [2. 全部 32 个声明属性](#2-全部-32-个声明属性)
- [3. 唯一实例与分布](#3-唯一实例与分布)
- [4. 引用关系与共享](#4-引用关系与共享)
- [5. 典型样本](#5-典型样本)
- [6. 怎么用 / 怎么改](#6-怎么用--怎么改)
- [7. 坑（TL;DR）](#7-坑tldr)
- [8. 证据与来源](#8-证据与来源)
- [9. 实验规格（全部 not_run）](#9-实验规格全部-not_run)
- [10. 未决问题](#10-未决问题)
- [附录 A · 关键对象速查](#附录-a--关键对象速查)
- [附录 B · IMPR 解码表（E-004）](#附录-b--impr-解码表e-004)
- [附录 C · 复现](#附录-c--复现)

---

## 0. 结论速览

| 问题 | 结论 | 证据强度 |
|---|---|---|
| 它是什么 | `TModernWarfareUnitDescriptorResource@IA@Eugen` 的 `TSingleton`；单位卡/单位信息 UI 的求值 + 格式串 + token→色索引资源（`rd_mod` 注释称 HUD lookup expression trees） | RTTI + EXPR + 结构，强；具体界面为推断 |
| 有多少 | **1 个**：`#113877`；class_id 271；top=True；32/32 属性；object offset 17309526 | 全量重解析，确定 |
| 32 个字段 | 14 `ObjectReference` + 4 `Float32` + 12 `LocalisationHash` + 2 `MapList` | schema + data，确定 |
| 14 个求值根 | 5 个 `TFunctionCall`（Range/Accuracy/AmmoCapacity/Speed/FuelCapacity）+ 9 个直连 `TIntrinsicCall_3Param` | 数据，确定 |
| 闭包 | **374 对象 / 13 类 / 650 条引用边** | BFS，确定 |
| 入边 | **0**（全库 126,019 对象遍历） | 确定 |
| 直接出边 | 14 条 OREF；14 个目标入度全 =1（只被 `#113877` 引用） | 确定 |
| 导出 | EXPR `$/GFX/Everything/WargameUnitDescriptorResource`（全库唯一） | EXPR 解析，确定 |
| T-34-85M / `/unit` | T-34 闭包 295 对象 **0 命中**；project.json 0；`/unit` 模块页不可见；TableStore others 可见（count=1） | BFS + 文件，确定 |
| 运行时消费 | 引擎何时/从哪填 par* 上下文、fake factor 与 MapList 谁读：**未测** | needs_test |

---

## 1. 它做什么

### 1.1 身份：top-level 单例，不是模块

- `re_rtti.txt:8767–8768` 有 `.?AVTModernWarfareUnitDescriptorResource@IA@Eugen@@` 与 `.?AV?$TSingleton@VTModernWarfareUnitDescriptorResource@IA@Eugen@@$0A@@Meta@Eugen@@` → 它是 `Eugen::IA` 命名空间的 **TSingleton**。
- 全库仅 1 个实例 `#113877`，`class_id` = 271，`top=True`；**没有任何对象**（ObjectReference/List/MapList/Map 全扫）指向它。
- 唯一导出路径：EXPR `$/GFX/Everything/WargameUnitDescriptorResource`（`#113877`）。
- 因为它有 top-level + EXPR + TSingleton 三重特征，合理推断**引擎按资源名/单例取用**；但这只是推断（没有直接调用点、没有动态验证）。
- 它 **不是**单位模块：`assemble_model.py` 没有 Evaluable/表达式操作；T-34-85M `#19914` 的 295 对象闭包 0 命中；`data/editor/project.json` 0 命中。只在通用表编辑器（TableStore others）和只读 NDF 解析里看得到。

### 1.2 32 个属性就是 6 组

| 组 | 字段数 | 返回 | 字段 |
|---|---:|---|---|
| 色索引求值器 | 7 | Int 0–4 | RangeIndexColor、AccuracyAndHEAPPowerAndArmorIndexColor、AmmoCapacityIndexColor、SpeedIndexColor、AutonomyIndexColor、FuelCapacityIndexColor、LogisticCapacityIndexColor |
| 数值求值器 | 2 | Float | Accuracy、Speed |
| 评级 token 求值器 | 5 | LocalisationHash token | SizeToken、ECMToken、StabilizerToken、OpticsToken、SealthToken |
| 假系数 | 4 | Float32 | RateOfFireHowitzerFakeFactor、SpeedFakeFactorVehicle/Infantry/Air |
| 格式 token | 12 | LocalisationHash | NAToken、SpeedKmPerHToken、SpeedKnotToken、ArmorsToken、MToken、KmToken、LiterToken、ROFToken、MissilesToken、RocketsToken、RoundsToken、BombsToken |
| token→色索引表 | 2 | MapList<LHASH,UInt32> | MapStabilizerAndOpticsTokenToIndexColor、MapSealthTokenToIndexColor |

> ⚠ `*Evaluable` 共 14 个，但**只有 5 个是 `TFunctionCall`**；另 9 个直接是 `TIntrinsicCall_3Param`（无 `Function` 字段）。

### 1.3 数据流（按字段名/结构/rd_mod 注释的强推断）

```text
                      ┌─ 5 个 TFunctionCall ── Function→TFunctionDeclaration.Params/Code
上下文 par* 值 ───────┤      RangeIndexColor / Accuracy / AmmoCapacityIndexColor / Speed / FuelCapacityIndexColor
（来自引擎）          ├─ 9 个 TIntrinsicCall_3Param（ifte 树）── 直接读 getter
                      │      AccuracyAndHEAP… / Size / ECM / SpeedIndexColor / Stabilizer / Optics / Sealth / Autonomy / LogisticCapacity
                      │
                      ├─ 输出 0–4 色索引（7 个）→ UI 色条
                      ├─ 输出 Float（Accuracy、Speed）→ 数字行
                      └─ 输出 TConstantLocalisationToken 的 hash（5 个）→ 文案 / MapList → 色索引
12 个 LHASH 字段：%1 km/h、%1 kt、%1 m、%1 km、%1 L、%1/min、%1 rounds、…（格式串）
4 个 Float32：0.66 / 2.0 / 3.0 / 2.0（fake factor，NDF 内 0 引用）
```

- 22 个 `TGetFromContext_*` getter 读上下文键：17 个 Float、3 个 String、2 个 I32（`parCapacity`、`parNumber`）。**整个闭包里没有任何加载/写入上下文的代码**——值由引擎在求值时提供。
- `par*` 键大多是单位属性名（parRange、parSpeed、parAutonomy…），量纲只能从阈值反推（见 §5 / §10）。
- 同批 top-level 单例 `TModernWarfareUnitRatioDescriptor #115160` 的 `SizeColorStep=[-0.1,-0.05,0,0.05,0.1]`、`OptiqueSolColorStep=[40,60,80,120,170,220]`、`DiscretionColorStep=[0.5,1,1.5,2,2.5,3]` 与本类 Size/Optics 阈值逐值吻合、DiscretionColorStep 包含 Sealth 的全部 1..3 阈值（多一个 0.5）——强烈提示同一套单位卡 UI 色阶系统；**两者没有 NDF 引用**，只是旁证。

### 1.4 它不是什么

- **不是单位模块**（不进 Modules，0 入边；/unit 与 T-34 都看不到）。
- **不是单位属性表**：32 个字段里没有 Name/Category/Cost；它只算 UI 显示用的评级/数值/格式。
- **不是 TFunctionCall**：9 个 `*Evaluable` 字段直接就是 3Param；不要找 `.Function`。
- **不是 374 对象的“全部都是本类”**：只有 1 个实例是它；其余 373 个是求值辅助对象（详见 §4）。
- **不是 TRAN 枚举**：闭包里 266 个 `0x09+0xAAAAAAAA` 字段是 **IMPR import**（E-001/E-004），不是 TRAN 下标。

---

## 2. 全部 32 个声明属性

以下按 NDF 声明顺序（`prop_id` 1544–1575，= EXE 属性名顺序）。每行另有 EXE 中 C++ 实例字段 offset（见 §8.2）。

### 2.1 总表

| # | 属性 | 类型 | prop_id | EXE offset | 一句话 |
|---:|---|---|---:|---:|---|
| 1 | `RangeIndexColorEvaluable` | ObjectReference | 1544 | 0x1c | → TFunctionCall #113878；按弹种/射程 0–4 |
| 2 | `AccuracyEvaluable` | ObjectReference | 1545 | 0x28 | → TFunctionCall #113879；命中率 Float |
| 3 | `AccuracyAndHEAPPowerAndArmorIndexColorEvaluable` | ObjectReference | 1546 | 0x34 | 直连 3Param #113880；parNumber 0–4 |
| 4 | `RateOfFireHowitzerFakeFactor` | Float32 | 1547 | 0x40 | 0.66（NDF 0 引用） |
| 5 | `AmmoCapacityIndexColorEvaluable` | ObjectReference | 1548 | 0x44 | → TFunctionCall #113881；按弹种/备弹 0–4 |
| 6 | `SizeTokenEvaluable` | ObjectReference | 1549 | 0x50 | 直连 3Param #113882；Size token |
| 7 | `ECMTokenEvaluable` | ObjectReference | 1550 | 0x5c | 直连 3Param #113883；ECM token |
| 8 | `SpeedFakeFactorVehicle` | Float32 | 1551 | 0x68 | 2.0 |
| 9 | `SpeedFakeFactorInfantry` | Float32 | 1552 | 0x6c | 3.0 |
| 10 | `SpeedFakeFactorAir` | Float32 | 1553 | 0x70 | 2.0 |
| 11 | `SpeedEvaluable` | ObjectReference | 1554 | 0x74 | → TFunctionCall #113884；速度 Float |
| 12 | `SpeedIndexColorEvaluable` | ObjectReference | 1555 | 0x80 | 直连 3Param #113885；parSpeed 0–4 |
| 13 | `MapStabilizerAndOpticsTokenToIndexColor` | MapList | 1556 | 0x8c | 7 项 token→色索引 |
| 14 | `MapSealthTokenToIndexColor` | MapList | 1557 | 0x94 | 5 项 token→色索引 |
| 15 | `StabilizerTokenEvaluable` | ObjectReference | 1558 | 0x9c | 直连 3Param #113886；Stabilizer token |
| 16 | `OpticsTokenEvaluable` | ObjectReference | 1559 | 0xa8 | 直连 3Param #113887；Optics token |
| 17 | `SealthTokenEvaluable` | ObjectReference | 1560 | 0xb4 | 直连 3Param #113888；Stealth token（原拼写 Sealth） |
| 18 | `AutonomyIndexColorEvaluable` | ObjectReference | 1561 | 0xc0 | 直连 3Param #113889；parAutonomy 0–4 |
| 19 | `FuelCapacityIndexColorEvaluable` | ObjectReference | 1562 | 0xcc | → TFunctionCall #113890；燃料比 4–0 |
| 20 | `LogisticCapacityIndexColorEvaluable` | ObjectReference | 1563 | 0xd8 | 直连 3Param #113891；parLogisticCapacity 0–4 |
| 21 | `NAToken` | LocalisationHash | 1564 | 0xe8 | 1547 → `N/A` |
| 22 | `SpeedKmPerHToken` | LocalisationHash | 1565 | 0xf0 | 493417422 → `%1 km/h` (SPEED) |
| 23 | `SpeedKnotToken` | LocalisationHash | 1566 | 0xf8 | 129346416825118 → `%1 kt` (SPEED_BT) |
| 24 | `ArmorsToken` | LocalisationHash | 1567 | 0x100 | 12287055645 → `Front %1/Side %2/Rear %3/Top %4` |
| 25 | `MToken` | LocalisationHash | 1568 | 0x108 | 1936363682135 → `%1 m` (RANGE_M) |
| 26 | `KmToken` | LocalisationHash | 1569 | 0x110 | 123927275656535 → `%1 km` (RANGE_KM) |
| 27 | `LiterToken` | LocalisationHash | 1570 | 0x118 | 374203356 → `%1 L` |
| 28 | `ROFToken` | LocalisationHash | 1571 | 0x120 | 116304 → `%1/min` |
| 29 | `MissilesToken` | LocalisationHash | 1572 | 0x128 | 102492369937373 → `%1 missiles` |
| 30 | `RocketsToken` | LocalisationHash | 1573 | 0x130 | 1951212566429 → `%1 rockets` |
| 31 | `RoundsToken` | LocalisationHash | 1574 | 0x138 | 30492427165 → `%1 rounds` |
| 32 | `BombsToken` | LocalisationHash | 1575 | 0x140 | 207975197 → `%1 bombs` |

> `schema_reference.json` 里 32 条全部 `used=1 total=1 fill=1.0`；32/32 实际存在。各字段的完整 meaning / typical / edit_tip 见 JSON 的 `key_fields`。

### 2.2 7 个 0–4 色索引求值器

#### RangeIndexColorEvaluable → #113878 → RangeIndexColorEvaluator (#113894, Code #113930)

`[String parAmmoType, Float parRange]`。9 个弹种字符串比较（8 支，Canon|Autocannon 合并为 1 支）+ else 0；每支 `(parRange>=0 & parRange<T0) → 0`，然后 `<T1→1`、`<T2→2`、`<T3→3`、else→4：

| parAmmoType | T0 | T1 | T2 | T3 |
|---|---:|---:|---:|---:|
| ATGM | 6500 | 7000 | 7500 | 8000 |
| SAM | 7000 | 8000 | 9000 | 10000 |
| Canon \| Autocannon | 4000 | 4500 | 5000 | 5500 |
| Artillery | 30000 | 80000 | 100000 | 120000 |
| Grenade | 500 | 700 | 900 | 1200 |
| Bullet | 1000 | 2000 | 3000 | 5000 |
| LAW | 1000 | 1500 | 2000 | 2500 |
| Rocket | 1000 | 2000 | 3000 | 4000 |
| 其它/未知 | → **0** | | | |

阈值对象 id（T0→T3，TConstantFloat）：ATGM `112738/114110/114132/114133`；SAM `114110/114133/114154/114109`；Canon|Autocannon `114156/114157/114068/114199`；Artillery `109755/114180/113301/108769`；Grenade `114019/114201/114105/114225`；Bullet `109/114216/114226/114068`；LAW `109/114227/114216/114232`；Rocket `109/114216/114226/114156`。ATGM 首阈值比较节点 `#114071`（`parRange < #112738`）。

#### AmmoCapacityIndexColorEvaluable → #113881 → AmmoCapacityIndexColorEvaluator (#113904, Code #113940)

`[String parAmmoType, I32 parCapacity]`：

| parAmmoType | T0 | T1 | T2 | T3 |
|---|---:|---:|---:|---:|
| ATGM \| SAM | 2 | 4 | 6 | 8 |
| Canon | 10 | 20 | 30 | 40 |
| Artillery | 10 | 20 | 30 | 40 |
| Autocannon | 500 | 1000 | 2000 | 3000 |
| Grenade | 3 | 4 | 5 | 6 |
| Bullet | 500 | 1000 | 1500 | 2000 |
| LAW | 3 | 4 | 5 | 6 |
| Rocket | 3 | 4 | 5 | 6 |
| 其它/未知 | → **0** | | | |

Canon 与 Artillery 共用一组阈值常量；Grenade/LAW/Rocket 共用一组；ATGM|SAM 共用一个分支（`Or`）。阈值节点 id（T0→T3）：ATGM|SAM `95/106211/106537/106448`；Canon、Artillery `114145/114035/114169/114192`；Autocannon `114171/114172/114193/114211`；Grenade、LAW、Rocket `178/106211/184/106537`；Bullet `114171/114172/106580/114193`。

#### AccuracyAndHEAPPowerAndArmorIndexColorEvaluable → #113880（直连 3Param）

`IF(parNumber>=0 & parNumber<3){0} ELSE IF(<5){1} ELSE IF(<7){2} ELSE IF(<9){3} ELSE {4}`

- 输入：`TGetFromContext_I32 #113985`（Name=SDN=`parNumber`），**不是 Float**。
- 阈值节点：`#178=3`、`#184=5`、`#106351=7`、`#114081=9`；下界/0 档用空 `#160`。
- 子树 19 对象（4 ifte、6 2Param、8 int 常量、1 I32 getter）。HEAP 的展开未确认（不是 NDF 符号）。

#### SpeedIndexColorEvaluable → #113885（直连 3Param）

`IF(parSpeed>=0 & <50){0} ELSE IF(<60){1} ELSE IF(<70){2} ELSE IF(<80){3} ELSE {4}`；阈值 `#114002=50`、`#114003=60`、`#114052=70`、`#114057=80`；0 的 `>=0` 用空 `#194`。

#### AutonomyIndexColorEvaluable → #113889（直连 3Param）

`IF(parAutonomy>=0 & <300){0} ELSE IF(<500){1} ELSE IF(<700){2} ELSE IF(<900){3} ELSE {4}`；阈值 `#114018=300`、`#114019=500`、`#114062=700`（int）、`#114105=900`。

#### FuelCapacityIndexColorEvaluable → #113890 → FuelCapacityIndexColorEvaluator (#113927, Code #113972)

`[Float parAutonomy, Float parFuelCapacity]`；`r = parFuelCapacity / parAutonomy`：

```text
r >= 0 & r < 1 → 4
r < 2          → 3
r < 3          → 2
r < 4          → 1
else           → 0
```

**反向档**（比值越高 → 色索引越低）。0..4 沿用共享 int 常量 `#160/#102/#95/#178/#106211`。子树 23 对象。

#### LogisticCapacityIndexColorEvaluable → #113891（直连 3Param）

`IF(parLogisticCapacity>=0 & <500){0} ELSE IF(<1000){1} ELSE IF(<5000){2} ELSE IF(<10000){3} ELSE {4}`；阈值 `#114019=500`、`#109=1000`、`#114068=5000`、`#114109=10000`。

### 2.3 2 个数值（Float）求值器

#### AccuracyEvaluable → #113879 → AccuracyEvaluator (#113899, Code #113933)

```text
IF(parAmmoType == 'Artillery') { parRange / (parDispersionAngle * 100000) }
ELSE                          { parHitProbability * 20 }
```

- EffectiveParams 槽位：`[0 String parAmmoType, 1 Float parHitProbability, 2 Float parRange, 3 Float parDispersionAngle]`——**parRange 在槽 2**。
- 常量：`#114080=100000`（TConstantInteger）、`#114035=20`（TConstantInteger）。
- 输出是 Float，**不是 0–4 色索引**。`HitProbability` 在 `TModernWarfareHitRollRule` 里是 0..1（106 个样本 min 0.05 / max 1.0）→ `×20` 得 0..20，推测是命中率评分而不是 0–100 百分比。

#### SpeedEvaluable → #113884 → SpeedEvaluator (#113913, Code #113951)

```text
(parSpeed / 26.0) / parSpeedFakeFactor
```

- EffectiveParams：`[0 Float parSpeed, 1 Float parSpeedFakeFactor]`；常量 `#114051=26.0`。
- 旁证：若 parSpeed 取 `TUniteAuSolDescriptor.VitesseCombat`（T-34-85M=2600）且 factor=2，得 `2600/26/2=50`（T-34 公开速度 50 km/h）；Leopard 2 3640→70；M1A1 3380→65。与 km/h 口径吻合（推断）。

### 2.4 5 个评级 token（返回 LocalisationHash）

| 字段/根 | getter | 阈值/条件 | 输出 token（us） |
|---|---|---|---|
| `SizeTokenEvaluable` #113882 | `parSize` #113942 | ≥0.10→Very big；≥0.05（且<0.10）→Big；>−0.05（且<0.05）→Medium；≤−0.05 且 >−0.10→Small；else→Very small | Very big/Big/Medium/Small/Very small |
| `ECMTokenEvaluable` #113883 | `parECM` #113946 | ≥−0.10→Bad；≥−0.20→Medium；≥−0.30→Good；≥−0.40→Very good；≥−0.50→Exceptional；else→Exceptional | Bad/Medium/Good/Very good/Exceptional |
| `StabilizerTokenEvaluable` #113886 | `parPourcentageTirDirectEnMouvement` #113958 与 `parStabilizer` #114006 | pct==0.05→None；否则 stab>2→Bad；≥1.25→Medium；≥1.15→Good；<1.15→Very good；else→Exceptional | None/Bad/Medium/Good/Very good/Exceptional（末尾不可达） |
| `OpticsTokenEvaluable` #113887 | **#114009**（Name=`parStabilizer`，SDN=`parOptics`） | ≥0 & <40→None；<60→Bad；<80→Poor；<120→Medium；<170→Good；<220→Very good；else→Exceptional | None/Bad/Poor/Medium/Good/Very good/Exceptional |
| `SealthTokenEvaluable` #113888 | `parSealth` #113965 | ==1→None；==1.5→Bad；==2→Good；==2.5→Very good；==3→Exceptional；else→Exceptional | None/Bad/Good/Very good/Exceptional（无 Medium/Poor） |

要点：

- 5 个都是**直接 `TIntrinsicCall_3Param`（ifte 链）**，从 `TFunctionCall` 之外读取 getter；子树对象数分别为 24 / 21 / 22 / 29 / 21。
- 输出是 12 个 `TConstantLocalisationToken` 的 LocalisationHash（见 §2.6 / `token_lookup`），不是裸字符串。
- **Stabilizer 的阈值方向是反的**：数值越大档越差（>2=Bad、1.15–1.25=Good、<1.15=Very good）。`pct==0.05` 是等值判断（float32）。
- **Optics 的 getter #114009 有唯一 Name/SDN 冲突**：Name=parStabilizer、SDN=parOptics。若引擎读 Name，Optics 实际读的是 stabilizer（疑似原版 bug）；若读 SDN 则真读 parOptics。未测前不要"统一"。

### 2.5 4 个 Float32 假系数

| 字段 | 值 | 说明 |
|---|---:|---|
| `RateOfFireHowitzerFakeFactor` | 0.6600000262260437 | 榴弹炮 ROF 的假系数；NDF 0 引用；推测引擎 UI 直接读 |
| `SpeedFakeFactorVehicle` | 2.0 | 车辆速度假系数；疑似填 `parSpeedFakeFactor` |
| `SpeedFakeFactorInfantry` | 3.0 | 步兵速度假系数 |
| `SpeedFakeFactorAir` | 2.0 | 空中速度假系数 |

四个都不在任何 NDF 表达式里（整个闭包的引用边不包含它们）。值可直接原位改（4 字节 float）。它们是否真被引擎读、读进哪，待测（udr_t02/t03）。

### 2.6 12 个格式 LocalisationHash（含 6-bit key 反解）

| 字段 | hash | 6-bit key | us 文案 |
|---|---:|---|---|
| NAToken | 1547 | `NA` | `N/A` |
| SpeedKmPerHToken | 493417422 | `SPEED` | `%1 km/h` |
| SpeedKnotToken | 129346416825118 | `SPEED_BT` | `%1 kt` |
| ArmorsToken | 12287055645 | `ARMORS` | `Front %1/Side %2/Rear %3/Top %4` |
| MToken | 1936363682135 | `RANGE_M` | `%1 m` |
| KmToken | 123927275656535 | `RANGE_KM` | `%1 km` |
| LiterToken | 374203356 | `LITER` | `%1 L` |
| ROFToken | 116304 | `ROF` | `%1/min` |
| MissilesToken | 102492369937373 | `MISSILES` | `%1 missiles` |
| RocketsToken | 1951212566429 | `ROCKETS` | `%1 rockets` |
| RoundsToken | 30492427165 | `ROUNDS` | `%1 rounds` |
| BombsToken | 207975197 | `BOMBS` | `%1 bombs` |

- 12 个 hash 都是 6-bit 编码的短 key（moddingSuite `Utils.cs:112–138`），本档解码后**逐值重编码 12/12 通过**。
- 12/12 在 11 个受支持语言（us/fr/ger/spa/ita/pol/ru/ukr/jpn/kor/tc）的 `pc\localisation\<lang>\localisation\interface_ingame.dic` 命中（us 从 `48574\ZZ_Win.dat` 层读出）；hash 1547 也出现在 `unites.dic`。
- 这些格式串 **NDF 内 0 引用**；尤其 `MToken`/`KmToken`/`ArmorsToken` 等不与数值 evaluator 直接相连。它们是与哪个显示行配套，只能从 key 名/格式推断（`ROF`↔RateOfFireHowitzerFakeFactor、`SPEED`↔Speed、`RANGE_*`↔Range…）。

### 2.7 2 个 token→色索引 MapList

**MapStabilizerAndOpticsTokenToIndexColor（7 项）**

| key hash | 6-bit key | → UInt32 |
|---:|---|---:|
| 6395407 | NONE | 0 |
| 49870 | BAD | 1 |
| 6919772 | POOR | 1 |
| 26196669142 | NORMAL | 2 |
| 4560462 | GOOD | 3 |
| 541431374 | VGOOD | 3 |
| 4072271 | EXCE | 4 |

**MapSealthTokenToIndexColor（5 项）**：`NONE→0, BAD→1, GOOD→2, VGOOD→3, EXCE→4`（无 POOR/NORMAL）。

- key 是 **LocalisationHash 标量**（与相应 `TConstantLocalisationToken.Value` 完全同值），value 是 **UInt32**，不是 OREF。
- 键集合恰好覆盖 Stabilizer/Optics 可能产出的 7 个 token、Sealth 的 5 个 token（静态检查）。
- 按字段名推断它们是"把 token 输出再映射成 0–4 颜色档"的表；但没有 NDF 引用可证，待测（udr_t05/t06）。

---

## 3. 唯一实例与分布

- **class_id 271**（`n.classes.index`）；全库 **1** 个实例：`#113877`（对象数组下标）。
- `top=True`；`len(props)=32`；`object offset=17309526`（`n.data` 绝对偏移）；prop_id 1544–1575 连续。
- 取值数量：14 OREF（14 个不同目标）、4 Float32、12 LocalisationHash、2 MapList（7 + 5 项）。
- **EXPR**：`$/GFX/Everything/WargameUnitDescriptorResource`（全库 15,874 个 EXPR slot 仅此 1 条该路径）。
- **pre-restore 对照**：`archive/builds/pre-restore/everything_live.ndfbin` 同为 126,019 对象 / 375 类；`#113877` 同 top、32 属性、同值同目标（两文件仅 1 字节大小差）。
- **T-34-85M #19914**：295 对象闭包，0 个本类；project.json 0 命中。
- **TableStore**.`tables()['others']`：`{id:'TModernWarfareUnitDescriptorResource', count:1, title:'现代战争单位描述符资源'}`。
- 全库 375 类里其它"DescriptorResource"类为 0；同族顶层 UI 类还有 `TModernWarfareUnitRatioDescriptor #115160`（无引用，见 §1.3）。

---

## 4. 引用关系与共享

### 4.1 出边与闭包

| 指标 | 值 |
|---|---:|
| 直接出边 | 14（全是 ObjectReference 字段） |
| 闭包对象 | 374 |
| 闭包类 | 13 |
| 闭包引用边 | 650 |
| 直接子节点入度 | 14/14 均 =1（只由 #113877 引用） |

闭包构成：

| 类 | 数量 |
|---|---:|
| TIntrinsicCall_2Param | 130 |
| TIntrinsicCall_3Param | 114（全是 ifte） |
| TConstantFloat | 46 |
| TConstantInteger | 21 |
| TGetFromContext_Float | 17 |
| TConstantLocalisationToken | 12 |
| TAlias | 9 |
| TConstantWideString | 9 |
| TFunctionCall | 5 |
| TFunctionDeclaration | 5 |
| TGetFromContext_String | 3 |
| TGetFromContext_I32 | 2 |
| **TModernWarfareUnitDescriptorResource** | **1** |

各字段子树对象数（有重叠，不可相加）：Range 124、AmmoCapacity 90、Optics 29、Size 24、Fuel 23、Stabilizer 22、SpeedIndex 21、Sealth 21、Autonomy 21、Logistic 21、AccuracyAndHEAP 19、Accuracy 18、Speed 9。

5 个 TFunctionCall 的完整对照：

| call | 字段 | Function 声明 | Code | 有效参数（槽位） |
|---:|---|---|---:|---|
| 113878 | RangeIndexColorEvaluable | #113894 `RangeIndexColorEvaluator` | 113930 | 0 parAmmoType:String, 1 parRange:Float |
| 113879 | AccuracyEvaluable | #113899 `AccuracyEvaluator` | 113933 | 0 parAmmoType:String, 1 parHitProbability:Float, 2 parRange:Float, 3 parDispersionAngle:Float |
| 113881 | AmmoCapacityIndexColorEvaluable | #113904 `AmmoCapacityIndexColorEvaluator` | 113940 | 0 parAmmoType:String, 1 parCapacity:I32 |
| 113884 | SpeedEvaluable | #113913 `SpeedEvaluator` | 113951 | 0 parSpeed:Float, 1 parSpeedFakeFactor:Float |
| 113890 | FuelCapacityIndexColorEvaluable | #113927 `FuelCapacityIndexColorEvaluator` | 113972 | 0 parAutonomy:Float, 1 parFuelCapacity:Float |

### 4.2 入边 = 0，但它是导出单例

- 全库 126,019 对象、所有 ObjectReference/List/MapList/Map 递归扫描：**无任何对象指向 #113877**。
- 有 `top=True` + EXPR `$/GFX/Everything/WargameUnitDescriptorResource` + RTTI `TSingleton<...>`。
- 结论：NDF 对象图里它是"孤儿根"（像其它 top-level 单例资源）；推测由引擎按导出名取用。删掉/加第二份的后果未知。

### 4.3 共享：18 个常量有外部父，内部还有 43 个跨字段节点

- **闭包外**：18 个闭包成员有闭包外父节点，共 **117 条外边**：TActionCall 71 条（70 个对象）、TPinnableValue 22、TIntrinsicCall_2Param 11、TIntrinsicCall_3Param 6、TIntrinsicCall_NParam 2、TFunctionDeclaration 1。
- **闭包内**：43 个节点被 >1 个字段的子树引用（TConstantFloat 10、TConstantWideString 9、TIntrinsicCall_2Param 9、TConstantInteger 7、TConstantLocalisationToken 6、TAlias 2）。

外部共享的 18 个常量（就地改会波及别的表达式树）：

| id | 类 | 值 | 外部边 | 外部父类 |
|---:|---|---|---:|---|
| 106211 | TConstantInteger | 4 | 19 | TActionCall 19 |
| 178 | TConstantInteger | 3 | 17 | TActionCall 16, TIntrinsicCall_2Param 1 |
| 160 | TConstantInteger | 空（=0） | 16 | TPinnableValue 6, 3Param 3, 2Param 3, NParam 3, TFunctionDeclaration 1 |
| 102 | TConstantInteger | 1 | 16 | TPinnableValue 6, 2Param 4, TActionCall 3, NParam 3 |
| 194 | TConstantFloat | 空（=0.0） | 13 | TActionCall 11, 3Param 1, TPinnableValue 1 |
| 184 | TConstantInteger | 5 | 13 | TActionCall 9, TPinnableValue 2, 3Param 1, 2Param 1 |
| 95 | TConstantInteger | 2 | 10 | TActionCall 8, 3Param 1, 2Param 1 |
| 108782 | TConstantFloat | 0.1 | 2 | TPinnableValue 2 |
| 106537 | TConstantInteger | 6 | 2 | TActionCall 2 |
| 113301 | TConstantFloat | 100000.0 | 1 | TPinnableValue 1 |
| 112738 | TConstantFloat | 6500.0 | 1 | TPinnableValue 1 |
| 109755 | TConstantFloat | 30000.0 | 1 | TPinnableValue 1 |
| 108818 | TConstantFloat | 0.05 | 1 | TPinnableValue 1 |
| 108769 | TConstantFloat | 120000.0 | 1 | TPinnableValue 1 |
| 106580 | TConstantInteger | 1500 | 1 | TActionCall 1 |
| 106448 | TConstantInteger | 8 | 1 | TActionCall 1 |
| 106351 | TConstantInteger | 7 | 1 | TActionCall 1 |
| 109 | TConstantFloat | 1000.0 | 1 | TIntrinsicCall_2Param 1 |

内部共享举例：`TAlias #113931 parAmmoType:estring` 被 3 个 call 用；9 个宽字符串（`ATGM` 等）被多个函数共用（`#114033 Artillery` 被 3 个函数用）；`#114049 / #114097 / #113998 / #113909` 等 token 被多个 token evaluator 共用；`#114019 / #114068 / #109` 同时是多个颜色阈值。**改之前先数入边**（列表在 JSON `sharing.shared_constants` 与 `closure.per_field_subtree_objects`）。

---

## 5. 典型样本

边界求值自检（float32 getter 语义）在 140 组中除 Accuracy Artillery 的 float 舍入外全部通过。以下为几组示例：

| 输入 | 字段 | 输出 |
|---|---|---|
| ammoType=ATGM, parRange=6500 | RangeIndexColorEvaluable | 1（6500→<7000） |
| ammoType=ATGM, parRange=7000 | 同上 | 2 |
| ammoType=ATGM, parRange=8000 | 同上 | 4 |
| ammoType=X, parRange=99999 | 同上 | 0（未知弹种） |
| ammoType=ATGM, parRange=-1 | 同上 | 1（首支需 ≥0，然后 <7000） |
| ammoType=ATGM, parCapacity=2 | AmmoCapacityIndexColorEvaluable | 1 |
| ammoType=Canon, parCapacity=40 | 同上 | 4 |
| ammoType=Artillery, parRange=10000, angle=0.001 | AccuracyEvaluable | 100（float 舍入约 99.999995） |
| ammoType=Bullet, hitProbability=0.5 | AccuracyEvaluable | 10 |
| parSpeed=52, parSpeedFakeFactor=2 | SpeedEvaluable | 1.0 |
| parFuelCapacity=50, parAutonomy=100 | FuelCapacityIndexColorEvaluable | 4（r=0.5） |
| parFuelCapacity=400, parAutonomy=100 | 同上 | 0（r=4） |
| parNumber=0 / 3 / 5 / 7 / 9 | AccuracyAndHEAPPowerAndArmorIndexColorEvaluable | 0 / 1 / 2 / 3 / 4 |
| parSize=0.1 / 0.05 / 0 / −0.05 / −0.1 | SizeTokenEvaluable | Very big / Big / Medium / Small / Very small |
| parStabilizer=2.1 / 1.3 / 1.16 / 1.0（pct≠0.05） | StabilizerTokenEvaluable | Bad / Medium / Good / Very good |
| parECM=−0.1 / −0.2 / −0.3 / −0.4 / −0.5 | ECMTokenEvaluable | Bad / Medium / Good / Very good / Exceptional |
| parSealth=1 / 1.5 / 2 / 2.5 / 3 | SealthTokenEvaluable | None / Bad / Good / Very good / Exceptional |
| parSpeed=50 / 60 / 70 / 80 | SpeedIndexColorEvaluable | 1 / 2 / 3 / 4（49.9→0） |
| parAutonomy=300 / 500 / 700 / 900 | AutonomyIndexColorEvaluable | 1 / 2 / 3 / 4（299→0） |
| parLogisticCapacity=500 / 1000 / 5000 / 10000 | LogisticCapacityIndexColorEvaluable | 1 / 2 / 3 / 4（499→0） |

> 注意：边界值要用 float32 表示（例如 0.1 实际是 0.10000000149011612），否则在 Python double 下会落错支。

---

## 6. 怎么用 / 怎么改

**它挂在哪**：不是单位模块。`TableStore().row_detail(113877)` 可只看；`TableStore().tables()['others']` 有它（count=1）。`/unit` 的单位/模块页挂不上；`core/assemble_model.py` 没有 Evaluable 编辑 op。

**看/定位**

```python
import sys; sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
o = n.objects[113877]                        # 唯一实例；class_id 271
pid = {p.id: p.name for p in n.properties}
print(o.top, len(o.props), o.offset)         # True 32 17309526
```

- 14 个 `*Evaluable` 字段 → `o.props` 里拿 OREF 目标（值 `(object_id, class_id)`，取 `[0]`）；5 个 TFunctionCall 再看 `.Function → TFunctionDeclaration` 的 `_ShortDatabaseName`（真函数名）/`Params`/`Code`；9 个 3Param 直接按 `.Param0/Param1/Param2` 走。
- 完整公式在 JSON `formulas`；每字段 meaning/typical/edit_tip 在 `key_fields`。

**改标量（最便宜）**

4 个 Float32 可直接原位改：`RateOfFireHowitzerFakeFactor` 0.66、`SpeedFakeFactorVehicle` 2.0、`SpeedFakeFactorInfantry` 3.0、`SpeedFakeFactorAir` 2.0。

```python
from core.ndf_edit import NdfEditor
ed = NdfEditor(open('everything.ndfbin','rb').read())
ed.set_scalar(ed.doc.objects[113877], 'SpeedFakeFactorVehicle', 1.0)  # 只支持数值/Bool 标量
# 或 TableStore().set_cell(113877, 'SpeedFakeFactorVehicle', '1.0')
```

**改阈值/公式（推荐先克隆）**

- 不要往 ObjectReference 字段写数。阈值/档位常量在 Code 子树（TConstantFloat/TConstantInteger）。
- 大量阈值是共享的（§4.3）。只改一处：克隆目标常量（`core/ndf_build.py clone_object` 或手写记录），只把某个 2Param/3Param 的 `ParamN` 重指向克隆；例如 `#112738(6500)` → 克隆 → `#114071.Param1`。
- 要整支换：克隆某个 TFunctionCall/3Param 的整棵子树并按引用 remap 后再重指根字段；或换 `Function` 指向另一 TFunctionDeclaration。注意 `EffectiveParams` 与 `Params` 等长且按槽位绑定（Accuracy 的 parRange 在槽 2）；Speed 不能直接换 FuelCapacity 的函数（两者 2 float 但顺序不同）。
- 改共享宽字符串（如 `#114033 'Artillery'`）会同时改 Range / Accuracy / AmmoCapacity 三个函数（udr_t04）。

**改 LocalisationHash / MapList**

```python
ts = table_store.TableStore()
ts.set_cell(113877, 'ROFToken', 'hash:116304')                 # 换成本字段指向另一个 hash
ts.set_cell(113877, 'MapSealthTokenToIndexColor',
            'json:{"$map":[[{"$hash":6395407},0],[{"$hash":49870},1],[{"$hash":4560462},2],[{"$hash":541431374},3],[{"$hash":4072271},4]]}')
```

- 键是 `{"$hash": u64}`、值是 UInt32；用 `json:` 写。只影响本对象字段，不影响别的对象。
- 要改文字 → `pc\localisation\<lang>\localisation\interface_ingame.dic` 的 `.dic`（`TRAD`）；改文本是**全局**的（同 hash 所有使用点），要新造文案/专用显示需新 hash + 新 dic 条目。

**验证 / 风险**

- 只在副本上做；用 `ndf.load` 重解析检查 32 属性/类型/计数；NDF 在游戏启动时加载，改后需重启。
- 统一测试通道执行 `tests`（全部 not_run）；建议先跑 `udr_t01`（射程阈值克隆）、`udr_t02`（速度假系数）、`udr_t05`（Sealth Map）确认这三个消费点。
- 不要把 `n.strings` / `n.trans` 全局表当属性改；不要给空常量 `#160/#194` 补 Value；不要未测就“修” `#114009`。

---

## 7. 坑（TL;DR）

1. **top-level TSingleton，不是模块**：0 入边、/unit 看不到、T-34 闭包 0；不要挂到 Units/Modules。
2. **0 入边 ≠ 不参与**：top=True + EXPR `$/GFX/Everything/WargameUnitDescriptorResource` + RTTI TSingleton；很可能引擎按名/单例取用。
3. **只有 5 个 `*Evaluable` 是 TFunctionCall**；另 9 个是直连 3Param（没有 Function 字段）。
4. 5 个 call 的 `_ShortDatabaseName` 都是模板 `BinopCall_"[]"`；**真函数名**在 Function→TFunctionDeclaration。
5. **Accuracy 的 parRange 在 EffectiveParams[2]**，不是 [1]；槽位绑定，不要重排。
6. **Accuracy 是 Float 数值，不是 0–4 色索引**；`hitProbability×20` 是 0..20 评分（hitProbability 0..1），不是 0–100%。
7. **7 个色索引里 Fuel 是反向档**（r 低→4，高→0）；其余 0 是最低档。不要把“色索引越大”统一当“越好”。
8. **未知弹种**：Range/AmmoCapacity→0；Accuracy→else 公式。**Canon|Autocannon 合并在 Range**，AmmoCapacity 中分开。**Artillery 在 Accuracy 特殊公式**。
9. **负数/零是原式怪异边界**：负→多数落 1 档，Fuel 负→3；Artillery angle=0、Fuel autonomy=0、Speed fakeFactor=0 会除零。不要擅自“修”。
10. **token 是 LocalisationHash**（TConstantLocalisationToken.Value），不是字符串/枚举；12 个里 5 个用于 Size、7 个用于 rating。
11. **Stabilizer 阈值反向**（>2→Bad…<1.15→Very good）；第一判定 `parPourcentageTirDirectEnMouvement == 0.05`→None（float32）。
12. **#114009 的 Name/SDN 冲突**：Name=parStabilizer、SDN=parOptics，被 Optics 的 7 个比较全量引用；未测前不要“统一”。
13. `Sealth` 是原版拼写（不是 Stealth）；`HEAP` 含义未确认。不要改名。
14. **18 个常量有外部父**（117 条边，TActionCall 71 / TPinnableValue 22 / …）；**内部 43 个跨字段共享节点**。就地改阈值会全局变；先克隆、只重指目标。
15. **空对象常量 #160 / #194 是 0 / 0.0**（0 属性=默认；推断）；不要补 Value 或删除。`#102=1`、`#95=2`、`#178=3`、`#106211=4` 这类是“档位返回值”，也到处共享。
16. **E-004**：本闭包 22 个 `Variability` 是 IMPR[29] `$/Variability/Fx`（**不是 System**）；114 个 3Param `Intrinsic`=slot30 ifte；2Param 的 `Intrinsic` 是 IMPR 的 `$/System/EvaluableIntrinsics/...`，不要拿 `n.trans[slot]` 的错位名字（36 会被读成 IntrinsicOperatorDiv、38 读成 round…）。
17. EXE 注释/邻近串坑：EXE 属性名块后 0x15c7020 起是 context key（parSpeed、parECM…）；它们不是本类属性，别误当第 33-38 个字段。
18. 12 个 LHASH 在 11 语言都有；`hash 1547` 也在 `unites.dic`；改 .dic 文本是全局的。
19. Fake factor、MapList、格式串在 NDF 内 0 引用；是否被消费都要实测（udr_t02/t03/t05/t06/t10）。
20. 别忘 `data/reports/schema_reference.json` 的 auto 释义是直译（"HEAP"、"sealth"、"autonomy" 等），不是语义结论。

---

## 8. 证据与来源

### 8.1 数据证据（只读重解析）

- `data/reports/schema_reference.json` → `TModernWarfareUnitDescriptorResource`：`objects=1`，32 个 prop（全部 `used=1 total=1 fill=1.0`）；类型分布 14 OREF + 4 Float32 + 12 LocalisationHash + 2 MapList。
- `data/ndf/everything.ndfbin` 全量：126,019 对象 / 375 类 / 30,258 top 对象；`class_id=271`；唯一 `#113877`，`top=True`，32 props，prop_id 1544–1575，offset 17309526。
- 入边 0（全量遍历）；出边 14（每条 OREF 子节点入度 1）；闭包 374 对象 / 13 类 / 650 边（§4.1）。
- 所有 32 值核对：14 个 OREF 目标、4 float、2 MapList（7/5 项）、12 LHASH 值。
- EXPR：`#113877 → $/GFX/Everything/WargameUnitDescriptorResource`（15874 个 EXPR slot 唯一命中）。
- IMPR：266 个 import 字段（114 ifte + 130 算子 + 22 Variability）；路径计数见附录 B。
- AST 重建 + 140 个边界求值自检通过这些公式（float32 getter 语义；Accuracy Artillery 1 个 float 舍入差以外全绿）。
- 共享：18 个常量外部 117 边 / 外部父类统计；内部 43 个跨字段节点。
- T-34-85M #19914 闭包 295 对象 0 命中；project.json 0；TableStore others count=1。
- pre-restore：同 126,019 对象 / 375 类，同 id/top/32 属性/值/目标。
- 本地化：12/12 × 11 语言命中；key 反解 12/12 通过（§2.6）。

### 8.2 EXE 静态旁证（只读；不启动游戏）

- `WarGame3.exe.orig`：类名 `TModernWarfareUnitDescriptorResource` 在 **0x15c6d38**（VA 0x19c7938）；32 个属性名在 **0x15c6d60–0x15c7014** 连续、顺序 = NDF 声明；0x15c7020 起是 context key（parSpeed/parSpeedFakeFactor/parECM/parAutonomy/parFuelCapacity/parLogisticCapacity…）。
- RTTI：`re_rtti.txt:8767–8768`（`TModernWarfareUnitDescriptorResource@IA@Eugen` + `TSingleton<...>`）；exe 0x1af1c8c / 0x1af1cda 为对应 mangled 串。
- 单例构造：函数 `0xcbce40` 以 `push 0x148` + 类名 + ctor `0xcc3d00` 调 `0x54f140`，结果写 **`[0x204dec0]`**（0xcbcebd）；`0xcc3d00` 分配 0x148 字节并 call `0xcb9710` 构造。`0x204dec0` 的读取点 8 处（含 0xcba790 的 getter 形态）。
- 属性注册：函数 **`0xcc62c0`** 按声明序 push 32 组（C++ offset, 0, 属性名 VA）→ 类型构造器 → `0x5658a0`。offset 0x1c…0x140 见 §2.1 表；32 个互不重叠 → 字段是实例成员。`re_xrefs.pkl` 有 0x19c7938→(13356710,'push 0x19c7938')（0xcbcea6）与 32 个属性名的 push xref。
- 这是**静态旁证**，不是运行证据；不证明 UI 怎么用。

### 8.3 本地化

- 用 `core/game_data.GameData()` + `core/schema_audit.load_dic_index(g,'us')` 只读；12 个 hash 的 us 文案见 §2.6；11 个受支持语言全部 12/12。
- 文件：`pc\localisation\us\localisation\interface_ingame.dic`（来自 `48574\ZZ_Win.dat`）；`1547` 也在 `unites.dic`。
- 6-bit 编码来自 `archive/shelved/projects/_ref/moddingSuite-master/moddingSuite/Util/Utils.cs:112–138`。

### 8.4 来源

- `docs/modules/DEEP_PLAN.md` §2、`docs/modules/DEEP_ERRATA.md` E-001 / E-004
- `data/reports/schema_reference.json`、`data/reports/schema_classes.json`
- `data/ndf/everything.ndfbin`（core/ndf.py 重解析）、`archive/builds/pre-restore/everything_live.ndfbin`
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4；`docs/UNIT_SCHEMA.md:569`
- `docs/modules/deep/TFunctionCall.md` / `.json`、`TFunctionDeclaration.md` / `.json`、`TIntrinsicCall_3Param.md` / `.json`、`TIntrinsicCall_2Param.md` / `.json`
- `docs/modules/deep/TGetFromContext_Float.md` / `_String` / `_I32`、`TConstantLocalisationToken.md`、`TConstantFloat.md`、`TConstantInteger.md`、`TConstantWideString.md`、`TAlias.md`
- `docs/modules/deep/TModernWarfarePlayerXPCalculatorDescriptor.md` / `.json`（同类 top-level UI 资源；E-004 来源）
- `archive/research/rd_mod-src/development/tools/audit/build.py:67–79`（"preserve HUD lookup expression trees"；descend 113884/113887/113888）
- `archive/shelved/reverse_engineering/re_rtti.txt:8767–8768`；`re_xrefs.pkl`；`data/orig/WarGame3.exe.orig`
- `archive/shelved/projects/_ref/moddingSuite-master/moddingSuite/Util/Utils.cs:112–138`
- GameData 本地化 `.dic`（interface_ingame.dic 等）
- web_search：`"TModernWarfareUnitDescriptorResource"`、`"WargameUnitDescriptorResource"`、`"RangeIndexColorEvaluator"`、`"MapSealthTokenToIndexColor" OR "AccuracyAndHEAPPowerAndArmorIndexColorEvaluable"`、Eugen NDF `TIntrinsicCall_3Param` `ifte` → 无相关命中（Google Docs 抓取超时）。
- 读过但无本类内容的：`docs/modules/05-identity-logic.md`、`docs/UNIT_AUTHORING_GUIDE.md`

---

## 9. 实验规格（全部 not_run）

> 子 Agent 不启动游戏；以下交 lead 的统一测试通道。全部是**副本**实验，先备份。

| id | what（怎么改） | 预期/判读 |
|---|---|---|
| `udr_t01_range_threshold_clone` | 克隆 `#112738`(6500.0)→4000，只把 `#114071.Param1` 重指克隆；选 parAmmoType=ATGM、parRange∈[4000,6500) 的单位 | 原 0→新 1 → 该字段驱动射程色阶且克隆只影响该比较；不变 → 不是该路径 |
| `udr_t02_speed_fake_factor_vehicle` | `SpeedFakeFactorVehicle` 2.0→1.0；T-34-85M（VitesseCombat 2600，原 50） | 50→100/色阶变 → 该 Float 填 parSpeedFakeFactor；不变 → 另处 |
| `udr_t03_rof_howitzer_fake_factor` | `RateOfFireHowitzerFakeFactor` 0.66→1.32（再试 0.33）；看任意 howitzer 的 ROF 显示 | 变 → 该系数被读；不变 → 未消费/别处 |
| `udr_t04_ammo_type_label_shared` | 共享宽串 `#114033`('Artillery')→'ARTY'；选 Artillery 炮兵 | Range/AmmoCapacity→0，Accuracy 由 Artillery 公式切到 hitProbability*20；三处同变 → 共享+按值比较 |
| `udr_t05_sealth_map_to_index_color` | MapSealth 的 EXCE 4→0；parSealth=3 单位 | 隐蔽色条 4→0 → MapList 被消费；全不变 → 未读 |
| `udr_t06_stabilizer_optics_map_shared` | MapStabilizerAndOptics 的 NORMAL 2→0；stabilizer/optics 各为 Medium 的单位 | 两者都变 → 表共享；只一变 → 只一个读；不变 → 未读 |
| `udr_t07_accuracy_formula_constant` | `#114080`(100000)→50000；选 Artillery、angle≠0 的炮兵 | Accuracy 约 ×2 → 走该公式；不变 → 未被显示 |
| `udr_t08_export_name_lookup` | 改/删 EXPR `$/GFX/Everything/WargameUnitDescriptorResource`（需重建 EXPR；当前 NdfEditor 无 API） | 单位卡空白/报错 → EXPR 名是引擎 key；完全不变 → 另有入口 |
| `udr_t09_speed_conversion_constant` | `#114051`(26.0)→52.0；T-34-85M | 速度显示减半 → 26.0 参与；不变 → 非此路径 |
| `udr_t10_localisation_format_hash` | `ROFToken` hash 116304→493417422（`%1 km/h`）；有 ROF 显示的单位 | ROF 行变 `xx km/h` → 该 LHASH 即格式串；不变 → 非此字段 |
| `udr_t11_accuracy_heap_parnumber_threshold` | 把 `#114081`(9) 对应的 `#114036.Param1` 换成 0 的克隆（阈值 9→0）；多数 parNumber≥3 的单位 | 合成色条整体变 4 → 该 3Param 字段被显示且 parNumber 走阈值；不变 → 未消费 |
| `udr_t12_optics_context_name_sdn` | 只改 `#114009.Name` parStabilizer→parOptics（或反向只改 SDN）；optics 与 stabilizer 档位不同的单位 | 只改名变 → Name 权威（疑原版 bug）；只改 SDN 变 → SDN 权威；都不变 → 另有缓存/绑定 |

---

## 10. 未决问题

1. 引擎在**哪个界面/模式**、何时取用 `#113877`（单位卡/军械库？Army General 专用？）——`rd_mod` 注释只说 HUD；无 NDF 入边。
2. `$/GFX/Everything/WargameUnitDescriptorResource` 是否真的是引擎查找 key（udr_t08）。
3. par* 上下文值的**来源与量纲**：parRange（米？`TAmmunition.PorteeMaximale` 是 ×10，如 65000）、parHitProbability（`HitRollRule.HitProbability` 0..1）、parDispersionAngle（`TAmmunition.AngleDispersion` 例 0.1）、parCapacity、parSpeed（是否 `VitesseCombat`=2600）、parSpeedFakeFactor、parAutonomy、parFuelCapacity、parSize、parECM、parStabilizer、parSealth、parNumber、parLogisticCapacity、parPourcentageTirDirectEnMouvement。
4. `AccuracyAndHEAPPowerAndArmor` 的 HEAP 缩写；**parNumber 谁合成**、范围、阈值 3/5/7/9 对应什么评分。
5. 4 个 fake factor 的**准确用法/方向**：0.66 是乘是除、哪些单位；Speed 的 2/3/2 是否就是 parSpeedFakeFactor（T-34/Leopard/M1A1 速度旁证很强但无直接 NDF 绑定）；按什么分类取。
6. Accuracy 的**量纲**（0..20 是评分？是否加 %？）；Speed 的 26.0 换算含义、与 `%1 km/h` 的配套。
7. 2 张 MapList、12 个格式串**是否真的按字段名被引擎读取**；MapList 是否把 token 输出直接译为色索引。
8. #114009 的 **Name=parStabilizer vs SDN=parOptics** 谁权威（gfcf_t01；若 Name，Optics 实际读 stabilizer）。
9. 0–4 色索引的**视觉含义/调色板**；`TModernWarfareUnitRatioDescriptor` 的 *ColorStep 是否就是配套阈值表（无引用）。
10. 边界/异常：负输入落 1 档、Fuel 负→3；Artillery angle=0 / Fuel autonomy=0 / Speed fakeFactor=0 除零；NaN。
11. 为什么 3 个 parAmmoType getter（#113892/#113895/#113902）不共享；为什么 5 个 call 要 TFunctionDeclaration 而 9 个直连 3Param 不要（编译产物？）。
12. 6-bit key（NA/SPEED/…）只是语义线索；.dic 实际按 u64 hash 查——是否有人用 key 查未知。
13. 在 `/unit`/`/table` 的安全编辑/校验路径未测；改 NDF 后启动校验是否通过未测。

---

## 附录 A · 关键对象速查

| 用途 | 对象 |
|---|---|
| 宿主（唯一） | `#113877` |
| TFunctionCall | `#113878` Range、`#113879` Accuracy、`#113881` AmmoCapacity、`#113884` Speed、`#113890` FuelCapacity |
| TFunctionDeclaration | `#113894`、`#113899`、`#113904`、`#113913`、`#113927` |
| Code 根 | `#113930`、`#113933`、`#113940`、`#113951`、`#113972` |
| 9 个直连 3Param 根 | `#113880`、`#113882`、`#113883`、`#113885`、`#113886`、`#113887`、`#113888`、`#113889`、`#113891` |
| TAlias（9） | `#113931` parAmmoType:estring、`#113932` parRange:float、`#113934` parHitProbability:float、`#113935` parDispersionAngle:float、`#113941` parCapacity:int、`#113952` parSpeed:float、`#113953` parSpeedFakeFactor:float、`#113973` parAutonomy:float、`#113974` parFuelCapacity:float |
| 9 个宽字符串 | `#114027` ATGM、`#114033` Artillery、`#114074` SAM、`#114086` Canon、`#114124` Autocannon、`#114163` Grenade、`#114186` Bullet、`#114207` LAW、`#114221` Rocket |
| 12 个 TConstantLocalisationToken | `#113906` SIZE_VB、`#113944` SIZE_B、`#113994` SIZE_N、`#114045` SIZE_S、`#114046` SIZE_VS、`#113917` NONE、`#113909` BAD、`#114012` POOR、`#113949` NORMAL、`#113998` GOOD、`#114049` VGOOD、`#114097` EXCE |
| 22 个 getter | `#113892`、`#113893`、`#113895`–`#113898`、`#113902`、`#113903`、`#113911`、`#113912`、`#113925`、`#113926`、`#113942`、`#113946`、`#113958`、`#113965`、`#113985`、`#114001`、`#114006`、`#114009`、`#114017`、`#114024` |

**阈值对象（常用）**：射程/备弹阈值表见 §2.2；其它：`#114080=100000`、`#114035=20`、`#114051=26.0`、`#108782=0.1`、`#108818=0.05`、`#114092=-0.05`、`#113947=-0.1`、`#113996=-0.2`、`#114047=-0.3`、`#114095=-0.4`、`#114128=-0.5`、`#114002=50`、`#114003=60`、`#114052=70`、`#114057=80`、`#114054=1.25`、`#114098=1.15`、`#114010=40`、`#114100=120`、`#114129=170`、`#114153=220`、`#114014=1.5`、`#114103=2.5`、`#114018=300`、`#114019=500`、`#114062=700`、`#114105=900`、`#114068=5000`、`#114109=10000`、`#114081=9`、`#106351=7`、`#114080`(100000)、`#114145=10`、`#114169=30`、`#114171=500`、`#114172=1000`、`#114192=40`、`#114193=2000`、`#114211=3000`、`#114156=4000`、`#114157=4500`、`#114199=5500`、`#114154=9000`、`#114110=7000`、`#114132=7500`、`#114133=8000`、`#114180=80000`、`#114201=700`、`#114225=1200`、`#114216=2000`、`#114226=3000`、`#114227=1500`、`#114232=2500`、`#114109=10000`。

## 附录 B · IMPR 解码表（E-004）

`0x09+0xAAAAAAAA` 是 IMPORT（payload = IMPR ReferenceTree 的 u32 slot），不是 TRAN 下标。解析：`n.section('IMPR')`；节点 3×u32 (token, slot, childCount)，子偏移相对 node+12；token 查 `n.trans` 只用于拼路径。

| 字段 | slot | 路径 | 数量 |
|---|---:|---|---:|
| Variability | 29 | `$/Variability/Fx` | 22（17 Float + 3 String + 2 I32 getter） |
| Intrinsic（3Param） | 30 | `$/System/EvaluableIntrinsics/ifte` | 114 |
| Intrinsic（2Param） | 31 | `…/IntrinsicOperatorMul` | 2 |
| Intrinsic（2Param） | 32 | `…/IntrinsicOperatorGreater` | 5 |
| Intrinsic（2Param） | 35 | `…/IntrinsicOperatorDiv` | 4 |
| Intrinsic（2Param） | 36 | `…/IntrinsicOperatorLesser` | 65 |
| Intrinsic（2Param） | 38 | `…/IntrinsicOperatorEqual` | 15 |
| Intrinsic（2Param） | 266 | `…/IntrinsicOperatorAnd` | 19 |
| Intrinsic（2Param） | 267 | `…/IntrinsicOperatorGreaterEqual` | 18 |
| Intrinsic（2Param） | 268 | `…/IntrinsicOperatorOr` | 2 |

合计 114 + 130 + 22 = **266** 个 import 字段。旧的 `n.trans[slot]` 显示名（30=EvaluableIntrinsics、29=System、36=IntrinsicOperatorDiv、38=round、266=CalqueArray_Objective…）是错位字符串，**全部弃用**。闭包中没有真正的 TRAN 字段。

## 附录 C · 复现

```python
import sys, struct, collections
sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TModernWarfareUnitDescriptorResource')
print(cid, [o.id for o in n.objects if o.class_id == cid])        # 271 [113877]
pn = {p.id: p.name for p in n.properties}
o = n.objects[113877]
print(o.top, len(o.props), o.offset)                              # True 32 17309526

def refs(v):
    if v.type == ndf.T_OBJECTREF: return [v.value[0]]
    if v.type == ndf.T_LIST: return [r for it in v.items for r in refs(it)]
    if v.type == ndf.T_MAPLIST:
        return [r for k, vv in v.items for r in refs(k) + refs(vv)]
    return []

# closure BFS + inbound over all 126019 objects -> 374 objs / 13 classes / 650 edges; inbound 0
# EXPR: walk ReferenceTree over n.section('EXPR') -> exp[113877] == '$/GFX/Everything/WargameUnitDescriptorResource'
# IMPR: same walk over n.section('IMPR') -> imp[29]=='$/Variability/Fx'; imp[30]=='$/System/EvaluableIntrinsics/ifte'; imp[36]=='…/Lesser'; imp[266]=='…/And'
# EXE: data=open('data/orig/WarGame3.exe.orig','rb').read(); data.find(b'TModernWarfareUnitDescriptorResource')==0x15c6d38
#      VA=off+0x400C00; re_xrefs.pkl[VA]==[(13356710,'push 0x19c7938')]
#      disasm at 0xcc62c0: push offset; push 0; push nameVA; call typebuilder; call 0x5658a0  (×32; offsets 0x1c..0x140)
# localisation: from core import game_data, schema_audit; g=game_data.GameData()
#               dic,_=schema_audit.load_dic_index(g,'us'); dic[1547]=='N/A'; dic[493417422]=='%1 km/h'
# 6-bit key decode: v=1..10 digits, 11..36 A-Z, 37 '_', 38..63 a-z; decode(493417422)=='SPEED'; decode(12287055645)=='ARMORS'
```
