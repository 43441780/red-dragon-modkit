# TFloatArmeArmureContainer 深度档案

> 类：`TFloatArmeArmureContainer`（浮点武器-装甲系数容器 / 9×25 稀疏浮点表）  
> 实例：**1**（#113377，顶层对象；0 入边、0 出边）  
> 状态：**needs_test** · 置信度：**不确定**（结构与 225 个值 100% 实读；语义/消费者未定）  
> 作者：deep-floatarmearmour · 更新：2026-12-22  
> 机读档案：[TFloatArmeArmureContainer.json](../../../data/modules/deep/TFloatArmeArmureContainer.json)  
> 姊妹对照（正式伤害表）：[TGameplayArmeArmureContainer 深度档案](TGameplayArmeArmureContainer.md)

> **结论先行**
>
> 1. **它是一张只有 9 行 × 25 列（225 格）的浮点系数表**，全库唯一实例 **#113377**，类只声明 1 个属性 `Values`。取值只有 5 种：`0 / 0.2 / 0.3 / 0.8 / 1.0`。行键是 **0,1,2,3,5,6,7,8,9**（**缺 4**，也没有 10–64），每行 25 列。
> 2. **不要把它和 `TGameplayArmeArmureContainer` #112746 混。** 后者才是 rd_mod 实查确认的正式伤害倍率表：65 行、64 行 30 列 + key2 行 25 列（1,945 格）。TFloat 在两者重叠的 225 个位置上 **89 格相同、136 格不同**，不是正式表的子集/副本。
> 3. **它不在对象图里**：126,019 个对象的全量 ObjectReference 扫描得到 **0 入边、0 出边**；T-34 的 `Damage → Common → BlindageProperties → TArmorDescriptor` 链里没有它。但 **0 入边不等于没用**（正式表 TGameplay 也 0 入边，靠引擎按类型取），**也不等于有用**（TFloat 在 exe 里没有 `TSingleton` 包装，也找不到读它的消费者）。
> 4. **语义未定**：行轴几乎肯定是 Arme（键=同套编码），列 0–24 最像 `BaseBlindage` raw 装甲档（宽 25 恰好=TGameplay 的 Arme=2 行），但数值与正式规则冲突（如 HMG 行对列 2=0，正式表=1.0；KE 5–9 对列 5–24 全是 1.0，正式表多为 0）。它可能是旧版/辅助表或未被读取的残留——需要实验（§8）。

---

## 1. 它是什么 / 不是什么

**是什么（数据事实）：** `TFloatArmeArmureContainer` 是 NDF 里的一个**顶层表对象**（`n.top_objects` 成员）。类 id 238，类声明恰好一个属性 `Values`（属性 id 1420，`MapList`）；实例 #113377 也只写这一个属性。`Values` 是 `UInt32 → List<Float32>` 的映射：9 个键，每个键对 25 个 float。

**不是什么（目前可确认）：**

- 不是 `TGameplayArmeArmureContainer` 的别名/切片（见 §1.1 与 §2.3）。
- 不是单位可挂的模块：没有 ObjectReference 字段指向它（0 入边），它自己也只有数值（0 出边）。
- 不能仅凭存在就断言「每次扣血查两张表」——这是 rd_mod 的明确警告（DATA_MODEL L183）。
- 它的语义不能从社区手册直接得到：Internal Values Manual、WGRD Toolkit、Eugen 官方页面、fandom/Steam 讨论均**没有**提这张表。

### 1.1 与正式伤害表并排看

| 项 | **TFloatArmeArmureContainer**（本档） | **TGameplayArmeArmureContainer**（对照） |
|---|---:|---:|
| 实例 | 1 个：**#113377** | 1 个：**#112746** |
| 类声明属性 | 只有 `Values` | 只有 `Values` |
| 行数 | **9** | **65**（key 0–64，连续） |
| 行键 | **0,1,2,3,5,6,7,8,9**（缺 4） | 0–64 |
| 每行列数 | 全部 **25**（列 0–24） | 64 行 **30** 列；**key=2 行 25 列** |
| 总格数 | **225** | **1,945** |
| 取值 | 仅 `0 / .2 / .3 / .8 / 1` | 0–60 的整数与 .5 步进（少量 .25/.1/.05/.01） |
| NDF 入边 | **0** | **0**（也靠引擎按类型取，不是靠字段引用） |
| RTTI 包装 | 只有 `TFloatArmeArmureContainer`；**没有** `TSingleton<…>` | 有 `TSingleton<TGameplayArmeArmureContainer…>` |
| 已知用途 | **不明（本档核心未知）** | 正式伤害倍率：Arme × 目标 raw 装甲档（rd_mod: CLU 调查/WEAPON_TARGET_SYSTEM/DATA_MODEL） |

