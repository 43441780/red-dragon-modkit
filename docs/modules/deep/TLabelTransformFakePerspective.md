# TLabelTransformFakePerspective · 标签变换·伪透视

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-fakeperspective` · 状态 **needs_test** · 置信度 **确定**（结构/计数/取值/引用/EXE 公式为只读复算+静态反汇编；**未启动游戏**，视觉与单位见 §8/§9）
> 机器可读版：[`data/modules/deep/TLabelTransformFakePerspective.json`](../../../data/modules/deep/TLabelTransformFakePerspective.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · lead 消息编号 `deep-375`（`team_task_get` 查无此条、任务板为空，按消息编号记录）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top） + `schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…ECDE`）只读。**未启动游戏、未改 NDF。**

## 0. 一句话

**TLabelTransformFakePerspective 是 3D 浮动标签变换管线里的『伪透视缩放』节点**：只声明 `ScalePerAltitudeConstReso`、`Camera`、`Scene2D`、`ConstnessFactor` 4 个字段；apply 用 Camera 的 FOV/位置和 Scene2D 的跨度算出两个缩放候选（屏幕恒定候选 A 与按相机高度候选 B），以 `ConstnessFactor` 混合成标量 s，再把标签矩阵第 0–2 行乘以 s（平移行不变）。**全库唯一实例 `#113491`，只在 DebugIA 的 `#113489.Transformations[1]`**，不共享、不是单位模块、T-34 不可达。

| 问题 | 结论 |
|---|---|
| 它是什么 | `TLabelTransformationComposition.Transformations` 里的一个 **TLabelTransformation 子类节点**，只做缩放，不是标签描述符/模块 |
| 实例 / 属性 | **1 个**：`#113491`（top=False）；**4 个声明属性**，`4/4` 全填（100%） |
| 值 | `ScalePerAltitudeConstReso=1.5`、`Camera=TRAN[3] DefaultWorld`、`Scene2D=TRAN[192] Fx_Deplacement_Boat_Front`、`ConstnessFactor=0.5` |
| 谁引用它 | **恰 1 条入边**：`#113489 TLabelTransformationComposition.Transformations[1]`（列表长度 5） |
| 它引用谁 | ObjectReference **0** 条；TransTableReference **2** 条（Camera/Scene2D）；前向闭包只有自身 |
| 上游链 | `TWorldConstantes #115029.GfxTextDebugIA` → `TGfxDescriptorDebugLabel #113495` → `TDebugLabelDescriptor #113496` → `LabelReferentiel #113489` → `Transformations[1] #113491` |
| 共享 | 本对象 **不共享**（入度 1）；同链的 `#113494 ScaleAsInterface` 才被 Debug/City/Mountain 三个 composition 共用 |
| 作用 | DebugIA 链的『第 2 步』：接在 `VerticalFollowView #113490` 之后，把标签矩阵前三行乘以 s；后面是 PostTranslate → PreTranslate → ScaleAsInterface |
| 最大坑 | ① 不是单位模块；② 严格 4 字段，不能加 Translation 等；③ 零值≠停用；④ ConstnessFactor 只在 A>B 时有效；⑤ Camera/Scene2D 是 TRAN 不是对象引用；⑥ 全部视觉未实测 |

## 1. 数据画像

- 类索引（0-based）**244**；恰好 **1 个实例** `#113491`，`top=False`。
- **4 个声明属性**（prop id 1446–1449）；每个实例 4/4 全填，**无 `_ShortDatabaseName`、无 `ClassNameForDebug`**，可读名只能靠 id 或上游链。
- ObjectReference 出边 **0**；TransTableReference **2**；无 List/Map 子对象。
- 入边 **1**（唯一）；反向闭包（含自身）**5 个对象 / 5 个类**；T-34 前向闭包 295 对象，**交集 0**。

| # | 属性 | prop id | 类型 | EXE 偏移 | 填充 | `#113491` 的值 |
|---:|---|---:|---|---|---:|---|
| 1 | `ScalePerAltitudeConstReso` | 1446 | Float32 | 0x10 | 1/1 | `1.5`（hex `0000c03f`） |
| 2 | `Camera` | 1447 | TransTableReference | 0x14 | 1/1 | `TRAN[3] DefaultWorld` |
| 3 | `Scene2D` | 1448 | TransTableReference | 0x18 | 1/1 | `TRAN[192] Fx_Deplacement_Boat_Front` |
| 4 | `ConstnessFactor` | 1449 | Float32 | 0x28 | 1/1 | `0.5`（hex `0000003f`） |

