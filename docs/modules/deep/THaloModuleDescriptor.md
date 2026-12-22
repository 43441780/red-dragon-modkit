# THaloModuleDescriptor · 光环模块描述符（深度档案）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-halo` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 引用为只读全量重算；触发时机、`IsFlyer`/`Progressive` 的精确作用、`DefaultRadius` 的米制换算为推测）
>
> 机器可读版：[THaloModuleDescriptor.json](../../../data/modules/deep/THaloModuleDescriptor.json)。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性，只读解析）+ `data/reports/schema_reference.json` + 本仓库既有深度档案 + `archive/research/rd_mod-src` 的归档实机记录 + 社区文章。本次没有启动游戏、没有改 NDF。

## 0. 一句话

**每个单位的 `Halo` 槽背后只有 5 个类级 `THaloModuleDescriptor`（车/舰、步兵、直升机、固定翼、建筑）。** 它自己只做三件事：报出 `HaloController`、用 `Depiction` 指向一个单字段 carrier、给两种空中分支标 `IsFlyer`。真正把圈画出来的是 carrier → `TDepictionTemplate` → `Operators` 里的 **`TCosmeticHaloDesc`**（`haloSelect` / `haloHighlight` / `haloSupply`）与 **`TMetaCircleDrawer`**；模板的网格是全库共用的空文件 `Rien.Ase2NdfBin`。

所以旧浅层文档的说法「可见光环本身由 TCosmeticHaloDesc 算子绘制，网格是空文件」**复核为真**；这次补充了五条分支的准确算子数、跨类共享对象、算子的完整属性与 drawer 值。

