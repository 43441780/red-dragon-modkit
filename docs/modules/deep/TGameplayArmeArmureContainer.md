# TGameplayArmeArmureContainer — 玩法武器装甲容器（Arme × 装甲伤害倍率表）

> **一句话：** 全局唯一的数据单例 `#112746`。`Values` 是一张 65 行（`Arme` 0–64）× 最多 30 列（`BaseBlindage` 原始档 0–29）的 Float32 倍率表；它不属于任何单位或模块，没有 ObjectReference 进出，引擎按类型单例取用。改一格 = 改全库所有命中的该 `Arme × 装甲档` 组合。
>
> | 项 | 值 |
> |---|---|
> | 类 / 分组 | `TGameplayArmeArmureContainer` / other |
> | 实例 | **1 个：`#112746`**（无 `ClassNameForDebug`） |
> | 声明属性 | **1 个：`Values`**（prop id 1419，`MapList`） |
> | 状态 / 置信度 | `needs_test` / 确定（结构、计数、公式）；运行时边界待测 |
> | 数据范围 | `data/ndf/everything.ndfbin`：126,019 对象 / 375 类 / 1,996 属性 |
> | 机器可读档案 | [TGameplayArmeArmureContainer.json](../../../data/modules/deep/TGameplayArmeArmureContainer.json) |
> | 分析者 / 日期 | deep-gameplayarmearmour / 2026-12-22 |

---

## 0. 先看结论

1. **它不是模块**：唯一的属性是 `Values`，一个 `MapList<UInt32, List<Float32>>`。全库对 `#112746` 的 ObjectReference 入边 **0 条**、出边 **0 条**；旧 RTTI dump 里它是 `TSingleton<TGameplayArmeArmureContainer>`（与 [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) 7026 行），引擎按类型拿它，而不是经由单位图走到它。
2. **行 = `TAmmunition.Arme` 码**（0–64，未写按 0）：5–34 是 KE（档位 n = Arme−4），35–64 是 HEAT（档位 n = Arme−34），0/1 是小口径/重机枪，3 是 HE，4 是旧式死亡爆炸/仅压制，2 是全零保留行。
3. **列 = 命中面 `TArmorDescriptor.BaseBlindage` 原始档**（0–29），不是卡面装甲：**卡面 = max(0, raw−4)**。raw2 = 步兵、raw3 = 飞机零甲、raw4 = 车辆/直升机零甲、raw5 起才是卡面 1 甲起。
4. **值是物理伤害倍率**，不是最终扣血。KE 行 5–34、HEAT 行 35–64 实读 900+900 格，与社区分段公式逐格核对：KE **0 不符**；HEAT 只有 **10 格**在通用公式上 **+0.5**（n=27–30 × 卡面装甲 21–24）。
5. **全表 65 行、1,945 格**（64 行×30 + **第 2 行**×25；不是旧笔记写的“第 62 行”）。非零 1,385、零 560，77 个不同值，min 0 / max 60。现存 2,092 个弹药只用了 56 个 Arme 值，未出现 `2, 29, 30, 31, 32, 33, 34, 35, 63`；原版单位只用过 raw 2–27 列。
6. **`TFloatArmeArmureContainer` `#113377` 不是第二张伤害表**：9 行（缺 4）×25 列、只有 `{0,.2,.3,.8,1}` 五个值、无 TSingleton、同样 0 引用，用途未定。

---

## 1. 它做什么：在物理伤害结算中的位置

`TGameplayArmeArmureContainer` 是一张**全局静态数据表**，不是执行逻辑的对象。它在物理伤害链里的位置可以画成：

```text
TAmmunition.Arme（0–64，行号）
        │
        ├──► TGameplayArmeArmureContainer #112746 .Values[row][col]  ──►  倍率（Float32）
        │                                                                      │
TArmorDescriptor.BaseBlindage（命中面的 raw 列号，0–29）                         │
                                                                               ▼
物理伤害 = PhysicalDamages × 倍率 × 距离/环境/暴击/… 等原生修正（具体顺序未逐项实测）
```

- rd_mod 的 CLU 调研记录了原生入口：`CFA19C` 从弹药记录读 `Arme`，`CFA2A1..CFA2AD` 使用**全局表**并调用 `A9E380`，所得倍率参与浮点乘算（[CLU_DAMAGE_RESEARCH.md](../../../archive/research/rd_mod-src/development/docs/CLU_DAMAGE_RESEARCH.md) 40–59 行）。`damage_probe.py` 也直接以 `db.read(112746)['Values']` 和 `rows[a['Arme']][2]` 作为证据（[damage_probe.py](../../../archive/research/rd_mod-src/development/tools/runtime/damage_probe.py)）。
- 倍率为 0 不只是面板：CLU 调研还记了 `CF96D0` 调伤害记录构建、`CF96D5..CF96E4` 检查结果 >0 才继续派发；所以 HEAT 对步兵列 2 的 0 是真正的“零伤害路径”。
- 它**不负责**：命中概率、物理伤害基础值、距离/溅射、压制（那是另一套）、装甲面选择（由 `TBlindageProperties` 四向 + 引擎命中面决定）；也不负责 HP 上限。
- **它没有对象引用**：它不是 `TAmmunition` 的属性、不是 `TArmorDescriptor` 的属性，也不是单位 `Modules` 的成员。别在 `/unit` 的对象闭包里找它——走不到是正常的。

---

## 2. 唯一实例与存储结构

