# TIASkirmishList · AI 遭遇战列表（全局 AI 策略清单 / 反回归测试入口）

> 机器可读版：[TIASkirmishList.json](../../../data/modules/deep/TIASkirmishList.json) · 下游：[TIAGeneralStrategy](TIAGeneralStrategy.md)、[TIAGeneralStrategyTransition](TIAGeneralStrategyTransition.md)、[TIASkirmishDescriptor](TIASkirmishDescriptor.md)、[TSequenceGeneratorDescriptor_Wargame](TSequenceGeneratorDescriptor_Wargame.md)、[TUnitSpawnInfos](TUnitSpawnInfos.md) · 单位级 AI 对照：[TIAStratModuleDescriptor](TIAStratModuleDescriptor.md)
> 状态：`needs_test` · confidence：推测 · 复核：2026-12-22 · 作者：deep-ia-skirmishlist
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a…9dc2c8`，126,019 对象 / 375 类），EXE 只读 `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e7…2ecde`）

## 0. 一句话

**`TIASkirmishList` 是 IAStrat 的全局单例 `#119925`（class 327，top-level，无 EXPR、0 OREF 入边）：`IAStrategyListForSoloCampaign` 用 22 个有序槽列出 solo / 战略战役可选 AI 策略（`#119926–#119947`），`IAStrategyConfiguration` 用 3×4 的两层键表给出 18 槽 / 10 个不同策略的配置，`IATestAntiRegressionDescriptor` 指向唯一的反回归测试描述符 `#119948`；它是 AI 策略选择与反回归测试的总入口，不是单位模块。**

## 1. 它是什么

### 1.1 身份

| 项 | 值 |
|---|---|
| 类名 / class_id | `TIASkirmishList` / **327**（class 数组下标 327） |
| 实例 | **1 个：#119925**，top-level=True，3/3 属性全填（fill 1.0）；144 个单实例类之一（并列 232–375 / 375） |
| RTTI | `.?AVTIASkirmishList@IAStrat@IA@Eugen@@`（`re_rtti.txt:12003`）；另有 `TSingleton<TIASkirmishList,0>`（`:12004`） |
| EXE 单例指针 | **`[0x2058f7c]`**；构造函数 `0x1066d50` 在 `0x1066dc2` 写入 `this` |
| EXPR | **无**（全 EXPR 15,874 条路径里 0 条属于 #119925） |
| OREF 入边 | **0**（全库 126,019 对象 / 385,812 槽递归扫描） |
| 所在 id 段 | `#119924 TWargameNationDeck` → **`#119925 TIASkirmishList`** → `#119926–#119947 TIAGeneralStrategy` → `#119948 TIASkirmishDescriptor` → `#119949–#119955 TIAGeneralStrategy` → `#119956 TSequenceGeneratorDescriptor_Wargame` … |
| 状态表名 | `deep_state.json` 用「AI遭遇战列表」；更准确的语义名是 **全局 AI 策略清单 / 反回归测试入口** |
| 数据对象记录 | Ndf.data `17,873,032 .. 17,873,964`，**932 B**；结束符 `0xABABABAB` @17,873,960 |

名称链自洽：`TIASkirmishList.IAStrategyListForSoloCampaign` → 22 个 `TIAGeneralStrategy`；`TIASkirmishList.IATestAntiRegressionDescriptor` → `TIASkirmishDescriptor #119948` → EXPR `IA_Test`；`TIASkirmishList.IAStrategyConfiguration` → 10 个策略（其中 3 个与 solo 表重合）。**这里的 “Skirmish” 不是单位级 AI 偏好，更不是一张“单位表”。**

### 1.2 Schema（3 个声明属性，全填）

| prop_id | 属性名 | NDF 类型 | 唯一实例的值 | 填充 |
|---:|---|---|---|---|
| 1811 | `IAStrategyListForSoloCampaign` | List (0x11) → 22 × ObjectReference → TIAGeneralStrategy | 22 个不同策略 `#119926–#119947` | 1/1 |
| 1812 | `IATestAntiRegressionDescriptor` | ObjectReference (0x09→0xBBBBBBBB) → TIASkirmishDescriptor | `#119948`（class 329） | 1/1 |
| 1813 | `IAStrategyConfiguration` | MapList (0x12) 3 外层 key → MapList (0x12) 4 内层 key → List (0x11) → OREF | 18 槽 → 10 个不同策略 | 1/1 |

- `schema_reference.json:27150–27198`：`objects=1`；samples 为 `Map[3]` / `List[22]` / `-> TIASkirmishDescriptor`，used=1、fill=1.0，和重算一致。
- 声明属性 id 连续为 1811–1813；对象 `#119925` 只有这 3 个属性（无 `ClassNameForDebug`、无其他字段）。
- 自动中文名（「AI遭遇战列表」等）只是标签，不是官方名，也不是解释依据。

