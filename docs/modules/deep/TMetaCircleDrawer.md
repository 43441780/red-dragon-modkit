# TMetaCircleDrawer — 元圆绘制器（Halo 圆环的绘制参数包）

> 状态：**needs_test** ｜ 置信度：**确定**（实例/字段/引用/覆盖为全量重算；绘制公式未实测） ｜ 子 Agent：deep-metacircle ｜ 更新：2026-12-21
> 数据：`data/ndf/everything.ndfbin` 1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8` · 7 实例 / 20 声明属性 / 12 条入边 / 7 条 ObjectReference 出边
> 机器可读全档：`data/modules/deep/TMetaCircleDrawer.json`

## 一句话

`TMetaCircleDrawer` 是 `TCosmeticHaloDesc.CircleDrawer` 背后的**圆环绘制参数包**：它只回答「怎么画」（颜色、线宽、半径扩张、分段步数、Z 偏移、材质、渲染层、可见性等），不决定「何时画、画多大」——那是上层的 `TCosmeticHaloDesc.Property` 与 `DefaultRadius` 的事。全库只有 **7** 个实例（#4/#6/#8/#10/#12/#14/#16），其中 **5 个在用**、**2 个零入边**（#14/#16）；在用的 5 个经 12 个 halo 算子，间接覆盖**全部 2,227 个带 Halo 槽的单位**。

## 1. 它做什么 / 完整调用链

它不是模块：**不进 Units.Modules**，没有 `ControllerName`、`InitStage`。它只是 `TCosmeticHaloDesc.CircleDrawer`（ObjectReference）的目标子对象。

```text
unit.Modules['Halo'] → TModuleSelector (ControllerName=HaloController)
  → Default THaloModuleDescriptor
  → Depiction → TTimelyReceiverFactoryCarrier
  → DepictionTemplate → Operators[i] : TCosmeticHaloDesc
       ├─ Property      : haloSelect / haloHighlight / haloSupply   （何时画）
       ├─ DefaultRadius : 基准半径（float）                          （多大）
       └─ CircleDrawer  → TMetaCircleDrawer                          （本类：怎么画）
                            → ViewVariantDescriptor → RenderLayerName
                               （再由 scene.ndfbin 的 TRenderLayer 解析）
