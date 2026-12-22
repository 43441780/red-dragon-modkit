# TWreckageAndLodSelector · 残骸与 LOD 选择器

> **深度档案（DEEP_PLAN §2）** · 2026-12-22 · 作者 `deep-wreckagelodselector` · 状态 **needs_test** · 置信度 **确定**（结构 / 字段 / 取值 / 引用 / 计数 / 共享 / 版本；阈值与画质联动的语义见 §2、§6、§10）
>
> 机器可读版：[TWreckageAndLodSelector.json](../../../data/modules/deep/TWreckageAndLodSelector.json)
> 数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读全量重算）+ `data/reports/schema_reference.json` + `data/orig/_ndfL_131544.orig`（2,664 个 ndfbin 全包扫描）与另 10 个 `_ndfL_*.orig` 版本 + `data/orig/NDF_Win_131544.orig` 的 `scene.ndfbin` + `data/orig/WarGame3.exe.orig` + `archive/shelved/reverse_engineering/re_rtti.txt`。**本轮未启动游戏、未改 NDF；14 条实验全部 `not_run`（§9）。**
> Timeline：tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375`
> 旧中文标签：`残骸与细节层级选择器`（`archive/shelved/projects/editor/zh_labels.json` L1824；`archive/shelved/tools_legacy/editor_zh_labels.py` L343）。

> **⚠️ E-001（先读）**：`0x09 + 0xAAAAAAAA` 是 **IMPR import 引用**，不是 TRAN 字符串下标。`Camera` / `CameraMoverManagerModernWarfare` / `OptionalLimit` 的旧显示 `TRAN[3] DefaultWorld` / `TRAN[93] CommonTexture_MotherCountryFlag_RFA` / `TRAN[94] CommonTexture_MotherCountryFlag_DAN` **全部作废**；按 IMPR 解析分别是 `$/M3D/Scene/CameraPrincipale`、`$/Camera/CameraMoverManager`、`$/GraphicOption/ModelQuality/Value`。本档一切 import 结论按 `docs/modules/DEEP_ERRATA.md` E-001 重读。

## 0. 一句话

**`TWreckageAndLodSelector` 是 `TDepictionTemplate.Selector` 的 6 档（不是 5 档）残骸 / LOD 选择器：全库仅 1 个对象 `#58999`（top=True），14 个字段 = 4 个距离阈值（存活 20000/45000、残骸 10000/25000）+ 6 个档位键（high/mid/low/wreckedhigh/wreckedmid/wreckedlow）+ 2 个相机 import + `OptionalLimit`（→ 图形选项 `$/GraphicOption/ModelQuality/Value`）+ `CommandNameWhenOptionChanges`（= `model_quality` 选项的 OnOptionChange 命令名）。它被 1,832 个 `TDepictionTemplate` 共享（1,831 个六档 + 1 个只有 high 的孤立模板 #114918），其中 1,829 个能由 `TUniteAuSolDescriptor` 主外观直接走到，另 3 个是无主孤立链；它是载具 / 飞机 / 军舰 / 直升机主外观的通用 LOD 选择器，步兵武器与乘员用 `TLodSelector #94256`。**

- **6 档，不是 5 档**：声明了 6 个 `*Key`；1,831 个模板的 `DepictionAlternatives` 都是 6 条，顺序 `[high, mid, low, wreckedhigh, wreckedmid, wreckedlow]`。第 1,832 个模板 **#114918** 只有 `[high]` 一条（孤立链，见 §5.4）。
- **1 个对象，不是 1,832 个**：实例只有 `#58999`；1,832 是 `TDepictionTemplate.Selector` 的入边 / 模板数，1,829 是直接单位，2,192 是旧 bigmek 的反向闭包口径（见 §4）。
- **0 条 ObjectReference 出边**：3 个 IMPR import + 4 个 Float32 + 7 个 TableString；它不直接引用 descriptor / mesh / operator / action。
- **新发现（相对 TLod 深档）**：`OptionalLimit` 不是距离，而是 `$/GraphicOption/ModelQuality/Value` → `clustergraphicvalues.ndfbin` #153 `TEugBMutableInteger`（Value=2）；`CommandNameWhenOptionChanges` 恰是 `gameoptionsinterface.ndfbin` #44 `model_quality` 选项的 `CommandNames[0]`；RTTI 有 `TNamedCallbackItem<TWreckageAndLodSelector, OnOptionChange>`。→ 本类跟「模型品质」图形选项联动（§6），精确算法未测。
- **没有 `LowNoneLimit` / `NoneKey`**：不像 `TLodSelector` 那样有「远到消失」的 none 档；最低档是 `low` / `wreckedlow`。`MidLowLimit` 也不同（TWreckage 45000 vs TLod 125000）。
- **典型样本**：`Unit_T34_85M #19914 → Modules['ApparenceModel'] #28611 → carrier #41578 → template #53658 → Selector #58999`（§5.3 全量 6 档表）。
- **跨版本**：11 个 `_ndfL_*.orig` 每包都只有 1 个本类、14 值全同（仅 import raw slot 随导入表变）；对象 id 53380→56012→56213→56215→58999，模板数 1,679→1,750→1,832。

## 1. 在对象图里的位置

```text
TUniteAuSolDescriptor Unit_T34_85M #19914
└─ Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #28611
   └─ Depiction → TTimelyReceiverFactoryCarrier #41578
      └─ DepictionTemplate → TDepictionTemplate #53658
         ├─ DepictionAlternatives[6]
         │    #70657 high        → #70658 mid   → #70659 low
         │    #70660 wreckedhigh → #70661 wreckedmid → #70662 wreckedlow
         │    → TDepictionDescriptor.MeshDescriptor
         │         #87908 (T-34) / #87909 (T-34_MID) / #87910 (T-34_LOW)（live 与 wrecked 共用）
         │    → MeshDescriptor → TResourceMultiMaterialMesh {FileName, UsefulnessMask}
         ├─ Operators[8] / Actions[11]
         └─ Selector → TWreckageAndLodSelector #58999 ★（本类，全库 1,832 模板共用）
                        ├─ 4× Float32 距离阈值
                        ├─ 6× TableString 状态键
                        ├─ Camera → $/M3D/Scene/CameraPrincipale
                        ├─ CameraMoverManagerModernWarfare → $/Camera/CameraMoverManager
                        ├─ OptionalLimit → $/GraphicOption/ModelQuality/Value
                        └─ CommandNameWhenOptionChanges = "DepictionDistanceToCameraBasedSelector::OnOptionChange"
```

- **不是模块**：没有 `ControllerName` / `Selection` / `Default`；不在 `TUniteAuSolDescriptor.Modules` 下，也不是 `TModuleSelector`。唯一直接入口是 `TDepictionTemplate.Selector`。
- **叶子**：0 条 ObjectReference 出边；只有 3 个跨文件 import 和 11 个标量/字符串。模板 → 描述符 → mesh 是下游的兄弟分支，不由本类持有。
- 距单位：T-34 强连 `unit → TApparenceModelModuleDescriptor → carrier → TDepictionTemplate → Selector`（4 跳；若从 Modules 键算起即 5 跳）。
- 其他 1,828 个直接宿主同构（`TUniteAuSolDescriptor` 主外观）。步兵不走本类：`GroupeCombat → TWeaponModelHolder → TTimelyReceiverFactoryCarrier → TDepictionTemplate.Selector = TLodSelector #94256`。