> **警示：** 表名相似、轴编码相似，极容易把 TFloat 当成「更细/更旧的伤害表」。但同位置 136/225 格不同，不能拿它推伤害。**要改伤害/看伤害，用 TGameplay #112746**（参见同批 TGameplay 档）。

---

## 2. 唯一属性 `Values` 全解

### 2.1 形状与原始顺序

- 类型：`MapList`（NDF 类型码 18）；键 `UInt32`，值 `List<Float32>`。
- 条目数：**9**；每行长度：全部 **25**；元素类型 Float32。
- **原始 MapList 迭代顺序：`5, 6, 7, 8, 9, 0, 1, 2, 3`**（不是升序！按位置读会错行，必须按键查）。
- 225 格直方图：**1.0 × 110、0.0 × 85、0.3 × 20、0.2 × 9、0.8 × 1**。
- 只有 **5 种不同行模式**：行 5–9 完全一样；行 0/1/2/3 各一种。

### 2.2 完整值（列 0→24；`×N` 表示连续重复）

```text
key 0 : 0.0  0.0  1.0  1.0  0.2  0.0×20
key 1 : 0.0  1.0  0.0  0.0  0.2  0.0×20
key 2 : 0.0  0.0  0.0  0.0  0.2  0.0×20
key 3 : 1.0  0.0  1.0  0.8  0.2  0.3×20
key 5 : 0.0  0.0  0.0  1.0  0.2  1.0×20
key 6 : 0.0  0.0  0.0  1.0  0.2  1.0×20
key 7 : 0.0  0.0  0.0  1.0  0.2  1.0×20
key 8 : 0.0  0.0  0.0  1.0  0.2  1.0×20
key 9 : 0.0  0.0  0.0  1.0  0.2  1.0×20
```

（例如 key 3 的 25 个数是：`1.0, 0.0, 1.0, 0.8, 0.2,` 后接 20 个 `0.3`；key 5 的 25 个数是：`0.0, 0.0, 0.0, 1.0, 0.2,` 后接 20 个 `1.0`。合 9×25=225 个。）

逐行非零列：

| key | 非零列 | 0 的个数 | 1 的个数 | 其它 |
|---:|---|---:|---:|---|
| 0 | 2,3,4 | 22 | 2 | col4=0.2 |
| 1 | 1,4 | 23 | 1 | col4=0.2 |
| 2 | 4 | 24 | 0 | col4=0.2 |
| 3 | 0,2,3,4,5–24 | 1（col1） | 2（col0,2） | col3=0.8、col4=0.2、col5–24=0.3 |
| 5–9 | 3,4,5–24 | 3（col0–2） | 21 | col4=0.2；五行相同 |

**读数提示：** 每一行的**列 4 都恰好是 0.2**（全表共 9 个 0.2）；0.3 只出现在 key3 的列 5–24；0.8 只在 key3 列 3；1.0 有 110 个。这个分布看起来像「按某个目标/装甲类别写死的系数」，但列含义未证。

### 2.3 与 TGameplay #112746 的同位置对照

在 9 个 key × 列 0–24（共 225 格）里：**89 格相同、136 格不同**。差异示例（TFloat vs TGameplay）：

| key | col | TFloat | TGameplay | 备注 |
|---:|---:|---:|---:|---|
| 5（KE AP1） | 3 | 1.0 | 2.0 | 0 甲飞机档（raw3） |
| 5 | 4 | 0.2 | 2.0 | 0 甲车辆档（raw4） |
| 5 | 6 | 1.0 | 0.0 | raw6 = 卡面 2 甲 |
| 5 | 7–24 | 1.0 | 0.0（→ 更高列也 0） | 正式表 AP1 打 2 甲以上=0 |
| 0（小口径） | 3 | 1.0 | 0.1 | 飞机 0 甲 |
| 0 | 4 | 0.2 | 1.0 | 车辆 0 甲 |
| 1（HMG） | 2 | 0.0 | 1.0 | 步兵档 |
| 3（HE） | 5 | 0.3 | 1.0 | raw5 = 卡面 1 甲 |
| 3 | 6–24 | 0.3 平 | 0.4 → 0.01 递减 | HE 对装甲的正式衰减 |