```

- 本类 **没有半径字段**。改「圈大小」改的是 `TCosmeticHaloDesc.DefaultRadius`；本类只有 `Max/MinRadiusExpander` 这类扩张量、以及 `Min/MaxStepCountRadius` 这种步数阈值。
- 本类 20 个声明属性里只有 **1 个 ObjectReference**：`ViewVariantDescriptor`（7/7 各 1 条，唯一出边）。另外 6 个 `TransTableReference`（World / SceneForCallbacks / MeshMaterialOneCircle / Camera / VisibilityRange / VisibilityRangeAltitudeRelativeSizeMultiplier）是 TRAN 标识符 token，**不是对象边**。
- 全库 **只有一个类**引用它：`TCosmeticHaloDesc.CircleDrawer`，12 条，来自 12 个不同 halo 算子；全库 126,019 对象的递归扫描无其它入边。
- 静态 EXE 证据：RTTI 存在抽象基类 `TAbstractCircleDrawer`、运行时条目类 `TMetaCircleDrawerItem`，以及一个 NDF 里**没有**的运行时字段 `SeparateItemsByColor`（详见 §6）。

## 2. 七个实例（全表）

| id | 角色 | 被哪些 halo 算子引用 | VVD → 渲染层 | Color（B,G,R,A） | Min/MaxWidth | Min/MaxZOffset | Min/MaxRadiusExpander | Min/MaxStepCount（半径） | 材质 token |
|---:|---|---|---|---|---|---|---|---|---|
| **4** | supply（补给，金黄） | 81203、89831 | 5 → Calque_SelectionCircles | (0,232,255,255) | 250 / 200 | 250 / 1500 | – / 3000 | 3 / 32（5000→52000） | Scene |
| **6** | select（车/舰、步兵、FOB） | 81201、81335、94083 | 7 → Calque_SelectionCircles | (255,255,255,128) | 250 / 200 | 50 / 500 | – / 3000 | 3 / 3 | Scene |
| **8** | highlight（同上） | 81202、81336、94084 | 9 → Calque_HighlightCircles | (255,255,255,128) | 250 / 7000 | 50 / 500 | 250 / 10200 | 3 / 3 | Material_FeedbackSelection_Halo |
| **10** | select_avion（直升机+固定翼） | 89829、91320 | 11 → Calque_SelectionCirclesAvion | (255,255,255,128) | 250 / 200 | – | – / 3000 | 3 / 3 | Scene |
| **12** | highlight_avion（同上） | 89830、91321 | 13 → Calque_HighlightCirclesAvion | (255,255,255,128) | 250 / 7000 | – | 250 / 10200 | 3 / 3 | Material_FeedbackSelection_Halo |
| **14** | 未用：粗 select 变体 | —（0 入边） | 15 → Calque_SelectionCircles | (255,255,255,128) | 6000 / 2000 | 50 / 500 | – / 3000 | 3 / 3 | Scene |
| **16** | 未用：粗 highlight 变体 | —（0 入边） | 17 → Calque_HighlightCircles | (255,255,255,128) | 6000 / 15000 | 50 / 500 | 6000 / 20000 | 3 / 3 | Material_FeedbackSelection_Halo |

**7 个实例都相同的值**：`World`=TRAN[0] `$`；`SceneForCallbacks`=TRAN[1] `M3D`；`Camera`=TRAN[3] `DefaultWorld`；`VisibilityRange`=TRAN[4] `JustAfterShadingScene`；`VisibilityRangeAltitudeRelativeSizeMultiplier`=TRAN[5] `Shader`；`GeometrySubTiling_OneCircle`=3；`MinStepCount`=3；`MaxRange`=9,000,000。全部 7 个对象 `top=True`。

**填充**：15 个属性 7/7；`MinZOffset`/`MaxZOffset` 5/7（#4,#6,#8,#14,#16）；`MinRadiusExpander` 3/7（#8,#12,#16）；`MinStepCountRadius`/`MaxStepCountRadius` 1/7（仅 #4）。

### 2.1 模板 → 算子 → drawer → 单位覆盖

| 模板 | 分支（单位数） | Operators | drawer |
|---|---:|---|---|
| #59025 | 车/舰（**1,291**） | 81201 select r780 → 6；81202 highlight r780 Progressive → 8；81203 supply r52000 → 4 | #6、#8、#4 |
| #59215 | 步兵（**372**） | 81335 select r520 → 6；81336 highlight r520 Progressive → 8 | #6、#8（无 supply） |
| #74525 | 直升机（**262**） | 89829 select r1690 → 10；89830 highlight r1690 Progressive → 12；89831 supply r52000 → 4 | #10、#12、#4 |
| #77148 | 固定翼（**279**） | 91320 select r3900 → 10；91321 highlight r3900 Progressive → 12；89831 supply r52000 → 4 | #10、#12、#4 |
| #81098 | FOB 建筑（**23**） | 94083 select r13000 → 6；94084 highlight r13000 Progressive → 8；81203 supply r52000 → 4 | #6、#8、#4 |

汇总（逐模板×算子重算）：**#4=1,855**（车/舰 1291 + 直升机 262 + 固定翼 279 + FOB 23）；**#6/#8=1,686**（1291+372+23）；**#10/#12=541**（262+279）；**#14/#16=0**。distinct 单位=**2,227**（恰好是全部带 Halo 槽的实体），按算子累计=6,309。`#81203`（车/舰+FOB）与 `#89831`（直升机+固定翼）是两个跨分支共享的 halo 算子——所以 #4 才覆盖 4 个分支。

## 3. 二十个声明属性

> 属性 id 21–39、41（没有 40；40 是 `TViewVariantDescriptor.RenderLayerName`）。完整释义/证据见 JSON 的 `key_fields`。

