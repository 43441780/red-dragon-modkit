# TVisibilityRangeContainer · 可见性范围容器

> 深度档案（batch46）· 2026-12-22 · 作者 `deep-visibilityrange` · status **needs_test** · confidence **推测**（数据结构确定；运行时语义未实测）

**一句话**：TVisibilityRangeContainer 是只含一个 `ItemList` 的『可见范围目录』。everything.ndfbin 的唯一实例 **#115031** 被 `TWorldInterface.VisibilityRangeZooms` 独占引用，4 项经 **IMPR import** 指向 `$/GFX/Visibility/AllRanges/Zoom1..4`（不是旧档写的层 token）；同类型的 56 项全量目录在 visibility.ndfbin 的 `$/GFX/Visibility/AllRanges`（#0），`THelperVisibility.RangeList` 真正指向它。

> ⚠️ 本档按 `docs/modules/DEEP_ERRATA.md` E-001/E-001c 重读：`0x09+0xAAAAAAAA` 是 **IMPR import 引用**，不是 `TRAN` 字符串下标。旧 `THelperVisibility` 深档中 `UILayer_3D_Label`、#115031 的 4 个层 token 名等结论已作废，逐条见 §8。

## 0. 速览

| 项 | 值 |
|---|---|
| 类 | `TVisibilityRangeContainer`（everything.ndfbin class_id **298**） |
| 声明属性 | **只有 1 个**：`ItemList`（prop_id 1656，List） |
| everything 实例 | **1 个：`#115031`**（top=False，offset 0x1093e12；无 ClassNameForDebug、无 _ShortDatabaseName、无 EXPR 路径名） |
| 全 VFS 同类 | **3 个容器**：everything #115031、visibility.ndfbin #0 `$/GFX/Visibility/AllRanges`、ui/components.ndfbin #0 `$/UI/Components/AllRanges` |
| 直接入边 | **1 条 OREF**：`TWorldInterface #115030.VisibilityRangeZooms`（prop 1645，17 字段第 7 个）；无 IMPR 入边 |
| 出边 | OREF 0；**IMPR 4** → visibility.ndfbin #3 Zoom1 / #4 Zoom2 / #6 Zoom3 / #8 Zoom4（TVisibilityRange） |
| T-34 可达 | **否**（T-34 #19914 的 BFS 295 对象不含它）；不是单位模块，不可从 /unit 进入 |
| EXE 运行期类型 | `TPropertyFastAndDumbReadWriteField<evector<refptr<TVisibilityRange>>>`，字段偏移 **+0xc**；对象大小 0x1c，ctor 0x7F9620，vtable 0x197C224 |
| 典型值 | `ItemList = [IMPR 198, 274, 275, 276]` → `$/GFX/Visibility/AllRanges/{Zoom1,Zoom2,Zoom3,Zoom4}`；长度 4 |
| 改法 | 容器只决定『用哪几条范围』（IMPR slot）；范围数值在 visibility.ndfbin 的 TVisibilityRange（全局共享，见 §7） |

**强推断（未实测）**：名字里的 `Zoom1…Zoom4` 是**缩放档位集合**（`Zoom34` = 3–4 档，`1_2_3_4` = 1–4 档）。vfx_bank 的 21 个 `TTimeServerWithVisibilityRange` 的 `DebugInfo` 字符串（`3_4`、`2_3_4`、`1_2_3_4`、`1_Avion`…）逐项等于所用范围名中的 zoom 集合，`SeuilZoom1/2/3/4*` 阈值常量也与这些区间相合。目前未找到直接读取 `TWorldInterface.VisibilityRangeZooms`（+0x48）或 TVisibilityRange 高度字段（+0x28/+0x2c）的代码位置，无法证实比较的是相机高度还是对象高度、端点是开是闭。

## 1. 它是什么（schema 为准）

TVisibilityRangeContainer 的 NDF schema **只有 `ItemList` 一个字段**，类型 `List`；`schema_reference.json` 与 `data/schema/unit_schema/class_schema_all.json` 都记 objects=1、property_count=1、ItemList occurrences=1、samples=`List[4]`。运行时它不是『层过滤器』，而是一份 **`evector<refptr<TVisibilityRange>>`** 指针数组（EXE 属性对象 RTTI `TPropertyFastAndDumbReadWriteField<evector<refptr<TVisibilityRange>>>`，TD 0x1E46EE0，字段 +0xc；见 §6）。

两个不同文件/上下文里的元素编码不一样，别被原编码骗：

- **everything #115031**：4 个元素是 `TransTableReference`（原始字节 0x09+0xAAAAAAAA），即 **跨文件 import**，指向 visibility.ndfbin 导出的 4 个 `TVisibilityRange`。
- **visibility #0 / ui components #0**：56 个元素是 `ObjectReference`，指向**同文件** #1..#56 的 `TVisibilityRange`。

所以同一个运行期类型（evector<refptr<TVisibilityRange>>）在 NDF 里可由 OREF（同文件）或 IMPR（跨文件路径）两种引用实现。

**#115031 的对象记录（everything，0x1093e12）**：

```
2a 01 00 00   class_id 298 (TVisibilityRangeContainer)
78 06 00 00   prop_id 1656 (ItemList)
11 00 00 00   type 0x11 = List
04 00 00 00   count = 4
09 00 00 00 aa aa aa aa  c6 00 00 00   → slot 198
09 00 00 00 aa aa aa aa  12 01 00 00   → slot 274
09 00 00 00 aa aa aa aa  13 01 00 00   → slot 275
09 00 00 00 aa aa aa aa  14 01 00 00   → slot 276
ab ab ab ab   END_MARK
```

**ItemList（唯一声明属性）**：

| 名称 | 类型 | 含义 | 典型 | 改法 / 坑 |
|---|---|---|---|---|
| `ItemList` | List（对象内长度 4；元素 NDF 类型为 TransTableReference，原始字节 0x09+0xAAAAAAAA 的 IMPR import；EXE 属性类型 TPropertyFastAndDumbReadWriteField<evector<refptr<TVisibilityRange>>>，对象内偏移 +0xc） | 可见范围列表：运行时是『TVisibilityRange 指针数组』（evector<refptr<TVisibilityRange>>）。在 everything.ndfbin 里唯一实例 #115031 的 4 个元素分别是跨文件 import，指向 visibility.ndfbin 导出的 4 个 TVisibilityRange：$/GFX/Visibility/AllRanges/Zoom1 / Zoom2 / Zoom3 / Zoom4（对象 #3/#4/#6/#8）。它们不是层（layer）token，也不是普通字符串/对象 id。列表按 zoom 1→4 顺序排；同类型的 visibility.ndfbin #0（$/GFX/Visibility/AllRanges）与 ui/components.ndfbin #0（$/UI/Components/AllRanges）各有 56 个 ItemList 元素，但那两处的元素编码是同文件 ObjectReference（#1..#56）。 | #115031：len=4；raw slot 有序 [198, 274, 275, 276] → $/GFX/Visibility/AllRanges/Zoom1[visibility #3, AltitudeMin 420000, AltitudeMax 15000000]、Zoom2[#4, 420000..420000]、Zoom3[#6, 420000..420000]、Zoom4[#8, AltitudeMin 未填（构造函数清零→0）, AltitudeMax 420000]。visibility #0 的 56 项点名：ZoomCommandZone2/ZoomCommandZone/Zoom1..4/Zoom12/Zoom12bis/…/ZoomSelection/ZoomIconeVisibilite/ZoomScalePara/ZoomCompanyIcon/ZoomMinimap/ZoomScaleIconePara（另 4 个不导出、IsSoundLayer=True 的私有项 #53..#56）。 | 要读/改这一列：这是 import 引用，写回时必须保留 0x09 + 0xAAAAAAAA + 4 字节 slot 的结构；`tran:` 文本是旧显示的误读（E-001），NdfEditor.set_scalar 也不支持 T_TRANSTABLE。若只是把某一项换成已有路径，可改该字段的 4 字节 slot（例如 198→4=Zoom1234），只影响这一个字段；若想造一条新路径，要新增一个 import slot 并写 IMPR 树，不能填一个不存在的 slot。不要把 IMPR slot 198 的路径改掉——everything 里另有 4 个 TGfxDescriptorInfoPanelEtiquette3D.VisibilityRange 也用 198，会一起被改。要改范围数值请去 visibility.ndfbin 改对应 TVisibilityRange（全局共享，见 §7）。 |