## 2. 声明属性（全部 14 个，14/14 全填）

来源：`data/ndf/everything.ndfbin` 的 PROP 表 class_id=164（PROP 1005–1018）与 `schema_reference.json` 一致（objects=1, props=14, used/total 14/14, fill=1.0）。声明顺序 = 对象实际顺序：

`Camera → CameraMoverManagerModernWarfare → OptionalLimit → HighMidLimit → MidLowLimit → WreckedHighMidLimit → WreckedMidLowLimit → CommandNameWhenOptionChanges → HighKey → MidKey → LowKey → WreckedHighKey → WreckedMidKey → WreckedLowKey`

| 属性（PROP id） | 类型 | 唯一实例值 | 含义 / 改法 |
|---|---|---:|---|
| **`Camera`** (1005) | TransTableReference → **IMPR import** | raw slot 3 → `$/M3D/Scene/CameraPrincipale` | 相机上下文 import。→ `scene.ndfbin` 导出 #1 `TCameraWithMover`（top）→ InitialDataRecord #2 `TCameraDataRecordRTTI`：Position (−1.01,−1.01,200000)、Direction (0.7071,0.7071,0)、Up (0,0,1)、Fov 0.785398、FrontClipping 1000、BackClipping 5000000。基类名 `TDepictionDistanceToCameraBasedSelector` + 本字段支持「阈值是到主相机的距离」读法；实际照哪台相机 / 是否参与计算未测。**照抄 import；旧 `TRAN[3] DefaultWorld` 作废。** |
| **`CameraMoverManagerModernWarfare`** (1006) | TransTableReference → **IMPR import** | raw slot 93 → `$/Camera/CameraMoverManager` | 相机移动管理器 import。→ `_ndfL_131544.orig` 的 `pc/ndf/patchable/misc/basecamera.ndfbin` 导出 **#54 `TCameraMoverManagerModernWarfare`**（top，14 字段：ResetCameraMoverManagerCommandName、CameraMoverCoc、CameraPathMover、CameraMoverTarget、CameraMoverTargetShowRoom0/1、CameraMoverEditor、CameraMoverDynamicCampaign、Camera(import)、TransitionDuration、TransitionEffectIntensity、TransitionEffectCenter、SaveMainPrincipal、TransitionEffectTypeKey）。四个带相机的 selector 类同值。**照抄；旧 `TRAN[93] CommonTexture_MotherCountryFlag_RFA` 作废。** |
| **`OptionalLimit`** (1007) | TransTableReference → **IMPR import** | raw slot 94 → `$/GraphicOption/ModelQuality/Value` | **不是距离阈值**：指向图形选项「模型品质」的当前 Int32。→ `clustergraphicvalues.ndfbin` 导出 **#153 `TEugBMutableInteger {Value=2}`**（top）；owner 为 #152 `TVariable {_ShortDatabaseName='ModelQuality', Object→#153, PropertyName='Value', Variability→$/Variability/GraphicsDevice}`。同一路径也是 `gameoptionsinterface.ndfbin` #44 `TIntegerOptionFlashDescriptor`（IdName=`model_quality`）的 `CurrentValue`；选项取值为 0=`ValLow`、1=`ValMid`、2=`ValHigh`。详见 §6。**照抄；旧 `TRAN[94] CommonTexture_MotherCountryFlag_DAN` 作废。** |
| **`HighMidLimit`** (1008) | Float32 | 20000.0 | 存活态 high↔mid 距离阈值（推断）。全库只有 TLod + TWreckage 声明，两边同为 20000；同族 Missile/Pylon 的 HighLimit 多数也是 20000。比较对象/单位是否 cm/是否平方/含不含等号均未测。**clone 后改；保持 0<HighMidLimit<MidLowLimit。** |
| **`MidLowLimit`** (1009) | Float32 | 45000.0 | 存活态 mid↔low 阈值（推断）。TWreckage 45000，TLod 125000，两套不同，别混用。**clone 后改；保持 HighMidLimit<MidLowLimit。** |
| **`WreckedHighMidLimit`** (1010) | Float32 | 10000.0 | 残骸态 high↔mid 阈值（推断）。只有本类声明；10000 = 存活 HighMidLimit 的 1/2 → 残骸更早落中模（前提：残骸态确实用该组阈值）。**clone 后改；0<WreckedHighMidLimit<WreckedMidLowLimit。** |
| **`WreckedMidLowLimit`** (1011) | Float32 | 25000.0 | 残骸态 mid↔low 阈值（推断）。25000 ≈ 存活 MidLowLimit 45000 的 0.56。**clone 后改；阈值未实测，别当米/秒。** |
| **`CommandNameWhenOptionChanges`** (1012) | TableString | `DepictionDistanceToCameraBasedSelector::OnOptionChange`（STRG 19818） | 命名命令（字符串，不是函数指针）。与 `gameoptionsinterface.ndfbin` #44 `model_quality` 的 `CommandNames` 完全同串；#44 的 `CurrentValue` 指向与 `OptionalLimit` 相同的 `$/GraphicOption/ModelQuality/Value`。RTTI 有 `TNamedCallbackItem<TWreckageAndLodSelector, OnOptionChange>`（另 TLod、基类各一）→ 支持「model_quality 变更时回调本 selector 的 OnOptionChange」读法。**照抄，别改大小写/双冒号。** |
| **`HighKey`** (1013) | TableString | `high`（STRG 5909） | 存活 high 档的 SelectorId 键。1,831 个六档模板第 0 项 + 孤儿 #114918 唯一项 = 1,832 条引用位；对应 1,832 个互异 descriptor。**改名同步 descriptor.SelectorId；别写下标。** |
| **`MidKey`** (1014) | TableString | `mid`（STRG 19798） | 存活 mid 档键；1,831 条模板槽 → 1,827 个不同 descriptor（4 个共享组）。 |
| **`LowKey`** (1015) | TableString | `low`（STRG 19807） | 存活 low 档键；1,831 条模板槽 → 1,827 个不同 descriptor。 |
| **`WreckedHighKey`** (1016) | TableString | `wreckedhigh`（STRG 19809） | 残骸 high 档键；1,831 条模板槽 → 1,831 个不同 descriptor（无共享）。 |
| **`WreckedMidKey`** (1017) | TableString | `wreckedmid`（STRG 19810） | 残骸 mid 档键；1,831 条模板槽 → 1,827 个不同 descriptor。 |
| **`WreckedLowKey`** (1018) | TableString | `wreckedlow`（STRG 19811） | 残骸 low 档键；1,831 条模板槽 → 1,827 个不同 descriptor。 |

**没有的字段**（不要硬加；严格 schema 会拒绝）：`LowNoneLimit`、`NoneKey`、`PhysicalProperty`、`HighLimit`、`HighLimitFar`、`ClassNameForDebug`、`DescriptorId`、`SelectorId`、`Choices`、`Default`、`Pylons` 等。`UNIT_SCHEMA.md` L535 只列了前 6 个属性名（是显示截断），实际 14 个，`schema_reference` 的 props=14 是对的。

### 2.1 两个容易误读的字段