**能说的：** 不是同一张表；**不能说的：** 是第二张乘算表 / 保底表 / 旧版表（都没有证据）。尤其 HMG 对步兵列 2 为 0、HE 对高装甲恒为 0.3——直接当伤害倍率会与社区已验证的规则冲突。

### 2.4 行键（Arme）在本库的使用面

本库 2,092 个 `TAmmunition`：1,634 个有 `Arme` 字段，458 个没有字段。显式 `Arme` 在低段（0–9）的计数：

| Arme | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 弹药数 | 0 | 37 | 0 | 969 | 3 | 14 | 43 | 26 | 18 | 8 |

- TFloat 的 9 个行键＝0,1,2,3,5–9 正好是「低 Arme 段去掉 4」；4 在 TGameplay 是 65 行中的一行（有 3 个弹药显式 Arme=4），TFloat 没有这一行。
- 显式 0 和 2 都没有弹药使用；458 个**缺 Arme** 的弹药可能默认用 row 0（社区把小口径称为 Arme=0），但「缺字段 ⇒ 0」未证实。
- 这张表**只覆盖低 Arme**，不覆盖 10–64（各类中高穿深 KE / HEAT）。

---

## 3. 引用关系：0 入边、0 出边、顶层对象

- **入边：0。** 对全库 126,019 个对象的全部 ObjectReference 递归（List/MapList 也进）扫描，没有任何字段指向 #113377。它的 class 也没有别的对象引用（唯一实例）。
- **出边：0。** 唯一属性 `Values` 是纯数值 MapList，不含 ObjectReference。
- **它和 TGameplay #112746 都在 `top_objects`（顶层对象）里**，不是某个 unit block 的子对象（虽然 NDF 对象 id 上分别紧邻一段 TAmmunition / TUniteDescriptor，那只是序列化顺序）。
- **T-34 链不经过它：**
  `Unit_T34_85M #19914 → Modules["Damage"] selector #21116 → TModernWarfareDamageModuleDescriptor #34656 → Common #47511 → TBlindageProperties #59365 → Front #81262(raw7) / Sides #81198(raw6) / Rear #81199(raw5) / Top #81199(raw5)`。链上所有字段都不指向 #113377。

**但是：** TGameplay #112746 同样 0 入边、同样不在 T-34 对象链上，却是实查的正式伤害表（引擎按类型/单例取）。因此：

- 「0 入边」**不能**证明 TFloat 没被用；
- 「表存在」**也不能**证明它被用。

### 3.1 exe 里的旁证（只读，不运行游戏）

对象为 `D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`（30,103,040 B，sha256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，与 `data/orig/WarGame3.exe.orig` 相同）。

- ASCII 串 `TFloatArmeArmureContainer` 出现 3 次：.rdata 名称串 VA `0x19a8760` 一次、RTTI 两次。RTTI 只有 `.?AVTFloatArmeArmureContainer@IA@Eugen@@`，**没有** `TSingleton<…TFloat…>`。
- 对照：TGameplay 侧除了 `.?AVTGameplayArmeArmureContainer@IA@Eugen@@`，还有 `.?AV?$TSingleton@VTGameplayArmeArmureContainer@IA@Eugen@@$0A@@Meta@Eugen@@`。
- 代码里对 `0x19a8760`（TFloat 类名字符串）的字面引用只有 `0xaa47a4`，位于 `0xaa4740` 的**NDF 惰性包装构造**里；TGameplay 的类名串 `0x19a877c` 在 `0xaa4cc0` 的同一套包装里。这是 NDF 通用注册/包装，**不是伤害调用**。
- 追 TFloat 包装 getter（`0xaa7830`）只到一个调用者（`0xaa7a50`，注册器内部），没有追到伤害/战斗消费者。**当前 exe 的静态追查没有找到读 #113377.Values 的消费者。**
- 归档 RTTI dump（`archive/shelved/reverse_engineering/re_rtti.txt` L7024–7026）一致：`TFloatArmeArmureContainer` 之后紧跟 `TGameplayArmeArmureContainer` 与 `TSingleton<TGameplayArmeArmureContainer>`，没有 `TSingleton<TFloat…>`。同批姊妹档（TGameplay，2026-12-22）也独立复核 UInt32 key、89 同/136 不同、0 入 0 出、无 TSingleton，并在其 `comparison_tfloat` 引用了本档。

> 地址只适用于当前 `FE70E785…` exe；rd_mod 文档里的地址（如 `A9E380`、`CFA2A1`）是在旧版 `5eaa6d61…` exe 上得到的，不能直接搬。语义结论可参考，地址不可参考。