> 属性声明顺序是 `ScalePerAltitudeConstReso, Camera, Scene2D, ConstnessFactor`（prop id 顺序）；`schema_reference.json` 的展示是字母序（Camera, ConstnessFactor, ScalePerAltitudeConstReso, Scene2D），不要混。
> 数据与 `schema_reference.json` L22063 起（objects=1、4 props、fill=1.0）、`UNIT_SCHEMA.md` L554、`archive/shelved/bigmek_data/schema/class_schema_all.json` 的 1 对象/4 属性均一致。

## 2. 唯一实例与引用图

```text
TWorldConstantes #115029                 (top=True, 0 入边; 5 属性)
└─ GfxTextDebugIA → TGfxDescriptorDebugLabel #113495  (top=True)
   └─ DebugLabelDescriptor → TDebugLabelDescriptor #113496  (top=False)
      └─ LabelReferentiel → TLabelTransformationComposition #113489 "DebugLabelReferentiel" (top=True)
         ├─ Transformations[0] #113490 TLabelTransformVerticalFollowView   ZOrientation=-9, Camera=TRAN[3]
         ├─ Transformations[1] #113491 TLabelTransformFakePerspective      ← 本类（唯一实例）
         ├─ Transformations[2] #113492 TLabelTransformPostTranslate        Translation=(0,0,1000)
         ├─ Transformations[3] #113493 TLabelTransformPreTranslate         Translation=(0,-50,0)
         └─ Transformations[4] #113494 TLabelTransformScaleAsInterface      无字段（3 个 composition 共享）
```