| 项 | 实读 |
|---|---|
| 实例数 | **1**（`class-objs TGameplayArmeArmureContainer` → `#112746`） |
| 类 ID | 236 |
| 声明属性 | `Values`（prop id 1419） |
| 填充 | 1/1 = 1.0，无 T_UNSET |
| 属性类型 | `MapList`：key = `UInt32`，value = `List`，元素 `Float32` |
| 行键 | 0..64 各 1 次，无重复、无缺 |
| 行数/列数 | 65 行；**64 行 30 列 + 行 2 25 列** = 1,945 格 |
| 值分布 | 非零 1,385 / 零 560；四舍五入后 77 个不同值；min 0，max 60 |
| 二进制 MapList 顺序 | 非排序：`[5, 14, 44, 15, 45, 16, 46, 17, 47, 18, 48, 19, …]`（首项是 **5**） |
| ClassNameForDebug | 无（按 ID/类找，不要按名字找） |
| 入边 / 出边 | **0 / 0**（全库 126,019 对象递归扫描） |
| RTTI | 有 `TSingleton<TGameplayArmeArmureContainer>`；`TFloatArmeArmureContainer` 没有 |

**MapList 顺序是坑**：外层 `items` 的第一个 key 是 5，不是 0。读它必须先按 key 建索引（`{k.value: [x.value for x in v.items] for k, v in val.items}`），不能按“第 i 项就是第 i 行”。

读取命令（只读）：

```powershell
python core\ndf_explore.py props TGameplayArmeArmureContainer
python core\ndf_explore.py class-objs TGameplayArmeArmureContainer
python core\ndf_explore.py object 112746 --depth 2
```

（`object 112746` 的输出被 `render` 截断成前 6 列；完整 65 行要自己读 `Values`。）

**它在别处没有副本**：`data/ndf/everything.ndfbin` 是工作区里唯一的主数据；没有其他类持有 `TGameplayArmeArmureContainer` 类型或 `#112746` 的引用。全库对象计数、schema 条目与 cls 计数三者一致：objects=1。

### 2.1 声明（全部属性）

| 属性 | 类型 | 填充 | 说明 |
|---|---|---|---|
| `Values` | `MapList<UInt32, List<Float32>>` | 1/1 | 本类**唯一**的属性；结构、语义、公式见下 |

`key_fields` 已覆盖全部声明属性（1 个）。`Values` 内没有 ObjectReference、没有 TableString、没有布尔；不要在这个类里找 `Armor`/`Damage` 之类的命名属性。

---

## 3. 行列轴怎么读

### 3.1 列轴：目标命中面的 `BaseBlindage` 原始档

列下标 = 命中面 `TArmorDescriptor.BaseBlindage` 的**原值**。卡面装甲是显示层：`卡面 = max(0, raw − 4)`。[TArmorDescriptor.md](TArmorDescriptor.md) 与 [TBlindageProperties.md](TBlindageProperties.md) 已从 T-34、T-80、Challenger 2 等实读确认；本轮把 576 条面引用再按 raw 统计了一次。

| raw 列 | 显示卡面 | 语义 | 原版单位使用情况 |
|---:|---:|---|---|
| 0 | 0（max(0,−4)） | 表中无对应 TArmorDescriptor；行3 的 c0=.25 是唯一非零 c0/c1 | **未用** |
| 1 | 0 | 存在 raw1 的 TArmorDescriptor，但 0 入边 | **未用** |
| 2 | 0 | **步兵特殊档**（#81334，四向） | 用（4 个面引用） |
| 3 | 0 | **飞机零甲档**（#91337，四向） | 用（4 个面引用） |
| 4 | 0 | **车辆/直升机零甲档**（#81311） | 用（20 个面引用） |
| 5–27 | 1–23 | 普通装甲档；raw27 = 卡面 23 | 用（raw27 只有 Challenger 2 正面 #83022，1 个面） |
| 28–29 | 24–25 | **列存在于表中**（30 列的下标 28/29），对应 TArmorDescriptor raw28/29 也存在 | **0 引用/未用** |
| 30–34 | 26–30 | TArmorDescriptor #113245–#113251 存在但 0 引用；**表没有这些列** | **未用，越界未知** |

- 144 个 `TBlindageProperties` 的 576 个面引用只覆盖 raw 2–27 这 **26 个值**；按 raw 的引用次数：2×4、3×4、4×20、5×61、6×126、7×96、8×62、9×31、10×28、11×20、12×18、13×13、14×13、15×9、16×10、17×9、18×5、19×7、20×6、21×5、22×5、23×4、24×7、25×4、26×4、27×1，另外 #94080 缺 BaseBlindage ×4（FOB 专用）。
- 2,259 个带 Damage 的 TUnite 描述符最终各到达恰好 1 个 `TBlindageProperties`；即每个受击面都只选这 26 个在用 raw 之一（或 FOB 的缺失值）。
- **别把 raw2/3/4 当同一个“0 甲”**：三者卡面都显示 0，但表列不同（HEAT 对 raw2=0，对 raw3/4=2n；HE 对 raw2=1.0，对 raw6/卡面2=.4）。想让载具“0 甲”写 raw4，而不是 2/3/0。
- **FOB**：23 个 Building_FOB 的装甲组 #81094 四向指 #94080，而它没有 BaseBlindage；此时引擎取哪一列毫无数据样本（见开放问题）。

> 旧笔记（[NDF_WEAPONS.md](../../NDF_WEAPONS.md) 288 行、[NIGHT_SHIFT.md](../../../archive/shelved/docs/archive/plans/NIGHT_SHIFT.md) 60–66 行）说“列不是装甲等级，因为 Arme0/1 在装甲1列都是0”。这是把 **raw 列号**当成了**卡面装甲号**：实读 raw5（卡面 1 甲）row0=.1、row1=.5，正是社区所说的“对 1 甲 10%/50%”。本档案已纠正。

### 3.2 行轴：`TAmmunition.Arme` 码

2,092 个 TAmmunition 中 1,634 个显式写了 `Arme`，458 个未写按 **0 行**（小口径）处理。按弹药数的行族：

