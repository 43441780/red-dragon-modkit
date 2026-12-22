# TParamShaderModifierAnimatedDescriptor · 参数着色器修正器动画描述符

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-shadermod` · 状态 **needs_test** · 置信度 **推测**
> （结构、计数、填充、值分布、引用为 `data/ndf/everything.ndfbin` 只读全量重算；类名/字段名由 `WarGame3.exe.orig` 字符串与 RTTI 复核；运行时动画语义未实测。）
>
> 机器可读版：[TParamShaderModifierAnimatedDescriptor.json](../../../data/modules/deep/TParamShaderModifierAnimatedDescriptor.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类 / 1,996 属性）+ `data/orig/WarGame3.exe.orig`（SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`）。本轮只读，未改 NDF，未启动游戏。

## 0. 一句话

**它是全局视觉状态机的“时间动画参数块”**：8 个声明字段描述一个 4 通道值的起止颜色（ColorStart/ColorEnd）、进入/退出时长（DureeIn/DureeOut）、缓动（Lissage）、循环次数（LoopCount）和保持时长（DureeStay1），**没有参数名字段、没有 ObjectReference 出边**。12 个实例的分布极不平均：11 个被全局单例 `TParamShaderModifier_Constante #18517` 的 11 个状态槽引用（UberstressOn…DeactivateAllMode），第 12 个 `#18570` 只被 `TModernWarfareCadavreModuleDescriptor #58911.BatimentShader` 引用（23 座 FOB 的残骸模板）。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TParamShaderModifierAnimatedDescriptor`，everything.ndfbin 里 **class_id 41** |
| 实例 | **12**：`#18518–#18528`（连续 11 个）+ `#18570`；无 `top=True` 实例 |
| 声明属性 | **8**（prop id 223–229、343），见 §3 |
| 出边 | **0** 个 ObjectReference；全部是 Int32 / Float32 / UInt32 / Bool / Color128 标量 |
| 入边 | **12** 条 → 12 个不同源对象、每实例入度恰 1；11 条来自 `TParamShaderModifier_Constante #18517`，1 条来自 `TModernWarfareCadavreModuleDescriptor #58911.BatimentShader` |
| 入口对象 | 全局单例 `TParamShaderModifier_Constante #18517`（top=True，0 条 ObjectReference 入边）；FOB 链 `#34315 → #47211 → #58911 → #18570` |
| 共享 | 没有任何一个描述符被两个 ObjectReference 指向；11 个槽各是一个独立对象（#18520 Forest 与 #18525 InBuilding 值全同但不是同一对象）。共享发生在父层：`#18517` 是全局单例；`#18570` 经 `#58911` 被 23 座 FOB 共用 |
| T-34 | **不在 T-34 对象链上**：T-34 Cadavre 模板 `#47335` 没有 `BatimentShader`，25 条 Modules 也没有本类；`#18517` 是全局常量（见 §2.3） |
| 旧“使用单位数 23” | 就是 23 座 FOB（只沿 `#18570` 可达）；11 个全局槽在对象图里到不了单位，不在计数内 |
| 状态 | `needs_test`：结构/计数确定，语义未实测 |

## 2. 它做什么（what_it_does）

- 它不是模块，也不进单位 `Modules`。对象图里只有两类父对象会指向它：
  1. **`TParamShaderModifier_Constante #18517`**（class_id 40，唯一实例，top=True，0 条 ObjectReference 入边）：12 个字段里有 11 个 ObjectReference，分别指向 11 个“状态 → 动画参数”的映射：`UberstressOn→#18518`、`UberstressOff→#18519`、`Forest→#18520`、`Stealth→#18521`、`ForceRevealed→#18522`、`NoMoreAmmoOn→#18523`、`NoMoreAmmoOff→#18524`、`InBuilding→#18525`、`NotRevealed→#18526`、`Cowering→#18527`、`DeactivateAllMode→#18528`。余下 1 个字段 `DeactivateAllMultiRenderTypeMaterialPack` 是 **TransTableReference TRAN[45] `MultiRenderTypeMaterialPack_Forest_Stealth`**，不是本类引用。
  2. **`TModernWarfareCadavreModuleDescriptor #58911.BatimentShader`**（仅 FOB 模板）：→ `#18570`。它经 `#34315 TModuleSelector → #47211 TModuleSelectorFilter → #58911` 被 23 个 `Building_FOB_*`（`#20835–#20857`）共用（`Modules[17]` 的 Cadavre 槽）。
