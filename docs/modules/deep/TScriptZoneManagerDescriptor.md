# TScriptZoneManagerDescriptor · 脚本区域管理器描述符（TWorldInterface / ScriptZoneManagerProxy）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-scriptzone` · 状态 **needs_test** · 置信度 **推测**
> 机器可读版：[`data/modules/deep/TScriptZoneManagerDescriptor.json`](../../../data/modules/deep/TScriptZoneManagerDescriptor.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / SHA-256 `6B829A65…9DC2C8` / 126,019 对象 / 375 类 / 1,996 属性）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（只读）。**未启动游戏、未改 NDF；tests 全部 not_run。**

## 0. 一句话

**TScriptZoneManagerDescriptor 是 `TWorldInterface #115030.ScriptZoneManagerDescriptor` 指向的第三套（脚本区）ZoneManager 描述符 #115036**：11 个字段 = 基类 2 个（区域叠层、场景代理）+ 自有 9 个（CommandPoint 3D 计时标签、唯一一条增援位置路径、陆/海/空 3 个文本标签、1 个 Size 与 3 个 Offset）。它没有指挥/部署兄弟的 `AreaBlockedZoneEffect` 与空中/海上/敌方路径字段；共享 35 个下游对象。全库 1 实例，`TWorldInterface` 全局链，T-34 等全部单位不可达。

| 问题 | 结论 |
|---|---|
| 它是什么 | 脚本区的 ZoneManagerDescriptor；`TWorldInterface #115030.ScriptZoneManagerDescriptor → #115036`，**不是** GamePhaseManager 那一套 |
| 实例 / 属性 | **1** / **11**（class idx **303**，prop id 1665–1675，全部 1/1 填充）；offset 17,383,270，top=True |
| 谁引用它 | **1 条入边**：#115030.ScriptZoneManagerDescriptor（prop 1652）；反向闭包 2（#115036,#115030） |
| 它引用谁 | 6 条 ObjectReference（#18580、#115041、#18583、#115042–#115044）+ 1 条 IMPR（`$/M3D/Scene/ScriptZoneManagerProxy`）+ 4 个 Float32（25000、5000×3） |
| 闭包 | 40 对象 / 19 类；与 #18574 交 35、与 #18575 交 35、与 #115030 的 18,364 闭包为子集；与 T-34 交 0；#18574∩#18575=43 |
| 与兄弟的差别 | 少 `AreaBlockedZoneEffect`（command 独有）、少 4 条路径字段（Aerial/EnemyAerial/Maritime/EnemyMaritime）及三个多余 Size；**只有 1 个 Size**；4 个标签槽与 4 个共享 label 完全一致 |
| 共享 | #18580=3 入边、#18583=3、4 个 label 各 3；本类 4 个 wrapper #115041–#115044 各 1（私有）；下游 #18607=4、#18611=3、#18610=6、#18548=47… |
| 最大坑 | ① E-001：全部 `0x09+0xAAAAAAAA` 是 IMPR，不是 TRAN；② C++ 是 TSingleton，`0xbe4cb0` 直接用单例指针、不读 #115030 字段，clone+重指可能无效；③ 共享对象必须先 clone |

## 1. 全量数据画像

### 1.1 类声明

- `TScriptZoneManagerDescriptor`：class index **303**，**1** 个实例 **#115036**，**11** 个声明属性（prop id **1665–1675**，全部 used=1/total=1/fill=1.0）。
- `data/reports/schema_reference.json:25129–25276`：objects 1、11 个 prop，全部 fill 1.0；`docs/UNIT_SCHEMA.md:594`：1 实例 / 11 属性；`data/schema/unit_schema/class_schema_all.json`：objects 1 / property_count 11。
- 唯一对象 **无** `ClassNameForDebug`、**无** `_ShortDatabaseName`、**无** EXPR 名；**无** 第 12 个属性（严格 schema）。
- top=True（在 TOPO 列表内）但被 #115030 引用——**top 不代表未用**。
- ⚠️ `schema_reference.json` 的 `props` 数组按字母序排列（Air 在 Land 前），不是声明顺序；类内声明顺序以 `n.properties`（1665→1675）与 EXE 偏移 0x24→0x44 为准。

### 1.2 11 个声明属性（按声明顺序）

| # | 属性（prop id） | 类型 | EXE offset | #115036 的值 / 目标 | 一句话 |
|---:|---|---|---:|---|---|
| 1 | `AreaDefaultEffect` (1665) | ObjectReference | 0x0C（基类） | → TAreaEffect **#18580**（MeshMaterial=IMPR[56] `$/M3D/Shader/Material_AreaFill_Deploiement`） | 脚本区域默认叠层，3 管理器共享 |
| 2 | `AreaManagerProxy` (1666) | TransTableReference（实为 **IMPR**；C++ `refptr<TAreaManagerProxy>`） | 0x10（基类） | raw 277 → **IMPR[277] `$/M3D/Scene/ScriptZoneManagerProxy`** | 场景区域代理；不是 TRAN 名字 |
| 3 | `CommandPointFeedbackDescriptor` (1667) | ObjectReference | 0x24 | → TGfxDescriptorRuseChrono **#115041** → #18595 | CommandPoint 3D 计时标签 |
| 4 | `ReinforcementLocationFeedbackDescriptor` (1668) | ObjectReference | 0x28 | → TGfxDescriptorPath **#18583** GfxReinforcementLocation | 本类唯一路径/箭头 |
| 5 | `ReinforcementLocationFeedbackSize` (1669) | Float32 | 0x2C | **25000.0** | 尺寸参量（消费者未定位） |
| 6 | `ReinforcementTextLandFeedbackDescriptor` (1670) | ObjectReference | 0x30 | → TGfxDescriptorRuseChrono **#115042** → #18601 | 陆上文本标签 |
| 7 | `ReinforcementTextSeaFeedbackDescriptor` (1671) | ObjectReference | 0x34 | → TGfxDescriptorRuseChrono **#115043** → #18602 | 海上文本标签 |
| 8 | `ReinforcementTextAirFeedbackDescriptor` (1672) | ObjectReference | 0x38 | → TGfxDescriptorRuseChrono **#115044** → #18603 | 空中文本标签 |
| 9 | `ReinforcementTextLandOffset` (1673) | Float32 | 0x3C | **5000.0** | Land 文本偏移（消费者未定位） |
| 10 | `ReinforcementTextSeaOffset` (1674) | Float32 | 0x40 | **5000.0** | Sea 文本偏移（消费者未定位） |
| 11 | `ReinforcementTextAirOffset` (1675) | Float32 | 0x44 | **5000.0** | Air 文本偏移（消费者未定位） |

- 合计：**6 ObjectReference + 1 IMPR + 4 Float32 = 11**；0 空值。
- 直接目标类 idx：#18580=11（TAreaEffect）；#18583=46（TGfxDescriptorPath）；#115041–#115044=68（TGfxDescriptorRuseChrono）；4 个 label=69（TRuseChronoLabelDescriptor）。
- 4 个 Float32 只有两个值：25000.0（1 个）与 5000.0（3 个）。这 4 个是本对象自己的标量。

### 1.3 入口与兄弟

```text
TWorldInterface #115030（top=True，0 入边，17 字段）
  └ ScriptZoneManagerDescriptor → TScriptZoneManagerDescriptor #115036   ← 本类（唯一实例）

TGamePhaseManagerDescriptor #18571（另一棵根）
  ├ #18572 TWargameGamePhaseDescriptor (GamePhaseType=2, Command)
  │   └ ZoneManagerDescriptor → TCommandementZoneManagerDescriptor #18574 (20 字段，闭包 49)
  └ #18573 TDeploiementGamePhaseDescriptor (GamePhaseType=1, Deploiement)
      └ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575 (19 字段，闭包 48)
```

- `TWorldInterface #115030` 的 17 字段：World3D、HelperVisibility、Damage、AcknowHQ、DeadUnit、PositionEventsManager、VisibilityRangeZooms、PlayEventMessageSounds、SoundAndMusicSwitchDescriptor、PathDrawingManager、FeedbackTextManager、SelectionFeedbackManager、ProductionFeedbackManager、**ScriptZoneManagerDescriptor**、HudSoundManager、GfxPorteurUnderCursor、GfxAffichageInfoCurseur。
- 三个 ZoneManager **互不引用**。本类与 #18574/#18575 没有直接 NDF 边，只共享 35 个下游对象（见 §1.4）。
- `TStrategicMapZoneManagerDescriptor_MW #115089` 是另一套 4 字段对象（不是本类）。

### 1.4 闭包、共享与入边

- **入边（全库递归扫 ObjectReference/List/MapList/Map）**：指向 #115036 的 ObjectReference 只有 **1 条**：#115030.ScriptZoneManagerDescriptor。反向闭包 = {115036, 115030} = **2**。
- **前向闭包（递归全部容器，含自身）= 40 个对象**，19 类：
  - TScriptZoneManagerDescriptor 1、TGfxDescriptorRuseChrono 4、TRuseChronoLabelDescriptor 4、TAreaEffect 1、TGfxDescriptorPath 1、TViewVariantDescriptor 1；
  - TTextStyle 5、TParagraphStyle 2、TLabelTransformationComposition 2、TLabelTransformVerticalQuantizedOrientation 1、TLabelTransformPostTranslateForArea 1、TTextFormatScript 1、TTFSCommand_StyleChange 2、TTFSCommand_UISymbol 5、TUIResourceTexture 5；
  - TGFxInstanceDirectRenderHandler 1、TResourceTexture 1、TPathAndArrowSizeMultiplierHelper 1、THelperVisibility 1。
  - 对象 id（升序）：`18548, 18550, 18551, 18559, 18580, 18583, 18595, 18596, 18601–18627, 115036, 115041–115044`。
- **闭包交叉**：`#115036=40`、`#18574=49`、`#18575=48`、`#18571=61`、`#115030=18,364`。`#115036∩#18574=35`、`#115036∩#18575=35`、`#115036∩#115030=40`（子集）、`#18574∩#18575=43`；`#115036∩T-34 #19914(295)=0`。
  - 本类独有 5 个：**#115036, #115041, #115042, #115043, #115044**。
  - #18574 独有（相对本类）14 个：#18574, #18581, #18582, #18584–#18587, #18588–#18590, #18597–#18600。
  - #18575 独有 13 个：#18575, #18584–#18587, #18591–#18594, #18597–#18600。
- **共享下游入度（全库）**：#18580=3（#18574/#18575/#115036 的 AreaDefaultEffect）；#18583=3；#18595=3、#18601=3、#18602=3、#18603=3；#18596=1（只被 #18583）；再往下 #18607=4、#18611=3、#18610=6、#18609=3、#18613=2、#18605=2、#18548=47、#18550=15、#18551=17、#18559=5。
- **本类私有**：4 个 wrapper #115041–#115044 各入边 1；它们不是共享对象，但目标 label 共享。

## 2. ⚠️ E-001 校正：本类及整个闭包的 `TransTableReference` 全是 IMPR，不是 TRAN

`core/ndf.py` 把 `T_TRANSTABLE (0xAAAAAAAA)` 当作普通 TRAN，但本类 39 个此类属性的原始编码前 4 字节全是 `09 00 00 00` + `aa aa aa aa`（`0x09 Reference + 0xAAAAAAAA`），按 `DEEP_ERRATA E-001` 是 **IMPR import slot**。正确读法是解析 `IMPR` 树（328 个 slot；`core/ndf.py` 不解析，本轮用 `token,slot,count` 的 ReferenceTree 解析）。因此：

| 对象.字段 | raw | 旧 `n.trans[raw]` 显示（**错**） | 正确 IMPR 路径 |
|---|---:|---|---|
| **#115036.AreaManagerProxy** | 277 | `SFX_Tir_CanonAP_5_Instant_01` | **`$/M3D/Scene/ScriptZoneManagerProxy`** |
| #18580.MeshMaterial | 56 | `Everything` | `$/M3D/Shader/Material_AreaFill_Deploiement` |
| #18581.MeshMaterial（command 独有） | 57 | `FX_Fumigene` | `$/M3D/Shader/Material_AreaFill_zonebloquee` |
| #18583.Material | 49 | `Zoom34_Infanterie_Low` | `$/M3D/Shader/MaterialBezierLine_Bichrome` |
| #18583.VisibilityRange | 58 | `CommandZoneManagerProxy` | `$/GFX/Visibility/AllRanges/Zoom12bis` |
| #18583.OpacityControlByFloat | 59 | `Material_AreaFill_Deploiement` | `$/M3D/Shader/AreaFillOpacity` |
| #18548.Scene | 1 | `M3D` | `$/M3D/Scene/JustAfterShadingScene` |
| #18595.UI3DLayer | 61 | `Zoom12bis` | `$/UserInterface/UI3DLayer_Wargame` |
| #18595.TextTypefaceName | 62 | `AreaFillOpacity` | `$/M3D/Typefaces/Typeface3D_Title_CompensatePostProcess` |
| #18595.TextTypefaceTimer | 63 | `MaterialBezierLine_BichromeStrided` | `$/M3D/Typefaces/Typeface3D_TitleMono_CompensatePostProcess` |
| #18595.VisibilityRange | 64 | `UI3DLayer_Wargame` | `$/GFX/Visibility/AllRanges/Zoom123` |
| #18601–3.VisibilityRange | 58 | `CommandZoneManagerProxy` | `$/GFX/Visibility/AllRanges/Zoom12bis` |
| #18601–3.UI3DLayer / Typefaces | 61/62/63 | 同上 | 同 #18595（`UI3DLayer_Wargame` / 两个 Typeface3D） |
| #18601–3 / #18595.OpacityControlByFloat | 59 | `Material_AreaFill_Deploiement` | `$/M3D/Shader/AreaFillOpacity` |
| #18559.World | 0 | `$` | `$/M3D/Scene/DefaultWorld` |
| #18559.Camera | 3 | `DefaultWorld` | `$/M3D/Scene/CameraPrincipale` |
| #18559.RangeList | 53 | `UILayer_3D_Label` | `$/GFX/Visibility/AllRanges` |
| #18596.RenderLayerName | — | TableString | `Calque_Fleche_GD`（TableString，不受影响） |
| #18612.Camera | 3 | `DefaultWorld` | `$/M3D/Scene/CameraPrincipale` |
| #18615–20.ShaderDescriptor | 65 | `Typefaces` | `$/M3D/Shader/MaterialInterface2D_Blend` |
| #18624–27.AsynchronousTextureSourceCarac | 66 | `Typeface3D_Title_CompensatePostProcess` | `$/M3D/Divers/TextureSourceCaracChooser/TextureType_TextureAnimationUnitIcone_Asynchrone` |

**兄弟旧档也需按 E-001 更正**（本轮只写本类，未改别的文件）：

- #18574.AreaManagerProxy raw **55** → IMPR[55] = **`$/M3D/Scene/CommandZoneManagerProxy`**（旧档写 TRAN[55] `WorldFloorForIAProxy`，错）。
- #18575.AreaManagerProxy raw **55** → 同上 `$/M3D/Scene/CommandZoneManagerProxy`（旧档错）。
- #115089.AreaManagerProxy raw **292** → IMPR[292] = **`$/M3D/Scene/CampagneDynamiqueZoneManagerProxy`**（旧档写 `Zoom234`，错）。
- `$/M3D/Scene/WorldFloorForIAProxy` 确实存在（IMPR[52]），但**不是**这几个 ZoneManager 的 AreaManagerProxy 值。

> **后果**：`AreaManagerProxy` 的语义不再神秘——它按 IMPR 路径解析成场景里的 **TAreaManagerProxy** 对象（`$/M3D/Scene/ScriptZoneManagerProxy`），见 §4.3。它也不是普通字符串/整数 token。其余共享节点的路径（`Material_AreaFill_Deploiement`、`Zoom12bis`、`UI3DLayer_Wargame`、`AreaFillOpacity`…）现在都与字段名自然吻合。

## 3. 字段分组讲清

### 3.1 AreaDefaultEffect（＋0x0C）与 AreaManagerProxy（＋0x10）

- **AreaDefaultEffect → TAreaEffect #18580**。TAreaEffect 只有 `MeshMaterial` 一列，值是 IMPR[56] `$/M3D/Shader/Material_AreaFill_Deploiement`。它是基类 TZoneManagerDescriptor 的字段（EXE 字段注册 @0xbb97f0，helper 0xbaf080），三个管理器共用（入边 3）。本档**没有**在 TScriptZoneManager 的直接代码里找到读取它的指令；字段语义依据 = 名字 + 三个管理器共享 + 兄弟类的运行期消费（0xBC6A80/0xBD1950 等）。
- **AreaManagerProxy → refptr\<TAreaManagerProxy\>（＋0x10）**。字段 helper 0x9a50f0 的 trait RTTI 名是 `TPropertyFastAndDumbReadWriteField<refptr<TAreaManagerProxy>>`（不是 string/TProperty 数值）。NDF 里它是 IMPR[277] `$/M3D/Scene/ScriptZoneManagerProxy`；运行时 CreateManager 把它交给 TAreaManagerClient（详见 §4.3）。**这是本类唯一有明确消费者证据的字段。**
- 本类**没有** `AreaBlockedZoneEffect`（那是 #18574 独有，+0x14）。

### 3.2 4 个 RuseChrono 槽 → 4 个共享 label

| 本类字段 | 本类私有 wrapper | 指向的共享 label | label 字段数 | label 入边 |
|---|---|---|---:|---:|
| `CommandPointFeedbackDescriptor` | #115041（1 字段） | #18595 | 12 | 3 |
| `ReinforcementTextLandFeedbackDescriptor` | #115042 | #18601 | 11 | 3 |
| `ReinforcementTextSeaFeedbackDescriptor` | #115043 | #18602 | 11 | 3 |
| `ReinforcementTextAirFeedbackDescriptor` | #115044 | #18603 | 11 | 3 |

- 4 个 wrapper 都只有 `RuseChronoLabelDescriptor` 一列；它们各自**只被本类引用**（入边 1）。
- **#18595（CommandPoint）** 是唯一有 `TFSName→#18608` 的 label。`#18595` 12 字段（按 IMPR 校正后的值）：
  - `UI3DLayer` IMPR[61] `$/UserInterface/UI3DLayer_Wargame`；`TextTypefaceName` IMPR[62] `…/Typeface3D_Title_CompensatePostProcess`；`TextTypefaceTimer` IMPR[63] `…/Typeface3D_TitleMono_CompensatePostProcess`；`VisibilityRange` IMPR[64] `$/GFX/Visibility/AllRanges/Zoom123`；`OpacityControlByFloat` IMPR[59] `$/M3D/Shader/AreaFillOpacity`；
  - `LabelReferentiel→#18604`（`RuseChronoLabelReferentiel`，Transformations=[#18612, #18613]）；`ParagraphStyleName/Timer→#18605`（VerticalAlignment 1）；`TextStyleName→#18606`（FontSize 35000，黄 (255,255,117,255)）；`TextStyleTimer→#18607`（FontSize 40000，alpha 0/8/8）；`TFSName→#18608`；`FadeDuration=0.5`。
  - `#18608.Commands` 7 项：default / command / DLC2_NOBODY / DLC2_NATO / DLC2_PACT / DLC2_NATO_OPFOR / DLC2_PACT_OPFOR。
- **#18601/#18602/#18603** 都是 11 字段且**逐值相同**（没有 TFSName）：`LabelReferentiel→#18609`（`ReinforcementTextReferentiel`，Transformations=[#18613]）；`ParagraphStyleName/Timer→#18610`（VerticalAlignment 4）；`TextStyleName→#18611`（16000，黄）；`TextStyleTimer→#18607`（40000，alpha 0/8/8，4 入边共享）；`VisibilityRange` IMPR[58] `$/GFX/Visibility/AllRanges/Zoom12bis`；其余 IMPR 同上。
- 变换：#18604 的 `Transformations[0]=#18612`（TLabelTransformVerticalQuantizedOrientation：Camera IMPR[3] CameraPrincipale、IsLabelHorizontal True、4.0/1.4/0.5），`Transformations[1]=#18613`（TLabelTransformPostTranslateForArea，`_ShortDatabaseName=LabelTranslateForArea`）；#18609 只有 `[#18613]`。
- 因此：**四个槽位引用的是三个管理器共享的 label**。要只改脚本区外观，必须 clone wrapper→label→要改的下游，再改 #115036 字段；只 clone wrapper 没用。

### 3.3 唯一路径 ReinforcementLocationFeedbackDescriptor（＋0x28）

- **#18583 TGfxDescriptorPath**（16 字段，top=True，入边 3）。`_ShortDatabaseName=GfxReinforcementLocation`，`Color=(0,255,0,1)`，`Width=1500`，`ArrowLength=2500`，`ArrowWidth=2500`，`EndPathShapeMode=2`，`PlaqueSurLeSol=True`，`AngularPrecision=20`，`VertexCountPerSection=3`。
- 下游：`ViewVariantDescriptor→#18596`（`RenderLayerName=Calque_Fleche_GD`）；`Texture→#18550`（UsefulnessMask 81920，`VirtualData:/ToutBlanc`）；`GFxInstanceDirectRenderHandler→#18548`（Scene IMPR[1] `$/M3D/Scene/JustAfterShadingScene`）；`SizeMultiplierHelper→#18551`（`LineSizeMultiplierParam=(0.3,7.0,16000.0)`，`HelperVisibility→#18559`）；#18559 的 World/Camera/RangeList 见 §2 表。
- 本类**没有** Aerial/EnemyAerial/Maritime/EnemyMaritime 的路径字段与 Size。别的两个管理器用 6/7/8 zone-type 分别读对应路径；本档**未定位** TScriptZoneManager 的相应分支。不要直接套用 #18574 的 `0xBC8810` 分组。

### 3.4 4 个 Float32

- `ReinforcementLocationFeedbackSize = 25000.0`；`ReinforcementTextLandOffset = ReinforcementTextSeaOffset = ReinforcementTextAirOffset = 5000.0`。
- 这四个都是本对象自己的标量，可直接改。都没有在已定位的 TScriptZoneManager 代码里找到读取点；单位/轴/锚点/是否生效未知（兄弟类同名字段的消费者也未定位）。

### 3.5 本类没有的字段（防抄错）

- 没有 `AreaBlockedZoneEffect`；
- 没有 `AerialCorridorLocationFeedbackDescriptor` / `AerialCorridorLocationFeedbackSize`；
- 没有 `EnemyAerialCorridorLocationFeedbackDescriptor` / `EnemyAerialCorridorLocationFeedbackSize`；
- 没有 `MaritimeCorridorLocationFeedbackDescriptor` / `MaritimeCorridorLocationFeedbackSize`；
- 没有 `EnemyMaritimeCorridorLocationFeedbackDescriptor` / `EnemyMaritimeCorridorLocationFeedbackSize`。
- 不要因为 #18574 有 20 属性、#18575 有 19 属性，就认为本类也应有「更完整的字段」——本类严格 11 个。

## 4. 运行期机制（EXE 只读静态分析）

> 二进制：`data/orig/WarGame3.exe.orig`，30,103,040 B，imagebase 0x400000，SHA-256 `FE70E785…82ECDE`。以下全为静态反汇编，**未动态验证**。

### 4.1 RTTI、类注册、构造、字段布局

- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt`）：L8874 `TScriptZoneManagerDescriptor`（type name 0x1ef7084，TypeDescriptor 0x1ef707c）、L8875 `TSingleton<TScriptZoneManagerDescriptor>`、L8876 `TScriptZoneManager`（0x1ef710c）、L8877 `TSingleton<TScriptZoneManager>`；L7960–7963 / L8002 是 `refptr<TScriptZoneManagerDescriptor>` 的 property traits。
- 解 COL：descriptor vtable **0x19c9908**（COL 0x1bca0b8）；manager vtable **0x19c98bc**（COL 0x1bca1a8）。
- 继承链：`TScriptZoneManagerDescriptor → TZoneManagerDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor` + `TSingleton<TScriptZoneManagerDescriptor> → TSingletonBase`（后者的子对象在 +0x14，16 字节）。
- 类注册 **0xd0a590–0xd0a633**：若 `[0x204e784]` 为空，分配 0xac 并 call 0x54f140（base 元数据 `[0x204b814]`=TZoneManagerDescriptor、ctor 0xd0eab0、类名 0x19c993c、**size 0x48**、flags 0）。class meta 存 `[0x204e784]`。
- ctor **0xd0eab0**：call 基类 ctor 0xbb04f0（写 TZoneManagerDescriptor vtable 0x19b9b28，+0x0c/+0x10=0）；在 +0x14 初始化 TSingleton 子对象（vtable 0x19c9900→0x19c9938，0x5179f0）；写 `[0x204bf9c]=this`；清 +0x24..+0x44（9 个 dword）。**无其它非零默认值。**
- 字段注册 **0xd0f4e0–0xd0f5c9**（读 `[0x204e784]`）：9 个自有字段：

| EXE offset | 字段 | helper |
|---:|---|---|
| 0x24 | CommandPointFeedbackDescriptor | 0xbbedf0 |
| 0x28 | ReinforcementLocationFeedbackDescriptor | 0xa6d400（与 #18574 同型） |
| 0x2C | ReinforcementLocationFeedbackSize | 0x544860 |
| 0x30 | ReinforcementTextLandFeedbackDescriptor | 0xbbedf0 |
| 0x34 | ReinforcementTextSeaFeedbackDescriptor | 0xbbedf0 |
| 0x38 | ReinforcementTextAirFeedbackDescriptor | 0xbbedf0 |
| 0x3C | ReinforcementTextLandOffset | 0x544860 |
| 0x40 | ReinforcementTextSeaOffset | 0x544860 |
| 0x44 | ReinforcementTextAirOffset | 0x544860 |

- 基类注册 **0xbb97f0–0xbb982a**：0x0c `AreaDefaultEffect`（helper 0xbaf080）、0x10 `AreaManagerProxy`（helper 0x9a50f0）。合计 11 字段、覆盖 0x0c–0x44；0x14–0x20 是 TSingleton 子对象；对象大小 **0x48** 正好排满。
- AreaManagerProxy 的 trait RTTI = `TPropertyFastAndDumbReadWriteField<refptr<TAreaManagerProxy>>`（vtable 0x1996010）——**运行期是对象引用**。

### 4.2 CreateManager 0xd0b590（descriptor vtable +0x28）

```text
0xd0b590(ecx=descriptor):
  new 0x24 → TScriptZoneManager
  call 0xbafdb0(3)                  ; IZoneManager ctor: vtable 0x19b9b94, [this+4]=3, [this+8]=0
  write vtable 0x19c98bc + TSingleton 子对象
  [manager+0x1c] = descriptor
  tmp = 0x5146f0(descriptor)        ; 该函数就是 mov eax,[ecx+0x10]; ret → AreaManagerProxy
  new 0x70 → 0x953750(client, tmp)   ; TAreaManagerClient ctor, [client+0x20] = tmp
  [manager+8] = client
  [0x204bf98] = manager              ; TScriptZoneManager 单例
```

- `IZoneManager ctor 0xbafdb0` 把 type **3** 写到 manager+4（指挥=2、部署=1）。
- manager+8 指向的 **TAreaManagerClient**（0x70 字节，ctor 0x953750，vtable 0x198f654，RTTI 0x1e8a168）继承 `TSynchronisationItem3DWithProperties → TSynchronisationItem3D → TSynchronisationItemImpl → TSynchronisationItem → TItemWithProperties`。ctor 在 0x953853 把 `[ebp+8]` 写到 **+0x20**。
- 在方法 **0x962070** 中可见多次 `mov ecx,[ebx+0x20]; call …`（0xdd6160、0xddce30、0xddcf60、0xddced0、0xdd53e0 等）→ **+0x20 实际被当作 TAreaManagerProxy 指针使用**；`0x955b10` 是 deleting destructor；`0x962730` 处理 items。这条链把 `AreaManagerProxy` 的语义从“未知 token”落实到对象绑定。

### 4.3 TScriptZoneManager 的 vtable 与唯一实质 override

- vtable **0x19c98bc**：槽 0 = 0xd08970（dtor）、1 = 0xbb60d0、2 = 0x4d7ea0、3/4 = 0x51dd40、5 = 0xa8ab00、6/8/10 = 0xa8ab20、7 = 0xa8ab40、9 = 0xa8ab60、11 = 0x4dc620、**12 = 0xd0cf70**、13 = 0x4dc620（`ret`）。
- 与指挥/部署 manager 的槽 12（0xBC8810 / 0xBD1950）不同；**0xd0cf70 不读 descriptor 的 9 个字段**。它只：
  - 取 `[manager+8]`（TAreaManagerClient），call 0x95e360（置 byte+0x1c=1 后 jmp 0x95c870）；
  - call 0x95c470：`mov ecx,[ecx+0x20]; jmp 0xdda510`（从 TAreaManagerProxy 取列表到临时结构）；
  - 把 count 写到 `[manager+0x20]`，清临时结构，call 0xbba880(this,0)。

→ **在已定位的 TScriptZoneManager 代码里，descriptor 只被用来取 `[+0x10]`（AreaManagerProxy）**。其余 9 个字段的消费者仍未知（见 §8）。

### 4.4 调用时机：TGameplayServices 的 mode 分支

`TGameplayServices`（vtable 0x19a95a0，全局单例 `[0x202cfa8]`）的 ctor **0xaaf170** 把 ctor 参数写到 `[this+0x14]`（@0xaaf1f0）。它在 ctor 内创建 ScenarioLoader（引入字符串 `$/MapIA/MapInstance/ScenarioLoader`）之后，于 **0xaaf494 call 0xbbbb00**；0xbbbb00 最后 `jmp 0xbe4b10`。

```text
0xbe4b10:
  eax = [0x202cfa8]; eax = [eax+0x14]   ; TGameplayServices ctor arg = mode
  cmp eax,2 ; jne 0xbe4c8f
  ; mode==2 分支：0xd65690 / 0xa8f020 / [0x204bfb4] vtable+0x28 … 与本类无关
0xbe4c8f:
  cmp eax,1 ; jne end
  call 0xbe4cb0

0xbe4cb0:
  ecx = [0x204bf9c]        ; TScriptZoneManagerDescriptor 单例（ctor 写）
  call [vtable+0x28]       ; 0xd0b590 CreateManager
  ecx = [0x204bf98]        ; TScriptZoneManager 单例
  push 0
  call [vtable+0x30]       ; 槽 12 = 0xd0cf70（update）
  ... 然后 0xbe4cb0 还建一些列表并调用其它全局更新例程
```

**结论（静态）**：本类只在 **TGameplayServices.mode（`[0x202cfa8]+0x14`）== 1** 的初始化分支中被使用；mode==2 走另一段。mode 枚举的实际含义（战役/遭遇战/教程…）、0xbe4cb0 的调用次数（每次 ScenarioLoader 构造都调？）待实测（T-SZM-01/T-SZM-06）。

### 4.5 TWorldInterface 的字段

- 字段注册 @0xbb9630 起；`ScriptZoneManagerDescriptor` 注册在 **0xbb977c–0xbb9790**：offset **+0x6c**，helper 0xbaf300，name 0x19b9fa0。
- TWorldInterface ctor 0xbb7700 分配 0x7c 字节，单例 `[0x204ba10]`；析构 0xbb1277 读 +0x6c 减引用。
- 另一读取：函数 **0xbaf770**（由 0xbba020→0xbba063 调用）把 `[world+0x6c]` 与 `+0x64/+0x68/+0x70/+0x74` 等成组传给 0xa7da90（字段转储/序列化助手）。用途未证。
- **关键**：0xbe4cb0 用的是单例 `[0x204bf9c]`，不是 `[world+0x6c]`。所以只重指 #115030 字段很可能不影响 manager 创建（见 §6）。

### 4.6 Lua 线索

- 0x199ffd9 附近注册 `_gfx.TAreaManagerClient`、`_gfx.TAreaEffect`、`_gfx.TAreaManagerProxy`；0x1da2488 附近有 `TAreaManagerClient/TAreaEffect/TAreaManagerProxy` 名字表。→ TAreaManagerProxy/Client 是 `_gfx` 脚本可见类型；`TScriptZoneManager` 本身没有明文 Lua 名字。与本类的 `ScriptZoneManagerProxy` 名称吻合，支持「脚本/场景动态区域」的用途解读（但字段级机制未实测）。

## 5. 怎么用 / 怎么改

1. **入口**：不在 `/unit`（T-34 闭包 ∩ = 0；project.json 0 命中；CLONE_CLASSES 不含；无名字可搜）。只读查看：`python core\ndf_explore.py class-objs TScriptZoneManagerDescriptor` 或 `python core\ndf_explore.py object 115036 --depth 2`。**工具会打印错 TRAN 名**——请对照本档 §2 的 IMPR 路径。
2. **读值**：6 条 ObjectReference + 1 条 IMPR + 4 Float32（见 §1.2）。
3. **改本对象标量**：4 个 Float32 是私有标量，可直接改（先备份 everything.ndfbin）。
4. **改共享叶子**：`#18580`、`#18583`、4 个 label 都是 3 管理器共享。只改脚本区，要 clone 路径/标签及要改的共享下游（#18596/#18550/#18548/#18551/#18559；label 的 #18611/#18610/#18609/#18607/#18606/#18604/#18613 等），再让 #115036 字段指向 clone。wrapper #115041–#115044 私有，可只改它们的 `RuseChronoLabelDescriptor` 指针。
5. **改 AreaManagerProxy**：必须按 **IMPR import 引用** 写（raw slot 277 = `$/M3D/Scene/ScriptZoneManagerProxy`），不能写 `tran:` 或 `277` 的 TRAN 下标。可试的现成 IMPR 槽：55 CommandZoneManagerProxy、52 WorldFloorForIAProxy、292 CampagneDynamiqueZoneManagerProxy；改它会使 TAreaManagerClient+0x20 绑定到另一代理（预期，未测）。
6. **TSingleton 警告**：descriptor 是 C++ TSingleton（单例指针 `[0x204bf9c]`）；0xbe4cb0 直接读该指针，不读 #115030 字段。`clone #115036→g_zm; #115030.ScriptZoneManagerDescriptor=@g_zm` 这条路对 0xbe4cb0 很可能无效；且 clone 对象在 ctor 时也写 `[0x204bf9c]`，最后构造者会赢（结果不可控）。实验前先确认 loader 的构造顺序/单例归属（T-SZM-06）。
7. **写入通道**：本轮未运行游戏、未改 NDF。写回只能走 NDF 工具/统一实验通道；IMPR 字段必须保留 `0x09+0xAAAAAAAA` 结构并改到正确 IMPR 槽（E-001）。不要用旧的 `$tran` 显示值直接写回。
8. **不要做的事**：不要给本类加 `AreaBlockedZoneEffect`/空中/海上路径/第 12 字段；不要把 `ReinforcementLocationFeedbackDescriptor`（路径 #18583）和 `ReinforcementTextLandFeedbackDescriptor`（文本 #115042）混淆；不要把 CommandPointFeedbackDescriptor 当数值字段。

## 6. 坑（优先看）

1. **E-001 是全类第一坑**：整个闭包 39 个 `T_TRANSTABLE` 都是 IMPR，不是 TRAN。本类 AreaManagerProxy 正确路径是 `$/M3D/Scene/ScriptZoneManagerProxy`（旧显示 `SFX_Tir_CanonAP_5_Instant_01`）。所有旧 TRAN 名（Everything、Zoom34_Infanterie_Low、CommandZoneManagerProxy 作为 VisibilityRange、WorldFloorForIAProxy 作为 AreaManagerProxy 等）都不可直接引用；见 §2 表。
2. **TSingleton**：#115036 是 TSingleton；0xbe4cb0 直接用 `[0x204bf9c]`；#115030.ScriptZoneManagerDescriptor 字段只在 0xbaf770 的转储/序列化里被读到。clone+重指可能无效（此外新对象会写同一单例槽）。
3. **共享**：#18580、#18583、#18595、#18601–#18603 入边全部 3（三管理器共享）。只 clone wrapper 不改 label = 样式仍共享；改共享叶会波及指挥/部署阶段。
4. **少字段**：本类没有 AreaBlockedZoneEffect、没有 4 条空中/海上/敌方路径和相应 Size；严格 11 字段。
5. **唯一路径 vs 三套文本**：只有 1 条 ReinforcementLocation 路径，却有 Land/Sea/Air 文本与三个 Offset；未定位 0xd0cf70 对它们的读取，无法从静态判断分组。
6. **label 三同值**：#18601/#18602/#18603 逐值完全一样；只能靠父 wrapper 字段名区分；#18595 才是唯一带 TFSName 的 CommandPoint label。
7. **尺寸/偏移单位未知**：25000/5000 的消费者未定位；别当米/像素。
8. **不是单位模块**：T-34 与所有单位不可达；没有 EXPR/自定义名；top 不代表未用。
9. **模式依赖**：只在 TGameplayServices mode==1 的初始化路径出现（静态）；标准对局/战役/教程哪个是 mode 1 未测。若实验看不到效果，先验 mode/T-SZM-01。
10. **未实测**：本轮未启动游戏、未改 NDF；所有 tests 都是规格。

## 7. 实验规格（全部 not_run）

| id | 状态 | 要做什么 | 预期/判据 |
|---|---|---|---|
| T-SZM-01 | not_run | 断点 0xbe4cb0 / 0xd0b590 / 0xd0cf70；分别进标准遭遇战（部署/指挥）、战役任务、教程；看是否命中、`[0x202cfa8]+0x14` 的值、调用次数 | 静态：只有 mode==1 走 0xbe4cb0；确认 mode 枚举/是否每场一次/是否重建 manager |
| T-SZM-02 | not_run | 副本中把 #115036.AreaManagerProxy 从 IMPR[277] 改为 IMPR[55]（CommandZoneManagerProxy）或 52/292；保持 IMPR 形式 | 改绑定目标；看脚本区叠层/路径/标签是否变化或崩溃；检查运行时 client+0x20 |
| T-SZM-03 | not_run | clone #18580→g_eff，MeshMaterial 改 IMPR[57] `Material_AreaFill_zonebloquee`；#115036.AreaDefaultEffect→@g_eff | 对比脚本区叠层材质；无差异则先验脚本区是否存在（T-SZM-01） |
| T-SZM-04 | not_run | 分别 clone #115041–#115044 槽的 label（#18595/#18601–3）与要改的 TextStyle/TFSName，重指 wrapper→clone label→#115036 对应字段 | 看 3D 标签的颜色/字号/图标是否随槽位变化；确认共享影响（改原 label 会改指挥/部署） |
| T-SZM-05 | not_run | 单改 Size（25000→0/100000）与三个 Offset（5000→0/20000/-5000），逐一截屏 | 看箭头/边界缩放、Land/Sea/Air 文本移动；记录是否无反应 |
| T-SZM-06 | not_run | mode==1 初始化后读 `[0x204bf9c]`/`[0x204bf98]`/manager+0x1c/manager+8/client+0x20；测试重指 #115030 字段或 clone #115036 后单例何属 | 验证 0xbe4cb0 不读 #115030；确认 clone/单例风险 |

## 8. 未决问题

1. `[0x202cfa8]+0x14`（TGameplayServices ctor 参数 mode）到底是什么枚举？==1 对应标准对局、战役还是教程？0xbe4cb0 在每次 ScenarioLoader 构造时都会重建 manager 吗（会覆盖 [0x204bf98]）？
2. TScriptZoneManager 槽 12 0xd0cf70 不读 descriptor 的 9 个字段；**谁**读 CommandPointFeedbackDescriptor / ReinforcementLocationFeedbackDescriptor / Size / 3 个文本 wrapper / 3 个 Offset？是未定位代码、Lua 绑定，还是部分字段已不生效？
3. 谁创建/注册 `$/M3D/Scene/ScriptZoneManagerProxy` 这个 TAreaManagerProxy？0xd0cf70 经 0x95c470 从 proxy 取的是什么列表？脚本 zone 由谁喂入？
4. 只有一条 ReinforcementLocation 路径却有三套 Land/Sea/Air 文本——它们在实际脚本区怎么分配？是否只用于单类型区域？
5. 25000.0 与 5000.0 的单位、轴、锚点；兄弟类同样未定位消费者。
6. 0xbaf770 读取 #115030 的 +0x6c 交给 0xa7da90 是存档、网络同步还是脚本接口？重指 #115030 字段是否只影响该用途？
7. 旧 TCommandement/Deploiement/TAreaEffect/TGfxDescriptorPath/TRuseChronoLabel 深档中把 IMPR raw 读成 TRAN 名的结论（WorldFloorForIAProxy、Everything、Zoom34_Infanterie_Low、CommandZoneManagerProxy 等）是否由 lead 统一勘误/回退重验？

## 9. 证据 / 来源

- **数据**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 strings / 16,219 TRAN / 30,258 top）。class idx 303 的 TScriptZoneManagerDescriptor 恰 1 个对象 #115036（offset 17,383,270，top=True，11 props，无 debug/short/EXPR 名）。
- **schema**：`data/reports/schema_reference.json:25129–25276`（objects 1；11 props 全 fill 1.0）；`docs/UNIT_SCHEMA.md:594`；`docs/NDF_DATA_GRAMMAR.md:53,58,59`；`data/schema/unit_schema/class_schema_all.json`。
- **IMPR**：`docs/modules/DEEP_ERRATA.md §E-001`；`archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h`、`DocumentReader.h`、`ReferenceTree.h`；本轮 IMPR 树解析（328 slots）得到 §2 表。
- **EXE 静态**：RTTI L8874–8877、L7960–7963/L8002；vtable 0x19c9908 / 0x19c98bc；类注册 0xd0a590；ctor 0xd0eab0；字段注册 0xd0f4e0–0xd0f5c9（9 字段 @0x24–0x44）+ 基类 0xbb97f0（@0x0c/0x10）；CreateManager 0xd0b590；TAreaManagerClient ctor 0x953750 / vtable 0x198f654；manager 槽 12 0xd0cf70；TWorldInterface 字段 +0x6c @0xbb9780；TGameplayServices ctor 0xaaf170 → 0xbbbb00 → 0xbe4b10 → (mode==1) 0xbe4cb0；`_gfx.TAreaManagerClient/TAreaEffect/TAreaManagerProxy` 注册串。未启动游戏、未改 EXE。
- **共享下游深档**（只引用共享事实，TRAN 读法按 E-001 修正）：`data/modules/deep/TCommandementZoneManagerDescriptor.json`、`TDeploiementZoneManagerDescriptor.json`、`TRuseChronoLabelDescriptor.json`、`TGfxDescriptorRuseChrono.json`、`TGfxDescriptorPath.json`、`TAreaEffect.json` 及各自 `.md`。
- **社区/资料**：`archive/research/WGRD-Mod-Toolkit-src/.../docs/parameters/visuals.md`（材质/纹理一般说明，无本类）；`archive/research/rd_mod-src/development/docs/*`（无本类命中）；`docs/UNIT_AUTHORING_GUIDE.md`、`docs/modules/00-overview.md`、`docs/modules/03-visual.md`（检索无本类专节）。官方机制页（背景，非字段级）：[Command zones](https://www.wargame-rd.com/en/rd-gameplay-command.html)、[Wargame Wiki Zones](https://wargame.fandom.com/wiki/Zones)、[Wikipedia](https://en.wikipedia.org/wiki/Wargame:_Red_Dragon)。2026-12-22 web_search 查过 `TScriptZoneManagerDescriptor` / `TScriptZoneManager` / `AreaManagerProxy` Wargame / `WorldFloorForIAProxy` / `ScriptZoneManagerProxy` / `TAreaManagerProxy` 等，无类名/字段级命中。
- **本轮只读脚本**：`%TEMP%\szm_a1.py`、`szm_rtti.py`、`szm_xrefs.py`、`szm_dis*.py`、`szm_struct.py`、`szm_amc*.py`、`szm_wi*.py`、`szm_taint*.py`、`szm_impr*.py`、`szm_vals.py`、`szm_cidx.py`、`szm_sib.py`。