## 2. 引用关系（入 / 出 / 可达）

```
TWorldInterface #115030  (top=True, export $/GFX/Everything/WorldInterface, 17 字段, OREF 入边 0)
  └─ VisibilityRangeZooms (prop 1645; 字段序 #7/17; OREF; runtime +0x48)
        └→ TVisibilityRangeContainer #115031  (top=False, 无名字)
              └─ ItemList (evector<refptr<TVisibilityRange>>, +0xc)
                   ├─ [0] IMPR[198] → $/GFX/Visibility/AllRanges/Zoom1 → visibility #3  (TVisibilityRange 420000..15000000)
                   ├─ [1] IMPR[274] → $/GFX/Visibility/AllRanges/Zoom2 → visibility #4  (420000..420000)
                   ├─ [2] IMPR[275] → $/GFX/Visibility/AllRanges/Zoom3 → visibility #6  (420000..420000)
                   └─ [3] IMPR[276] → $/GFX/Visibility/AllRanges/Zoom4 → visibility #8  (0..420000; min 缺省)

THelperVisibility #18559.RangeList IMPR[53] → $/GFX/Visibility/AllRanges → visibility #0  【不是 #115031】
```

- **入边**：126,019 个对象 OREF 全走查只有 `TWorldInterface #115030.VisibilityRangeZooms` 这一条（对象记录 `(115031, 298)`，prop 1645）；没有 List/Map/MapList 内嵌引用。**无 IMPR 入边**（#115031 无导出路径）。
- **反向 OREF 闭包** = {#115031, #115030}，2 对象 / 2 类；根是 #115030（入度 0）。全 VFS 的 IMPR 扫描也没有 `$/GFX/Everything/WorldInterface` 的导入者 → 全局根链。
- **#115030 自身**：top=True，OREF 入边 0，17 字段（`World3D`、`HelperVisibility`、`Damage`、`AcknowHQ`、`DeadUnit`、`PositionEventsManager`、`VisibilityRangeZooms`、`PlayEventMessageSounds`、`SoundAndMusicSwitchDescriptor`、`PathDrawingManager`、`FeedbackTextManager`、`SelectionFeedbackManager`、`ProductionFeedbackManager`、`ScriptZoneManagerDescriptor`、`HudSoundManager`、`GfxPorteurUnderCursor`、`GfxAffichageInfoCurseur`）。
- **T-34**：#19914 的 BFS 295 对象不含 #115031 / #115030 / #18559；本类没有 controller/selector，不是单位模块，**不能**从 /unit 的 T-34 页走到。
- **正向（含 import）**：仅 #115031（1）+ 4 个 TVisibilityRange（visibility #3/#4/#6/#8）= 5 对象 / 2 类；4 个范围自身 OREF 出边 0。

### 2.1 全 VFS 的 3 个 TVisibilityRangeContainer

`schema_reference.json` 的 `objects=1` 只是 everything.ndfbin 口径。对 `data/orig/NDF_Win_131544.orig` 里 **2664 个 ndfbin 全量解析**（0 错误）后，同类对象还有 2 个：

| 文件 | id | 导出路径 | top | ItemList 元素 | 引用者 | 备注 |
|---|---|---|---|---|---|---|
| `pc\ndf\patchable\gfx\everything.ndfbin` | 115031 | —（无名字） | False | 4 / TransTableReference/IMPR import ×4（slot 198,274,275,276） | TWorldInterface #115030.VisibilityRangeZooms（OREF，1 条） | 本类在 everything 的唯一实例；本档主对象。4 个元素指向 visibility.ndfbin。 |
| `pc\ndf\patchable\gfx\visibility.ndfbin` | 0 | `$/GFX/Visibility/AllRanges` | True | 56 / ObjectReference ×56 → 同文件 #1..#56（全是 TVisibilityRange） | THelperVisibility #18559.RangeList（everything，IMPR slot 53 = $/GFX/Visibility/AllRanges） | 全量点名目录；EXPR 下 52 个有名字的子范围（对象 #1..#52）+ #57..#69 的 13 个 TEugBInteger 阈值常量；#53..#56 声音层不导出。文件仅 1722 B / 70 对象 / 3 类（TVisibilityRangeContainer、TVisibilityRange、TEugBInteger）。 |
| `pc\ndf\patchable\ui\components.ndfbin` | 0 | `$/UI/Components/AllRanges` | True | 56 / ObjectReference ×56 → 同文件 #1..#56 | （无） | #1..#56 的 56 条 TVisibilityRange 与 visibility.ndfbin 的 AllRanges 同名同值（已逐项比）；对 2664 个 ndfbin 的 IMPR 全扫没有一处导入 $/UI/Components/AllRanges，也没有 OREF 指向它 → 当前是孤立的同内容副本（是否由 UI 运行时按名直取未知）。 |

- **visibility.ndfbin**（1722 B / 70 对象 / 3 类 = TVisibilityRangeContainer、TVisibilityRange、TEugBInteger）：#0 是 top=True 的根；EXPR 名 `$/GFX/Visibility/AllRanges`；52 个有名字的子范围（对象 #1..#52）+ 13 个 `TEugBInteger` 阈值常量（#57..#69）；#53..#56 是 4 个不导出的 `IsSoundLayer=True` 私有范围。**THelperVisibility.RangeList（everything 的 IMPR slot 53）指向这个 #0。**
- **ui/components.ndfbin** #0：56 条范围与 visibility 版的 56 条**逐项同名同值**，但没有任何 OREF 用户，也没有任何 ndfbin 导入 `$/UI/Components/AllRanges`（2664 个 ndfbin 的 IMPR 全扫 0 命中）→ 看似孤立的同内容副本（是否运行时按名直取未知）。
- **TVisibilityRange 全 115 个**：visibility 56、components 56、vfx_bank 2、gamefx 1。gamefx 的 1 个是 `$/GFX/Everything/TestColliderForTestShot/collider/localVisibilityRange`（AltitudeMax=130000，被 2 个 TProjectileColliderForTest 引用），vfx_bank 的 2 个（#4632 无名、#4641 同名路径）亦各被 TProjectileColliderForTest 引用。

## 3. 相关对象 TVisibilityRange 的 schema 与全部 56 条值

`TVisibilityRange` 在 visibility.ndfbin 里独立成类（class 1，56 个实例；EXE RTTI 0x1E469D8 / TD 0x1E469D0 / COL 0x1B54438 / vtable 0x197C174 / ctor 0x7F9510，对象大小 0x48）。声明的 6 个字段（EXE 偏移反汇编所得）：

| 属性 | 类型 / EXE 偏移 | 含义 | 典型值 / 分布 | 改法 |
|---|---|---|---|---|
| `AltitudeMin` | Float32（+0x28） | 该可见范围的高度下界（引擎字段名直译）。NDF 56 个 TVisibilityRange 中 38 个显式填，18 个省略；构造函数会把 +0x28 清零，所以省略时运行时初值应为 0（重要：不是 -∞）。 | 显式值分布：420000×22、130000×4、60000×4、600000×2、6000×1、350000×1、200000×1、1000×1、-100000×1、-15000000×1；缺省 18。样本：Zoom1=420000（÷74.2857≈5654 m，若距离单位口径成立）、Zoom2=Zoom3=420000、Zoom4=缺省 0、ZoomNone=-15000000。 | 单位/参考点未实测：只能确认是 raw Float32；社区的距离口径 raw÷74.2857=m 只是猜测性换算（420000≈5.65 km）。改它影响所有用同一导出名的 import 用户（见 §5）。 |
| `AltitudeMax` | Float32（+0x2c） | 该可见范围的高度上界。56/56 显式填。 | 15000000×20、420000×19、1000000×8、600000×3、130000×2、60000×1、20000×1、408500×1、-15000000×1（ZoomNone 的 min=max=-15000000 → 永远不在区间）。 | 省略时也是 0（构造函数），但本批没有省略 AltitudeMax 的实例。ZoomNone 用 [-15000000,-15000000] 表达『永不显示』。 |
| `VisibilityControlByFloat` | TransTableReference/IMPR import → 运行期 refptr（+0x30；工厂 0x714630） | 可选的『按浮点值控制可见性』的求值器引用；只出现在 2 条范围里（ZoomCommandZone2 #1、ZoomCommandZone #2），两者 IMPR[0] 都指向 $/M3D/Shader/AreaFillOpacity。 | 仅 2/56 填；其余 54/56 不写。 | $/M3D/Shader/AreaFillOpacity 在 2664 个 ndfbin 的 EXPR 中 0 命中、EXE 字符串也 0 命中，解析来源未知；别手填别的路径。仅 2 条 CommandZone 范围有该字段，与普通 Zoom1..4 无关。 |
| `VisibilityControlByFloat_Seuil` | Float32（+0x34） | 与 VisibilityControlByFloat 配套的阈值（seuil=法语『阈值』）。 | ZoomCommandZone2=0.99；ZoomCommandZone=0.01；其余不填。 | 只在这 2 条 CommandZone 范围上有意义；阈值比较方向/公式未测。 |
| `IsSoundLayer` | Bool（+0x1e） | 标记该范围是声音层（而不是可见范围）的子项；默认 false。 | 仅 4/56 True（visibility #53/#54/#55/#56，全部不导出、无路径名）；其余不写。 | 私有声音层不能按路径 import；别把 IsSoundLayer 范围填到 ItemList 里（没验证过是否合法）。 |
| `SoundLayerToUse` | Float32（+0x24） | IsSoundLayer=True 时使用的声音层号。 | #53 缺省（0）；#54=1；#55=2；#56=3。 | 只对声音层项有意义。值只在 1/2/3 三档。 |

关键点：**构造 ctor 0x7F9510 会把 +0x28、+0x2c、+0x30、+0x34 等槽清零**，NDF 只写已声明/已填的属性 → **省略的 `AltitudeMin` 运行期初值是 0，不是 -∞**。本批 56 条中 18 条省略了 AltitudeMin（包括 Zoom4、Zoom1234、Zoom34、Zoom234 等），38 条显式填；AltitudeMax 56/56 显式填。

### 3.1 56 条范围表（visibility.ndfbin，`$/GFX/Visibility/AllRanges/*`）

`AltitudeMin / AltitudeMax` 为 raw Float32；`—` 表示 NDF 未填（运行期构造=0）。「VCF」= 有 VisibilityControlByFloat + Seuil；「Sound」= IsSoundLayer=True。raw ÷ 74.2857≈m 只是若沿用社区距离口径的猜测换算（420000≈5654 m、130000≈1750 m、6000≈81 m、15000000≈201923 m）。

| id | 名称 | AltitudeMin | AltitudeMax | 备注 |
|---|---|---|---|---|
| 1 | `ZoomCommandZone2` | 420000 | 15000000 | VCF seuil=0.9900000095367432 |
| 2 | `ZoomCommandZone` | 420000 | 15000000 | VCF seuil=0.009999999776482582 |
| 3 | `Zoom1` | 420000 | 15000000 |  |
| 4 | `Zoom2` | 420000 | 420000 |  |
| 5 | `Zoom2ForWGandUpper` | 130000 | 15000000 |  |
| 6 | `Zoom3` | 420000 | 420000 |  |
| 7 | `Zoom3ForWG` | 6000 | 130000 |  |
| 8 | `Zoom4` | — | 420000 |  |
| 9 | `Zoom12` | 420000 | 15000000 |  |
| 10 | `Zoom12bis` | 350000 | 15000000 |  |
| 11 | `Zoom23` | 420000 | 420000 |  |
| 12 | `Zoom34` | — | 420000 |  |
| 13 | `Zoom123` | 200000 | 15000000 |  |
| 14 | `Zoom234` | — | 420000 |  |
| 15 | `Zoom1234` | — | 15000000 |  |
| 16 | `Zoom1ForFx` | 420000 | 1000000 |  |
| 17 | `Zoom12ForFx` | 420000 | 1000000 |  |
| 18 | `Zoom123ForFx` | 420000 | 1000000 |  |
| 19 | `Zoom1234ForFx` | — | 1000000 |  |
| 20 | `ZoomNone` | -15000000 | -15000000 |  |
| 21 | `Zoom1_Avion` | 600000 | 15000000 |  |
| 22 | `Zoom2_Avion` | 130000 | 600000 |  |
| 23 | `Zoom3_Avion` | 60000 | 130000 |  |
| 24 | `Zoom4_Avion` | — | 60000 |  |
| 25 | `Zoom12_Avion` | 130000 | 15000000 |  |
| 26 | `Zoom23_Avion` | 60000 | 600000 |  |
| 27 | `Zoom123_Avion` | 60000 | 15000000 |  |
| 28 | `Zoom234_Avion` | — | 600000 |  |
| 29 | `Zoom1234_Avion` | — | 15000000 |  |
| 30 | `Zoom1_AvionForFx` | 600000 | 1000000 |  |
| 31 | `Zoom12_AvionForFx` | 130000 | 1000000 |  |
| 32 | `Zoom123_AvionForFx` | 60000 | 1000000 |  |
| 33 | `Zoom1234_AvionForFx` | — | 15000000 |  |
| 34 | `Zoom1_Infanterie` | 420000 | 15000000 |  |
| 35 | `Zoom2_Infanterie` | 420000 | 420000 |  |
| 36 | `Zoom3_Infanterie` | 420000 | 420000 |  |
| 37 | `Zoom4_Infanterie` | — | 420000 |  |
| 38 | `Zoom4_Etiquette` | — | 20000 |  |
| 39 | `Zoom12_Infanterie` | 420000 | 15000000 |  |
| 40 | `Zoom12_InfanterieForFx` | 420000 | 1000000 |  |
| 41 | `Zoom23_Infanterie` | 420000 | 420000 |  |
| 42 | `Zoom34_Infanterie` | — | 420000 |  |
| 43 | `Zoom34_Infanterie_Low` | — | 420000 |  |
| 44 | `Zoom123_Infanterie` | 420000 | 15000000 |  |
| 45 | `Zoom234_Infanterie` | — | 420000 |  |
| 46 | `Zoom1234_Infanterie` | — | 15000000 |  |
| 47 | `ZoomSelection` | — | 408500 |  |
| 48 | `ZoomIconeVisibilite` | — | 15000000 |  |
| 49 | `ZoomScalePara` | 420000 | 420000 |  |
| 50 | `ZoomCompanyIcon` | 1000 | 420000 |  |
| 51 | `ZoomMinimap` | — | 15000000 |  |
| 52 | `ZoomScaleIconePara` | 420000 | 420000 |  |
| 53 | `(private)` | -100000 | 420000 | 不导出（top=False）；Sound layer=— |
| 54 | `(private)` | 420000 | 420000 | 不导出（top=False）；Sound layer=1 |
| 55 | `(private)` | 420000 | 420000 | 不导出（top=False）；Sound layer=2 |
| 56 | `(private)` | 420000 | 15000000 | 不导出（top=False）；Sound layer=3 |

### 3.2 13 个 `TEugBInteger` 阈值常量（visibility #57..#69，EXPR 有名）

| id | 名称 | Value | 备注 |
|---|---|---|---|
| 57 | `SeuilZoom1ForWG` | 420000 |  |
| 58 | `SeuilZoom2ForWG` | 130000 |  |
| 59 | `SeuilZoom3ForWG` | 6000 |  |
| 60 | `SeuilZoom4ForWG` | — | 未填→构造 0 |
| 61 | `SeuilZoom4Mic` | 200000 |  |
| 62 | `SeuilZoomAffichageZoneDeploiement` | 600000 |  |
| 63 | `SeuilZoomAffichageZoneDeploiement_Low` | 100000 |  |
| 64 | `SeuilZoom1` | 420000 |  |
| 65 | `SeuilZoom2` | 420000 |  |
| 66 | `SeuilZoom1AvionExtern` | 600000 |  |
| 67 | `SeuilZoom2AvionExtern` | 130000 |  |
| 68 | `SeuilZoom3AvionExtern` | 60000 |  |
| 69 | `SeuilZoom4AvionExtern` | — | 未填→构造 0 |

### 3.3 从数据能读出的结构（推断，未实测）

- **`ZoomX` = 在缩放档 X 可见的集合**：vfx_bank 的 `TTimeServerWithVisibilityRange` 21 项 DebugInfo 字符串（`1`=`Zoom1ForFx`、`2`=`Zoom2`、`3`=`Zoom3`、`4`=`Zoom4`、`1_2_3_4`=`Zoom1234`、`3_4`=`Zoom34`、`2_3_4`=`Zoom234`、`1_2_3_4`=`Zoom1234ForFx` … `1_Avion`、`2_3_4_Avion`、`3_4_Infanterie` 等）与使用的范围名**逐项对应**；`TBaseUniteConstantes.VisibilityRangeInfanterie` 用 `Zoom34_Infanterie_Low`。
- **四档阈值（Avion 系列）** `SeuilZoom1AvionExtern=600000, 2=130000, 3=60000, 4=0` 与 `Zoom1_Avion(600000..15000000)`、`Zoom2_Avion(130000..600000)`、`Zoom3_Avion(60000..130000)`、`Zoom4_Avion(0..60000)`、`Zoom12_Avion(130000..15000000)`、`Zoom23_Avion(60000..600000)` 等一一相合 → 范围区间就是各档（或档的并集）的高度窗。
- **WG 系列**：`SeuilZoom1ForWG=420000, 2=130000, 3=6000, 4=0`；`Zoom2ForWGandUpper=130000..15000000`（2 档及以上）、`Zoom3ForWG=6000..130000`（3 档）与阈值相合。
- 默认/Infanterie 系列：`SeuilZoom1=SeuilZoom2=420000`，`Zoom1(420000..15000000)`、`Zoom2(420000..420000)`、`Zoom3(420000..420000)`、`Zoom4(0..420000)`。Zoom2/Zoom3 是退化区间（同一点），可能是遗留/占位；未测其比较规则（是否用 `<`/`>=` 分档而非区间包含）。
- `ZoomNone` = `[-15000000,-15000000]` → 永远不在区间（明确的『不显示』哨兵）。
- `ForFx` 系列上限多为 1,000,000（Zoom1234ForFx 例外为 0..15000000）；`ZoomSelection` 上限 408500；`Zoom4_Etiquette` 上限 20000；`ZoomScale*`=420000..420000；`ZoomCompanyIcon`=1000..420000。
- `VisibilityControlByFloat` 只出现在 2 条 CommandZone 范围（#1 .99、#2 .01），都 IMPR[0]→`$/M3D/Shader/AreaFillOpacity`；该路径在 **2664 个 ndfbin 的 EXPR 里 0 命中、EXE 字符串 0 命中** → 是未解析的求值器/引擎内置名，语义未知。
- `IsSoundLayer` 的 4 条（#53..#56）不导出、无名字：`#53` 仅 IsSoundLayer；`#54/55/56` SoundLayerToUse=1/2/3。

## 4. 谁在用这些可见性范围（数据侧）

everything 里直接 import `$/GFX/Visibility/…` 的字段共 **71 次 / 14 条路径**（其中 4 次是 #115031.ItemList 的 4 项；其余 67 次在 Gfx/Path/Label/Circle/常量类）：

| slot | 路径 | 次数 | 用户类 |
|---|---|---|---|
| 4 | `$/GFX/Visibility/AllRanges/Zoom1234` | 33 | TGfxDescriptorInfoPanelEtiquette3D×14, TMetaCircleDrawer×7, TGfxDescriptorPath×6, TGfxDescriptorPathZonePortee×4, TGfxDescriptorDebugLabel×2 |
| 5 | `$/GFX/Visibility/AllRanges/ZoomSelection` | 7 | TMetaCircleDrawer×7 |
| 47 | `$/GFX/Visibility/AllRanges/Zoom34_Infanterie_Low` | 1 | TBaseUniteConstantes×1 |
| 53 | `$/GFX/Visibility/AllRanges` | 1 | THelperVisibility×1 |
| 58 | `$/GFX/Visibility/AllRanges/Zoom12bis` | 10 | TGfxDescriptorPath×7, TRuseChronoLabelDescriptor×3 |
| 64 | `$/GFX/Visibility/AllRanges/Zoom123` | 5 | TGfxDescriptorInfoPanelEtiquette3D×4, TRuseChronoLabelDescriptor×1 |
| 195 | `$/GFX/Visibility/AllRanges/Zoom34` | 2 | TGfxDescriptorDebugLabel×2 |
| 196 | `$/GFX/Visibility/AllRanges/Zoom3ForWG` | 2 | TGfxDescriptorInfoPanelEtiquette3D×2 |
| 197 | `$/GFX/Visibility/AllRanges/Zoom2ForWGandUpper` | 1 | TGfxDescriptorInfoPanelEtiquette3D×1 |
| 198 | `$/GFX/Visibility/AllRanges/Zoom1` | 5 | TGfxDescriptorInfoPanelEtiquette3D×4, TVisibilityRangeContainer×1 — 其中 1 次就是 #115031.ItemList[0]；另 4 个用户是 #113562/#113565/#113568/#113571 的 VisibilityRange。 |
| 274 | `$/GFX/Visibility/AllRanges/Zoom2` | 1 | TVisibilityRangeContainer×1 — #115031.ItemList[1]。 |
| 275 | `$/GFX/Visibility/AllRanges/Zoom3` | 1 | TVisibilityRangeContainer×1 — #115031.ItemList[2]。 |
| 276 | `$/GFX/Visibility/AllRanges/Zoom4` | 1 | TVisibilityRangeContainer×1 — #115031.ItemList[3]。 |
| 278 | `$/GFX/Visibility/AllRanges/Zoom234` | 1 | TGfxDescriptorTexte×1 — #115038 TGfxDescriptorTexte.VisibilityRange（光标信息文字）。 |

- 最多用户：`Zoom1234`（33 次）→ `TGfxDescriptorInfoPanelEtiquette3D` 14、`TMetaCircleDrawer` 7、`TGfxDescriptorPath` 6、`TGfxDescriptorPathZonePortee` 4、`TGfxDescriptorDebugLabel` 2。
- **#115031 的 4 条范围在 everything 内的其他用户**：`Zoom1`(slot198) 另有 4 个 `TGfxDescriptorInfoPanelEtiquette3D`（#113562/#113565/#113568/#113571）；`Zoom2/3/4` 在 everything 仅 #115031 使用。**但在 vfx_bank**，`Zoom2/Zoom3/Zoom4` 各另有 1 个 `TTimeServerWithVisibilityRange` 使用（另：`Zoom1234`×2、其余 18 条 Fx/Avion/Infanterie 范围各 1）→ 改这 4 条仍会波及 vfx_bank 时基。
- **THelperVisibility.RangeList（IMPR 53）= `$/GFX/Visibility/AllRanges` 整表（56 项）**，不是其中任何一条。改 RangeList 只要换该字段的 raw slot（如 4 选 Zoom1234），只影响那一个字段。
- **vfx_bank 的 21 个 `TTimeServerWithVisibilityRange`**：每个有 `TimeServer`(OREF→TTimeServer)、`VisibilityRange`(IMPR→AllRanges 某条)、`DebugInfo`(字符串)；DebugInfo 文本就是 zoom 集合（见 §3.3）→ 这是『范围名=缩放档』以及『范围被非 Gfx 系统消费』的强证据。

## 5. EXE 静态证据

对象：`data/orig/WarGame3.exe.orig`，30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`（与安装路径 `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe` 的 hash 相同）。以下都是反汇编/字节复核（可用 PE VA 复现）：

| 项 | 地址 / 值 |
|---|---|
| TVisibilityRangeContainer RTTI 名串 | VA 0x1E46A7C（` .?AVTVisibilityRangeContainer@Eugen@@`）；TypeDescriptor 0x1E46A74 |
| COL / vtable | COL 0x1B54538；主 vtable 0x197C224（vtable[0]=0x7F5A60 析构；vtable[2]=0x7143F0 返回 class registry 0x2026EAC） |
| 构造 | 0x7F9620：`push 0x1c` 分配；this→vtable 0x197C224；this+0xc/+0x14/+0x18 清零 → 对象 0x1c B |
| 类注册对象 | 0x2026EAC（名字串 0x197C24C）；类名 getter 0x7F6010 |
| ItemList 字段注册 | 0x7FB290：offset **+0xc**、name 串 0x197C268 `ItemList`、factory 0x7F0500；属性对象 vtable 0x197C3F8、TD 0x1E46EE0 = `TPropertyFastAndDumbReadWriteField<evector<refptr<TVisibilityRange>>>` |
| TWorldInterface.VisibilityRangeZooms 注册 | 0xBB96CD push 0x48（offset **+0x48**）→ push name 0x19B9F04 → 0xBB96D6 call **0x7147B0**（与 THelperVisibility.RangeList 同工厂 = same property type）；TWorldInterface 注册块起 0xBB9630 |
| TWorldInterface | RTTI 名串 0x1ED0F1C（TD 0x1ED0F14）、COL 0x1BB5EEC、vtable 0x19B9B60；singleton 全局指针 **0x2036854**；ctor 0xBB7700；dtor 0xBB10xx/0xBB1Axx |
| TVisibilityRange | 名串 0x1E469D8（TD 0x1E469D0）、COL 0x1B54438、vtable 0x197C174、ctor 0x7F9510（0x48 B）；字段偏移 AltitudeMin +0x28、AltitudeMax +0x2c、VisibilityControlByFloat +0x30、_Seuil +0x34、IsSoundLayer +0x1e、SoundLayerToUse +0x24；注册块 0x7FB1F0..0x7FB28E |
| TVisibilityRangeManager | 0x1E469F8/0x1E46A00，singleton 全局 0x2027390；vtable 0x197C1A8（仅析构）；ctor 会把新 range 加进 `[0x2027390]+0x18` 的全局列表（0x7F9510）→ 仅生命周期登记 |
| THelperVisibility RangeList | 同型属性 `TProperty…<refptr<TVisibilityRangeContainer>>`，+0x38，factory 0x7147B0，属性 vtable 0x196CA28（旧档；E-001c 仅改 NDF 目标） |

**读点搜索（未定论）**：TWorldInterface singleton 指针 0x2036854 在 `.text` 只有 **7 处**引用：0xA98E55、0xBB115D、0xBB117E、0xBB1A8C、0xBB1AAD、0xBB7690、0xBDBC22。已有读取是 `+0x1c`（HelperVisibility，0xA98E5E）和 `+0x2c`（0xBDBC22），**没有读 +0x48**；其余是 ctor/dtor。→ `VisibilityRangeZooms` 没有被这条全局指针直接消费（可能是反射属性/其它缓存指针/遗留字段，未证）。另外对全 `.text` 7,343,261 条指令做 disasm_lite 线性扫描（[reg+0x28]/[reg+0x2c] 命中 84,815 条），按地址聚类后**没有能确证归因于 TVisibilityRange 的比较函数**（同偏移的模式遍布全书）；不能据此说『没人读』。

## 6. 运行期字段（EXE）

| 名称 | 类型 | 位置 | 是否 NDF | 说明 |
|---|---|---|---|---|
| `ItemList` | evector<refptr<TVisibilityRange>> | TVisibilityRangeContainer +0xc（12 字节 evector，随后 +0x14 容量？） | 是（唯一声明属性） | 属性对象 TPropertyFastAndDumbReadWriteField<evector<refptr<TVisibilityRange>>>；工厂 0x7F0500；注册块 0x7FB290。 |
| `(unknown +0x18)` | 构造时清零 | TVisibilityRangeContainer +0x18 | 否（schema 无属性） | 构造 0x7F9620 把 +0xc/+0x14/+0x18 都清零，对象大小 0x1c；+0x18 可能是 evector 的第 3 个成员或 padding。未作为 NDF 字段出现，不要写。 |

## 7. 怎么用 / 怎么改（编辑器与写回）

### 7.1 定位

它不是模块、不在单位链：没有 ClassNameForDebug / _ShortDatabaseName，也不在 T-34 BFS 内。只能按对象 id/类查，或从全局根进：**TWorldInterface #115030（`$/GFX/Everything/WorldInterface`，top=True）→ VisibilityRangeZooms → #115031**。`/unit` 的单位页看不到它（属于全局界面簇 #115029..#115038）。

### 7.2 读

- `#115031.ItemList` 4 项（对应 Zoom1..4），只决定 TWorldInterface.VisibilityRangeZooms 的 4 条范围。
- 要全量目录（56 条）：读 visibility.ndfbin 的 `$/GFX/Visibility/AllRanges`（同文件 OREF 数组）；例如 `TBaseUniteConstantes.VisibilityRangeInfanterie` 就是这表里的 `Zoom34_Infanterie_Low`。
- 元素对象的 6 个字段值见 §3；`VisibilityControlByFloat` 只 2 条 CommandZone 范围有。

### 7.3 改容器 / 改范围（重要）

1. **改『用哪几条』**：改 `#115031.ItemList[i]` 的 raw 4 字节 **import slot**（字段值），例如 `198`→`4`（Zoom1→Zoom1234）或 `198`→`58`（Zoom12bis）。这只改该字段（其它字段各自的 slot 值不变）。需要保持 `09 00 00 00 aa aa aa aa` 结构；`tran:` 文本是旧显示误读，**`NdfEditor.set_scalar` 不支持 T_TRANSTABLE**（只支持数值/Bool），要写只能 raw patch 或专门的 import 写回工具。
2. **不要改 IMPR slot 的路径**：everything 的 IMPR 是文件级映射；slot 198 同时被 4 个 TGfxDescriptorInfoPanelEtiquette3D.VisibilityRange 用。改 `IMPR[198]` 的路径会连它们一起改。新路径需新增 slot（IMPR 树节点 + 引用它的字段 raw slot）。
3. **改范围的数值**：改 visibility.ndfbin 的 TVisibilityRange 对象（#3 Zoom1、#4 Zoom2、#6 Zoom3、#8 Zoom4）的 `AltitudeMin/AltitudeMax/VisibilityControlByFloat/VisibilityControlByFloat_Seuil`。这些对象是**按路径 import 全局共享**的（不是 OREF）：Zoom1 还有 4 个 InfoPanel 用户；Zoom2/3/4 各有一个 vfx_bank 的 TTimeServerWithVisibilityRange 用户。要单消费者试验只能『复制 TVisibilityRange + 新导出名 + 新 import slot』（不是 clone+改指针）。
4. **THelperVisibility.RangeList 的正确值是 `$/GFX/Visibility/AllRanges`**（raw slot 53，56 项）。不要填 #115031（4 项 Zoom 组，是 TWorldInterface.VisibilityRangeZooms 的目标，不是 RangeList 的目标）。
5. **OREF 是文件内对象 id**：TWorldInterface.VisibilityRangeZooms（OREF）只能指向 everything.ndfbin 的对象；everything 里唯一的 TVisibilityRangeContainer 就是 #115031。想换另一个容器必须在 everything 里新造（clone #115031 的 ItemList 等）。把 OREF 指到其它文件的 id 会解析成 everything 里同 id 的无关对象。

## 8. 对旧档/旧结论的更正（E-001 / E-001c）

- THelperVisibility（batch37，docs/modules/deep/THelperVisibility.json 与 .md）：把 RangeList 写成 `TRAN[53] UILayer_3D_Label`，并据此说『本库无同名 TVisibilityRangeContainer / #115031 不是它 / 目标的容器定义不在 everything.ndfbin』。按 DEEP_ERRATA E-001c：raw 53 是 IMPR，路径 $/GFX/Visibility/AllRanges，目标是 visibility.ndfbin #0 —— 它正是 TVisibilityRangeContainer（56 项 #1..#56）。所以旧档的『RangeList 目标不是 TVisibilityRangeContainer』等句作废：它就是一个 TVisibilityRangeContainer。
- THelperVisibility 旧档把 #115031.ItemList 的 4 项写成 `TRAN[198] FX_Binder_Smoke_Screen`、`TRAN[274] CalqueArray_2DInterface_debug`、`TRAN[275] DebugInfo_Scene`、`TRAN[276] LayerArray_UIDebug3D`（层 token）。实际 IMPR：198→Zoom1、274→Zoom2、275→Zoom3、276→Zoom4（visibility.ndfbin #3/#4/#6/#8，TVisibilityRange，高度窗见 all_ranges_56）。『层』说法作废。
- THelperVisibility 旧档『同类型 (TVisibilityRangeContainer) 在 NDF 中仅有 #115031』只在 everything.ndfbin（126,019 对象）范围内成立；全 VFS 有 3 个容器（everything #115031、visibility #0 AllRanges、ui/components #0 AllRanges）。
- 本档还确认：TWorldInterface.VisibilityRangeZooms 的类型是 TPropertyFastAndDumbReadWriteField<refptr<TVisibilityRangeContainer>>（注册 +0x48，工厂 0x7147B0；与 THelperVisibility.RangeList +0x38 的工厂/类型相同）——所以 THelperVisibility.RangeList 与 #115031 的『目标类型相同』没说错，但对象不是同一个而是 visibility #0。
- docs/modules/deep/TGfxDescriptorTexte.md 提到 TVisibilityRange 在 visibility 56 / gamefx 1 / vfx_bank 2；全 VFS 重扫得出再加 components 56，共 115 个 TVisibilityRange。它的 VisibilityRange=refptr<TVisibilityRange> 结论不变。

## 9. 坑（pitfalls）

- 『1 实例』只是 schema_reference 的 everything.ndfbin 口径：全 VFS（NDF_Win_131544.orig，2664 个 ndfbin 全扫）有 3 个 TVisibilityRangeContainer（everything #115031 / visibility #0 / components #0）与 115 个 TVisibilityRange（visibility 56、components 56、vfx_bank 2、gamefx 1）。
- ItemList 的 4 个元素是 0x09+0xAAAAAAAA 的 IMPR import，不是 ObjectReference，也不是普通 TRAN 字符串（E-001）；旧显示 `TRAN[198] FX_Binder_Smoke_Screen` 等 4 个名字全错。解析后是 $/GFX/Visibility/AllRanges/Zoom1..4。
- 旧 THelperVisibility 深档（batch37）关于本类的句子要按 E-001c 重读：RangeList 的 raw 53 → IMPR → $/GFX/Visibility/AllRanges → visibility.ndfbin #0（它就是一个 TVisibilityRangeContainer，含 56 项）。旧『UILayer_3D_Label / 本库无同名对象 / 它不在 everything 外 / RangeList 目标不在 everything.ndfbin』这几句作废。THelperVisibility 深档在 2026-12-22 errata 里已改标签，但其正文旧句未全部重写。
- 别把 #115031 当作 THelperVisibility.RangeList 的候选：它是另一容器（4 项，Zoom1..4），由 TWorldInterface.VisibilityRangeZooms 独占。
- ItemList 在 visibility/components 两处的 56 项是 ObjectReference，在 everything #115031 是 import：同一属性/同一运行期类型，但 NDF 编码随『同文件/跨文件』不同；不能按元素 NDF 类型判定字段类型。
- 不可写 `tran:` 文本：core/ndf_edit.py 的 NdfEditor.set_scalar 只支持数值/Bool 标量（不支持 T_TRANSTABLE）。要改 import 需保持 09+AAAAAAAA+u32 slot 的 4 字节值并确保目标出现在 IMPR 树；要改路径本身得改 IMPR ReferenceTree，属于写回工具的另一层。
- IMPR slot 是文件级共享的：改一个字段 raw slot 只影响该字段，但改某个 slot 在 IMPR 树里的路径会影响所有用该 slot 的字段（everything 的 198 有 5 个用户）。『新路径』必须新增 slot。
- TVisibilityRange 的高度默认是 0 而不是缺失/-∞：构造函数把 +0x28、+0x2c 等清零（0x7F9510）。所以 Zoom4 的最小高度实际是 0（未填），Zoom1234 / Zoom34 / Zoom234 等也都从 0 开始。
- AltitudeMin/Max 的单位与参照未证：只是 Float32 raw；若沿用社区距离口径 raw÷74.2857=m，则 420000≈5.65 km、130000≈1.75 km、6000≈81 m、15000000≈202 km（推断，不是实测；不要把米值直接写回）。
- 『ZoomX = 在缩放档 X 生效』有 vfx_bank TTimeServerWithVisibilityRange.DebugInfo 字符串（1_2_3_4/3_4/1_Avion/…）和 SeuilZoom*/ForWG 名字作强旁证，但是否拿相机高度比较、是否用对象高度、边界开闭都未反汇编到/未实测。Zoom2 和 Zoom3 的 [420000,420000] 这种退化区间为何如此（是否旧数据）也没解释。
- TWorldInterface 的 VisibilityRangeZooms（+0x48）不在已定位的直接读点里：singleton 指针 0x2036854 的 7 处 .text 引用中，只有 0xA98E55（+0x1c HelperVisibility）、0xBDBC22（+0x2c）与构造/析构；没有 [+0x48] 的读取。它可能只被通用属性反射使用，也可能当前是遗留字段——未证。
- 不要和 TGfxDescriptor*.VisibilityRange 的单个 TVisibilityRange import 混：那 67 个字段可直接指向任意一条范围路径（如 Zoom1234），不是容器；本类只被 #115030 的字段 OREF 使用。
- 改 visibility.ndfbin 的 TVisibilityRange 会全局扩散（例如 Zoom1234 的 AltitudeMin/Max 被 everything 33 个字段 + vfx_bank 时基共享）。要单消费者试验只能复制对象 + 新导出名 + 新 import slot。
- ui/components.ndfbin 的 $/UI/Components/AllRanges 无任何 OREF/IMPR 引用（2664 个 ndfbin 扫描），看起来是死副本；不要以为改它会影响 UI（未实测）。
- 本类不是单位模块，也不是 THelperVisibility：不能在 T-34 / 模块表里加它；它是全局界面对象（WorldInterface）下的字段目标。

## 10. 测试规格（全部 not_run；子 Agent 不启动游戏，由 lead 统一通道执行）

### VRC-T1 · not_run

- **做什么**：备份 everything.ndfbin；只改 #115031.ItemList 的 raw import slot（保持 09 00 00 00 aa aa aa aa 结构）：A 组把 [0] 的 slot 198→4（Zoom1→Zoom1234），B 组把 [1]/[2] 交换（274↔275），C 组把 [0] 198→58（Zoom12bis）。每次只做一个字段、只影响该字段（改 slot 数值不会动别的字段）。进遭遇战/回放，在 4 档 zoom 来回滚动，录屏+截图对照：4 个 TGfxDescriptorInfoPanelEtiquette3D (#113562/113565/113568/113571，同样用 slot 198——改 slot 值的单字段版本不会动它们) 的界面装饰/标签，是否随 #115031 的条目改变而改变。
- **结果 / 判读**：not_run。判读：只改容器某项 → 某档可见元素/标签出现或消失 = 容器被真实消费且条目有序（Zoom1=第 0 项）；完全无变化 = VisibilityRangeZooms 可能是遗留/未被消费，需再测（VRC-T2/5 区分）。若游戏崩溃/加载报错 → import slot 写坏或该 slot 被强类型解析（回退）。

### VRC-T2 · not_run

- **做什么**：单独克隆一份 visibility.ndfbin（实验副本）：把 TVisibilityRange #3 Zoom1 的 AltitudeMax 15000000→420000（即复制成与 Zoom2 同值），观察一切使用 slot 198 的 4 个 TGfxDescriptorInfoPanelEtiquette3D 装饰 + #115031 的变化：在什么相机高度下出现/消失。再做反向：把 #3 的 AltitudeMin 420000→0。
- **结果 / 判读**：not_run。判读：若这些界面元素的可见相机高度窗口从『≥420000』变为与 Zoom2 相同 → AltitudeMin/Max 是当前相机高度（zoom）区间，边界是含端点；若无变化/异常 → 比较对象不是相机高度、或有额外逻辑（如对象自身高度/Seuil）。注意这会同时影响 4 个 InfoPanel 与容器（共享路径 Zoom1），不是单变量到单个对象。

### VRC-T3 · not_run

- **做什么**：验证 THelperVisibility 的修正：clone #18559→hv1，只把 hv1.RangeList 的 raw import slot 53 改成 4（$/GFX/Visibility/AllRanges/Zoom1234；4 只影响该字段）或 58（Zoom12bis）；其余不变。把 TPathAndArrowSizeMultiplierHelper #18551.HelperVisibility 或 TWorldConstantes #115029.HelperVisibility 临时指向 hv1（一次一个，先备份），在战斗/回放里看 3D 标签/路径/射程圈在哪些 zoom 档还显示。
- **结果 / 判读**：not_run。判读：换到 Zoom1234（全域 0..15000000）或 Zoom12bis 后 helper 相关显示的出现/消失会改变 → RangeList 确实是 TVisibilityRangeContainer（AllRanges 或单条范围作为 selected set）参与可见性过滤；不变 → RangeList 可能未被读取（与旧档『+0x38 只出现在赋值/析构』一致）或语义不同。不要直接把 #115031 填到 RangeList（它只是 4 项 Zoom 组）。

### VRC-T4 · not_run

- **做什么**：验证 TTimeServerWithVisibilityRange 与范围名 ZoomX 的关系：备份 vfx_bank.ndfbin；把 #463 TTimeServerWithVisibilityRange.DebugInfo='3_4' 的 VisibilityRange import 118（Zoom34）改成 127（Zoom1234）或 124（Zoom3）；在战斗/回放中让某些 FX/效果（TimeServer 控制的对象）在 zoom1–4 下运行，观察它们的更新速度/暂停行为随 zoom 档是否改变（可录制帧时间/动画速度）。
- **结果 / 判读**：not_run。判读：只改 #463 的 range 后更新行为从『zoom3/4 才用该 time server』变为『zoom1/2 也用（Zoom1234）』→ 强证据且给出范围名的缩放档位含义；若完全不变 → TTimeServerWithVisibilityRange 未被使用时基，或按别的方式选择。也可反向测：改 vfx_bank 里某条范围对象的 AltitudeMin/Max。

### VRC-T5 · not_run

- **做什么**：验证 ui/components.ndfbin 的 $/UI/Components/AllRanges 是否为死数据：备份 components.ndfbin；把它的 #3 Zoom1 的 AltitudeMax 15000000→420000；进出任何 UI（兵牌、面板、3D UI 标签），特别对比『使用 Gfx 描述符 VisibilityRange 的标签』与 UI 侧显示。
- **结果 / 判读**：not_run。判读：无任何变化 → 该 56 项副本无消费者（与全 VFS 无 OREF/IMPR 引用一致）；有变化 → UI 侧也在运行时按名/直接使用它，需记录命名空间 $/UI/Components/AllRanges 与 $/GFX/Visibility/AllRanges 是两套。

### VRC-T6 · not_run

- **做什么**：验证 TVisibilityRange 缺省 AltitudeMin=0 而不是 -∞：克隆 visibility.ndfbin；把 #8 Zoom4 的 AltitudeMax 420000→1000（不改 AltitudeMin，本来缺省），以及把 #13 Zoom123 的 AltitudeMin 200000→0；在远处/近处观察使用这些路径的 Gfx 元素的可见高度范围。
- **结果 / 判读**：not_run。判读：若 Zoom4 在高于 1000 的高度消失、但低到 0 仍显示（没有因为缺省变成 -∞）→ 省略字段等价于构造函数清零的 0；若低处也消失 → 省略可能被引擎当 -∞ 或另有默认，推翻本档默认假设。

## 11. 未知项（open questions）

- AltitudeMin/AltitudeMax 到底与什么量比较（当前相机高度？目标/单位高度？投影高度？），是否包含端点、用 min<=x<=max 还是别的规则？未找到读点/未测（VRC-T2）。
- TWorldInterface.VisibilityRangeZooms（+0x48）与 TVisibilityRangeContainer.ItemList 在运行时由哪段代码消费？TWorldInterface singleton 0x2036854 的 7 处 .text 引用没有读 +0x48；可能是属性反射/别处缓存的 TWorldInterface 指针/遗留数据——未证。
- 为什么 Zoom1=420000..15000000、Zoom2=Zoom3=420000..420000、Zoom4=0..420000？是否 Zoom2/3 为遗留/退化数据，抑或比较规则不是简单的区间包含（例如分档查找/优先级）？SeuilZoom1=SeuilZoom2=420000 同理。
- 单位：raw 与米的换算是否同单位距离（÷74.2857）？420000≈5.65 km 的相机高度在游戏里是否合理？未实测。
- VisibilityControlByFloat 的 $/M3D/Shader/AreaFillOpacity 在 2664 个 ndfbin 的 EXPR 与 EXE 字符串里都 0 命中——它从哪里解析？阈值 .99/.01 与哪个浮点比较？
- 全 VFS 的 3 个容器为何有 2 份 56 项同值副本（visibility 与 components）？UI 副本是否真的无消费者（仅按名/指针表）？
- TTimeServerWithVisibilityRange（vfx_bank 21 项）如何选择当前应使用的 TimeServer？是按范围名字符串判断、还是拿 TVisibilityRange 的 Altitude 比较？与 Zoom 档更新的具体公式？
- TVisibilityRangeContainer 运行时对象 +0x18 槽是什么（ctor 清零，对象 0x1c）？是否 evector 的 cap/allocator 尾部或另一个非 NDF 字段？
- TVisibilityRange 的 SoundLayer 项（#53..#56，IsSoundLayer=True/SoundLayerToUse 1..3）怎么被消费？是否有个『声音层编号→音量/音色』的关联表？
- 这些范围（尤其 Zoom*/ForFx/Infanterie/Avion）在游戏内分别影响哪类渲染对象或音效/时基？用户可见后果未测。
- t34 无关系。是否需要把本类加入 /unit 的全局根页面？当前 unit 编辑器只走单位引用链，看不到它。

## 12. 证据与复核数字

- 数据（everything.ndfbin 1,578,004 B，SHA-256 6b829a65…9dc2c8；126,019 对象 / 375 类 / 1,996 条属性声明）：class_id 298 = TVisibilityRangeContainer，唯一实例 #115031（offset 0x1093e12），top=False，无 ClassNameForDebug / _ShortDatabaseName / EXPR 导出路径。唯一属性 prop 1656 ItemList，值 List[4]，原始元素 [0x09+AAAAAAAA+198, 274, 275, 276]。唯一 OREF 入边 = TWorldInterface #115030.VisibilityRangeZooms（prop 1645，17 字段第 7 个）。T-34 BFS 295 对象不含它；反向闭包 2 对象（#115030,#115031），根 #115030 入度 0。
- IMPR 复核：everything 的 IMPR 树 328 slot；198→$/GFX/Visibility/AllRanges/Zoom1、274→Zoom2、275→Zoom3、276→Zoom4；53→$/GFX/Visibility/AllRanges（THelperVisibility.RangeList）。#115031 的 4 个 item 都是 0x09+0xAAAAAAAA 的 import，不是对象 id/普通 TRAN 名。EXE 侧对应 TPropertyFastAndDumbReadWriteField<evector<refptr<TVisibilityRange>>>（vtable 0x197C3F8，TD 0x1E46EE0）。
- visibility.ndfbin（从 data/orig/NDF_Win_131544.orig 读出的 pc\ndf\patchable\gfx\visibility.ndfbin；1722 B，SHA-256 9afe4105…d54bd6；70 对象 / 3 类）：#0 = TVisibilityRangeContainer，top=True，export $/GFX/Visibility/AllRanges，ItemList 56 个 ObjectReference → #1..#56（全为 TVisibilityRange）。#1..#52 有名字（52 条），#57..#69 为 13 个 TEugBInteger（SeuilZoom* 阈值常量），#53..#56 是无名声音层项。EXPR 名把 #3=Zoom1、#4=Zoom2、#6=Zoom3、#8=Zoom4。
- TVisibilityRange 全 56 条统计：AltitudeMin 显式 38/56（18 条缺省→构造 0），AltitudeMax 56/56 显式；VisibilityControlByFloat + _Seuil 仅 2 条（#1 ZoomCommandZone2=.99、#2 ZoomCommandZone=.01，均 IMPR[0]→$/M3D/Shader/AreaFillOpacity）；IsSoundLayer=True 4 条（#53..#56，其中 SoundLayerToUse 1/2/3 三条 + 一条缺省 0）。SeuilZoom 13 常量：420000/130000/6000/0/200000/600000/100000/420000/420000/600000/130000/60000/0（详见 seuil_zoom_constants_13）。
- 全 VFS 重扫（NDF_Win_131544.orig，2664 个 ndfbin，0 解析错误）：TVisibilityRangeContainer = 3 个（everything 1 / visibility 1 / ui\components 1）；TVisibilityRange = 115 个（visibility 56 / ui\components 56 / vfx_bank 2 / gamefx 1）。三个容器中只有 visibility #0 有 IMPR 用户（THelperVisibility.RangeList）；components #0 无任何 OREF/IMPR 用户，且 56 条范围与 visibility 同名同值；everything #115031 只有 1 个 OREF 用户。
- everything 里直接 import 可见性范围的字段共 71 次（14 个不同路径；其中 4 次是 #115031.ItemList 的 4 项，其余 67 次）：Zoom1234×33、Zoom12bis×10、ZoomSelection×7、Zoom123×5、Zoom1×5、Zoom34×2、Zoom3ForWG×2、Zoom34_Infanterie_Low×1、AllRanges×1（THelperVisibility）、Zoom2ForWGandUpper×1、Zoom2×1、Zoom3×1、Zoom4×1、Zoom234×1。用户是 Gfx/Path/Label/Circle 描述符与 TBaseUniteConstantes。
- vfx_bank.ndfbin：21 个 TTimeServerWithVisibilityRange（各 TimeServer OREF + VisibilityRange import + DebugInfo 字符串）；VisibilityRange 覆盖 20 条范围（Zoom34/Zoom234/Zoom1234ForFx/Zoom4/Zoom1ForFx/Zoom2/Zoom3/Zoom12ForFx/Zoom123ForFx/Zoom1234×2/Zoom1_AvionForFx/Zoom2_Avion/Zoom3_Avion/Zoom4_Avion/Zoom12_AvionForFx/Zoom123_AvionForFx/Zoom234_Avion/Zoom1234_AvionForFx/Zoom12_InfanterieForFx/Zoom34_Infanterie），DebugInfo 字符串与 Zoom 集合逐项吻合（'3_4','2_3_4','1_2_3_4','1_Avion'…）→ 缩放档位语义的强旁证。
- gamefx.ndfbin：1 个 TVisibilityRange（$/GFX/Everything/TestColliderForTestShot/collider/localVisibilityRange，AltitudeMax=130000），被 2 个 TProjectileColliderForTest.VisibilityRange 引用；vfx_bank 的 2 个 TVisibilityRange（#4632 无名、#4641 同名路径，AltitudeMax=130000）分别被 TProjectileColliderForTest #4630/#4639 引用 → 这类范围也用于测试碰撞体可见性，说明不是只给 Gfx 名称表用。
- EXE（WarGame3.exe.orig 30,103,040 B，SHA-256 fe70e785…82ecde；与安装版 hash 一致）：TVisibilityRangeContainer RTTI 名串 0x1E46A7C / TD 0x1E46A74 / COL 0x1B54538 / vtable 0x197C224 / ctor 0x7F9620（alloc 0x1c）/ class registry 0x2026EAC / prop reg 0x7FB290（offset 0xc, name 0x197C268, factory 0x7F0500）。TWorldInterface.VisibilityRangeZooms reg 0xBB96CD–0xBB96D6：offset 0x48, name 0x19B9F04, factory 0x7147B0（与 THelperVisibility.RangeList 同型）。TVisibilityRange RTTI 0x1E469D8/COL 0x1B54438/vtable 0x197C174/ctor 0x7F9510（alloc 0x48）；字段偏移 +0x28/+0x2c/+0x30/+0x34/+0x1e/+0x24。
- 静态读点搜索：TWorldInterface singleton 0x2036854 的 .text 引用 7 处（0xA98E55,0xBB115D,0xBB117E,0xBB1A8C,0xBB1AAD,0xBB7690,0xBDBC22），没有 [+0x48]；对 [reg+0x28]/[reg+0x2c] 的全 .text 7.34M 指令线性扫描（disasm_lite，0x28/0x2c 共 84,815 条命中）与按函数聚类没定位到可归因于 TVisibilityRange 的比较函数（结果不确定）→ 运行时消费路径仍未知。
- TWorldInterface #115030 没有 OREF 入边、没有 $/GFX/Everything/WorldInterface 的 import 用户；#115031 不是 TOPO 根（top=False）、没有导出名。

## 13. 来源

- data/reports/schema_reference.json → TVisibilityRangeContainer：objects=1、props 1 条 `ItemList` type=List used=total=1 fill=1.0 samples=["List[4]"]（meaning 自动直译）。
- data/schema/unit_schema/class_schema_all.json：TVisibilityRangeContainer {objects:1, property_count:1, ItemList:{types:[List], occurrences:1}}。
- docs/UNIT_SCHEMA.md:589（`TVisibilityRangeContainer | 1 | 1 | ItemList`）；同文件 592–600 为相邻 TWorldInterface / TPathDrawingManager 等。
- docs/NDF_DATA_GRAMMAR.md:57–80（0x09 Reference 与 0xAA.. TransTableReference 的旧读法；本次按 DEEP_ERRATA E-001 改为 IMPR 解释，不以此处的旧 TransTableReference 读法为语义）。
- docs/modules/DEEP_PLAN.md §2（深度档案字段与验收标准；tests 只写规格、不启动游戏）。
- docs/modules/DEEP_ERRATA.md E-001、E-001c（0x09+0xAAAAAAAA = IMPR import；THelperVisibility.RangeList raw 53 → $/GFX/Visibility/AllRanges；旧 TRAN 名作废）与 E-001d。
- docs/modules/deep/THelperVisibility.json（batch37）+ THelperVisibility.md：旧档的 RangeList/UILayer_3D_Label 与 #115031 段须按 E-001c 重读（本档 §8 列出具体更正）；它的 EXE 字段偏移/工厂（RangeList +0x38 / 0x7147B0 / vtable 0x196CA28）仍可用。
- docs/modules/deep/TGfxDescriptorTexte.md:87–107（记录 visibility.ndfbin 56、gamefx 1、vfx_bank 2 个 TVisibilityRange；VisibilityRange=refptr<TVisibilityRange>）——本轮全 VFS 重扫复现并加上 components 56。
- docs/modules/deep/TGfxDescriptorUnderCursor.md、TPathDrawingManager.md 等：确认 #115029–#115038 全局界面描述符簇与 TWorldInterface 的 17 字段。
- archive/shelved/reverse_engineering/re_rtti.txt:2796–2842（TProperty…<refptr<TVisibilityRange>> 等），3647–3681（TVisibilityRange / TVisibilityRangeManager / TVisibilityRangeContainer / evector 属性），3657 附近（TTimeServerWithVisibilityRange）。
- archive/research/WRG-Patcher-src/src/ndf/composition/wire/ReferenceTree.h:88–117（IMPR ReferenceTree 读取：token,slot,count；路径拼接）与 NativeValueLayout.h:94–99（0x09+0xaaaaaaaa=IMPORT）。
- data/orig/NDF_Win_131544.orig 内：pc\ndf\patchable\gfx\visibility.ndfbin（1722 B，70 对象/3 类，#0 AllRanges 56 项）、pc\ndf\patchable\gfx\everything.ndfbin（#115031）、pc\ndf\patchable\ui\components.ndfbin（#0 AllRanges 56 项）、pc\ndf\patchable\vfx_bank.ndfbin（21 TTimeServerWithVisibilityRange + 2 TVisibilityRange）、pc\ndf\patchable\gamefx.ndfbin（1 TVisibilityRange）。
- data/orig/WarGame3.exe.orig（SHA-256 fe70e785…82ecde；与安装路径 EXE 相同）：RTTI/字符串/反汇编位置见 exe_evidence 与 §6。
- archive/shelved/reverse_engineering/re_xrefs.pkl（预生成指令 xref；本轮只用来核对有绝对地址的指令，未直接用于 0x28/0x2c 字段读点结论）。
- web_search 2026-12-22 关键词："Wargame Red Dragon TVisibilityRange AltitudeMin AltitudeMax VisibilityRange modding"、"Wargame Red Dragon visibility.ndfbin AllRanges Zoom1 Zoom2 Zoom3 Zoom4"、"Wargame Red Dragon ndfbin VisibilityRangeContainer ItemList"、"TVisibilityRange Eugen NDF"、"Wargame Red Dragon SeuilZoom OR Zoom12bis OR Zoom2ForWGandUpper" → 只有通用游戏/视野/缩放页面和 github ResidentMario/wargame-data（单位数据字典，未列本类），无字段级/类级命中；未采信任何无关结果。
- archive/research/WGRD-Mod-Toolkit-src/…/parameters/{visuals,interface}.md、archive/research/rd_mod-src/development/docs/*：先前 THelperVisibility 深档已 grep 过 HelperVisibility|RangeList|TVisibilityRangeContainer 0 命中；本轮未发现与 TVisibilityRangeContainer/TVisibilityRange 的字段级说明。

---

_dossier: data/modules/deep/TVisibilityRangeContainer.json；作者 deep-visibilityrange；更新 2026-12-22_