| 属性 | 类型 | 填充 | 7 实例值分布 | 含义与改法（摘要） |
|---|---|---|---:|---|
| `Color` | Color32 | 7/7 | (0,232,255,255)×1 (#4)；(255,255,255,128)×6 | 基色+alpha，字节序 **B,G,R,A**。#4 金黄，其余白 50%。改色 clone drawer，用 `$color` 字符串写 `(B,G,R,A)`。 |
| `ViewVariantDescriptor` | ObjectReference | 7/7 | 4→5、6→7、8→9、10→11、12→13、14→15、16→17 | **唯一对象出边**。指向 VVD（1 字段 `RenderLayerName`）：5/7/15=SelectionCircles，9/17=HighlightCircles，11=SelectionCirclesAvion，13=HighlightCirclesAvion。改层要连 VVD 一起 clone。 |
| `World` | TransTableReference | 7/7 | TRAN[0] `$`×7 | 世界/场景上下文 token；RTTI trait 为 `checkedptr<TWorld3D>`。照抄 `$`。 |
| `SceneForCallbacks` | TransTableReference | 7/7 | TRAN[1] `M3D`×7 | 回调场景 token（TLabelManager/TNewObjectiveManager 也用 M3D）。照抄。 |
| `MeshMaterialOneCircle` | TransTableReference | 7/7 | TRAN[2] `Scene`×4 (#4,#6,#10,#14)；TRAN[6] `Material_FeedbackSelection_Halo`×3 (#8,#12,#16) | 圆环材质/着色器。**select/supply=Scene，highlight=Material_FeedbackSelection_Halo**。按角色照抄。 |
| `MinWidth` | Float32 | 7/7 | 250×5；6000×2 (#14,#16) | 线宽/环厚范围下界；单位未证。原版有 4 个 Min>Max，不要“纠正”。 |
| `MaxWidth` | Float32 | 7/7 | 200×3；7000×2 (#8,#12)；2000 (#14)；15000 (#16) | 线宽/环厚范围上界；highlight 角色对象的值大得多（疑似更粗/范围更大）。 |
| `Camera` | TransTableReference | 7/7 | TRAN[3] `DefaultWorld`×7 | 相机上下文 token；全库同名 Camera 字段 114 次都=DefaultWorld。WSD 文本样本写 CameraPrincipale，不要混写。 |
| `VisibilityRange` | TransTableReference | 7/7 | TRAN[4] `JustAfterShadingScene`×7 | 渲染可见性/pass token（**不是射程**）；`refptr<TVisibilityRange>`。 |
| `MinZOffset` | Float32 | 5/7 | 250 (#4)；50×4 (#6,#8,#14,#16)；缺省 #10/#12 | Z 偏移范围下界；缺省 ≠ 0。疑似抬升/防 z-fight/插值。 |
| `MaxZOffset` | Float32 | 5/7 | 1500 (#4)；500×4；缺省 #10/#12 | Z 偏移范围上界。与 Min 成对。 |
| `VisibilityRangeAltitudeRelativeSizeMultiplier` | TransTableReference | 7/7 | TRAN[5] `Shader`×7 | 全库仅本类有的长字段；“可见范围高度相对尺寸倍率” token。疑似按高度缩圈大小，公式未证。**不是 Float32**。 |
| `MaxRadiusExpander` | Float32 | 7/7 | 3000×4 (#4,#6,#10,#14)；10200×2 (#8,#12)；20000 (#16) | 半径扩张上界；疑似 Progressive 高亮扩散终点（但 #6/#10 无 Min 也有 3000）。不是基准半径。 |
| `GeometrySubTiling_OneCircle` | UInt32 | 7/7 | 3×7 | 每圆几何子平铺数（直译）；全库仅本类有。照抄 3。 |
| `MinStepCount` | UInt32 | 7/7 | 3×7 | 最小步数；疑似圆周分段下界。 |
| `MaxStepCount` | UInt32 | 7/7 | 32 (#4)；3×6 | 最大步数；只有大半径的 #4 是 32。与 StepCountRadius 配套。 |
| `MinStepCountRadius` | Float32 | 1/7 | 5000 仅 #4 | 最小步数对应的半径阈值；仅 #4。 |
| `MaxStepCountRadius` | Float32 | 1/7 | 52000 仅 #4 | 最大步数对应的半径阈值；恰等于 #4 使用者的 DefaultRadius=52000。 |
| `MaxRange` | Float32 | 7/7 | 9,000,000×7 | 最大范围（疑似视距 cull / 半径上限）；远大于任何 DefaultRadius（≤52000），像安全上限。不是有效半径。 |
| `MinRadiusExpander` | Float32 | 3/7 | 250×2 (#8,#12)；6000 (#16)；缺省 4 个 | 半径扩张下界；只有高亮的 3 个对象写。缺省不要补 0。 |

补充：6 个 TRAN token 的 index 分别是 0=$、1=M3D、2=Scene、3=DefaultWorld、4=JustAfterShadingScene、5=Shader、6=Material_FeedbackSelection_Halo，全部都能在 `n.trans` 中按字面复核。`MaxRange` 与 `TCriticalEffect_LimitVision.MaxRange` 同名但语义不同，不能类比。

## 4. 引用关系

**出边（7 条，全部 ObjectReference）**：

```text
4→5   6→7   8→9   10→11   12→13   14→15   16→17      （TViewVariantDescriptor）
```

7 个目标 VVD 各只有这 1 条入边（无共享 VVD）；其 RenderLayerName 见上表。目标层解析详见 `TViewVariantDescriptor` 深档（scene.ndfbin 的 TRenderLayer、RenderLayerArrayName/RenderLayerIndex）。

**入边（12 条，全部来自 TCosmeticHaloDesc.CircleDrawer）**：

```text
81203, 89831 → 4        81201, 81335, 94083 → 6
81202, 81336, 94084 → 8 89829, 91320 → 10
89830, 91321 → 12       （14、16：0 条）
```

间接覆盖见 §2.1。另有 6 个 TRAN token 引用（不是对象边）：`World→v0`、`SceneForCallbacks→v1`、`MeshMaterialOneCircle→v2/v6`、`Camera→v3`、`VisibilityRange→v4`、`VisibilityRangeAltitudeRelativeSizeMultiplier→v5`。

**T-34 实链**（Unit_T34_85M #19914）：`Modules['Halo'] → TModuleSelector #20871 → THaloModuleDescriptor #34422 → TTimelyReceiverFactoryCarrier #47332 → TDepictionTemplate #59025 → #81201/#81202/#81203 → #6/#8/#4`。三条：select r780→#6（VV#7，Selection 层，白 50%，250/200，Z 50/500，MaxRExp 3000，Step 3/3，Scene）；highlight r780 Progressive→#8（VV#9，Highlight 层，250/7000，Z 50/500，Min/MaxRExp 250/10200，材质 Material_FeedbackSelection_Halo）；supply r52000→#4（VV#5，Selection 层，金黄，250/200，Z 250/1500，MaxRExp 3000，Step 3→32、StepR 5000→52000）。T-34 不用 #10/#12（航空）与 #14/#16（未用）。

## 5. 怎么用 / 怎么改

1. **只改半径**：改 `TCosmeticHaloDesc.DefaultRadius`，不是本类。
2. **改颜色/线宽/材质/层/Z/分段**：先 clone 要改的 drawer，再 clone 使用它的 halo 算子（`TCosmeticHaloDesc`）并把 `CircleDrawer` 指到新 drawer；算子被 `TDepictionTemplate.Operators` 共享 → 还要 clone template（替换 `Operators[i]`）、carrier、`THaloModuleDescriptor`、selector，逐层重接；或直接克隆整个 Halo selector 分支。
3. 典型的克隆顺序：`drawer → operator → template → carrier → descriptor → selector`；只 clone drawer 不重接没效果，直接改原对象会改整类。`core/unit_model.py` 的 clone 是浅的；`core/deep_clone.py` 的 `CLONE_CLASSES`（12 个类）**不含**本类 / TCosmeticHaloDesc / VVD / carrier / template。
4. CLI 示例（`data/editor/project.json` 已有 `tmetacircledrawer_4/6/8`、`tviewvariantdescriptor_5/7/9` 等 T-34 Halo 链对象）：

```powershell
python core\unit_editor.py clone-module tmetacircledrawer_6 --id g_drawer
python core\unit_editor.py set g_drawer Color 'json:{"$color":"(0,0,255,255)"}'
python core\unit_editor.py clone-module tcosmetichalodesc_81201 --id g_op
python core\unit_editor.py set g_op CircleDrawer @g_drawer
python core\unit_editor.py check
```

   - `set` 一次只写一个顶层属性；`Operators` 这类 List 元素要在 project.json / `Project` API 里替换，再 `set` 其余引用。颜色是 `(B,G,R,A)`；TableString 用 `str:`，TRAN 用 `tran:`，对象引用用 `@id`。
   - 还要 clone `tdepictiontemplate_59025`（替换其 Operators[i]）、`ttimelyreceiverfactorycarrier_47332`、`thalomoduledescriptor_34422`、selector/单位 Modules 条目，才能让改动只作用到目标单位。完整链可参照 THaloModuleDescriptor 深档。
5. **换层**：clone 该 drawer 的 VVD → 改 `RenderLayerName`（TableString，须是 scene.ndfbin 中已有的 TRenderLayer 名；现有 4 个在用层）→ 让 clone drawer 指新 VVD。可选层：Calque_SelectionCircles、Calque_HighlightCircles、Calque_SelectionCirclesAvion、Calque_HighlightCirclesAvion。
6. **航空**：#10/#12（及 74525/77148 链）**没有导入** `data/editor/project.json`；要改先导入相应链。它们没有 Min/MaxZOffset 是原版缺省，别擅自补。
7. **#14/#16**：两个零入边孤儿，可安全地作为“粗圈”模板 clone 后接到算子（见 MCD-06）；也可以完全不管它们。
8. **rd_mod 实机复用效果**：`build_data.py` clone #4 → Color `[220,65,190,255]`、Min/MaxRadiusExpander=0；clone #81203 → CircleDrawer 指新 drawer、DefaultRadius=104000（2000m×52）、Property 自定义 `haloElectronicSuppression`，并 clone 模板/载体/selector 接上单位。`verify_data.py` 断言 `MeshMaterialOneCircle` 与原 #4 相同。可作为“克隆 drawer 并改几个字段”的活例。

## 6. EXE 静态证据（只读扫描，未启动游戏）

WarGame3.exe（`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`）30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`。

- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）
  - :2828 `.?AVTMetaCircleDrawer@Eugen@@`
  - 其后紧邻的 :2840 `<refptr<TViewVariantDescriptor>>`、:2841 `<checkedptr<TWorld3D>>`、:2842 `<refptr<TVisibilityRange>>` 三个属性 trait 恰与本类 3 个引用型字段相符（相邻关系为静态推断）
  - :2843 `TDeferredMemberFunctionCallWithParams<TMetaCircleDrawer, storage_struct3<refptr<SoftwareCommandBufferWritePort>, float4, float4x4>>` → 绘制走延迟 GPU 命令缓冲（float4 + float4x4）
  - :2270、9763–9765 `TAbstractCircleDrawer`；:9773 `TMetaCircleDrawerItem`；:9779 `TCosmeticHaloDesc.CircleDrawer` 的 trait 是 `refptr<TAbstractCircleDrawer>`（NDF schema 写 ObjectReference，实际接受该抽象基类派生；本库 12/12 实指 MetaCircleDrawer）
- **ASCII 反射字段名单 @file 0x156D1A4**：`TMetaCircleDrawer | MeshMaterialOneCircle | SeparateItemsByColor | VisibilityRange | MinZOffset | MaxZOffset | VisibilityRangeAltitudeRelativeSizeMultiplier | MinRadiusExpander | MaxRadiusExpander | GeometrySubTiling_OneCircle | MinStepCount | MaxStepCount | MinStepCountRadius | MaxStepCountRadius | MaxRange`。其中 `SeparateItemsByColor`（@0x156D1D0）**不在 NDF 的 20 个声明属性里**。
- **疑似字段注册函数 @file 0x33C0E0**（与 TCosmeticHaloDesc 的注册函数 @0xA0F820 同型）：按 `(数值, 0, 字段名常量)` + 类型工厂依次注册 20 个名字：ViewVariantDescriptor、World、SceneForCallbacks、MeshMaterialOneCircle、SeparateItemsByColor、MinWidth、MaxWidth、Camera、VisibilityRange、MinZOffset、MaxZOffset、VisibilityRangeAltitudeRelativeSizeMultiplier、MinRadiusExpander、MaxRadiusExpander、GeometrySubTiling_OneCircle、MinStepCount、MaxStepCount、MinStepCountRadius、MaxStepCountRadius、MaxRange。该函数**没有注册 Color**（可能是基类/通用颜色路径）。
  - 类型工厂：SeparateItemsByColor 与 TCosmeticHaloDesc 的 Bool 字段（Progressive/IsFlyer）同一个工厂 0x144860 ⇒ 疑似 **Bool**；Float 族用 0x143C60（同 DefaultRadius）；三个 UInt32 用 0x143BE0；VVD→0x32D4B0、World→0x32D0B0、Camera→0x2E72C0、VisibilityRange/VisAlt→0x32D530、MeshMaterialOneCircle→0x2F0CD0、SceneForCallbacks→0x313830。
  - 字段名前的数值疑似对象内字节偏移：VVD 0x74、World 0x78、MeshMaterial 0x7C、Camera 0x80、SceneForCallbacks 0x84、SeparateItemsByColor 0x88、MaxRange 0x8C、VisibilityRange 0x94、VisAlt 0x98、MinRadiusExpander 0x9C、MaxRadiusExpander 0xA0、MinWidth 0xA4、MaxWidth 0xA8、MinZOffset 0xAC、MaxZOffset 0xB0、GeometrySubTiling 0xB8、MinStepCount 0xBC、MaxStepCount 0xC0、MinStepCountRadius 0xC4、MaxStepCountRadius 0xC8（0x90 空位未注册，疑似 Color/基类；仅推断）。
- **WSD 文本副本旁证**（rd_mod 的 mod 源码 `…/ztz85iia_axis_probe/source/units/Type_85_IIA_CHI.unit.wsd:945–1045`）：3 个 TMetaCircleDrawer 文本块把 6 个 TRAN 字段展开成 `$...` 路径：World=`$/M3D/Scene/DefaultWorld`、SceneForCallbacks=`$/M3D/Scene/JustAfterShadingScene`、Camera=`$/M3D/Scene/CameraPrincipale`、VisibilityRange=`$/GFX/Visibility/AllRanges/Zoom1234`、VisibilityRangeAltitudeRelativeSizeMultiplier=`$/GFX/Visibility/AllRanges/ZoomSelection`、MeshMaterialOneCircle=`$/M3D/Shader/Material_FeedbackSelection_Halo|Highlight`。这是 mod 修改后的文本（材质/某些 leaf 与原版 NDF 不同：select/supply 的材质这里写 Material_FeedbackSelection_Halo，原版是 Scene；颜色恰与原版一致），只作“这些字段是场景命名树路径”的旁证，**不可当原版字符串值**。

## 7. 坑

- **不是单位模块**：不要往 `Units.Modules` 里加；它只是 `TCosmeticHaloDesc.CircleDrawer` 的子对象，加了不会跑。
- **共享面极大**：原地改 #6/#8 会动 1,686 单位；#4 动 1,855（4 个分支，只步兵无 supply）；#10/#12 各动 541（直升机+固定翼）。只改一个单位必须 clone 整链（drawer→operator→template→carrier→descriptor→selector 或整段 Halo selector）。
- **clone 是浅的**：`core/deep_clone.py` 的 12 类白名单不含本类/TCosmeticHaloDesc/VVD/carrier/template；深克隆单位会克隆 TModuleSelector 但其 Default 仍指原链。
- **本类没有半径**：`MaxRange`/`MaxRadiusExpander` 都不是整体缩圈；基准半径在 `TCosmeticHaloDesc.DefaultRadius`。
- **原版有 4 个 MinWidth>MaxWidth**：#4/#6/#10（250>200）、#14（6000>2000）。别按常识纠正；暗示 Min/Max 可能不是简单数值边界。
- **缺省 ≠ 0**：#10/#12 无 Min/MaxZOffset；#4/#6/#10/#14 无 MinRadiusExpander；除 #4 外无 StepCountRadius。复制时保留缺失。
- **#4 的 StepCount 特例**：只有它 Min/MaxStepCountRadius=5000/52000、MaxStepCount=32；把别的 drawer 拿去画大半径仍是 3 步，把 #4 拿去画别半径要同步看阈值。
- **Color 按 B,G,R,A 读**：`(0,232,255,255)` 是金黄不是青色；A=128≈50%。按 RGBA 填会错色，A=0 可能不可见。
- **VVD 是对象引用**：换层要 clone VVD 并改 `RenderLayerName`（TableString，须在 scene.ndfbin 的 TRenderLayer 存在）；不是字符串/TRAN 字段。航空 supply 用的 #4 仍是地面 Selection 层，原版如此。
- **#14/#16 与 VVD #15/#17 都是孤儿对**：改了无影响。要用只能自己 clone 后接上；它们不是“隐藏正在用”。
- **6 个 TRAN 不是 ObjectReference**：不能写 `@ref`；CLI 用 `tran:`。不要用 `TAreaEffect`/`TCriticalEffect_LimitVision` 的 `MaxRange` 语义类比本类。
- **EXE 有 NDF 没有的 `SeparateItemsByColor`**：NDF 严格 schema 不允许加；只能 EXE 补丁/内存研究，不能在 project 里写。
- **工程只导入了 4/6/8**：`data/editor/project.json` 没有 #10/#12/#14/#16；改航空圈要先导入 74525/77148 链。
- 别把 `schema_reference.json` 的 `samples`（`-> TViewVariantDescriptor`、`TRAN DefaultWorld`）当字符串值：VVD 是对象引用，其余是 TRAN 下标。

## 8. 实验规格（全部 not_run，供 lead 统一通道）

| id | 目的 | 做什么 | 判读 |
|---|---|---|---|
| MCD-01 | 颜色字节序/alpha | clone T-34 的 #6：原版 / (0,0,255,255) / (255,255,255,64)，选中对比 | 红=BGRA；蓝=字节序不对；alpha 明显更透明即确认 A |
| MCD-02 | Min/MaxWidth | clone #6：Min=Max=2000 / 250-7000 / 原版，在近中远景比较环厚 | 变粗=线宽；随缩放/悬停时间渐变=插值；无变化→可能与 Progressive 或单位有关 |
| MCD-03 | RadiusExpander + Progressive | #8 高亮原版 / 250-10200→0-0 / Min→0；另把 #6 算子 Progressive 设 True 对照 | 有扩散且设 0 消失=扩散动画端点；Progressive 是前提；注意高亮仍显示仅不扩散 |
| MCD-04 | StepCount/半径阈值/Geometry | clone #4 supply：MaxStepCount 32→3、MinStepCount 3→32、MinStepCountRadius 5000→50000、MaxStepCountRadius 52000→9000、GeometrySubTiling 3→1/6；观察大圈折角 | 出现折角=圆周分段；阈值改变折角出现位置；若只 Geometry 改变则有不同分工 |
| MCD-05 | ZOffset | clone #6 的 Min/MaxZOffset 50/500 → 0/0、5000/10000；平原/斜坡/水面选中；也可给航空 #10 clone 加 50/500 | 浮空/遮挡改变=抬高或 Z 偏置；无差异=微调防 z-fight 或随缩放插值 |
| MCD-06 | 孤儿粗圈 | T-34 highlight 换成 clone #16（宽 6000/15000、RExp 6000/20000）；select 换 clone #14 对照 | 能显示=孤儿仍可用、可直观看 Width/RExp 量级；不显示=有别的依赖 |
| MCD-07 | MaxRange | clone #6 设 5000 / 50000 / 500000，拉远镜头观察消失距离 | 远处消失=绘制距离 cull；一直在=半径 clamp/无可见作用 |
| MCD-08 | TRAN token 语义（低优先/有风险） | clone #6：材质 Scene→Material_FeedbackSelection_Halo；VisibilityRange→CommandZoneManagerProxy；日志/画面观察；仅在可丢弃 mod | 质感/pass 变化=字段生效；崩溃/报错=token 边界，要回滚记录 |

## 9. 未解 / open questions

1. `MinWidth/MaxWidth` 的单位和插值变量（镜头、距离、动画时间、半径？）；为何 #4/#6/#10/#14 Min>Max。
2. `Min/MaxRadiusExpander` 是否只服务 Progressive 高亮扩散；为何 #4/#6/#10/#14 缺 Min 却有 Max=3000；缺省是否等于 0。
3. `Min/MaxZOffset` 是高度抬升、屏幕 Z 偏置还是防 z-fight；为何航空 #10/#12 缺省、#4 是 250→1500。
4. StepCount 与 GeometrySubTiling 的几何模型；`Min/MaxStepCountRadius` 是否按半径 5000→52000 插值 3→32；小半径圈为何 3 段也平滑。
5. `MaxRange=9,000,000` 是绘制距离 cull、半径 clamp 还是安全上限，单位为何。
6. `VisibilityRangeAltitudeRelativeSizeMultiplier='Shader'` 的公式与含义（WSD 写 ZoomSelection）；是否控制高度相关的缩放。
7. World '$' / Camera 'DefaultWorld' / SceneForCallbacks 'M3D' 在运行时解析成什么；为什么 WSD 文本的 Camera/材质/可见性 leaf 与原版不同；'$' 是否根/当前世界。
8. 运行时字段 `SeparateItemsByColor` 的类型/默认值/作用；为何 NDF 没有它。
9. 抽象基类 `TAbstractCircleDrawer` 是否定义 Color 等字段；`TMetaCircleDrawerItem` 与绘制命令（float4/float4x4）的关系。
10. `MeshMaterialOneCircle` 的 Scene / Material_FeedbackSelection_Halo（以及 WSD 的 Highlight）分别解析到哪个材质；select/supply 用 Scene 如何画出白圈。
11. 为什么 #14/#16 是无入边孤儿（旧粗圈配置/跨文件/功能删除？）；接到现有算子能否正常显示。
12. rd_mod EW 把 #4 的 Min/MaxRadiusExpander 置 0、DefaultRadius 改 104000 但 MaxStepCountRadius 仍 52000——若 StepCount 按半径插值会怎样；默认半径换算（÷74.2857 vs ×52）仍需实机。
13. `top=True` 不等于被使用（#14/#16 无入边）；是否存在按对象 ID/其它 NDF 文件的隐式引用，无法从本库证明。

## 10. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案标准）
- `data/reports/schema_reference.json` › TMetaCircleDrawer（objects=7；20 props；fill/samples）
- `data/ndf/everything.ndfbin`（只读全量重算；SHA-256 见页首；class_id=4，126,019 对象引用扫描）
- `data/editor/project.json`（T-34 Halo 链；`$color`、`$tran` 写法；已导入的 tmetacircledrawer_4/6/8）
- `data/modules/deep/TCosmeticHaloDesc.json` + `docs/modules/deep/TCosmeticHaloDesc.md`（batch21：circle_drawers、5 drawer、单位覆盖 1855/1686/1686/541/541）
- `data/modules/deep/TViewVariantDescriptor.json` + `docs/modules/deep/TViewVariantDescriptor.md`（batch18：7 条 drawer→VVD 入边、层名/scene.ndfbin 解析）
- `data/modules/deep/THaloModuleDescriptor.json` + `docs/modules/deep/THaloModuleDescriptor.md`（5 分支 1291/372/262/279/23、整链克隆）
- `archive/shelved/reverse_engineering/re_rtti.txt`:2270、2828–2843、9763–9779（RTTI）
- `WarGame3.exe`（`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，SHA-256 见 §6）只读字节扫描：ASCII 字段名单 @0x156D1A4、注册函数 @0x33C0E0；未启动游戏
- `archive/research/rd_mod-src/development/docs/ELECTRONIC_WARFARE.md`:20–21（EW Mod 实机复用原版 TCosmeticHaloDesc+TMetaCircleDrawer，紫色 104000 半径圈）
- `archive/research/rd_mod-src/development/tools/runtime/electronic_warfare/build_data.py`:42–45、`verify_data.py`:27–29（clone #4、Color=[220,65,190,255]、Min/MaxRadiusExpander=0、DefaultRadius=104000、材质不变断言）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz85iia_axis_probe/source/units/Type_85_IIA_CHI.unit.wsd`:945–1045（同构文本块，TRAN 路径展开/取值旁证）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（通读；`Halo|halo|Circle|circle` 无字段级命中）
- `docs/NDF_DATA_GRAMMAR.md`:54–59、75–80；`docs/UNIT_AUTHORING_GUIDE.md`:221；`docs/UNIT_SCHEMA.md`:417；`docs/modules/03-visual.md`:157–171；`docs/modules/00-overview.md`:38
- Web 搜索 `TMetaCircleDrawer` / `MinStepCountRadius` / `GeometrySubTiling_OneCircle` / `MaxRadiusExpander` / `SeparateItemsByColor`（2026-12-21）：无有效字段语义资料；仅 cr173.com/soft/83311.html（2014 Wargame: AirLand Battle moddingSuite 教程，只有类名，无解释）。https://www.cr173.com/soft/83311.html
