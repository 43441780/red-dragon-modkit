# TMacroActionDescriptor_Deploy · 宏动作描述符·部署（战略 AI）

> 状态：**needs_test** · 置信度：**推测**
> 
> 结构 / 计数 / 引用 / EXPR 命名 / 策略定位 / EXE 类注册与部署阶段检查 = 确定（2026-12-21 对 data/ndf/everything.ndfbin 与安装版 WarGame3.exe 只读全量重算）；字段的运行时语义（尤其 GenerationType=7、ProdProperties=[1]、PoolType=1、PoolModelList 怎样被消费）= 推测（来自数据分布、EXPR 导出名、EXE 调试串与同引擎资料）。从未启动游戏，所有实验只写规格（tests 全部 not_run）。
> 
> 上游/平行深档：[TSequenceGeneratorDescriptor_Wargame](TSequenceGeneratorDescriptor_Wargame.md)（GeneratorList/策略图）、[TSequenceGeneratorDescriptor_Wargame.json](../deep/TSequenceGeneratorDescriptor_Wargame.json)、[TPoolModel](TPoolModel.md)（84 池/335 元素）、[TPoolElement](TPoolElement.md)（TypePriority/Price/Nb/…）、[TMacroActionDescriptor_Attack](TMacroActionDescriptor_Attack.md)、[TMacroActionDescriptor_Defense](TMacroActionDescriptor_Defense.md)、[TMacroActionDescriptor_Wait](TMacroActionDescriptor_Wait.md)、[TMacroActionDescriptor_AirStrike](TMacroActionDescriptor_AirStrike.md)、[TMacroActionDescriptor_Capture](TMacroActionDescriptor_Capture.md)、[TIAStratModuleDescriptor](TIAStratModuleDescriptor.md)。

## 一句话

TMacroActionDescriptor_Deploy 是战略 AI 的「部署」宏动作描述符：13 个对象全部 top-level、全部有唯一 EXPR 名（Deploiement* / Deploie_vehicules_helicos*），只出现在 33 个 TSequenceGeneratorDescriptor_Wargame FirstGenerator（策略起始生成器）的 GeneratorList（33 槽 / 33 生成器 / 覆盖 34 个策略）里；13/13 是 GenerationType=7、ProdProperties=[1]、NumberOfMacro=1；10 个用 PoolModelList→TPoolModel（15 条→9 池→6 tuple）选部署兵种，3 个教程对象用 PoolType=1；EXE 的 TMacroAction_Deploy 有「Deploy en dehors de la phase de deploiement」部署阶段检查。T-34 闭包 295 对象里 0 命中。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / 位置 | `TMacroActionDescriptor_Deploy`，class index **335**（375 类之一）；按实例数 **125/375**（与 `TGfxDescriptorPath` 并列）；10 个宏类里第 **7** 大：Capture 50 > Attack 43 > Defense 22 > AirStrike 19 > Wait 17 > Test 14 > Deploy 13 > Supply 10 > Reco 4 > Harass 1 |
| 声明属性（全部） | **5** 个：`GenerationType`(1848)、`ProdProperties`(1849)、`PoolModelList`(1850)、`NumberOfMacro`(1851)、`PoolType`(1916) |
| 实例 | **13**；id **120314–121274**；**13 个孤立 id**（13 段、每段 1 个；跨度 961、缺 **948** 个 id）；**13/13 TOPO 顶层** |
| 名字 | 无 `ClassNameForDebug` / `_ShortDatabaseName` / 普通字符串字段；**13/13 有唯一 EXPR 导出名** `$/GFX/Everything/<name>`（如 `Deploiement`、`Deploie_vehicules_helicos`、`Deploiement_Tuto_2`）；全库 15,874 条 EXPR 路径唯一 |
| 填充分布 | GenerationType 13/13；ProdProperties 13/13；NumberOfMacro 13/13；PoolModelList 10/13；PoolType 3/13 |
| 值域 | GenerationType 全 **7**；ProdProperties 全 **[1]**；NumberOfMacro 全 **1**；PoolModelList List[2]×5 / List[1]×5 / 缺 3；PoolType 1×3 / 缺 10 |
| 形态分区 | **10** 个 PoolModelList 形态；**3** 个 PoolType=1 的教程对象（121131/121144/121156，无 PML）；**0** 个裸对象。两种池形态**严格互斥** |
| 出边 | `PoolModelList` → **15** 条 ObjectReference → **9** 个 `TPoolModel`（class index 346）→ **6** 种 tuple；其余 4 个属性全是内联标量/Int32 列表；没有直接引用 TPoolElement/单位/字符串 |
| 入边 | **33** 个 `TSequenceGeneratorDescriptor_Wargame.GeneratorList` 槽位 → **33 个不同生成器 × 每生成器 1 项** → **10 个不同 Deploy 对象**（13−3 闲置）；全部 33 个生成器都是某策略的 **FirstGenerator**（41 个首槽 / 39 个不同首生成器）；覆盖 **34/41** 个策略 |
| 可达（Origine 门控假设） | 本类无需门控：33/33 个含 Deploy 的生成器都在策略图且是 FirstGenerator；10 个被引用对象全可达；3 个 0 入边：121187、121190、121274 |
| T-34 | 闭包 **295** 对象 / 107 类，**Deploy=0**、任何 `TMacroActionDescriptor_*`=0、generator=0；`data/editor/project.json` 0 命中 |
| EXE | `WarGame3.exe`（30,103,040 B，SHA-256 `FE70…ECDE`，与 `data/orig/WarGame3.exe.orig` 同哈希）；RTTI 有 `TMacroActionDescriptor_Deploy`（12035）、`TMacroAction_Deploy`（12036）；类名 0x19f4b78、工厂 0x10671d0、大小 0x48；基类字段注册 0x10742b0；**部署阶段检查** 0x106c350 + 串 `Deploy en dehors de la phase de deploiement` |
| 数据指纹 | `everything.ndfbin` 1,578,004 B；SHA-256 `6b829a65…dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR |

**最容易记错的数**：**13** 个对象（**10** 被用 + **3** 闲置）；**33** 个槽 / **33** 个不同生成器（每生成器 1 项）；**34/41** 个策略；**15** 条 PoolModelList 引用 → **9** 个池 → **6** 种 tuple；**10** 个 PML 对象 对 **3** 个 PT 对象；**45** 个池元素、**7** 种完整属性签名；**5** 个声明属性（无专属）。

## 2. 它做什么（机制 + 证据链）

```text
TIAGeneralStrategy.FirstGenerator / TIAGeneralStrategyTransition.Origine|Destination
    └─ TSequenceGeneratorDescriptor_Wargame (152 个) .GeneratorList (1,054 项；Deploy 33 项 / 33 个生成器，全部是 FirstGenerator)
         └─ TMacroActionDescriptor_Deploy (13 个；10 被引用；GT7 13/13、PP[1] 13/13、NM1 13/13)
              ├─ PoolModelList (10 对象 / 15 条 → 9 池 → 6 tuple) → TPoolModel → ModelList → TPoolElement (45 元素)
              │      ├─ 4 个共池对象：tuple 与同生成器 Attack 完全相同
              │      └─ 3 个 Deployment 专用池对象 + 1 个未用 Marine 对象
              └─ PoolType=1 (3 个教程对象；无 PML，严格互斥)