- **`OptionalLimit`** 名字像「可选上限（距离）」，但它的 IMPR 目标是一个 `TEugBMutableInteger`（可写 Int32），owner 是 `ModelQuality/Value` 图形变量。这是本档相对 TLod 深档最重要的新发现（§6）。
- **`CommandNameWhenOptionChanges`** 在 `TLodSelector` 的 EXE 字段串块里也出现，但 TLod 的 NDF 对象只有 9 个属性、**没有**这两个字段；TWreckage 的 NDF 对象则明确有。EXE 串块（0x1594EF0）在 `TLodSelector` 后列出 `OptionalLimit`、`HighMidLimit`、`MidLowLimit`、`LowNoneLimit`、`CommandNameWhenOptionChanges`、`HighKey`、`MidKey`、`LowKey`、`NoneKey`，0x15952A4 又列 `TWreckageAndLodSelector` + `Wrecked*` 字段——像是基类共享字段，但 **NDF 严格 schema 只认本类 14 个属性**；不要给 TLod 硬加。

## 3. 唯一实例与版本口径

| 项 | 值 |
|---|---|
| class_id | **164** |
| 实例 / id | **1 个：#58999** |
| top | **True**（offset 10,105,711） |
| 字段 | 14 个，顺序/值见 §2；14/14 填满 |
| DebugName | 无（没有 `ClassNameForDebug`） |
| ObjectReference 出边 | 0 |
| ObjectReference 入边 | **1,832**（全部来自 `TDepictionTemplate.Selector`） |
| 全包（`_ndfL_131544.orig`，2,664 个 ndfbin） | **只有** `pc\ndf\patchable\gfx\everything.ndfbin` 含本类（1 个 #58999）；无场景/地图/组件副本。2,664 文件、297,026 对象，0 解析失败 |

**版本表**（每包全 ndfbin 扫描：都只有 `everything.ndfbin` 里的 1 个本类；字段值全同，只有 raw import slot 随导入表重排）：

| 包 | selector id | 引用它的模板数 | Camera raw | CMMW raw | OptionalLimit raw |
|---|---:|---:|---:|---:|---:|
| `_ndfL_48574/49125/49964.orig` | 53380 | 1,679 | 3 | 91 | 92 |
| `_ndfL_58710.orig` | 56012 | 1,750 | 3 | 92 | 93 |
| `_ndfL_59095.orig` | 56213 | 1,750 | 3 | 92 | 93 |
| `_ndfL_59638/68335/72352/116084.orig` | 56215 | 1,750 | 3 | 92 | 93 |
| `_ndfL_130278.orig` | 58999 | 1,832 | 3 | 93 | 94 |
| `_ndfL_131544.orig`（当前） | 58999 | 1,832 | 3 | 93 | 94 |

- 抽查 48574 / 58710 / 59095 / 131544 的 IMPR：3 个路径始终是 `$/M3D/Scene/CameraPrincipale`、`$/Camera/CameraMoverManager`、`$/GraphicOption/ModelQuality/Value`（slot 只是重排）。
- 旧 bigmek `class_schema_all.json`：1 object / 14 props；`all_units_property_stats.json`：`units_using=2192`（= 反向闭包，见 §4.3）。
- **不要硬编码 #58999**：id 跨版本变（见上表）。

## 4. 引用关系（全库扫描）

### 4.1 谁引用它

递归展开 126,019 个对象的 `ObjectReference` / List / MapList / Map 后：**指向 #58999 的边 1,832 条，全部来自 `TDepictionTemplate.Selector`**，对应 1,832 个不同模板、每个 1 条；1/1 被用、0 未用。**没有第二个类/字段直接指向它**。本类 0 条出边。

### 4.2 1,832 个模板 → 单位（直接/间接）

| 组 | 数量 | 入口 | 说明 |
|---|---:|---|---|
| carrier 模板 | 1,832 | `TDepictionTemplate.Selector` ← 1,832 个不同 `TTimelyReceiverFactoryCarrier.DepictionTemplate` | 其中 1,829 个 carrier 被 `TApparenceModelModuleDescriptor.Depiction` 引用，并各被 1 个 `TUniteAuSolDescriptor.Modules` 直接引用；3 个 orphan carrier 无入引用 |
| 直接单位 | **1,829** | 1,829 个 `TApparenceModelModuleDescriptor.Depiction` → 1,829 个 `TUniteAuSolDescriptor` | **全部是 `TUniteAuSolDescriptor` 主外观**；不是全部 1,832 个模板 |
| 其中还带 | 678 模板有 SubDepictions；389 有 SubDepictionGenerators；41 有 Constants | | 1,830 有 Operators；1,832 全有 Actions |
| 闭包 | 2,192 `TUniteAuSolDescriptor` / 13,173 对象 | 反向全 ObjectReference BFS | 旧 bigmek `units_using=2192` = 闭包（含经共享 TLimitationPerUnit / TWargameNationDeck / Transportable 等的反向边）；**不是直接宿主 1,829** |
| 孤立 | 3 模板 | #114918 / #114997 / #115008 | 上游 carrier #114917 / #114996 / #115007 均 0 入引用 |

- 全库 2,204 个 `TUniteAuSolDescriptor`：1,829 走本类，**372 个步兵**（Modules 有 GroupeCombat，无 ApparenceModel）走 `TWeaponModelHolder → TLodSelector`，**3 个**主外观用 `TDebugDepictionSelector #18562`：`Unit_AH1_Cobra_Sidewinder #20305`、`Unit_MI24_Hind #20417`、`Unit_HEMTT_E3 #113400`。
- 1,829 个直接单位的 Factory 分布：8→398、13→323、7→264、9→231、3→195、10→188、11→165、12→65；`UnitMovingType`：6→539、5→516、3→292、8→258、7→143、2→49、9→32（均只读，数值分类见 UNIT_SCHEMA；这里只作为覆盖面）。
-  helicopters：262 架直升机中 260 架主模板用本类（#58999），2 架用 TDebug；详见 THeliApparenceModuleDescriptor 深档。
- 本类**不**被任何 `TWeaponModelHolder` 直接引用（步兵武器/乘员走 TLod），也不被 `TMissileCarriageSubDepictionMissileInfo` / `TDepictionPylonSet` 引用。

### 4.3 同族 5 类（`TDepictionTemplate.Selector` 全部分布）

| Selector 类 | 对象数 | 模板数 | 声明属性 | 阈值 / 键 |
|---|---:|---:|---:|---|
| `TDepictionMissileSelector` | 55 | 2,103 | 5 | HighLimit/HighLimitFar + PhysicalProperty + Camera×2 |
| `TDepictionPylonSelector` | 1（#102871） | 22 | 4 | HighLimit 20000 / HighLimitFar 60000 + Camera×2 |
| `TLodSelector` | 1（#94256） | 828 | 9 | HighMidLimit 20000 / MidLowLimit 125000 / LowNoneLimit 250000 + high/mid/low/none |
| **`TWreckageAndLodSelector`** | **1（#58999）** | **1,832** | **14** | HighMidLimit 20000 / MidLowLimit 45000 / WreckedHighMidLimit 10000 / WreckedMidLowLimit 25000 + 6 键 + OptionalLimit + CommandNameWhenOptionChanges |
| `TDebugDepictionSelector` | 1（#18562） | 390 | 0 | 无（仅 high） |
| **合计** | **59** | **5,175** | | = 全库 TDepictionTemplate 总数 |

