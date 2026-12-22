# TCosmeticHaloDesc · 外观光环描述（脚下圆环算子）（深度档案）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-halodesc` · 状态 **needs_test** · 置信度 **确定**
> （数据 / 计数 / 引用 / 取值分布 = 只读全量重算；EXE 字符串表与 rd_mod 钩子 = 只读静态检查；运行期触发时机、`Progressive` / `IsFlyer` 的精确作用、半径米制换算 = 推测，见 §9）
>
> 机器可读版：[TCosmeticHaloDesc.json](../../../data/modules/deep/TCosmeticHaloDesc.json)。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性，只读解析）+ `data/reports/schema_reference.json` + 本仓库既有深度档案 + 本机 `WarGame3.exe` 只读扫描 + `archive/research/rd_mod-src` 的源码/实机记录 + 社区文章。本次没有启动游戏、没有改 NDF；只在 `%TEMP%` 的 project 副本上跑过离线编辑验证。

## 0. 一句话

**`TCosmeticHaloDesc` 是 `TDepictionTemplate.Operators` 里的「脚下光环算子」**：它按一个命名外观属性（`Property` = `haloSelect` / `haloHighlight` / `haloSupply`）的激活权重，用 `DefaultRadius` 与 `CircleDrawer`（`TMetaCircleDrawer`）画一个圆。全库只有 **12 个实例、14 条 `Operators` 引用、5 个类级模板**（车/舰 3 个算子、步兵 2 个、直升机 3 个、固定翼 3 个、FOB 建筑 3 个，实为 **3/2/3/3/3**）；两条跨类共享算子（`#81203` 车+建筑、`#89831` 直升机+固定翼）让这 12 个对象覆盖 **全部 2,227 个带 Halo 槽的单位**。它只是视觉：模板网格是共用的空文件 `Rien`，没有任何玩法数值。

## 1. 对象图：它在哪