```

它属于战略 AI（IAStrat）的 10 个 TMacroActionDescriptor_* 子类（全族 193 个对象，Deploy 13 个，10 类里第 7 大）。数据链：TIAGeneralStrategy.FirstGenerator / TIAGeneralStrategyTransition 选定 TSequenceGeneratorDescriptor_Wargame（152 个）→ 其 GeneratorList（1,054 项）中有 33 项（3.13%）是 Deploy（33 个生成器里的 33 个槽：33 个不同生成器、每生成器恰 1 项）→ 10 个不同 Deploy 对象（13−3 闲置）。33/33 个含 Deploy 的生成器都是某策略的 FirstGenerator（41 个首槽（39 个不同 FirstGenerator）里 33 个含 Deploy），角色 32 origin_only + 1 first_only（121071）；全部在策略图且可达。34/41 个策略的第一生成器含 Deploy（120290 被 119952/119953 共用）；缺的 7 个是 119945、119954、119955、120254、121101、121130、121185。全类没有 Deploy 出现在中盘生成器。

语义最强的外部证据在 EXE：TMacroActionDescriptor_Deploy 的类名 0x19f4b78（xref 0x1047053）；TMacroAction_Deploy 的方法表 0x19f4b30（推断；紧邻 Deploy 类名与调试串）第 6 项 0x106c350 读 [0x2036850]→[+0x2c]→[+0x464]==1，否则 push 0x19f4b98「Deploy en dehors de la phase de deploiement」（在部署阶段之外部署）并返回 false；另一 vtable 成员 0x106de50 push「C'est la vie (du Deploy)!」后返回 true。这与“只在开局（部署阶段）执行一次”的定位吻合：Deploy 很可能是 AI 在部署阶段摆放初始单位的宏动作。但“哪些单位/多少/在哪/是否占部署点”的算法未跟踪、未实测。

字段只有 5 个：GenerationType（13/13=7）、ProdProperties（13/13=[1]）、PoolModelList（10/13）、NumberOfMacro（13/13=1）、PoolType（3/13=1）。没有 TargetSelection、LaunchASAP_RatioMin、RatioMax、WithdrawalFactor、MaintainForever、Duration，也没有任何字符串。10 个 PoolModelList 形态对象共 15 条引用→9 个 TPoolModel→6 种 tuple：4 个「Deploie_vehicules_helicos」在役对象与同生成器 Attack 的 pool tuple 完全相同（120314↔120313、120446↔120445、120468↔120467、120475↔120474）；3 个 Deployment 专用池对象（120322 主模板 23 槽、120538、120453）用 120575/120576/120601；3 个教程对象用 PoolType=1、没有 PML（互斥）。9 池中 4 个 Deployment 专用（120575/120576/120601/121275），5 个被 Attack/Defense 共用（120565/120566、120595/120596、120612）；45 个元素里 0 个 Required、20 个 FixedNb。它不引用任何具体单位：T-34 #19914 的 295 对象闭包里 0 命中 Deploy / 任何宏 / 生成器。

### 2.1 最硬的语义证据（EXE）

- `TMacroAction_Deploy` vtable **0x19f4b30** 的第 6 槽（0x19f4b48）是 **0x106c350**：先 `mov dword [ebx+0x14], 4`，再读 `[0x2036850] → [+0x2c] → [+0x464]`；该 dword**等于 1** 才继续，否则 push **0x19f4b98** 串 “Deploy en dehors de la phase de deploiement”（在部署阶段之外部署）、调日志函数并 `xor al,al` 返回失败。
- 同一 0x19f4b30 方法表第 12 项（0x19f4b60）→ **0x106de50**：push **0x19f4bc4** “C'est la vie (du Deploy)!” 后返回 true。该表 18 项、0x19f4b30–0x19f4b74，紧邻 Deploy 类名/调试串，推断为 TMacroAction_Deploy 的 vtable（无直接 dword 引用）；0x106dec0 在 0x19f4c70，属另一张表（推断 Harass），不算 Deploy。
- 这两点合起来强烈指向 **“只在部署阶段执行”**；加上数据面 33/33 槽都在 FirstGenerator，本档把“开局部署初始单位”作为最可能的解释，但算法细节（选哪些单位/多少/在哪/消耗什么）未跟踪、未实测。

### 2.2 三种形态（+ 闲置）

| 形态 | 对象 | 槽 | 不同生成器 | 策略 | 说明 |
|---|---|---:|---:|---:|---|
| 共池（与同生成器 Attack 的 tuple 相同） | `120314`, `120446`, `120468`, `120475` | 5 | 5 | 5 | “Deploie_vehicules_helicos” 族；120314↔120313、120446↔120445、120468↔120467、120475↔120474 |
| Deployment 专用池 | `120322`, `120453`, `120538` | 25 | 25 | 26 | 120322 23 槽；120453 1 槽；120538 1 槽/2 策略 |
| 教程 PoolType=1 | `121131`, `121144`, `121156` | 3 | 3 | 3 | 121131/121144/121156；无 PML |
| 闲置（0 入边） | `121187`, `121190`, `121274` | 0 | 0 | 0 | 121187/121190 [120612]；121274 [121275] |

> PoolModelList 与 PoolType **严格互斥**：10 + 3 = 13，既没有裸对象（只写 GenerationType 的 Maintain 形态在本类不存在），也没有同时写两种池的对象。

## 3. 五个声明属性

### 3.1 一览表

| 属性 | prop_id | 类型 | used/13 | fill | 值分布 |
|---|---:|---|---:|---:|---|
| `GenerationType` | 1848 | Int32（enum TMacroActionGenerationType） | 13 | 1.000 | 7×13 |
| `ProdProperties` | 1849 | List<TProdProperty（enum）> | 13 | 1.000 | [1]×13 |
| `PoolModelList` | 1850 | List<ObjectReference→TPoolModel> | 10 | 0.769 | List[2]×5、List[1]×5、(absent)×3 |
| `NumberOfMacro` | 1851 | Int32 | 13 | 1.000 | 1×13 |
| `PoolType` | 1916 | UInt32 | 3 | 0.231 | 1×3、(absent)×10 |

> 只有 GenerationType/ProdProperties/NumberOfMacro 是 13/13 必填；PoolModelList 与 PoolType 合计覆盖 13/13 且互斥。没有布尔字段，也没有任何 Float/字符串字段。

### 3.2 `GenerationType` — Int32（enum TMacroActionGenerationType）

- prop_id **1848** · NDF 类型 `Int32 (0x02)` · 填充 **13/13**（fill 1.000）
- 分布：`{"7": 13}`
- **含义**：生成模式枚举（EXE RTTI 证实类型名 TMacroActionGenerationType；10 个宏类各自声明同名字段、prop id 各不相同，Deploy 为 1848；EXE 基类注册 0x10742b0 把它放在对象偏移 +0x0c）。Deploy 13/13 全 = 7，是唯一一个 100% 用 7 的宏类。跨类 GT=7 共 42/193 对象：Deploy 13、Wait 15（全部非 *FixedSize* 的等待）、Capture 9（Capture_3secteurSuite*/Capture_1secteur* 等开局占区）、Attack 3（教程/无增援）、Defense 1（Defense_mode_eco）、AirStrike 1（Strike_neutre）。本类 33/33 槽都在策略 FirstGenerator，与“开局/初始生成”吻合；但 Wait 的 *FixedSize*=GT1（2/2）提示 7 也可能表示“非固定数量/随规模生成”。枚举成员名在 NDF/EXE 字符串里都不存在，语义是推测。
- **典型**：7×13（fill 13/13，唯一取值）。PoolModelList 形态 10 个、PoolType 形态 3 个全是 7。
- **改法/坑**：保留 donor 的 7；不要按其它类“常见 1”的直觉改成 1。Deploy 从未出现 1/4/6/8 等值；改成别的值未测（TDEP-T1）。也别写 0/2/3/5/9（它们只出现在别的宏类或完全未出现）。

### 3.3 `ProdProperties` — List<TProdProperty（enum）>

- prop_id **1849** · NDF 类型 `List (0x11) of Int32 enum values` · 填充 **13/13**（fill 1.000）
- 分布：`{"[1]": 13}`
- **含义**：生产属性列表：TProdProperty 枚举值数组（RTTI 为 evector<W4Type@TProdProperty>），不是 ObjectReference。Deploy 13/13 都是 [1]；AirStrike 有值的 16/16 也全 [1]（AirStrike 另有 3 个缺省裸对象）；Capture 25/50、Attack 2/43、Defense 1/22 也有少数 [1]。全宏族只观测到 1/2/4/6/7/8 六个值；[1] 在 57/193 个宏对象上出现（Deploy 13、AirStrike 16、Capture 25、Attack 2、Defense 1）。可能是“生产属性/可用性标签集合”，无文档、无代码证据、未实测。
- **典型**：[1]×13（fill 1.0）；无缺省、无第二组合。它和 PoolType=1 的教程对象同时出现（3 个对象 PP=[1] 且 PT=1），但全类都是 [1]，不是教程专属。
- **改法/坑**：照抄 [1]；不要从 Attack 抄 [2,4,6,8]、从 Capture 抄 [1,6]、从 Supply 抄 [2,6]、从 Test 抄 [1,7]。它不是池/单位 id，别把它当 bitmask。改成其它值或空表的后果未测（TDEP-T9）。

### 3.4 `PoolModelList` — List<ObjectReference→TPoolModel>

- prop_id **1850** · NDF 类型 `List (0x11) of ObjectReference (0xBBBBBBBB；target class index 346)` · 填充 **10/13**（fill 0.769）
- 分布：`{"List[2]": 5, "List[1]": 5, "(absent)": 3}`
- **含义**：内联 List<ObjectReference→TPoolModel>（目标 class index 346）。10/13 对象有（其余 3 个用 PoolType=1），共 15 条引用 → 9 个池 → 6 种 tuple；list 长度 1–2（2×5、1×5）。9 个池分两族：Deployment 专用 4 个（120575 PoolModel_Deployment、120576 PoolModel_Deployment_Marine、120601 PoolModel_Deployment_BvD、121275 PoolModel_Deployment_Marine_Skirmish）与和 Attack/Defense 共用的 5 个（120565/120566、120595/120596、120612）。4 个“Deploie_vehicules_helicos”在役对象与同生成器 Attack 的 pool tuple 完全相同（120314↔120313、120446↔120445、120468↔120467、120475↔120474）。
- **典型**：10 对象/15 引用/9 池/6 tuple。tuple 频率：[120575,120576]×2 对象（120322 的 23 槽、120538 的 1 槽/2 策略）；[120595,120596]×2（120446、120468）；[120612]×3（120475 在用，121187/121190 闲置）；[120565,120566]×1（120314，2 槽）；[120601]×1（120453）；[121275]×1（121274，0 入边）。池名、元素、ΣPrice×Nb 见 pool_usage。
- **改法/坑**：与 PoolType 严格互斥（10 个有 PML 的全都没有 PT；3 个有 PT 的全都没有 PML）。换 tuple 时保持 target class index=346；改池内容先克隆 TPoolModel，改元素槽位再克隆 TPoolElement（每个元素恰 1 个父）。9 个池中 5 个被 Attack/Defense 共用，改前先看清 pool_usage。deploy 专用池可参考 120575/120576；空表、超过 2 项、混入别的类都没测（TDEP-T3/T4）。

### 3.5 `NumberOfMacro` — Int32

- prop_id **1851** · NDF 类型 `Int32 (0x02)` · 填充 **13/13**（fill 1.000）
- 分布：`{"1": 13}`
- **含义**：宏动作数量（直译）。13/13 都是 1，全类没有第二个值。推测是这条 Deploy 要生成/保留的“宏份数”，和 GeneratorList 中写了几项是两回事（本类 33 个槽、每生成器只 1 项）。全宏族值域 1–3（Capture 有 2/3、Attack 有 2、Defense 有 2、Supply 仅 1、Test/Wait 无此字段），Deploy 只观测到 1。
- **典型**：1×13（fill 1.0）。
- **改法/坑**：保持 1。别因为 120322 被 23 个生成器引用就加它；改成 2/3/0 未测（TDEP-T6）。

### 3.6 `PoolType` — UInt32

- prop_id **1916** · NDF 类型 `UInt32 (0x03)` · 填充 **3/13**（fill 0.231）
- 分布：`{"1": 3, "(absent)": 10}`
- **含义**：池类型/预设池码（UInt32）。只出现在 3 个教程对象 121131 Deploiement_Tuto_2、121144 Deploiement_Tuto_3、121156 Deploiement_Tuto_4，均 = 1，且这 3 个都没有 PoolModelList（全类严格互斥）。跨类同名字段各自成体系：Attack 11–13、Defense 11–13、Capture 31–34、Supply 61、AirStrike 81–82、Deploy 1——像按宏类/教程场景分配的预设池编号；本类只有 1 一个值。TPoolModel.PoolType（28 个海上池写 2）是另一个类的同名字段，别混。
- **典型**：1×3（121131/121144/121156，分别对应 AI Tuto 2/3/4）；其余 10 个对象无此字段。
- **改法/坑**：只有复刻教程对象才写 PoolType=1；普通/遭遇战对象不要写。不要写 2（那是 TPoolModel.PoolType）或抄 Attack 的 11–13。与 PoolModelList 不能同时出现；要试语义/换值用 TDEP-T7。

## 4. 13 个实例

### 4.1 全表（按 id；槽/生/策 = 入边槽位 / 不同生成器 / 不同策略）

| id | EXPR 名 | 形态 | GT | PP | NM | PT | PoolModelList tuple | 槽 | 生 | 策 |
|---:|---|---|---:|---|---:|---:|---|---:|---:|---:|
| 120314 | `Deploie_vehicules_helicos` | 共池(Attack) | 7 | [1] | 1 | — | 120565,120566 | 2 | 2 | 2 |
| 120322 | `Deploiement` | Deployment池 | 7 | [1] | 1 | — | 120575,120576 | 23 | 23 | 23 |
| 120446 | `Deploie_vehicules_helicos_BvD` | 共池(Attack) | 7 | [1] | 1 | — | 120595,120596 | 1 | 1 | 1 |
| 120453 | `Deploiement_T_BvD` | Deployment池 | 7 | [1] | 1 | — | 120601 | 1 | 1 | 1 |
| 120468 | `Deploie_vehicules_helicos_T_BvD` | 共池(Attack) | 7 | [1] | 1 | — | 120595,120596 | 1 | 1 | 1 |
| 120475 | `Deploie_vehicules_helicos_CN` | 共池(Attack) | 7 | [1] | 1 | — | 120612 | 1 | 1 | 1 |
| 120538 | `Deploiement_Mixte` | Deployment池 | 7 | [1] | 1 | — | 120575,120576 | 1 | 1 | 2 |
| 121131 | `Deploiement_Tuto_2` | 教程PT=1 | 7 | [1] | 1 | 1 | — | 1 | 1 | 1 |
| 121144 | `Deploiement_Tuto_3` | 教程PT=1 | 7 | [1] | 1 | 1 | — | 1 | 1 | 1 |
| 121156 | `Deploiement_Tuto_4` | 教程PT=1 | 7 | [1] | 1 | 1 | — | 1 | 1 | 1 |
| 121187 | `Deploie_vehicules_helicos_2KW` | 闲置 | 7 | [1] | 1 | — | 120612 | 0 | 0 | 0 |
| 121190 | `Deploie_vehicules_helicos_2KW_terrestre` | 闲置 | 7 | [1] | 1 | — | 120612 | 0 | 0 | 0 |
| 121274 | `Deploiement_Marine` | 闲置 | 7 | [1] | 1 | — | 121275 | 0 | 0 | 0 |

### 4.2 池 tuple（6 种；15 条引用 / 9 个池）

| 池 tuple | 池名 | 对象 | 槽 | 生 | 策 | ΣPrice×Nb | 元素数 |
|---|---|---|---:|---:|---:|---|---|
| 120575,120576 | PoolModel_Deployment / PoolModel_Deployment_Marine | 120322,120538 | 24 | 24 | 25 | 175,225 | 2,3 |
| 120565,120566 | PoolModel_defense_blindee / PoolModel_Defense_Marine | 120314 | 2 | 2 | 2 | 625,1180 | 6,7 |
| 120595,120596 | PoolModel_defense_blindee_BvD / PoolModel_Attaque_Marine_BvD | 120446,120468 | 2 | 2 | 2 | 625,1270 | 6,8 |
| 120601 | PoolModel_Deployment_BvD | 120453 | 1 | 1 | 1 | 175 | 2 |
| 120612 | PoolModel_attaque_marine_CN1 | 120475,121187,121190 | 1 | 1 | 1 | 1075 | 7 |
| 121275 | PoolModel_Deployment_Marine_Skirmish | 121274 | 0 | 0 | 0 | 1250 | 4 |

### 4.3 共享与可达

- **对象级共享**：120322 23 槽/23 生成器/23 策略（本类 33 槽的 69.7%）；120314 2 槽；其余 8 个被引用对象各 1 槽（其中 120538 的 1 槽被 119952/119953 两个策略共用）。
- **生成器共享**：119956 是 119926（AI Attack）和 121070 的 FirstGenerator（Deploy 120314）；120290 是 119952/119953 的 FirstGenerator（Deploy 120538）。
- **7 个不含 Deploy 的策略**：119945 AI Attack、119954/119955 AI Defense Progressive、120254（无名字，14×Test）、121101 AI Defense、121130 AI Tuto 1、121185（无名字）。对应的首生成器：120099、120305×2、120500、121102、121126、121181。
- **闲置**：121187、121190（2KW 名，PML [120612]）、121274（[121275]）；另有未用池 121248 `PoolModel_Deployment_2KW`（2 元素、175；仅 wrapper 125990 引用）。

### 4.4 典型样本

- **120322 `Deploiement`**（主通用部署模板（最重））— 23 槽 / 23 生成器 / 23 策略；GT7、PP[1]、NM1、PML [120575,120576]（Deployment + Deployment_Marine）；槽位 0/1/3/5。改它=影响 23 个策略的 FirstGenerator 开局。
- **120314 `Deploie_vehicules_helicos`**（与 Attack 共池的部署族（最典型））— 2 槽 / 2 生成器 / 2 策略（119926 AI Attack 的 119956 槽 5；121070 的 121071 槽 6）；PML [120565,120566] = 同生成器 Attack 120313 的 tuple。也是 119956 的 [Capture, Attack×4, Deploy, Supply] 样本。
- **120446 `Deploie_vehicules_helicos_BvD`**（BvD 共池部署）— 1 槽 / 生成器 120076 / 策略 119941 AI Attack；PML [120595,120596] = Attack 120445 的 tuple；GT7 PP[1] NM1。
- **120453 `Deploiement_T_BvD`**（单池部署（T_BvD））— 1 槽 / 生成器 120079 / 策略 119942 AI Defense Progressive；只 1 个池 [120601]（Deployment_BvD，2 元素 175）——不是所有 T_BvD 都成对。
- **120538 `Deploiement_Mixte`**（两策略共享的 Mixte）— 1 槽 / 生成器 120290 / 2 策略（119952、119953 AI Defense Progressive）；PML 与 120322 完全相同 [120575,120576]，名字里的 Mixte 不表示不同池。
- **121131 `Deploiement_Tuto_2`**（教程预设（PoolType=1））— 1 槽 / 首生成器 121139 / 策略 121143 AI Tuto 2；无 PML，只有 PoolType=1；GT7 PP[1] NM1。121144/121156 同签名，对应 Tuto 3/4。
- **120475 `Deploie_vehicules_helicos_CN`**（CN 海池部署）— 1 槽 / 生成器 120096 / 策略 119944 AI Attack；PML [120612]（attaque_marine_CN1）= Attack 120474 的 tuple；只有一个池。
- **121274 `Deploiement_Marine`**（0 入边的 Marine 部署）— 0 槽；PML [121275]（Deployment_Marine_Skirmish，4 元素，Σ1250，pool 只能经本对象到达）；与 2KW 的未用对象一起看，像原型/遗留。
- **121187 `Deploie_vehicules_helicos_2KW`**（0 入边的 2KW（池其实是 CN 海攻））— 0 槽；PML [120612]（与 120475 同 tuple）；另有未用池 121248 Deployment_2KW（2 元素 175，wrapper 125990 独占）。121190（_2KW_terrestre）同签名同池。

### 4.5 完整属性签名（7 组，13 个对象；8 对完全重复）

- ×3：`120475`, `121187`, `121190` — `{"GenerationType": 7, "NumberOfMacro": 1, "PoolModelList": [120612], "ProdProperties": [1]}`
- ×3：`121131`, `121144`, `121156` — `{"GenerationType": 7, "NumberOfMacro": 1, "PoolType": 1, "ProdProperties": [1]}`
- ×2：`120322`, `120538` — `{"GenerationType": 7, "NumberOfMacro": 1, "PoolModelList": [120575, 120576], "ProdProperties": [1]}`
- ×2：`120446`, `120468` — `{"GenerationType": 7, "NumberOfMacro": 1, "PoolModelList": [120595, 120596], "ProdProperties": [1]}`
- ×1：`120314` — `{"GenerationType": 7, "NumberOfMacro": 1, "PoolModelList": [120565, 120566], "ProdProperties": [1]}`
- ×1：`120453` — `{"GenerationType": 7, "NumberOfMacro": 1, "PoolModelList": [120601], "ProdProperties": [1]}`
- ×1：`121274` — `{"GenerationType": 7, "NumberOfMacro": 1, "PoolModelList": [121275], "ProdProperties": [1]}`

## 5. 策略覆盖（34/41）

| 策略 id | 名字（无名用 #id） | FirstGenerator | Deploy 对象 | 槽位 | 生成器长度 |
|---:|---|---:|---:|---:|---:|
| 119926 | AI Attack | 119956 | 120314 `Deploie_vehicules_helicos` | 5 | 7 |
| 119927 | AI Defense Progressive | 119959 | 120322 `Deploiement` | 3 | 7 |
| 119928 | AI Defense Ultime | 119973 | 120322 `Deploiement` | 0 | 5 |
| 119929 | AI Rush | 119979 | 120322 `Deploiement` | 0 | 6 |
| 119930 | AI alamo | 119983 | 120322 `Deploiement` | 0 | 7 |
| 119931 | AI Attack | 119992 | 120322 `Deploiement` | 0 | 6 |
| 119932 | AI Defense Progressive | 120001 | 120322 `Deploiement` | 3 | 7 |
| 119933 | AI Defense Ultime | 120015 | 120322 `Deploiement` | 0 | 5 |
| 119934 | AI Rush | 120021 | 120322 `Deploiement` | 0 | 6 |
| 119935 | AI alamo | 120025 | 120322 `Deploiement` | 0 | 7 |
| 119936 | AI Attack | 120034 | 120322 `Deploiement` | 0 | 7 |
| 119937 | AI Defense Progressive | 120043 | 120322 `Deploiement` | 3 | 7 |
| 119938 | AI Defense Ultime | 120057 | 120322 `Deploiement` | 0 | 5 |
| 119939 | AI Rush | 120063 | 120322 `Deploiement` | 0 | 6 |
| 119940 | AI alamo | 120067 | 120322 `Deploiement` | 0 | 7 |
| 119941 | AI Attack | 120076 | 120446 `Deploie_vehicules_helicos_BvD` | 5 | 7 |
| 119942 | AI Defense Progressive | 120079 | 120453 `Deploiement_T_BvD` | 3 | 7 |
| 119943 | AI Attack | 120093 | 120468 `Deploie_vehicules_helicos_T_BvD` | 5 | 7 |
| 119944 | AI Attack | 120096 | 120475 `Deploie_vehicules_helicos_CN` | 3 | 5 |
| 119946 | AI Attack | 120103 | 120322 `Deploiement` | 1 | 7 |
| 119947 | AI Attack | 120108 | 120322 `Deploiement` | 1 | 5 |
| 119949 | AI Attack | 120255 | 120322 `Deploiement` | 0 | 6 |
| 119950 | AI Defense Progressive | 120264 | 120322 `Deploiement` | 1 | 7 |
| 119951 | #119951 | 120275 | 120322 `Deploiement` | 5 | 10 |
| 119952 | AI Defense Progressive | 120290 | 120538 `Deploiement_Mixte` | 3 | 8 |
| 119953 | AI Defense Progressive | 120290 | 120538 `Deploiement_Mixte` | 3 | 8 |
| 121036 | AI Defense | 121019 | 120322 `Deploiement` | 0 | 8 |
| 121053 | Neutral AI | 121039 | 120322 `Deploiement` | 0 | 6 |
| 121068 | #121068 | 121054 | 120322 `Deploiement` | 3 | 6 |
| 121070 | #121070 | 121071 | 120314 `Deploie_vehicules_helicos` | 6 | 8 |
| 121121 | Turtle AI | 121108 | 120322 `Deploiement` | 0 | 9 |
| 121143 | AI Tuto 2 | 121139 | 121131 `Deploiement_Tuto_2` | 0 | 4 |
| 121155 | AI Tuto 3 | 121151 | 121144 `Deploiement_Tuto_3` | 0 | 3 |
| 121169 | #121169 | 121165 | 121156 `Deploiement_Tuto_4` | 0 | 3 |

> 34 个策略全部是“FirstGenerator 的 GeneratorList 含 Deploy”；不存在“后续状态才有 Deploy”。7 个例外见 §4.3。GeneratorList 是否按序执行、Deploy 是否先于同列表的 Capture/Attack 执行，未证（见 TSequenceGenerator 深档 SGEN-T1）。

## 6. 9 个池的明细

| 池 id | EXPR 名 | TPoolModel.PoolType | 元素 | ΣPrice×Nb | 池的宏类 | Deploy 引用对象 | 宏引用数 | wrapper 数 | 生成器可达 |
|---:|---|---:|---:|---:|---|---|---:|---:|---|
| 120565 | `PoolModel_defense_blindee` | — | 6 | 625 | Attack/Defense/Deploy | 120314 | 11 | 1 | 是 |
| 120566 | `PoolModel_Defense_Marine` | 2 | 7 | 1180 | Attack/Defense/Deploy | 120314 | 11 | 1 | 是 |
| 120575 | `PoolModel_Deployment` | — | 2 | 175 | Deploy | 120322,120538 | 2 | 2 | 是 |
| 120576 | `PoolModel_Deployment_Marine` | 2 | 3 | 225 | Deploy | 120322,120538 | 2 | 2 | 是 |
| 120595 | `PoolModel_defense_blindee_BvD` | — | 6 | 625 | Attack/Defense/Deploy | 120446,120468 | 5 | 1 | 是 |
| 120596 | `PoolModel_Attaque_Marine_BvD` | 2 | 8 | 1270 | Attack/Defense/Deploy | 120446,120468 | 5 | 1 | 是 |
| 120601 | `PoolModel_Deployment_BvD` | — | 2 | 175 | Deploy | 120453 | 1 | 1 | 是 |
| 120612 | `PoolModel_attaque_marine_CN1` | 2 | 7 | 1075 | Attack/Deploy | 120475,121187,121190 | 4 | 1 | 是 |
| 121275 | `PoolModel_Deployment_Marine_Skirmish` | 2 | 4 | 1250 | Deploy | 121274 | 1 | 1 | 否 |

> 9/9 个池都有 `TEugBListPBaseClass` wrapper（`PoolModelList_*`，共 11 条 wrapper 引用：120575/120576 各 2，其余 7 个各 1）。wrapper 是另一份静态池表，不参与 GeneratorList 引用；本档只记录，不当作出边。

**Deployment 专用池的元素**（完整版）：


**120575 `PoolModel_Deployment`** — PoolType=—，2 元素，Σ175，仅 Deploy 引用（120322,120538）。

| element | TypePriority（枚举名） | Price | Nb | Required | FixedNb | TransportTypePriority |
|---:|---|---:|---:|---|---|---|
| 120717 | SupplyDep | 75 | 1 | — | — | — |
| 120718 | InfAA、Aamiss、Aavehicl、ADATSveh、Support、ATG_AAhe、GUN_AAsh、GUN_ship | 50 | 2 | — | — | 41,3 |

**120576 `PoolModel_Deployment_Marine`** — PoolType=2，3 元素，Σ225，仅 Deploy 引用（120322,120538）。

| element | TypePriority（枚举名） | Price | Nb | Required | FixedNb | TransportTypePriority |
|---:|---|---:|---:|---|---|---|
| 120719 | FlagShip_light、FlagShip | 100 | 1 | — | True | — |
| 120720 | EscortBoat_CWIS、EscortBoat_AA | 75 | 1 | — | True | — |
| 120721 | CostalSupport | 50 | 1 | — | True | — |

**120601 `PoolModel_Deployment_BvD`** — PoolType=—，2 元素，Σ175，仅 Deploy 引用（120453）。

| element | TypePriority（枚举名） | Price | Nb | Required | FixedNb | TransportTypePriority |
|---:|---|---:|---:|---|---|---|
| 120796 | SupplyDep | 75 | 1 | — | — | — |
| 120797 | Aamiss、Aavehicl、ADATSveh | 50 | 2 | — | — | — |

**121275 `PoolModel_Deployment_Marine_Skirmish`** — PoolType=2，4 元素，Σ1250，仅 Deploy 引用（121274）。

| element | TypePriority（枚举名） | Price | Nb | Required | FixedNb | TransportTypePriority |
|---:|---|---:|---:|---|---|---|
| 121276 | FlagShip、EscortBoat | 500 | 1 | — | True | — |
| 121277 | EscortBoat、FlagShip、EscortBoat_antiship | 200 | 2 | — | True | — |
| 121278 | EscortBoat_antiship、EscortBoat、FlagShip | 100 | 2 | — | True | — |
| 121279 | EscortBoat_CWIS、EscortBoat_AA | 75 | 2 | — | True | — |

**共享池（120565/120566、120595/120596、120612）** 同样在 TPoolModel 深档里有 9 行摘要；本档在 §6 汇总、在 `data/modules/deep/TMacroActionDescriptor_Deploy.json` 的 `pool_usage.pools[*].elements` 给出 45 个元素的全量明细。共享池的 `macro_classes` 均含 Attack/Defense（120612 是 Attack），改它们会波及别的宏。

### 6.1 元素统计与 2KW 未用池

- 9 个池共 **45** 个 TPoolElement：**Required 全为 0**；**FixedNb=20**；有 TransportTypePriority 的 9 个；TypePriority 共 172 次出现、43 个不同兵种类型（`SupplyDep`、`MBT_*`、`EscortBoat`、`FlagShip`、`CostalSupport`、`Aamiss`、`ADATSveh` 等）。
- **121248 `PoolModel_Deployment_2KW`**：PoolType 缺省，2 元素（121249 SupplyDep 75×1；121250 Aamiss/Aavehicl/ADATSveh 50×2），Σ175；**macro_ref_count=0**，只被 wrapper 125990 `PoolModelList_Deploy_2KW` 引用。两个未用 2KW Deploy（121187、121190）的 PML 反而都指向 120612 `PoolModel_attaque_marine_CN1`（7 元素，1075）。像“2KW 部署原型没接完 / 接错”。

## 7. EXE / RTTI 证据

> D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe（与 data/orig/WarGame3.exe.orig 同哈希）；30,103,040 B；SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE；只读 pefile+capstone/re_xrefs.pkl，未启动游戏、未改 EXE

### 7.1 RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）

- `TMacroActionGenerationType traits`: 11912–11913, 12103
- `TProdProperty list traits`: 11914–11917, 12104
- `evector<refptr<TPoolModel>> traits`: 11918, 12105
- `TMacroAction_Wargame`: 11985
- `TMacroActionDescriptor_Wargame`: 12005
- `TMacroActionDescriptor`: 12006
- `TMacroActionDescriptor_Deploy`: 12035
- `TMacroAction_Deploy`: 12036
- `TTreeGenerator_ManageTransport`: 12012（通用名，未证与 Deploy 相关）
- `TTreeGenerator_DispatchTransportCalled`: 12068（通用名，未证与 Deploy 相关）
- `no_deploy_tree`: RTTI 无 TTreeGenerator_Deploy、无 TActionIA_Deploy

### 7.2 类注册 / 工厂

- **class_name_va**：0x19f4b78（TMacroActionDescriptor_Deploy；xref 0x1047053 push 0x19f4b78）
- **class_descriptor_ctor**：0x1046ff0–0x104706a：push 0；push 0x48（对象大小）；push 0x19f4b78；push 0x10671d0；push [0x2058ce8]；call 0x54f140；结果存 [0x2058cf0]
- **factory_va**：0x10671d0：push 0x48；call 0x556f90（分配）；call 0x1023b20（基类 ctor）；mov [esi],0x19f4ad4（vtable）；无 +0x48 字段初始化
- **descriptor_vtable**：0x19f4ad4
- **object_size**：0x48（与 Defense 相同；Attack 0x4c、Capture 0x5c）→ 无额外字段
- **class_ptr**：0x2058cf0
- **adjacent_factory_note**：相邻的 0x1067250（vtable 0x19f4be4，大小 0x48）不是 TMacroAction_Deploy：0x10470a0 的注册用类名串 0x19f4cb4 = TMacroActionDescriptor_Harass。TMacroAction_Deploy 类名只在 RTTI（12036）出现，没有自己的类名注册串；0x19f4b30 方法表是按相邻布局判定的（见 deployment_phase_gate）。

### 7.3 字段注册

- **基类注册函数**：0x10742b0（对 [0x2058ce8] 的类描述符注册 10 个字段）
- **NDF Deploy 的 5 个属性对应的基类偏移**：{"GenerationType": "+0x0c", "ProdProperties": "+0x10", "PoolModelList": "+0x20", "PoolType": "+0x30", "NumberOfMacro": "+0x40"}
- **子类注册**：无：Deploy 的类描述符指针 [0x2058cf0] 只在 0x1029be7/0x102db3d/0x1047022/0x104706b/0x1047081/0x10671f6/0x1091f31 被引用（析构/类注册/工厂/一个 getter），没有一处落在 0x1074xxx 的属性注册区；工厂 0x10671d0 也不初始化 +0x48。NDF 的 5 个属性全是基类字段子集。
- **坑**：EXE 基类注册比 NDF Deploy 声明多 5 个字段（LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainForever/MaintainDescriptor）。NDF 严格 schema：这 5 个不能写进 Deploy 对象。

```text
基类 0x10742b0 注册的 10 个字段：
  GenerationType       +0x0c enum
  ProdProperties       +0x10 vector<TProdProperty>
  PoolModelList        +0x20 vector<refptr<TPoolModel>>
  PoolType             +0x30 uint
  LaunchASAP_RatioMin  +0x34 float
  RatioMax             +0x38 float
  WithdrawalFactor     +0x3c float
  NumberOfMacro        +0x40 int
  MaintainForever      +0x44 bool
  MaintainDescriptor   +0x45 bool