- 全库 `126,019` 对象、`385,812` 条 ObjectReference（含 List/MapList/Map 的 key/value）递归扫描：**`#113491` 入边恰 1 条**，来自 `#113489.Transformations[1]`，无其他引用。`#113491` 自身**不共享**。
- `#113489` 的入边只有 `#113496.LabelReferentiel`；`#113496` 的入边只有 `#113495.DebugLabelDescriptor`；`#113495` 的入边只有 `#115029.GfxTextDebugIA`。反向闭包 5 对象 / 5 类：`#113491, #113489, #113496, #113495, #115029`（top 的是 `#113489/#113495/#115029`，`#113496/#113491` 非 top）。
- 5 个 composition 的 Transformations 共 16 项、11 个不同目标、9 个类；**只有 `#113489` 含本类**（索引 1）。其余 4 个 composition（RuseChrono、Reinforcement、City、Mountain）都不含 `TLabelTransformFakePerspective`。
- 全库同名字段：`ScalePerAltitudeConstReso` 5 次（本类 1 + `TModernWarfareLabelTransformation` 4）、`ConstnessFactor` 5 次（同）、`Scene2D` 6 次（本类 1 + `TLabelTransformPixelConstant` 1 + MW 4）；`Camera` 114 次、`TRAN[3]` 114 次、`TRAN[192]` 7 次（4 MW + 本类 + PixelConstant + `TGFxInstanceDirectRenderHandler.Scene`）。
- **T-34 不可达**：`Unit_T34_85M #19914` 前向闭包 295 对象 ∩ 本类 = 0；`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类。只能从全局 3D 调试标签链进入，不能挂到单位 Modules。

## 3. 声明属性逐项

> 运行时偏移以 `WarGame3.exe.orig` 只读静态为准（`descriptor` 指针为基）。**未实机**。

### 3.1 `ScalePerAltitudeConstReso`（Float32，prop 1446，EXE +0x10，1/1 = 1.5）

- **含义**：『按相机高度缩放』候选 B 的乘性常量。apply 先缓存 `+0x1c = 本值 / span`；运行时 **B = 本值 × Camera[+0x190] / span**（span = `Scene2D[+0x12c] − Scene2D[+0x124]`）。它不参与候选 A。`Camera[+0x190]` 是 Camera 位置三元组的第 3 个 float（结合字段名推定为高度）。
- **典型值**：`1.5`（唯一实例唯一值；4 个 `TModernWarfareLabelTransformation` 也全是 1.5）。**乘性常量，不是 150%、不是角度**。
- **怎么改**：只改这一个 Float32；建议 1.5→1.0 / 3.0 做单变量实验，固定镜头高度/距离/UI 缩放。只影响 DebugIA 这条链（无共享）。**不要设 0/负值来停用**——s 仍会等于 `(1−ConstnessFactor)·A`（默认 0.5 时为 `0.5·A`），不是无变换；要停用应从 Transformations 删除该元素（T-FP-05）。极端值的数值稳定性（0/负/除零/NaN）未测。

### 3.2 `Camera`（TransTableReference，prop 1447，EXE +0x14，1/1 = TRAN[3] DefaultWorld）

- **含义**：相机上下文 TRAN 下标。apply 解析出对象指针后读取：
  - `+0x2e4` → `0.5 * x` → `tan`；几乎肯定是**半视场角的 tan**（标准投影缩放 `2·tan(FOV/2)`）；
  - `+0x188/+0x18c/+0x190` → 相机位置；
  - `+0x194/+0x198/+0x19c` → 方向向量（与 `state.translation − Camera.position` 点积得视线深度）；
  - `+0x2dc` → depth 的下界（`max(+0x2dc, depth)`），可能是近裁距/最小深度。
- **典型值**：`TRAN[3] DefaultWorld`（唯一）。全库 TRAN[3] 114 次；同族 FaceCam/PixelConstant/VerticalFollowView/VerticalQuantizedOrientation 与 4 个 ModernWarfare 也都用它。
- **怎么改**：只能写 TRAN 下标（如 `tran: 3`），**不是 ObjectReference/@id**。换 token 未实测，可能取到布局不符对象 → 崩溃/不可见/除零；不要用换 Camera 当缩放调法，调大小去改两个 float。

### 3.3 `Scene2D`（TransTableReference，prop 1448，EXE +0x18，1/1 = TRAN[192] Fx_Deplacement_Boat_Front）

- **含义**：apply 把它解析成指针，读 **`+0x12c` 与 `+0x124`** 两个 float，**span = `[+0x12c] − [+0x124]`**；两个缩放候选都除以 span（缓存 `+0x1c = S/span`、`+0x24 = 2·tan(0.5·FOV)/span`）。token 名像船特效，但代码只把它当这两个 float 的来源；**跨度是什么范围/是否 2D 纵横比**未定位。
- **典型值**：`TRAN[192] Fx_Deplacement_Boat_Front`（唯一）。全库 TRAN[192] 7 次：本类 1、PixelConstant 1、ModernWarfare 4、`TGFxInstanceDirectRenderHandler.Scene` 1（**5 个类中 6 个 label transform 都把它当 Scene2D**）。
- **怎么改**：只能写 TRAN 下标，不是 ObjectReference/@id。**不要按 token 名字『修正』**。span 直接做除数，换到 `[+0x12c]==[+0x124]` 的对象会除零；换 token 未测（T-FP-07 是带风险的规格）。

### 3.4 `ConstnessFactor`（Float32，prop 1449，EXE +0x28，1/1 = 0.5）

- **含义**：两个缩放候选的混合权重。apply 计算 **`s = min(A,B) + (A − min(A,B)) · 本值`**：
  - 本值 **1** → s = A（纯屏幕恒定候选 / 像素恒定候选）；
  - 本值 **0** → s = min(A,B)；
  - 默认 **0.5** → min 与 A 的半程混合（**仅当 A>B 时**才与 A 不同）。
  - **不对称**：若 A≤B，则 min=A，s=A，与因子无关。它既不是角度也不是百分比。
- **典型值**：`0.5`（唯一实例；4 个 ModernWarfare 也全是 0.5）。
- **怎么改**：单变量扫 `0.0 / 0.5 / 1.0`，并同时改变相机高度/距离（确保出现 A>B 的状态）。若实测没反应，先确认是否落在 A>B 区（见 §7 第 7 条）。越界值（>1/<0）未测。

## 4. apply 的静态公式（0xe665c0）

`TLabelTransformFakePerspective::apply`（vtable `0x19ddba8` 索引 10；`ret 4`）用传入的同一个 4×4 矩阵 `state`（行 0–2 在 `state+0x00/+0x10/+0x20`，平移行在 `state+0x30`）：

```text
span = Scene2D[+0x12c] - Scene2D[+0x124]