| Arme 码 | 家族 | 档位 n | 弹药数 | 使用/备注 |
|---:|---|---:|---:|---|
| 0 | 小口径（未写默认） | — | 458 | 全部为未写值；raw2 步兵=1.0 |
| 1 | 重机枪 HMG | — | 37 | raw2=1.0、raw5=.5 |
| 2 | 保留/全零 | — | **0** | 只有 25 列（0..24），无弹药使用 |
| 3 | HE | — | 969 | 最主流；分档表见 §4.3 |
| 4 | 旧式死亡爆炸/仅压制 | — | 3 | #20883/#20901/#21005；DEPRECATED DeathExplosionAmmo，无 PhysicalDamages |
| 5–28 | KE | 1–24 | 316 | 正在用；n=Arme−4 |
| 29–34 | KE | 25–30 | **0** | 表中有正常数值，但无弹药 |
| 35 | HEAT | 1 | **0** | 表中有值，无弹药 |
| 36–62 | HEAT | 2–28 | 309（含 64） | 正在用；n=Arme−34 |
| 63 | HEAT | 29 | **0** | 无弹药 |
| 64 | HEAT | 30 | 11 | 在用最高 HEAT 档 |
| 合计 | | | **2,092** | KE 316 + HEAT 309 + 行0 458 + 行1 37 + 行3 969 + 行4 3 |

未出现（9 个）：**2, 29, 30, 31, 32, 33, 34, 35, 63**。

**`Arme` 不是显示 AP、更不是 `PhysicalDamages`**：
- KE：`n = Arme − 4`（5–34 → 1–30）
- HEAT：`n = Arme − 34`（35–64 → 1–30）
- 卡面显示 AP = `n × PhysicalDamages`
- 表只按 `Arme` 行查；`PhysicalDamages` 是之后另乘的伤害基础量。T-34 AP 的 `Arme=44` → HEAT n10，`PD=1.0` → 卡面 AP10；并不是“44 穿”。

---

## 4. 矩阵里的数：完整规则

所有数值均为 Float32；下面写成干净小数（`0.10000000149…` 只是 Float32 的 0.1）。

### 4.1 KE：行 5–34（n = Arme−4，1–30）

对列 c（0–29）与档位 n：

```text
c = 0, 1, 2          → 0
c = 3 或 4           → 2 × n       （raw3 飞机零甲、raw4 车辆零甲）
c = 5                → n           （卡面 1 甲）
c = 6..29, a = c−4   → 若 a > n：0
                        否则：(n − a) / 2 + 1
```

- 逐格核对：30 行 × 30 列 = **900 格，0 格不符**。
- 例：行 5（n1）`[0,0,0,2,2,1,0,…]`；行 14（n10）`[0,0,0,20,20,10,5,4.5,4,3.5,3,2.5,2,1.5,1,0,…]`；行 34（n30）到 c29 仍为 3.5。
- 与社区表一致：装甲 0 → 2AP；装甲 1 → AP；装甲 > AP → 0；其余 `(AP−装甲)/2+1`（这里 AP 即档位 n）。注意“装甲”是卡面值 = raw−4。

### 4.2 HEAT：行 35–64（n = Arme−34，1–30）

```text
c = 0, 1, 2          → 0
c = 3 或 4           → 2 × n
c = 5                → n
c = 6..29, a = c−4, d = n − a
    d ≤ 0            → 1                 （保底 1，破甲打不穿也能磨 1）
    1 ≤ d ≤ 9        → d / 2 + 1
    d ≥ 10           → d − 4
```

- 逐格核对：900 格中 **890 格符合上式**，**10 格例外**（都 +0.5）：

| n（Arme） | 卡面装甲 a（raw 列） | 通用公式 → 表中值 |
|---:|---:|---|
| 27 | 21（25） | 4.0 → **4.5** |
| 28 | 21（25） | 4.5 → **5.0** |
| 28 | 22（26） | 4.0 → **4.5** |
| 29 | 21（25） | 5.0 → **5.5** |
| 29 | 22（26） | 4.5 → **5.0** |
| 29 | 23（27） | 4.0 → **4.5** |
| 30 | 21（25） | 5.5 → **6.0** |
| 30 | 22（26） | 5.0 → **5.5** |
| 30 | 23（27） | 4.5 → **5.0** |
| 30 | 24（28） | 4.0 → **4.5** |

- 社区 [COMBAT_MODEL.md](<../../../archive/research/rd_mod-src/modern data/COMBAT_MODEL.md>) 把这段写成“AP27–30 对装甲 20–24 高穿上翘”，本表实读的例外是 **a=21..24**（raw25..28），不是从 a20 起。
- 原版实际能走到的例外只有 n=27/28/30 × a=21..23（n29 与 raw28 无弹药/单位在用）；但公式/工具要全带上。
- 边界与社区一致：HEAT 在 d≤0 时**保底 1**，而 KE 是 0；这是刻意的原版设计，不要合并。

### 4.3 特殊低行：0、1、2、3、4

**行 3 = HE**（实读 30 列）：

```text
c:      0     1   2   3   4   5    6    7    8    9    10   11   12..17  18..29
value: .25   0   1   1   1   1   .4   .3   .2  .15   .1   .1   .05     .01
```

- 对 raw2（步兵）= **1.0**；raw3 飞机零甲=1.0；raw4 车辆零甲=1.0；raw5 卡面1=1.0；raw6 卡面2=.4；……raw18 起（卡面14+）=.01。
- 与 [COMBAT_MODEL.md](<../../../archive/research/rd_mod-src/modern data/COMBAT_MODEL.md>) 的 HE 表（卡面0–1→1.0、2→.4、3→.3、4→.2、5→.15、6–7→.1、8–13→.05、14+→.01）在 raw=卡面+4 后吻合；**raw2 步兵列=1.0 是额外特例**（不是 .4）。
- c0=.25、c1=0 只在未使用的 raw0/1 有区别，原版没有单位落到这两列。

**行 0 = 小口径；行 1 = HMG**（都只有 raw2–5 非零，raw6+=0）：