- `Camera` / `CameraMoverManagerModernWarfare` 在四类带相机的 selector 中全同值（IMPR 路径相同）。
- **只有 TLod** 声明 `LowNoneLimit` / `NoneKey`；**只有 TLod + TWreckage** 声明 HighMidLimit / MidLowLimit / high/mid/low 三个键；**只有 TWreckage** 声明 wrecked* 三键 / 两阈值 / OptionalLimit / CommandNameWhenOptionChanges（NDF 字段；EXE 串块另说）。
- 不要跨族换 Selector 而不改 alternatives：TLod 4 键、TWreckage 6 键、Missile/Pylon 2 键、Debug 1 键。
- 两个选择器都是 `TDepictionDistanceToCameraBasedSelector` 家族（RTTI 有基类名；两者都有 `TNamedCallbackItem<…, OnOptionChange>`），但 **TLod 的 MidLowLimit 125000 / 有 LowNoneLimit，TWreckage 的 MidLowLimit 45000 / 有 wrecked 三档**；只有 HighMidLimit=20000 相同。

## 5. 模板契约与数据画像（1,832 个）

### 5.1 核心契约

- **1,831 个模板**：`DepictionAlternatives` 长度 6，`SelectorId` 序列 == `[high, mid, low, wreckedhigh, wreckedmid, wreckedlow]`；**10,986/10,986 条与 6 个 `*Key` 一致，0 失配、0 模板内重复**。
- **1 个模板 #114918**：只有 1 条 `[high]`（SelectorId=high，与 HighKey 一致，但缺 5 档）；carrier #114917 0 入引用 → 孤立。
- 10,987 个 descriptor 槽位 → **10,971 个不同 descriptor**；refcount 分布 `{1:10,963, 4:4, 2:4}`；8 个 descriptor 共享（§5.4）。
- 所有 descriptor 都有 `SelectorId` + `MeshDescriptor` + `AdditionalMaterialTags`（本子集 10,971 个 descriptor 全部三个都有）；属性组合仅 2 种：
  - `SelectorId + MeshDescriptor + AdditionalMaterialTags + DisabledOperators`：**9,139**
  - `SelectorId + MeshDescriptor + AdditionalMaterialTags`：**1,832**（全是 high）
- `DisabledOperators`：**high 0/1,832 写**；非 high **9,139/9,139 全写**。按 distinct descriptor 的 SelectorId 分布：
  - mid：11 名 ×1,822、13 名 ×5
  - low：14 名 ×1,697、16 名 ×119、18 名 ×11
  - wreckedhigh：14 名 ×1,831
  - wreckedmid：14 名 ×1,822、16 名 ×5
  - wreckedlow：14 名 ×1,699、16 名 ×117、18 名 ×11
- 模板属性组合 9 种（含全 1,832）：`Actions+DA+Operators+Selector` 1,089；`+SubDepictions` 344；`+SubDepictionGenerators+SubDepictions` 309；`+SubDepictionGenerators` 47；`+Constants+SubDepictionGenerators+SubDepictions` 20；`+Constants+SubDepictionGenerators` 13；`+Constants+SubDepictions` 5；`+Constants` 3；`Actions+DA+Selector`（无 Operators）2。
- 1,832 全有 `Actions`（22,261 条，每模板 3–56）；1,830 有 `Operators`（无的是 #114997/#115008）；678 有 `SubDepictions`；389 有 `SubDepictionGenerators`；41 有 `Constants`。Operators 长度分布：0→2、3→98、4→94、5→39、6→137、7→602、8→431、9→307、10→102、11→13、12→3、13→2、15→1、19→1。
- **live / wrecked 共用 mesh**：1,831/1,831 个六档模板的 `high↔wreckedhigh`、`mid↔wreckedmid`、`low↔wreckedlow` 三对 `MeshDescriptor` 都是**同一对象**，FileName 相同。改 FileName 会同时改 live 与 wrecked（先 clone）。
- 三档 FileName 区分度：**1,805** 个模板 high/mid/low 三个 FileName 互不相同；**24** 个三者 same；**2** 个 high=mid（low 不同）。想看切档，优先选三档文件不同的模板。
- TOPO：#58999 **top=True**；1,832 个模板 **0 top**；10,971 个 descriptor **0 top**。照原样，别批量补 top。

### 5.2 descriptor / 共享的精确清单

| descriptor | SelectorId | 父模板数 | 父模板 → 单位 |
|---|---:|---:|---|
| #68078 | mid | 4 | #52161 → Unit_P4_Milan_2_FR #19610；#54467 → Unit_UAZ_469_Faktoria #20083；#54475 → Unit_UAZ_469_Konkurs #20085；#54479 → Unit_UAZ_469_Konkurs_M_URSS #20086 |
| #68079 | low | 4 | 同上 4 模板 |
| #68081 | wreckedmid | 4 | 同上 4 模板 |
| #68082 | wreckedlow | 4 | 同上 4 模板 |
| #71064 | mid | 2 | #53857 → Unit_T72B #19953；#53863 → Unit_T72B1 #19954 |
| #71065 | low | 2 | 同上 2 模板 |
| #71067 | wreckedmid | 2 | 同上 2 模板 |
| #71068 | wreckedlow | 2 | 同上 2 模板 |

- 这 8 个模板**没有**共享 high / wreckedhigh；改这些 mid/low/wreckedmid/wreckedlow 的 `DisabledOperators`/`MeshDescriptor` 会波及同组 2–4 个模板，先 clone descriptor。
- 其余 10,963 个 descriptor 各只有 1 个父模板；high 与 wreckedhigh 永远独占（1,832 / 1,831 个）。
- 5 个 mid 13 名 / 5 个 wreckedmid 16 名的异常模板都是直升机：`#55859`（Unit_Bell_206_ANZ #20342）、`#55899`（CH136 #20352）、`#56040`（JetRanger #20388）、`#56489`（OH58C_Kiowa #20481）、`#56614`（Sayfan #20510）。这是 descriptor 的 `DisabledOperators` 数据特性，不是选择器字段。

### 5.3 标准样本：T-34 #53658 的六条

| # | SelectorId | descriptor | mesh | mesh FileName | DisabledOperators |
|---:|---|---:|---:|---|---:|
| 0 | `high` | #70657 | #87908 | `GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin` | 无（high 一律不写） |
| 1 | `mid` | #70658 | #87909 | `…/RDA/T-34_MID/T-34_MID.Ase2NdfBin` | 11 |
| 2 | `low` | #70659 | #87910 | `…/RDA/LODS/T-34_LOW.Ase2NdfBin` | 14 |
| 3 | `wreckedhigh` | #70660 | #87908（同 high） | 同 high | 14 |
| 4 | `wreckedmid` | #70661 | #87909（同 mid） | 同 mid | 14 |
| 5 | `wreckedlow` | #70662 | #87910（同 low） | 同 low | 14 |

- 三个 mesh 的 `UsefulnessMask` 全 = 262146；6 条 descriptor 的 `AdditionalMaterialTags` 全 = #18565（空标签）；6 条 descriptor 各自入度 1（T-34 私有），3 个 mesh 入度 2（live+wrecked）。
- T-34 的 6 条是 1,831 六档里最普通的样本（live/wrecked 共用 mesh、high 无 DisabledOperators、其余档为 14 名）。
- `mid` 11 名 = physic_impact_effect、weapon_effet_tag1..4_physic_fire_effect、Chassis、Tracks、Wheels、chaleur1..3；`low`/wrecked 14 = 再加 radar、fx_deplacement、fx_deplacement_Amphibious（详见 TDepictionDescriptor / TDepictionTemplate 深档）。

### 5.4 异常与边界样本