T-34（`Unit_T34_85M #19914`）的完整链：

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
 └ Modules["Halo"] → TModuleSelector #20871            ControllerName=HaloController
      │                                                _ShortDatabaseName=HaloModuleDescriptor
      │                                                Selection=[#34410]  Default=#34422  top=True
      └─ Default → THaloModuleDescriptor #34422
                     └─ Depiction → TTimelyReceiverFactoryCarrier #47332
                          └─ DepictionTemplate → TDepictionTemplate #59025
                               ├─ DepictionAlternatives[1] → TDepictionDescriptor #81200
                               │      SelectorId="high" → mesh #94137 Rien.Ase2NdfBin（空文件，26 模板共享）
                               ├─ Selector → TDebugDepictionSelector #18562
                               └─ Operators[3]
                                    ├─ [0] #81201 TCosmeticHaloDesc  haloSelect    r780   → drawer #6
                                    ├─ [1] #81202 TCosmeticHaloDesc  haloHighlight r780   → drawer #8   Progressive=True
                                    └─ [2] #81203 TCosmeticHaloDesc  haloSupply    r52000 → drawer #4
```

- 5 个类级模板（每个模板上游的 selector / THaloModuleDescriptor / carrier 都是 1:1 且互不相同）：

| 分支 | selector `_ShortDatabaseName` | selector | THaloModuleDescriptor | carrier | template | 单位数 | Operators（按顺序） |
|---|---|---:|---:|---:|---:|---:|---|
| 车/舰（非步兵 AuSol） | `HaloModuleDescriptor` | 20871 | 34422 | 47332 | 59025 | **1,291** | 81201 haloSelect r780 / 81202 haloHighlight r780 / 81203 haloSupply r52000 |
| 步兵 | `InfantryHaloModuleDescriptor` | 20998 | 34544 | 47435 | 59215 | **372** | 81335 haloSelect r520 / 81336 haloHighlight r520 / —（无 supply） |
| 直升机 | `HeliHaloModuleDescriptor` | 30800 | 43701 | 55622 | 74525 | **262** | 89829 haloSelect r1690 / 89830 haloHighlight r1690 / 89831 haloSupply r52000 |
| 固定翼 | `PlaneHaloModuleDescriptor` | 32302 | 45199 | 56842 | 77148 | **279** | 91320 haloSelect r3900 / 91321 haloHighlight r3900 / **89831** haloSupply r52000 |
| FOB 建筑 | `BuildingHaloModuleDescriptor` | 34314 | 47210 | 58910 | 81098 | **23** | 94083 haloSelect r13000 / 94084 haloHighlight r13000 / **81203** haloSupply r52000 |

合计 1,291 + 372 + 262 + 279 + 23 = **2,227**（2,204 个 `TUniteAuSolDescriptor` + 23 个 FOB `TUniteDescriptor`），等于全库全部带 `Halo` 槽的实体。代表性单位：`Unit_T34_85M #19914`、`Unit_2eme_REP #18648`、`Unit_AH1_Cobra #20304`、`Unit_A10_Thunderbolt_II #20557`、`Building_FOB_ANZ #20835`。

- **可见的圈不是 mesh**：5 个模板的 `DepictionAlternatives` 都是共享的 `TDepictionDescriptor #81200` → `TResourceMultiMaterialMesh #94137`（`CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin`，空文件，UsefulnessMask=81920）。改网格不会改变圈。
- **它在 Operators 词表中的位置**：`TDepictionTemplate` 全库 5,175 个，2,606 个带 `Operators`（14,168 条、196 个不同 operator 对象、16 类）。本类占 14 条 / 12 对象 / 5 模板，按条目是最少见的一类（14/14,168 = 0.10%；12/196 = 6.12%；5/2,606 = 0.19%）。

## 2. 全量数据：12 个实例

| id | 分支 / 模板[下标] | Property | DefaultRadius | ≈m（÷74.2857） | Progressive | IsFlyer | CircleDrawer → VV / 层 | 覆盖单位 |
|---:|---|---|---:|---:|---|---|---|---|---:|
| 81201 | 车/舰 #59025[0] | haloSelect | 780 | 10.5 | – | – | #6 → #7 `Calque_SelectionCircles` | 1,291 |
| 81202 | 车/舰 #59025[1] | haloHighlight | 780 | 10.5 | True | – | #8 → #9 `Calque_HighlightCircles` | 1,291 |
| 81203 | 车/舰 #59025[2] + FOB #81098[2] | haloSupply | 52000 | 700 | – | – | #4 → #5 `Calque_SelectionCircles` | **1,314** |
| 81335 | 步兵 #59215[0] | haloSelect | 520 | 7 | – | – | #6 → #7 `Calque_SelectionCircles` | 372 |
| 81336 | 步兵 #59215[1] | haloHighlight | 520 | 7 | True | – | #8 → #9 `Calque_HighlightCircles` | 372 |
| 89829 | 直升机 #74525[0] | haloSelect | 1690 | 22.75 | – | True | #10 → #11 `Calque_SelectionCirclesAvion` | 262 |
| 89830 | 直升机 #74525[1] | haloHighlight | 1690 | 22.75 | True | True | #12 → #13 `Calque_HighlightCirclesAvion` | 262 |
| 89831 | 直升机 #74525[2] + 固定翼 #77148[2] | haloSupply | 52000 | 700 | – | True | #4 → #5 `Calque_SelectionCircles` | **541** |
| 91320 | 固定翼 #77148[0] | haloSelect | 3900 | 52.5 | – | True | #10 → #11 `Calque_SelectionCirclesAvion` | 279 |
| 91321 | 固定翼 #77148[1] | haloHighlight | 3900 | 52.5 | True | True | #12 → #13 `Calque_HighlightCirclesAvion` | 279 |
| 94083 | FOB 建筑 #81098[0] | haloSelect | 13000 | 175 | – | – | #6 → #7 `Calque_SelectionCircles` | 23 |
| 94084 | FOB 建筑 #81098[1] | haloHighlight | 13000 | 175 | True | – | #8 → #9 `Calque_HighlightCircles` | 23 |

> `≈m` 是按项目统一换算 `raw ÷ 74.2857` 顺手算的参考值，不是已验证的实机米数（见 §9）。`–` = 数据里没有这个键（对象上没有任何额外属性）。

### 2.1 分布（全部确认）

- **对象**：12 个，id 81201–94084；`class_id=203`；`top=False`（全部）；无 `ClassNameForDebug` / `_ShortDatabaseName` / `OperatorId`；声明属性之外无字段。
- **声明属性**（5 个，PROP id）：`CircleDrawer`=1211（ObjectReference）、`Property`=1212（TableString）、`DefaultRadius`=1213（Float32）、`Progressive`=1214（Bool）、`IsFlyer`=1266（Bool，后加的）。
- **填充**：CircleDrawer 12/12、Property 12/12、DefaultRadius 12/12、Progressive **5/12**、IsFlyer **5/12**。Bool 只写 True，**全库没有显式 False**。
- **Property**：haloSelect 5（81201、81335、89829、91320、94083）、haloHighlight 5（81202、81336、89830、91321、94084）、haloSupply 2（81203、89831）。STRG 下标 20236 / 20237 / 20238。
- **DefaultRadius**：520 / 780 / 1690 / 3900 / 13000 / 52000，**每个值恰好 2 个对象**，正好是各分支的 select+highlight 一对（supply 恒 52000 的两个对象除外）。
- **Progressive=True**：只落在 5 个 haloHighlight 上（81202、81336、89830、91321、94084）。
- **IsFlyer=True**：只落在直升机+固定翼的 5 个算子（89829、89830、89831、91320、91321）。
- **CircleDrawer**：#4×2、#6×3、#8×3、#10×2、#12×2；没有指向 #14 / #16。
- **14 条引用**：5 个模板、每模板 3/2/3/3/3 条；Operators 内位置 [0]×5、[1]×5、[2]×4。入度：10 个对象 ×1，#81203 与 #89831 各 ×2。
- **邻域**：这 12 个是 TDepictionTemplate.Operators 的 16 个算子类之一；其余 15 类含 TCosmeticTurretOperatorDesc 1,876 条等。本类没有 OperatorId、没有 IdName。

### 2.2 共享与单位覆盖

| 对象 | 覆盖单位 | 备注 |
|---|---:|---|
| #81201 / #81202 | 1,291 各 | 仅车/舰分支 |
| #81203 | 1,314 | 1,291 车/舰 + 23 FOB（跨类共享） |
| #81335 / #81336 | 372 各 | 仅步兵 |
| #89829 / #89830 | 262 各 | 仅直升机 |
| #89831 | 541 | 262 直升机 + 279 固定翼（跨类共享） |
| #91320 / #91321 | 279 各 | 仅固定翼 |
| #94083 / #94084 | 23 各 | 仅 FOB |

- 12 个对象的覆盖数相加 = 6,309 次「算子×单位」；去重后是 2,227 个不同单位。
- **drawer 级覆盖**：#4 = 1,855（81203 + 89831）；#6 = 1,686（81201 + 81335 + 94083）；#8 = 1,686（81202 + 81336 + 94084）；#10 = 541（89829 + 91320）；#12 = 541（89830 + 91321）。
- 入边（全库 126,019 对象递归扫描全部 ObjectReference + List/Map/MapList）：**14 条，全部来自 5 个 `TDepictionTemplate.Operators`**；没有单位、selector、别类对象直接指向它们。出边：**每个算子恰 1 条**，全部是 `CircleDrawer`。

## 3. 五个声明属性逐项

### 3.1 `CircleDrawer`（ObjectReference → `TMetaCircleDrawer`，12/12）

真正执行绘制的「圆绘制器」。颜色、线宽（MinWidth/MaxWidth）、渲染层（ViewVariantDescriptor.RenderLayerName）、材质、Z 偏移、半径扩展、分段步数、MaxRange 都在 drawer 上；本类只决定「什么时候画、多大半径」。schema 类型为 ObjectReference；RTTI 存在 `TAbstractCircleDrawer` 的 refptr property traits（暗示基类），12/12 数据实际都指 `TMetaCircleDrawer`。

全库 7 个 TMetaCircleDrawer，5 个被本类用，2 个（#14/#16）零 halo 入边：

| drawer | VV → 层 | Color（B,G,R,A 读法） | Min/MaxWidth | Min/MaxZOffset | Min/MaxRadiusExpander | 步数（min–max；步长半径） | 材质 | 被算子 | 单位 |
|---:|---|---|---|---|---|---|---|---|---:|
| **4** | #5 `Calque_SelectionCircles` | (0,232,255,255) = 金黄 | 250 / 200 | 250 / 1500 | – / 3000 | 3–32；5000–52000 | Scene | 81203, 89831 | 1,855 |
| **6** | #7 `Calque_SelectionCircles` | (255,255,255,128) = 白 50% | 250 / 200 | 50 / 500 | – / 3000 | 3–3 | Scene | 81201, 81335, 94083 | 1,686 |
| **8** | #9 `Calque_HighlightCircles` | (255,255,255,128) = 白 50% | 250 / 7000 | 50 / 500 | 250 / 10200 | 3–3 | Material_FeedbackSelection_Halo | 81202, 81336, 94084 | 1,686 |
| **10** | #11 `Calque_SelectionCirclesAvion` | (255,255,255,128) = 白 50% | 250 / 200 | – | – / 3000 | 3–3 | Scene | 89829, 91320 | 541 |
| **12** | #13 `Calque_HighlightCirclesAvion` | (255,255,255,128) = 白 50% | 250 / 7000 | – | 250 / 10200 | 3–3 | Material_FeedbackSelection_Halo | 89830, 91321 | 541 |

- 全库 5 个在用 drawer 都有的常量：`GeometrySubTiling_OneCircle=3`、`MinStepCount=3`、`MaxRange=9000000`、`VisibilityRange=JustAfterShadingScene`、`VisibilityRangeAltitudeRelativeSizeMultiplier=Shader`、`Camera=DefaultWorld`、`World=$`、`SceneForCallbacks=M3D`。
- 未用：#14（VV#15 `Calque_SelectionCircles`，宽 6000/2000，MaxRadiusExpander 3000，3 步）、#16（VV#17 `Calque_HighlightCircles`，宽 6000/15000，Min/MaxRadiusExpander 6000/20000，3 步）——没有算子引用它们；**不要把它们当成「缺的飞行 supply」**。
- **Color 字节序**：存 4 字节，按 B,G,R,A 读。supply 的 `(0,232,255,255)` = R255,G232,B0 = 金黄（WSD 写作 `hffffe800`）；rd_mod 把 `[220,65,190,255]` 称紫色（R190,G65,B220）也与此序一致。若按 RGBA 读会误称「青色」。
- 改法：先 clone drawer（共享面见 §7），让克隆算子的 `CircleDrawer` 指过去；换层还须 clone 对应 `TViewVariantDescriptor` 改 `RenderLayerName`（必须是 scene.ndfbin 里已有的 TRenderLayer 名；见 TViewVariantDescriptor 深档）。`MinWidth 250 > MaxWidth 200` 是原版值，含义未证。

### 3.2 `Property`（TableString，12/12）

**它是引擎外观数值属性表的键，不是注释**：引擎按这个键去单位的 appearance 属性表取一个 float 权重，来决定算子是否显示 / 多强。原版值与三种状态一一对应：

| 值 | 个数 | 对象 | 含义（名字 + 旁证，精确触发未测） |
|---|---:|---|---|
| `haloSelect` | 5 | 81201、81335、89829、91320、94083 | 选中状态圈（每个分支的 [0]） |
| `haloHighlight` | 5 | 81202、81336、89830、91321、94084 | 高亮状态圈（[1]；全带 Progressive=True；白 50%、HighlightCircles 层） |
| `haloSupply` | 2 | 81203、89831 | 补给范围圈（[2]；金黄、Calque_SelectionCircles、r52000；与社区「黄圈=补给范围」、DefaultSupplyRange 52000 对齐） |

**新证据：EXE 的 halo 属性名表有 6 个名字，shipped 数据只用 3 个。** 本机 `WarGame3.exe`（30,103,040 字节，只读）里，0xF76350 处函数构造的一张外观属性名表（名字逐个 push 后写入一个哈希表；同一张表里还有 `firing_target`、`unit_was_just_spawned`、`is_ghost` 等）包含：

| 名字 | EXE VA | 名字被 push 的位置 | NDF strings |
|---|---|---|---:|
| `haloHighlight` | 0x19eda08 | 0xf766c7 | 20237 |
| `haloOverHighlight` | 0x19eda18 | 0xf766d4 | — |
| `haloOffset` | 0x19eda2c | 0xf766e6 | — |
| `haloSelect` | 0x19eda38 | 0xf766f8 | 20236 |
| `haloSupply` | 0x19eda44 | 0xf7670a | 20238 |
| `haloHarvest` | 0x19edaa0 | 0xf7679a | — |

→ `haloOverHighlight` / `haloOffset` / `haloHarvest` 是引擎已知的 halo 属性名，但 NDF 无任何对象使用；能否挂到 `Property` 上、各自什么语义，未测。

**rd_mod 的运行时证据**（`archive/research/rd_mod-src/development/tools/runtime/electronic_warfare/halo.h:12-41`）：它把 `active(properties,key,context)`（原函数 0x1495210，在 0xe0ab3e 的调用点替换）改写成：对识别出的私有描述符恒返 `1.0`。识别条件是 `field<unsigned>(descriptor)==0x19c8dc0`（.rdata 中一个函数指针表的首 dword，形态像 vtable；也可能是类型标识）且 `field<float>(descriptor,0x18)==私有半径`。**没有 hook 时，原版 3 个名字由引擎属性表驱动；自造名字（haloIllumination / haloElectronicSuppression）两次改造都同时用 hook 才显示。** 另外 `missile.md:895-920` 记录过 0x1495210 → 0x14839C0 在「空数值属性表」查不到 key 而崩在 149525F（那是 TCosmeticLaunchAction 的上下文，本类未测）。

### 3.3 `DefaultRadius`（Float32，12/12）

圆的基准半径（**世界/内部长度单位，不是米，也不是屏幕像素**）。

- 6 个值各恰好 2 个：`520`（步兵）、`780`（车/舰）、`1690`（直升机）、`3900`（固定翼）、`13000`（FOB）、`52000`（haloSupply）。同分支的 select 与 highlight 相等。
- 运行期：**描述符偏移 +0x18 的 float**。rd_mod 的 `evaluate` 钩子（原函数 0xe0aae0）直接 `field<float>(descriptor,0x18)` 读、按私有半径匹配，并在电子战里复制描述符到栈上临时改这个值（104000×factor）。所以它确实是运行时半径；名称里的 "Default" 是否意味着还有权重/动态缩放未证实。
- **补给圈**：52000 == `TModernWarfareSupplyDescriptor #21.DefaultSupplyRange` (52000.0)（项目换算 ≈700 m）；drawer #4 的颜色是金黄。但这是两套独立对象：改 #21 不会挪圈，改这个圈不会改补给（未实测，但数据上无引用）。
- **换算有争议**：项目统一 `÷74.2857` → 52000≈700 m、780≈10.5 m、520≈7 m、1690≈22.75 m、3900≈52.5 m、13000≈175 m；而 rd_mod 照明/电子战按 `×52` 设（750 m→39000、2000 m→104000），且 rd_mod 实机见过圈。两者差 74.2857/52 ≈ **1.43 倍**，未实测哪个对，别把 ×52 当定论。
- 改大 supply 半径要一起看 drawer #4 的 `MinStepCountRadius 5000 / MaxStepCountRadius 52000 / MaxStepCount 32`；#6/#8/#10/#12 只有 3 步、没有 StepCountRadius；#8/#12 还有 Min/MaxRadiusExpander 250/10200、#6/#10 MaxRadiusExpander 3000。只改默认半径不同步这些值会怎样未测。

### 3.4 `Progressive`（Bool，5/12，全 True）

只出现在 **5 个 haloHighlight**（81202、81336、89830、91321、94084）上；select / supply 的 7 个对象完全没有这个键；全库无显式 False。推测是「高亮圈渐进/脉动/淡入」的动画开关（与「只出现在 highlight」强相关），**精确语义未测**。缺键默认 False 也只是推断。只在 clone 的 highlight 上做删键/False 对照，不要顺手复制到 select/supply。

### 3.5 `IsFlyer`（Bool，5/12，全 True）

只出现在 **直升机 + 固定翼的全部 5 个算子**（89829、89830、89831、91320、91321）上；其余 7 个对象（车/舰、步兵、建筑）没有该键。与 `THaloModuleDescriptor.IsFlyer`（只 #43701 / #45199 为 True）**两层 100% 同步**。

- 推测用于飞行高度 / 飞行层：空中 select/highlight 的 drawer 确实换成了 `Calque_SelectionCirclesAvion` / `Calque_HighlightCirclesAvion`（#10/#12），且没有 Min/MaxZOffset。
- **但 89831（haloSupply，IsFlyer=True）仍用地面 drawer #4**（`Calque_SelectionCircles`，带 ZOffset）。不要为「一致」改它。
- 改飞行/非飞行：必须同时改模块级 `THaloModuleDescriptor.IsFlyer` 与本分支 3 个算子的 IsFlyer；两层各自具体影响什么未测。

## 4. 引用关系（全量）

```
（上游，不是本类入边）
unit.Modules["Halo"] → TModuleSelector → THaloModuleDescriptor → TTimelyReceiverFactoryCarrier → TDepictionTemplate
                                                                                                 └─ Operators[] ──→ TCosmeticHaloDesc ──→ TMetaCircleDrawer ──→ TViewVariantDescriptor ──→ (scene) TRenderLayer
```

- **出边**（12 条，全部 `CircleDrawer`）：81201→6、81202→8、81203→4、81335→6、81336→8、89829→10、89830→12、89831→4、91320→10、91321→12、94083→6、94084→8；分布 #4×2 / #6×3 / #8×3 / #10×2 / #12×2。没有 #14/#16。
- **入边**（14 条，全部 `TDepictionTemplate.Operators`）：#59025[0..2]=81201,81202,81203；#59215[0..1]=81335,81336；#74525[0..2]=89829,89830,89831；#77148[0..2]=91320,91321,89831；#81098[0..2]=94083,94084,81203。入度 10×1 + 2×2。全库没有其它类或字段指向它们。
- **间接**：drawer → VV → 层（#4→VV#5、#6→VV#7、#8→VV#9、#10→VV#11、#12→VV#13）。层名解析在 `scene.ndfbin` 的 `TRenderLayer`（见 TViewVariantDescriptor 深档）。
- **上游单位数**：1,291 / 372 / 262 / 279 / 23（合计 2,227）；5 个 selector 全 top=True、ControllerName=HaloController、共用 Selection filter #34410。
- **禁用入口**：`TDepictionDescriptor.DisabledOperators` 20 个原版名字（Chassis/Tracks/Wheels/tourelle*/chaleur*/radar/physic_effect/fx_deplacement 等）里没有 halo 名；本类也没有 OperatorId。想按 LOD 关 halo 大概只能删 Operators 项或换模板（未测）。

## 5. 怎么用 / 怎么改

### 5.1 认链（T-34）

`/unit` → `Unit_T34_85M` → Halo 行 → `thalomoduledescriptor_34422` → `ttimelyreceiverfactorycarrier_47332` → `tdepictiontemplate_59025` → `tcosmetichalodesc_81201/81202/81203` → `tmetacircledrawer_6/8/4` → `tviewvariantdescriptor_7/9/5`。这些对象都已在 `data/editor/project.json`。

### 5.2 只给一个单位换圈：clone 整条链

12 个算子都是 5 个共享模板的一部分；原位改 #81201 会动 1,291 个单位。最小做法（**已在 %TEMP% 的 project 副本上离线验证**：clone/set/link 后 `check` 0 errors，只剩原有的 2 条 Unset 警告；clone 后 unit 的 selection 仍是 `tmoduleselectorfilter_34410`）：

```powershell
python core\unit_editor.py clone-module tdepictiontemplate_59025 --id g_tpl
python core\unit_editor.py clone-module tcosmetichalodesc_81201 --id g_op   # 要改的 select/highlight/supply 各自 clone
python core\unit_editor.py set g_op DefaultRadius 2000
python core\unit_editor.py set g_tpl Operators refs:g_op,...   # 填克隆后的三个/两个算子引用，保持原顺序
python core\unit_editor.py clone-module ttimelyreceiverfactorycarrier_47332 --id g_car
python core\unit_editor.py set g_car DepictionTemplate @g_tpl
python core\unit_editor.py clone-module thalomoduledescriptor_34422 --id g_halo
python core\unit_editor.py set g_halo Depiction @g_car
python core\unit_editor.py link Unit_T34_85M HaloController g_halo
python core\unit_editor.py check
```

- `link` 只改该单位 modules 中 HaloController 的 `default`，**不动 selection**（仍是共享 filter #34410，已核对）。
- NDF 侧的 selector 包装层（#20871 等）不改也能工作；若要连 selector 一起私有化，需另 clone TModuleSelector 并把 Default 指向 g_halo（未在游戏里测）。
- 克隆是浅的：`core/unit_model.py` 的 `clone_module` 只做 JSON 浅拷贝；`core/deep_clone.py` 的 CLONE_CLASSES 不含 TCosmeticHaloDesc，也不含 THaloModuleDescriptor / TTimelyReceiverFactoryCarrier / TDepictionTemplate / TMetaCircleDrawer / TViewVariantDescriptor → 整单位 deep_clone 不会隔离 halo 链。必须逐层 `set` 重接。

### 5.3 改大小

只动克隆算子的 `DefaultRadius`（float）：同分支 select 与 highlight 取同一值（780 车/舰、520 步兵、1690 直升机、3900 固定翼、13000 建筑）；supply 两个共享算子都 52000。半径只影响显示；只改 `TModernWarfareSupplyDescriptor #21.DefaultSupplyRange` 不会挪圈。改大 supply 半径时把 clone 的 drawer #4 的 MinStepCountRadius/MaxStepCountRadius/MaxStepCount（5000/52000/32）一起看；#6/#8/#10/#12 只有 3 步，无 StepCountRadius，放大后效果未测。

### 5.4 改颜色 / 线宽 / 层

clone 对应 TMetaCircleDrawer（#4/#6/#8/#10/#12），再 `set <clone op> CircleDrawer @new_drawer`。

- Color 在 project JSON 里是 `{"$color":"(B,G,R,A)"}` 字符串，按 BGRA 读：supply #4 (0,232,255,255) = R255/G232/B0 金黄；其余四个 (255,255,255,128) = 白 50%。`/unit` 页面有颜色控件。用 CLI 直接传 JSON 时小心 PowerShell 吃引号：可写临时 Python 脚本调用 `unit_model.Project.set_prop(target, "Color", {"$color": "(0, 0, 255, 255)"})`，或用 `/unit`。
- MinWidth/MaxWidth、MinRadiusExpander/MaxRadiusExpander、Min/MaxStepCount 也在这里改。
- 换渲染层还要 clone TViewVariantDescriptor（#5/#7/#9/#11/#13）改 RenderLayerName（须是 scene.ndfbin 里已有的 TRenderLayer 名）。
- drawer 共享面大：#6、#8 各 3 个算子 / 1,686 单位；#4 2 个算子 / 1,855 单位；#10、#12 各 2 个算子 / 541 单位 → 一律 clone 后再改。

### 5.5 改 Property / Progressive / IsFlyer

- **Property**：原版只 3 个值；EXE 词表另有 haloOverHighlight / haloOffset / haloHarvest（0 个 data 用）。改名 = 换触发通道。自造名字（如 haloIllumination）没有 hook 不会常显：rd_mod 都得配 C++ hook 让 active=1.0。无 hook 的新名字可能返回 0，或崩（0x1495210 查表）。
- **Progressive**：只加在 highlight 克隆上；5/12 全 True。删键/False 对照未测。
- **IsFlyer**：必须与 THaloModuleDescriptor.IsFlyer（仅 #43701/#45199）一起改，且两分支各 3 个算子全体一致；89831 是 IsFlyer=True 但仍用地面 drawer #4。

### 5.6 增删 / 加第 4 个算子

只改 clone 模板的 Operators 列表：删 1 个 → 去掉该类圈；想加就 clone 一个算子对象（可试 haloOverHighlight / haloHarvest）追加。惯例顺序 `[haloSelect, haloHighlight, haloSupply]`。rd_mod 记录：同一外观多个同类 halo 算子只显示最后一个圈（HaloController 一次只发布一个圆），别指望叠层；顺序/优先级未测。DisabledOperators 见 §4（原版无 halo 名）。

### 5.7 不要做

不要把它加到单位 Modules（不是模块，没有 ControllerName）；不要改 5 个模板共用的空网格 #81200/#94137；不要原地改共享 drawer / VV / 算子；不要用 TCosmeticHaloDesc 改补给范围或任何玩法数值。

## 6. 引擎 / 运行时证据

- **rd_mod 131544 钩子**（`electronic_warfare/halo.h:12-41`、`smoke_self/runtime.cpp:1206-1207` 等）：挂点 `evaluate` 原函数 **0xe0aae0**、`active` 原函数 **0x1495210**（调用点 0xe0ab3e 被替换）；`descriptor=self+0x10` 是 TCosmeticHaloDesc 的运行期描述符；`field<unsigned>(descriptor)==0x19c8dc0` 用于识别类型（.rdata 里 0x19c8dc0 起是函数指针表，形态像 vtable）；`field<float>(descriptor,0x18)==私有半径` 用于识别自己 clone 的算子；EW 的 `circle_scale` 会复制描述符到栈上、临时改 +0x18 的半径再调原 evaluate。`active` 对匹配描述符直接 `return 1.0f`，否则调原 0x1495210。
- **由钩子反推语义**：Property 查到的值就是 0x1495210 返回的 float（`missile.md` 记录它是「数值属性表」查询：→0x14839C0，缺 key 崩 149525F）；DefaultRadius 就是 +0x18 的 float；主动把 active 设 1.0 就能让没有引擎状态的私有圈常显。→ 「Property 是触发键」「DefaultRadius 是半径」两点有运行时依据，不是纯名字猜测。
- **rd_mod 归档的实际观察**（不是本轮测试）：
  - 照明（2026-12-10）：clone #81203 + drawer #4，`Property='haloIllumination'`、`DefaultRadius=39000`（750×52）、`MinWidth=MaxWidth=radius`、`Min/MaxRadiusExpander=0`、Color 红低 alpha、挂世界0最小 HaloController 实体；日志称看到红色填充圆面、到期随圆消失、无崩溃。克隆 selector 时 `Selection=[]` 仍能出圈。
  - 「同一外观放入多个同类光环操作器，只看到最后的圆圈，无法靠16个同心圆环填充。改为单个宽圆面后显示正常。」（`logs/2026-12-10-illumination.md:41-45`）
  - 「直接向烟雾实体加入普通 HaloController 两次在模块工厂 0xBB2963 崩溃；烟雾世界没有注册这一控制器」；SmokeApparenceController 计算圆圈但主视图不显示。→ HaloController 需注册在对应世界、一个 controller 只发布一个圆。
  - 电子战：clone #81203 + #4，`Property='haloElectronicSuppression'`、`DefaultRadius=104000`、Color [220,65,190,255]；用户确认紫圈；配同样的 active=1.0 hook。
- **补给单位分布（只读重算）**：带 TModuleModernWarfareSupplyDescriptor 的单位共 **92** = 车/舰 43 + 直升机 26 + FOB 23（全部 23 个 FOB）；步兵 0、固定翼 0（A-10 等 279 个固定翼都无 Supply 模块）。haloSupply 的存在与「有补给单位」在车/舰、直升机、建筑上吻合；固定翼分支的 #89831 是从直升机共享来的例外，是否显示未知。
- **社区**：Intrepid Toad《Logistics》（2021-05-17）原文「The yellow ring around the unit indicates the area that units can receive supplies from.」→ 黄圈 = 可接受补给的范围，与 #4 的金黄、haloSupply r52000 对齐。web search / Mod Toolkit visuals.md 无字段级资料。
- **RTTI**：`TCosmeticHaloDesc`、`TCosmeticHalo`（运行期对象）、`TCosmeticRectHaloDesc` / `TCosmeticRectHalo`（矩形版）；`TAbstractCircleDrawer` / `TMetaCircleDrawerItem`。`everything.ndfbin` 里没有 RectHalo 类/字符串（0 实例）。
- **WSD 结构旁证**：`rd_mod` 的 `Type_85_IIA_CHI.unit.wsd:926-1029` 有同构的三算子 Halo 段（mod 重写副本，drawer/材质/颜色不全同，只作结构旁证）。
- **补丁工具**：WRG-Patcher 的 `GraphEquivalence.h:81-117` CopySafe 白名单含 TCosmeticHaloDesc、TMetaCircleDrawer、TViewVariantDescriptor（与 THaloModuleDescriptor / TTimelyReceiverFactoryCarrier / TDepictionTemplate 等一起）→ 复制这类对象在其工具里是「安全」。

## 7. 坑 / 共享清单

1. **12 个全在用、覆盖极广**：#81201/#81202 各 1,291；#81203 1,314；#81335/#81336 各 372；#89829/#89830 各 262；#89831 541；#91320/#91321 各 279；#94083/#94084 各 23。原位改任何一级都波及其分支；单个单位必须 clone 整链。
2. **drawer 共享**：#6/#8 各 3 个算子、1,686 单位；#4 2 个算子、1,855；#10/#12 各 2 个、541。只 clone 算子不 clone drawer，改颜色会打中同分支全部 select（或 highlight/supply）。
3. **clone 是浅的**：`clone_module` 仅 JSON 浅拷贝；`deep_clone.CLONE_CLASSES` 不含本类及 halo 链的 6 个类 → 深克隆单位不隔离 halo。
4. **不是每个模板 3 个算子**：3/2/3/3/3；步兵无 supply；建筑 supply = 车/舰 #81203；固定翼 supply = 直升机 #89831。旧浅档 03-visual.md 只按 T-34 写了 3 个，不能推广。
5. **Property 不是注释**：原版只 3 个；EXE 另有 3 个未用 halo 名；自造名需要运行时 hook（rd_mod 两例）。
6. **DefaultRadius 不是米**：÷74.2857 vs ×52 有 1.43 倍争议（见 §3.3 / §9）。
7. **52000 与补给**：与 #21.DefaultSupplyRange 数值相同但对象独立；改补给范围不动圈，改圈不动补给（预期）。
8. **haloSupply 不证明该分支有补给单位**：Supply 单位 92（车 43 / 直升机 26 / FOB 23）；步兵 0、固定翼 0，但固定翼有 #89831。
9. **半径改大要看 drawer 上限**：#4 有 5000 / 52000 / 32 步；其余仅 3 步；#8/#12 Min/MaxRadiusExpander 250/10200。
10. **Bool 稀疏**：只有 True，无显式 False；缺键=默认 False（推断）。别给 select/supply 复制 Progressive；别只改一层 IsFlyer。
11. **IsFlyer 的例外**：89831 IsFlyer=True 仍用地面 drawer #4（带 ZOffset、Calque_SelectionCircles）。
12. **一个 HaloController 只发布一个圆**：rd_mod 见多个同类算子只显示最后一个；原版 3 个是不同 Property 状态切换，不是叠 3 个环。
13. **不能靠 DisabledOperators 禁 halo**（20 个原版名字里没有 halo；无 OperatorId；未测）。
14. **圈不是 mesh**：#81200→#94137 Rien 空文件（26 模板共享）；别为了调圈改它。
15. **无 debug 名、top=False**：内嵌算子；project 键 `tcosmetichalodesc_<id>`。drawer #14/#16 是零入边的未用配置，别当隐藏分支。
16. **rd_mod EW 钩子按帧改半径**：运行期半径可动态（104000×factor）；纯 NDF 改 DefaultRadius 只改默认值，原版是否另有动态缩放未测。

## 8. 测试规格（全部 `not_run`；由 lead 的统一测试通道执行）

| id | 测什么 | 预期 / 判据 |
|---|---|---|
| CHD-01 | 三 Property 分工：clone T-34 全链，分别删 supply / highlight / select 后选中、悬停、补给对照 | 三圈分别对应 Select/Highlight/Supply；删掉的那类消失 |
| CHD-02 | 半径：clone T-34，select 780→2000（highlight 同步）；测 supply 52000 圈实际米数 | 克隆体选中圈变大；用已知间距判定 ÷74.2857 还是 ×52 |
| CHD-03 | Progressive：highlight 克隆 True / 删键 / False；select 加 True | True 有渐进/脉动；否则另解 |
| CHD-04 | IsFlyer 两层：直升机删算子 IsFlyer / 删模块 IsFlyer；T-34 两层设 True | 缺一层是否不显示/错层；两层分工 |
| CHD-05 | Property 改名：haloTest（无 hook）/ haloOverHighlight / haloOffset / haloHarvest / haloSelect 对照 | 未用名能否成为第 4 种可用通道；无 hook 自造名是否失败/崩 |
| CHD-06 | drawer：clone #6 改 Color BGRA 红/蓝、MinWidth=MaxWidth=600；VV 换 Calque_HighlightCircles | 验证 BGRA 序、宽度、换层；层不存在时是否不画 |
| CHD-07 | 多算子覆盖：两个同 Property 的 haloSelect；select+highlight 同时激活；对调顺序 | 同 Property 后者覆盖；不同 Property 的优先级/顺序 |
| CHD-08 | 增删算子：删 supply；加第 4 个（haloOverHighlight/haloHarvest）；DisabledOperators 填 halo 名 | 各圈是否消失/出现；DisabledOperators 是否可按名禁 |
| CHD-09 | haloSupply 触发：补给车 Stalwart vs T-34；步兵模板加 81203 克隆；A-10 的 89831 | 黄圈何时、围绕谁出现；固定翼的 89831 是否显示 |
| CHD-10 | 规则解耦：改 #21/SupplyDescriptor 范围看圈；只改 #81203 半径 52000→26000 看实际补给距离 | 圈与补给距离互不影响（两套独立对象）；700 m 口径 |
| CHD-11 | rd_mod 填充圆面配方复现（需 runtime hook）：单算子宽圆盘 39000、active=1.0 | 复现红半透明盘 / 到期消失；确认自定义 Property 需 hook |

完整「what / result」见 [TCosmeticHaloDesc.json](../../../data/modules/deep/TCosmeticHaloDesc.json) 的 `tests`。

## 9. 未解 / 待测（open questions）

1. **触发时机**：haloSelect / haloHighlight / haloSupply 各自由哪个系统、何时置位？疑似「被选中 / 悬停高亮 / 补给显示」，但引擎里没找到 publisher，也没有实机验证。
2. **EXE 里三个未用名字**：haloOverHighlight / haloOffset / haloHarvest 是什么、能否当 Property 值、对应 3 种什么状态？
3. **Progressive 语义**：淡入、脉动、半径扩张、权重 ramp？缺键/False 怎样？引擎在哪个函数读它？
4. **IsFlyer**：算子层到底改变什么（层？高度偏移？尺寸缩放）？为什么模块层与算子层都要存？为什么 89831 用地面 drawer #4？
5. **DefaultRadius 换算**：÷74.2857（700 m）还是 ×52（1000 m）？「Default」是否暗示还有动态值（EW hook 确实按帧改半径）？
6. **active 的 float**：0..1 权重（alpha？半径倍数？Progressive 进度？）还是开关？中间值下怎样？
7. **自定义 Property 无 hook 的行为**：返回 0（不显示）还是崩？引擎是否只认 EXE 的 6 个名字（而不是任意字符串）？
8. **3 个算子的优先级**：select 与 highlight 同时有值时，是 Operators 顺序后者覆盖，还是取最大 active？删掉前面的会不会改变后者？
9. **固定翼的 haloSupply**：固定翼 279 个都无 Supply 模块；飞机在机场/未被选中等条件下会显示吗？为什么步兵模板没有 haloSupply（数据上步兵没有补给单位，但只是相关性）？
10. **DisabledOperators 能否按 Property 名禁 halo**？（原版 20 个名字无 halo，本类无 OperatorId；未测）
11. **drawer 的半径相关参数**（#4 的 5000/52000/32 步；其余 3 步；#8/#12 的 RadiusExpander 10200；MinWidth 250 > MaxWidth 200）如何与 DefaultRadius 配合？调大时哪些必须同步？
12. **未用的 drawer #14/#16**（宽度 6000/2000、6000/15000）是备用还是残留？是否被代码按 id 取用？
13. **矩形版**：RTTI 有 TCosmeticRectHaloDesc / TCosmeticRectHalo（+ TAbstractCircleDrawer / TMetaCircleDrawerItem），everything.ndfbin 0 个 RectHalo 实例；是否存在于其它 NDF/旧版本？CircleDrawer 是否能填 TMetaCircleDrawer 外的 TAbstractCircleDrawer 子类？
14. **纯视觉确认**：有无模拟代码读 DefaultRadius（拾取半径、补给判定等）？目前只有旁证（rd_mod 用它当纯视觉），无反证测试。
15. **top**：12 个算子全 top=False，而 5 个 selector / 5 个 carrier / 7 个 drawer 是 top=True；top 对加载/保存/复制的影响未测。

## 10. 来源

- `docs/modules/DEEP_PLAN.md §2`；`data/reports/schema_reference.json` → TCosmeticHaloDesc / TMetaCircleDrawer / TDepictionTemplate / THaloModuleDescriptor / TViewVariantDescriptor / TModuleModernWarfareSupplyDescriptor
- `data/ndf/everything.ndfbin` 只读全量重算（`core/ndf.py`：126,019 objects / 375 classes / 1,996 properties；%TEMP% 统计脚本）
- `docs/modules/03-visual.md:14,44-45,157-171`；`docs/modules/00-overview.md:38,66`；`docs/UNIT_SCHEMA.md:392`；`docs/UNIT_AUTHORING_GUIDE.md:221,244,353`；`docs/NDF_DATA_GRAMMAR.md:254`
- `docs/modules/deep/THaloModuleDescriptor.json` / `.md`；`TViewVariantDescriptor.json` / `.md`；`TDepictionTemplate.json` / `.md`；`TTimelyReceiverFactoryCarrier.json` / `.md`；`TModuleModernWarfareSupplyDescriptor.json` / `.md`
- `archive/research/rd_mod-src/development/tools/runtime/electronic_warfare/halo.h:12-41`；`.../electronic_warfare/build_data.py:41-49`；`.../illumination/build_data.py:45-59`；`.../smoke_self/runtime.cpp:1206-1207`
- `archive/research/rd_mod-src/development/docs/ILLUMINATION.md:16-20,43-53`；`.../logs/2026-12-10-illumination.md:27-45`；`.../docs/ELECTRONIC_WARFARE.md:20-21`；`archive/research/rd_mod-src/missile.md:895-920`
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd:926-1029`
- `archive/shelved/reverse_engineering/re_rtti.txt:9774-9775, 9797-9798`；`archive/shelved/tools_legacy/re_pe.py` / `re_query.py` + 本机 `WarGame3.exe` 只读扫描（6 个 halo 属性名；`archive/shelved/reverse_engineering/re_xrefs.pkl`）
- `archive/research/WRG-Patcher-src/src/ndf/classification/GraphEquivalence.h:81-117`（CopySafe）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（41 行；查过，无 Halo/圆环内容）
- `data/editor/project.json`（T-34 halo 子图）；`core/unit_editor.py`；`core/unit_model.py:148,232,359`；`core/deep_clone.py`
- https://intrepidtoad.com/pijove/articles/Logistics.html（Intrepid Toad《Logistics》，2021-05-17；本次 web_fetch 成功）
- web_search：TCosmeticHaloDesc / haloSelect haloHighlight Wargame / Wargame Red Dragon haloSupply halo circle modding（无字段级公开资料）