if global[0x1fddd68] != this[+0x20]:          # 缓存判定（每帧/每 update？未证）
    this[+0x20] = global[0x1fddd68]
    cacheA = 2 * tan(0.5 * Camera[+0x2e4]) / span   # -> this[+0x24]
    cacheB = ScalePerAltitudeConstReso / span      # -> this[+0x1c]
else:
    cacheA = this[+0x24]; cacheB = this[+0x1c]

d = dot(state[+0x30].xyz - Camera[+0x188..+0x190],
        Camera[+0x194..+0x19c])
d = max(Camera[+0x2dc], d)

A = cacheA * d                                  # 屏幕恒定 = 像素恒定候选
B = cacheB * Camera[+0x190]                     # 按相机高度候选（Camera.z）

s = min(A, B) + (A - min(A, B)) * ConstnessFactor

state.row0 *= s
state.row1 *= s
state.row2 *= s
state.row3 *= 1.0                               # 平移行不动（[0x19407b8]=1.0）
```

- **不做的事**：不重建朝向（前一项 `VerticalFollowView #113490` 做），不平移（`PostTranslate #113492` 做 z+1000；`PreTranslate #113493` 做局部 `(0,−50,0)`）；也不做后续 `ScaleAsInterface #113494` 的界面缩放。
- **A 与 PixelConstant 完全相同**：`TLabelTransformPixelConstant::apply 0xe66800–0xe6694a` 只算 `2·tan(0.5·Camera[+0x2e4])·max(Camera[+0x2dc], d)/span` 并把 4 行按 `[s,s,s,1.0]` 缩放。因此 **ConstnessFactor=1 且 A≥B 时，本类退化为 PixelConstant**。
- **TModernWarfareLabelTransformation 的缩放块同式**（4 个实例的公共值也是 1.5/0.5/TRAN3/TRAN192），但它是单体：额外做 Camera 朝向重建、Pre/Post 平移、隐藏 `RefResolution (+0x44)` 分辨率补偿，且有 `_ShortDatabaseName`。
- **EXE 常量/调用**：`[0x194a07c]=0.5f`（乘 Camera[+0x2e4] 后 tan）；`0x5a1000 = fld [ecx+0x2e4]; ret`；`0x1816270 = jmp [0x1921a0c]`，IAT 属于 `api-ms-win-crt-math-l1-1-0!_libm_sse2_tan_precise`；`[0x19407b8]=1.0f`（第 3 行缩放）。
- **隐藏字段**：本类对象大小 `0x2c`，ctor `0xe63b10` 清 `+0xc..+0x28`（`+0xc` 是基类槽、本类未在字段注册里登记）；`+0x1c/+0x20/+0x24` 是缓存，不是 NDF 字段；**没有** MW 的 `+0x44 RefResolution`。字段注册 `0xe65760` 只登记 4 个字段。
- **RTTI/类注册**：`re_rtti.txt` L10249 `.?AVTLabelTransformFakePerspective@Eugen@@`；类注册块 `0xe613e2–0xe6142f`（name `0x19ddf88`、size `0x2c`、ctor `0xe63b10`、父 `[0x2053e6c]`=TLabelTransformation）→ 类描述符 `[0x2053e94]`；vtable `0x19ddba8`（11 项，索引 10=`0xe665c0`）。

## 5. 同族对照（谁用了同一套数学）

| 类 | 实例 | 过程 | 关键动作 |
|---|---:|---|---|
| **TLabelTransformFakePerspective**（本类） | 1（`#113491`） | DebugIA `#113489[1]` | 候选 A（像素恒定）与 B（按 Camera.z 高度）→ `min+(A−min)·ConstnessFactor` → 缩放 0–2 行 |
| `TLabelTransformPixelConstant` | 1（`#113592`） | City `#113590[1]`、Mountain `#113602[1]` | 只算 A → 缩放 0–2 行；无 B、无 factor |
| `TModernWarfareLabelTransformation` | 4（`#113478/#113484/#113498/#113607`） | 直接由 3 个 TDebugLabelDescriptor + 5 个 TFeedbackLabelDescriptor 的 `LabelReferentiel` 指向 | 同一套 A/B/混合 + Camera 朝向重建 + Pre/Post 平移 + 隐藏 RefResolution |
| `TLabelTransformVerticalFollowView` | 1（`#113490`） | DebugIA `#113489[0]` | 前一项：重写朝向（ZOrientation=-9）；保留平移行 |
| `TLabelTransformPostTranslate` | 3 | `#113489[2]`、`#113590[2]`、`#113602[2]` | 后平移：直接加平移行；DebugIA 是 `(0,0,1000)` |
| `TLabelTransformPreTranslate` | 1（`#113493`） | DebugIA `#113489[3]` | 局部前平移 `(0,−50,0)`：用当前行 0–2；**会被本类的 s 缩放** |
| `TLabelTransformScaleAsInterface` | 1（`#113494`） | `#113489[4]`，且共享于 City/Mountain [3] | 最后把 4 行都乘界面缩放系数（读全局 `[0x204b150]+0x118`） |