- **#114918**（carrier #114917，0 入引用）：`TWreckageAndLodSelector` 有 6 个键，但模板**只有 1 条 high**（第 0 项 #114919 → mesh #114916，Mi-24_Hind.Ase2NdfBin）。4 个 Operators（#58991、#74559、#74517、#74534）、16 个 Actions（weapon_effet_tag1–3 × 4 槽 + 3 个 Fx_Cadavre + 4 个 Stress）。它对应「TWreckage 6 key 却只有 high」的缺档边界（TDepictionTemplate 深档重复提到），**不要当正常模板**。
- **#114997**（carrier #114996，0 入引用）：6 条 DA 全指同一个 `Video_Maverick.Ase2NdfBin`（选择器 58999），**0 Operators**、3 个 Actions（leftVortex/rightVortex/reactor）；**#115008** 同理是 `Video_Sidewinder.Ase2NdfBin`。来源未知（Video_ 名字像过场资源）。
- 只有 #114997/#115008 没有 Operators（#114918 有 4 个 Operators）。
- 没有 `RequireOthersSkeleton` 的描述符（本 family 0 个）；TLod 的 `NoneKey` / `#94254` / `#94633` 不应出现在这里。

## 6. OptionalLimit / ModelQuality 深挖（本档新增）

这是本类最值得单独记录、也最容易被字段名误导的部分。

### 6.1 字段 → 目标对象

```text
TWreckageAndLodSelector #58999 (everything.ndfbin)
  ├─ OptionalLimit : IMPR slot 94 → $/GraphicOption/ModelQuality/Value
  │      └→ _ndfL_131544.orig: pc/ndf/nonpatchable/system3d/clustergraphicvalues.ndfbin
  │            EXPORT #153 TEugBMutableInteger { Value: Int32 = 2 }  (top=True)
  │            ↑ Object (OREF) from #152 TVariable
  │              { _ShortDatabaseName: "ModelQuality",
  │                Object: → #153, PropertyName: "Value",
  │                Variability: IMPR[0] → $/Variability/GraphicsDevice } (top=True)
  └─ CommandNameWhenOptionChanges : TableString
         "DepictionDistanceToCameraBasedSelector::OnOptionChange" (STRG 19818)

pc/ndf/patchable/gameoptionsinterface.ndfbin
  EXPORT #44 TIntegerOptionFlashDescriptor (top=True)
    IdName: "model_quality"
    Items: → #131 TConstantListProducerInteger
             Values: 0="ValLow", 1="ValMid", 2="ValHigh"
    CurrentValue: IMPR[43] → $/GraphicOption/ModelQuality/Value   ← 同一条路径
    CommandNames: [ "DepictionDistanceToCameraBasedSelector::OnOptionChange" ]  ← 完全同串
    DependenciesChain: → #132 TPresetValueAssociationInteger (preset→value 映射)
```

- 全包（2,664 个 ndfbin，0 解析失败）扫描：**只有两处**引用 `ModelQuality/Value` —— 本对象的 `OptionalLimit` 与 `gameoptionsinterface` #44 的 `CurrentValue`。因此这个选择器是「模型品质」选项的专门消费者，而不是读一个泛泛的「限制值」。
- `#153 TEugBMutableInteger.Value = 2`（当前默认；0=ValLow、1=ValMid、2=ValHigh）；`#44` 的 `ButtonType=2`，DependenciesChain 还有 12 条 preset→value 映射（#132），这里没有逐条展开。
- RTTI：`re_rtti.txt` L6209 `.?AV?$TNamedCallbackItem@VTWreckageAndLodSelector@Eugen@@$H?OnOptionChange@12@QAEXXZA@@Eugen@@`；L6202 TLod 的同名回调；L15579 `TDepictionDistanceToCameraBasedSelector` 的同名回调。三个类型说明 OnOptionChange 是家族共有回调，但 TWreckage 的 NDF 明确带着订阅名和变量指针。
- 11 个版本：`OptionalLimit` 的 raw slot 92→93→94 变化，IMPR 路径始终是 `GraphicOption/ModelQuality/Value`；`CommandNameWhenOptionChanges` 值不变。

### 6.2 能确定的与不能确定的

**能确定（数据/字符串层面）**：

- `OptionalLimit` 的类型是 import，不是 Float32；目标类 `TEugBMutableInteger` 是可写 Int32，值 2。
- 目标路径就是 `model_quality` 选项的当前值路径（同一个包内同一个 IMPR 名）；选项的 `CommandNames` 就是本对象 `CommandNameWhenOptionChanges` 的字符串。
- 存在 `TNamedCallbackItem<TWreckageAndLodSelector, OnOptionChange>` RTTI 名称（同族基类和 TLod 也有）。

**推断（未实测）**：

- `OptionalLimit` 按 `ModelQuality` 的值（0/1/2）限制 LOD 档位的选择（例如只允许某档及以上 / 按画质上限跳过 high / 或者按距离倍率微调）。字面「limit」+「OnOptionChange」指向的画质选项，让「按模型品质给 LOD 选择加可选限制」成为最强读法。
- `CommandNameWhenOptionChanges` 是选项系统用来查找回调的命令名；玩家切换 model_quality 时，引擎会调用 TWreckageAndLodSelector::OnOptionChange，使所有共用 #58999 的模板重算（但无法从静态数据确认是否每帧本来就会重算）。

**未测**：方向（低画质是否压到 low）、作用在存活/残骸哪组、0/1/2 的精确含义、是否只对某类单位生效、是否每帧计算无需回调。都放进了 open_questions 和 TWR-T04/TWR-T05/TWR-T06。

## 7. 怎么用 / 怎么改

1. **定位**：`Unit_T34_85M #19914 → Modules['ApparenceModel'] #28611 → carrier #41578 → template #53658 → Selector #58999`。其他 1,828 个直接单位同构。不要到步兵武器上找本类（那是 TLodSelector #94256）。
2. **只换模型 / 动画 / 动作**：不碰本类。clone template → 6 个 `TDepictionDescriptor` → 3 个 `TResourceMultiMaterialMesh`（high/mid/low 各一个，live/wrecked 共用），保持 6 条 `SelectorId`；按需 clone Operators/Actions/SubDepictions。改 mesh 时记得 high↔wreckedhigh 两条 descriptor 共用同一 mesh 对象。
3. **只改距离阈值**：先 clone #58999 得 S；改 `HighMidLimit` / `MidLowLimit` / `WreckedHighMidLimit` / `WreckedMidLowLimit`（存活组与残骸组各保持递增；组间没有硬约束证据）；把目标模板 `Selector` 指到 S。**绝不原地改 #58999**（1,832 个模板同时变）。
4. **单单位隔离**：只 clone selector 不够——所有引用旧 #58999 的模板都会变；必须整链 clone（TApparenceModelModuleDescriptor → carrier → template → 6 descriptors → mesh，以及所需 Operators/Actions/SubDepiction/Generator）。`core/unit_editor.py clone-module` 是浅克隆，`core/deep_clone.py` 没覆盖 carrier/template/descriptor/mesh，见 TDepictionTemplate / TTimelyReceiverFactoryCarrier 深档。
5. **改键 / 加档**：selector 的 6 个 `*Key` 与相关模板的 `TDepictionDescriptor.SelectorId` 必须同步。原版 10,986/10,986 一致；只改一边会缺档（回退未知）。别写 STRG 下标。不要拿 TLod 的 4 键集合套本类；要 6 档齐全。
6. **新建模板**：照 T-34 #53658 的 6 条数组、live/wrecked 共用三网格的最常见做法（1,831/1,831）；`high` 不写 `DisabledOperators`，mid/low/wrecked 照抄原版的 11/14 名基线（T-34 的清单）。`Selector=#58999` 或克隆；TOPO 照原样（selector top=True；模板/描述符 0 top）。`AdditionalMaterialTags` 共用 #18565 空标签，别原地改。
7. **画质联动**：`OptionalLimit` 指向玩家 model_quality 的设置值（0/1/2），`CommandNameWhenOptionChanges` 是它的回调命令名。改游戏选项是**全局**的，会影响所有 1,832 个模板；要做单单位实验必须 clone #58999 并接隔离模板（或改 clone 的 import；需保留 IMPR 引用树，见 TWR-T05）。不要把 `#153 TEugBMutableInteger.Value` 当试验变量改，它是全局图形选项当前值。
8. **验收清单**：14 个声明属性都在；正常模板 6 条 alternatives（顺序 `high,mid,low,wreckedhigh,wreckedmid,wreckedlow`）与 6 个 key 一致；无 LowNoneLimit/NoneKey；1,829 直接单位 / 3 个孤立链分清楚；#58999、8 个共享 descriptor（4+4）、4 个共享 tag 对象（#18565/#89545/#89821/#103126）都没被原地改；没有把旧 `$tran` 名写回。