```

### 7.4 部署阶段检查（最重要的语义线索）

- **方法**：0x106c350（0x19f4b30 方法表第 6 项：0x19f4b30+0x18=0x19f4b48 处存 0x106c350；该表 18 项、0x19f4b30–0x19f4b74，紧邻 Deploy 类名/调试串，推断为 TMacroAction_Deploy 的 vtable；没有从代码发现直接 dword 引用）
- **vtable**：0x19f4b30（18 项，0x19f4b30–0x19f4b74；含 0x106c350 第 6 项、0x106de50 第 12 项；紧邻 Deploy 类名/调试串，推断；该地址没有直接 dword 引用。0x106dec0 在 0x19f4c70，属于 0x19f4c40 的表——推断为 TMacroAction_Harass 的 vtable，不算 Deploy）
- **串**：0x19f4b98 “Deploy en dehors de la phase de deploiement”（在部署阶段之外部署）（xref 0x106c39d push 0x19f4b98）
- **逻辑**：0x106c350 先 mov dword [ebx+0x14],4；随后 mov eax,[0x2036850]; mov eax,[eax+0x2c]; cmp dword [eax+0x464],1; je 0x106c3c8。≠1 时 push 0x19f4b98、调日志函数、xor al,al 返回失败。=1 时继续（0x106c3c8 起 call 0x1058bf0 带 1.0 浮点、遍历 [ecx+0x444] 数组，形似选点/生成流程）。
- **另一串**：0x19f4bc4 “C'est la vie (du Deploy)!”（xref 0x106de7c，在 0x106de50 中 push；该函数同属 0x19f4b30 方法表：0x19f4b60 第 12 项；push 后调日志并 mov al,1; ret）
- **解读**：TMacroAction_Deploy 有“只在部署阶段可执行”的前置检查（否则失败并记日志）——这是本类最硬的语义证据；与 33/33 槽都在 FirstGenerator 的数据完全一致。全局状态字段 [0x2036850]→+0x2c→+0x464 的确切成员名未解析。

```text
0x106c350 ≈ CanDo / precondition 形状（只读，未改）：
    mov dword [ebx+0x14], 4
    mov eax, [0x2036850]
    mov eax, [eax+0x2c]
    cmp dword [eax+0x464], 1
    je  0x106c3c8          ; 是部署阶段 → 继续（后面 0x1058bf0 / [ecx+0x444] 数组）
    push 0x19f4b98         ; "Deploy en dehors de la phase de deploiement"
    ... log ...
    xor al, al ; ret       ; 失败