| 行 | c2（步兵 raw2） | c3（飞机0 raw3） | c4（车辆0 raw4） | c5（卡面1 raw5） | c6+ |
|---:|---:|---:|---:|---:|---:|
| 0 小口径 | 1.0 | 0.1 | 1.0 | 0.1 | 0 |
| 1 HMG | 1.0 | 0.5 | 1.0 | 0.5 | 0 |

**行 2 = 全零，且只有 25 列**（c0..24）；无弹药使用。**行 4 = 一个更缓的 HE 形衰减**：

```text
c2..5=1；c6=.95,c7=.9,c8=.85,c9=.8,c10=.75,c11=.7,c12=.65,c13=.6,c14=.5,c15=.4,
c16=.3,c17=.2,c18=.15,c19=.1,c20..29=.05；c0=c1=0
```

行 4 只被 3 个 `Arme=4` 的 DEPRECATED 弹药使用（#20883/#20901/#21005）；它们**都没有 PhysicalDamages**，只有 `SuppressDamages=180`、`TirIndirect=True`，经 `TUniteAuSolDescriptor.DeathExplosionAmmo` 被 1,608 个单位引用（226 + 1220 + 162 条）。所以行 4 的缓衰减是不是真的参与物理伤害，无样本可证（见开放问题）。标签“仅压制（死亡爆炸）”来自 [TAmmunition.md](TAmmunition.md) 的字段表。

### 4.4 典型样本：T-34（一份表怎么用到具体单位）

`Unit_T34_85M #19914 → … → TBlindageProperties #59365 → 前 #81262=7、侧 #81198=6、后 #81199=5、顶 #81199=5`。它的三份弹药与在本表里查到的倍率：

| 弹药 | `Arme` | PD | 前 raw7（卡面3） | 侧 raw6（卡面2） | 后/顶 raw5（卡面1） | 步兵 raw2 |
|---|---:|---:|---:|---:|---:|---:|
| AP #87905 | 44 → HEAT n10 | 1.0 | **4.5** | **5.0** | **10.0** | 0 |
| HE #87906 | 3 → HE | 3.0 | **0.3** | **0.4** | **1.0** | 1.0 |
| MG #81197 | 1 → HMG | 0.75 | **0** | **0** | **0.5** | 1.0 |

所以只算“PD × 表值”这一步：AP 正面 `1.0×4.5=4.5`、HE 正面 `3.0×0.3=0.9`、MG 打侧/后/顶以外 `0`；距离/环境/暴击等还要再乘（未逐项实测）。这套数就是“穿甲不是全部”的直接例子：显示 AP10 的 85mm HEAT 打自己正面 raw7 只乘 4.5，打后/顶 raw5 乘 10（=n）；打步兵 raw2 则是 0。

### 4.5 其它可复算的样本

- **CLU**：猎人 #18889 四向 raw2（步兵）；`Arme40`（HEAT n6，如 Mk 20 Rockeye II #91334）列 2 = **0**；`Arme42`（n8，如 CBU-87 #92012）列 2 = **0**；`Arme3`（HE #85339、FAB 500 #92584）列 2 = **1.0**。所以“集束弹提高反步兵伤害”不能只加 `PhysicalDamages`；见 [CLU_DAMAGE_RESEARCH.md](../../../archive/research/rd_mod-src/development/docs/CLU_DAMAGE_RESEARCH.md)。
- **最高装甲**：raw27（Challenger 2 正面 #83022，卡面23）。HEAT n30（`Arme64`）对 raw27：公式 `(30−23)/2+1=4.5`，加特例 +0.5 → **5.0**；KE n30 对 raw3/4 给 2n=**60**（全表最大）。
- **PD 不是固定 1**：2,092 个弹药中 1,996 个写了 PD，范围 0.5–2,000,000（极端 HE 可到 2,000,000；行 5–9 也有 PD 5–350 的样本）。因此 60 只是倍率，不能当“每发 60 血”。

---

## 5. 引用关系、查找路径与怎么改

### 5.1 关系

```text
TGameplayArmeArmureContainer #112746
  references        : []        （没有 ObjectReference 出边）
  referenced_by     : []        （全库 126,019 对象递归扫描：0 条 ObjectReference 入边）
  semantic consumers: TAmmunition.Arme（行） × TArmorDescriptor.BaseBlindage（列），由引擎全局查表
```

- **入边 0**：没有 `Foo.Container → #112746` 这种字段。旧浅层文档的“引擎按类型取的单例”现在有 RTTI 佐证：`TSingleton<TGameplayArmeArmureContainer>`（re_rtti.txt:7026）。
- **出边 0**：它只放 UInt32 key 和 Float32 list，不引任何对象。所以它不可能被 `/unit` 的对象树遍历到；需要“全局表”入口。
- **语义消费者不等于对象边**：`TAmmunition.Arme` 和 `TArmorDescriptor.BaseBlindage` 都是整数枚举，本身不是引用。rd_mod 的原生路径：`CFA19C` 读 `Arme` → `CFA2A1..CFA2AD` 用全局表调 `A9E380` → 倍率参与浮点乘算。
- **间接宿主**：`TAmmunition` → `TMountedWeaponDescriptor` → `TTurret*` → `TWeaponManagerModuleDescriptor` → unit →（另一条链）`TModernWarfareDamageModuleDescriptor → Common → BlindageProperties → TArmorDescriptor`；这两条链在“开火命中”处才会合，并查此表。

### 5.2 怎么用 / 怎么改

**读：**
1. `python core\ndf_explore.py class-objs TGameplayArmeArmureContainer` → `#112746`。
2. `python core\ndf_explore.py object 112746 --depth 2` 看结构（`render` 只显示前 6 列；完整表用 `core/ndf_explore.py` 的 `Model` 读 `Values.items`，按 key 建 dict）。
3. 在 `/unit` 编辑器中：从 T-34 走到 `TBlindageProperties.…` 只能看到 `TArmorDescriptor.BaseBlindage`（列）；要看到行列组合，需要新增一个“全局 Arme×装甲表”页面，按 `TAmmunition.Arme` 和 `TArmorDescriptor.BaseBlindage` 旁注显示。**不要**改单位闭包去硬加一个 ObjectReference。