- **没有“参数名”字段。** 这一类既没有 ParameterName 也没有 shader 名/路径；目标参数或状态由**所在槽位**决定——父字段名（`UberstressOn`、`Stealth`、…）或 `BatimentShader`。所以“参数名/起止值/周期”的说法里，只有起止值/周期是字段；参数名是父对象的槽名。
- **时间动画模型（推断，未实测）**：按字段名与数值，最合理的是“4 通道值从 ColorStart 随时间过渡到 ColorEnd，DureeIn 是进入段时间，DureeOut 是退出段，DureeStay1 是保持时间，Lissage 是否平滑，LoopCount 是循环次数，Priority 是多修正器优先级”。EXE 反射名表里还有 **NDF 没有声明的 `DureeStay2`**，提示引擎曾有两段 hold 的时间轴阶段。但各段顺序、缺省值、插值公式、哪个 shader uniform 被改，都没有数据/文档可直接证明。
- **与数值状态同名只是命名呼应**：EXE 里 `UberStressed` 是 `TAcknowUnitDescriptor` intel 状态；`OutOfAmmo` 也是 intel 状态；`TBase_Apparence_Constante #18515` 有 `Cowering_Show=True`、`Cowering_SeuilActivation=450.0` 和一堆 `MultiRenderTypeMaterialPack_*` 字段。它们说明这些状态名在游戏里真实存在，但没有 ObjectReference 连到本类。

### 2.1 全局单例 #18517 为什么没有入边

`#18517` **top=True、全库 0 条 ObjectReference 入边**，且 RTTI 有 `TSingleton<TParamShaderModifier_Constante>`（`re_rtti.txt:6762-6763`）。这跟已归档的 `TBase_Apparence_Constante #18515` / `TBaseUniteConstantes #18529` 是同一模式——“按类加载的全局常量单例，对象图里没有父”（见 [TViewVariantDescriptor.md](TViewVariantDescriptor.md) 的 §1、§7 与 pitfalls）。因此**不要把它当孤儿删掉，也不要在单位页找它的引用**。EXE 的 `TRAN[382]='ParamShaderModifier_Constante'` 只是同名 TRAN 项，扫描未发现 TransTableReference 指向它（是否参与按名查找未知）。

### 2.2 与外观常量的分工（推断）

`TBase_Apparence_Constante #18515` 持有 `MultiRenderTypeMaterialPack_Forest / ForestStealth / Stealth / ForceRevealed / InBuilding / … / OnWater` 等材质包字段、`Cowering_Show`、`Cowering_SeuilActivation`；本类则挂 11 个动画参数。最自然的理解是：**外观常量决定用哪个材质包/显示阈值，本类决定该状态变化时叠加上去的 4 通道参数如何随时间变化**。两者没有 ObjectReference 相连，配合方式未实测。

### 2.3 为什么 T-34 链上没有它

T-34 的 Cadavre 模板是车辆通用 `#47335`（`#20878 → #34429 → #47335`），**没有** `BatimentShader`；只有 FOB 模板 `#58911` 有。T-34 的 25 条 Modules 也不含本类。`#18517` 是全局单例，若引擎在渲染时读取它，T-34 等所有单位的对应状态可能会受这些槽影响（运行时假设，数据无引用）。

## 3. 八个声明属性

`everything.ndfbin` 的 PROP 表中 `class_id=41` 的 8 行：223 `Priority`、224 `ColorStart`、225 `ColorEnd`、226 `DureeIn`、227 `DureeOut`、228 `Lissage`、229 `LoopCount`、343 `DureeStay1`。全库 0 个越界属性（严格 schema；**没有继承**，不能写未声明的 DureeStay2）。