## 8. 坑（按踩中概率）

1. **5 档是错的**：本类 6 个键、6 档；1,831 个六档 + #114918 仅 high（1 档）。不要按「5 档」写契约。
2. **把 1,832 当实例数**：对象只有 1 个 #58999。1,832 = 模板/入边数；1,829 = 直接单位；2,192 = 闭包。
3. **原地改 #58999**：改任一 Float32 或 Key = 1,832 个模板 / 1,829 直接单位一起变。必须先 clone，再改目标模板 `Selector`。
4. **只 clone selector 不改模板**：共享模板仍然生效；要单单位隔离得整链 clone（module → carrier → template → descriptor → mesh）。
5. **把 3 个 import 当 TRAN 改**：Camera / CMMW / OptionalLimit 是 IMPR。旧 schema_reference 的 `TRAN DefaultWorld`、`CommonTexture_MotherCountryFlag_RFA/DAN`、`data/editor/project.json` 的 `$tran`（DefaultWorld / CommonTexture_MotherCountryFlag_RFA / CommonTexture_MotherCountryFlag_DAN）、03-visual 旧说法都作废。`data/editor/project.json` 里 `twreckageandlodselector_58999` 仍是旧 `$tran` 表示，**不要在编辑器里按它写回**；按 E-001 保留 raw slot + IMPR 树。
6. **把 OptionalLimit 当距离阈值**：它不是 Float，而是指向 `$/GraphicOption/ModelQuality/Value` 的 import（TEugBMutableInteger，0/1/2）。名字误导性强；把 2 当米、把 HighMidLimit 设 2 都会出错。
7. **没有 LowNoneLimit / NoneKey**：不要给本类加（严格 schema KeyError），不要拿 TLod 的 20000/125000/250000 套用；本类 20000/45000 + 残骸 10000/25000。不要 cross-family 换 selector 不改 alternatives。
8. **阈值单位/边界未实测**：世界坐标可能是 cm（若如此 20000/45000 ≈ 200 m/450 m、10000/25000 ≈ 100 m/250 m），是否平方距离、边界含不含等号、按原点还是包围盒都未知。不要写成已验证的「米」。
9. **残骸切换未实测**：`wrecked*` 键组何时被用、是否真用 `Wrecked*` 阈值、是否会切换 DisabledOperators/mesh，均只有字段名 + TDepictionTemplate/Cadavre 间接证据。
10. **改键只改一半**：`*Key` 与 `descriptor.SelectorId` 必须双侧同步（原版 10,986/10,986，0 重复）；别写下标 5909 等。
11. **共享 descriptor**：8 个跨模板共享（#68078/#68079/#68081/#68082 各 4；#71064/#71065/#71067/#71068 各 2），全在 mid/low/wreckedmid/wreckedlow；要改先 clone 并改指。high/wreckedhigh 才永远独占。
12. **3 个孤立链不要当常用模板**：#114918（1 条 high，Mi-24 网格，4 Operators/16 Actions）、#114997（Video_Maverick，6 档 0 Operators）、#115008（Video_Sidewinder，6 档 0 Operators）；carriers 0 入引用。1,832 个模板不等于 1,832 个可达单位。
13. **直接/闭包/全部**：直接宿主 1,829 全是 TUniteAuSolDescriptor；375 个非宿主 = 372 步兵 + 3 TDebug 主外观。别拿 2,192 当「用本类的单位数」。
14. **阈值改了可能看不到**：1,805/1,831 三档 FileName 不同；24 个三档同文件、2 个 high=mid；选 T-34 或另一有三不同文件的模型，并让 mid/low 的视觉效果可见。
15. **high 不写 DisabledOperators**：1,832/1,832 high 没有该字段；9,139/9,139 非 high 有。不要照抄 TLod（TLod 描述符 0 个有 DisabledOperators）。
16. **shared tag 对象**：本子集 10,971 描述符都带 `AdditionalMaterialTags`，标签只 4 个共享对象（#18565 空、#89545 UseTriplanarMappingForDamage、#89821 HasReflection、#103126 dualquaternion）。改标签要 clone 并只改对应档（例如 246 个直升机模板只存活三档 HasReflection、wrecked 回空）。
17. **TOPO 照原样**：#58999 top=True；1,832 模板 0 top；10,971 描述符 0 top。没有「被引用即 top」；clone selector 是否必须 top 未测。
18. **id 跨版本会变**：53380→56012→56213→56215→58999，模板数 1,679→1,750→1,832；按类名找对象。
19. **旧 UNIT_SCHEMA L535 只显示 6 个属性名**（显示截断），实际 14 个；以 schema_reference 与直读为准。
20. **不要把 #153 的 Value 当测试开关**：它是全局 ModelQuality 图形选项的当前值；改了可能影响所有 1,832 模板及选项 UI。要做实验改 clone selector 的 import 或直接切游戏选项。

## 9. 实验规格（全部 `not_run`；由 lead 在统一通道执行）