```

> 字符串只证明“有部署阶段前置检查”，不等于“Deploy 宏就是玩家看到的开局摆兵”；`[0x2036850]` 这条链的成员名未解析。

## 8. 与 9 个兄弟类的共性与差异

| 类 | 对象 | 声明属性 | 槽 | 被引对象 | PoolModelList | PoolType 值 | GenerationType 分布 | NumberOfMacro | 备注 |
|---|---:|---:|---:|---:|---|---|---|---|---|
| `Capture` | 50 | 10 | 266 | 42 | 33 obj / 55 refs | 31–34 (14 obj) | 1:31, 7:9, 2:7, 8:2, 4:1 | 1:33, 2:4, 3:3 | 最大类；5 个独有字段。开局类 Capture_3secteurSuite* 等 9 个是 GT7。 |
| `Attack` | 43 | 10 | 160 | 35 | 29 obj / 107 refs | 11–13 (12 obj) | 1:37, 7:3, 4:1, 6:1, 8:1 | 1:39, 2:1 | 主攻；Ratio/LAS/WF/TargetSelection/MaintainForever；与 Deploy 共享 PML 池 120565/120566/120595/120596/120612。 |
| `Deploy` | 13 | 5 | 33 | 10 | 10 obj / 15 refs | 1 (3 obj) | 7:13 | 1:13 | 本档；全部 GT7、PP[1]；无 TargetSelection/Ratio/Withdraw/MaintainForever；33/33 槽在 FirstGenerator。 |
| `Supply` | 10 | 6 | 132 | 6 | 6 obj / 12 refs | 61 (2 obj) | 1:8, 4:2 | 1:8 | Supply_neutre 120315 与 27/33 个含 Deploy 的生成器同列；GT4 的 120571 是 Supply_Maintain。 |
| `Defense` | 22 | 9 | 125 | 20 | 12 obj / 29 refs | 11–13 (6 obj) | 1:15, 8:3, 5:2, 4:1, 7:1 | 1:17, 2:1 | 与 Deploy 共享 Gen/PP/PML/NM/PoolType 5 个字段名；共用池 120565/120566/120595/120596；GT5 专属；无 TargetSelection。 |
| `AirStrike` | 19 | 6 | 246 | 19 | 14 obj / 20 refs | 81–82 (2 obj) | 1:15, 8:2, 7:1, 4:1 | 1:16 | 与 Deploy 共享 Gen/PP/PML/NM/PoolType；PP 有值全 [1] 与 Deploy 同；含 TargetSelection 与 3 个 Maintain 裸对象。 |
| `Reco` | 4 | 7 | 8 | 4 | 3 obj / 5 refs | — | 9:3, 4:1 | 1:3 | GT9 专属；MaintainForever/MaintainDescriptor/MaxNumberOfReco；无 PoolType。 |
| `Wait` | 17 | 2 | 70 | 13 | 0 | — | 7:15, 1:2 | — | 只有 GenerationType + Duration；GT7 多数；与 Deploy 共享 GT7 但无任何池/生产字段；两个 *FixedSize*=GT1。 |
| `Test` | 14 | 4 | 14 | 14 | 0 | — | 3:14 | — | 全 GT3、PP[1,7]、TestType 1–14、TargetSelection 全 2；14 个槽全在首生成器 120500（同 Deploy 的 100% FirstGenerator 特征）。 |
| `Harass` | 1 | 4 | 0 | 0 | 1 obj / 6 refs | — | 1:1 | 1:1 | 唯一对象 120995；0 入边；与 Deploy 共享 4 个字段名，但无 PoolType。 |

- **Deploy 没有任何专属声明字段**：Deploy 的 5 个声明属性没有一个只属于它：GenerationType 全部 10 类、ProdProperties 9 类（除 Wait）、PoolModelList 8 类、NumberOfMacro 8 类、PoolType 6 类都有。它也没有任何独有参数；与 Attack/Defense 的差别在于缺少 TargetSelection/Ratio/Withdraw/MaintainForever 等，而不是多出什么。
- **Deploy 与 Defense 同名 5 字段**：GenerationType、ProdProperties、PoolModelList、NumberOfMacro、PoolType；与 Attack/AirStrike 的同名字段也相同，但 Deploy 少了 Attack 的 Ratio/Target/MaintainForever。
- **只读旁证**：TProdProperty 的成员名无数据可读；Deploy 是唯一 *全部对象* 为 GT7 的类；Test 是唯一另一类 100% 槽位在首生成器的类（14/14 在 120500）。
- **PoolType 值域按类分**：Deploy 1、Attack/Defense 11–13、Capture 31–34、Supply 61、AirStrike 81–82。

### 8.1 共享属性矩阵

| 属性 | 谁声明 |
|---|---|
| `GenerationType` | 全部 10 个宏类（193 个对象） |
| `ProdProperties` | 9 个类（除 Wait；176 个对象有声明） |
| `PoolModelList` | 8 个类（Capture/Attack/Deploy/Defense/AirStrike/Supply/Reco/Harass） |
| `PoolType` | 6 个类（Capture/Attack/Deploy/Defense/AirStrike/Supply） |
| `NumberOfMacro` | 8 个类（除 Wait/Test） |
| `LaunchASAP_RatioMin` | Attack + Defense |
| `RatioMax` | Attack + Defense |
| `WithdrawalFactor` | Attack + Defense |
| `TargetSelection` | Attack + AirStrike + Test |
| `MaintainForever` | Attack + Defense + Supply + Reco |
| `Duration` | Wait 独有 |
| `TestType` | Test 独有 |
| `MaxNumberOfReco / MaintainDescriptor` | Reco 独有（NDF） |
| `CaptureType / CaptureMinPoolValue / ZoneCrossingFactor / CaptureFearValue / CommandUnitStayStill` | Capture 独有 |
| `Deploy 独有` | 无（0 个） |

## 9. 怎么用 / 怎么改

① 定位：按 class index 335（或类名 TMacroActionDescriptor_Deploy）过滤 13 个对象；id 120314–121274 是 13 个孤立 id（13 段、每段 1 个；跨度 961 缺 948；没有任何相邻对），别按 id 区间遍历。13/13 TOPO 顶层、13/13 有唯一 EXPR 导出名 $/GFX/Everything/<name>（Deploiement、Deploie_vehicules_helicos*、Deploiement_Tuto_2/3/4 等）；无 ClassNameForDebug/_ShortDatabaseName/普通字符串。不是单位模块：/unit 从 T-34 进不到（295 对象闭包 0 命中）；只能表编辑器或 NDF 脚本改。

② 选模板（按形态，不要跨形态拼）：通用部署首选 120322 Deploiement（23 槽/23 生成器/23 策略，PML [120575,120576]，槽位 0/1/3/5）；与 Attack 共池的 Deploie_vehicules_helicos 族 120314（[120565,120566]，2 槽：119956 槽 5、121071 槽 6）、120446（[120595,120596]，120076）、120468（[120595,120596]，120093）、120475（[120612]，120096）；单池/变体：120453 Deploiement_T_BvD（[120601]，120079）、120538 Deploiement_Mixte（复用 [120575,120576]，1 槽/2 策略）；教程：121131/121144/121156（PoolType=1，无 PML，对应 AI Tuto 2/3/4）；闲置：121187、121190（[120612]）、121274（[121275]）。

③ 隔离（先克隆宏，再动生成器）：含 Deploy 的 33 个生成器全部是策略 FirstGenerator，改共享宏=改开局。最重 120322（23 槽/23 生成器/23 策略）→ 要只改一个策略，克隆 120322 + 克隆目标 FirstGenerator（如 121019）并改该策略 FirstGenerator 的引用；120314 被 2 个（119926 的 119956；121070 的 121071）；120538 的 120290 被 119952/119953 两个策略共用。先读 TSequenceGeneratorDescriptor_Wargame 深档的 strategy_ids/first_generator。

④ 改池：PML 每项必须 target class index=346（TPoolModel）。改池内容先克隆 TPoolModel；改槽位（TypePriority/Price/Nb/Required/FixedNb/TransportTypePriority）还要克隆 TPoolElement（335 个元素各恰 1 个父）。9 个池里 5 个与 Attack/Defense 共用（120565/120566 → 11 宏、120595/120596 → 5 宏、120612 → 4 宏）；只有 4 个 Deployment 专用池（120575/120576/120601/121275）是 Deploy 独占。4 个共池 Deploy 与同生成器 Attack 共享 tuple：改 120565 等等于同时改 Attack。

⑤ 数值照原版：GenerationType=7、ProdProperties=[1]、NumberOfMacro=1 都是 13/13 同一档；PoolModelList 只有 1–2 项（2×5、1×5）；PoolType=1 只在 3 个教程对象。没有 float/bool/ratio 字段：不要从 Attack/Defense 抄 LaunchASAP_RatioMin/RatioMax/WithdrawalFactor/MaintainForever/TargetSelection；NDF 的 Deploy schema 只声明 5 个属性，EXE 基类另有 5 个槽（+0x34..+0x45）也不属于本类 NDF。

⑥ 不要混模式：PoolModelList（10 个对象）与 PoolType（3 个对象）严格互斥；PoolType=1 是 Deploy 自己的教程预设（不是 TPoolModel.PoolType=2）；别抄 Attack/Defense 的 11–13、Capture 的 31–34、AirStrike 的 81–82、Supply 的 61。普通/遭遇战用 PoolModelList 形态。

⑦ 知可达性：33/33 槽在策略 FirstGenerator，无 Origine 门控问题；10/13 对象被引用，3 个 0 入边（121187、121190、121274）；34/41 策略含 Deploy；7 个不含：119945、119954、119955、120254、121101、121130、121185（首生成器 120099、120305×2、120500、121102、121126、121181）。

⑧ 验证：改动后固定地图/种子/难度 AI 对 AI ≥3 局，记录部署阶段 AI 摆出的单位类别/数量/位置、是否延迟到战斗阶段、日志是否出现部署阶段串；测试规格见 tests 的 TDEP-T1..T12。

## 10. 坑（pitfalls）

1. 不是单位模块：没有 ControllerName / InitStage / Selection / Default / _ShortDatabaseName / ClassNameForDebug / 普通字符串。Unit_T34_85M #19914 的 ObjectReference BFS 闭包是 295 对象 / 107 类，Deploy=0、任何 TMacroActionDescriptor_*=0、TSequenceGeneratorDescriptor_Wargame=0；data/editor/project.json 也 0 命中。只能在表编辑器或 NDF 脚本里改，/unit 的单位页点不到它。
2. 不是没有名字：13/13 有唯一 EXPR 导出路径 $/GFX/Everything/<name>（全库 15,874 条路径唯一）；名字是 Deploiement、Deploie_vehicules_helicos、Deploiement_Tuto_2/3/4 等（见 instances[*].expr）。不要按 ClassNameForDebug 找（没有）。
3. id 不连续：120314–121274 只有 13 个孤立 id（13 段、每段 1 个；跨度 961 缺 948；连一对相邻的都没有），中间夹着别的类。必须按 class index 335 或类名过滤，绝不要按 id 区间列举。
4. EXE 基类有 10 个字段槽 ≠ NDF 可写 5 个：Deploy 的 NDF schema 只声明 GenerationType / ProdProperties / PoolModelList / NumberOfMacro / PoolType。不要写 LaunchASAP_RatioMin、RatioMax、WithdrawalFactor、MaintainForever、MaintainDescriptor、TargetSelection（NDF 未声明、严格 schema，后果未测 TDEP-T10）。
5. 全类 GenerationType 都是 7：不要因为 Attack 主流是 1 就归一化。GT7 不是 Deploy 专属：Wait 15/17（非 FixedSize）、Capture 9（开局占区）、Attack 3、Defense 1、AirStrike 1 也是 7。
6. 两种池模式严格互斥：PoolModelList 10 个（都没有 PoolType）对 PoolType 3 个（都没有 PML）。没有裸对象，也没有“两者都写”的对象。
7. PoolType=1 是 Deploy 自己的教程预设值：不要抄 Attack/Defense 的 11–13、Capture 31–34、AirStrike 81–82、Supply 61；不要写 TPoolModel.PoolType=2（另一个类的同名字段）。
8. 9 个池里 5 个与 Attack/Defense 共用：120565/120566（11 个宏共用，Attack×2 + Defense×8 + Deploy×1）、120595/120596（5 宏）、120612（4 宏：Attack 120474 + Deploy 120475/121187/121190）。改池内容前先克隆 TPoolModel，改槽位还要克隆 TPoolElement（每个元素恰 1 个父）；直接改会波及别的宏。只有 4 个 Deployment 专用池（120575/120576/120601/121275）没被别的类引用。
9. 120322 Deploiement 是共享中心：23 槽 / 23 生成器 / 23 策略（本类 33 槽的 69.7%）。改它一个字段就会影响 23 个策略的开局；要只改一个策略，必须克隆 120322 + 目标 FirstGenerator，并改该策略 FirstGenerator 的引用（还要注意该生成器是否被别的策略共用）。
10. 生成器共享：119956 是 119926（AI Attack）的 FirstGenerator；121070（未命名）的 FirstGenerator 是 121071——两者都放 Deploy 120314；119956 也在 121070 的 generators_used 里但不可达。120290 同时是 119952/119953 的 FirstGenerator（Deploy 120538，1 槽覆盖 2 策略）。改 GeneratorList 前先查 TSequenceGenerator 深档的 strategy_ids/reachable。
11. 33/33 个 Deploy 槽都在策略 FirstGenerator（32 origin_only + 1 first_only=121071）；全类没有任何 Deploy 出现在中盘生成器。EXE 的部署阶段检查也指向“只在部署阶段”。别默认把它插进任意生成器能生效（未测；TDEP-T2/T12）。
12. 3 个 0 入边对象：121187（Deploie_vehicules_helicos_2KW）、121190（..._2KW_terrestre）、121274（Deploiement_Marine）——改它们看不到效果。另有 Deployment_2KW 池 121248（2 元素、175；只被 wrapper 125990 引用）完全没有宏引用，而 121187/121190 的 PML 反而指向 120612（CN 海攻池）；像没接完的 2KW 原型。
13. 34/41 个策略第一生成器含 Deploy；7 个没有：119945 AI Attack、119954/119955 AI Defense Progressive、120254（无名，14×Test）、121101 AI Defense、121130 AI Tuto 1、121185（无名）。不要以为每个策略都一定有 Deploy；这 7 个是“默认行为/脚本/遗留”还是缺数据未证。
14. PML 长度只有 1–2（2×5、1×5），和 Attack 的 1–6 不同：不要默认拼“陆 + 海”。120453 [120601]、120475/121187/121190 [120612]、121274 [121275] 都是单池；只有 120453 是 T 方单池，而 120446/120468（BvD）都是两池。
15. Deploiement_Mixte（120538）的池与 120322 完全相同（[120575,120576]）：Mixte 不是“不同于 Deployment 的另一种池 tuple”。
16. “Deploie_vehicules_helicos” 的 4 个在役对象与同生成器 Attack 的 pool tuple 完全相同（120314↔120313、120446↔120445、120468↔120467、120475↔120474）：不要以为 Deploy 单独定义了一套兵种构成；改池同时改 Attack。反过来，120322/120453/120538 的 Deployment 专用池才是 Deploy 独有。
17. 槽位位置不固定：0×18、1×3、3×7、5×4、6×1；前项 None×18/Capture×10/Attack×4/Reco×1，后项 Capture×18/Supply×7/Defense×5/Attack×2/AirStrike×1。不要用“总是第一个/总是在 Attack 后面”找它。GeneratorList 是否有序执行未证。
18. 13 个对象没有缺省：GenerationType、ProdProperties、NumberOfMacro 13/13 全填；PoolModelList / PoolType 合计覆盖 13/13（互斥）。不要按“稀疏实例”的惯性以为还有缺省默认值可挖；缺失字段的默认行为在本类没有样本。
19. 别把 NumberOfMacro 和 GeneratorList 的“出现次数”混：全类 NM=1；33 槽每个生成器恰好 1 项（没有重复 Deploy 的生成器）。NumberOfMacro 改成 2/3 未测。
20. EXE 串 “Deploy en dehors de la phase de deploiement” 只证明有部署阶段前置检查，不证明“Deploy 宏就=玩家看到的初始摆兵”；它也可能是别的部署阶段辅助行为。别把推断当结论。
21. TProdProperty 的 1 未知：[1] 与 AirStrike 有值 16/16 一样，但也在 Capture/Attack/Defense 少数对象出现；不要当成 Deploy 专属或 bitmask；改 PP 未测。
22. 13 个对象完整属性签名 7 种（3+3+2+2+1+1+1；8 对完全重复）。签名相同（如 120322 与 120538、120446 与 120468、120475/121187/121190、121131/121144/121156）不代表同一作用域/同一效果：还取决于生成器、策略与池。

## 11. 证据（evidence）

- 数据 fingerprint：data/ndf/everything.ndfbin 1,578,004 B；SHA-256 6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 条唯一 EXPR 路径。全部本轮只读重算。
- 类身份：TMacroActionDescriptor_Deploy = classes[335]，13 对象（按实例数 125/375，与 TGfxDescriptorPath 并列；10 个宏类第 7：Capture 50 > Attack 43 > Defense 22 > AirStrike 19 > Wait 17 > Test 14 > Deploy 13 > Supply 10 > Reco 4 > Harass 1）；5 个声明属性 pid 1848 GenerationType、1849 ProdProperties、1850 PoolModelList、1851 NumberOfMacro、1916 PoolType；对象里没有第 6 个属性、没有字符串。
- 填充：GenerationType 13/13；ProdProperties 13/13；NumberOfMacro 13/13；PoolModelList 10/13；PoolType 3/13。与 data/reports/schema_reference.json:27854 的 objects=13 / used 计数一致。
- 值：GT 7×13、PP [1]×13、NM 1×13；PML List[2]×5 / List[1]×5 / 缺 3；PT 1×3 / 缺 10。
- 形态：PoolModelList 10、PoolType 3、裸对象 0；两者严格互斥；完整属性签名 7 种（3+3+2+2+1+1+1），8 对完全重复实例。
- 实例 id：120314, 120322, 120446, 120453, 120468, 120475, 120538, 121131, 121144, 121156, 121187, 121190, 121274；120314–121274 跨度 961，13 个孤立 id（13 段、每段 1 个，缺 948）；13/13 TOPO 顶层；13/13 有唯一 EXPR；0 个 debug 名/字符串。
- 13 个 EXPR 名：Deploie_vehicules_helicos、Deploiement、Deploie_vehicules_helicos_BvD、Deploiement_T_BvD、Deploie_vehicules_helicos_T_BvD、Deploie_vehicules_helicos_CN、Deploiement_Mixte、Deploiement_Tuto_2、Deploiement_Tuto_3、Deploiement_Tuto_4、Deploie_vehicules_helicos_2KW、Deploie_vehicules_helicos_2KW_terrestre、Deploiement_Marine。
- 出边：PoolModelList → 15 条 ObjectReference，全部 target class index 346（TPoolModel），9 个池、6 种 tuple、10 个对象有值；无悬空/无 class index 不符/无重复 id；15/15 与 TPoolModel 深档的 Deploy 入边一致；没有别的 ObjectReference。
- 入边：全库 ObjectReference 递归扫描后，指向 Deploy 的边恰 33 条，全部来自 TSequenceGeneratorDescriptor_Wargame.GeneratorList（33/33）；33 槽 = 33 个不同生成器 × 每生成器 1 项；10 个对象被引用；3 个 0 入边。
- 33/33 个含 Deploy 的生成器都是某策略的 FirstGenerator（41 个首槽（39 个不同 FirstGenerator）里 33 个含 Deploy）；角色 32 origin_only + 1 first_only（121071）；全部在策略图且按 FirstGenerator 可达；没有不在策略图/不可达的生成器。
- 策略覆盖：34/41 个策略的第一生成器含 Deploy（33 个不同首生成器：120290 同时是 119952/119953 的首生成器）；7 个不含：119945 AI Attack、119954/119955 AI Defense Progressive、120254（无名字）、121101 AI Defense、121130 AI Tuto 1、121185（无名字）。
- 槽位位置：0×18、1×3、3×7、5×4、6×1（平均 index 1.515）；生成器长度 3–10（7×13、6×7、5×5、8×3、3×2、10×1、9×1、4×1）；前项 None×18/Capture×10/Attack×4/Reco×1，后项 Capture×18/Supply×7/Defense×5/Attack×2/AirStrike×1。
- 共享（对象级）：120322 23 槽/23 生成器/23 策略；120314 2；120446/120453/120468/120475/121131/121144/121156 各 1；120538 1 槽/1 生成器但 2 策略。
- 池：9 个；Deployment 专用 4 个（120575/120576/120601/121275，仅 Deploy 引用）与共享 5 个（120565/120566 → Attack/Defense/Deploy 11 宏；120595/120596 → 5 宏；120612 → 4 宏）；15 refs、6 tuple；120575/120576 被 120322 与 120538，120601 被 120453，121275 被未用 121274。
- 4 个“Deploie_vehicules_helicos”在役对象与同生成器 Attack 的 tuple 一致：120314↔120313（[120565,120566]）、120446↔120445、120468↔120467（[120595,120596]）、120475↔120474（[120612]）—— 4/4。
- Deployment 专用池元素：120575 = SupplyDep 75×1 + 防空类 50×2（Σ175）；120576 = FlagShip 100×1（FixedNb）+ EscortBoat_CWIS/AA 75×1 + CostalSupport 50×1（Σ225）；120601 = SupplyDep 75×1 + Aamiss/Aavehicl/ADATSveh 50×2（Σ175）；121275 = 4 个海上槽（500×1、200×2、100×2、75×2；Σ1250）。9 个池共 45 元素：Required 0、FixedNb 20、有 TransportTypePriority 9；43 个不同 TypePriority。
- EXE 只读：类名 0x19f4b78（xref 0x1047053）；类描述符构造 0x1046ff0–0x104706a 以 0x48 字节、factory 0x10671d0 注册，存 [0x2058cf0]；工厂 vtable 0x19f4ad4；对象大小 0x48 与 Defense 同（Attack 0x4c、Capture 0x5c）→ 无额外字段。
- EXE 字段注册：基类 0x10742b0 注册 10 个字段（GenerationType +0x0c、ProdProperties +0x10、PoolModelList +0x20、PoolType +0x30、LaunchASAP_RatioMin +0x34、RatioMax +0x38、WithdrawalFactor +0x3c、NumberOfMacro +0x40、MaintainForever +0x44、MaintainDescriptor +0x45）；Deploy 的 5 个 NDF 属性全部是其中子集；[0x2058cf0] 不在 0x1074xxx 属性注册区出现，无子类字段注册。
- EXE 部署阶段：0x106c350 是 TMacroAction_Deploy vtable 0x19f4b30 的第 6 槽（0x19f4b48）；读 [0x2036850]→[+0x2c]→[+0x464]==1，否则 push 0x19f4b98 “Deploy en dehors de la phase de deploiement”并返回 false；=1 才继续。0x106de50（vtable slot 17）push “C'est la vie (du Deploy)!” 后返回 true。
- T-34 #19914 的 ObjectReference BFS 闭包 295 对象/107 类：Deploy=0、任何 TMacroActionDescriptor_*=0、TSequenceGeneratorDescriptor_Wargame=0；data/editor/project.json 0 命中。
- 跨类：10 个宏类 193 对象；GT7 共 42/193（Deploy 13 + Wait 15 + Capture 9 + Attack 3 + Defense 1 + AirStrike 1）；Deploy 是唯一 100% GT7 的类；PP[1] 全类 57/193（Deploy 13、AirStrike 16、Capture 25、Attack 2、Defense 1）；PoolType 值域跨类：Deploy 1、Attack/Defense 11–13、Capture 31–34、Supply 61、AirStrike 81–82。
- 全部 10 个宏类里只有 Deploy 与 Test 的槽位 100% 在 FirstGenerator（Test 14/14 都在 120500）；其他类：Reco 75%、Supply 37.9%、Capture 32.3%、Attack 22.5%、Defense 10.4%、AirStrike 2.0%、Wait 0%。
- 未用/遗留：121187、121190 名为 2KW 却用 [120612]，121274 用 [121275]；Deployment_2KW 池 121248（2 元素、175、wrapper 125990）无任何宏引用。
- 典型模板 119956 = [120312 Capture, 120313 Attack×4, 120314 Deploy, 120315 Supply]；其中 120313 与 120314 共享 [120565,120566]。

## 12. 来源（sources）

- docs/modules/DEEP_PLAN.md §2（L27–48 深度档案字段）与 §3（只读边界/1–2 类）
- data/reports/schema_reference.json:27854–27923（TMacroActionDescriptor_Deploy：objects 13、5 props；objects/used 与重算一致）
- data/ndf/everything.ndfbin（1,578,004 B；SHA-256 6b829a65…dc2c8；126,019 对象 / 375 类 / 1,996 属性 / 15,874 条 EXPR 路径；只读 core/ndf.py 全量解析）
- docs/UNIT_SCHEMA.md:387（TMacroActionDescriptor_Deploy 13 / 5：GenerationType, NumberOfMacro, ProdProperties, PoolModelList, PoolType）、:324（TSequenceGeneratorDescriptor_Wargame 152 / 3）、:335（TPoolModel 84 / 2）
- docs/NDF_DATA_GRAMMAR.md:59,79（ObjectReference 8 字节/弱类型）、:63–69（严格 schema、无继承、稀疏实例）
- docs/UNIT_AUTHORING_GUIDE.md:229（IAStratModule selector 行）；grep “Deploy” 0 命中
- docs/modules/05-identity-logic.md、docs/modules/00-overview.md：grep “Deploy” 0 命中（旧浅档只到 TIAStratModule）
- docs/modules/deep/TSequenceGeneratorDescriptor_Wargame.json & .md（152 生成器/1,054 项/163 个宏；Deploy 13 对象/10 被用/33 槽；GeneratorList 角色与 strategy_table）
- docs/modules/deep/TPoolModel.json & .md（84 池/335 元素/249 条宏 refs/52 tuple；Deploy 10 对象/15 refs/9 池/6 tuple；Deployment 池与 wrapper 清单）
- docs/modules/deep/TPoolElement.json & .md（6 字段、TypePriority 枚举表、Required/FixedNb/TransportTypePriority、Deploy 池元素）
- docs/modules/deep/TMacroActionDescriptor_Attack.json & .md（43 对象/10 属性/160 槽；共享池 120565/120566/120595/120596/120612 的同源数据）
- docs/modules/deep/TMacroActionDescriptor_Defense.json & .md（22 对象/9 属性/125 槽；共享池与 GT7 对照）
- docs/modules/deep/TMacroActionDescriptor_Capture.json & .md（GT7 的 Capture 开局对象）
- docs/modules/deep/TMacroActionDescriptor_AirStrike.json & .md（PP[1] 全类对照、PoolType 81–82）
- docs/modules/deep/TMacroActionDescriptor_Wait.json & .md（GT7 2/15 对照；*FixedSize*=GT1）
- docs/modules/deep/TIAStratModuleDescriptor.md §6（Deploy 13 对象/15 条 TPoolModel 引用；TypePriority ↔ TypeForPoolSelection 同表）
- archive/shelved/reverse_engineering/re_rtti.txt:11912–11918,12005–12006,12035–12036,12103–12105（TMacroActionGenerationType/TProdProperty/TPoolModel traits、Descriptor_Deploy、MacroAction_Deploy）
- archive/shelved/bigmek_data/schema/class_schema_all.json:6593–6628（13 对象/5 props 计数；无字段说明）；component_audit.json:2785–2805（documented_props 0、missing_props 5）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md:98、decks.md:11（只有 DeploymentDuration/WithdrawalDuration/MaxDeployableAmount 等无关字段）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md:78,123,311（IAStratModule=TIAStratModuleDescriptor；无宏字段）
- WarGame3.exe（安装版，30,103,040 B，SHA-256 FE70E785…ECDE；只读 pefile+capstone/re_xrefs.pkl）：类名/工厂/基类字段注册/部署阶段检查串；见 rtti_exe_evidence
- Steel Division: Normandy 44 Modding Manual · AI 节（Eugen，web_search 摘要；PDF 直取 404）— TSequenceGenerator/MacroAction/TPoolModel 角色
- Steam Community「200-Page Guide to Wargame: Red Dragon」— 对局开局存在 Deployment phase；Steel Division 2 Auto Deployment 公告 — AI 对手也自动摆放单位（同厂后续作，仅类比）
- web_search 2026-12-21：TMacroActionDescriptor_Deploy / TMacroAction_Deploy / TMacroActionGenerationType / PoolModel_Deployment / Deploiement_Tuto_2 / “Deploy en dehors de la phase de deploiement” / TProdProperty → 无 WGRD 字段级页面/枚举成员表

## 13. 实验规格（tests；全部 not_run，未启动游戏）

### `TDEP-T1-generationtype-7`

**what**：验证 GenerationType=7 在 Deploy 上的含义。以只服务一个策略的首生成器 121019（AI Defense；唯一 Deploy 120322）或 121039（Neutral AI）为最小上下文：A 原版 120322（GT7）；B 克隆 120322→GT1；C →GT8；D →GT4；E 删掉 GenerationType。固定地图/难度/种子，AI 对 AI ≥3 局，记录部署阶段 AI 是否摆单位、单位/数量/时点、是否重复部署、是否报错、第一波进攻是否延迟。判读：改成 1 后开局部署消失/改变时机→GT 控制该动作生成/执行方式；无变化→GT 只是提示或影响别的东西。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T2-deployment-phase-gate`