### 1.3 唯一实例、单例与可达性

- **全库唯一实例** `#119925`，在 `top_objects` 里（TOPO 成员）。它没有 EXPR 名，也没有任何 OREF 指向它——引擎按 **TSingleton** 取用，而不是按引用找它。
- EXE 证据：`0x1046b83 push 0x19f3a60`（`TIASkirmishList` 字符串）建类（alloc `0xac`、ctor `0x1066d50`，类对象存 `[0x2058cd8]`）；ctor 把 `this` 写进 `[0x2058f7c]`；扫描该全局地址的立即数引用，除 ctor/析构清理外，**读消费者只有 2 处**（`0x10a7333`、`0x10ab2b4`）。
- 反向闭包（只沿 OREF 反图，含自身）= **{#119925}**，1 个对象。前向闭包 = **4,176 对象 / 192 类**（经 29 个策略 + #119948 的测试链）；**不含 T-34 #19914**，也不含任何 `TEugB*` 镜像对象。
- `data/editor/project.json` 对 TIASkirmishList / 119925 / IATestAntiRegression / IAStrategyConfiguration / IAStrategyListForSoloCampaign 均 0 命中；`/unit` 当前看不到它。单位级 AI 模块 `TIAStratModuleDescriptor`（78 实例 → 2,204 地面单位 IAStratModule 槽）是完全不同的东西。

## 2. 三块数据总览

| 属性 | 形态 | 槽位 | 不同目标 |
|---|---|---:|---:|
| `IAStrategyListForSoloCampaign` | `List<OREF→TIAGeneralStrategy>` | 22 | 22（全部不同） |
| `IAStrategyConfiguration` | `MapList<Int32, MapList<Int32, List<OREF→TIAGeneralStrategy>>>` | 18 | 10 |
| `IATestAntiRegressionDescriptor` | `OREF→TIASkirmishDescriptor` | 1 | 1（#119948） |
| **合计** | | **41** | **30 = 29 个 TIAGeneralStrategy + 1 个 TIASkirmishDescriptor** |

- 按属性/目标类核对：`TIAGeneralStrategy` 40 槽（class 328）；`TIASkirmishDescriptor` 1 槽（class 329）；41/41 的 cid 与目标 class_id 相等，0 个空引用。
- 29 = solo 22 ∪ config 10（重合 3：`119927`、`119929`、`119930`）。
- 下游（仅 #119948 支路）：三张 `TUnitSpawnInfos` 名单——Unit 15 key / 98 组 / 150 引用 / 115 个不同 spawn；Target 7 / 54 / 61 / 26；Friend 1 / 2 / 3 / 3 → 49 个 `TUniteDescriptor` / 33 个 `TUniteAuSolDescriptor` 等；`GeneralStrategy #120254 → FirstGenerator #120500 → 14 个 TMacroActionDescriptor_Test`。详见 [TIASkirmishDescriptor](TIASkirmishDescriptor.md)。
- 下游（29 个普通策略）：**27 个不同 FirstGenerator**、**193 条 TransitionList 槽 → 184 个不同 `TIAGeneralStrategyTransition`**（再往下是生成器/条件/宏）。

## 3. `IAStrategyListForSoloCampaign`（prop 1811）— 22 个有序槽

`List` 的存储顺序 = 索引 0..21，逐项为：

| idx | OREF → id | StrategyName（us 字典） | FirstGenerator | TransitionList 长 |
|---:|---:|---|---:|---:|
| 0 | 119926 | AI Attack | 119956 | 2 |
| 1 | 119927 | AI Defense Progressive | 119959 | 13 |
| 2 | 119928 | AI Defense Ultime | 119973 | 5 |
| 3 | 119929 | AI Rush | 119979 | 3 |
| 4 | 119930 | AI alamo | 119983 | 8 |
| 5 | 119931 | AI Attack | 119992 | 8 |
| 6 | 119932 | AI Defense Progressive | 120001 | 13 |
| 7 | 119933 | AI Defense Ultime | 120015 | 5 |
| 8 | 119934 | AI Rush | 120021 | 3 |
| 9 | 119935 | AI alamo | 120025 | 8 |
| 10 | 119936 | AI Attack | 120034 | 8 |
| 11 | 119937 | AI Defense Progressive | 120043 | 13 |
| 12 | 119938 | AI Defense Ultime | 120057 | 5 |
| 13 | 119939 | AI Rush | 120063 | 3 |
| 14 | 119940 | AI alamo | 120067 | 8 |
| 15 | 119941 | AI Attack | 120076 | 2 |
| 16 | 119942 | AI Defense Progressive | 120079 | 13 |
| 17 | 119943 | AI Attack | 120093 | 2 |
| 18 | 119944 | AI Attack | 120096 | 2 |
| 19 | 119945 | AI Attack | 120099 | 3 |
| 20 | 119946 | AI Attack | 120103 | 4 |
| 21 | 119947 | AI Attack | 120108 | 4 |

- 22 个不同对象、**22 个不同 FirstGenerator**；名字却只有 5 种：AI Attack 9、AI Defense Progressive 4、AI Defense Ultime 3、AI Rush 3、AI alamo 3。同名不代表同一策略。
- 排列：先 3 轮「Attack → Defense Progressive → Defense Ultime → Rush → alamo」，再接 7 个混合项（6 个 AI Attack、1 个 AI Defense Progressive）。TL 长度直方图 `{2:4, 3:4, 4:2, 5:3, 8:5, 13:4}`。
- 22 个对象全部 top-level；us .dic 解出 5 个名字 hash：`788632811471` AI Attack、`1817195111376` AI Defense Progressive、`33663017936` AI Defense Ultime、`7468882` AI Rush、`190363097` AI alamo。

### 3.1 EXE 的下标语义（强证据）

- **getter `0x1055b70`**（`__thiscall`，`ret 4`，`this=[0x2058f7c]`，唯一调用点 `0x10a7333` push `[esi+0x60]` 作下标）：
  - `if index < [this+0x38]`（count）→ 返回 `[this+0x34]`（数据指针）`[index]`（一个 TIAGeneralStrategy 的 refptr）；
  - 否则打印 0x19f3b50 起的法语文案，然后 `count>0 ? 返回 vector[0] : 返回 0`。
- 法语文案（file 0x15f2f50 → VA 0x19f3b50）：
  - `Campagne Stratégique : L'indice de stratégie IA Strat demandé n'est pas valide.`
  - `Indice demandé : `
  - `Nombre de stratégies disponibles (cf. IASkirmishDescriptors.ndf) : `
  - `L'IA lancée sera la première de la liste, si celle-ci n'est pas vide. Merci d'avertir un dev.`
- 读法：**列表是“索引 → AI 策略”，顺序有语义**；缺省/越界会回退首项。调用者 `[esi+0x60]` 的确切来源（哪个战略战役任务/存档字段）未定位。

## 4. `IAStrategyConfiguration`（prop 1813）— 3×4 配置表

存储顺序：外层 key `0, 1, 2`；每个外层 value 是 `MapList`，内层 key `1, 2, 3, 4`；每个内层 value 是 `List<OREF→TIAGeneralStrategy>`。12 格全填：

| outer \ inner | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| **0** | `119949 ×3, 119927 ×3, 119929`（7 槽 / 3 种） | `119930` | `119950` | `119951` |
| **1** | `119952` | `119952` | `119952` | `119953` |
| **2** | `119954` | `119954` | `119954` | `119955` |

- 18 槽 → **10 个不同策略**：`119927, 119929, 119930, 119949, 119950, 119951, 119952, 119953, 119954, 119955`。其中 119927/119929/119930 与 solo 表重合；其余 7 个只在 config 里。
- 键的类型来自 RTTI（硬类型证据）：外层 `TFastHashMap<TMapTypeForSkirmishList::Type, TFastHashMap<ModernWarfareEndGameVictoryCondition::Type, evector<refptr<TIAGeneralStrategy>>>>`（`re_rtti.txt:11874–11883`、字段 trait `:12088`）。**数字→成员名无处可查**（NDF 字符串 0、EXE 只有类型名、社区无文档）。
- config-only 策略：

| id | 名字 | hash | FirstGenerator | TL 长 |
|---:|---|---:|---:|---:|
| 119949 | AI Attack | 788632811471 | 120255 | 8 |
| 119950 | AI Defense Progressive | 1817195111376 | 120264 | 10 |
| 119951 | （未解析） | 58918822541199 | 120275 | 14 |
| 119952 | AI Defense Progressive | 1817195111376 | 120290 | 10 |
| 119953 | AI Defense Progressive | 1817195111376 | 120290 | 5 |
| 119954 | AI Defense Progressive | 1817195111376 | 120305 | 6 |
| 119955 | AI Defense Progressive | 1817195111376 | 120305 | 5 |

- 结构观察：外层 1/2 是“同一策略 ×3（inner 1–3）+ 同 FirstGenerator 的另一策略（inner 4）”——119952/119953 共享 FG 120290；119954/119955 共享 FG 120305；外层 0 的 0/1 是唯一多策略格（3:3:1）。**重复槽像权重/占位，但没有实测。**
- **EXE 读取者 `0x1050c90`**（唯一调用点 `0x10ab2b4`，this=[0x2058f7c]，`ret 0x14`）：
  1. 先看 `[this+0x24]`（EXE-only 的 `IAStrategyOverrideByMap`）非空则查它；命中就返回其中的策略；
  2. 否则读 `[0x204c884]` 的运行时对象，把字节 `+0xc9` / `+0xc8` 映射成 0/1/2（`+0xc9≠0 → 1`；否则 `+0xc8≠0 → 2`；两者皆 0 → 0），作为外层键查 `[this+0x1c]`（本表）；
  3. 命中后从取到的 vector 里经 helper `0xab55b0`（跳 `0x517540`）取一项返回——**疑似随机下标**，未证。
- 没有源码/文档说明 `TMapTypeForSkirmishList` 0/1/2 或 `ModernWarfareEndGameVictoryCondition` 1–4 分别是什么；也没有说明缺 key 的默认行为。

## 5. `IATestAntiRegressionDescriptor`（prop 1812）— → `#119948`

- 16 B OREF：`0x09 0xBBBBBBBB oid=119948 cid=329`；#119948 是 **TIASkirmishDescriptor**（唯一实例，class 329，EXPR `$/GFX/Everything/IA_Test`）。
- `#119948` 的 6/6 属性：`MissionAndUnitList_OnlyForTest` / `MissionAndFriendList_OnlyForTest` / `MissionAndTargetList_OnlyForTest`（三张 `MapList<Int32, List<List<OREF→TUnitSpawnInfos>>>`）、`NeverMiss=True`、`NoCrit=True`、`GeneralStrategy=#120254`（→ FirstGenerator #120500 → 14 个 `TMacroActionDescriptor_Test`）。
- 唯一入边就是本 slot（`#119925.IATestAntiRegressionDescriptor`）；#119948 的反向闭包 = `{#119925, #119948}`。
- 这是**反回归测试（anti-regression）支路**，不是普通 AI 的配置。运行时触发入口未定位（EXE 中 `IA_Test` / `SKIRMISH_TEST` / `Test_MissionAndUnitList` 均 0 命中）。详见 [TIASkirmishDescriptor](TIASkirmishDescriptor.md)。
- 要换整套测试：clone #119948，再把本 OREF 指向新对象（cid 仍 329）；要改测试内容，通常改 #119948 的字段而不是本 slot。

## 6. 原始字节布局与写回

> 以下全为 **`Ndf.data` 偏移**（`Ndf.load()` 解压后的数据，含 40 B 头）；`NdfEditor` 的 body 偏移 = 此值 − 40。

### 6.1 记录与属性

- 记录：`17,873,032 .. 17,873,964`（**932 B**）；`17,873,032` = class_id 327；`17,873,960` = END `0xABABABAB`；下一对象 `#119926` 从 `17,873,964` 开始。
- 结构：`class_id(4)` + 3 × `(prop_id(4) + value)` + END(4)。

| prop | prop_id@ | value_start..end | 字节 | 形态 |
|---|---:|---|---:|---|
| 1811 `IAStrategyListForSoloCampaign` | 17,873,036 | 17,873,040 .. 17,873,400 | 360 | `0x11` + count 22@17,873,044 + 22×16B OREF |
| 1812 `IATestAntiRegressionDescriptor` | 17,873,400 | 17,873,404 .. 17,873,420 | 16 | `0x09` `0xBBBBBBBB` + oid@17,873,412 + cid@17,873,416 |
| 1813 `IAStrategyConfiguration` | 17,873,420 | 17,873,424 .. 17,873,960 | 536 | `0x12` + count 3@17,873,428 + 3×外层 entry |
| END | — | 17,873,960 | 4 | `0xABABABAB` |

- 1811：首 OREF 从 `17,873,048` 开始（`0x09`），oid 在 `17,873,056`（119926），cid 在 `17,873,060`（328）；**第 i 项 oid 偏移 = 17,873,056 + 16*i**，cid = +4。`Value.off` 是末尾 `17,873,400`。
- 1813：外层 key 值偏移 `[0→17,873,436, 1→17,873,676, 2→17,873,820]`（key 的 type 字 = 值偏移 − 4）。每格 List 的**首 OREF 的 oid 偏移**如下（`count` 见括号；连续的 OREF 步长 16，cid 在 oid+4）：

| outer\inner | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 0 | 17,873,472 (7) | 17,873,600 (1) | 17,873,632 (1) | 17,873,664 (1) |
| 1 | 17,873,712 (1) | 17,873,744 (1) | 17,873,776 (1) | 17,873,808 (1) |
| 2 | 17,873,856 (1) | 17,873,888 (1) | 17,873,920 (1) | 17,873,952 (1) |

- **OREF 是 16 B**（`0x09` + `0xBBBBBBBB` + oid(4) + cid(4)）。`docs/NDF_DATA_GRAMMAR.md:59` 写的“8 字节”是错的（已实测）；本对象 41 条 OREF 全 16 B。cid 必须等于目标 class_id：strategy 328 / descriptor 329。
- 尺寸核对：`4 + (4+4+4+22×16) + (4+16) + (4+4+4+528) + 4 = 932 B`；1813 的 528 = 外层 0 的 240 B（7+1+1+1 个内层槽）+ 外层 1/2 各 144 B。

### 6.2 读写示例（只读）

```python
import sys; sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
o = next(x for x in n.objects if x.id == 119925)
p = dict(o.props)
solo = p[1811].items                    # 22 个 OREF（.value == (oid, cid)）
desc = p[1812].value                    # (119948, 329)
for k, outer in p[1813].items:
    for k2, lst in outer.items:
        print(k.value, k2.value, [x.value[0] for x in lst.items])
```

### 6.3 改法

- **等长换策略**：用 `NdfEditor(raw)` 解容器后改 `ed.body`（或直接改解压后的 `Ndf.data`）——例：把 solo[0] 从 119926 换成 119927 只需改 oid@17,873,056 为 119927（cid 328 不变）；把 1812 换成别处 clone 来的 TIASkirmishDescriptor 时改 oid@17,873,412、保持 cid 329。改后必须 `ndf.load` 回读 + 校验。
- **改长度**：本类 3 个值全是 List/MapList/OREF，`core.ndf_edit.set_scalar` 不支持；仓库**没有** List/MapList 写入器。需要自写内联序列化器（`0x11/0x12/0x02/0x09/0xBBBBBBBB`）→ 替换 `OBJE` → 用 `core.ndf_build.rebuild` 重算 TOC（对象数不变：CHNK/TOPO 不动；若 clone 新对象需同步 CHNK/TOPO）。先 round-trip 回读。
- **不要克隆 #119925**：它是 TSingleton，ctor 写全局单例指针；第二个对象可能覆盖/不被采用（未测）。

## 7. EXE 逆向证据

| 项 | 值 |
|---|---|
| 字符串 | `TIASkirmishList` file 0x15f2e60 → VA 0x19f3a60；字段名 0x15f2ee0 → `IAStrategyListForSoloCampaign`、0x15f2f00 → `IATestAntiRegressionDescriptor`、0x15f2f20 → `IAStrategyConfiguration`、0x15f2f38 → `IAStrategyOverrideByMap`（EXE-only）；错误文案 0x15f2f50 起 |
| 类注册 | `0x1046b51–0x1046bb0`：`push 0xac` 分配、class name 0x19f3a60、ctor `0x1066d50`；类对象 `[0x2058cd8]` |
| 字段注册 | 函数 `0x1073f30–0x1073f9c`：`+0x1c` IAStrategyConfiguration（factory 0x102afd0）、`+0x24` IAStrategyOverrideByMap（0x102af50，**NDF 无**）、`+0x2c` IAStrategyListForSoloCampaign（0xff9e30）、`+0x3c` IATestAntiRegressionDescriptor（0xffa1b0） |
| 单例 | ctor 在 `0x1066dc2` 写 `[0x2058f7c] = this`；该全局地址除 ctor/析构外仅有 2 个读消费者 |
| 消费者 1 | `0x10a7333 call 0x1055b70`：按下标从 `[this+0x34]` / `[this+0x38]` 取 solo 策略；越界打文案并回退 `[0]` |
| 消费者 2 | `0x10ab2b4 call 0x1050c90`：先查 `[this+0x24]` override map，再查 `[this+0x1c]` config；外层键由运行时 +0xc9/+0xc8 映射为 0/1/2；命中后从 vector 取一项 |
| RTTI key 类型 | 外层 `TMapTypeForSkirmishList::Type`；内层 `ModernWarfareEndGameVictoryCondition::Type`（`re_rtti.txt:11874–11883`）；override 外层 `TGUID`（`:11882–11883`） |
| EXE-only 字段 | `IAStrategyOverrideByMap`（`+0x24`）按 RTTI 是 `TPropertyFastAndDumbReadWriteField<TFastHashMap<TGUID, TFastHashMap<ModernWarfareEndGameVictoryCondition::Type, evector<refptr<TIAGeneralStrategy>>>>>`（`:12090`）；NDF 严格 schema 不能硬加 |
| 未定位 | `IA_Test` 字符串在 EXE 0 命中；`#119948` 的运行时触发入口未知 |

## 8. 共享与上下游

- **solo 表**：22 槽 / 22 个不同对象（内部 0 共享）；同名 5 种只是显示名。
- **config 表内重复**：119949×3、119927×3、119952×3、119954×3（各多 2 槽）；其余 6 个各 1 槽。
- **跨属性共享**：119927 在 solo 1 槽 + config 3 槽 = **4 槽**；119929、119930 各 2 槽；119949、119952、119954 各 3 槽（全在 config）；其余 23 个目标各 1 槽。
- **下游 FirstGenerator 共享（config-only）**：120290 被 119952/119953 共用；120305 被 119954/119955 共用。
- **下游总量**：29 个直接引用的策略 = 27 个不同 FirstGenerator、193 条 TransitionList 槽 → 184 条不同 transition；再往下与 TIAGeneralStrategy 深档的共享表一致（例如 120335 被 11 个策略共用）。
- #119948 与别的对象：唯一入边是本 slot；它下游 215 条 OREF → 145 个不同对象（144 TUnitSpawnInfos + #120254）。它的 115 个 UnitList spawn 与 `TEugBDicoPBaseClass #125932` 共享叶子，但本类不引用任何 `TEugB*`。
- 前向闭包 4,176 / 192 类（相较于 TIASkirmishDescriptor 的 3,295 / 173，多出的主要是 29 个普通策略图）。不含 T-34 #19914。

## 9. 怎么改 / 使用顺序

1. **决定改哪块**：只改“某个 solo / 战略战役下标的选择”→ 换 `IAStrategyListForSoloCampaign[slot]` 的 OREF；改“按地图/胜利条件的 AI 选择”→ 改 `IAStrategyConfiguration` 对应 cell 的 List；改反回归测试 → 改 `IATestAntiRegressionDescriptor` 指向的 `#119948`（或 clone 后换指针）。
2. **不要动名字来选策略**：`StrategyName` 只显示用；选择靠 OREF 和下标。solo 22 槽只有 5 个名字，但有 22 个不同 FirstGenerator。
3. **先 clone 想改的普通策略**：29 个被直接引用的策略里，119927 占 4 槽、119949/119952/119954 各 3 槽、119929/119930 各 2 槽；它们各自的 FirstGenerator/TransitionList/宏还有共享（见 TIAGeneralStrategy 深档）。克隆策略 + 需要的生成器/transition/条件/宏，再改本类的 OREF；否则一处改动会溢到多个槽。
4. **复制格式**：值全是内联 List / MapList；不要把 key 改成 `TEugBInteger` 包装，不要把 OREF 当 8 B；不要给内层 List 换成 wrapper 对象。
5. **写入**：等长换 oid/cid 可直接 patch；改长度 → 自写序列化 + `ndf_build.rebuild`；`set_scalar` 在这 3 个属性上不可用。改副本、回读验证、只读分析不要动 `data/ndf/everything.ndfbin` 原文件。
6. **测试**：所有 `tests` 都是 `not_run` 规格；见 §11。没有实测前不要把“改了 config 就变 AI”当已证。

## 10. 坑（按严重度）

1. **不是单位模块**：没 ControllerName / 模块槽，不在任何 `Modules`；T-34 #19914 不可达；`project.json` 0 命中；`/unit` 没页面。单位级 AI 偏好是 `TIAStratModuleDescriptor`。
2. **“0 OREF 入边 + 无 EXPR” 不等于闲置**：TSingleton 通过 EXE `[0x2058f7c]` 直接持有；读消费者 2 处。不能用反图闭包判断它没用。
3. **别克隆 #119925 作为“第二个单例”**：ctor 写全局单例指针；对象无 EXPR/OREF，克隆是否被实例化、谁是最终单例都未知。宁改唯一实例本身。
4. **OREF 16 B**，不是 NDF grammar 的 8 B；cid 必须等于目标 class_id（328 / 329）；41/41 原版全对。
5. **`set_scalar` 不适用**：3 个属性都是 List/MapList/OREF；仓库没有现成 List/MapList 写入器。改长度必须自写序列化 + `rebuild`。
6. **solo 表是有序索引表**：EXE 0x1055b70 按下标取、越界回退第一项；“排序/去重/改名”都会改语义。22 项是 3 组 5 连 + 7 个混合，不是随机生成顺序。
7. **同名非同一策略**：AI Attack 9 个槽、AI Defense Progressive 4 个槽等；FirstGenerator 全不同。按 id 定位，不按 StrategyName。
8. **config 重复槽不是垃圾**：0/1 的 119949×3、119927×3；1/1–3 的 119952×3；2/1–3 的 119954×3。可能是权重（0/1 像 3:3:1）或占位，去重前先测（TSL-T2）。
9. **config 12 格全填**：3 外层 × 4 内层，别当稀疏表删 key；key 是内联 Int32，不是 TEugBInteger。
10. **枚举成员名未知**：外层 `TMapTypeForSkirmishList::Type`、内层 `ModernWarfareEndGameVictoryCondition::Type` 只有类型名；不要凭猜把 0/1/2 或 1–4 叫成某个具体模式/胜利条件。
11. **EXE-only 字段**：`IAStrategyOverrideByMap`（+0x24）有类型、有读取路径，但不在 NDF schema；不能硬加，来源未知。
12. **`IATestAntiRegressionDescriptor` 不是普通 AI 配置**：它指向 #119948（14×Test、三张测试名单、NeverMiss/NoCrit=True）；不要指向普通策略（cid 不匹配），也不要把 #120254（测试策略，0 transition、无 TransitionList 属性）当普通模板。
13. **共享溢出**：119927 占 4 槽、119949/119952/119954 各 3 槽、119929/119930 各 2 槽；119952/119953 共享 FirstGenerator 120290，119954/119955 共享 120305。改前 clone 下游图。
14. **不改“奇怪”的原版数据**：119951 的名字 hash `58918822541199` 未解析但仍是合法被引用策略；各策略 TransitionList 长度/共享本来就参差，不是错误数据。
15. **Value API 坑**：`Value.items` 是属性不是方法；List 的 `Value.off` 是末尾；OREF 的 `Value.off` 是 oid 起点；MapList `.items` 是 (key,value) 列表。
16. **schema_reference 自动标签/`NDF_DATA_GRAMMAR` 旧说法**：自动中文名不是官方名；OREF 8B 说法已过时（本库实测 16B）。
17. **运行时未实测**：只有静态 EXE 路径证据；`#119948` 的 `IA_Test` 触发入口不明。任何“改了就生效”都必须经 tests。

## 11. 实验规格（全部 `not_run`，交 lead 统一通道；JSON `tests[]` 有完整版）

| id | 目的 | 核心做法 | 判读 |
|---|---|---|---|
| TSL-T1-solo-index-and-fallback | solo 索引表是否被读、越界是否回退 | A=原版；B=副本 solo[0] 119926→120254（14×Test 测试策略）；B2=→121130（AI Tuto 1，0 入边）；C=截成 1 项并请求越界下标。固定地图/难度/种子每档≥3 局，看开局 AI 行为与法语文案 | B/B2 行为变/停摆 → 该索引表被读且按位；C 出法语错误且回退[0] → getter/fallback；均不变 → 入口没读它 |
| TSL-T2-config-weights | 重复槽是否权重 | A=原版 0/1（119949×3,119927×3,119929）；B=重建去重 [119949,119927,119929]；C=重建 [119927×7]。固定条件每档≥20 局统计选中策略 | B 改频率 / 原版≈3:3:1 → 权重；B 不变 → 占位或按索引取 |
| TSL-T3-config-key-enum | 0/1/2 与 1–4 的枚举含义 | 为 12 个 (outer,inner) 格各放一个可辨识策略（如 119926 vs 120254），逐格记录命中的地图/胜利条件 | 哪格命中 → 数字对应哪个游戏模式/胜利条件 |
| TSL-T4-config-missing-key | 缺 key/空表默认行为 | 克隆重建：删一个 inner key / 删 outer key / 某 cell List 置空 / 清空整表；在应命中该格的条件下跑普通 AI 对局 | 崩溃 / 回退默认策略 / 回退其它格 / AI 不行动；对照 0x1050c90 返回 0 的路径 |
| TSL-T5-descriptor-swap | 反回归指针的作用 | clone #119948→D*，接 #119925.IATestAntiRegressionDescriptor；改 D* 的 NeverMiss/NoCrit 或 MissionAndUnitList spawn；尝试触发 IA_Test；另试置空 | 仅 IA_Test 变 → 反回归支路；普通对局也变 → 一般 AI 也读；都不变 → 未读/无入口 |
| TSL-T6-singleton-clone | 单例加载与克隆风险 | clone #119925 得 L*（top-level、列表同值），不改 #119925，启动看是否仍原版；再改 L* 看是否被用 | 仍按 #119925 → 单例按类取；L* 覆盖 → 禁止克隆 |

## 12. 开放问题（摘要；完整 13 条见 JSON）

1. 外层 `TMapTypeForSkirmishList::Type` 的 0/1/2、内层 `ModernWarfareEndGameVictoryCondition::Type` 的 1–4 各是什么枚举成员？
2. config 重复槽是权重、占位还是随机/索引用？0x1050c90 取 vector 后的 helper 0xab55b0→0x517540 是否随机？
3. 0x1050c90 从运行时对象 +0xc9/+0xc8 映射 0/1/2 对应什么状态？0x14 字节上下文中哪个是内层键？
4. EXE-only `IAStrategyOverrideByMap`（+0x24）由谁写入、何时生效、为何 NDF 无声明？
5. solo 的索引（caller `[esi+0x60]`）来自哪个战役任务/存档字段？22 槽分别被谁用、是否全部使用？
6. 类名 “SkirmishList” 与 EXE 文案 “Campagne Stratégique” 怎么统一？普通 Skirmish 是否也读 solo 表？
7. 为什么 22 项这样排（3×5 + 7 个混合）？与任务顺序/难度/年代有关吗？
8. `IATestAntiRegressionDescriptor → #119948` 的触发入口到底在哪？EXE 无 `IA_Test` 字符串，是否只在 QA 构建？
9. `#119948` 的测试链、solo 表、config 表是否互斥？普通 AI 对局真的会走 config 吗（读它的静态调用点只有 1 个：0x10ab2b4）？
10. config 的 10 个策略 vs 全 41 个策略：11 个 0 入边策略（121036,121053,121068,121070,121101,121121,121130,121143,121155,121169,121185）由什么入口使用？
11. 其它库/版本/DLC 是否还有本类实例？`IASkirmishDescriptors.ndf` 是原始源文件名吗（vfs 里找不到）？
12. 增删 slot/key 或改 key 值，加载器/引擎会不会拒绝或未定义？只克隆列表对象会被实例化吗？
13. override map 与 config 的优先级由代码看是 override 先，但运行态是否非空、默认值是什么，未知。

## 13. 证据与来源

- **数据指纹**：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 top-level；385,812 OREF 槽（含 Map key）；EXPR 15,874 唯一路径。
- **本类**：class 327；3 属性 1811–1813；唯一实例 #119925 top=True；Ndf.data 偏移 17,873,032，932 B；fill 1.0；无 EXPR；0 OREF 入边；反闭包 1；前闭包 4,176 / 192（含 144 spawn、49 TUniteDescriptor、33 TUniteAuSolDescriptor、14 Test、184 transition；不含 T-34）。
- **表**：solo 22 槽 / 22 不同（119926–119947）；config 18 槽 / 10 不同（12 格全填）；descriptor 1 槽 → #119948；合计 41 槽 / 30 目标 = 29 策略 + 1 descriptor。
- **名称**：us .dic；solo 5 个 hash 解出（AI Attack 9、AI Defense Progressive 4、AI Defense Ultime 3、AI Rush 3、AI alamo 3）；119951 未解析 hash 58918822541199。
- **EXE**：30,103,040 B；SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`；字符串 0x15f2e60 / 0x15f2ee0 / 0x15f2f00 / 0x15f2f20 / 0x15f2f38 / 0x15f2f50 起；注册 0x1046b51–0x1046bb0 / 0x1073f30–0x1073f9c；ctor 0x1066d50；单例 `[0x2058f7c]`；getter 0x1055b70、0x1050c90。
- **源文档**：`data/reports/schema_reference.json:27150–27198`；`docs/UNIT_SCHEMA.md:611`（另 :348 / :313 / :612 为策略与描述符行）；`docs/NDF_DATA_GRAMMAR.md:39–60`；`core/ndf.py:238–310`；`core/ndf_edit.py:18–89`；`core/ndf_build.py:52–136`。
- **前档交叉**：[TIASkirmishDescriptor](TIASkirmishDescriptor.md)（6 属性 / EXPR IA_Test / 3 张 Mission 表 / 8 tests）；[TIAGeneralStrategy](TIAGeneralStrategy.md)（41 策略、selection_entry、119926–119947 名字、3×4 配置反查）；[TIAGeneralStrategyTransition](TIAGeneralStrategyTransition.md)；[TSequenceGeneratorDescriptor_Wargame](TSequenceGeneratorDescriptor_Wargame.md)；[TUnitSpawnInfos](TUnitSpawnInfos.md)；[TIAStratModuleDescriptor](TIAStratModuleDescriptor.md)（单位级对照）。
- **浅层文档**：`docs/modules/05-identity-logic.md:19,181–196` 只有单位级 TIAStratModuleDescriptor；`docs/modules/05-identity-logic.md`、`00-overview.md` 对 SkirmishList / IATestAntiRegression / IAStrategyConfiguration / IAStrategyListForSoloCampaign 均 0 命中。
- **社区**：本地 `archive/research/{WGRD-Mod-Toolkit-src,rd_mod-src,WRG-Patcher-src,WGRD-Mod-Manager-src}` 全量 grep 相关词 → 0 命中（只有 `re_rtti.txt` 有 RTTI 类型串）；Mod-SDK parameters 12 文件 0；rd_mod docs 仅 DATA_MODEL.md:78 的**单位级** IAStratModule；2026-12-22 web_search 六组查询无相关结果（见 JSON `community_search`）。
- **写回通道**：`core/ndf_edit.py` 仅标量；`core/ndf_build.py` 有 rebuild / add_string / clone_object；`core/schema_audit.py` 的 `load_dic_index` 用于 us .dic 名称解析。

*本档只读分析；未启动游戏、未改 NDF。6 条实验均为 `not_run` 规格，status=`needs_test`、confidence=`推测`。*
