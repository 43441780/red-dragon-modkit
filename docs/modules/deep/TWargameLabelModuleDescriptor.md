# TWargameLabelModuleDescriptor · 战争游戏标签模块描述符（公司兵牌名 / 兵种图标 / Is* 能力标记）

> 配套 JSON（全部结构数据、key_fields、快照、测试）：[`data/modules/deep/TWargameLabelModuleDescriptor.json`](../../../data/modules/deep/TWargameLabelModuleDescriptor.json)　·　2026-12-21 · dossier_author **deep-label** · status **needs_test** · confidence **确定**（静态；运行时未测）
>
> 相关深档：[TCompanyUnitModuleDescriptor](TCompanyUnitModuleDescriptor.md)、[TUniteDescriptor](TUniteDescriptor.md)、[TModernWarfareOrderableModuleDescriptor](TModernWarfareOrderableModuleDescriptor.md)、[TModuleSelectorFilter](TModuleSelectorFilter.md)、[TUIResourceTexture](TUIResourceTexture.md)

**一句话**：`Company_*`（`TUniteDescriptor`）的 `Modules['Label']` 点到这里。它只保存公司/兵牌的名称（`CompanyName`）、兵种提示（`HintToken`）、NATO/RTS 两套兵种图标、两张未识别图标、图标名和 6 个 `Is*` 能力标记；**没有任何战斗数值**。单位本体没有 `Label` 槽，兵牌的名字、图标和 UI 能力分类其实挂在公司上。

## 0. 速查

| 项 | 值 |
|---|---|
| 实例总数 | **2,196** = 2,195 个公司标签（经 TModuleSelector）+ 1 个 BatimentGhost 直挂 #114235 |
| 声明属性 | **15**（无继承；每对象 5–11 个非缺省属性） |
| 引用者 | `TModuleSelector.Default`×2,195；`TUniteDescriptor.Modules['Label']` 直挂×1（#114233→#114235） |
| 使用它的公司 | **2,227** 家 `Company_*`（2,204 个地面单位公司 + 23 个 FOB 公司） |
| 不同 company Label selector / label | 2,195 / 2,195（1:1）；共享 1 个×23（FOB）+ 10 个×2 |
| 直接引用 | 4 个 ObjectReference 字段共 8,778 条边 → 97 个 TUIResourceTexture（NATO 47 / RTS 48 / 未识别 2） |
| 缺字段 | #114235 仅 5 字段；#94085（FOB，23 家共用）仅 8 字段 — 都是合法现状 |
| T-34 链 | `Unit_T34_85M #19914 → CompanyUnit #28610 → #41577 → Company_T34_85M #53657 → Label #70656 → #87907` |
| T-34 标签 | `32280711575` KPz T-34/85M · `935153265904` Cavalry Tank · `NATO_Armored` · **无 Is*** |