**what**：验证 EXE 部署阶段前置检查。“Deploy en dehors de la phase de deploiement” 的检查读 [0x2036850]→+0x2c→+0x464==1。A 原版（AI Attack 119926 的 119956）；B 克隆 121036 的 FirstGenerator 121019，在 GeneratorList 里再追加一项 120322（同生成器出现 2 次）；C 把 120322 克隆追加进非首生成器 120317 的 GeneratorList；D 把 121036（AI Defense）首生成器的 120322 删掉。固定地图/种子≥3 局，记录部署阶段/战斗阶段的 AI 初始摆兵、是否出现该调试串（若客户端日志可见）、是否卡住或报错、占领时序。判读：B/C 无部署/报错→只在部署阶段合法；D 仍照常部署→引擎另有默认部署。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T3-deploy-vs-attack-pool-equivalence`

**what**：验证“Deploie_vehicules_helicos 的池 tuple 与同生成器 Attack 相同”意味着什么。A 原版 119956（120312 Capture, 120313 Attack×4, 120314 Deploy, 120315 Supply；120313/120314 都是 [120565,120566]）；B 克隆 120314，把 PML 换成 Deployment 专用 [120575,120576]；C 克隆 120314，清空/改成 Attack 全池 [120586..120591]；D 把 120314 从 119956 删除。固定种子≥3 局，记录部署阶段摆出的单位类别/数量/位置，随后 Attack 是否受影响。判读：B 开局只剩补给/防空→Deploy 的池决定开局摆什么且是独立清单；C 开局出现坦克→同一兵种表用于不同动作；D 只少开局部署不影响 Attack→两宏独立。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T4-deployment-pool-content`