- 本类的 `#113491` 与 4 个 MW、PixelConstant **没有 ObjectReference 互指**；它们只是共享字段名/数学。
- 反馈 5 条全用 MW `#113607`；其余 3 个 debug（#113480/#113486/#113500）用 MW。**改本类只会动 DebugIA**。
- Debug 链顺序：`VerticalFollowView → FakePerspective → PostTranslate → PreTranslate → ScaleAsInterface`；`TLabelTransformationComposition::apply 0xe67080` 按列表顺序逐项 `call [elem_vtable+0x28]`，**顺序敏感、不要排序**。

## 6. 怎么用、怎么改

1. **入口不是 `/unit`**：`Unit_T34_85M #19914` 前向闭包 295 对象 ∩ 本类 = 0，也没有控制器/Modules。按对象 id 或链进入：`TWorldConstantes #115029.GfxTextDebugIA` → `TGfxDescriptorDebugLabel #113495` → `TDebugLabelDescriptor #113496` → `LabelReferentiel #113489` → `Transformations[1] #113491`。
2. **调缩放**：只改 `ScalePerAltitudeConstReso`（1.5）或 `ConstnessFactor`（0.5），**一次一个**；`Camera`/`Scene2D` 保持 `TRAN[3]`/`TRAN[192]`。先 S 1.5→1.0/3.0 看幅度，再 f 0.5→1.0/0.0 看混合（同时改变相机高度/距离以跨过 A=B）。
3. **隔离/对照**：备份 `everything.ndfbin`；clone `#113489`→`g_dbg`、clone `#113491`→`g_fp`（保持 4 字段/类型）；把 `g_dbg.Transformations[1]` 换成 `g_fp`，`#113496.LabelReferentiel` 重指 `g_dbg`。`#113491` 入度 1、`#113489` 也只有 `#113496` 一个消费者，所以原地改理论上只影响 DebugIA；但如果要同屏 A/B，就靠 clone 后分别重指（DebugIA 只有一个 descriptor，通常需分次启动截图）。`core/deep_clone.py` 的 `CLONE_CLASSES` 不覆盖本类，克隆要手动复制。
4. **停用**：从 `Transformations` 列表移除 `#113491`（或克隆列表后移除），不要用 `S=0`/`f=0` 代替（见 §7 第 4 条）。移除后 `PreTranslate (0,−50,0)` 不再被 s 缩放，视觉变化可能不止『标签大小』；保底可先只克隆并保留原链。
5. **不要做**：往本对象加 `Translation`/`PreTranslate`/`PostTranslate`/`_ShortDatabaseName`/`RefResolution`；重排 Transformations；把 `Camera`/`Scene2D` 写成 `@id`；按 `Scene2D` 的船特效名字改成其它 token；改单位 `Modules`。
6. **回归**：其余 3 个调试标签、城市/山、反馈浮字都应不变（它们分别走 MW / PixelConstant）。若变化，说明牵动了共享对象（例如 `#113494`）或改了别处。
7. **改后验证**：固定分辨率、UI 缩放、画质与镜头高度/距离；查看 DebugIA 标签（可能需开启 debug IA 标签，触发条件见 TDebugLabelDescriptor 档，未实机）。

## 7. 坑