---

## 4. 它可能是什么（假说，均未证）

| 假说 | 支持 | 反对 / 缺口 |
|---|---|---|
| A. 旧版/遗留的 Arme×装甲系数表 | 行键同 Arme 编码；25 列 = raw 0–24（卡面 0–20），像「旧最大装甲 20」时代的表；没有 TSingleton 包装 | 无法解释数值与现行公式冲突（HMG→步兵=0、HE→高甲恒 0.3） |
| B. 第二层/辅助门控（保底、最低伤害、门槛） | 输入同轴；值都是小系数（0.2/0.3/0.8） | 没有任何消费者/公式证据；若为保底也无从解释 0 值 |
| C. UI/军械库/预览用表 | 「Float」可能是浮点/预览版；正式游戏用 TGameplay | 无 UI 代码/文档证据 |
| D. 未接入的残留数据 | 无 TSingleton、无引用、无消费者；行数/列数都是缩水版 | 「无引用」不是证明（TGameplay 也 0 引用） |

**当前倾向：** 不能选一个。数据是「疑似旧版/辅助」，但没有一个正面证据；档案按 needs_test 留待差分实验（§8）。

---

## 5. 怎么用 / 怎么改

**它接不进任何单位。** 全库没有字段能指向它；`/unit` 从单位页点 `Damage → Common → BlindageProperties → TArmorDescriptor` 不会遇到它。要打开只能把它当**顶层独立表**（对象 #113377）来看。

**要动它（仅在隔离实验里）：**

1. 备份/隔离 `data/ndf/everything.ndfbin`；不要动正式存档。
2. 找到唯一对象 **#113377** 的 `Values`。按 **key** 找行（原始顺序是 5,6,7,8,9,0,1,2,3），每行写满 25 个 `Float32`。别按 0..9 位置下标；别试图改成 65 行/30 列。
3. 改动是**全局**的（若引擎读它，全库所有 Arme=该行的弹药都受影响），且**是否生效未证实**。
4. 先按 §8 F1 做「改一格、对比伤害」来判断是否被读，再谈调参。
5. 若你是想改伤害：**用 TGameplayArmeArmureContainer #112746**（65 行、常规 30 列）。别改错表。要改 AP 相关还得走 `TAmmunition.Arme`（穿甲编码）与 `TArmorDescriptor.BaseBlindage`，不是这张 TFloat。

读表的代码级入口（本库标准读法）：

```python
import sys
sys.path.insert(0, r"core")
import ndf_explore as E
m = E.Model(r"data\ndf\everything.ndfbin")
o = next(o for o in m.n.objects if m.cls(o) == "TFloatArmeArmureContainer")
for pid, val in o.props:
    if m.pname.get(pid) == "Values":
        for k, row in val.items:
            print(k.value, [round(x.value, 4) for x in row.items])
```

---

## 6. 坑

1. **别和 TGameplay #112746 混。** 它才是有 rd_mod 证据的正式伤害表（65 行×30 列，key2=25 列）；TFloat 只有 9×25，136/225 个同位置值与正式表不同。不要用 TFloat 推伤害，也不要把它写进 `/unit` 的「伤害矩阵」说明。
2. **0 入边不是「没被用」的证据，也不是「被用」的证据。** TGameplay 也 0 入边却是真表；TFloat 却没有 TSingleton 包装、找不到消费者。只能写「未证实」。
3. **原始 MapList 顺序不是升序**：`[5,6,7,8,9,0,1,2,3]`。按位置读会取错 key。
4. **缺行缺列**：没有 key 4（也有 3 个弹药显式 Arme=4），没有 key 10–64；每行只有 25 列（0–24）。若列=BaseBlindage raw，这只覆盖卡面 0–20 甲；原版在用 raw 25–27（卡面 21–23）没有列。缺省/越界的行为未知——别假设 clamp、0、或回退 TGameplay。
5. **KE row 5–9 五行数值一样，但是 5 条独立行**（不是共享对象）。只改一行只影响那一行；反过来说，想让 AP1–5 同变必须五行都改。也别以为它们是「占位」就忽略。
6. **1.0 不一定是「无修正」**：不知道消费者怎么用，别把 1.0 当 pass-through，也不要在 0.3/0.8 上套 AP/HE 公式。
7. **数值分布像写死的类别系数**：列 4 每行都是 0.2；0.3 只在 HE 行列 5–24；0.8 只在 HE 行列 3。不要凭直觉把它们解释成「特殊装甲档」（如 raw4=车辆0甲）——列语义未证。
8. **旧文档 `docs/NDF_WEAPONS.md` 的「第 62 行 25 列」是错的**：本库实读 25 列的是 **key=2**（其余 64 行 30 列）。别照抄行号。
9. **别把 exe 地址照搬**：rd_mod 的地址来自旧版 `5eaa…`，本机是 `FE70…`（30,103,040 B）。只借语义结论。
10. **没有 TSingleton 不等于已废弃**；同样，有 NDF 类注册不等于被用。别在文档里写「已确认废弃/确认未使用」，等 F1/F2 实验。
11. **`Float` 的命名来源不明**（浮点版？旧版？预览版？）——无资料，不要造故事。
12. **不要 clone 了指望挂上去**：它是顶层对象，没有字段可接；clone 只会得到无人引用的副本。要实验就改唯一对象（全局、隔离副本）。