## 1. 对象图：它在哪

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
 └ Modules["Halo"] → TModuleSelector #20871            ControllerName=HaloController
      │                                                _ShortDatabaseName=HaloModuleDescriptor
      │                                                Selection=[#34410]   Default=#34422   top=True
      ├─ Default → THaloModuleDescriptor #34422        ControllerName=HaloController
      │              ├─ Depiction → TTimelyReceiverFactoryCarrier #47332
      │              │               └─ DepictionTemplate → TDepictionTemplate #59025
      │              │                    ├─ DepictionAlternatives[1] → TDepictionDescriptor #81200
      │              │                    │     SelectorId="high"
      │              │                    │     MeshDescriptor → TResourceMultiMaterialMesh #94137
      │              │                    │         FileName=CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin
      │              │                    │         UsefulnessMask=81920   （空模型；全库共用）
      │              │                    │     AdditionalMaterialTags → #18565（0 字段）
      │              │                    ├─ Selector → TDebugDepictionSelector #18562（0 字段）
      │              │                    └─ Operators[3]
      │              │                          ├─ #81201 TCosmeticHaloDesc  Property=haloSelect    DefaultRadius=780    → drawer #6
      │              │                          ├─ #81202 TCosmeticHaloDesc  Property=haloHighlight DefaultRadius=780    → drawer #8   Progressive=True
      │              │                          └─ #81203 TCosmeticHaloDesc  Property=haloSupply    DefaultRadius=52000 → drawer #4
      │              └─ IsFlyer：本分支不写（仅 #43701 / #45199 为 True）
      └─ Selection → TModuleSelectorFilter #34410      Condition=#47305（OR(ParamId 11==1, 11==2)），无 Descriptor
```

- 全库 **2,227 个单位**（= 全部 `TypeUnitController` selector 数）都有 `Modules["Halo"]`。
- **没有单位直接指向 `THaloModuleDescriptor`**；唯一入边是 `TModuleSelector.Default` 5 条。
- 5 个 selector 是全库 10,918 个 `TModuleSelector` 中**唯一带 `_ShortDatabaseName` 的 5 个**，也恰好是**唯一 `top=True` 的 5 个**。

## 2. 五个实例 = 五条类级分支

| # | selector `_ShortDatabaseName` | selector | THaloModuleDescriptor | carrier | template | 使用单位数 | 算子（select / highlight / supply） |
|---:|---|---:|---:|---:|---:|---:|---|
| 1 | `HaloModuleDescriptor` | 20871 | **34422** | 47332 | 59025 | **1,291**（车/舰等非步兵 AuSol） | 81201 r780 / 81202 r780 / 81203 r52000 |
| 2 | `InfantryHaloModuleDescriptor` | 20998 | **34544** | 47435 | 59215 | **372**（步兵） | 81335 r520 / 81336 r520 / — |
| 3 | `HeliHaloModuleDescriptor` | 30800 | **43701** | 55622 | 74525 | **262**（直升机） | 89829 r1690 / 89830 r1690 / 89831 r52000 |
| 4 | `PlaneHaloModuleDescriptor` | 32302 | **45199** | 56842 | 77148 | **279**（固定翼） | 91320 r3900 / 91321 r3900 / 89831 r52000 |
| 5 | `BuildingHaloModuleDescriptor` | 34314 | **47210** | 58910 | 81098 | **23**（FOB 建筑） | 94083 r13000 / 94084 r13000 / 81203 r52000 |

- 合计 **1,291 + 372 + 262 + 279 + 23 = 2,227**。前四类全为 `TUniteAuSolDescriptor`（全库 2,204 个全部有 Halo 槽），最后一类为 `TUniteDescriptor`，23 个全是 `Building_FOB_ANZ … Building_FOB_YUG`。
- 代表性单位：`Unit_T34_85M #19914`（#20871）；`Unit_2eme_REP`（#20998）；`Unit_AH1_Cobra`（#30800）；`Unit_A10_Thunderbolt_II`（#32302）；`Building_FOB_ANZ`（#34314）。#20871 还包含舰船（如 `Unit_Kongo`、`Unit_Sovremenny`、`Unit_Udaloy_II`）。
- 名字里的 Halo **是纯视觉圈**，不是 AWACS / 指挥 / 士气的那种玩法光环。

## 3. 声明属性（3 个，全部）

| 属性 | 声明类型 | 填充 | 值 / 数据分布 | 含义（数据推断） |
|---|---|---:|---|---|
| `ControllerName` | TableString | 5 / 5 | 5/5 = `HaloController` | 交给哪个 controller；和 selector 的同名字段、单位 `Modules` 槽名 `Halo` 配套（槽名 ≠ controller 名） |
| `Depiction` | ObjectReference | 5 / 5 | 5 条全 → `TTimelyReceiverFactoryCarrier`，5 个目标互不相同且各入度 1 | 指向外观载体；载体唯一的 `DepictionTemplate` 指向真正的模板 |
| `IsFlyer` | Bool | 2 / 5（True） | 只 `#43701`（直升机）与 `#45199`（固定翼）为 True；其余不写（无显式 False） | 标记飞行单位的光环（推测：用于飞行层/高度逻辑）；与分支内全部算子的 `IsFlyer=True` 同步 |

- `THaloModuleDescriptor` 没有 `ClassNameForDebug` / `_ShortDatabaseName`；对象上也没有额外属性。
- 5 个对象全部 `top=False`。PROP id：`ControllerName`=607、`Depiction`=608、`IsFlyer`=681。

**两个 IsFlyer 的分工（未测）**：`THaloModuleDescriptor.IsFlyer`（2/5）与 `TCosmeticHaloDesc.IsFlyer`（5/12）在数据里完全同步——两个飞行分支的模块为 True，且它们的**全部**算子都是 True；非飞行分支都不写。对应飞行算子的 drawer 用 `Calque_SelectionCirclesAvion` / `Calque_HighlightCirclesAvion`，并且飞行 drawer 没写 `MinZOffset/MaxZOffset`。

## 4. 全库数据画像（只读重算）

### 4.1 selector 与 Selection

- 5 个 selector：`ControllerName=HaloController`、`Selection=[#34410]`、`Default=上面的描述符`、`_ShortDatabaseName` 见 §2；无 `InitStage`。全 `top=True`。
- `#34410` 只有 `Condition=#47305`（无 `Descriptor`）。`#47305 = OR(#47302, #47303)`；`#47302`/`#47303` 均为 `ParamEquals_Integer(ParamId=11, ParamValue=1/2)`。
- `#34410` 全库被 **3,741** 个 selector 共用；`#47302` 被 17 个 filter 直接引用、`#47303` 被 2,229 个 filter 直接引用。**别原地改它们**。
- （背景）ParamId=11 的 1/2 是运行时的两种场景上下文，具体含义仍未钉死，见 [TModuleSelector.md](TModuleSelector.md) §3。

### 4.2 carrier → template

- 5 条 carrier → template 都是 1:1：`47332→59025`、`47435→59215`、`55622→74525`、`56842→77148`、`58910→81098`。
- 5 个 carrier 都只有 `DepictionTemplate` 一个字段、`top=True`；5 个 template 都 `top=False`，入边只有对应 carrier 一条。
- 5 个 template 都只有 3 个字段：`DepictionAlternatives`（1 项）、`Operators`（2–3 项）、`Selector`；**无 `Actions` / `SubDepictions` / `SubDepictionGenerators` / `Constants`**。
- 所有 5 个模板的 `DepictionAlternatives[0]` 都是同一个 **`TDepictionDescriptor #81200`**：`SelectorId="high"`、`MeshDescriptor=#94137`、`AdditionalMaterialTags=#18565`。
  - `#94137`：`FileName=CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin`、`UsefulnessMask=81920`。空模型；只被 #81200.MeshDescriptor 引用。
  - `#18565`：0 字段的 `TAdditionalMaterialTags`，全库 12,014 次引用。
  - `#81200` 是共享对象：被 **26** 个模板引用（5 个 halo + 20 个烟雾/特效等模板 + #81340 GroupDepiction）。**不要动它**。
  - `Selector=#18562 TDebugDepictionSelector`：0 字段、`top=True`、全库 390 个模板共用。

### 4.3 Operators：12 个 `TCosmeticHaloDesc`、14 条引用

全库 `TCosmeticHaloDesc` 恰好 12 个，全部被这 5 个模板使用（14 条 `TDepictionTemplate.Operators` 引用）；没有其它父类或字段指向它。

| TCosmeticHaloDesc | Property | DefaultRadius | ≈米（÷74.2857） | IsFlyer | Progressive | CircleDrawer | 被哪些模板用 |
|---:|---|---:|---:|:---:|:---:|---:|---|
| 81201 | haloSelect | 780 | 10.5 | – | – | 6 | 59025（车） |
| 81202 | haloHighlight | 780 | 10.5 | – | True | 8 | 59025（车） |
| 81203 | haloSupply | 52000 | 700 | – | – | 4 | 59025（车）、81098（建筑） |
| 81335 | haloSelect | 520 | 7 | – | – | 6 | 59215（步兵） |
| 81336 | haloHighlight | 520 | 7 | – | True | 8 | 59215（步兵） |
| 89829 | haloSelect | 1690 | 22.75 | True | – | 10 | 74525（直升机） |
| 89830 | haloHighlight | 1690 | 22.75 | True | True | 12 | 74525（直升机） |
| 89831 | haloSupply | 52000 | 700 | True | – | 4 | 74525（直升机）、77148（固定翼） |
| 91320 | haloSelect | 3900 | 52.5 | True | – | 10 | 77148（固定翼） |
| 91321 | haloHighlight | 3900 | 52.5 | True | True | 12 | 77148（固定翼） |
| 94083 | haloSelect | 13000 | 175 | – | – | 6 | 81098（建筑） |
| 94084 | haloHighlight | 13000 | 175 | – | True | 8 | 81098（建筑） |

**逐模板算子数：3 / 2 / 3 / 3 / 3（不是每个都 3 个）。**
- 步兵模板只有 select + highlight，无 supply。
- 建筑模板的第 3 个 supply 是借 T-34 的 **#81203**（无 IsFlyer）。
- 固定翼模板的第 3 个 supply 是借直升机的 **#89831**（IsFlyer=True）。
- 跨类共享的算子只有这两个：`#81203`（车 + 建筑）、`#89831`（直升机 + 固定翼）。改它们会同时动两类。

**`TCosmeticHaloDesc` 五个声明属性（全量，12 个对象）**

| 属性 | 类型 | 填充 | 说明 |
|---|---|---:|---|
| `CircleDrawer` | ObjectReference → `TMetaCircleDrawer` | 12/12 | 颜色、层、宽度、步数等绘制参数 |
| `Property` | TableString | 12/12 | 原版只有 3 种：`haloSelect` 5、`haloHighlight` 5、`haloSupply` 2 |
| `DefaultRadius` | Float32 | 12/12 | 圈的默认半径（世界单位）；值分布 780×2、520×2、1690×2、3900×2、13000×2、52000×2 |
| `Progressive` | Bool | 5/12（True） | **只**出现在 5 个 `haloHighlight` 算子上；推测是渐进/脉动高亮动画 |
| `IsFlyer` | Bool | 5/12（True） | 89829 / 89830 / 89831 / 91320 / 91321 = 直升机 + 固定翼的全部算子 |

- Bool 为 False 时在 NDF 里直接不写（没有显式 False）。
- `Property` 推测是 HaloController 每帧查询的「状态开关名」：原版只有 select / highlight / supply 三种。rd_mod 的两次改造改成自定义串（`haloIllumination`、`haloElectronicSuppression`）时**同时**用运行时 hook 把 active 值强制为 1.0，因此不能拿它证明自定义 Property 不改代码也能显示（见 §10）。

### 4.4 `TMetaCircleDrawer`（7 个对象、20 个属性；5 个在用）

全库 7 个（class_id=4），全 `top=True`。被 halo 算子引用的只有 5 个：`#4←2`、`#6←3`、`#8←3`、`#10←2`、`#12←2`；`#14/#16` 零入边（未用的更大尺寸变体）。

| drawer | 用途 | 层（ViewVariantDescriptor.RenderLayerName） | Color（存为 BGRA→读作 RGBA） | Min/MaxWidth | Min/MaxZOffset | RadiusExpander min/max | StepCount min/max；StepRadius min/max | 材质 TRAN token |
|---:|---|---|---|---|---|---|---|---|---|
| 4 | supply（81203/89831） | #5 `Calque_SelectionCircles` | (0,232,255,255) → **黄 (255,232,0,255)** | 250 / 200 | 250 / 1500 | – / 3000 | 3 / 32；5000 / 52000 | `Scene`（索引 2） |
| 6 | select（81201/81335/94083） | #7 `Calque_SelectionCircles` | (255,255,255,128) → 白 50% | 250 / 200 | 50 / 500 | – / 3000 | 3 / 3；– | `Scene`（2） |
| 8 | highlight（81202/81336/94084） | #9 `Calque_HighlightCircles` | 白 50% | 250 / 7000 | 50 / 500 | 250 / 10200 | 3 / 3；– | `Material_FeedbackSelection_Halo`（6） |
| 10 | 飞行 select（89829/91320） | #11 `Calque_SelectionCirclesAvion` | 白 50% | 250 / 200 | 未写 | – / 3000 | 3 / 3；– | `Scene`（2） |
| 12 | 飞行 highlight（89830/91321） | #13 `Calque_HighlightCirclesAvion` | 白 50% | 250 / 7000 | 未写 | 250 / 10200 | 3 / 3；– | `Material_FeedbackSelection_Halo`（6） |
| 14 | **未用** | #15 `Calque_SelectionCircles` | 白 50% | 6000 / 2000 | 50 / 500 | – / 3000 | 3 / 3；– | `Scene`（2） |
| 16 | **未用** | #17 `Calque_HighlightCircles` | 白 50% | 6000 / 15000 | 50 / 500 | 6000 / 20000 | 3 / 3；– | `Material_FeedbackSelection_Halo`（6） |

全部 7 个 drawer 还共有：`World` TRAN[0]（token `$`）、`SceneForCallbacks` TRAN[1]（`M3D`）、`Camera` TRAN[3]（`DefaultWorld`）、`VisibilityRange` TRAN[4]（`JustAfterShadingScene`）、`VisibilityRangeAltitudeRelativeSizeMultiplier` TRAN[5]（`Shader`，即 `$/GFX/Visibility/AllRanges/ZoomSelection` 所在）、`GeometrySubTiling_OneCircle=3`、`MinStepCount=3`、`MaxRange=9000000`。

> **TRAN 的 token 只是分段标识**（ndf.py 的 `n.trans[i]` 只拿到一个词），上表列的是二进制里的原始 token 而不是完整路径；例如 WSD 里写 `$/M3D/Scene/DefaultWorld` 这样的整串。不要用 token 当完整资产名。
>
> **Color 的字节序**：NDF 的 `T_COLOR32` 读出 4 字节。WSD 里同一个 supply 颜色写作 `hffffe800`（AARRGGBB → R=255,G=232,B=0，黄色）；rd_mod 电子战把 `[220,65,190,255]` 叫「紫色」，也是 BGRA 序（R=190,G=65,B=220）。社区文章也说补给圈是黄圈。所以按 **B,G,R,A** 解读；不要把 (0,232,255,255) 当青色。

**drawer 的奇怪原版值**：`#4/#6/#10/#14` 的 `MinWidth`（250 或 6000）大于 `MaxWidth`（200 或 2000）。这是原版数据，不要「顺手修正」。`#4` 是唯一带 32 步与 `Min/MaxStepCountRadius=5000/52000` 的 drawer（大半径需要更多步）。`#14/#16` 零入边，是未用资产。

## 5. 引用关系

**出边（5 个描述符，除 Depiction 外无 ObjectReference）**

```text
THaloModuleDescriptor (5)
  └─ Depiction (5/5) → TTimelyReceiverFactoryCarrier (5 个, 各入度 1)
       └─ DepictionTemplate → TDepictionTemplate (5 个, 各入度 1)
            ├─ DepictionAlternatives → TDepictionDescriptor #81200 (共享 26)
            │     ├─ MeshDescriptor → TResourceMultiMaterialMesh #94137 (Rien 空模型)
            │     └─ AdditionalMaterialTags → #18565 (0 字段, 12,014 次)
            ├─ Selector → TDebugDepictionSelector #18562 (共享 390)
            └─ Operators (14 条) → TCosmeticHaloDesc (12 个)
                  └─ CircleDrawer → TMetaCircleDrawer (7 个, 5 用)
                        └─ ViewVariantDescriptor (7 个)
```

**入边**

- `TModuleSelector.Default`：**5 条**（20871→34422、20998→34544、30800→43701、32302→45199、34314→47210），每个描述符 1 条；**没有其它入边**。
- 5 个 selector ← `TUniteAuSolDescriptor.Modules` 1,291 + 372 + 262 + 279，`TUniteDescriptor.Modules` 23，key 全是 `Halo`。合计 2,227 条单位槽链接。
- 不含单位直挂。别把它和 `TModuleSelector` 那 61,797 条（含全部控制器）混在一起：Halo 占 2,227 条。

## 6. T-34 的完整链（可逐层点）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
  Modules["Halo"] → TModuleSelector #20871
      ControllerName="HaloController"   _ShortDatabaseName="HaloModuleDescriptor"
      Selection=[#34410]   Default=#34422   top=True
  → THaloModuleDescriptor #34422
      ControllerName="HaloController"   Depiction=#47332   （无 IsFlyer）
  → TTimelyReceiverFactoryCarrier #47332   DepictionTemplate=#59025   top=True
  → TDepictionTemplate #59025   （top=False；仅 3 字段）
      DepictionAlternatives[1] → #81200: SelectorId="high" / Mesh #94137 Rien / Tags #18565
      Selector → #18562 TDebugDepictionSelector
      Operators[3] →
         [0] #81201: haloSelect    DefaultRadius=780    CircleDrawer=#6
         [1] #81202: haloHighlight DefaultRadius=780    Progressive=True   CircleDrawer=#8
         [2] #81203: haloSupply    DefaultRadius=52000  CircleDrawer=#4
  #81201 → #6: Color 白50%, Calque_SelectionCircles, 250/200, Z50/500, MaxRadiusExpander 3000, 3 steps
  #81202 → #8: Color 白50%, Calque_HighlightCircles, 250/7000, Z50/500, Expander 250..10200, 3 steps
  #81203 → #4: Color 黄, Calque_SelectionCircles, 250/200, Z250/1500, Expander 3000, 3..32 steps, StepRadius 5000..52000
```

`#19914` 是 1,291 个使用 #20871 的单位之一；它的 `Modules["Halo"]` 在 `data/editor/project.json` 中显示为 `{controller:"HaloController", default: {...}, selection:[tmoduleselectorfilter_34410]}`。

## 7. 怎么用 / 怎么改（对象页操作）

### 7.1 看

`/unit` → `Unit_T34_85M` → Halo 行（ControllerName=HaloController）→ `thalomoduledescriptor_34422` → `ttimelyreceiverfactorycarrier_47332` → `tdepictiontemplate_59025` → `tcosmetichalodesc_81201/81202/81203` → `tmetacircledrawer_6/8/4`。
命令行：`python core\unit_editor.py show thalomoduledescriptor_34422`、`tree Unit_T34_85M`。

### 7.2 给单个单位改（必须克隆链）

因为 5 条分支是**整类共享**的（1,291 / 372 / 262 / 279 / 23 个单位），要只动一个单位就按下面顺序 clone 并逐层重接（浅克隆只复制本对象，引用仍指原对象）：

1. 克隆 `TModuleSelector`（或/和在 unit 的 Halo 条目上保留 `selection`，只把 `default` 换成新描述符；原版没有「无 selector」的样本，建议保留这一层）。
2. 克隆 `THaloModuleDescriptor` → 克隆 `TTimelyReceiverFactoryCarrier` → 克隆 `TDepictionTemplate`。
3. 克隆要改的 `TCosmeticHaloDesc`（比如只改半径：克隆 #81201；改颜色：再克隆 `TMetaCircleDrawer #6`）。
4. 重接：`new_selector.Default → new_halo`；`new_halo.Depiction → new_carrier`；`new_carrier.DepictionTemplate → new_template`；`new_template.Operators[i] → new_op`；`new_op.CircleDrawer → new_drawer`；最后 unit 的 Halo default（NDF 为 `Modules["Halo"]` 的 selector）指向新链。

编辑器片段（`data/editor/project.json` 已有 T-34 的 halo 子图）：

```text
python core\unit_editor.py clone-module thalomoduledescriptor_34422 --id g_halo
python core\unit_editor.py clone-module ttimelyreceiverfactorycarrier_47332 --id g_car
python core\unit_editor.py clone-module tdepictiontemplate_59025 --id g_tpl
python core\unit_editor.py clone-module tcosmetichalodesc_81201 --id g_op
python core\unit_editor.py clone-module tmetacircledrawer_6 --id g_drawer
... set g_halo Depiction @g_car ; set g_car DepictionTemplate @g_tpl ; set g_op CircleDrawer @g_drawer ...
python core\unit_editor.py check
```

> `clone-module` 是浅克隆：`g_halo.Depiction` 初始仍指原 #47332；必须逐层 `set`。`core/deep_clone.py` 的 CLONE_CLASSES 有 `TModuleSelector` 但没有本类 / carrier / template / cosmetic / drawer，所以深克隆单位会把 selector 克隆出来但 Default 仍指原 #34422——halo 链还是共享的。

### 7.3 常用改法

| 目标 | 改什么（在克隆体上） | 备注 |
|---|---|---|
| 选中圈变大 | clone #81201，`DefaultRadius` 780→2000 | 想再大要看 drawer 的步数/半径上限 |
| 高亮圈更明显/换色 | clone #81202 + drawer #8，改 `Color`、`MinWidth/MaxWidth`、`MaxRadiusExpander` | 白 50% 现在；`Progressive=True` 保留会动 |
| 补给圈变大 | clone #81203 + drawer #4，改 `DefaultRadius` 与 `MaxStepCountRadius/MaxStepCount` | #4 有 52000 / 32 步上限；也影响建筑（共享），要 clone |
| 换某类整体半径 | 改对应共享算子（知道会波及 1,291 / 372 / 262 / 279 / 23） | 不建议；先 clone |
| 飞行类光环 | 改 IsFlyer 时模块与全部算子一起改；飞行 drawer 用 #10/#12 | 数据上两份 IsFlyer 完全同步 |
| 让整类没有圈 | 从 clone template 的 `Operators` 里删对应算子 | 只删一个：select 还在；全删无圈 |
| 填充圆面（非原版用法） | 单个宽圆：`DefaultRadius=MinWidth=MaxWidth`、`Min/MaxRadiusExpander=0`、Color 带 alpha | rd_mod 照明/电子战做过，日志见 §8 |

- `ControllerName` 保持 `HaloController`。
- **别改共享对象**：`#34410`(filter, 3,741)、`#47305/#47302/#47303`、`#18562`(390 模板)、`#81200`(26 模板)、`#18565`(12,014 引用)、`#94137`、以及所有非克隆的算子/drawer/模板。
- 不需要改网格：`#94137` 是空模型；改它没用。
- 注意 `#81203` 是车 + 建筑共用、`#89831` 是直升机 + 固定翼共用。
- 写回前 `check`；验证在**战斗内**看（军械库预览不保证走这条链，参考 [TTimelyReceiverFactoryCarrier.md](TTimelyReceiverFactoryCarrier.md) 的旧记录）。

## 8. 归档实机证据（rd_mod 开发层，非本轮测试）

`archive/research/rd_mod-src` 里两次实际改动过 halo，它们不是本轮的测试，但能证明一些运行时行为：

- **照明弹（2026-12-10，ILLUMINATION.md / logs/2026-12-10-illumination.md）**：克隆 `#81203`/`#59025`/`#47332`/`#34422`/`#20871`；clone drawer `#4`，改 `Color`、`MinWidth=MaxWidth`、`MinRadiusExpander=MaxRadiusExpander`，`DefaultRadius` 改成 39000（档案按 ×52 称 750 m），`Property` 改成 `haloIllumination`。用只带 `TypeUnit / Position / LinkTeam / Halo` 的世界0最小实体，HaloController 成功生成并清理圆圈，无崩溃。日志还记下：
  - 「单个原生宽圆环能够形成红色填充圆面…多发重叠时颜色会加深」；
  - 「同一个外观放入多个同类光环操作器，只看到最后的圆圈，无法靠 16 个同心圆环填充；改为单个宽圆面后显示正常」；
  - 「直接向烟雾实体加入普通 HaloController 两次在模块工厂 0xBB2963 崩溃」——烟雾世界没注册该 controller；
  - 把克隆 selector 的 `Selection` 置 `[]` 后圆仍显示（`illumination/build_data.py:56`）。
- **电子战（ELECTRONIC_WARFARE.md）**：同样克隆 `#81203/#59025/#47332`；drawer `#4` 改成 `[220,65,190,255]`、缩扩 0、半径 104000（称 2000 m）；用户确认紫色圈正常；同时 `electronic_warfare/halo.h` 用运行时 hook 按描述符的 `0x19c8dc0` / `+0x18` float 半径匹配来把 active 强制 1.0。用户确认的是「紫圈正常」，不是未加 hook 的自定义 Property 也能自然显示。

这两次改造说明：**圈的实际渲染由 HaloController + TCosmeticHaloDesc/TMetaCircleDrawer 决定（不是 mesh）**，并且该链在实机里确实可用；它们不替代本轮对 `IsFlyer`、`Progressive`、`haloSupply` 触发条件的测试。

## 9. 坑（精简版；完整 18 条见 JSON）

1. **改一处动整类**：描述符/selector/carrier/template 都是 1:1 但被整类共享（1,291 / 372 / 262 / 279 / 23）。#81203（车+建筑）、#89831（直升机+飞机）还跨类共享。
2. **网格是空的**：`#81200`→`#94137` `Rien.Ase2NdfBin`，并且 #81200 被 26 个模板共用；调圈别看网格，别动它。
3. **算子数不是 5×3**：3/2/3/3/3；步兵没有 supply；建筑、固定翼的 supply 是借用的共享对象。
4. **半径不是米**：按 ÷74.2857 得 780≈10.5 m … 52000≈700 m；但 rd_mod 曾经 ×52 设半径（750 m→39000）。两个尺度谁对未实测（见 §10）。
5. **haloSupply 的触发条件没测**：名字 + 半径对齐 `DefaultSupplyRange` + 黄色 + 社区文章都指它是补给范围圈，但不是任何单位都必然显示；它不提供玩法效果。
6. **两个 IsFlyer 要一起改**（模块 2/5、算子 5/12）；**Progressive 只在 highlight 上**（5/12 True）。
7. **top 不是「在用」**：5 个 selector 是 10,918 个 selector 里唯一 top=True 的；模板/描述符/算子 top=False 却在用；carrier/drawer top=True。
8. **共享 filter**：5 个 selector 的 Selection 都是 #34410（3,741 个 selector 共用），别改。
9. **Property 不只注释**：原版只有三种；自定义串的两次 mod 都配了 hook。别随手改名。
10. **多同类算子只显示最后一个**（rd_mod 归档）；填充圆面用单个宽圆，不要同心圆。
11. **MinWidth > MaxWidth 的原版怪值**（#4/#6/#10/#14）；#4 带步数/半径上限；#14/#16 未用。
12. **直接挂描述符不行/未知**：单位只通过 selector；缺省/删槽/绕过 selector 没样本。
13. **浅克隆/深克隆**：deep_clone 不复制 halo 链（selector 会复制、Default 仍指原描述符）；clone-module 浅；必须逐层 clone + set。
14. **Halo ≠ 玩法光环**（AWACS/指挥/压制）。
15. **RectHalo 只在 RTTI**：`TCosmeticRectHaloDesc`/`TCosmeticRectHalo` 在 NDF 中 0 实例，别当现成资产。

## 10. 不确定项与建议实验

**开放问题（详见 JSON `open_questions`）**

- `haloSelect/haloHighlight/haloSupply` 的**触发时机**；为什么步兵无 supply、固定翼有；haloSupply 是只在补给单位选中时显示，还是给所有单位？
- 两份 `IsFlyer` 的分工；删任一层会怎样？
- `Progressive` 是否是渐进/脉动动画？关掉会怎样？
- `Property` 的语义：是否硬编码三值？自定义 Property 无 hook 是否完全不显示？rd_mod hook 里的 `0x19c8dc0` 是什么？
- `DefaultRadius` 的**尺度**：÷74.2857（52000=700m）还是 rd_mod 的 ×52（52000=1000m）？
- `top=True` 唯独 Halo 的 5 个 selector 都有，含义？
- `TMetaCircleDrawer` 20 个字段的精确语义/约束；`MinWidth>MaxWidth`；半径放大后的步数上限。
- `#14/#16` 两个未用 drawer 是留给谁的？RectHalo 为什么只有 RTTI？
- 空 `Selection` / 直接挂 descriptor 的可靠性；把 Depiction 指到有网格的模板会不会渲染网格。
- 同一外观多个同 Property 的 halo 是否真的只保留最后一个。

**实验规格（JSON `tests`，全部 `status: not_run`，由 lead 的统一测试通道执行）**

| id | 一句话 | 预期/目的 |
|---|---|---|
| HALO-01 | clone T-34 链，haloSelect 780→2000，只换该单位 Halo | 选中圈变大；不影响其它 1,290 个单位 |
| HALO-02 | 分别删掉 haloSupply / haloHighlight / haloSelect 三组 | 验证三个 Property 各画什么、haloSupply 何时出现 |
| HALO-03 | clone drawer #6，Color 改 [0,0,255,255]、宽 600 | 验证 Color 字节序与 drawer 控制外观 |
| HALO-04 | 去掉直升机链的 IsFlyer；把 T-34 链两层 IsFlyer 设 True | 验证 IsFlyer 分工与飞行层 |
| HALO-05 | #81202 的 Progressive 真/假对照 | 验证是否脉动/渐进动画 |
| HALO-06 | haloSupply 半径 52000→104000（同步 MaxStepCountRadius）；另删 supply；对补给车/普通单位看 | 验证 haloSupply 触发、700 vs 1000 m 尺度、步数上限 |
| HALO-07 | clone selector 保留 / 清空 Selection / 直接挂描述符 | 验证 selector 包装层与空 Selection |
| HALO-08 | clone #81201，Property 改 `haloTest`（无 hook） | 验证 Property 是否必须原版三值 |
| HALO-09 | 在测试副本原位改 #81201 / #81203 / #89831 半径，看波及单位 | 验证 1,291；1,291+23；262+279 的共享面 |
| HALO-10 | 离线 clone-module / set / check 回读；deep_clone 回读 selector.Default | 验证 how_to_use 的克隆步骤与原引用不变 |
| HALO-11 | 复现 rd_mod 的填充圆面配方（世界0最小实体 + 宽圆 + 自定义 Property/hook） | 复现归档记录；验证 smoke 世界崩溃等 |

## 11. 来源

- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/03-visual.md:157-171`；`docs/modules/00-overview.md:38,55,66`；`docs/modules/06-misc.md:208`；`docs/UNIT_AUTHORING_GUIDE.md:221,244-245,353`；`docs/UNIT_SCHEMA.md:392,417,427`；`docs/NDF_DATA_GRAMMAR.md:58,80,254`
- `data/reports/schema_reference.json` → THaloModuleDescriptor / TCosmeticHaloDesc / TMetaCircleDrawer / TViewVariantDescriptor / TDepictionTemplate
- 既有深度档案：[TModuleSelector.md](TModuleSelector.md) / [TTimelyReceiverFactoryCarrier.md](TTimelyReceiverFactoryCarrier.md) / [TDepictionTemplate.md](TDepictionTemplate.md) / [TDepictionDescriptor.md](TDepictionDescriptor.md) / [TResourceMultiMaterialMesh.md](TResourceMultiMaterialMesh.md) 及各自 `.json`
- 归档实机：[ILLUMINATION.md](../../../archive/research/rd_mod-src/development/docs/ILLUMINATION.md)、[2026-12-10-illumination.md](../../../archive/research/rd_mod-src/development/logs/2026-12-10-illumination.md)、[ELECTRONIC_WARFARE.md](../../../archive/research/rd_mod-src/development/docs/ELECTRONIC_WARFARE.md)、`.../tools/runtime/illumination/build_data.py:45-59`、`.../tools/runtime/electronic_warfare/build_data.py:41-49`、`.../electronic_warfare/halo.h:12-35`
- 结构旁证：`Type_85_IIA_CHI.unit.wsd:926-1029`（mod 重写的同构 Halo 段；材质/颜色等与二进制原版不完全一致，只作结构参考）
- `archive/shelved/reverse_engineering/re_rtti.txt:8565-8567,9774-9775,9797-9798,14041`；`archive/research/WRG-Patcher-src/.../GraphEquivalence.h:81,91`
- 社区：Intrepid Toad《Logistics》 https://intrepidtoad.com/pijove/articles/Logistics.html （2021-05-17；黄圈=可接受补给的范围；web_fetch 成功）
- 查过但无 Halo 字段级内容：`WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（41 行）与 `effects.md`（61 行）；TK3600 cheat sheet（已抓正文）；web_search 的 TCosmeticHaloDesc / HaloController / HaloModuleDescriptor / haloSelect / haloHighlight / haloSupply 查询；Steam「help for modding」帖本次 web_fetch 超时。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets（本次 web_fetch 成功；无 Halo 条目）