| id | 做什么（都在 clone 上，先备份） | 预期 / 判定 |
|---|---|---|
| **TWR-T01** | clone #58999（S）+ clone T-34 6 档链（T）；S live 阈值设 (1000,2000)；T.Selector=S；#19914 进战斗拉镜头 | d<1000 high；1000≤d<2000 mid；d≥2000 low；记录切换瞬间相机值 → 单位/边界 |
| **TWR-T02** | S live 阈值设极大（恒 high），wrecked 设 (1000,2000)；击毁 T-34 后观察 | 毁前恒 high、毁后按 wrecked 阈值切 wreckedhigh→mid→low ⇒ wrecked 阈值与状态切换成立 |
| **TWR-T03** | S 四组：(0,2000)、(2000,1000)、(1000,1000)、负值；wrecked 也做同样 | 记录恒 high / 恒 low / 不显示 / 崩溃；判定必须递增与边界 |
| **TWR-T04** | 不改 NDF；在原版 T-34 上切换 model_quality=ValLow/ValMid/ValHigh（0/1/2）逐档看 6 档模型/阈值 | 若画质改变可用档/阈值 → ModelQuality 联动的读法成立；无变化则需考虑其它触发条件 |
| **TWR-T05** | clone S，把 OptionalLimit raw slot 94 改指 `$/GraphicOption/TextureQualityPC/Value` 的 IMPR slot；切 texture_quality | 若随 texture_quality 变 → 它是通用图形选项指针；不变 → 引擎按路径特判 |
| **TWR-T06** | clone S 把 CommandNameWhenOptionChanges 改成不存在的命令名；运行中切换 model_quality 对照原版 | 改名后不即时刷新 → 是订阅键；无差 → 另有机制 |
| **TWR-T07** | clone S/T：A 同时改 HighKey 与 high.SelectorId→highX；B 只改 S；C 只改 descriptor | A 成功、B/C 缺 high ⇒ 字符串动态匹配；A 失败 ⇒ 需另外登记 |
| **TWR-T08** | clone T 删 wreckedmid 一档；另造两条同 SelectorId 的 low；另把 #114917 接到 T-34 clone 的主外观看 #114918 | 记录缺档/重复键的回退、单档 #114918 是否只有 high 或远处消失 |
| **TWR-T09** | T-34 clone 的 Selector 换 #94256（TLod 4 键）；TLod #82688 clone 换 #58999（4 档不改） | 预期 TLod 不选 wrecked*；4 档模板缺 wrecked；不可互换 |
| **TWR-T10** | clone S：A 改 Camera slot 3→另一相机；B 改 CMMW slot 93→另一 import；C 都改 | 若切换距离/显示变 → 参与计算；不变 → 上下文句柄。CMMW 目标已定位 basecamera #54 |
| **TWR-T11** | clone S live=(1000,2000)；拉远到远超 45000/250000，确认 low 是否永不消失 | low 一直显示 ⇒ 无 none 档；某距离消失 ⇒ 另有外部上限 |
| **TWR-T12** | 对 #58999 set_scalar 写 LowNoneLimit / NoneKey / PhysicalProperty / HighLimit 等未声明字段 | 预期 KeyError/拒绝；若写进 → schema 不一致，回报 lead |
| **TWR-T13** | clone S 后删 OptionalLimit 与 CommandNameWhenOptionChanges（或留 12 字段），在 3 级 model_quality 下看切换/加载 | 若仍能切 → 可选字段；若失败/禁用 → 必需依赖 |
| **TWR-T14** | clone T-34 low #70659，从 DisabledOperators 删 radar / fx_deplacement / fx_deplacement_Amphibious；S MidLowLimit 调小让 low 可见 | 预期低模恢复这些效果 ⇒ 选中 descriptor 的 DisabledOperators 按名生效（更多是 descriptor 实验） |

## 10. 未决问题（完整 `open_questions` 见 JSON）

- **距离/单位/边界**：到 `Camera`（scene #1 `TCameraWithMover`）的直线 3D 距离还是水平/高度/投影尺寸？cm 还是 m？平方距离？边界含不含等号？按模型原点/BBox/根骨？未反汇编、未实测。
- **wrecked 何时用**：引擎在单位死亡（Cadavre）时如何切到 wrecked* 键组？是否与死亡动画、`Fx_Cadavre_*`、是否留下残骸实体有关？是否还按 `Wrecked*` 阈值换 mesh/禁算子？
- **OptionalLimit 的精确算法**：0/1/2 各自映射什么（索引上限/距离倍率/是否强制 low）？2=ValHigh 是「无限制」还是「最高细节」？对 wrecked 组是否也生效？初始化读一次还是 OnOptionChange 每次重算？
- **CommandNameWhenOptionChanges 是否按字符串匹配**：目前只有完全同串 + RTTI `TNamedCallbackItem` 存在；改它是否影响行为？它是否只是调试名？
- **为什么 wrecked 阈值更小**（10000/25000 vs 20000/45000，约一半）？残骸不直接 none 而是保 3 档？
- **键名数据驱动 / 硬编码**：10,986/10,986 只证明原版对齐；改名是否仍匹配（TWR-T07）。
- **缺档/重复键**：唯一真实样本 #114918（6 键只 high 1 条）。回退到 nearest high / 沿用上一档 / 不显示 / 报错？重复键命中哪条？
- **Camera / CMMW 的真实作用**：CMMW 目标已找到（basecamera #54，14 字段，ShowRoom0/1 目标）；是距离计算上下文、选项回调依赖，还是军械库/战场用不同 CameraMoverTarget？
- **继承/虚函数**：RTTI 有 `TDepictionDistanceToCameraBasedSelector`、`TAbstractDepictionSelector`、`TDebugDepictionSelector`、`TDepictionTemplate` 及三种 `TNamedCallbackItem<…,OnOptionChange>`；无源码，基类布局/虚函数未解。EXE TLod 字段串块也含 `OptionalLimit`/`CommandNameWhenOptionChanges`——是否基类字段？TLod NDF 无它们，是否默认生效？
- **TOPO 的含义**：为什么 selector top=True 而模板/descriptor 全 0？克隆是否必须 top=True？
- **8 个共享 descriptor** 是遗留还是有意（UAZ 四型共享 mid/low/wrecked，T-72B/T-72B1 同理）？为何 high/wreckedhigh 不共享？
- **3 个孤立链** 的来源/用途（#114918 1 档，#114997/#115008 6 档 0 Operators；carrier 0 入引用）。
- **为何 1,829 个不同 Factory 的主外观共用完全相同的阈值**？为什么直升机 260/262 用本类而步兵武器/乘员用 TLod？
- **24 个三档同文件 + 2 个 high=mid**：资源缺省还是数据错误？
- **更多补丁层/版本**：只扫了 11 个 `_ndfL_*.orig` 及 NDF_Win_131544 的 scene/basecamera/clustergraphicvalues/gameoptionsinterface；`_ZZ_*`、`_DataMap_*`、未来补丁未扫。
- **运行时副作用**：选 low/wrecked 时 `DisabledOperators` 是否真的按名禁用算子（TDepictionDescriptor 领域）；本类只决定档位键。

## 11. 证据与来源

**关键只读实测**