**改：**

| 想改什么 | 该动哪 | 注意 |
|---|---|---|
| 只改一种弹药的伤害曲线 | clone `TAmmunition`，改 `Arme`（换行/换 KE·HEAT·HE 家族）；按需改 `PhysicalDamages` | Arme 同时决定显示 AP 与伤害行；显示 AP=n×PD。不要直接改共享的 `Arme` 行表、也不要改原弹药 |
| 只改一种目标的装甲 | clone `TArmorDescriptor` → 改 `BaseBlindage`（列）→ 逐层 clone `TBlindageProperties/Common/Damage` 并回接 | 改列号是 raw；想卡面 N 就写 N+4（N≥1），车辆零甲写 4。有共享链（T-34 组 33 单位等） |
| 全局改某族对所有装甲/对步兵的伤害 | 编辑 `#112746.Values[row][col]`（Float32 倍率） | 影响全库所有该组合；不可 clone/不能只对一辆车生效；写完用 §4 公式核对整表 |
| 全局改到某一行某几列 | 同上 | 推荐只改已用组合（行 0/1/3/4、5–28、36–62、64；列 raw2–27），改未用行/越界列风险高 |

**不要做的事：**
- ❌ 为“让一辆车单独用新表”而复制一个 `TGameplayArmeArmureContainer` 对象并试图 `link` 到单位——没有 ObjectReference 字段可接，引擎按类型单例，新增同类型对象的后果未知。
- ❌ 把 `Values` 当 65×30 固定数组来写；行 2 只有 25 列。新增行/列不是数据能承诺的。
- ❌ 把旧 NDF_WEAPONS.md 的“列不是装甲/第62行”当结论；本档案已用实读纠正（见 §3.1、§8）。
- ❌ 只改 `row0` 而不检查 458 个未写 `Arme` 的弹药（它们都在用 row0）。
- ❌ 用 `TFloatArmeArmureContainer` 当第二张伤害表；它和本表没有已验证的关系。

**编辑器建议**：给 `/unit` 或表编辑器加一个专门的只读/可编辑矩阵页：
- 行表头三列：`Arme`、家族（小口径/HMG/保留/HE/KE n/HEAT n/旧死亡爆炸）、弹药数；标灰未用行。
- 列表头：`raw`、卡面、语义（步兵/飞机0/车辆0/装甲1…）、在用面引用数。
- 高亮 raw2/3/4 与特殊 10 格；行 2 的 25 列要单独显示；修改前弹出“全局生效、影响 N 个弹药/单位”警告。

---

## 6. 与 TFloatArmeArmureContainer 对照

同批的 `TFloatArmeArmureContainer` 已交档案：[TFloatArmeArmureContainer.json](../../../data/modules/deep/TFloatArmeArmureContainer.json) / [TFloatArmeArmureContainer.md](TFloatArmeArmureContainer.md)（`deep-floatarmearmour`，2026-12-22，confidence 不确定）。双方各自实读、互相核对一致：

| 项 | `TGameplayArmeArmureContainer` | `TFloatArmeArmureContainer` |
|---|---|---|
| 实例 | 1：`#112746`（class 236） | 1：`#113377`（class 238） |
| 属性 | 仅 `Values`（1419） | 仅 `Values`（1420） |
| 结构 | 65 行（0..64）×30 列，唯行 2=25 列 | 9 行（0,1,2,3,5,6,7,8,9；缺4）×25 列 |
| 值 | Float32；77 个不同值；0…60 | Float32；5 个不同值 `{0,0.2,0.3,0.8,1.0}` |
| 非零/零 | 1,385 / 560 | 140 / 85 |
| 入/出边 | 0 / 0 | 0 / 0 |
| RTTI | `TSingleton<TGameplay…>` | 只有 `TFloat…` 类名；无 TSingleton |
| 语义 | 已验证：伤害倍率矩阵 | **未定**；不能当第二张伤害表 |

两个 `Values` 的外层 key 实际类型都是 `UInt32`、内层元素都是 `Float32`（原版 NDF 类型）。TFloat 的 225 个同位置格里 **89 格**与本表相同、**136 格**不同（本人复算；TFloat 档案同），所以即使按相同行列去读，它也不是本表的子集/副本。

TFloat 实读行内容（用于将来比对；列 c0..24）：

```text
0: [0,0,1,1,.2, 0 ×20]
1: [0,1,0,0,.2, 0 ×20]
2: [0,0,0,0,.2, 0 ×20]
3: [1,0,1,.8,.2, .3 ×20]
5: [0,0,0,1,.2, 1 ×20]   # 行 6、7、8、9 与行 5 完全相同
```

- 它**只覆盖 Arme 0–3、5–9**（缺 4，缺 10–64），可能只服务某个低 Arme/特殊场景。`rd_mod DATA_MODEL.md:183` 明确：“用途尚待完整确认，不能据其存在认定每次扣血均查两张表”。
- 本表的结论不受 TFloat 影响：物理伤害主链查的是 TGameplay；TGameplay 的 0 入边/0 出边和 TSingleton 都只对 TGameplay 成立。

---

## 7. 坑（易错点清单）