**T-34 一条线（对象页的 drill-down）**：

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
  └ Modules['CompanyUnit'] (0 基第 8 项) = TModuleSelector #28610 (CompanyUnitController)
      └ Default = TCompanyUnitModuleDescriptor #41577
          └ CompanyDescriptor = Company_T34_85M #53657 (TUniteDescriptor, 8 槽)
              └ Modules['Label'] (0 基第 1 项) = TModuleSelector #70656 (LabelController)
                  ├ Selection = [TModuleSelectorFilter #81169 → #94109]
                  │     #94109 = OR(#102816 AND(#47303 P11=2, #108459 Bool23), #47302 P11=1)
                  └ Default = TWargameLabelModuleDescriptor #87907  ← 本类（9 字段）
```

> 别混淆：**#20882 不是本类**——它是公司 `Selection` 槽共享的 `TModuleSelector`（`SelectionController` → `TSelectionModuleDescriptor #34432`，全库 4,454 次）。T-34 的 Label 是 #70656 → **#87907**。

## 1. 它做什么

### 1.1 模块位置与承担的工作

- 本类是“公司标签/兵牌说明”的数据载体，挂在**公司** `TUniteDescriptor.Modules['Label']` 上，经由 `TModuleSelector`（ControllerName=`LabelController`）到 `Default`。2,227 家 `Company_*` 每家恰好 1 条 `Label` 槽（100%），共 2,195 个不同 selector/label。全库没有把本类挂在 `TUniteAuSolDescriptor.Modules` 的样本。
- 另有 1 个同类实例 `#114235` 由 `TUniteDescriptor BatimentGhost #114233` 的 `Modules['Label']` **直挂**（无 selector，无公司）——全库唯一非公司标签；只有 5 个字段（`ControllerName`/`DisplayDescriptor`/`IsSupply`/`IsBuilding`/`CompanyName`）。
- 2195 个公司 Label selector 的 filter：`#81169`×2,194（`OR(AND(P11=2,Bool23), P11=1)`）、`#34407`×1（`P11=1`，即 FOB 共享 selector `#81100`）；**0 个 filter 带 Descriptor 覆盖**，所以恒定落 Default。含义：P11=1 恒开；P11=2 时非 FOB 要 `ParamId=23` Bool 为真、FOB 不出现（P11/Bool23 的语义仍未解，见 TModuleSelectorFilter 深档；是否真控制 Label 显隐未测）。
- 它不参与任何数值结算：没有费用、血量、射程、指挥半径等字段。`CompanyName == unit.NameInMenuToken`、`HintToken == TypeUnit.TypeUnitHintToken` 只是原版的**镜像字符串**，来源在单位/TypeUnit；`Is*` 是单位能力集合的**公司侧镜像**（见 §2.3）。
- 运行时：EXE RTTI 有 `TWargameLabelModule`、`TWargameLabelModuleDescriptor`、`TCommonGameplayUnitModuleIATo3D<TWargameUnitLogicLabelModuleData>`、`TWargameUnitLogicLabelModuleData`，以及 `TUIWargame2InGameCompanyLabel*` 一组 UI 类和 `LabelUpdaterService`。说明存在专门的局内 CompanyLabel 逻辑/渲染；但未定位到读取各字段的运行时函数（详见 §11）。

### 1.2 与 TCompanyUnit / Orderable 等的关系

| 邻接 | 方向 | 关系（数据事实） |
|---|---|---|
| 单位 `TUniteAuSolDescriptor.Modules['CompanyUnit']` → `TModuleSelector` → **`TCompanyUnitModuleDescriptor`** → `CompanyDescriptor` | 单位→公司 | 2,227 个单位各有一家私有公司；**本类不在此链的字段里**，只是公司的一个模块。要读 Label 必须继续 `company.Modules['Label']`。 |
| **`TUniteDescriptor`（公司）** | 公司本体 | 2,227 家；只有 5 个字段（DescriptorId、Modules、_ShortDatabaseName、ClassNameForDebug、UnitMovingType）——**没有名字/国别/价格字段**；公司名、图标、提示在本类。T-34 公司 8 槽：UnitListCompany / **Label** / TargetManager / StateEngine / ModernWarfareOrderable / GroupableUnit / IAStratModule / Selection。 |
| **`TModernWarfareOrderableModuleDescriptor`** | 公司命令许可 | 28 个 Bool。其中 `CanSupplyUnit`(92)、`CanLoadUnit`(287)、`CanUnloadFromTransport`、8 个 `CanAirplane*`(279)、`CanLand/CanGoUp/CanGoDown`(262) 等与 `Is*` / 单位能力同集。`IsSupply` 与 `CanSupplyUnit`、`IsPlane` 与 `CanAirplane*` 是**同集合的两种表达**。 |
| **`TTypeUnitModuleDescriptor`** | 单位 TypeUnit | `TypeUnitHintToken` 与 `HintToken` 2,227/2,227 相等；`NameInMenuToken` 与 `CompanyName`、unit.NameInMenuToken 全等。TypeUnit 有主/瘦身两件（2,227/2,204），换兵种要连主瘦件一起改。 |
| `TUnitListCompanyModuleDescriptor` | 公司兵员/编成 | `NbUniteInCompagnieToSpawn/Max` 等数量；与本类无直接引用；同一公司槽。 |
| `TUIResourceTexture` | 图标 | 4 个 ObjectReference 字段（NATO/RTS/UnidentifiedNATO/UnidentifiedRTS）的目标；共享极重（§3.3）。 |
| `TModuleSelector` / `TModuleSelectorFilter` | 包装 | Label 槽永远经 `TModuleSelector`（LabelController）；filter `#81169`（2,194 个 selector）或 `#34407`（1 个 FOB selector），都无 Descriptor 覆盖。 |
| `TCommandManagerModuleDescriptor` / `TAttacheAeroportModuleDescriptor` / `TTransporterModuleDescriptor` / `TModuleModernWarfareSupplyDescriptor` / `TBuildingModuleDescriptor` | 单位能力 | 分别与本类 `IsCommandementUnit`/`IsPlane`/`IsTransporter`/`IsSupply`/`IsBuilding` 同集（§2.3）。 |
| `TUniteAuSolDescriptor` | 单位本体 | **25 个 T-34 槽里没有 Label**。单位只通过 CompanyUnit 链间接拿到公司 Label。 |

### 1.3 为什么说“兵牌逻辑其实在公司上”

- 名字：公司 `Label.CompanyName` = 单位 `NameInMenuToken`（2,227/2,227）；`HintToken` = 单位 `TypeUnit.TypeUnitHintToken`（2,227/2,227）。兵牌展示名与兵种提示来自本类，不是单位字段。
- 图标：4 个 TUI 引用（阵营图标 + 未识别图标）只在本类；单位和 TypeUnit 都没有兵种图标字段。
- 能力分类：6 个 `Is*` 只在本类（`TUniteAuSolDescriptor` 没有这些 Bool）；与 Orderable 的 Can*、CommandManager、Transporter、Supply、AttacheAeroport、Building、UnitMovingType=6 同集。
- 公司没有 `NameInMenuToken`/`MotherCountry`/`Factory` 等字段（这些仍在单位/TypeUnit 或单位本体）；公司只多出 Label 和编成/状态/命令等模块。

## 2. 全量数据：2196 实例

### 2.1 全部 15 个声明属性的填充

| 属性 | 类型 | 填 / 2196 | 不同值 | 说明 |
|---|---|---:|---:|---|
| `CompanyName` | LocalisationHash | 2196 | 2195 | 显示名 hash；= unit.NameInMenuToken 2227/2227 |
| `ControllerName` | TableString | 2196 | 1 | 唯一值 LabelController |
| `DisplayDescriptor` | TransTableReference | 2196 | 1 | 唯一值 TRAN[98]（旧 WSD 是 109） |
| `HintToken` | LocalisationHash | 2195 | 55 | 兵种提示；= TypeUnit.TypeUnitHintToken 2227/2227 |
| `RTSTexture` | ObjectReference | 2195 | 48 | RTS/华约式 icon；48 个目标 |
| `NATOTexture` | ObjectReference | 2195 | 47 | NATO 式 icon；47 个目标 |
| `UnidentifiedNATO` | ObjectReference | 2194 | 1 | 全 → #94112（RTS 目录，交叉） |
| `UnidentifiedRTS` | ObjectReference | 2194 | 1 | 全 → #94113（NATO 目录，交叉） |
| `NATOTextureName` | TableString | 2194 | 48 | icon 名；12 个旧缩写不匹配文件名 |
| `IsCommandementUnit` | Bool | 163 | 全 True | = CommandManager 163 |
| `IsTransporter` | Bool | 286 | 全 True | = Transporter 287（公司行） |
| `IsSupply` | Bool | 71 | 全 True | = Supply / Capturable 92（公司行） |
| `IsAltitudeDependent` | Bool | 534 | 全 True | = UnitMovingType=6 541（公司行） |
| `IsPlane` | Bool | 275 | 全 True | = AttacheAeroport 279（公司行） |
| `IsBuilding` | Bool | 2 | 全 True | = Building 23（公司行） |

- 属性个数分布：**9 个×1,255、10 个×551、11 个×388、8 个×1（#94085）、5 个×1（#114235）**。没有声明外属性、也没有 15 个属性全写的实例（最多 11 个）。
- 无 `ControllerName` 或 `DisplayDescriptor` 缺失；唯一整类缺 `HintToken` 的是 #114235。
- `coverage.distinct` 里 `ControllerName`=1、`DisplayDescriptor`=1，6 个 Bool 的不同值也都只有 True。

### 2.2 id / owner / 其他分布

- 对象 id 范围 **81,170–114,235**：<90,000 有 1,683 个；[90,000,100,000) 有 510 个；≥100,000 只有 3 个（#113256 `Company_HEMTT_E3`、#113260 `Company_Mirage_IIIE2Z_SA`、#114235 BatimentGhost）。
- owner 形态：2,195 个由 `TModuleSelector.Default` 引用（T-34 式公司链）；1 个由 `TUniteDescriptor.Modules['Label']` 直挂（#114233 BatimentGhost）。
- 2,195 个 selector / 2,195 个 label 一一对应；2,227 家公司 → 2,195 个 label；2,184 个×1、10 个×2、1 个（#94085）×23；多出的 32 行 = 10×1 + 22。
- 全库 11 个共享 label；2,184 / 2,195（99.5%）的 label 对象只被 1 家使用；从公司行看是 2,184 / 2,227（98.1%）。

### 2.3 六个 Is*：对象口径 vs 公司行口径 & 集合等式

**对象口径**（label 对象数）与**公司行口径**（2,227 家公司；共享 label 展开）不同：`IsTransporter` 286/287、`IsSupply` 71/92、`IsAltitudeDependent` 534/541、`IsPlane` 275/279、`IsBuilding` 2/23；`IsCommandementUnit` 163/163。下表的 `单位数` 是用 `CompanyUnit → CompanyDescriptor` 把公司映射回单位（2,204 AuSol + 23 FOB = 2,227）后，与单位侧判据精确比较的结果（对称差 0）：

| 标记 | 对象 | 公司行 | 单位侧判据（公司→单位） | 单位数 | 对称差 |
|---|---:|---:|---|---:|---:|
| `IsCommandementUnit` | 163 | 163 | `Modules['CommandManager']` | 163 | 0 (相等) |
| `IsTransporter` | 286 | 287 | `Modules['Transporter']` | 287 | 0 (相等) |
| `IsSupply` | 71 | 92 | `Modules['Supply']` | 92 | 0 (相等) |
| `IsPlane` | 275 | 279 | `Modules['AttacheAeroport']` | 279 | 0 (相等) |
| `IsBuilding` | 2 | 23 | `Modules['Building']` | 23 | 0 (相等) |
| `IsAltitudeDependent` | 534 | 541 | `UnitMovingType=6` | 541 | 0 (相等) |

**结论**：6 个 Is* 与单位能力/属性一一同集合，没有反例（本次独立重算）：
`IsCommandementUnit` = 有 `CommandManager` 槽 = Flags 108 = Position.MustUpdateZoneIndice；
`IsTransporter` = 有 `Transporter` 槽 = 公司 `TransporterCompany` 槽（287）；
`IsSupply` = 有 `Supply` 槽 = `Capturable`（92）= 公司 Orderable.CanSupplyUnit；
`IsPlane` = 有 `AttacheAeroport` 槽 = 公司 `Airplane` 槽（279），且全部是 `UnitMovingType=6`；
`IsBuilding` = 有 `Building` 槽的 23 个 FOB（都 IsSupply）；
`IsAltitudeDependent` = `UnitMovingType=6` 的 541 = 279 固定翼 + 262 直升机（用 HeliApparence 槽/直升机判据，集合相等；IsPlane 275 个对象全在它里面）。

**重叠（label 对象）**：

| 交集 | 对象数 |
|---|---:|
| `IsCommandementUnit` ∩ `IsAltitudeDependent` | 16 |
| `IsTransporter` ∩ `IsAltitudeDependent` | 71 |
| `IsSupply` ∩ `IsAltitudeDependent` | 26 |
| `IsSupply` ∩ `IsBuilding` | 2 |
| `IsAltitudeDependent` ∩ `IsPlane` | 275 |

- 直升机：262 公司行 / 259 个对象 = `IsAltitudeDependent`−`IsPlane`（行 541−279=262；对象 534−275=259）。与 `IsTransporter` 重叠 71 个对象（72 行，含共享的 #90994）、`IsSupply` 26、`IsCommandementUnit` 16（均对象口径）。
- 没有任何 `IsPlane`∩`IsTransporter`/`IsSupply`/`IsCommandementUnit`（固定翼不能是这些）；`IsSupply`∩`IsBuilding` = 2 个对象（#94085 与 #114235），对应 23 FOB 行。

### 2.4 标志组合（对象 × 公司行）

| 同时为 True 的 Is* | 对象数 | 公司行数 |
|---|---:|---:|
| （无） | 1255 | 1258 |
| `IsAltitudeDependent` + `IsPlane` | 275 | 279 |
| `IsTransporter` | 215 | 215 |
| `IsCommandementUnit` | 147 | 147 |
| `IsAltitudeDependent` | 146 | 148 |
| `IsTransporter` + `IsAltitudeDependent` | 71 | 72 |
| `IsSupply` | 43 | 43 |
| `IsSupply` + `IsAltitudeDependent` | 26 | 26 |
| `IsCommandementUnit` + `IsAltitudeDependent` | 16 | 16 |
| `IsSupply` + `IsBuilding` | 2 | 23 |

- 无任何 Is* 的 label = 1,255 个（1,258 行），占对象 57.1%。
- 空中/固定翼组合合计 421 个对象 / 427 行 = `IsPlane`+`IsAltitudeDependent` 275 对象 / 279 行，加 `IsAltitudeDependent` 单独 146 对象 / 148 行（直升机等）。`IsPlane` 一定伴随 `IsAltitudeDependent`。
- `IsCommandementUnit` 163 行全唯一（无共享）；`IsTransporter` 除 215 个独立型外，71 个直升机运输（IsAltitudeDependent）也带它；`IsSupply` 71 个对象 = 43 独立 + 26 补给直升机 + 2 建筑（#94085/#114235）。

## 3. 每个字段讲清楚

> 完整 meaning/typical/edit_tip 在 JSON 的 `key_fields`（15 条，覆盖全部声明属性）；这里补讲数值分布、易错点。

### 3.1 ControllerName / DisplayDescriptor（接线与显示）

- **ControllerName** `TableString`：2,196/2,196 = `LabelController`；2,195 个使用它的 TModuleSelector 也全是 `LabelController`。EXE 有 `LabelControllerName` (0x15a5b0c)、`LabelModuleName` (0x19ac9d0)；RTTI 有 `TWargameLabelModule` / `TWargameLabelModuleDescriptor`。要接新 Label：selector + 描述符都写 `LabelController`。
- **DisplayDescriptor** `TransTableReference`：**全体 2,196 个 = TRAN[98] `MultiRenderTypeMaterialPack_Damage_CampWithDistAttenuation`**。而 rd_mod 旧 WSD 文本（XJU9_KJ2000_CHI）是 `$/UI/Components/UIInGameCompanyLabelResources`（本库 TRAN[109]）。目前无法确定它是旧版本差异、批量替换还是占位未用；没有任何方差可用。**不要把它当可调显示参数**；要试先克隆（WL-T6）。

### 3.2 CompanyName / HintToken（本地化 hash）

- **CompanyName**：2,196 填，2,195 个不同 hash；= 单位 `NameInMenuToken` **2,227/2,227**（含 23 FOB）。T-34 = `32280711575` = “KPz T-34/85M”；FOB = `67148` = “FOB”；`#113256` 的文案是 **“DEPRECATED”**（公司 `Company_HEMTT_E3`）。
  - **不是唯一键**：`7840268` “Su-7B” 同时用于 #93841（`Company_Su7B_CZ`，Hint=SEAD，NATO_SEAD）和 #93846（`Company_Su7_B`，Hint=Ground Attack Aircraft，NATO_CAS），Hint/图标不同。
  - **#114235 的 `25981062837` 在 21 个语言 .dic 里都没有** → 显示文本未知（该 label 的 Hint 也缺）。
- **HintToken**：2,195 填（唯缺 #114235），**55 种文本**；= TypeUnit 的 `TypeUnitHintToken` **2,227/2,227**。T-34 = `935153265904` “Cavalry Tank”。Top：`95006` Main Battle Tank (197)、`30781029611` Rifle Team (139)、`46733` Armored Personnel Carrier (120)、`52212649863732` Armored recon (106)、`12461993528` Anti-Aircraft Missile (94)、`78880` Infantry Fighting Vehicle (93)、`70347` Ground Attack Aircraft (92)。全部 55 种见附录 A。
  - Hint 是“兵种提示”（hover/分类文本），与 CompanyName 的“显示名”是两个不同词表（55 vs 2195）；不要互换。TypeUnit 全库 58 种、本类用 55 种（差了该集合外的，如“vide”/Smoke/Fire 等）。
  - 改法：两个 hash 都要 .dic；公司名三处同步（Label.CompanyName、unit.NameInMenuToken、TypeUnit.NameInMenuToken）；Hint 与 TypeUnit 主/瘦身件 `TypeUnitHintToken` 同步。

### 3.3 图标四字段 + NATOTextureName

| 字段 | 边数 | 不同 TUI 对象 | 样例（id → FileName） |
|---|---:|---:|---|
| `NATOTexture` | 2195 | 47 | #94111 → `NATO/NATO_Howitzer_Vehicle.png`; #94142 → `NATO/NATO_AA_SAM_Vehicle_RAD.png`; #94170 → `NATO/NATO_AA_Flak_Vehicle_RAD.png` |
| `RTSTexture` | 2195 | 48 | #94110 → `RTS/NATO_Howitzer_Vehicle.png`; #94141 → `RTS/NATO_AA_SAM_Vehicle_RAD.png`; #94169 → `RTS/NATO_AA_Flak_Vehicle_RAD.png` |
| `UnidentifiedNATO` | 2194 | 1 | #94112 → `RTS/NATO_Unidentified.png` |
| `UnidentifiedRTS` | 2194 | 1 | #94113 → `NATO/NATO_Unidentified.png` |

- **阵营**：字段名 `NATOTexture` / `RTSTexture` 对两套兵种图标（NATO 风 / 苏式 RTS 风）。T-34（RDA=PACT）两套都写，实际显示哪一套由阵营决定是**推断**（字段名 + 文件名目录；WL-T4 未测）。注意 RTS 目录里的文件名也叫 `NATO_*.png` 只是内部命名。
- **共享**：四字段 8,778 边 → 97 个不同 TUIResourceTexture。NATO 47 个（#94399 被 RTS #94398 的 `RTS/NATO_Transport_IFV.png` 和 #99972 的 `RTS/Amphibious_Vehicle_RAD_armed.png` 两个值共用）而 RTS 48 个；常用 `NATO_Armored` 一对 (#94390/#94391) 271 个标签共用；#94287/#94288 137 个。**不要就地改 TUIResourceTexture**（改一个影响许多标签）；换图用另一组原版引用，或 clone TUI 对象。
- **未识别图标交叉**：`UnidentifiedNATO`（2,194 个全 #94112）→ `LabelIcons/RTS/NATO_Unidentified.png`；`UnidentifiedRTS`（全 #94113）→ `LabelIcons/NATO/NATO_Unidentified.png`。按字段名找目录会选错——以 FileName 为准。
- **NATOTextureName**：2,194 填、**48 种**、48 个纹理对唯一（name→pair 一对一）；通常=文件名去个扩展名（T-34 = `NATO_Armored`）。但 **12 个标签是旧缩写**，不等于真实基名（下表），所以不要拿它当加载路径；它被谁读未明。
- 缺失：#114235 缺 4 张 TUI + name；#94085（FOB 共享）缺 UnidentifiedNATO/UnidentifiedRTS/NATOTextureName，但仍有 RTSTexture #100044 / NATOTexture #100045。不要给它们硬补。

**12 个 NATOTextureName 与文件名不一致的标签**：

| label | NATOTextureName | 实际 NATO 文件 | 实际 RTS 文件 |
|---|---|---|---|
| #89533 | `Amphibious_Vehicle_RAD_armed` | `NATO/NATO_Transport_IFV.png` | `RTS/Amphibious_Vehicle_RAD_armed.png` |
| #89538 | `Amphibious_Vehicle_RAD_armed` | `NATO/NATO_Transport_IFV.png` | `RTS/Amphibious_Vehicle_RAD_armed.png` |
| #89542 | `CorvetAA` | `NATO/Corvette_AA.png` | `RTS/Corvette_AA.png` |
| #89573 | `CorvetAA` | `NATO/Corvette_AA.png` | `RTS/Corvette_AA.png` |
| #89603 | `Destroy` | `NATO/destroy.png` | `RTS/destroy.png` |
| #89626 | `Destroy` | `NATO/destroy.png` | `RTS/destroy.png` |
| #89701 | `CorvetAA` | `NATO/Corvette_AA.png` | `RTS/Corvette_AA.png` |
| #89715 | `Amphibious_Vehicle_RAD_armed` | `NATO/NATO_Transport_IFV.png` | `RTS/Amphibious_Vehicle_RAD_armed.png` |
| #89741 | `Destroy` | `NATO/destroy.png` | `RTS/destroy.png` |
| #89766 | `Destroy` | `NATO/destroy.png` | `RTS/destroy.png` |
| #89796 | `GunboaAA` | `NATO/Gunboat_AA.png` | `RTS/Gunboat_AA.png` |
| #89800 | `Destroy` | `NATO/destroy.png` | `RTS/destroy.png` |

### 3.4 六个 Is* 布尔

- 值：全库只有显式 **True**，没有任何 False 样本；未写 = 缺省 false（NDF 稀疏实例）。要关闭就删字段（并用同样的口径验证）。
- 改法：照原型整套补，别单写 Label。对应的单位/公司侧配套见 §1.2、§2.3；`how_to_use` 有清单。原始 6 组 100% 同现，无独立开关样本。
- `IsAltitudeDependent`：名字直译“依赖高度”；数据 = 全部空中单位（UnitMovingType=6）541，而不是仅固定翼（IsPlane 279）。推测用于标签按高度投影/缩放/显隐；没找到字段级文档；web_search 也无结果。T-34 没有它，不能给它写 True 就期望飞。
- `IsCommandementUnit`：源数据 163，Toolkit 文档直接写 “Command-unit capability”（units.md L97）；`IsTransporter` 被 TK3600 的“change unit to transport”步骤要求设 `Label > IsTransporter = True`。其余字段在社区文档无逐字段说明。
- **本类没有 `IsMultiRole`**：schema_reference.json、class_schema_all.json、everything.ndfbin 里都 0 次。多用途只作为 `TypeUnitHintToken` 文本 “Multirole combat aircraft”（83 个 label）出现，不是 Bool 字段。

## 4. T-34 的标签链与全值

### 4.1 #87907 的 9 个字段（全部，逐字段）

| 属性 | 类型 | 值 |
|---|---|---|
| `ControllerName` | TableString | LabelController |
| `DisplayDescriptor` | TransTableReference | TRAN[98] `MultiRenderTypeMaterialPack_Damage_CampWithDistAttenuation` |
| `CompanyName` | LocalisationHash | `32280711575` → “KPz T-34/85M” |
| `HintToken` | LocalisationHash | `935153265904` → “Cavalry Tank” |
| `RTSTexture` | ObjectReference | #94390 ← `GameData:/Assets/2D/Interface/UseInGame/LabelIcons/RTS/NATO_Armored.png` (`TUIResourceTexture`) |
| `NATOTexture` | ObjectReference | #94391 ← `GameData:/Assets/2D/Interface/UseInGame/LabelIcons/NATO/NATO_Armored.png` (`TUIResourceTexture`) |
| `UnidentifiedNATO` | ObjectReference | #94112 ← `GameData:/Assets/2D/Interface/UseInGame/LabelIcons/RTS/NATO_Unidentified.png` (`TUIResourceTexture`) |
| `UnidentifiedRTS` | ObjectReference | #94113 ← `GameData:/Assets/2D/Interface/UseInGame/LabelIcons/NATO/NATO_Unidentified.png` (`TUIResourceTexture`) |
| `NATOTextureName` | TableString | NATO_Armored |

- `#87907` 是 **TWargameLabelModuleDescriptor**，9 个字段，无任何 Is*。入边：#87907 ← #70656（唯一）；#70656 ← #53657（唯一）；所以 T-34 的 Label 链是**私有**的（但 clone 时仍需整套复制）。T-34 公司 8 槽里仅 Label 链私有，其余 7 槽顶层对象共享（详见 TCompanyUnit 深档）。
- 与单位/TypeUnit 对照：`CompanyName 32280711575 == Unit_T34_85M.NameInMenuToken == TypeUnit 主 #41576.NameInMenuToken == 瘦身 #53656.NameInMenuToken`；`HintToken 935153265904 == TypeUnit 主/瘦身的 TypeUnitHintToken`；单位 `UnitMovingType=5` → 无 IsAltitudeDependent；单位无 CommandManager/Transporter/Supply 等 → 无相应 Is*。
- T-34 不属于 6 个 Is* 中的任何一个：`IsCommandementUnit` 无、`IsTransporter` 无、`IsSupply` 无、`IsAltitudeDependent` 无、`IsPlane` 无、`IsBuilding` 无。
- 标签 selector #70656：`LabelController`，Selection = [#81169]，#81169 → #94109 `OR(AND(#47303 P11=2, #108459 Bool23), #47302 P11=1)`，0 个 Descriptor 覆盖 → 总是 #87907（在 P11=1；P11=2 需 Bool23）。#81169 被 2,194 个 selector 共用，不能改；T-34 的私有 selector 只是 #70656。
- 图标：#94390 (`LabelIcons/RTS/NATO_Armored.png`)、#94391 (`LabelIcons/NATO/NATO_Armored.png`)、#94112 (`LabelIcons/RTS/NATO_Unidentified.png`)、#94113 (`LabelIcons/NATO/NATO_Unidentified.png`)；NATO_Armored 一对被 271 个 label 共用（包括欧洲各国及 T-34）。
- T-34 的 `DisplayDescriptor=TRAN[98]`，与其他 2,195 个相同；`ControllerName='LabelController'`。

### 4.2 两个对照：FOB #94085 与 BatimentGhost #114235

**FOB 共享标签 #94085**（8 字段，被 23 家 `Company_FOB_*` 共用；selector #81100，filter #34407）：

```text
ControllerName = LabelController
DisplayDescriptor = TRAN[98] MultiRenderTypeMaterialPack_Damage_CampWithDistAttenuation
IsSupply = True ; IsBuilding = True
CompanyName = 67148 → “FOB”
HintToken = 8421560901233333 → “F.O.B.”
RTSTexture = #100044 ; NATOTexture = #100045
（无 UnidentifiedNATO / UnidentifiedRTS / NATOTextureName）
```

**BatimentGhost #114235**（5 字段，直挂在 #114233 的 Modules['Label']）：

| 属性 | 类型 | 值 |
|---|---|---|
| `ControllerName` | TableString | LabelController |
| `DisplayDescriptor` | TransTableReference | TRAN[98] `MultiRenderTypeMaterialPack_Damage_CampWithDistAttenuation` |
| `IsSupply` | Bool | True |
| `IsBuilding` | Bool | True |
| `CompanyName` | LocalisationHash | `25981062837` → （.dic 无文本） |

- #114235 是唯一不被任何公司使用的 label（无公司）；它 IsSupply+IsBuilding，但没有单位/公司、没有 Building 槽、没有 Hint 和贴图；`CompanyName 25981062837` 的文本在 21 个语言的 .dic 都找不到。把它当“建筑幽灵的 UI 标签”看更合理。

## 5. 共享：11 个被多家公司共用的 label

| label | selector | 公司数 | 公司（debug 名） | Is* | 名字 / 提示 |
|---|---:|---:|---|---|---|
| #94085 | #81100 | 23 | Company_FOB_ANZ, Company_FOB_CAN, Company_FOB_CHINE, Company_FOB_CZ, Company_FOB_DK, Company_FOB_FIN, Company_FOB_FR, Company_FOB_HOL, Company_FOB_ISR, Company_FOB_ITA, Company_FOB_JAP, Company_FOB_NK, Company_FOB_NOR, Company_FOB_OTAN, Company_FOB_POL, Company_FOB_RDA, Company_FOB_RFA, Company_FOB_ROK, Company_FOB_SA, Company_FOB_SWE, Company_FOB_UK, Company_FOB_Varsovie, Company_FOB_YUG | IsSupply / IsBuilding | FOB / F.O.B. |
| #83481 | #62796 | 2 | Company_Ferret_Entac_ANZ, Company_Ferret_Entac_SA | — | FERRET ENTAC / Tank Destroyer |
| #87227 | #69409 | 2 | Company_Rover_ANZ, Company_Rover_Recon_SA | — | ROVER #reco2 / recon |
| #89715 | #74240 | 2 | Company_ProtoBatal_OTAN, Company_ProtoBatal_PACT | — | PETIT BATO / Infantry Fighting Vehicle |
| #90034 | #74859 | 2 | Company_AS350B_A22_Squirrel_ANZ, Company_AS350_NOR | IsAltitudeDependent | AS.350 #reco2 / Recon Helicopter |
| #90059 | #74900 | 2 | Company_Alouette_III, Company_Alouette_III_SA | IsAltitudeDependent | ALOUETTE III  #reco2 / Recon Helicopter |
| #90994 | #76554 | 2 | Company_SA_330H_Puma, Company_SA_330H_Puma_SA | IsTransporter / IsAltitudeDependent | PUMA 330H / Transport Helicopter |
| #91588 | #77531 | 2 | Company_CL_13B_Mk_6_Sabre_SA, Company_F86F_ROK | IsAltitudeDependent / IsPlane | CL.13B SABRE Mk 6 / Ground Attack Aircraft |
| #91868 | #77939 | 2 | Company_F14_Tomcat, Company_F14_Tomcat_Army | IsAltitudeDependent / IsPlane | F-14 TOMCAT / Air Superiority fighter |
| #92984 | #79521 | 2 | Company_Mig21Bis_Fin, Company_Mig21Bis_Fishbed | IsAltitudeDependent / IsPlane | MiG-21Bis / Air Superiority fighter |
| #93243 | #79910 | 2 | Company_Mig29_POL, Company_Mig29_RDA | IsAltitudeDependent / IsPlane | MiG-29 9-13S / Air Superiority fighter |

- #94085 与 selector #81100 同时被 23 家 FOB 共用（FOB 名称/图标全同，且是仅有的 `IsSupply+IsBuilding` 组合的 23 行）。
- 其余 10 个 label 各被 2 家公司共用，都是同型变体（MK 版本、出口型、多国版）。**就地改 CompanyName/图标/Is* 会把两家一起改**；必须 clone selector + descriptor（或 clone 整个公司链）。T-34 的 #70656/#87907 不共享，但也不要在原公司上原地改。
- 公司 #62796/#69409/#74240/#74859/#74900/#76554/#77531/#77939/#79521/#79910 是这些共享 label 的 selector id（见上表）。
- 计数回算：2,184 个 label ×1 家 + 10 个 ×2 家 + #94085 ×23 家 = 2,227 公司行；对象数 2,184 + 10 + 1 = 2,195。唯一共享就是上表这些。

## 6. 缺失字段 / 特例清单

| label | 缺字段 | 影响公司行 | 归属 |
|---|---|---:|---|
| #114235 | `HintToken`, `RTSTexture`, `NATOTexture`, `UnidentifiedNATO`, `UnidentifiedRTS`, `NATOTextureName` | 0 | TUniteDescriptor BatimentGhost #114233 → Modules['Label'] 直挂（不是公司） |
| #94085 | `UnidentifiedNATO`, `UnidentifiedRTS`, `NATOTextureName` | 23 | 23 家 Company_FOB_* 共用（selector #81100） |

- 缺失是合法的：除 #94085（8 字段）与 #114235（5 字段）外，其余 2,194 个只有 9–11 个字段；没有 15 个属性全写的对象。编辑/生成时不要擅自“补齐”。
- `#113256`（`Company_HEMTT_E3`）的 CompanyName 是 **“DEPRECATED”**；它是 IsSupply 的一个旧名单位。
- `#113260` `Company_Mirage_IIIE2Z_SA` 是新的 IsPlane 标签（Hint=Multirole combat aircraft）。
- 12 个旧 NATOTextureName 见 §3.3 表（Amphibious_Vehicle_RAD_armed/CorvetAA/Destroy/Gunboat/GunboaAA）。

## 7. 怎么用 / 怎么改（步骤配方）

### 7.1 读链（/unit 对象页）

1. `Unit_T34_85M #19914` → `Modules['CompanyUnit']`（0 基第 8 项）→ selector #28610 → Default TCompanyUnitModuleDescriptor #41577 → `CompanyDescriptor` #53657 `Company_T34_85M`。
2. 点公司 **#53657** → `Modules['Label']`（0 基第 1 项）= selector #70656 → Default **#87907**。
3. #87907 的 9 个字段：`CompanyName 32280711575`、`HintToken 935153265904`、`RTSTexture #94390`、`NATOTexture #94391`、`UnidentifiedNATO #94112`、`UnidentifiedRTS #94113`、`NATOTextureName 'NATO_Armored'`、`ControllerName 'LabelController'`、`DisplayDescriptor TRAN[98]`。
4. 该对象页的面包屑示例：`Unit_T34_85M #19914 › CompanyUnit #41577 › Company_T34_85M #53657 › Label #87907`；从世界/地图标签要改名字/图标，先走同一条链。

### 7.2 改名字（CompanyName）

1. 选新 hash（u64，LocalisationHash 0x1D）。rd_mod 的做法：`token(name)` = sha256(tag)[:8] little-endian & ((1<<60)-1)，得到 8 字节 hash；把 hash→UTF-16LE 文本写入 `pc/localisation/<lang>/localisation/unites.dic` 的 TRAD 表（rd_mod `extend_dictionary`）。
2. 克隆 Label selector + descriptor（见 7.4）；新 `CompanyName = 新 hash`。
3. 同步 `unit.NameInMenuToken`、`TypeUnit`（主件与瘦身件）`NameInMenuToken`、`Label.CompanyName`；原版 2,227/2,227 全等。只改 Label 时读名字的 UI 以哪个优先未知（WL-T1；UD-T1 未跑）。
4. 验证：新 hash 在 .dic 有文本；三处一致；不破坏共享对象。

### 7.3 改兵种提示 / 图标

- **HintToken**：与 TypeUnit 的 `TypeUnitHintToken` 配对（2,227/2,227）；55 种见附录 A。换兵种从同原型整对抄（TypeUnit 主+瘦身、Label.HintToken）。
- **图标**：在 4 个 ObjectReference 中选原版 TUI 对（如把 T-34 的 `#94390`/`#94391` 改到 `#100905`/`#100906` `NATO_Air_Sup` 对），并改 `NATOTextureName`。不要直接改 TUI 对象（#94391 被 271 个标签共用）；未识别图标通常保留 #94112/#94113；缺失的 FOB/幽灵不要补。
- **DisplayDescriptor**：当前全 TRAN[98]；旧 WSD 109 的说法只作线索，未验证就保留 98（改前先 WL-T6）。

### 7.4 克隆（新建/修改公司标签的标准动作）

1. rd_mod：`e.selector(old_label_selector, tag, CompanyName=...)` 克隆 selector + Default 并 patch；然后 `company.Modules['Label'] = ref(new_selector)`。只克隆 Default 而不换 selector = 原 selector 仍指旧对象（无效）；只换 selector 不克隆 Default = 改共享描述符。
2. 用 `e.clone(company_cid, tag+'/company')` 克隆公司时，把整条 Label 链（selector + label）克隆为私有；`verify_data.py` 的 fpv 做法：`e.selector(apache_company['Label']['ref'], 'company-label', CompanyName=TOKEN.hex())`，图标等其余字段自动继承。
3. 共享（§5）必须 clone：FOB #94085 23 家、10 个变体标签各 2 家；T-34 私有也建议照做。
4. 若克隆整个单位：Unit + CompanyUnit selector + TCompanyUnitModuleDescriptor + 公司 + Label（以及需要的话 TypeUnit 主/瘦身）一起新 GUID；不要把新单位指回旧公司。

### 7.5 加/删能力标记（整组）

| 目标能力 | Label 字段 | 单位侧（同集） | 公司侧/其他同集 |
|---|---|---|---|
| 指挥 | `IsCommandementUnit=True` | `Modules['CommandManager']` 163 | Flags 108、Position.MustUpdateZoneIndice=True |
| 运输 | `IsTransporter=True` | `Modules['Transporter']` 287 | 公司 `TransporterCompany`；Damage.Transporter='Transporter' |
| 补给 | `IsSupply=True` | `Modules['Supply']` + `Capturable` 92 | 公司 Orderable.CanSupplyUnit=True |
| 固定翼 | `IsPlane=True`（+`IsAltitudeDependent=True`） | `AttacheAeroport` 279 | 公司 `Airplane` 槽；飞机移动/Flare（279）/Scanner UnitType=4 等 |
| 建筑/FOB | `IsBuilding=True` + `IsSupply=True` | `Building` 23（同时 Supply/Capturable） | 7 槽 FOB 公司（无 TargetManager/UnitMovingType） |
| 空中（全） | `IsAltitudeDependent=True` | `UnitMovingType=6`（541=279+262） | 公司 UnitMovingType=6（541 家）；直升机另有 HeliApparence #30805 |

原版 Bool 只写 True；删除能力时也删掉字段（False 无样本）。只改 Label 是否生效未测（WL-T2/T3）。

### 7.6 验证清单

- `Selector.ControllerName == Label.ControllerName == 'LabelController'`。
- 公司 `Modules['Label']` → 新 selector → 新 Default；不指向旧对象；selector 的 Selection 保留原 filter（#81169 或 FOB #34407）即可。
- `Label.CompanyName == unit.NameInMenuToken`；`Label.HintToken == TypeUnit 主/瘦身 TypeUnitHintToken`（原版 2,227/2,227）。
- `NATOTexture`/`RTSTexture` 成对且 `NATOTextureName` 匹配；`UnidentifiedNATO→#94112`、`UnidentifiedRTS→#94113`（若原样继承）。
- `Is*` 与单位能力集合、公司 Orderable Can*、Flags/Position 同步（不要只写 Label）。
- 改完重新统计：原件字节不变（除新对象）；共享对象没有被原地动。

## 8. 坑

1. 不是单位模块：T-34 的 25 条 Modules 里没有 Label，也没有任何 TWargameLabelModuleDescriptor 挂在 TUniteAuSolDescriptor 上。必须走 Unit → CompanyUnit → CompanyDescriptor → Company → Modules['Label'] → selector → 本类。
2. #20882 不是本类：它是全库 4,454 次（公司+单位）共用的 TModuleSelector（ControllerName='SelectionController'，Default=TSelectionModuleDescriptor #34432）。T-34 的标签是 #87907（经 #70656）；不要拿 #20882 当标签对象/标签选择器。
3. 对象数 ≠ 公司行数：2,196 个对象 = 2,195 个公司标签（2,227 家公司引用；11 个共享：1×23+10×2）+ 1 个 BatimentGhost 直挂 #114235。Is* 的对象/公司行分别是 163/163、286/287、71/92、534/541、275/279、2/23。TCompanyUnit 深档里的 541/287/279/163/92/23 是公司行口径；本档两套都给，不要互相说错。
4. 缺失字段合法：HintToken/RTSTexture/NATOTexture 缺 #114235；UnidentifiedNATO/UnidentifiedRTS/NATOTextureName 缺 #94085(FOB) 与 #114235。不要给它们硬补，也不要以为所有标签都有 15 个属性（多数只有 9–11 个）。
5. Bool 只有 True：全库 6 个 Is* 无任何显式 False。省略=缺省 false；关能力删字段。不要写 False（无样本）。
6. Is* 不是独立开关：六个集合与单位侧能力 100% 同现，但 '只改 Label 就赋予能力' 未测。只写 IsPlane=True 不会让坦克飞，只写 IsSupply=True 不会让 T-34 能补给。照原型全套改；若只想改 UI，后果亦未知。
7. IsAltitudeDependent ≠ IsPlane：534 对象/541 行 vs 275/279；后者只是固定翼，前者是全空中（279 固定翼+262 直升机）。别拿 IsAltitudeDependent 判断是否固定翼；也别把 541 当 '飞机数'。
8. 共享标签 11 个：FOB #94085 被 23 家共用（其 selector #81100 也共用）；#83481/#87227/#89715/#90034/#90059/#90994/#91588/#91868/#92984/#93243 各被 2 家共用。就地改名会同时改多家；必须 clone selector+descriptor（或整条公司链）。T-34 的 #70656/#87907 私有，但克隆公司仍要复制。
9. TUIResourceTexture 高度共享：NATO #94391 用 271 次、RTS #94390 271 次；#94112/#94113 各 2,194 次。不要在 TUI 上原地换 FileName；换图用另一组原版 icon 引用，或 clone TUI。
10. 未识别图标目录是交叉的：UnidentifiedNATO → LabelIcons/RTS/NATO_Unidentified.png（#94112），UnidentifiedRTS → LabelIcons/NATO/NATO_Unidentified.png（#94113）；全库 2,194 个一致。按字段名换目录会选错；以 FileName 为准。
11. NATOTextureName 不可当路径：48 种名字，通常等于文件名，但 12 个标签是旧缩写（CorvetAA、Destroy、Gunboat、GunboaAA、Amphibious_Vehicle_RAD_armed 等）与真实基名不同；另有 #94399 被两个 RTS 值共用（#94398 RTS/NATO_Transport_IFV、#99972 RTS/Amphibious_Vehicle_RAD_armed），存在 48 种名/48 对但 NATO 只有 47 个对象。换图别用 name 找文件。
12. CompanyName 不唯一：7840268 'Su-7B' 同时用于 #93841（Su7B_CZ → SEAD）和 #93846（Su7_B → Ground Attack Aircraft），Hint/图标不同；#113256 的 CompanyName 是 'DEPRECATED'。不要拿 CompanyName 当主键，也不要把 'DEPRECATED' 当占位删掉。
13. DisplayDescriptor 全员 TRAN[98] MultiRenderTypeMaterialPack_Damage_CampWithDistAttenuation；旧 WSD 是 UIInGameCompanyLabelResources（TRAN[109]）。这不是一项目录明确的行为参数，改前先测（WL-T6）。
14. LocalisationHash 不是文本：CompanyName/HintToken 必须 .dic 有对应 hash 才能显示；#114235 的 25981062837 在 21 个语言 .dic 里都查不到。新 hash 需自己写 .dic（UTF-16LE）；不能只改 NDF 数值。
15. CompanyName 与单位 NameInMenuToken、HintToken 与 TypeUnit.TypeUnitHintToken 的 2,227/2,227 全等是原版事实；改一处可能被另一份覆盖（UI 优先级未测）。T-34 的公司名其实是 'KPz T-34/85M'（不是文件夹名 T34_85M）。
16. 用公司行统计能力数：IsSupply 对象 71 里有 #114235 无公司、#94085 算 23 行，所以真正补给单位=92；不要按对象数说 71。
17. IsMultiRole 不存在：全库（schema_reference / class_schema_all / everything.ndfbin）查无此字段。别把 'Multirole combat aircraft' 这个 HintToken 文本或任何“多用途”概念当成 Bool；本类只有列出的 15 个属性（严格 schema）。

## 9. 实验规格（全部 not_run）

> 子 Agent 不启动游戏；以下是给 lead 统一测试通道的规格。所有实验只在一次性 NDF 副本/克隆上做，不改原版对象。

### WL-T1 · 实验

- **状态**：`not_run`
- **规格**：名字来源仲裁：克隆 Unit_T34_85M #19914 + 公司 + 私有 CompanyUnit/TypeUnit/Label 链（一次性 NDF 副本）。A 只改 company.Label.CompanyName 为新 hash（.dic 新增条目），保留 unit.NameInMenuToken 与 TypeUnit.NameInMenuToken 原值；B 只改 unit.NameInMenuToken；C 只改 TypeUnit 主/瘦身 NameInMenuToken；D 三处同改。分别记录军械库卡面/单位详情、部署栏、战斗内公司标签、tooltip 显示哪个名字。
- **判据 / 结果**：未执行（不启动游戏）。判据：A 变 B 不变 → 卡面读公司 Label；B 变 A 不变 → 卡面读 unit；只有 D 全变 → 需三处同步；同时记录哪一处控制哪个 UI。

### WL-T2 · 实验

- **状态**：`not_run`
- **规格**：只加 Label Is* 是否赋予能力：克隆 T-34 公司及 Label selector/descriptor，逐组只在 label 写 IsCommandementUnit / IsTransporter / IsSupply / IsPlane / IsBuilding / IsAltitudeDependent = True（不改任何单位模块、公司槽或 UnitMovingType）。看军械库卡面/部署过滤是否变，部署后测补给菜单、指挥光环/点数、装载、飞行等行为。
- **判据 / 结果**：未执行。判据：只有 UI 变而无行为 → 本类 Is* 只是 UI 标记；若行为也变 → 这些 bool 有玩法门控（记录最低充分字段）。

### WL-T3 · 实验

- **状态**：`not_run`
- **规格**：只删真实能力者的 Label Is*：克隆 Unit_Alvis_Stalwart #18726（Supply 92 之一）及其公司，仅从公司 Label 删除 IsSupply=True，保留 Supply/Capturable/Orderable.CanSupplyUnit；另做运输者（如任选 IsTransporter 287 单位）只删 IsTransporter、指挥单位（如 Unit_2eme_REP）只删 IsCommandementUnit。对照 UI 标记与真实行为（补给/装载/指挥）。
- **判据 / 结果**：未执行。判据：行为不变而 UI 丢 → label flag 非行为门；行为失效 → label flag 参与玩法门控。

### WL-T4 · 实验

- **状态**：`not_run`
- **规格**：图标字段与阵营：克隆 T-34 公司 label，把 RTSTexture #94390→#100905、NATOTexture #94391→#100906（NATO_Air_Sup 对）并改 NATOTextureName='NATO_Air_Sup'；令一组只改 NATOTextureName（不改图）。用 PACT 的 T-34 与 NATO 单位（如克隆一个 NATO 单位并换其 Label）比较军械库与地图标签实际显示的图。
- **判据 / 结果**：未执行。判据：RDA 显示 RTS 图、NATO 单位显示 NATO 图 → 字段名对应阵营；只改 name 无可见变化 → name 非渲染输入。

### WL-T5 · 实验

- **状态**：`not_run`
- **规格**：IsAltitudeDependent 行为：克隆直升机 Unit_A109_CM_ITOW_ITA #20295 + 公司，只删 label.IsAltitudeDependent（保留其它字段）；观察低空/高空下地图标签的位置/缩放/显隐是否改变。另给 T-34 克隆 label 加 IsAltitudeDependent=True（不改 UnitMovingType）做反向对照。
- **判据 / 结果**：未执行。判据：删除后标签不再随高度变化 → 该 flag 是标签高度相关显示开关；无变化 → flag 另有用途或未被本版消费。

### WL-T6 · 实验

- **状态**：`not_run`
- **规格**：DisplayDescriptor 用途：克隆 T-34 label，A 把 DisplayDescriptor 98→109（旧 WSD 的 UIInGameCompanyLabelResources）、B→99/108/115、C 删除该字段；观察军械库/局内标签正常、字体、消失、崩溃与否。
- **判据 / 结果**：未执行。判据：改后无任何差别 → 该字段本版未用/占位；109 恢复旧行为 → 98 是版本回归。

### WL-T7 · 实验

- **状态**：`not_run`
- **规格**：共享验证（一次性副本）：对 #94085（23 FOB 共用）只改原 label 的 CompanyName（不 clone selector/descriptor），看 23 家 FOB 是否全部变；再 clone selector+descriptor 只改一份，看是否只 1 家变。对照 #90994（2 家 Puma）复验。
- **判据 / 结果**：未执行。判据：原 #94085 改动同时影响 23 家 → 共享事实；克隆链只影响 1 家 → 正确做法。

### WL-T8 · 实验

- **状态**：`not_run`
- **规格**：HintToken / 兵种提示来源：克隆 T-34 标签，只把 HintToken 935153265904('Cavalry Tank') 改成 95006('Main Battle Tank')，保留 TypeUnitHintToken；观察军械库兵种 tooltip/筛选文本是否随 Label 变；再反向只改 TypeUnit.TypeUnitHintToken。
- **判据 / 结果**：未执行。判据：确定兵种提示以哪个字段为准；是否与 CompanyName 一样存在双读。


## 10. 开放问题

1. 6 个 Is* 的运行时消费者/门控作用：EXE 只找到类/字段名登记，没定位到读取字段的 xref；数据 100% 与单位能力同现。是纯 UI 展示标记还是行为门（例如 IsSupply 参与补给菜单、IsTransporter 参与 Load）？待 WL-T2/T3。
2. 只改 label.Is*（不补单位/公司模块）会不会有副作用或直接赋予能力？未测。
3. DisplayDescriptor：当前全 TRAN[98] MultiRenderTypeMaterialPack_Damage_CampWithDistAttenuation，旧 WSD 为 UIInGameCompanyLabelResources（当前 TRAN[109]）。是旧工具导出差异、本版批量替换、还是该字段根本未被读？待 WL-T6。
4. IsAltitudeDependent 的精确语义：数据上=UnitMovingType=6（541 空中单位），但无法从数据区分它是高度投影、缩放、显隐还是别的；web_search 未找到字段级说明。待 WL-T5。
5. NATOTexture vs RTSTexture 的选择是否按阵营：目前只是字段名 + 两套目录/命名的推断，未实测（WL-T4）。
6. #114235 的 CompanyName hash 25981062837 在 21 个语言 .dic 中都查不到；它是什么文本？为何 BatimentGhost 标签同时 IsSupply+IsBuilding 且没有 Hint/贴图？
7. FOB 共享标签 #94085 缺 UnidentifiedNATO/UnidentifiedRTS/NATOTextureName；UI 对未识别态/图标名是否 fallback？
8. NATOTextureName 被谁读：48 种，12 个旧缩写不等于文件主名；是调试名、筛选键还是纯冗余？
9. 为何 10 个 label 被两家公司共用（同为同型变体）：有意共享还是导出遗漏？T-34 这类 2184 个唯一标签是标准做法。
10. T-34 等名字/图标在军械库/战斗标签里到底读公司 Label.CompanyName 还是 unit/TypeUnit.NameInMenuToken（原版全等，无法区分）；UD-T1 未执行。

## 11. 证据与来源

### 11.1 数据证据（重算）

- 数据：data/ndf/everything.ndfbin（126,019 对象 / 375 类）中 TWargameLabelModuleDescriptor = 2,196 对象 / 15 声明属性（schema_reference.json 与 data/schema/unit_schema/class_schema_all.json 一致）；id 范围 81170–114235；1683 个 <90000、510 个 [90000,100000)、3 个 ≥100000（113256/113260/114235）。
- 填充（对象）：ControllerName 2196、DisplayDescriptor 2196、CompanyName 2196、HintToken 2195、RTSTexture 2195、NATOTexture 2195、UnidentifiedNATO 2194、UnidentifiedRTS 2194、NATOTextureName 2194；IsCommandementUnit 163、IsTransporter 286、IsSupply 71、IsAltitudeDependent 534、IsPlane 275、IsBuilding 2。属性个数分布 9×1255、10×551、11×388、8×1(#94085)、5×1(#114235)；无声明外属性、无声明未用属性。
- 入边：总数 2,196 = TModuleSelector.Default 2,195 + TUniteDescriptor.Modules['Label'] 1（#114233 BatimentGhost → #114235）；无孤儿、无其它来源。2,195 个 label selector：ControllerName 全 LabelController；filter #81169×2,194、#34407×1(#81100 FOB)；0 个 filter 有 Descriptor 覆盖。
- 公司侧：2,227 家 Company_* 每家 1 个 Label；2,195 个不同 label = 2,195 个不同 selector（1:1），2184×1、10×2、#94085×23；额外 32 行=10×1+22。全库 label 唯一率 2184/2195。
- 共享：FOB #94085/#81100 ×23；#83481/#62796 ×2（Ferret_Entac_ANZ/SA）、#87227/#69409 ×2（Rover_ANZ/Recon_SA）、#89715/#74240 ×2（ProtoBatal_OTAN/PACT）、#90034/#74859 ×2（AS350B_A22_Squirrel_ANZ/AS350_NOR）、#90059/#74900 ×2（Alouette_III ×2）、#90994/#76554 ×2（SA330H_Puma ×2）、#91588/#77531 ×2（CL13B_Mk6_Sabre_SA/F86F_ROK）、#91868/#77939 ×2（F14_Tomcat ×2）、#92984/#79521 ×2（Mig21Bis ×2）、#93243/#79910 ×2（Mig29_POL/RDA）。
- 身份镜像（重算）：CompanyName == unit.NameInMenuToken 2,227/2,227（含 23 FOB）；HintToken == TypeUnit.TypeUnitHintToken 2,227/2,227。CompanyName 2196 填/2195 不同（7840268 'Su-7B' 重复；#113256 'DEPRECATED'）；HintToken 55 种；NATOTextureName 48 种。
- Is* 与单位侧判据逐集合相等（对称差 0）：IsCommandementUnit 163=CommandManager 163；IsTransporter 287=Transporter 287；IsSupply 92=Supply 92；IsPlane 279=AttacheAeroport 279；IsBuilding 23=Building 23；IsAltitudeDependent 541=UnitMovingType=6 541。单位池含 2,204 TUniteAuSolDescriptor + 23 FOB TUniteDescriptor。
- 空中分解：UnitMovingType=6 541 = 279 固定翼（AttacheAeroport）+ 262 直升机；IsAltitudeDependent 单位集合 == IsPlane 279 ∪ 直升机 262（用 HeliApparence 槽判直升机，集合相等）；交集 0。275 个 IsPlane label 全部 IsAltitudeDependent。
- 对象 vs 公司行：Transporter 286/287；Supply 71/92（#94085 23 FOB + #114235 不入公司 = 71）；Plane 275/279（4 个共享）；AltitudeDependent 534/541；Building 2/23；Commandement 163/163。公司行 flag 组合计数见 flag_matrix。
- 图标：NATOTexture 47 个不同对象/2,195 边；RTSTexture 48/2,195；四字段合计 8,778 边 → 97 个不同 TUIResourceTexture。NATO #94399 被 RTS #94398 和 #99972 共用；UnidentifiedNATO 全 #94112（RTS 目录）/UnidentifiedRTS 全 #94113（NATO 目录），2,194 个一致。
- NATOTextureName：2,194 填、48 种、48 个纹理对唯一；通常=文件名主名；12 个 label 不一致（旧缩写），缺失 #94085/#114235。完整列表见 natotexturename_distribution 与 texture_summary。
- 缺失合法：#114235 仅 5 字段（缺 HintToken/ RTSTexture/NATOTexture/ UnidentifiedNATO/UnidentifiedRTS/NATOTextureName；CompanyName 25981062837 在 21 个语言 .dic 都查不到）；#94085 8 字段（缺 UnidentifiedNATO/UnidentifiedRTS/NATOTextureName；CompanyName 67148 'FOB'，HintToken 8421560901233333 'F.O.B.'）。
- T-34 链（重算）：#19914 → [CompanyUnit]#28610 → #41577 → #53657 → [Label]#70656 → #87907。入边：#70656←#53657 1、#87907←#70656 1；#41577←#28610 1、#53657←#41577 1、#28610←#19914 1。值见 t34_snapshot（9 字段、无 Is*）。
- EXE（只读扫描 WarGame3.exe，30,103,040 B，SHA-256 FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE，未启动）：RTTI TWargameLabelModule/TWargameLabelModuleDescriptor（re_rtti.txt L8242–8243）、TCommonGameplayUnitModuleIATo3D<TWargameUnitLogicLabelModuleData>（L8244）、TWargameUnitLogicLabelModuleData（L13999）；串 LabelControllerName 0x15a5b0c、LabelModuleName 0x15ac9d0；字段名块 0x15bc2ec–0x15bc3db；TUIWargame2InGameCompanyLabel* UI 类群。xref 只命中字段名登记表构建（mov dword ptr [esi], imm），未定位消费者。
- 社区/代码：WGRD-Mod-Toolkit units.md §Command and company 只列 IsCommandementUnit='Command-unit capability'（L97）；TK3600 cheat sheet 的 'change unit to transport' 要求 'Label > IsTransporter = True'；rd_mod 的 fpv/fpv_variants/equipment_polish 构建脚本真实克隆 company Label selector 并只改 CompanyName，verify_data 断言图标字段与 Apache 原版相同；equipment_polish 注释 'Company labels are a separate localization consumer.'。
- 旧档校正/对照：TCompanyUnitModuleDescriptor 的 Label 数字 541/287/279/163/92/23 是 2,227 公司行口径，本档重算一致；**对象口径 2,196** 及 163/286/71/534/275/2 需单独报。旧浅档 06-misc 只把 IsCommandementUnit 用于 163 配对（L94–135），本档补全 6 个 Is*。旧 schema_reference meaning 表里的 'RSTextureName' 不是声明属性（0 实例），不要写。
- 字典：从安装的 325 个 .dic / 21 个语言加载（us 索引 11,992 条），解出 CompanyName 与 HintToken；55 个 HintToken 文本全部可读。

### 11.2 旧档校正

- TCompanyUnitModuleDescriptor 深档的 Label 填充数字（ControllerName 2227 / HintToken 2227 / Unidentified 2204 / IsAltitudeDependent 541 / IsTransporter 287 / IsPlane 279 / IsCommandementUnit 163 / IsSupply 92 / IsBuilding 23）是 2,227 公司行口径；本轮重算一致。本类对象口径是 2,196 / 2195 / 2194 / 534 / 286 / 275 / 163 / 71 / 2。两套都对，引用时必须写清口径。
- 旧浅档 06-misc.md 只把 IsCommandementUnit 用于 163 配对；本档补全 6 个 Is* 的全量集合等式与对象/公司行差异。
- schema_reference.py 的 curated meaning 表里还有 ('TWargameLabelModuleDescriptor','RSTextureName')，但类声明里没有该属性（0 个实例写）；严格 schema 下不要添加。
- 旧 TCompanyUnit 深档的 'Is* 标记与单位能力集合 100% 相等' 本轮独立重算通过（含 FOB 时 IsSupply/IsBuilding 集合才完整）。

### 11.3 来源

- docs/modules/DEEP_PLAN.md §2（L27–63，深度档案规格）
- data/reports/schema_reference.json — TWargameLabelModuleDescriptor（objects=2196，15 props）; data/schema/unit_schema/class_schema_all.json 同名条目
- docs/UNIT_SCHEMA.md L287（TWargameLabelModuleDescriptor 2196 / 15）；docs/NDF_DATA_GRAMMAR.md §1.2–1.4（L40–84，稀疏实例、LocalisationHash、ObjectReference）
- docs/UNIT_AUTHORING_GUIDE.md §3.2/§3.3（模块表与公司槽；T-34 25 槽）
- docs/modules/05-identity-logic.md §TCompanyUnitModuleDescriptor（公司 8 槽、Label #70656→#87907；L79 附近）
- docs/modules/06-misc.md L28–29（Label filter #81169/#81100）、L120–135（CommandManager 与 163 个 IsCommandementUnit 配对）、L257（ParamId 11）
- docs/modules/00-overview.md（T-34 25 槽/公司 8 槽总表）
- docs/modules/deep/TCompanyUnitModuleDescriptor.json + .md（L145–215 公司 8 槽与 Label 值；L273–281 Label 细节；L454 运行时未测）
- docs/modules/deep/TUniteDescriptor.md L155、L246、L342、L428（Label→TWargameLabel；FOB #94085；T-34 链）
- docs/modules/deep/TModernWarfareOrderableModuleDescriptor.json + .md L18、L153–163、L184–205（CanSupplyUnit/CanLoadUnit/CanAirplane*/CanLand 等 28 Bool 与 Is* 同集）
- docs/modules/deep/TModuleSelector.md L51、L206（T-34 公司 Label selector）、L301；docs/modules/deep/TModuleSelectorFilter.md L72、L93、L109、L133–135、L206、L229（#81169/#81100 与条件链）
- docs/modules/deep/TUIResourceTexture.md L21–25、L122–125、L205–212、L273、L318（标签四贴图链、NATO/RTS 目录、交叉 Unidentified、缺失 #114235/#94085）
- docs/modules/deep/TAttacheAeroportModuleDescriptor.md L84–97（IsPlane 275 对象 vs 279 公司行口径坑；UnitMovingType=6 541 含 262 直升机）
- docs/modules/deep/TCommandManagerModuleDescriptor.md L94–129（163 配对、Flags 108、MUZI）
- docs/modules/deep/TTransporterModuleDescriptor.md L198、TTransportableModuleDescriptor.md L247、L343；TModuleModernWarfareSupplyDescriptor.md L50、L236；THeliApparenceModuleDescriptor.md L154；TMouvementHandlerHelicopterDescriptor.md L20（各同集集合）
- archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md L93–101（Command and company：IsCommandementUnit = Command-unit capability）；同目录 decks.md / text-settings.md / units.md grep Label/CompanyName/HintToken/Is*/NATOTexture 未找到其它字段说明
- https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets （web_search 摘要；'change unit to transport … Label > IsTransporter = True'，全页抓取超时）
- archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py L199–203、fpv/verify_data.py L71–75（clone Apache company Label selector、CompanyName 改新 token、图标沿用 Apache）；fpv_variants/build_data.py L24；equipment_polish/build_data.py L124–136（Company labels are a separate localization consumer）
- archive/research/rd_mod-src/development/docs/DATA_MODEL.md L90（Label / CompanyUnit / UnitListCompany = 地图标签、编成，2,227）
- archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_KJ2000_CHI.unit.wsd L1540–1589（旧 WSD：DisplayDescriptor=$/UI/Components/UIInGameCompanyLabelResources；IsAltitudeDependent/IsPlane/CompanyName/HintToken/四贴图/NATOTextureName）
- archive/shelved/reverse_engineering/re_rtti.txt L8242–8244、L13999；re_xrefs.pkl（字段名登记的 xref）
- data/ndf/everything.ndfbin 全量重算（core/ndf.py, core/ndf_explore.py 只读；临时脚本在 %TEMP%）；安装 .dic 解码（core/game_data.py + core/schema_audit.load_dic_index）
- web_search 关键词 '"IsAltitudeDependent" Wargame Red Dragon'、'"TWargameLabelModuleDescriptor"'、'Wargame Red Dragon "IsCommandementUnit" OR "NATOTextureName" OR "WargameLabel"'、'Wargame Red Dragon mod label module CompanyName HintToken'：未找到字段级权威说明（除 TK3600 摘要）。

## 附录 A · 55 种 HintToken（对象计数）

| 对象数 | HintToken hash | 文本 |
|---:|---|---|
| 197 | `95006` | Main Battle Tank |
| 139 | `30781029611` | Rifle Team |
| 120 | `46733` | Armored Personnel Carrier |
| 106 | `52212649863732` | Armored recon |
| 94 | `12461993528` | Anti-Aircraft Missile |
| 93 | `78880` | Infantry Fighting Vehicle |
| 92 | `70347` | Ground Attack Aircraft |
| 89 | `52359589194289` | Tank Destroyer |
| 83 | `105194373442349` | Multirole combat aircraft |
| 81 | `12597452469` | Air Superiority fighter |
| 76 | `52219601996729` | Self-Propelled Artillery |
| 71 | `556083770487909486` | Transport Helicopter |
| 66 | `332313310` | Anti-Tank Team |
| 62 | `51053919136305` | Anti-Aircraft Artillery |
| 52 | `76923499895733` | Gunship Helicopter |
| 49 | `332313291` | Anti-Aircraft Team |
| 49 | `12747070633` | Command Armor |
| 46 | `6706464309509358` | Mortar Carrier |
| 43 | `6121245` | Multiple Rocket Launcher Vehicle |
| 42 | `124190484507758` | Recon Helicopter |
| 41 | `2056045153785` | Fire Support Vehicle |
| 35 | `480939315` | recon |
| 33 | `32125705342` | Supply Truck |
| 33 | `32038880885` | Commando Squad |
| 33 | `950039899369` | Command Vehicle |
| 31 | `199174064` | Command Tank |
| 31 | `50458747382894` | ATGM Helicopter |
| 30 | `1361159825972` | Recon Squad |
| 27 | `935153265904` | Cavalry Tank |
| 27 | `87099702631849` | Fire Support Squad |
| 26 | `538979897679981678` | Supply Helicopter |
| 25 | `69359220148904` | Recon team |
| 23 | `14844288425` | Command Squad |
| 19 | `7664334` | SEAD |
| 17 | `3216582327086` | Engineers Squad |
| 16 | `60802346953838` | Command Helicopter |
| 15 | `76923487960621` | Anti-aircraft Helicopter |
| 9 | `73777650834295` | Flamethrower Vehicle |
| 8 | `3341585401470078` | Armored Supply Truck |
| 7 | `102012366573172` | Main Battle Tank Prototype |
| 7 | `1231374207417` | Gunboat |
| 6 | `514285044` | Tank Destroyer Prototype |
| 6 | `3115863` | Anti-Ship Missile Launcher |
| 6 | `1159350873706` | Frigate |
| 6 | `60808074337898` | Corvette |
| 6 | `50458973223786` | ATGM / AA Helicopter |
| 5 | `818118579996` | Anti-Tank Team (RR) |
| 5 | `1008124525886` | Destroyer |
| 3 | `60808074334923` | Air-Defense Corvette |
| 2 | `126075356012020` | Armored recon Prototype |
| 2 | `211516202` | Landing Craft Mechanized |
| 2 | `211355212` | Logisitic support vessel |
| 1 | `49352906619565` | Air Defense Anti-Tank System |
| 1 | `78807949271755` | Air-Defense Gunboat |
| 1 | `8421560901233333` | F.O.B. |

## 附录 B · 48 种 NATOTextureName（对象计数）

| 对象数 | NATOTextureName |
|---:|---|
| 271 | `NATO_Armored` |
| 137 | `NATO_Infantry` |
| 107 | `NATO_Recon_Armored` |
| 95 | `NATO_Attack_Helico` |
| 87 | `NATO_CAS` |
| 86 | `NATO_Transport_IFV` |
| 85 | `NATO_Transport_APC` |
| 81 | `NATO_Air_Sup` |
| 79 | `NATO_AT_Armored` |
| 79 | `NATO_Command_Armored` |
| 76 | `NATO_Howitzer_Vehicle` |
| 74 | `NATO_Multi` |
| 71 | `NATO_Transport_Helico` |
| 58 | `NATO_AT_Infantry` |
| 56 | `NATO_Special_force` |
| 56 | `NATO_AT_Vehicle` |
| 50 | `NATO_AA_SAM_Vehicle_RAD` |
| 49 | `NATO_AA_SAM_Infantry` |
| 46 | `NATO_Mortar_Vehicle` |
| 44 | `NATO_AA_SAM_Vehicle` |
| 43 | `NATO_MLRS_Vehicle` |
| 43 | `NATO_Recon_Helico` |
| 41 | `NATO_Recon_Vehicle` |
| 37 | `NATO_AA_Flak_Vehicle` |
| 33 | `NATO_AA_Flak_Vehicle_RAD` |
| 33 | `NATO_Supply_Vehicle` |
| 33 | `NATO_Command_Vehicle` |
| 32 | `NATO_Recon_Infantry` |
| 31 | `NATO_Camion` |
| 26 | `NATO_Supply_Helico` |
| 23 | `NATO_Command_Squad` |
| 19 | `NATO_SEAD` |
| 17 | `NATO_Flame_Infantry` |
| 16 | `NATO_Command_Helico` |
| 14 | `NATO_Antiship` |
| 9 | `NATO_Flame_Vehicle` |
| 8 | `NATO_Supply_Armored` |
| 8 | `NATO_Antiship_Helico` |
| 7 | `Gunboat` |
| 6 | `NATO_SSM_Vehic` |
| 6 | `Frigate` |
| 6 | `Corvette` |
| 5 | `Destroy` |
| 3 | `Amphibious_Vehicle_RAD_armed` |
| 3 | `CorvetAA` |
| 2 | `Barge` |
| 2 | `NATO_Supply_FOB` |
| 1 | `GunboaAA` |