---

## 7. 证据（可复核）

- **schema**：`schema_reference.json › TFloatArmeArmureContainer` → `objects=1`，唯一属性 `Values`（MapList），used 1/1、fill 1.0、samples `["MapList[9]"]`；同行 TGameplay → objects 1、`MapList[65]`。
- **对象**：#113377；类 id 238；唯一属性 id 1420 `Values`；MapList 9 个 pair，key UInt32，每行 List 25 个 Float32；原始 key 顺序 `[5,6,7,8,9,0,1,2,3]`；225 格。
- **值**：直方图 1.0×110、0×85、0.3×20、0.2×9、0.8×1；逐行全值见 §2.2；只有 5 种行模式。
- **引用**：126,019 对象 / 375 类 / 1,996 属性声明的全量扫描：到 #113377 的 ObjectReference 入边 = **0**；出边 = **0**。两者都是 `top_objects` 顶层对象。
- **对照 TGameplay**：#112746，65 key（0–64）；仅 key2 行 25 列，其余 64 行 30 列（总共 1,945 格）。重叠的 225 格：89 相等、136 不同（示例见 §2.3）。
- **TAmmunition 面**：2,092 个弹药，1,634 有 Arme、458 缺。显式低段计数见 §2.4（0:0、1:37、2:0、3:969、4:3、5:14、6:43、7:26、8:18、9:8）。
- **T-34 链**：#19914 → #21116 → #34656 → #47511 → #59365 → #81262/#81198/#81199/#81199；无字段指向 #113377。
- **exe**：`TFloatArmeArmureContainer` 字符串 3 次、无 `TSingleton<…TFloat…>`；TGameplay 有 TSingleton RTTI；TFloat 类名串的唯一代码引用是 NDF 包装 0xaa4740 里的 `0xaa47a4`（0xaa4cc0 是 TGameplay 的同类包装）；`0xaa7830` getter 只有一个注册器内调用者。未找到 `Values` 消费者。
- **社区/研究**：rd_mod `DATA_MODEL.md` L180–184「另有 TFloat…9行×25列，用途尚待完整确认，不能据其存在认定每次扣血均查两张表」；`CLU_DAMAGE_RESEARCH.md` L40–56 与 `WEAPON_TARGET_SYSTEM.md` L189–190 都写实际物理伤害查 TGameplay；WGRD Toolkit weapons.md/units.md、Internal Values Manual、fandom Damage、Steam 讨论均未提 TFloat。
- **旧文档勘误**：`docs/NDF_WEAPONS.md` L288 说 TGameplay「第 62 行只有 25 列」；实测 25 列的是 key 2，key 62 是 30 列。

---

## 8. 实验规格（均 not_run；待 lead 统一测试通道）