- class_id=164，仅 1 个实例 #58999（top=True，offset 10,105,711），14 个声明属性（PROP 1005–1018），对象 14 props，14/14 填满；属性顺序见 §2。
- 值：Camera raw 3、CMMW raw 93、OptionalLimit raw 94（三个均 IMPR）；HighMidLimit 20000.0、MidLowLimit 45000.0、WreckedHighMidLimit 10000.0、WreckedMidLowLimit 25000.0；CommandNameWhenOptionChanges `DepictionDistanceToCameraBasedSelector::OnOptionChange`（STRG 19818）；6 个 *Key = high/mid/low/wreckedhigh/wreckedmid/wreckedlow（STRG 5909/19798/19807/19809/19810/19811）。
- IMPR：3 → `$/M3D/Scene/CameraPrincipale`（scene.ndfbin EXPR #1 TCameraWithMover → #2 TCameraDataRecordRTTI：Position (−1.01,−1.01,200000)、Fov 0.785398、FrontClipping 1000、BackClipping 5000000、Up (0,0,1)）；93 → `$/Camera/CameraMoverManager`（basecamera.ndfbin EXPR #54 TCameraMoverManagerModernWarfare，top，14 props）；94 → `$/GraphicOption/ModelQuality/Value`（clustergraphicvalues.ndfbin EXPR #153 TEugBMutableInteger{Value=2}，owner TVariable #152 ModelQuality）。
- gameoptionsinterface.ndfbin #44 `model_quality`：IdName `model_quality`、Items #131 `[0 ValLow,1 ValMid,2 ValHigh]`、CurrentValue IMPR[43]→同路径、CommandNames == 本类 CommandNameWhenOptionChanges。全包 2,664 ndfbin 只找到两处引用 ModelQuality/Value（#58999.OptionalLimit、#44.CurrentValue）。
- 入边：126,019 对象全 ObjectReference 递归扫描 → #58999 入边 1,832 条全为 TDepictionTemplate.Selector（1,832 个不同模板）；没有第二类；出边 0。
- 模板：1,831 六档 + #114918 单 high；10,986/10,986 键一致、0 失配/重复；10,987 槽位 → 10,971 个不同 descriptor；refcount {1:10963,4:4,2:4}；8 共享 descriptor（§5.2）；high 无 DisabledOperators 1,832/1,832、非 high 9,139/9,139 有；9 种模板属性组合；Actions 1,832（22,261 条）/Operators 1,830/SubDepictions 678/Generators 389/Constants 41；live↔wrecked mesh 1,831/1,831 同对象；1,805 三档 FileName 不同、24 三档同、2 high=mid；模板/描述符 0 top。
- 单位：1,832 个 distinct carrier（1,829 个 TApparenceModelModuleDescriptor.Depiction→1,829 个 TUniteAuSolDescriptor；3 个 carrier 0 入引用）。直接 1,829；反向闭包 2,192 单位 / 13,173 对象；全库 2,204 个 TUniteAuSolDescriptor 中余下 372 步兵 + 3 TDebug（#20305/#20417/#113400）。
- 版本：11 包全 ndfbin 扫描 0 失败，每包仅 everything.ndfbin 1 个；id 53380→56012→56213→56215→58999；模板 1,679→1,750→1,832；14 值不变，仅 import raw slot 重排；IMPR 路径 4 版本抽查一致。
- EXE/RTTI：字段串块 0x1594EF0（TLodSelector…）与 0x15952A4（TWreckageAndLodSelector + Wrecked*）；capstone 找 .text 到字段串的 push xref（0x9B0E2D / 0x9B0E46 / 0x9B0E91 / 0x9B100D / 0x9B1026 / 0x9B1058 / 0x9B108A / 0x1497C54 / 0x1497C6D / 0x1497CB8 等，来自属性注册函数）；re_rtti.txt L6189/L6202/L6209/L15558/L15579。
- WSD：`XJU9_ZTZ_99A_CHI.unit.wsd` L354–369 完整 14 字段；`Type_85_IIA_CHI` / `XJU9_J20_CHI` / `XJU9_KJ2000_CHI` / `XJU9_FPV_Visual_CHI` 等同型块。
- 社区/文档：WGRD-Mod-Toolkit `visuals.md` L33–35 只有 Models and LODs 行（无字段）；rd_mod docs grep Wreckage/LodSelector/OptionalLimit 无结果；web_search（2026-12-22）无相关字段级公开资料。

**主要来源**

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → TWreckageAndLodSelector；`data/ndf/everything.ndfbin`；`data/orig/_ndfL_131544.orig`（+10 个版本）；`data/orig/NDF_Win_131544.orig` → scene.ndfbin；`data/orig/WarGame3.exe.orig`；`archive/shelved/reverse_engineering/re_rtti.txt`；`docs/modules/DEEP_ERRATA.md` E-001。
- 深档：[TDepictionTemplate](TDepictionTemplate.md)（六档/阈值/单位）、[TDepictionDescriptor](TDepictionDescriptor.md)（SelectorId/DisabledOperators/共享）、[TLodSelector](TLodSelector.md)（同族对照）、[TApparenceModelModuleDescriptor](TApparenceModelModuleDescriptor.md)、[TTimelyReceiverFactoryCarrier](TTimelyReceiverFactoryCarrier.md)、[TAdditionalMaterialTags](TAdditionalMaterialTags.md)、[TCosmeticChassisPortingDesc](TCosmeticChassisPortingDesc.md)、[TCosmeticCaterpillarTrackOperatorDesc](TCosmeticCaterpillarTrackOperatorDesc.md)、[TCosmeticWheelsOperatorDesc](TCosmeticWheelsOperatorDesc.md)、[TGfxDescriptorChassis](TGfxDescriptorChassis.md)、[THeliApparenceModuleDescriptor](THeliApparenceModuleDescriptor.md)、[TSubDepiction](TSubDepiction.md)。
- 浅层：[03-visual.md](../03-visual.md) L28/100/108；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L535；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) 外观链；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) depiction 段；`data/editor/project.json`（旧 `$tran` 表示）。
- 社区/仓库：`archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md` L33–35；`archive/research/rd_mod-src/.../XJU9_ZTZ_99A_CHI.unit.wsd` L354–369 以及同目录其它 .wsd；bigmek `class_schema_all.json` / `all_units_property_stats.json`（units_using=2192 闭包）。

## 12. 对旧结论的修正 / 口径

1. **不是 5 档**：`schema_reference` / PROP 表都是 6 个 *Key；1,831 个模板六档。若旧文写「5 档 keys」应改 6。
2. **`OptionalLimit` 不是距离/TRAN**：E-001 之后它是 IMPR → `$/GraphicOption/ModelQuality/Value`；并且 `CommandNameWhenOptionChanges` 与 `model_quality` 选项的 CommandNames 同串（新证据）。本档把 `OptionalLimit` 的「可选限制」翻译降级为未验证的语义，别直接当阈值。
3. **1,832 个模板 ≠ 1,832 个可用单位**：1,829 个有直接单位，3 个孤立链（#114918/#114997/#115008）。旧 bigmek `units_using=2192` 是闭包；旧 `03-visual` 的「Selector 1832」同样是模板/引用数，不是实例数（实例 = 1）。
4. **旧 `TRAN[...]` 名全部作废**：Camera/CMMW/OptionalLimit 的旧名（DefaultWorld、CommonTexture_MotherCountryFlag_RFA/DAN）以及 `data/editor` 里的 `$tran` 表示不可用于写回。
5. **TLod 与 TWreckage 阈值不能混**：只有 HighMidLimit=20000 相同；TLod 20000/125000/250000（有 LowNoneLimit/NoneKey，无 wrecked），TWreckage 20000/45000 + wrecked 10000/25000（无 none）。
6. **`UNIT_SCHEMA` L535 的属性列表不全**（仅前 6 个名字）；实际 14 个（schema_reference 与直读一致）。旧浅档若有「14 个属性没全列/只有 9 类」的说法，以本档 14 条为准。
7. **TLod 深档「CMMW 未在 scene 导出表定位」仍成立**；本档在 `basecamera.ndfbin` 找到其导出 #54 `TCameraMoverManagerModernWarfare`（与 scene 是不同文件），并定位了 `OptionalLimit` 的导出目标——补上了 TLod 当时未知的两条目标（其含义仍待测）。
8. **本类高/中/低三档并不总是不同文件**：1,805/1,831 三 FileName 不同，24 同文件、2 high=mid；不要笼统说「原版三档文件都不同」（TLod 才是多数同文件）。本类的 wrecked 三档与 live 三档则是同一 mesh 对象（1,831/1,831）。