**what**：验证 Deployment 专用池（[120575,120576]）的哪些字段决定部署。克隆 120575 的 2 个 TPoolElement / 120576 的 3 个元素；在 121019/121039 这种单策略上下文用克隆 120322 指向克隆池：A 原版；B 只把 120717(SupplyDep,75×1) 的 Price 改 200；C 120718 的 TypePriority 只留 InfAA；D 120576 的 CostalSupport 槽 TypePriority 改无；E 改 Nb 1→2；F 删一个元素。固定地图/种子≥3 局，记录开局摆出的单位类型/数量/是否出现该类型/是否影响后续。判读：改动后开局摆兵相应变→池元素即开局单位配方；无变化→Deploy 不走 TPoolElement 或被别的硬编码覆盖。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T5-unused-objects-and-2kw`

**what**：验证 3 个 0 入边对象与未用 Deployment_2KW 池。A 121187（[120612]）、B 121190（[120612]）、C 121274（[121275]）分别替换 121019 首生成器里的 120322（或追加到 119956 的 Deploy 槽），记录是否加载、部署阶段摆什么、单位是否正常。D 把 121187/121190 的 PML 改到 121248（Deployment_2KW，2 元素）看是否才是它们本应的池。E 把 121248 给 120322。判读：C 若能在开局摆出海上单位→0 入边只是没接线；B/D 若有差别→2KW 原型未完成。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T6-numberofmacro`