| # | 属性 | 类型 (码) | 填充 | 含义（确定/推断） | 典型值 / 分布 | 改法 / 坑 |
|---:|---|---|---:|---|---|---|
| 1 | `Priority` | Int32 (0x02) | 10/12 | 多个修正器同时生效时的仲裁优先级；**方向未证** | 1×2(#18521,#18522)、2×2(#18523,#18524)、3×2(#18518,#18519)、10×2(#18526,#18528)、−1(#18527 Cowering)、1000(#18570 BatimentShader)；缺 #18520/#18525 | Int32；只在多状态叠加时可能可见。可克隆 Cowering 改 −1→100 或 NotRevealed 10→0 试方向；不要改共享原件 |
| 2 | `ColorStart` | Color128 (0x0C) | 11/12 | 动画起点 4×float32（名 Color，但可为负/大于 1）；不是普通 0–1 RGBA | (0,0,0,1)×3(#18522,#18527,#18570)；(0,0,0,0.6)×2(#18520,#18525)；(−1,−1,−1,1)#18526；(0,0,0,0.1)#18521；(0.05,0.05,0.05,1)#18518；(0.2,0.2,0.2,1)#18523；(0.5,0.5,0.5,1)#18519；(1,1,1,1)#18524；缺 #18528。8 种值 | 写 4 个 float32；不 clamp、不归一；缺失≠(0,0,0,0)。先克隆；alpha 含义未知 |
| 3 | `ColorEnd` | Color128 (0x0C) | 10/12 | 动画终点 4×float32，与 ColorStart 配对 | (0,0,0,1)×3(#18519,#18523,#18524)；(0,0,0,0.6)×2(#18520,#18525)；(−0.05,−0.05,−0.05,1)#18518；(−1,−1,−1,1)#18526；(0.1,0.1,0.1,1)#18527；(1,1,1,0.6)#18521；(1,1,1,1)#18522；缺 #18528、#18570。8 种值 | 同 ColorStart；#18570 未写终点（隐式缺省未知）。可给克隆 #18570 补 ColorEnd 做对照 |
| 4 | `DureeIn` | Float32 (0x05) | **12/12** | 进入/第一段时长；按同引擎惯例为秒（未计时） | 0.5×7(#18520,#18521,#18522,#18523,#18525,#18526,#18528)；0.1×2(#18519,#18524)；0.2(#18518)；0.3(#18527)；6.0(#18570) | 唯一必填字段。Float32 按秒；0/负数未知。每次只改一个时长，同场对照 |
| 5 | `DureeOut` | Float32 (0x05) | 9/12 | 退出/第二段时长（“时长出”）；方向未证 | 0.5×7（同上）；0.2(#18518)；0.3(#18527)；缺 #18519/#18524（都是 LoopCount=1 的 Off 状态）、#18570 | Float32 秒；缺失可能是 0/等于 DureeIn/缺省，未知。单程 Off 状态不要盲加 |
| 6 | `Lissage` | Bool (0x00) | 10/12 | 法语 lissage＝平滑/缓动。10 个有值全 True；缺 #18526/#18528 | True×10；False×0 | Bool；做 True→False 对照（配合长 DureeIn）看是否线性；缺省未证 |
| 7 | `LoopCount` | UInt32 (0x03) | 2/12 | 循环/重复次数；只有两个 Off 状态写 1 | 1×2(#18519 UberstressOff,#18524 NoMoreAmmoOff)；其余 10 个缺；无 0/2+ 样本 | UInt32；缺省是否=无限循环未证（别把 0 当已知无限）。改后要触发对应状态 |
| 8 | `DureeStay1` | Float32 (0x05) | 1/12 | “停留时长 1”；唯一值 10000.0（#18570，≈2h46m＞FOB 残骸寿命 6 s）；接在 In 后还是 Out 后未知 | 10000.0×1(#18570)；其余 11 个缺 | Float32 秒；只用于 #18570。试 0.2/0 并配合 DureeIn/ColorEnd。**不要加 DureeStay2** |

> EXE 额外字段：`0x1631EBC` 类名后紧跟 `ColorStart 0x1631EE4`、`ColorEnd 0x1631EF0`、`DureeIn 0x1631EFC`、`DureeOut 0x1631F04`、`DureeStay1 0x1631F10`、**`DureeStay2 0x1631F1C`**、`LoopCount 0x1631F28`、`Lissage 0x1631F34`。NDF 的 1,996 个属性名中没有 DureeStay2，12 个实例也没有。`Priority` 是通用字符串，不在这段连续块中（可能在池中他处/另一层声明）；NDF 明确声明它并出现 10 次。不要把 EXE 字段表当作 NDF 可写 schema。

## 4. 12 个实例全表

“—”=该属性未写（不是 0/false）。数值为原始 Float32 解码；0.1 是 0.100000001…，0.05 是 0.0500000007…。

| 对象 id | 父槽（入边属性） | # | Priority | ColorStart (R,G,B,A) | ColorEnd (R,G,B,A) | DureeIn | DureeOut | Lissage | LoopCount | DureeStay1 |
|---:|---|---:|---:|---|---|---:|---:|---|---:|---:|
| 18518 | `#18517.UberstressOn` | 6 | 3 | (0.05, 0.05, 0.05, 1) | (−0.05, −0.05, −0.05, 1) | 0.2 | 0.2 | True | — | — |
| 18519 | `#18517.UberstressOff` | 6 | 3 | (0.5, 0.5, 0.5, 1) | (0, 0, 0, 1) | 0.1 | — | True | **1** | — |
| 18520 | `#18517.Forest` | 5 | — | (0, 0, 0, 0.6) | (0, 0, 0, 0.6) | 0.5 | 0.5 | True | — | — |
| 18521 | `#18517.Stealth` | 6 | 1 | (0, 0, 0, 0.1) | (1, 1, 1, 0.6) | 0.5 | 0.5 | True | — | — |
| 18522 | `#18517.ForceRevealed` | 6 | 1 | (0, 0, 0, 1) | (1, 1, 1, 1) | 0.5 | 0.5 | True | — | — |
| 18523 | `#18517.NoMoreAmmoOn` | 6 | 2 | (0.2, 0.2, 0.2, 1) | (0, 0, 0, 1) | 0.5 | 0.5 | True | — | — |
| 18524 | `#18517.NoMoreAmmoOff` | 6 | 2 | (1, 1, 1, 1) | (0, 0, 0, 1) | 0.1 | — | True | **1** | — |
| 18525 | `#18517.InBuilding` | 5 | — | (0, 0, 0, 0.6) | (0, 0, 0, 0.6) | 0.5 | 0.5 | True | — | — |
| 18526 | `#18517.NotRevealed` | 5 | 10 | (−1, −1, −1, 1) | (−1, −1, −1, 1) | 0.5 | 0.5 | — | — | — |
| 18527 | `#18517.Cowering` | 6 | **−1** | (0, 0, 0, 1) | (0.1, 0.1, 0.1, 1) | 0.3 | 0.3 | True | — | — |
| 18528 | `#18517.DeactivateAllMode` | 3 | 10 | — | — | 0.5 | 0.5 | — | — | — |
| 18570 | `#58911.BatimentShader` | 5 | **1000** | (0, 0, 0, 1) | — | **6.0** | — | True | — | **10000.0** |

“#”列是对象实际写入的属性数（3–6 个，非 8）。

**观察**

- 只有 `DureeIn` 12/12 必填。`ColorStart` 11/12（缺 #18528），`ColorEnd` 10/12（缺 #18528、#18570），`DureeOut` 9/12（缺 #18519、#18524、#18570），`Lissage` 10/12（全 True），`Priority` 10/12，`LoopCount` 2/12（都是 1），`DureeStay1` 1/12（#18570=10000）。
- `#18520 Forest` 与 `#18525 InBuilding` 五字段全同，但是两个不同的对象。
- `#18519/#18524` 是唯一写 `LoopCount=1` 的，同时也是两个没有 `DureeOut`、`DureeIn=0.1` 的“Off”状态；`UberstressOn/NoMoreAmmoOn` 则是 0.2/0.5、0.5/0.5 的双段。
- 特殊值组：`#18526 NotRevealed` 起止都是 (−1,−1,−1,1)，Priority=10、无 Lissage；`#18528 DeactivateAllMode` 不带任何颜色、Priority=10、只有 0.5/0.5；`#18527 Cowering` Priority=−1；`#18570` Priority=1000、DureeIn=6、DureeStay1=10000。

## 5. 引用图与共享

### 5.1 全库入边 12 条（每实例恰 1 条）

- `TParamShaderModifier_Constante #18517`（11 条）：`UberstressOn→#18518`、`UberstressOff→#18519`、`Forest→#18520`、`Stealth→#18521`、`ForceRevealed→#18522`、`NoMoreAmmoOn→#18523`、`NoMoreAmmoOff→#18524`、`InBuilding→#18525`、`NotRevealed→#18526`、`Cowering→#18527`、`DeactivateAllMode→#18528`。
- `TModernWarfareCadavreModuleDescriptor #58911.BatimentShader`（1 条）→ `#18570`。
- 全库递归 List/MapList/Map 的 key 与 value 扫描：没有其它 ObjectReference 命中；0 条出边（本类无子对象）。

### 5.2 #18570 的 FOB 链（全库仅这一条）

```text
Building_FOB_* #20835–#20857（23 个 TUniteDescriptor）
  Modules['Cadavre']（索引 17，val）
    → TModuleSelector #34315（Selection[0]）
      → TModuleSelectorFilter #47211（Descriptor）
        → TModernWarfareCadavreModuleDescriptor #58911
             ControllerName=CadavreController, KillAsBatiment=True,
             CadavreDuration=6.0, FadingDuration=6.0
          BatimentShader → TParamShaderModifierAnimatedDescriptor #18570
                             Priority=1000, ColorStart=(0,0,0,1),
                             DureeIn=6.0, DureeStay1=10000.0, Lissage=True
```

- `#47211`、`#58911`、`#18570` 入度各 1；`#34315` 被 23 个 FOB 引用（`#20835`…`#20857`，名字 `Building_FOB_ANZ`…`Building_FOB_YUG`）。
- 23 个 FOB 全部 `Modules[17]` 指向同一 selector；没有别的单位走这条链。
- `#58911` 没有 `ExplodeAtEnd/ModulesToSteal/Fx*`；FOB 比战斗单位多了 `BatimentShader`。该结论与 `TModernWarfareCadavreModuleDescriptor` 深度档案一致。

### 5.3 全局单例与“共享”的准确含义

- 11 个状态对象各有且只有 1 个 ObjectReference 父；彼此不是同一对象，**没有** 两个父共享一个本类描述符。
- 真正的“共享”在父层：`#18517` 是 top=True 的单例，被引擎按类加载。改 `#18517` 某个槽指向的描述符字段 → 全局该状态变化（所有可能触发该状态的单位）。
- `#18570` 只被 `#58911` 引用，但 `#58911` 被 23 个 FOB 共用 → 改 `#18570` 或 `#58911` 会影响全部 23 座 FOB 的残骸。
- 旧的“使用单位数 23”（`UNIT_PROPERTY_SCHEMA.md:244`、`all_units_property_stats.json:260`）就是 23 座 FOB 的数量：对象图可达的只有 `#18570` 这一条；11 个全局槽在对象图里到不了任何单位。

## 6. 怎么用 / 怎么改

1. **先确认改的是哪条链**。状态外观 → `TParamShaderModifier_Constante #18517.<槽>`；FOB 残骸 → `#58911.BatimentShader → #18570`。不要在 T-34 的 25 条 Modules 里找本类。
2. **FOB 残骸专用**：`#18570` 克隆 → 改字段 → 把 `#58911.BatimentShader` 指向克隆件。注意 `#58911` 被 23 个 FOB 共用；只改一座 FOB 需要自底向上克隆 `#58911` → 改 `#47211.Descriptor` → 克隆 `#47211` → 改 `#34315.Selection[0]` → 克隆 `#34315` → 改该 FOB 的 `Modules['Cadavre']` 引用（顺序不能反；中间的 Condition 对象不用动）。
3. **全局状态**：要只做实验，必须改测试副本；`#18517` 本身没有上层对象，编辑工程也不含它。可以克隆某槽描述的 descriptor，再把 `#18517` 对应字段改指克隆件；但这一样是全局改动（没有 per-unit 入口）。新建状态槽属于 `TParamShaderModifier_Constante` 类的范围（另一个类）。
4. **值怎么写**：`ColorStart`/`ColorEnd` 是 4 个 float32（Color128），按 (R,G,B,A) 顺序自然记；不要 clamp 到 0–1。`DureeIn`/`DureeOut`/`DureeStay1` 是 Float32，按秒理解（推断，未计时）；`Lissage` 是 Bool；`LoopCount` 是 UInt32；`Priority` 是 Int32。NDF 文本中类型码约定见 `docs/NDF_DATA_GRAMMAR.md`（Color128=0x0C、Float32=0x05、Bool=0x00、UInt32=0x03、Int32=0x02）。
5. **本工作区的限制**：`data/editor/project.json` 没有 `#18517/#18518–#18528/#18570/#58911`（搜索均为 0）；`core/deep_clone.py` 的 `CLONE_CLASSES`（12 个模块类）不含本类。所以 `unit_editor.py clone-module` 现在拿不到这些对象；要试验只能走 NDF 副本的标量补丁/克隆重建，并交给 lead 的统一测试通道。不要直接改原版 `everything.ndfbin`。
6. **没有写回能力**：按 `docs/UNIT_AUTHORING_GUIDE.md` §4.8，当前 `project.json` 只是草稿，不能导出回 NDF。本档案没有修改任何 NDF/工程文件。

## 7. 证据（可复核）

- `data/ndf/everything.ndfbin`：SHA-256 `6b829a65…c2c8`，`core/ndf.py` 重载 126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN。
- 本类 class_id=41，对象 `[18518,18519,18520,18521,18522,18523,18524,18525,18526,18527,18528,18570]`；prop id 与类型见 §3。全部对象 `top=False`；所有属性都在 8 个声明内（越界 0）。
- 填充/分布：`Priority` 10/12（1×2、2×2、3×2、10×2、−1×1、1000×1），`ColorStart` 11/12（8 种值），`ColorEnd` 10/12（8 种值），`DureeIn` 12/12（0.1×2、0.2×1、0.3×1、0.5×7、6.0×1），`DureeOut` 9/12（0.2×1、0.3×1、0.5×7），`Lissage` 10/12（全 True），`LoopCount` 2/12（全 1），`DureeStay1` 1/12（10000.0）。逐对象见 §4；完整 JSON 见机器版 `instances`/`distribution`。
- 入边：全库递归扫描（ObjectReference 在 List/MapList/Map 的 key 与 value 中都查）→ 12 条，源对象 12 个（`TParamShaderModifier_Constante` 11 + `TModernWarfareCadavreModuleDescriptor` 1），入度最大 1。0 条出边。
- `TParamShaderModifier_Constante #18517`：class_id=40、唯一实例、top=True、0 条 ObjectReference 入边；字段与指向如 §2。`DeactivateAllMultiRenderTypeMaterialPack` = TRAN[45] `MultiRenderTypeMaterialPack_Forest_Stealth`。RTTI `re_rtti.txt:6762-6763` 有类名与 `TSingleton<TParamShaderModifier_Constante>`；EXE 0x15A3D08 起字段名 `UberstressOn…DeactivateAllMode` 连续出现。
- `#18570` 链：`#18570 ← #58911 ← #47211 ← #34315 ← 23 FOB (Modules[17])`；`#58911` 字段 `ControllerName=CadavreController, KillAsBatiment=True, CadavreDuration=6.0, FadingDuration=6.0, BatimentShader=#18570`。23 个 FOB = `#20835–#20857` 连续 id，`Building_FOB_ANZ/CAN/CHINE/CZ/DK/FIN/FR/HOL/ISR/ITA/JAP/NK/NOR/OTAN/POL/RDA/RFA/ROK/SA/SWE/UK/Varsovie/YUG`。
- T-34：`Unit_T34_85M #19914 → Modules['Cadavre'] → #20878 → #34429 → #47335`（`BatimentShader` 不存在）；`#47335` 是车辆/舰模板，1,291 单位共用（见 Cadavre 深度档案）。全库 11 个全局槽不通过对象引用到达 T-34。
- EXE：`WarGame3.exe.orig` 0x1631EBC 起本类名与字段名（含 NDF 没有的 `DureeStay2 0x1631F1C`）；0x15A3A98 起 `TBase_Apparence_Constante` 字段区（含 `MultiRenderTypeMaterialPack_ForceRevealed` 0x15A3B7C、`..._InBuilding` 0x15A3C60、`DeactivateAllMultiRenderTypeMaterialPack` 0x15A3CB8、`Cowering_Show`、`Cowering_SeuilActivation` 等）；0x19937E0 `UberStressed` 在 intel 状态词表区；0x15B6555 `ReculeSeulementSiUberstress`。RTTI：`re_rtti.txt:6714-6717`、`6783`、`15564`（本类），`6760-6763`（两个常量类 + TSingleton）。
- 其他 NDF：从 `data/orig/NDF_Win_131544.orig` 用 `core/edat.py` 解出的 `pc\ndf\nonpatchable\system3d\shaders.ndfbin`（%TEMP% 只读；1,532 对象 / 153 类 / 323 属性 / 1,334 字符串 / 511 TRAN）里没有 `ParamShader`/`ShaderModifier`/`Uberstress`/`Stealth`/`NoMoreAmmo`/`Cowering`/`InBuilding` 字符串——该文件没有能直接连到本类的名字（负面证据，不证明无关）。
- `schema_reference.json` 的本类条目：objects=12、8 props、used/total 与上述一致；samples 是原始值预览（如 DureeIn 0.2/0.1/0.5）。
- 旧审计 `archive/shelved/bigmek_data/schema/component_audit.json:13118-13311` 同 12/8/无 documented；`UNIT_PROPERTY_SCHEMA.md:244` 的 `12 | 23 | 8 | share_optional` 与 `all_units_property_stats.json:260` 的 23 与本轮 23 FOB 互证。
- 工程：`data/editor/project.json` 搜索 `18517`, `18518`, `18570`, `58911`, `ParamShader` 全 0；`core/deep_clone.py:19-32` 的 12 个白名单类无本类。

## 8. 社区 / 文档检索（查过什么，没找到什么）

- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`：通读，无 `ParamShader` / `ShaderModifier` / `Uberstress` / `DureeStay1` 相关条目；只有材料、贴图 alpha、LOD、动画预览的泛述。
- `archive/research/rd_mod-src/development/docs/*.md`、`.../rd_mod-src` 全目录：grep `ParamShader`、`ShaderModifier`、`Uberstress`、`NoMoreAmmo`、`DeactivateAllMode` 全 0 命中。
- `docs/modules/03-visual.md`：grep `ShaderModifier` / `ParamShader` 0 命中（旧浅层外观文档没覆盖本类）；`docs/modules/00-overview.md` 有 T-34 的 Cadavre 行，但没有本类。
- `archive/shelved/reverse_engineering/re_rtti.txt`：有本类与常量的 RTTI 名称、`TSingleton`、refptr property traits；`re_hits.txt` 中没有本类关键字。
- `archive/shelved/bigmek_data` 的旧 schema 只重复 12/8 计数与中文标签（`ColorStart='起步'`、`LoopCount='数量'`），没有语义描述。
- web_search 关键词：`"TParamShaderModifierAnimatedDescriptor"`、`"ParamShaderModifier_Constante"`、`"UberstressOn" "UberstressOff"`、`"DureeStay1" "DureeIn"`、`"TParamShaderModifier"`、`Wargame Red Dragon NDF shader modifier`、`Wargame Red Dragon shader modifier animated priority lissage` —— **未找到针对本类/字段的社区说明**；仅命中无关结果与通用模组资料（如 [Steam「help for modding」帖](https://steamcommunity.com/app/251060/discussions/0/558752450924292432) 的 NDF 打开入门、[is-consulting/moddingSuite](https://github.com/is-consulting/moddingSuite) 通用 Wargame NDF 编辑器、`TK3600/Wargame-Red-Dragon-modding-wiki` 的 cheat sheet，它们都不提本类）。

## 9. 坑（pitfalls）

1. **不是单位模块**：T-34 25 条 Modules 与 Cadavre 链里都没有；找不到它时先看 `TParamShaderModifier_Constante #18517` 和 `#58911.BatimentShader`。
2. **没有参数名字段**：不要臆造 `ParameterName` 之类；参数/状态由父槽名决定。
3. **#18517 是全局单例**（top=True、0 入边、RTTI `TSingleton`）。别当孤儿，也别期望在对象图里找到父。TBase_Apparence_Constante #18515 同理。
4. **改状态槽 = 全局**：11 个槽各只被 #18517 的一个字段引用，但 #18517 是单例；任何一个 descriptor 的改动会影响全局该状态。
5. **#18570 经 #58911 被 23 座 FOB 共享**；只改单座 FOB 要克隆 `#58911 → #47211 → #34315 → 该 FOB 的 Modules['Cadavre']` 整条链。`#47211` 的 Condition 不用改。
6. **缺失字段默认值未知**：Priority 缺 2、ColorEnd 缺 2、DureeOut 缺 3、Lissage 缺 2、LoopCount 缺 10、DureeStay1 缺 11。不要把未写当 0/False/无限。
7. **Color 不是 0–1**：原版有 −1、−0.05、>1；不要 clamp/归一；alpha 是否透明度未证。
8. **严格 schema、无继承**：只能写 8 个声明属性；`DureeStay2` 只在 EXE 有名字，NDF 写它即越界。
9. **秒是推断**：`#18570.DureeIn=6.0` 与 FOB `CadavreDuration=FadingDuration=6.0` 同值只是旁证，未计时。
10. **LoopCount=1 的两个 Off 实例同时没 DureeOut**，但那只是样本，不要当通用模板。
11. **DureeStay2 的版本/运行时疑点**：EXE 名表有、NDF 无、实例无。不要从 EXE 字符串表推断可写属性。
12. **别与玩法/其它外观字段混淆**：`TParamShaderModifier_Constante.Stealth` 不是 `UnitStealthBonus` / `TGameplayTerrain.StealthBonus`；`Uberstress` 与 intel `UberStressed`、`NoMoreAmmo` 与 `OutOfAmmo` 只有命名呼应，无数据引用；`TBase_Apparence_Constante` 的 `MultiRenderTypeMaterialPack_*` 才是材质包字段。
13. **`DeactivateAllMultiRenderTypeMaterialPack` 是 TRAN[45]**（`MultiRenderTypeMaterialPack_Forest_Stealth`），不是本类引用；12 个里只有 11 个挂在 #18517 上。
14. **版本敏感**：对象 id / prop id / EXE 偏移对应 Build 131544 的这份文件；换版本要按类名/字段名重定位。
15. **编辑器不可直接触达**：project.json 没有这些对象、deep_clone 白名单没有本类；当前也不能把 project 导回 NDF。任何改动只能走测试副本/补丁通道。
16. **全部语义未实机**：tests 都是 not_run；“6 秒变黑”“循环闪烁”等都只是假设。

## 10. 待测实验（仅规格，全部 not_run）

> 由 lead 的统一测试通道执行；子 Agent 本轮未启动游戏。逐条 JSON 见 `tests`，这里给摘要。

| id | 测什么 | 做法（一次只动一个字段） | 观察 / 判读 |
|---|---|---|---|
| PSM-T1 | `#18570` 的 ColorStart / DureeIn 对 FOB 残骸是否可见 | 克隆 `#18570` → `#58911.BatimentShader` 指克隆件（影响 23 座 FOB）。A 只改 ColorStart→(1,0,0,1)；B 只改 DureeIn 6→0.5；C 补 ColorEnd=(1,1,1,1)。毁一座 FOB 看 6 秒残骸 | 变红→Color 是可见参数；提前变化→DureeIn 秒级；无变化→未用/通道不同 |
| PSM-T2 | 全局状态 `Forest` (#18520) 的起止值和时长 | 克隆 #18520 → #18517.Forest 指克隆件；A 起止改红/绿；B DureeIn/DureeOut 0.5→2.0；让车进出森林对照 | 有颜色/过渡变慢→色与时长有效；无变化→可能状态看材质包 #18515 而非本描述符 |
| PSM-T3 | `Lissage` 语义 | 克隆 #18520，只把 True→False（并把 DureeIn/DureeOut 改 2.0 便于看）；另一次删掉 Lissage | False 线性/瞬变 vs True 缓入缓出→缓动开关；删掉同哪个即默认 |
| PSM-T4 | `LoopCount` 语义 | 克隆 #18519 UberstressOff，LoopCount 1→2 / 1→0 / 删掉；触发 Off（或改 #18524 NoMoreAmmoOff 触发打空后补弹） | 播 N 次→次数；0/缺省无限→持续；无差→未按 Loop 模式驱动 |
| PSM-T5 | `DureeStay1` 与 #18570 的隐式 ColorEnd | 克隆 #18570：A 只改 DureeStay1 10000→0.2；B 同 A 并补 ColorEnd=(1,1,1,1)；毁 FOB 与原件对照 6 秒后变化 | A 在约 6.2 s 出现差异→hold 段；无差→该段对 6 s 寿命无影响 |
| PSM-T6 | `Priority` 方向与叠加 | 克隆 #18527 把 Priority −1→100（改 #18517.Cowering 指过去）；或克隆 #18526 把 10→0；制造两个同时状态 | 大者覆盖→大=优先；小者优先/无差→方向不同或无仲裁 |

## 11. 未知项（open_questions 摘要）

- **ColorStart/ColorEnd 的真实语义**：tint？加性偏移？RGB 倍率？通用 float4？负值（−1、−0.05）与 >1 说明不是普通 RGBA；四通道各是什么、alpha 是否透明度，均未知。
- **时间轴顺序与缺省**：是否 `ColorStart →(DureeIn)→ ColorEnd →(DureeStay1)→ ? →(DureeOut)→ ?`；DureeStay1 待在 In 后还是 Out 后；EXE 的 DureeStay2 是什么；未写字段的默认值（尤其 LoopCount 是否=无限、Lissage 是否=False、Priority 缺省）。
- **Priority 方向**：大=优先还是小=优先；同值裁决；为什么 1000/−1/10 这样编号。
- **状态触发与全局消费方式**：#18517 零入边如何被取到（类名/类id/TRAN[382]？）；是否所有单位都受 11 个槽影响；Uberstress/NoMoreAmmo 等状态的判定与时长；与 `TBase_Apparence_Constante` 的 `MultiRenderTypeMaterialPack_*`、`Cowering_Show`、`Cowering_SeuilActivation` 如何配合。
- **DeactivateAllMode 与 NotRevealed 的特殊值**：无颜色、−1、Priority=10 是“重置/关闭”标志还是普通值。
- **LoopCount=1 仅出现在 Off 状态**是约定还是偶然；On 状态不写 LoopCount 是否意味着循环。
- **单位**：Duree* 是否秒；DureeStay1=10000 是否等于“保持到结束”。
- **RTTI 继承**：EXE 字段块没有紧邻 Priority；未能从 RTTI 解析出基类（`re_rtti` 给的是 type-name 地址，未找到 COL 链），是否有 C++ 基类带 Priority 未定。
- **其它 NDF**：是否还有本类实例/引用（本轮只扫 everything.ndfbin 与 shaders.ndfbin；后者无相关名字）。
- **克隆单座 FOB 的 4 层链能否稳定回写**（本轮未跑，且当前工程不能导出 NDF）。

## 12. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）
- `data/reports/schema_reference.json` › `TParamShaderModifierAnimatedDescriptor`、`TParamShaderModifier_Constante`（objects=12 / 1；8 / 12 个 props）
- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65…c2c8`；本轮全库只读重算）
- `data/orig/WarGame3.exe.orig`（SHA-256 `fe70e785…ecde`；0x1631EBC 类名/字段名，0x15A3D08 常量字段区，0x15A3A98 外观常量字段区，0x19937E0 `UberStressed`；只读扫描）
- `archive/shelved/reverse_engineering/re_rtti.txt:6714-6717, 6760-6783, 15564`
- `data/orig/NDF_Win_131544.orig` 内 `pc\ndf\nonpatchable\system3d\shaders.ndfbin`（`core/edat.py` 解到 %TEMP% 后只读，1,532 对象 / 153 类 / 1,334 字符串；无关键字）
- `docs/UNIT_SCHEMA.md:388`（本类 12/8）、`:508-509`（两个常量类）
- `docs/NDF_DATA_GRAMMAR.md:46-69`（类型、严格 schema、无继承、ObjectReference 弱指针）
- `docs/UNIT_AUTHORING_GUIDE.md:12, 408-418, 533-547`
- `docs/modules/00-overview.md:21-49, 58-70`
- `docs/modules/03-visual.md`（grep 无本类）
- `docs/modules/deep/TModernWarfareCadavreModuleDescriptor.md:38, 54, 124, 190, 213` + 同名 `.json`
- `docs/modules/deep/TViewVariantDescriptor.md:121, 140, 148, 277, 291`（全局单例先例）
- `docs/modules/deep/TVisibilityModuleDescriptor.md:117, 135`（Stealth 不是 UnitStealthBonus）
- `archive/shelved/bigmek_data/schema/component_audit.json:13118-13311`；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:244`；`data/schema/unit_schema/all_units_property_stats.json:260`；`archive/shelved/projects/editor/zh_labels.json:963-969`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（通读，无相关条目）
- `archive/research/rd_mod-src/development/docs/*.md`（grep 无命中）
- `data/editor/project.json`（无这些对象）；`core/deep_clone.py:19-32`
- web_search（关键词见 §8）：未找到针对本类的社区说明；仅通用模组工具/入门资料：
  - https://steamcommunity.com/app/251060/discussions/0/558752450924292432
  - https://github.com/is-consulting/moddingSuite