| id | 状态 | 做什么 | 判定 |
|---|---|---|---|
| **F1** | not_run | 隔离副本只改 #113377：`Row[3][5]` 0.3→0.0（TGameplay 同位置=1.0，最易区分乘算）。用 Arme=3 的 HE 打受击面 BaseBlindage=5（卡面 1 甲，如 #81199 面）的目标，记录每发 HP 损失/击杀弹数与原版比较。再还原；另做 `Row[5][5]` 1.0→0.0（KE AP1）对照。 | 若伤害明显下降→TFloat 被读（至少物理伤害）；若完全无变化→该路径不读它。 |
| **F2** | not_run | 整体清零：隔离副本把 #113377 的 225 格全写 0.0（TGameplay 不动），跑混合战斗（小口径、HMG、HE、KE5–9 打不同类型目标），逐项比较 HP 伤害、压制、目标资格。 | 全无变化 → 强提示当前 exe 这些结算不读它；有变化 → 再按 F1 定位。高危、必须隔离+备份。 |
| **F3** | not_run | 缺行/额外行/越界容错：隔离副本给 #113377 加 key=4 行（25 个 1.0）或把某行补到 30 列，观察加载报错、Arme=4 的 3 个弹药/其它弹药是否变化；用 raw 装甲 25+（如 #84729 raw25）的目标看 25 列之外读成什么。 | 记录报错/崩溃/默认值；以游戏行为为准，不从缺省推。 |
| **F4** | not_run | 阳性对照：不改 TFloat，把 TGameplay #112746 的 HE 行 `[3][6]` 0.4→0.0，用 HE 打 2 甲目标，确认当前 exe 确实走 TGameplay。 | 作为 F1/F2 的对照，且校验当前 exe 与旧版 rd_mod 研究的版本差异。 |

---

## 9. 未知 / 开放问题

- **列 0–24 的含义**：最像 `BaseBlindage` raw 装甲列（同宽 25 恰=TGameplay key2 行；类名 ArmeArmure），但无注释、无社区、无代码证实；也可能是「目标分类」列。
- **是否有消费者**：没有 TSingleton、没有 NDF 引用、没找到读 Values 的代码；是遗留/未启用，还是按类型动态查找，均无证据。
- **若被读，怎么与 TGameplay 组合**：乘算？保底？只对某些目标/武器？还是 UI 预览？
- **缺 key4/10–64、缺列 25–29 的 fallback**：0？1.0？回退 TGameplay？越界？原版为何恰好只有 9 行。
- **KE 5–9 五行完全一样、每行列 4 都是 0.2 的原因**；列 4 若=raw4（车辆0甲）时 0.2 的含义。
- **458 个缺 Arme 的弹药是否默认 row 0**（社区称小口径 Arme=0）。
- **原始 key 顺序 `[5,6,7,8,9,0,1,2,3]` 是否有含义**（添加顺序/旧版残留？）。
- **「Float」的命名来源**（浮点版/旧版/预览版）无任何说明。
- 旧文档 `NDF_WEAPONS.md` 的「第 62 行 25 列」是笔误（实测 key2）还是别的版本；建议 TGameplay 档一并改。

---

## 10. 来源

**仓库内**

- `docs/modules/DEEP_PLAN.md` §2（深度档案规格）
- `data/reports/schema_reference.json › TFloatArmeArmureContainer`（第 21676 行起）与 `› TGameplayArmeArmureContainer`
- `docs/NDF_WEAPONS.md` L288（TGameplay 65 行/锯齿/语义未定；「第 62 行」实为 key2 的笔误）
- `docs/UNIT_SCHEMA.md` L551–552（两类概览）
- `docs/modules/02-defense.md`（TBlindageProperties → TArmorDescriptor、BaseBlindage 列号）
- `data/modules/deep/TArmorDescriptor.json`（BaseBlindage raw 2/3/4 特殊档、TGameplay 对照）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L180–184
- `archive/research/rd_mod-src/development/docs/CLU_DAMAGE_RESEARCH.md` L32–56
- `archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md` L189–190
- `archive/shelved/reverse_engineering/re_rtti.txt` L7024–7026（RTTI：TFloat 无 TSingleton，TGameplay 有）
- `data/modules/deep/TGameplayArmeArmureContainer.json` / `.md`（同批姊妹档；其对照节引用本档并独立复核 89/136、UInt32 key）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md` L21–33
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md` L18–33
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md`（Unset 与 0/False 不同）

**社区 / 外部**

- [Wargame Internal Values Manual](https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex)（BaseBlindage 1–4 / 5–34；未提 TFloat）
- [Wargame wiki: Damage](https://wargame.fandom.com/wiki/Damage)（AP×装甲社区公式；未提 TFloat）
- [Steam: How does armor work?](https://steamcommunity.com/app/251060/discussions/0/1698293255133608347)（未提 TFloat）
- 搜索关键词：`TFloatArmeArmureContainer`、`TGameplayArmeArmureContainer`、`ArmeArmure`、`FloatArme`、`Armure` —— 未找到关于 TFloat 语义的公开资料

**本机只读检查**

- `D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`（30,103,040 B，sha256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`，与 `data/orig/WarGame3.exe.orig` 一致）的 RTTI/字符串/反汇编