1. **不是单位模块**：T-34 闭包交集 0，无 Modules；`core/deep_clone.py` 不含本类。只能从全局标签链按 id 进入。
2. **严格 4 字段**（prop 1446–1449）：不要加 Translation/PreTranslate/PostTranslate/`_ShortDatabaseName`/`RefResolution` 等别的类字段。native 基类 EXE 有 `+0xc` short-name 槽（ctor 清零），但 NDF 本类不声明 `_ShortDatabaseName`，数据里也没有名字。
3. **不是共享对象**：入边只有 `#113489.Transformations[1]`；`#113489` 也只有 `#113496` 一个消费者。共享的是同链的 `#113494`，不要混淆。
4. **零值≠停用**：`S=0 ⇒ B=0 ⇒ min=0 ⇒ s=(1−f)·A`；`f=0.5` 时仍是 `0.5·A`。`f=0,S 不变 ⇒ s=min(A,B)` 也不是 1。要停用请删除列表项（T-FP-05）。
5. **只缩放 0–2 行**：平移行按 1.0 保持；不做朝向/平移。后续 `PostTranslate` 加 z=1000、`PreTranslate` 加局部 `(0,−50,0)`、`ScaleAsInterface` 把 4 行再乘界面系数。
6. **顺序敏感**：本类在 [1]，在 PreTranslate 之前，所以 Pre 的局部偏移会被 s 缩放；不要重排或按字母排序 Transformations。
7. **ConstnessFactor 只在不对称的一侧有效**：`s=min+(A−min)·f`；若 A≤B，min=A，`s=A`，f 完全无效。改 f 没反应时先检查是否 A>B，而不是判定字段无效。
8. **数值语义**：`ScalePerAltitudeConstReso=1.5` 是乘性常量（不是 150%/角度）；`ConstnessFactor=0.5` 是无量纲权重（不是 50% 缩放）。不要和 MW 对象的同名字段混算；它们是另一条单体路线。
9. **TRAN 不是对象引用**：`Camera=TRAN[3]`、`Scene2D=TRAN[192]`；`Scene2D` 的 token 名 `Fx_Deplacement_Boat_Front` 被 6 个 label-transform 当 Scene2D 用（本类、PixelConstant、MW×4），别按名字「修正」。换 token 未测，可能崩溃/不可见/除零。
10. **Camera 字段偏移是静态推定**：`+0x2e4`（FOV 类）、`+0x2dc`（depth 下界）、`+0x188..+0x190`（位置，z 用于高度）、`+0x194..+0x19c`（前向）、Scene2D `+0x124/+0x12c`（跨度）；不是符号信息，若要换 token 需先验证布局。
11. **缓存字段不要写进 NDF**：`+0x1c/+0x20/+0x24` 是运行时缓存；全局 `[0x1fddd68]` 身份/刷新频率未证。
12. **本类没有 MW 的隐藏 `RefResolution`**：size 0x2c，ctor 清 +0xc..+0x28（+0xc 为基类槽）；不要套用 MW 的分辨率补偿/0.5 基准解释。
13. **城市/山/反馈不走本类**：城市 #113590、山 #113602 用 PixelConstant；反馈全用 MW #113607。改 #113491 不应影响它们；它们的外观也不能作为本类的效果样本。
14. **top 标记不是删除依据**：本类 top=False；#113489、#113495、#115029 top=True（#115029 0 入边）。不要因为 0 入边或非 top 认为无消费者。
15. **所有 tests 未跑**：公式与引用是静态确定，但视觉强度、单位、镜头响应、与 UI 缩放/Pre 的可见交互都未实机。

## 8. 实验规格（全部 `not_run`，由 lead 统一测试通道执行）