1. **全局单例，不是模块**。全库 0 条 ObjectReference 指向它；改 `Values` 是全库全局改动，不能按单位 clone/接引用。
2. **列 = raw `BaseBlindage`，不是卡面**。`卡面 = max(0, raw−4)`；raw5=卡面1。旧笔记的“列不是装甲”是把 raw 列号当卡面号，错的（见 §3.1）。
3. **行 = `Arme` 码，不是显示 AP、不是 PD**。KE n=Arme−4、HEAT n=Arme−34；显示 AP=n×PD。改 Arme 会换伤害家族（KE/HEAT/HE），比改一个倍率的影响大。
4. **raw2/3/4 不是同一个 0 甲**。HE 对 raw2=1.0；HEAT 对 raw2=0；KE 对 raw2=0；raw3/4 对 HEAT 都是 2n，对 HE 都是 1.0。要“0 甲车”写 raw4。
5. **行 2 只有 25 列（不是第 62 行）且全零**。无弹药用；按 30 列硬读会在列 25–29 越界。工具必须按每行实际长度处理。
6. **列只有 0–29（30 列）**。TArmorDescriptor 的 raw28–34 存在但未用；raw30–34 直接无列。未知是截断/回退/崩溃；不要认为“字段能存 34，表就能算 34”。
7. **KE 与 HEAT 的零值规则不能合并**：KE 装甲>档位 → 0；HEAT AP−装甲≤0 → **1 保底**。
8. **HEAT 有 10 格 +0.5 特例**（n27–30 × 卡面装甲21–24/raw25–28）。不带特例复算会错 10 格；COMBAT_MODEL 的“20–24”措辞应更正为 21–24。
9. **HE 对 raw2 是 1.0，不是 .4**。不要拿“HE 表卡面0→1.0、卡面1→1.0、卡面2→.4”直接套 raw2（raw2 是步兵档，不是 2 甲）。
10. **表值是倍率，不是伤害**。PD 可以到 2,000,000；行 5–9 也有 5–350。`60` 表示 ×60；`4.5` 是 AP10 打 3 甲的倍率，不是固定 4.5 血（距离/暴击另计）。
11. **MapList 二进制顺序乱序**（首项 key5）；按位置读会串行。读前按 key 建 dict。
12. **Float32 噪声**：0.10000000149 / .30000001192 / .40000000596 是 0.1/0.3/0.4；比较容差 1e-4，写回用干净小数。不要“修”成奇怪长小数。
13. **TFloat #113377 不是第二张表**。9×25、5 个值、无 TSingleton；不要把它和 TGameplay 混改或做“备用表”。
14. **没有 ClassNameForDebug**：`object TGameplayArmeArmureContainer` 找不到；用 `object 112746` / `class-objs`。
15. **FOB 的 #94080 缺 BaseBlindage**：23 个 FOB 的装甲链没有可用列；是否用列 0、跳过伤害或特判，未知。不要把本表当 FOB 伤害已解决。
16. **行 4 不是通用 HE**：3 个 `Arme=4` 弹药均无 PD、DEPRECATED、经 DeathExplosionAmmo 被 1,608 单位引用；其缓衰减序列在物理伤害里是否生效，无样本。
17. **距离 AP**：社区说 KE AP 每近 175m +1；但 rd_mod 记 `CFA19C` 是直接读 `Arme`。这可能是读表前改行、另乘或旧口径，见 GAC-09；不要直接写“表只按固定 Arme 查”就以为近距也精确。
18. **构建不一致**：rd_mod 调查用 EXE SHA256 `5eaa6d…`；本机 Epic 版可读 EXE 是 `fe70e785…`。rd_mod 的 A9E380/CFA19C 地址只能作跨构建旁证；本档案没有在现构建重下断点。

---

## 8. 证据与复核

- **声明/填充**：`schema_reference.json` 21658 起：`objects=1`，`props=[Values MapList used1 total1 fill1.0 samples MapList[65]]`；`ndf_dictionary` 同。everything.ndfbin：class 236，`#112746` 只写 `Values`（prop 1419），无 `T_UNSET`。
- **结构**：65 个唯一 UInt32 键 0..64；64 行×30 + 行 2×25 = 1,945 个 Float32；非零 1,385、零 560；四舍五入后 77 个值；min 0、max 60。MapList 顺序 `[5,14,44,15,45,16,…]`。
- **引用**：全库 126,019 个对象递归展开 List/MapList/Map 后，指向 `#112746` 的 ObjectReference = **0**；`#112746` 自身的 ObjectReference = **0**。`#113377` 同样 0/0。
- **RTTI**：`re_rtti.txt:7024` `TFloatArmeArmureContainer`；`:7025` `TGameplayArmeArmureContainer`；`:7026` `TSingleton<TGameplayArmeArmureContainer>`；无 `TSingleton<TFloat…>`。本机 Epic EXE 字符串含 `TSingleton@VTGameplayArmeArmure` 1 次、`TSingleton@VTFloatArmeArmure` 0 次。
- **行轴**：2,092 个 TAmmunition 中 Arme 未写 458（→行 0），显式分布见 §3.2；未出现 `{2,29,30,31,32,33,34,35,63}`；KE 5–28 共 316，HEAT 36–62+64 共 309（含 64 的 11）。
- **KE 复核**：30 行×30 列 = 900 格，套 §4.1 的公式（含 c0/c1/c2=0）**0 格不符**。
- **HEAT 复核**：900 格，套 §4.2 的公式只有 **10 格**不符，恰为 n27–30 × a21–24 的 +0.5；其余 890 格相符。
- **HE 行 3**：30 列实读 `[.25,0,1,1,1,1,.4,.3,.2,.15,.1,.1,.05×6,.01×12]`；与社区 HE 分档表在 raw−4 后一致（raw2 步兵额外 1.0）。行 0/1/2/4 见 §4.3。
- **列轴**：35 个 TArmorDescriptor 的 BaseBlindage 1–34 各 1 个 + #94080 缺；144 个 TBlindageProperties 的 576 个面引用只落 raw2–27（26 个值，raw27 仅 Challenger 2 正面 1 次）。原始数据与 [TArmorDescriptor.md](TArmorDescriptor.md)、[TBlindageProperties.md](TBlindageProperties.md) 复核一致。
- **T-34 样本**：见 §4.4（三条弹药 × 四向 × PD；另 raw2）。源链 #19914→#21116→#34656→#47511→#59365→#81262/#81198/#81199/#81199。
- **CLU**：Arme40/42 列 2 = 0；Arme3 列 2 = 1（CLU 调研 + 本表实读）；`damage_probe.py` 有同样断言。
- **行 4 来源**：3 个弹药 #20883/#20901/#21005，均无 PhysicalDamages，SuppressDamages=180、TirIndirect=True；入边全部是 `TUniteAuSolDescriptor.DeathExplosionAmmo`（226+1220+162=1,608）。
- **TFloat**：#113377 的键/值/行列数与本人及 `deep-floatarmearmour` 实读一致；其已交档案 [TFloatArmeArmureContainer.json](../../../data/modules/deep/TFloatArmeArmureContainer.json) 的 225 个同位置格复核为 89 同/136 不同（本人复算同）。`DATA_MODEL.md:183` 记其用途未确认。
- **旧结论纠错**：`NDF_WEAPONS.md:288` / `NIGHT_SHIFT.md:60–66` / `HANDOVER.md:2413–2415` 的“列不是装甲”“第62行25列”均已证伪（见 §3.1、§4）。