**what**：验证 NumberOfMacro=1 对 Deploy 是否为数量。克隆 120322→NM2、NM3、NM0；在 121019 或 121039（单策略）下，固定地图/种子≥3 局。记录部署阶段摆出的单位总数/类型是否翻倍、是否重复摆同一池、是否消耗更多部署点、是否卡死。同时与 119956（120313×4 重复但 NM=1）对照，看 NM 与 GeneratorList 重复是否相乘。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T7-pooltype-tutorial`

**what**：验证 PoolType=1 是 Deploy 的教程预设池。A 原版 AI Tuto 2（121143，first 121139，Deploy 121131=PT1）；B 121131 PT1→0；C PT1→2（TPoolModel 的值）；D PT1→11（Attack 教程值）；E 删 PT 并加 PML [120575,120576]；F 把 121131 克隆（只留 PT1）放进普通首生成器 121019 的 Deploy 槽。固定地图/种子≥3 局，记录加载、开局摆出的单位、是否报错/回退。判读：B/C/D 加载失败或摆兵突变→PT 是受控预设；F 若正常摆出教程式的兵→PT=1 可在非教程用（但可能缺场景数据）。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T8-delete-deploy-from-first-generator`

**what**：验证删掉 Deploy 后的开局表现/是否必须。A 原版；B 121036（AI Defense，First 121019，Deploy 120322）删除 Deploy 项；C 121039（Neutral AI）删除；D AI Tuto 2 的 121139 删除 121131；E 对照 121019 只把 Deploy 项移到末尾。固定地图/种子≥3 局，记录初始摆兵有无/数量、首占时间、是否报错。判读：删后无任何初始单位→Deploy 必需；仍有部分/全部→引擎有默认部署或别的宏代偿。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T9-prodproperties`

**what**：验证 ProdProperties=[1] 的作用。克隆 120322（PP[1]）分别：B [2,4,6,8]（Attack 典型）；C [2,6]（Supply）；D [1,7]（Test）；E []；F 删 PP。固定 121019/121039 上下文 ≥3 局，记录部署阶段单位类别/数量是否改变、是否出现生产失败类日志、是否加载异常。判读：PP 是否兵种/生产过滤器；Deploy 是否和 AirStrike 一样只接受 [1]。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T10-schema-strictness-extra-fields`