| id | 想验证 / 做法（摘要） | 判读 |
|---|---|---|
| **T-FP-01** | **ScalePerAltitudeConstReso 的幅度**。备份；clone #113489→g_dbg、#113491→g_fp；S 1.5→3.0（f 留 0.5），g_dbg.Transformations[1]=g_fp，#113496.LabelReferentiel→g_dbg；在同一 DebugIA 标签上跨相机高度/距离梯度逐档截图，恢复后取基线。 | 高高度/远距档相对基线变大 → B 的高度权重生效；无差别 → 标签不可见、A≤B 支配或后续 ScaleAsInterface 掩盖。 |
| **T-FP-02** | **ConstnessFactor 混合与不对称**。S 固定 1.5；f 依次 1.0/0.0/0.5；在低/中/高至少 3 个相机高度（让 A 与 B 相对大小改变）逐档截图。 | f=1 最接近屏幕恒定、f=0 在高 Camera.z 下走 B → 公式成立；某高度段 f=0 与 f=1 无差别 → A≤B；全段无差别 → 未生效/不可见/被覆盖。 |
| **T-FP-03** | **只缩放 0–2 行、不改朝向/平移**。A 组 S 1.5→20.0（极端）；B 组删掉该列表项（剩 4 项）。固定镜头/高度/分辨率，看屏幕位置/朝向是否随 A 变。 | A 只改变大小、不改变朝向/平移 → 读法成立；A 改变位置 → 第 3 行被缩放或读法有误；B 标签消失/报错 → 不能直接删。 |
| **T-FP-04** | **共享/隔离与跨标签回归**。① 原地改 #113491.S 1.5→3.0；② 恢复后 clone+重指 #113496；③ 尝试把另一条 debug（#113480）指向 g_dbg。看 4 个 debug、城市/山/反馈标签。 | 只有 DebugIA 变 → 唯一入边/单链成立；若其它也变 → 隐藏共享/全局缓存；#113480→g_dbg 异常 → 弱类型限制。 |
| **T-FP-05** | **零值≠停用；移除项与 Pre 交互**。三组：原样 / S=0,f=0.5 / 删除本项；比 DebugIA 尺寸及 Pre(−50) 位移。 | S=0 的尺寸明显小于原样（预测 `0.5·A` 缩放）而非等同删除 → 零值不是停用；删除后尺寸与 Pre 位移变化 → 本步在 Pre 之前缩放；删除异常 → 列表不能删。 |
| **T-FP-06** | **与 ScaleAsInterface 的叠加/分辨率依赖**。固定 S=1.5,f=0.5；原链 vs 删本链，在两种分辨率/UI 缩放下截 DebugIA 标签比较差值比例。 | 两链差值比例不随分辨率变 → 与 #113494 相乘、无 RefResolution 补偿；若变 → 隐藏分辨率因素/缓存刷新问题。 |
| **T-FP-07** | **（低优先/有风险）Camera/Scene2D token 绑定**。备份；clone 后用 A：Scene2D 192→3；B：Camera 3→192；带日志启动，看是否正常及尺寸是否变。 | 正常且数值随对象变 → token 可换；崩溃/不可见 → 预期对象类型不可互换；未备份不要做。 |

## 9. 未知项（open questions）

1. **视觉未实测**：s 实际怎样影响 DebugIA 标签的屏幕大小？随相机高度/距离/`ConstnessFactor` 的真实曲线是什么？『伪透视』看起来是什么样？所有 tests 未跑。
2. **Camera 偏移语义**：`+0x2e4` 是否就是垂直 FOV（弧度）？`+0x2dc` 是近裁距还是其它下界？`+0x188..+0x190` / `+0x194..+0x19c` 是否位置/前向（前向量是否单位长）？仅从 apply 读取推定。
3. **Scene2D 语义**：`+0x12c`/`+0x124` 的差值是什么跨度？为何 token 是 `Fx_Deplacement_Boat_Front`、与 `TGFxInstanceDirectRenderHandler.Scene` 同值、并被 6 个 label transform 当 Scene2D 用？
4. **为什么五个对象的值全同**（1.5/0.5/TRAN3/TRAN192）？为什么 DebugIA 用组合路线而另 3 个 debug 用 MW 单体？视觉差异/历史迁移/分支未完成？未测。
5. **默认参数落在哪一侧**（A>B 还是 A≤B）取决于运行时 Camera.z、FOV、depth、span；因此 0.5 的实际效果可能接近纯像素恒定或接近高度缩放。未实机。
6. **缺 RefResolution**：MW 有隐藏 `+0x44` 分辨率补偿，本类没有；是有意还是缺失？非 16:9/其它分辨率下两路线是否不同？
7. **缓存**：`[0x1fddd68]` 是帧号、时间戳还是 update counter？NDF 改动后何时生效/热加载是否重建对象？
8. **可见性与触发**：DebugIA 标签何时显示（debug IA 开关/调试条件）？`#113489` 的 5 项是否唯一运行时路径？无样本证明其它 descriptor/实例会复用该 composition。
9. **删项/零值行为**：删除 `#113491` 后列表安全吗（空/短列表、后续 Pre/ScaleAsInterface 的依赖）？`S=0` 的数学结果 `(1−f)·A` 是否与运行时完全一致？
10. **弱类型兼容**：`#113491` 可否移入城市/山 composition 或与 PixelConstant 互换？native 同父，但 NDF 无样本。
11. **为何没有 `_ShortDatabaseName`**（基类 EXE 有 +0xc 槽、默认 0）？是不是只为内部组合节点、不需要命名？改名是否有任何路径读取？
12. **值域与稳定性**：`ScalePerAltitudeConstReso` 的 "Reso" 是 resolution 还是别的缩写？负/0/极端值的 tan/除零/NaN 行为未测。