> 所有动态路径（边界、距离、FOB、行4、TFloat）都只到静态/文档证据；本档案没有启动游戏。tests 全部 `not_run`，由 lead 的统一测试通道执行。

---

## 9. 实验规格（全部 not_run）

| ID | 做什么 | 预期 / 判定 |
|---|---|---|
| **GAC-01** | 复制 `Unit_T34_85M`，克隆 AP #87905 为 `g_ap`（PD1.0），`Arme 44→54`（HEAT n10→n20），同距离同目标（原版 T-34 正面 raw7）各打 ≥10 发，比每发扣血；另克隆 `Arme 44→50`（显示AP16，HEAT n16）作排除“显示AP当行”的对照。 | n10 倍率 4.5；n20 对 a3：d=17→**13.0**。若实测 =13×PD 而不是 4.5，行=Arme 得证。 |
| **GAC-02** | 克隆 T-34 的 #34656/#47511/#59365，前向 TArmorDescriptor 依次指 raw4(#81311)、raw5(#81199)、raw7(#81262)、raw27(#83022 或克隆改值)，用固定 AP #87905 正面射击，记每发伤害与卡面。 | raw4→2×10=**20**、raw5→**10**、raw7→**4.5**、raw27→**1**。卡面应 0/1/3/23，证明 raw≠卡面。 |
| **GAC-03** | 固定 HE #87906（Arme3/PD3.0），打克隆前甲 raw2(#81334)、raw3(#91337)、raw4(#81311)、raw5(#81199)、raw6(#81198)；再用 HEAT Arme40/42 打 raw2。 | HE 倍率 1/1/1/1/.4 → 扣血 3.0/3.0/3.0/3.0/1.2；raw2 不是 .4；HEAT 对 raw2=0。 |
| **GAC-04** | 克隆高穿弹药令 Arme=64（HEAT n30）与 Arme=62（n28），打前向 raw25(装甲21)/raw26(22)/raw27(23)/raw28(24，需克隆 TArmorDescriptor 写 28) 的克隆 T-34。 | n30×a21/22/23=**6.0/5.5/5.0**；n28×a21/22=**5.0/4.5**。若实测等于通用公式而非+0.5，说明特例没被读到或索引不同。 |
| **GAC-05** | （隔离副本，高风险）①克隆弹药 Arme=2，打 raw7；②打 raw27（行2只有25列越界）；③克隆装甲 BaseBlindage=30 用正常弹药打（30列越界）。 | ① 0 伤害；②③ 未知：看是崩溃/报错/0/回退某列/截断。只在隔离副本做。 |
| **GAC-06** | 隔离副本只把 `#112746.Values[44][7]` 4.5→1.0（不 clone 表、不动引用）；T-34 AP 打原版 T-34 正面；再换另一把 Arme44 武器/另一辆 raw7 目标；对照 raw6 应保持 5.0。另试新增第二个 TGameplay 对象能否被选。 | 预期所有 Arme44×raw7 的命中都从 4.5→1.0、raw6 不变；证明 TSingleton 全局生效、无引用也可改全库；新增副本不被使用。 |
| **GAC-07** | TFloat 探针：隔离副本把 `#113377.Values[3][4]` 0.2→1.0（或整表清零），重复 GAC-01 普通直射；若无变化，再试 Arme0/1/3 与 KE n1–5 的近距/对甲场景。 | 普通 AP/HE 伤害应不变（不是第二张伤害表）；若某特殊场景变化，才反推其语义。 |
| **GAC-08** | 选一个无 PhysicalDamages 的 Arme3 弹药，克隆后改 `Arme 4` 并补 `PhysicalDamages=1.0`（保留合法射程/HitRoll），打 raw2/4/6/7/14 的克隆 T-34，与 Arme3 同条件对照。 | 若查 Values[4]：raw4/5=1、raw6=.95、raw14=.5；若行4永不参与物理结算，则无伤害/异常。 |
| **GAC-09** | 取一把纯 KE 主炮（Arme 20–28，n≈16）在最大射程与 1/4 射程各打 raw7/raw12 目标，记每发伤害并用表公式反推实际 n；另用 Arme44 HEAT（不随距离）作对照。 | 若近距离 n 比远距离高约 1/175m，说明引擎查表前按距离改行或另有乘算；否则社区“距离+AP”需重审。 |

---

## 10. 未解问题