**what**：验证 NDF 严格 schema + EXE 基类多字段。给 120322 克隆体（或 121131 克隆）写入 Deploy 未声明的字段：A LaunchASAP_RatioMin=0.5；B RatioMax=4.0；C WithdrawalFactor=0.2；D MaintainForever=True；E TargetSelection=2；F 同时写 PoolModelList 与 PoolType=1；G PoolType 写 2。观察加载器接受/忽略/拒绝、是否报错、是否有行为变化。判读：严格拒绝→证实 5 个声明是硬边界；能加载且生效→引擎按基类 10 槽读取。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T11-shared-isolation`

**what**：验证共享半径与隔离方法。A 直接给 120322 的 PML[0] 换成克隆池（应同时影响 23 个首生成器/23 个策略，含 121019、121039、120275 等）；B 克隆 120322 + 克隆 121019（AI Defense 121036 的 FirstGenerator）+ 只改 121036.FirstGenerator 指向克隆生成器，再改克隆宏的 PML；C 不改。固定地图/种子≥3 局，逐策略观察初始摆兵是否只按预期改变；同样测 120314 的两个槽（119926 的 119956；121070 的 121071）与 120538/120290（119952+119953）。

**result**：not_run（未启动游戏；仅实验规格）

### `TDEP-T12-starting-units-and-costs`

**what**：验证 Deploy 摆出的初始单位是什么资源换来的、是否消耗开局部署点/生产预算。在固定地图（记录开局部署点/指挥点数）下比较：A 原版；B 删 Deploy（121019）；C 把 120322 的 PML 换成 120575/120576 的克隆池—元素改动（见 TDEP-T4）；D 给 120322 加 Attaque 全池（若允许）。记录开局单位总价（按 ProductionPrice[0] 或单位面板价）、是否仍能购买同等数量、生产菜单是否变灰。判读：免费/预算/点数扣减；无变化→初始部署可能与玩家资源独立。

**result**：not_run（未启动游戏；仅实验规格）

## 14. 未知项（open_questions）

1. TMacroAction_Deploy 的运行时算法到底是什么？EXE 的 0x106c350 只在 [0x2036850]→+0x2c→+0x464==1（部署阶段）时继续、否则记 “Deploy en dehors de la phase de deploiement” 并返回失败；但“把 PoolModelList 变成开局摆出的哪些单位/多少/在哪/是否消耗部署点”没有代码级证据。
2. GenerationType=7 的官方成员名/语义：为什么 Deploy 13/13、Wait 15/17、Capture 9、Attack 3 教程、Defense_mode_eco、Strike_neutre 都是 7？7 是否=初始/开局/一次性生成，或与 Wait 的 *FixedSize*=GT1 对应的“非固定数量/随规模”？
3. TProdProperty 的六个值（1/2/4/6/7/8）各是什么：为什么 Deploy 全 [1]、AirStrike 有值全 [1]、Capture 是 [1,6]、Attack 主流 [2,4,6,8]、Test 是 [1,7]？[1] 是“基础生产属性”还是某种兵种标签？
4. PoolType=1 的预设池具体是哪份兵种表、由谁定义/解析？为何只在 3 个教程对象出现、而在普通对象全部缺省？换 0/2/11 会怎样（TDEP-T7）？
5. 7 个不含 Deploy 的 AI 策略（AI Attack 119945、AI Defense Progressive 119954/119955、120254 14×Test、AI Defense 121101、AI Tuto 1 121130、121185）是历史遗留缺数据，还是本来就靠引擎默认部署/脚本？
6. 3 个 0 入边 Deploy 对象（121187、121190、121274）和未用池 121248（Deployment_2KW）是原型/废弃还是未接线？为什么两个 2KW Deploy 用 [120612] 而不是 121248？
7. 4 个“Deploie_vehicules_helicos”在役对象与同生成器 Attack 共享同一 pool tuple：Deploy 是把 Attack 的那批兵在部署阶段先摆出来，还是只是同兵种表被另一个算法消费？名字里的 vehicules/helicos 与实际 PoolElement（含 MBT、防空、侦察等）如何对应？
8. 33 个槽全部在 FirstGenerator：把 Deploy 放进中盘生成器会怎样？它的部署阶段前置检查是否让它在中盘完全失效，还是可通过改 GenerationType（如 1/8）在其他阶段生效（TDEP-T1/T2）？
9. NumberOfMacro 在 Deploy 上的作用：全类 1。改成 2/3 会不会在部署阶段摆 2/3 份（TDEP-T6）？
10. Deploy 的 PoolModelList 消费是否与 Attack 一样经过 TPoolElement 的 Required/FixedNb/TransportTypePriority？9 池 45 元素里 Required 全 0、FixedNb 20，这些 flag 在开局部署中有没有意义？
11. Deploy 的 33 个槽是否按 GeneratorList 顺序执行、是否与同生成器的 Capture/Attack/Supply 并行/串行？数组位置 0/1/3/5/6 的变化是否会影响行为（TSequence 深档的 SGEN-T1 未跑）？
12. Deploy 与 TMacroAction_Deploy 的 vtable 其他成员（0x106c110、0x106c350、0x106e4a0、0x106de50 等）各自是什么生命周期回调？C'est la vie (du Deploy)! 是在什么条件下打印？
13. Deployment 池里的补给/防空/旗舰等初始单位与玩家“开局部署点”的关系：是免费送、消耗部署点、还是仅 AI 可见的脚本生成（TDEP-T12）？
14. 如果所有 5 个声明字段被省略（特别是无池、无 PoolType）——原版没有样本——会默认用哪些池/PT 值，还是加载失败？
15. 是否有其他对象/表（如 TIAStratModuleDescriptor、DeploiementGamePhaseDescriptor/DeploiementTimer 等 RTTI 类）与 Deploy 动作联动？本档只追到 NDF 的引用图，没有查运行时对象关系。
16. TIAStrat 的 GeneralStrategy / transition 是否有“部署阶段”条件（如 Phase 条件）使 Deploy 只在开局被调用？33/33 在 FirstGenerator 已吻合，但仍有 6 个 FirstGenerator（覆盖 7 个策略）没有 Deploy，又如何解释？

## 15. 复核步骤（reproduction）

- 1) core/ndf.py load data/ndf/everything.ndfbin（只读）；class index 335 过滤 13 个对象；n.properties 把 pid 1848/1849/1850/1851/1916 映射到名字；得到 field_distributions 与 property_signatures（7 组）。
- 2) 入边：遍历全部对象（含 TSequenceGeneratorDescriptor_Wargame 152 个）的 T_LIST/T_MAPLIST/T_MAP/T_OBJECTREF；对 target id ∈ 13 的引用收集 source class/property/position，得到 33 条 GeneratorList 边、33 个生成器；再与 TSequenceGeneratorDescriptor_Wargame.json 的 strategy_table / role / first_generator / reachable 连接。
- 3) 出边：遍历 13 个对象的 PoolModelList 项，读 ObjectReference 第一字段 target id、第二字段 class index（346）；统计 15 条 / 9 池 / 6 tuple。
- 4) EXPR：n.sections['EXPR'] 原始树，节点 u32 token、u32 oid、u32 count；子节点偏移 = 当前偏移 +12 + relative；字符串表 n.trans；oid != 0xffffffff 即导出；13 个 id 全有唯一 $/GFX/Everything/<name>。
- 5) 池/元素：docs/modules/deep/TPoolModel.json 的 pool_models + TPoolElement.json 的 instances/type_priority_enum_table；核对 9 池 45 元素、macro_refs（Deploy 15 条）、wrapper_refs、generator_reachable。
- 6) EXE：只读 pefile+capstone（archive/shelved/tools_legacy/re_pe.py）与 archive/shelved/reverse_engineering/re_xrefs.pkl；字符串 VA 由 pe.off_to_va 求得：TMacroActionDescriptor_Deploy 0x19f4b78→xref 0x1047053；部署阶段串 0x19f4b98→0x106c39d；反汇编 0x1046ff0、0x10671d0、0x106c350、0x106de50、0x10742b0。
- 7) 本档生成脚本：%TEMP%\wrd_deep\deploy_prep.py → deploy_instances.json / deploy_pools.json / deploy_tuples.json / deploy_strategy_rows.json → build_deploy_json.py / build_deploy_md.py。所有数字均可用上述步骤独立复算。

---
*dossier_author: deep-macro-deploy · updated 2026-12-21 · 本档全部实验仅规格（not_run），未启动游戏。*