## 10. 证据与来源

- **数据**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…DC2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）。类 244 恰 1 实例 `#113491`（top=False）；4 属性全填（值见 §1）；无 `_ShortDatabaseName`/`ClassNameForDebug`；ObjectReference 出边 0、TRAN 2；全库 385,812 条 ObjectReference 扫描：入边恰 1 = `#113489.Transformations[1]`；反向闭包 5 对象/5 类；T-34 闭包 295 ∩ 0。`schema_reference.json` L22063、`UNIT_SCHEMA.md` L554、`class_schema_all.json` 均一致。
- **EXE 静态**（`data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `FE70E785…ECDE`，imagebase 0x400000，Build 131544；pefile+capstone 只读）：
  - RTTI `re_rtti.txt` L10249；类注册 `~0xe613e2–0xe6142f`（name `0x19ddf88`，size `0x2c`，ctor `0xe63b10`，父 `[0x2053e6c]`，类描述符 `[0x2053e94]`）；vtable `0x19ddba8`（11 项，索引 10 `0xe665c0`）。
  - ctor `0xe63b10` 清 `+0xc..+0x28`（`+0xc` 是基类槽）；字段注册 `0xe65760` 登记 `+0x10` S、`+0x14` Camera、`+0x18` Scene2D、`+0x28` ConstnessFactor（name 串 `0x19ddfa8`/`0x193b5cc`/`0x1969944`/`0x19ddfc4`）；**无** `RefResolution`、无 `+0xc` short-name 注册。
  - apply `0xe665c0–0xe6673d`：缓存判定、`span=Scene2D[+0x12c]−[+0x124]`、`0x5a1000`→Camera[+0x2e4]→×0.5→tan（`0x1816270` → `_libm_sse2_tan_precise`）、`+0x1c=S/span`、`+0x24=2tan/span`；depth 点积与 `max(Camera[+0x2dc],d)`；A=depth×cacheA、B=cacheS×Camera[+0x190]；`s=min(A,B)+(A−min)·[+0x28]`；以 `[s,s,s,1.0]` 乘 4 行（`[0x19407b8]=1.0`）；`ret 4`。
  - 对照：PixelConstant `0xe66800–0xe6694a` 仅 A；ModernWarfare `0xe670b0–0xe67389` 同 A/B/混合 + 朝向/Pre/Post/隐藏 RefResolution；Composition `0xe67080` 顺序调用；`#113491` 在 `#113489[1]`。
- **文档**：`docs/modules/DEEP_PLAN.md §2`；`schema_reference.json` L22063；`UNIT_SCHEMA.md` L554；深档 `TLabelTransformationComposition.*`（batch25）、`TModernWarfareLabelTransformation.*`（batch26）、`TDebugLabelDescriptor.*`、`TLabelTransformPostTranslate.*`（batch28）、`TGFxInstanceDirectRenderHandler.md`（TRAN[192] 计数）；`docs/NDF_DATA_GRAMMAR.md §1、§5.1`（NDF 类型、严格 schema、TRAN/ObjectReference 区别）；`docs/UNIT_AUTHORING_GUIDE.md`（相关字段 0 命中）。
- **社区/归档**：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L285（3D 浮动标签族，未点名本类）；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` L1–41（通读，0 命中）；旧 `docs/modules/03-visual.md`、`00-overview.md`（0 命中）；`archive/shelved/bigmek_data/schema/*`（1 对象/4 属性统计复核）。`web_search` 三个查询无相关可信结果。
- **脚本**：`%TEMP%\fp_scan.py`、`fp_fields.py`、`fp_verify.py`、`fp_verify2.py`、`fp_imports.py`（只读复算/反汇编；未写仓库其它文件）。**未启动游戏、未改 NDF、未调 update_goal。**