1. **越界**：raw30–34 的 TArmorDescriptor 存在但矩阵只有 30 列（0–29）；行 2 只有 25 列。引擎在 raw≥30、或 Arme=2×raw≥25 时是截断、夹末列、0、抛错还是崩溃，未测；原版最大在用 raw27。
2. **未用行 2、29–35、63**：保留行/历史占位/删除残留？行 2 为何只有 25 列且全零？数据不能回答。
3. **行 4 的语义**：3 个 `Arme=4` 弹药都是 DEPRECATED 死亡爆炸弹药，无 PD；缓衰减序列是否算物理伤害、是否只做压制，未测（GAC-08）。
4. **距离**：COMBAT_MODEL 说 KE AP 每近 175m +1（本机未复测），CLU 调研则记 `CFA19C` 直接读 `Arme`。引擎是否在读表前改行/加值，还是旧口径，需 GAC-09。
5. **PD≠1 的复合**：PD 可到 2,000,000（HE 极端）、行 5–9 有 5–350 的样本。是否严格按“PD×表值×其它”参与结算，只有静态与公式旁证，未实测（GAC-01）。
6. **TFloat 的角色**：9×25、5 个值、无 TSingleton、只覆盖 Arme0–3/5–9 缺4；可能是低 Arme/次级伤害系数，但消费者未定位。若它真的参与某条伤害，现有“只查 TGameplay”的模型会漏一层。
7. **FOB/建筑**：23 个 Building_FOB 的装甲 #81094→#94080 没有 BaseBlindage；取哪一列、是否绕过本表未知。
8. **raw1 与 raw28–34 的 TArmorDescriptor 为何存在却不用**：是历史遗留还是未启用内容？未知。
9. **458 个未写 Arme 默认 0 行**：这是 TAmmunition 档案的共识/推断，本档案独立只看到“未写=458”且行 0 符合小口径分布；未单独实机证明引擎默认值即 0。
10. **构建差**：本机 Epic EXE SHA256 `fe70e785…` ≠ rd_mod 调查的 `5eaa6d…`；A9E380/CFA19C 证据为跨构建参考，需在当前构建复核一次查表函数，才可把 confidence 提升为“实测”。

---

## 11. 来源

**仓库内**
- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（27–52 行；档案规格）
- [schema_reference.json](../../../data/reports/schema_reference.json) › `TGameplayArmeArmureContainer`（21658 行起）、`TFloatArmeArmureContainer`（21676 行起）
- `data/ndf/everything.ndfbin`（只读全扫描；1,945 格逐格复核；只读临时脚本）
- [ndf_dictionary.json](../../../data/reports/ndf_dictionary.json) › 两类的 `Values` 条目
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) 551–552 行
- [NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.2–1.3、§4.2
- [NDF_WEAPONS.md](../../NDF_WEAPONS.md) 288 行（旧浅层；本档案更正的出处）
- [NIGHT_SHIFT.md](../../../archive/shelved/docs/archive/plans/NIGHT_SHIFT.md) 60–66 行；[HANDOVER.md](../../../archive/shelved/docs/archive/handover/HANDOVER.md) 2413–2415 行（旧“未解”）
- [TArmorDescriptor.json](../../../data/modules/deep/TArmorDescriptor.json) / [TArmorDescriptor.md](TArmorDescriptor.md)
- [TBlindageProperties.json](../../../data/modules/deep/TBlindageProperties.json) / [TBlindageProperties.md](TBlindageProperties.md)
- [TModernWarfareDamageModuleDescriptor.json](../../../data/modules/deep/TModernWarfareDamageModuleDescriptor.json)
- [TModernWarfareCommonDamageDescriptor.json](../../../data/modules/deep/TModernWarfareCommonDamageDescriptor.json)
- [TAmmunition.json](../../../data/modules/deep/TAmmunition.json) / [TAmmunition.md](TAmmunition.md)
- [TFloatArmeArmureContainer.json](../../../data/modules/deep/TFloatArmeArmureContainer.json) / [TFloatArmeArmureContainer.md](TFloatArmeArmureContainer.md)（同批 `deep-floatarmearmour` 已交档案；对照用）

**社区 / 逆向调研**
- [CLU_DAMAGE_RESEARCH.md](../../../archive/research/rd_mod-src/development/docs/CLU_DAMAGE_RESEARCH.md) 40–59 行（全局表、A9E380、Arme40/42 列2=0、Arme3 列2=1）
- [DATA_MODEL.md](../../../archive/research/rd_mod-src/development/docs/DATA_MODEL.md) 180–185 行（65×30、TFloat 9×25 用途未定）
- [WEAPON_TARGET_SYSTEM.md](../../../archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md) 189–190 行
- [COMBAT_MODEL.md](<../../../archive/research/rd_mod-src/modern data/COMBAT_MODEL.md>) §2（23–57 行；KE/HEAT/HE 公式与特例、距离说明）
- [damage_probe.py](../../../archive/research/rd_mod-src/development/tools/runtime/damage_probe.py)（`A9E380` matrix-lookup、CFA19C、CFA2A1、`rows[Arme][2]` 断言）
- [build.py](../../../archive/research/rd_mod-src/development/tools/audit/build.py) 51–54 行；[channels.py](../../../archive/research/rd_mod-src/development/tools/audit/channels.py)
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) 7024–7026 行
- [weapons.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/weapons.md)、[units.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md)
- [Wargame Internal Values Manual (ResidentMario/wargame)](https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex)
- [Wargame Wiki: Damage](https://wargame.fandom.com/wiki/Damage)（armor 0→2AP、armor≥1→(AP−AV)/2+1）
- [Steam 讨论：HEAT AP−AV>10 加伤段](https://steamcommunity.com/app/251060/discussions/0/1698293255133608347)
- [Eugen 官方 Damage 页](http://www.wargame-rd.com/en/rd-gameplay-damage.html)
- `web_search` / grep 关键词：`TGameplayArmeArmureContainer`、`TFloatArmeArmureContainer`、`ArmeArmureContainer`、`ArmeArmure`、`Wargame damage matrix 65 30`；未找到直接讨论两个内部类的公开文章，只找到通用伤害公式与上述 rd_mod 笔记。

---

*档案结束。机器可读版：[TGameplayArmeArmureContainer.json](../../../data/modules/deep/TGameplayArmeArmureContainer.json)。同批 TFloat 已交档案：[TFloatArmeArmureContainer.json](../../../data/modules/deep/TFloatArmeArmureContainer.json)；双方独立实读一致，其语义未定。*
