# TGfxDescriptorPorteur · 图形载体描述符（位置 / 幽灵 / 编成 GFx 载体配置）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-gfxporteur` · 状态 **needs_test** · 置信度 **推测**
> （类结构、14 个实例、5 个声明属性、全部入边/出边/共享/可达性为本轮从 `data/ndf/everything.ndfbin` 只读重算 = 确定；4 个 Bool 的运行时语义按法文字面、命名共现与 EXE 属性注册线索推断，见 §9）
> 机器可读版：[`data/modules/deep/TGfxDescriptorPorteur.json`](../../../data/modules/deep/TGfxDescriptorPorteur.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 385,763 条 ObjectReference）+ `data/reports/schema_reference.json` + 只读 RTTI/EXE。未启动游戏、未改 NDF。

## 0. 一句话

**`TGfxDescriptorPorteur` 是引擎侧 GFx「porteur（载体）」实例的配置记录，不是模型/LOD 描述符**：这个类只有 **4 个 Bool + 1 个 TableString 短名**（14 个实例各自只填其中一部分），**没有任何 ObjectReference 出边 / mesh 引用**。它被 `TPositionModuleDescriptor.GfxDescriptorPorteur`（58 条→#18536/#18537/#18535/#113586）、`TGroupeCombatModuleDescriptor.GfxPorteur` / `.GfxPorteurGhost`（各 372 条→#47437/#18532）、`TUnitListCompanyModuleDescriptor.PorteurDescriptor`（7 条→#81168）、`TUniteDescriptorBarycentre` 直挂（1 条→#18535）与 `TBaseUniteConstantes` 的 9 个全局槽位（→#18530–#18537、#18547）使用。按法文字面与共现推断：`PlaqueSurLeSol` = 地面贴片、`AligneSurLeSol` = 贴地对齐、`CreeSoundSlot` = 建声音槽位、`AlwaysTeleportASAP` = 立即传送（只出现在 4 个 Ghost 变体）。**T-34 实际只静态可达 2 个：#18536（Position）与 #81168（CompanyUnit）。**

| 问题 | 本轮结论 |
|---|---|
| 它是什么 | GFx「载体」实例的贴地/贴片/声音槽/幽灵传送配置；RTTI 同区有 `TGfxInstancePorteur`、`TTargetAdapterGfxInstancePorteur`、`TProperty<bool, TGfxDescriptorPorteur>`。**不是**模型、网格、骨架、动画或贴图描述符。 |
| 声明字段 | schema 14 对象、5 props：`_ShortDatabaseName`(TableString,14/14)、`CreeSoundSlot`(Bool,13/14)、`AlwaysTeleportASAP`(Bool,4/14)、`PlaqueSurLeSol`(Bool,4/14)、`AligneSurLeSol`(Bool,3/14)。**4 Bool + 1 短名，不是 5 个 Bool。** |
| 谁引用它 | 5 个源类：`TGroupeCombatModuleDescriptor` 744、`TPositionModuleDescriptor` 58、`TBaseUniteConstantes` 9、`TUnitListCompanyModuleDescriptor` 7、`TUniteDescriptorBarycentre` 1 = **819 条 / 439 个不同源**。 |
| 它引用谁 | **没有**。14 个对象全部属性的 ObjectReference 出边 = 0；不指向任何 mesh/模板/声音/动画。 |
| 14 实例怎么分 | 12 个有入边；**7 个普通单位根可达**（18532,18535,18536,18537,47437,81168,113586）、**5 个只由全局常量 #18529 指向**（18530,18531,18533,18534,18547）、**2 个完全孤立**（113587,113588）。 |
| 共享 | 极度共享：`#18532` 373（372 GC + 常量）、`#47437` 372（372 GC）、`#18536` 36（35 Position + 常量，2,227 个根可达）、`#18537` 18（17 Position + 常量，1,559 个根）、`#81168` 7（7 个公司模块，4,454 个根）。没有一个是单位独占。 |
| T-34 | `Unit_T34_85M #19914` BFS 295 对象 → 只有 **#18536**（Position Default #34664 与 P11=1 覆盖 #47498 都指它）和 **#81168**（CompanyUnit→CompanyDescriptor 链）。其余 12 个目标都不在 BFS。 |
| 最大坑 | 不是模型；共享件别原地改；T-34 两个 Position 必须一起改；`deep_clone.py` 不克隆这条链；5 个 EXE-only 字段不能按 NDF 写；2 个孤立对象不能当模板。 |

## 1. 对象图里的位置

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
├─ Modules[4] → TModuleSelector #21125 (PositionController)
│    ├─ Default → TPositionModuleDescriptor #34664 ──GfxDescriptorPorteur──▶ #18536 GfxPorteurUniteTerrestre
│    └─ Selection[0] → TModuleSelectorFilter #34635 ─Descriptor→ TPositionModuleDescriptor #47498 ──GfxDescriptorPorteur──▶ #18536
└─ Modules[8] → TModuleSelector #28610 (CompanyUnitController)
     └─ Default → TCompanyUnitModuleDescriptor #41577 → CompanyDescriptor → TUniteDescriptor #53657
          └─ Modules[0] → TUnitListCompanyModuleDescriptor #58979 ──PorteurDescriptor──▶ #81168 GfxPorteurCompany
```

```text
Unit_2eme_REP / 372 个步兵 (TUniteAuSolDescriptor → … → TGroupeCombatModuleDescriptor #34545)
├─ GfxPorteur      → #47437 GfxPorteurUniteTerrestreInfanterie   {CreeSoundSlot=True}
└─ GfxPorteurGhost → #18532 GfxPorteurUniteTerrestreGhost       {PlaqueSurLeSol, AligneSurLeSol, CreeSoundSlot, AlwaysTeleportASAP 全 True}
```

```text
TBaseUniteConstantes #18529   (唯一实例；top=True；0 入边；19 个属性) —— 疑似全局常量单例
├─ GfxPorteur_Ghost_OmbreVolant      → #18530 GfxPorteurOmbreVolanteGhost
├─ GfxPorteur_Ghost_Batiment         → #18531 GfxPorteurBatimentGhost
├─ GfxPorteur_Ghost_UniteTerrestre   → #18532 GfxPorteurUniteTerrestreGhost
├─ GfxPorteur_Ghost_UniteVolante     → #18533 GfxPorteurUniteVolanteGhost
├─ GfxPorteur_OmbreVolant            → #18534 GfxPorteurOmbreVolante
├─ GfxPorteur_Batiment               → #18535 GfxPorteurBatiment
├─ GfxPorteur_UniteTerrestre         → #18536 GfxPorteurUniteTerrestre
├─ GfxPorteur_UniteVolante           → #18537 GfxPorteurUniteVolante
└─ GfxPorteur_DistrictPointDeTir     → #18547 GfxPorteurDistrictPointDeTir
（另有 GfxPorteur_GroupHelperInfanterie → #18538 TGfxDescriptorPorteurGroupHelper；GfxCheminGhost → #18543 TGfxDescriptorPath）
```

- `TPositionModuleDescriptor` 的 58 条出边分布：**#18536 35 / #18537 17 / #113586 4 / #18535 2**（#18535 一个来自 FOB Position #34306，一个来自 UnitBarycentre 的 Position #114240；#18535 还有一条 `TUniteDescriptorBarycentre.GfxDescriptorPorteur` 直挂）。
- `TGroupeCombatModuleDescriptor`：**372 个实例**，`GfxPorteur` 372/372→#47437，`GfxPorteurGhost` 372/372→#18532；都是 372 个 `TUniteAuSolDescriptor` 步兵单位，T-34 不在内。
- `TUnitListCompanyModuleDescriptor.PorteurDescriptor`：**7/7 → #81168**，7 个模块为 #58979,#59731,#74508,#74909,#77119,#81099,#113253。
- 没有任何 `TApparenceModelModuleDescriptor` / `TGfxDescriptor` / `TGfxBuilder` / `TWeaponModelHolder` 指向本类；375 类里也没有 `TUnitApparence`（0 类/0 对象）。

## 2. 全库数据画像

### 2.1 类声明与 14 个实例

`schema_reference.json → TGfxDescriptorPorteur`：`objects=14`、5 个属性。本轮用 `core/ndf.py` 只读重算 `everything.ndfbin`（126,019 对象 / 375 类 / 1,996 个 used 属性 / 385,763 条 ObjectReference 值）**逐项一致**。类索引 43；属性 id 249–253：`_ShortDatabaseName`(TableString)、`CreeSoundSlot`(Bool)、`AlwaysTeleportASAP`(Bool)、`PlaqueSurLeSol`(Bool)、`AligneSurLeSol`(Bool)。

| 属性 | 类型 | 填充 | 对照 `schema_reference` 的取值 |
|---|---|---:|---|
| `_ShortDatabaseName` | TableString | 14/14 | 14 个值互不相同 |
| `CreeSoundSlot` | Bool | 13/14 | 13 True；唯一缺省 #81168 |
| `AlwaysTeleportASAP` | Bool | 4/14 | 4 True = #18530,#18531,#18532,#18533（恰为 4 个 Ghost） |
| `PlaqueSurLeSol` | Bool | 4/14 | 4 True = #18531,#18532,#18535,#113586 |
| `AligneSurLeSol` | Bool | 3/14 | 3 True = #18532,#18536,#113586 |

- 14 个对象 **全部 top=True**（在 TOPO 顶层集里），**都没有 `ClassNameForDebug`**。
- 所有显式 Bool 都是 `True`，全库本类 **0 个 False 样例**。NDF 的稀疏规则是「只写需要覆盖默认值的属性」；因此未写字段按默认（Bool 推断 False）读是合理做法，但「缺省= False」未被实测（见 §9）。
- 4 个 Bool 的组合只有 **8 种**，见 2.3。

### 2.2 14 个实例全名单 + 字段矩阵

> 入边 = 直接指到这个对象的全部 ObjectReference（值级，包含嵌套 List/MapList/Map）。「单位根」= 从该根类型的对象做前向 BFS 能到达此对象的根数；`Au` = `TUniteAuSolDescriptor`，`Un` = `TUniteDescriptor`，`Ba` = `TUniteDescriptorBarycentre`。

| id | `_ShortDatabaseName` | Cree | Alw | Plaq | Alig | 入边 | 单位根 Au / Un / Ba | 说明 |
|---:|---|:---:|:---:|:---:|:---:|---:|---|---|
| 18530 | `GfxPorteurOmbreVolanteGhost` | ✓ | ✓ | — | — | 1 | 0 / 0 / 0 | 飞影 Ghost；仅 `TBaseUniteConstantes.GfxPorteur_Ghost_OmbreVolant` |
| 18531 | `GfxPorteurBatimentGhost` | ✓ | ✓ | ✓ | — | 1 | 0 / 0 / 0 | 建筑 Ghost；仅常量 |
| 18532 | `GfxPorteurUniteTerrestreGhost` | ✓ | ✓ | ✓ | ✓ | 373 | 372 / 0 / 0 | 372 个步兵 GC 的 `GfxPorteurGhost` + 全局常量；四个 Bool 全 True |
| 18533 | `GfxPorteurUniteVolanteGhost` | ✓ | ✓ | — | — | 1 | 0 / 0 / 0 | 飞行单位 Ghost；仅常量 |
| 18534 | `GfxPorteurOmbreVolante` | ✓ | — | — | — | 1 | 0 / 0 / 0 | 飞影；仅常量 |
| 18535 | `GfxPorteurBatiment` | ✓ | — | ✓ | — | 4 | 0 / 23 / 1 | 23 个 `Building_FOB_*` + `UnitBarycentre`；2 个 Position（#34306、#114240）+ 1 直挂 + 1 常量 |
| 18536 | `GfxPorteurUniteTerrestre` | ✓ | — | — | ✓ | 36 | 2204 / 23 / 0 | **默认地面载体**；全部 2,204 AuSol 根 + 23 个 Fire/Smoke 效果；T-34 走 Position 用它 |
| 18537 | `GfxPorteurUniteVolante` | ✓ | — | — | — | 18 | 1199 / 360 / 0 | 空中/导弹载体；360 个 `Missile_*` TUniteDescriptor 根 + 1,199 AuSol 根 |
| 18547 | `GfxPorteurDistrictPointDeTir` | ✓ | — | — | — | 1 | 0 / 0 / 0 | 仅常量 `GfxPorteur_DistrictPointDeTir` |
| 47437 | `GfxPorteurUniteTerrestreInfanterie` | ✓ | — | — | — | 372 | 372 / 0 / 0 | 372 个步兵 GC 的 `GfxPorteur`；**不是模型** |
| 81168 | `GfxPorteurCompany` | — | — | — | — | 7 | 2204 / 2250 / 0 | 7 个公司模块的 `PorteurDescriptor`；唯一没有 Bool 的实例 |
| 113586 | `GfxPorteurUniteTerrestrePlaqueSurSol` | ✓ | — | ✓ | ✓ | 4 | 0 / 4 / 0 | 4 个测试/假目标 Position；带 Plaque + Aligne 的现成组合 |
| 113587 | `GfxPorteurUniteTerrestreBattleGroup` | ✓ | — | — | — | 0 | 0 / 0 / 0 | 孤立（0 入边）；短名暗示战斗群，未证实 |
| 113588 | `GfxPorteurCadavre` | ✓ | — | — | — | 0 | 0 / 0 / 0 | 孤立（0 入边）；短名暗示残骸/尸体，未证实 |

> 单位根是「前向可达根数」，与「直接入边」不同：例如 #18536 直接入边 36 条（35 个 Position 模块 + 1 常量），但 35 个 Position 模块被 2,227 个单位共享，所以单位根是 2,227（2,204 AuSol + 23 TUniteDescriptor）。#81168 同理 7 条直接入边覆盖 4,454 个根。

### 2.3 8 种 Bool 组合（全部 14 个实例）

| 组合（按 Cree / Always / Plaque / Aligne） | 数量 | 对象 |
|---|---:|---|
| Aligne + Always + Cree + Plaque | 1 | 18532 |
| Aligne + Cree + Plaque | 1 | 113586 |
| Always + Cree + Plaque | 1 | 18531 |
| Aligne + Cree | 1 | 18536 |
| Always + Cree | 2 | 18530, 18533 |
| Cree + Plaque | 1 | 18535 |
| Cree only | 6 | 18534, 18537, 18547, 47437, 113587, 113588 |
| 无 Bool（仅短名） | 1 | 81168 |

- 4 个 Ghost 变体（18530–18533）全部 `AlwaysTeleportASAP=True`，其他 10 个全无。
- 3 个 `AligneSurLeSol=True` 的对象（18532/18536/113586）都是「地面」类，其中 2 个还带 Plaque（18532、113586）。
- 14 个实例的短名都不同、无重复配置对象（但有 8 种字段组合，说明同一配置故意用在多个类别上，如 `Cree only` 6 个）。

### 2.4 入边 / 可达性 / 祖先

**全部入边 = 819 条 / 439 个不同源 / 5 个源类；0 条来自其它 370 个类。**

| 源类.字段 | 条数 | 目标（条数） |
|---|---:|---|
| `TGroupeCombatModuleDescriptor.GfxPorteur` | 372 | #47437 ×372 |
| `TGroupeCombatModuleDescriptor.GfxPorteurGhost` | 372 | #18532 ×372 |
| `TPositionModuleDescriptor.GfxDescriptorPorteur` | 58 | #18536 ×35；#18537 ×17；#113586 ×4；#18535 ×2 |
| `TBaseUniteConstantes` 的 9 个 `GfxPorteur_*` 字段 | 9 | #18530,#18531,#18532,#18533,#18534,#18535,#18536,#18537,#18547 各 1 |
| `TUnitListCompanyModuleDescriptor.PorteurDescriptor` | 7 | #81168 ×7 |
| `TUniteDescriptorBarycentre.GfxDescriptorPorteur` | 1 | #18535 ×1 |
| **合计** | **819** | 12 个目标有入边；113587/113588 为 0 |

**从对象根前向 BFS（递归所有 ObjectReference，含 List/MapList/Map 的值）：**

| 根类 | 根数 | BFS 对象数 | 可达的本类目标（根数） |
|---|---:|---:|---|
| `TUniteAuSolDescriptor` | 2,204 | 93,866 | #18532 (372)、#18536 (2,204)、#18537 (1,199)、#47437 (372)、#81168 (2,204) |
| `TUniteDescriptor` | 2,641 | 9,977 | #18535 (23)、#18536 (23)、#18537 (360)、#81168 (2,250)、#113586 (4) |
| `TUniteDescriptorBarycentre` | 1 | 7 | #18535 (1) |
| `TBaseUniteConstantes` | 1 | 41 | #18530–#18537、#18547（9 个，各 1） |

- 四类根并集 = **12/14**；**仅单位根（不含常量）= 7/14**（18532,18535,18536,18537,47437,81168,113586）；**仅常量可达 = 5 个**（18530,18531,18533,18534,18547）；**完全不可达 = 2 个**（113587,113588）。
- `TUniteAuSolDescriptor` 的 2,204 个根 = **全部** TUniteAuSolDescriptor；其中 372 个是步兵（同时可达 #47437/#18532 与 #18536/#81168），其余是地面车辆等（可达 #18536，#18537 的部分可达）。
- `TUniteDescriptor` 的 23 个 #18536 根全是 `Fire_*`/`Smoke_*`/`FireWithHighSpreadProba`（14 Smoke、8 Fire、1 WithHighSpread）；360 个 #18537 根全是 `Missile_*`；23 个 #18535 根全是 23 个 `Building_FOB_*`；`#113586` 的 4 个根是 `FakeTargetInGeoDB`、`FakeTargetForShowRoom`、`WargameFireForTestIA`、`WargameSmokeForTestIA`。
- 本类 **全部 14 个 top=True**，但 top=True 不是「有人用」：上述可达性才是。两个孤立对象同样是 top=True 且有短名。

### 2.5 T-34 的可达路径（BFS 295 对象）

T-34 `Unit_T34_85M #19914` 的 BFS（295 个对象）命中本类 **2 个**：

1. **#18536**：`#19914.Modules[4]` → `TModuleSelector #21125`（PositionController）→ `Default` #34664 → `GfxDescriptorPorteur` #18536；同时 `Selection[0]` → `TModuleSelectorFilter #34635` → `Descriptor` #47498 → `GfxDescriptorPorteur` #18536。**Default 与 P11=1 覆盖件都指它**（因此只改一条会两态不一致）。
2. **#81168**：`#19914.Modules[8]` → selector #28610（CompanyUnitController）→ `Default` #41577 `TCompanyUnitModuleDescriptor` → `CompanyDescriptor` #53657 `TUniteDescriptor` → `Modules[0]` #58979 `TUnitListCompanyModuleDescriptor` → `PorteurDescriptor` #81168。

T-34 不达 #18532/#47437（不是步兵）、#18537（本 BFS 未出现该 Position 载体）、#18535、#113586、五个常量专属项和两个孤立项。

> 顺带复核共享：T-34 的 Position 默认件 #34664 的祖先含 **230 个 TUniteAuSolDescriptor 根**，覆盖件 #47498 的祖先含 **426 个**；它们各自只被 1 个 selector/filter 直接引用，但仍被大量单位共享。改 T-34 的 Position 链不能原地改这两个模块，要 clone selector→filter→Position→载体整条链。

## 3. 五个声明属性（含义 / 典型值 / 改法）

> 以下 4 个 Bool 的中文含义是**推测**（法文字面 + 共现 + EXE 名表）；除特别说明外，语义均未实测。结构/取值/计数是确定的。

### 3.1 `_ShortDatabaseName`（TableString，14/14）

- **值**：14 个唯一短名如下（#id 名字）：18530 `GfxPorteurOmbreVolanteGhost`、18531 `GfxPorteurBatimentGhost`、18532 `GfxPorteurUniteTerrestreGhost`、18533 `GfxPorteurUniteVolanteGhost`、18534 `GfxPorteurOmbreVolante`、18535 `GfxPorteurBatiment`、18536 `GfxPorteurUniteTerrestre`、18537 `GfxPorteurUniteVolante`、18547 `GfxPorteurDistrictPointDeTir`、47437 `GfxPorteurUniteTerrestreInfanterie`、81168 `GfxPorteurCompany`、113586 `GfxPorteurUniteTerrestrePlaqueSurSol`、113587 `GfxPorteurUniteTerrestreBattleGroup`、113588 `GfxPorteurCadavre`。
- 14 个都没有 `ClassNameForDebug`。名字在 STRG 里各 1 份；扫描所有对象字段值，**只有对象自己的 `_ShortDatabaseName` 使用该串**，没有其它字段按字符串引用它；NDF 的 819 条入边全部是 ObjectReference（按对象 id）。9/14 名字同时出现在 TRAN 表（`GfxPorteurUniteTerrestre` 等），但没有任何对象字段以 TRAN 值引用这些 token（10 个 `GfxPorteur*` trans 的引用计数都是 0）。
- **工具侧线索**：rd_mod 的 `.wsd` 用 `GfxDescriptorPorteur : t09 = &"GfxPorteurUniteTerrestre"` / `PorteurDescriptor : t09 = &"GfxPorteurCompany"` 这种**名字符号**写引用（11/14 个 `.unit.wsd` 有，例 `XJU9_ZTZ_99A_CHI.unit.wsd` L115、L126、L1189）。这是外部工具导出的 WSD 源，说明工具会按名字认对象，**不证明游戏运行期按名查找**。
- **改法**：clone 时给新对象一个**唯一的新短名**（保留 `GfxPorteur…` 前缀便于人读）；不要与现有 14 个重名，也不要把共享原件改名。改名运行时后果未测（T-GFXP-07；NDF 内无字符串引用，预期只是元数据行为）。它不是 `ClassNameForDebug`，不要把它当类名。

### 3.2 `CreeSoundSlot`（Bool，13/14 True）

- **法文字面**：`Crée SoundSlot`（创建声音槽位）。**推测**：在创建载体 GFx 实例时建一个可被声音系统占用的 sound slot。本类没有任何 ObjectReference 可以指定声音文件/`TSoundDescriptor`，所以至多是槽位开关，不是「选哪个声音」。
- **典型值**：13/14 True，唯一缺省 **#81168 GfxPorteurCompany**（公司载体）；4 个 Position 目标、步兵 #47437/#18532 都是 True。没有 False 样例。
- **改法**：clone 后把字段删掉/写 False 即可做开关实验（T-GFXP-06）；要保留原行为就照模板留 True。**坑**：缺字段只是稀疏没写，不能当「有 False 样本」；它不指向声效，换指定声效得去别的类。

### 3.3 `AlwaysTeleportASAP`（Bool，4/14 True）

- **法文字面**：`总是尽快传送`。**推测**：ghost/占位载体的 GFx 实例不做平滑插值，出现或跟随时立即贴到目标位置（与 Ghost 语义、ASAP 一致）。
- **典型值**：4/14 True，**恰好是 4 个 Ghost 变体**：#18530 `GfxPorteurOmbreVolanteGhost`、#18531 `GfxPorteurBatimentGhost`、#18532 `GfxPorteurUniteTerrestreGhost`、#18533 `GfxPorteurUniteVolanteGhost`；5 个非幽灵载体、步兵常规 #47437、公司 #81168、#113586、2 个孤立项都不设。
- **改法**：只在幽灵载体克隆上保留/调整。给非 ghost（如 #18536）加 True 的后果未测（可能瞬移/抖动，T-GFXP-05）。验证幽灵：克隆步兵 `GfxPorteurGhost` #18532 → 删 AlwaysTeleportASAP → GC.GfxPorteurGhost 指 clone → 拖动移动命令看幽灵是否从「立即贴到目标」变成插值/延迟（T-GFXP-04）。

### 3.4 `PlaqueSurLeSol`（Bool，4/14 True）

- **法文字面**：地面上的板/贴片。**推测**：给载体启用脚下的地面贴片/贴地投影（可能是贴花、阴影、选中底板或建筑基座；不是 mesh，本类没有资源引用）。
- **典型值**：4/14 True = #18531 `GfxPorteurBatimentGhost`、#18532 `GfxPorteurUniteTerrestreGhost`、#18535 `GfxPorteurBatiment`、#113586 `GfxPorteurUniteTerrestrePlaqueSurSol`。普通地面载体 #18536 没有；空中 #18537、步兵 #47437、公司 #81168 也没有。
- **同名线索**：`PlaqueSurLeSol` 这个字符串也被 `TGfxDescriptorPath` / `TGfxDescriptorPathZonePortee` 用作属性（NDF 无继承，按类各自声明）；只能证明名字同源，不能证明 C++ 实现/偏移相同。
- **改法**：现成组合可把克隆 T-34 的 Position 指 #113586（Plaque+Aligne+Cree，T-GFXP-01），或 clone #18536 只加 `PlaqueSurLeSol=True`（T-GFXP-02）。看不见效果不代表没用，可能作用在底层贴片/选择辅助。不要期待它能换模型。

### 3.5 `AligneSurLeSol`（Bool，3/14 True）

- **法文字面**：对齐到地面。**推测**：让载体 GFx 实例贴随地形——吸到地表高度，可能还包括坡面法线/俯仰横滚（未测）。
- **典型值**：3/14 True = #18532 `GfxPorteurUniteTerrestreGhost`、#18536 `GfxPorteurUniteTerrestre`、#113586 `GfxPorteurUniteTerrestrePlaqueSurSol`；三者都是「地面」类载体。空中 #18537、建筑 #18535、飞影系列、步兵常规 #47437、公司 #81168 都没有。
- **改法**：普通地面单位默认用 #18536（保留 True）。T-34 必须**同时改两个** Position（Default #34664、P11=1 覆盖 #47498）；也可 clone #18536 删 `AligneSurLeSol` 做 T-GFXP-03。给空中载体加它的后果未测。

## 4. EXE 侧：注册函数、RTTI 与未进 NDF 的字段

- **RTTI**（`archive/shelved/reverse_engineering/re_rtti.txt`）：`TGfxDescriptorPorteur` L5761；`TProperty<bool, TGfxDescriptorPorteur>` L5776；邻居 `TGfxDescriptorPorteurGroupHelper` L5777、`TGfxDescriptorPorteurWithScaleInformations` L5778；运行期组件 `TTargetAdapterGfxInstancePorteur` L5798、`TGfxInstancePorteur` L5865。NDF 的 375 类里**没有** `TGfxInstancePorteur` / `TTargetAdapterGfxInstancePorteur` / `TGfxDescriptorPorteurWithScaleInformations`（0 实例）；`TGfxDescriptorPorteurGroupHelper` 有 1 个 #18538（`_ShortDatabaseName='GfxPorteurGroupHelperInfanterie'`，仅被 `TBaseUniteConstantes.GfxPorteur_GroupHelperInfanterie` 引用，不属本类）。
- **EXE 静态（未启动）**：`WarGame3.exe.orig`（30,103,040 B）里类名字符串 `0x1991750`（xref 在 `0x96a503 push`；类访问器 `0x96a4a0` 由 `0x96f660` 调用）。属性注册回调 `0x9704d0`（`0x96f68d push`）在 `0x970500–0x970904` 依次 push 9 个属性名，`0x970929 ret`。这证明它确实是本类的字段注册函数。
- **`_ShortDatabaseName` 不在这个注册块**（它是通用短名，按对象 id 存在）；下面的 9 个是 EXE 注册的**专用**属性名：

| 序 | EXE 注册名 | 字符串地址 | NDF 本类是否用 | 说明 |
|---:|---|---|---|---|
| 1 | `PlaqueSurLeSol` | 0x19912f4 | 是，4/14 | 与 Path 类共享字符串 |
| 2 | `AligneSurLeSol` | 0x1991768 | 是，3/14 | 仅地面类 |
| 3 | `CreeSoundSlot` | 0x1991778 | 是，13/14 | 缺 #81168 |
| 4 | `ScaleDependentZCamera` | 0x1991788 | **否（NDF 0）** | 仅 EXE |
| 5 | `NoInterpolation` | 0x19917a0 | **否（NDF 0）** | 仅 EXE |
| 6 | `DontForceInsideWorld` | 0x19917b0 | **否（NDF 0）** | 仅 EXE |
| 7 | `AlwaysTeleportASAP` | 0x19917c8 | 是，4/14 | 恰为 4 个 Ghost |
| 8 | `Decalage` | 0x19917dc | **否（NDF 0）** | 仅 EXE |
| 9 | `Roll` | 0x19917ec | **否（NDF 本类 0）** | 此名在别的类也出现（如 TCriticalEffect_*），不是本类数据 |

- 本轮 NDF 的 used-only 属性表共 1,996 条（=全库实际用到的 1,996 对，未用属性不出现）；因此「NDF 没写」不证明引擎不认这 5 个 EXE-only 字段。它们是否真的属于本类、类型/默认值/是否被本版本消费，都需原始属性表写入/进一步逆向（见 §9、T-GFXP-11）。
- 只读证据：`re_xrefs.pkl` 的 xref 表、PE 解析 + capstone 反汇编（本会话只读，没有修改 EXE/NDF，也没有启动游戏）。

## 5. 引用谁 / 被谁引用（结构图）

**出边：0。** 5 个声明字段均为 Bool/TableString；遍历 14 个对象所有属性，没有任何 ObjectReference。它不指向 mesh、动画、贴图、声音、模板。不要期待从本类反查资源。

**入边（按源类）：**

| 源类 | 字段 | 条数 | 目标 |
|---|---|---:|---|
| `TPositionModuleDescriptor` | `GfxDescriptorPorteur` | 58 | #18536 35 / #18537 17 / #113586 4 / #18535 2 |
| `TGroupeCombatModuleDescriptor` | `GfxPorteur` | 372 | #47437 全部 |
| `TGroupeCombatModuleDescriptor` | `GfxPorteurGhost` | 372 | #18532 全部 |
| `TUnitListCompanyModuleDescriptor` | `PorteurDescriptor` | 7 | #81168 全部 |
| `TUniteDescriptorBarycentre` | `GfxDescriptorPorteur` | 1 | #18535 |
| `TBaseUniteConstantes` | 9 个 `GfxPorteur_*` 字段 | 9 | 18530,18531,18532,18533,18534,18535,18536,18537,18547 各 1 |

**`TBaseUniteConstantes #18529` 的 9 个字段逐项：**

| 字段 | 目标 | 目标短名 |
|---|---:|---|
| `GfxPorteur_Ghost_OmbreVolant` | 18530 | GfxPorteurOmbreVolanteGhost |
| `GfxPorteur_Ghost_Batiment` | 18531 | GfxPorteurBatimentGhost |
| `GfxPorteur_Ghost_UniteTerrestre` | 18532 | GfxPorteurUniteTerrestreGhost |
| `GfxPorteur_Ghost_UniteVolante` | 18533 | GfxPorteurUniteVolanteGhost |
| `GfxPorteur_OmbreVolant` | 18534 | GfxPorteurOmbreVolante |
| `GfxPorteur_Batiment` | 18535 | GfxPorteurBatiment |
| `GfxPorteur_UniteTerrestre` | 18536 | GfxPorteurUniteTerrestre |
| `GfxPorteur_UniteVolante` | 18537 | GfxPorteurUniteVolante |
| `GfxPorteur_DistrictPointDeTir` | 18547 | GfxPorteurDistrictPointDeTir |

`TBaseUniteConstantes #18529` 还有 `GfxPorteur_GroupHelperInfanterie→#18538`（`TGfxDescriptorPorteurGroupHelper`）和 `GfxCheminGhost→#18543`（`TGfxDescriptorPath`），不是本类。`#18529` 自身 **top=True、0 入边、19 个属性**。

**没有的引用**：`TApparenceModelModuleDescriptor`（2,263）、`TGfxDescriptor`（25）、`TGfxBuilder`（24）、`TWeaponModelHolder`（372）、以及 375 类中的任何其它类都没有到本类的 ObjectReference；`TUnitApparence` 类本身不存在。

## 6. 共享、可达性、T-34

- **12/14 有入边**；直接入边最高：`#18532` 373、`#47437` 372、`#18536` 36、`#18537` 18、`#81168` 7、`#18535` 4、`#113586` 4；其余 18530/18531/18533/18534/18547 各 1（全部来自同一个 #18529）；#113587/#113588 为 0。
- **没有单位独占的实例**：所有有入边的对象都被多个根共享（或只由全局常量指向）。改任何对象前先 clone。
- **#18532 与 #47437** 各被 372 个步兵班的 GC 共用（前者另 +1 常量）；`#47437` 只有 `CreeSoundSlot=True`、`#18532` 四 Bool 全 True。它们不是模型——步兵模型在 `TGroupeCombatModuleDescriptor.GfxWeaponModels → TWeaponModelHolder`。
- **#81168** 只有 `_ShortDatabaseName='GfxPorteurCompany'`，无 Bool；7 个 `TUnitListCompanyModuleDescriptor`（#58979,#59731,#74508,#74909,#77119,#81099,#113253）全指它，静态覆盖 2,204 AuSol + 2,250 TUniteDescriptor = 4,454 根。
- **#18535** 的 4 条入边来自 2 个 Position（FOB #34306、UnitBarycentre #114240）、`TUniteDescriptorBarycentre` 直挂、TBase 常量；可达 23 个 FOB + UnitBarycentre。
- **全 14 个 top=True**、名字唯一；**没有独占实例**、没有重复对象；有 8 种 Bool 组合（§2.3）。
- **T-34**：BFS 295 对象命中 2 个（#18536、#81168）；#18536 走两条 Position（Default #34664 与 P11=1 #47498），#81168 走 CompanyUnit 链。T-34 **不**用 #18532/#47437/#18537/#18535/#113586/常量专属/孤立对象。
- 其他单位根可达的 5 个（不含 #18536/#113586 等）：完整 7 个 = 18532,18535,18536,18537,47437,81168,113586；仅常量 5 个 = 18530,18531,18533,18534,18547；不可达 2 个 = 113587,113588（见 §2.4）。

## 7. 怎么用 / 怎么改

1. **先判断是不是该找它**：要换外观/模型，走 `TApparenceModelModuleDescriptor.Depiction → TDepictionTemplate → TDepictionDescriptor.MeshDescriptor`（地面/建筑）或 `TGroupeCombatModuleDescriptor.GfxWeaponModels → TWeaponModelHolder`（步兵）。本类只影响载体 GFx 实例的贴片 / 贴地 / 声音槽 / 幽灵传送。
2. **按用途选模板**：

   | 用途 | 载体模板 | 字段 / 现有值 |
   |---|---|---|
   | 普通地面单位 Position | **#18536** `GfxPorteurUniteTerrestre` | `AligneSurLeSol=True, CreeSoundSlot=True` |
   | 空中/导弹 Position | **#18537** `GfxPorteurUniteVolante` | `CreeSoundSlot=True` |
   | FOB / 建筑 / UnitBarycentre | **#18535** `GfxPorteurBatiment` | `PlaqueSurLeSol=True, CreeSoundSlot=True` |
   | 需要现成 Plaque+Aligne 组合的试验 | **#113586** `GfxPorteurUniteTerrestrePlaqueSurSol` | `Plaque+Aligne+Cree=True`（只读引用） |
   | 步兵常规 / 幽灵 | **#47437** / **#18532** | 见 §1；两件都由 372 个 GC 共享 |
   | 公司 / UnitListCompany | **#81168** `GfxPorteurCompany` | 仅短名；7 个模块共享 |

3. **clone（不要原地改）**：`core/deep_clone.py` 的 `CLONE_CLASSES` 不含 `TGfxDescriptorPorteur`、`TPositionModuleDescriptor`、`TGroupeCombatModuleDescriptor`、`TUnitListCompanyModuleDescriptor`（也不含 `TModuleSelectorFilter`）。深克隆单位后这些指针仍指原共享对象。要独立改，手动 clone 载体（复制为一个新的 `TGfxDescriptorPorteur`，改 `_ShortDatabaseName`），再逐层接线。T-34 需 clone 完整的 selector→filter→Position→#18536 链（或 clone 两个 Position + selector/filter，并把它们改指 clone，再 clone #18536）；只改 #34664/#47498 会波及 230/426 个根。
4. **接线位置**：Position 要让 **Default 与每个 P11=1 filter 的 Descriptor 都指同一 clone**（T-34：`#21125.Default=#34664` 与 `#34635.Descriptor=#47498` 都要改；「覆盖件」是完整描述符，不回落）。步兵改 `GroupeCombat.GfxPorteur`（常规）和 `GfxPorteurGhost`（幽灵）；公司改公司模块的 `PorteurDescriptor`（clone 那个模块）；UnitBarycentre 有直接 `GfxDescriptorPorteur` 字段和 Position 两处都指 #18535，要一起改。
5. **改 Bool**：仅写 `True` 或把该属性删掉（稀疏 NDF）；不要写不存在的属性，不要写字符串代替 Bool。全库没有 False 样本；要加 False 就做实验版并记下对照。推荐一次只动一个 flag（T-GFXP-02/03/04/06）。
6. **推荐实验起步（不启动游戏的本档只写规格）**：clone #18536 → 克隆 T-34 两个 Position 指 clone → 分别 A：加 `PlaqueSurLeSol=True`；B：删 `AligneSurLeSol`；C：删 `CreeSoundSlot`；D：加 `AlwaysTeleportASAP=True`。另做 #113586 现成组合（T-GFXP-01）与步兵幽灵 #18532（T-GFXP-04）对照。
7. **不要动全局常量**：`TBaseUniteConstantes #18529` 的 9 个 `GfxPorteur_*` 字段 0 入边但 top=True；它可能是引擎按类加载的全局单例，5 个目标仅由它可达。除非做 T-GFXP-09 的实验版，不要改它。
8. **不要给 ApparenceModel/GfxDescriptor 加字段**：本类没有任何模型引用；`TApparenceModelModuleDescriptor` 的 `GfxDescriptor` 字段是另一个类（`TGfxDescriptor` 族）的入口，与 `GfxDescriptorPorteur` 只是名字相邻。
9. **EXE-only 5 字段（ScaleDependentZCamera、NoInterpolation、DontForceInsideWorld、Decalage、Roll）**：本轮 NDF 严格 schema 不接受；只能在原始属性表/别的版本里试。不要把未知属性硬写进 NDF。

## 8. 坑（改前必读）

- **不是模型**：0 条 ObjectReference 出边，5 个字段里没有 mesh/FileName/DepictionTemplate/资源引用；不要把「载体外观」读成网格资产。
- **「5 个 Bool」是误读**：是 **4 Bool + 1 TableString**；短名不是 Bool。
- **没有 False 样本**：全库本类 Bool 取值只有 True；未写字段按默认（推断 False），这是稀疏约定，不是已实测的等价。
- **AlwaysTeleportASAP 只在 4 个 Ghost 上**：给正常单位加它未验证。
- **共享极重**：#47437/#18532 各 372 个步兵、#81168 7 个公司模块 / 4,454 根、#18536 35 Position / 2,227 根、#18537 17 Position / 1,559 根。改原件之前 clone。
- **T-34 有两条 Position 都指 #18536**（Default #34664、P11=1 #47498），只改 Default 会被覆盖压住；而且这两个 Position 本身也被 230/426 个根共享，要 clone 整条链。
- **UnitBarycentre 有两条路径指 #18535**（自己的直挂字段 + Position #114240）；FOB 的 #34306 也是 #18535。
- **TBaseUniteConstantes #18529 的 0 入边≠无用**：top=True、19 属性、9 个到本类；5 个目标是它的唯一入口。未测前别动。
- **113587/113588 是孤立对象**（0 入边、top=True、有短名）；不要当模板，也不要在没有 Test 的情况下假定它们能工作。
- **deep_clone.CLONE_CLASSES 不含这条链**：单位深克隆后 GfxDescriptorPorteur/GfxPorteur/GfxPorteurGhost/PorteurDescriptor 仍指原对象；手动 clone + 重接。
- **`_ShortDatabaseName` ≠ `ClassNameForDebug`**（14 个都没有后者）；NDF 内没有其它字段按名字引用它。但 rd_mod WSD 用名字符号，别把名字改乱。
- **别把 5 个 EXE-only 属性当可写字段**：NDF 的 used-only 属性表没有它们；严格 schema 会拒绝。`Roll` 在别的类有，但不是本类。
- **同名字 `PlaqueSurLeSol` 也属于 Path 类**：NDF 无继承；不要假设同一实现/语义。
- **别把 TGfxDescriptorPorteurGroupHelper #18538 / TGfxDescriptorPorteurWithScaleInformations（RTTI-only）/ TGfxDescriptorPath 当本类**；#18538 只有短名、属于另一个类。
- **CreeSoundSlot 不引用声音资源**：它只是 Bool；不要在这里写 `TSoundDescriptor` 引用或文件路径。
- **top=True 不等于被用**：单位根可达 7 个，仅常量 5 个，2 个孤立；枚举全库对象时别只看 top。

## 9. 未知项 / 需要实验

1. **四个 Bool 的运行期语义**未实测：PlaqueSurLeSol 的可见形态（贴花/阴影/选中底板/建筑基座？何时出现）；AligneSurLeSol 是只吸高度还是也贴坡面法线/俯仰横滚；CreeSoundSlot 建什么声音槽、声源从哪来；AlwaysTeleportASAP 是否只在 ghost 出现/移动时生效。
2. **稀疏默认**：全库没有 False 样本；缺字段是否等价 False，仍未测。
3. **Ghost 与 AlwaysTeleportASAP 的精确对应**：4 个 Ghost 变体都 True、其余全无，但不知道引擎何时用哪类 Ghost；OmbreVolante（飞影）具体用于飞机影子还是别的。
4. **CreeSoundSlot 在 #81168 缺失**：公司载体是真的不发声，还是漏写？
5. **`_ShortDatabaseName` 是否参与运行期查找**：NDF 0 条字符串引用、9/14 名字在 TRAN 但 0 TRAN 引用；rd_mod WSD 用名字符号（工具侧）；改名后果未测。
6. **TBaseUniteConstantes #18529**：0 入边、top=True、19 属性；引擎是否按类/硬编码加载它？5 个仅常量可达的目标是否真被消费？
7. **#113587 / #113588 的用途**：0 入边却 top=True 且有短名；预留/按名/EXE 硬编码/弃用？「BattleGroup」「Cadavre」只是短名线索。
8. **步兵双载体**：372 个步兵同时有 Position #18536（有 AligneSurLeSol）与 GC.GfxPorteur #47437（仅 CreeSoundSlot）；两个字段分别何时被谁消费？为何 #47437 不带 Aligne/Plaque？
9. **公司 PorteurDescriptor→#81168 的玩法/画面效果**：只剩短名，无 Bool，是否纯占位/调试标识？
10. **EXE-only 5 字段**：类型/默认值/是否历史残留；是否真属于同一个注册回调（已确认该回调注册它们，但不知道字段是否被读取）。NDF 常规写不进去。
11. **RTTI 运行期类/派生**：TGfxInstancePorteur、TTargetAdapterGfxInstancePorteur、TGfxDescriptorPorteurWithScaleInformations（无 NDF 实例）、TGfxDescriptorPorteurGroupHelper（#18538）与本类的继承/组合未知。
12. **PlaqueSurLeSol 同名复用**：TGfxDescriptorPath / PathZonePortee 与本类是否有共同基类/相同偏移，不能从 NDF 知道。
13. **top=True 的含义**：14 个全 top；top 只是导出/TOPO 标记，还是引擎按 top/类枚举？
14. **PorteurMustBeVisible 与这些 flag 的配合**（TPosition 深档 TP-T9 仍未执行）；载体不可见时是否禁用整个 GFx 实例。

## 10. 实验规格（status 全为 `not_run`；由 lead 统一测试通道执行）

> 与已有实验的关系：`TGroupeCombatModuleDescriptor` 深档的 **GC-T7** 已覆盖「克隆步兵 GfxPorteur + 改几个 Bool」；`TPositionModuleDescriptor` 深档的 **TP-T9** 已覆盖「克隆 T-34 的 GfxDescriptorPorteur 改 flags」。本表是类级别的细化/对照规格，不要求重复执行；建议优先 T-GFXP-01～04。

| id | status | 实验（what） | 预期 / 结果说明（未执行） |
|---|---|---|---|
| T-GFXP-01 | not_run | 在克隆的 T-34 链上把两个 Position 的 `GfxDescriptorPorteur` 从 #18536 改指现成 #113586（Plaque+Aligne+Cree）。A=只改 Default；B=只改 P11=1 override；C=两条都改。 | 若 C 出现地面贴片/贴地变化，说明 Plaque 可见且有实际效果，并验证覆盖件是完整两份、只改一份不会两态一致；若毫无变化，见 T-GFXP-02/03，可能载体不影响可见模型，需内部调试。 |
| T-GFXP-02 | not_run | clone #18536 → 只加 `PlaqueSurLeSol=True`（保留 Aligne/Cree），接到克隆 T-34 的两个 Position。部署比较静止/移动/选中/悬停时脚下是否有贴片。 | 预期出现可辨地面贴片；若只某状态出现，记录触发状态；若完全看不见，可能是内部/仅建筑/假目标有意义。 |
| T-GFXP-03 | not_run | clone #18536 → 删 `AligneSurLeSol`（其余不动），T-34 双 Position 指 clone。在平坦/斜坡/不平地与默认 #18536 对照，看载体贴地高度与朝向，确认模型 Depiction 不受影响。 | 预期去掉后载体不再随坡面法线/高度贴地；模型网格应不变。若都无变化，flag 可能只影响不可见辅助实例或触发条件未满足。 |
| T-GFXP-04 | not_run | 复制步兵（如 Unit_2eme_REP）selector/GC 链，clone #18532 → 删 AlwaysTeleportASAP（或 False），GC.GfxPorteurGhost 指 clone，对照默认 #18532。拖动/下达移动命令看幽灵预览是否不过渡。 | 若去掉后幽灵跟随变平滑/滞后，确认该 flag=幽灵立即传送；若无差别，可能只对特定 Ghost（建筑/飞机）或内部地址生效。 |
| T-GFXP-05 | not_run | clone #18536 → 加 `AlwaysTeleportASAP=True`，T-34 双 Position 指 clone；移动、转向、暂停、快速改址看载体/镜头/选择是否瞬移/抖动。也可试步兵常规 #47437 clone。 | 若非 ghost 也瞬移 → 该 Bool 是通用载体位置更新开关；无差别 → 只在 ghost 上下文读取或被其它门控。 |
| T-GFXP-06 | not_run | clone #18536（T-34）或 #47437（步兵），删 `CreeSoundSlot`/写 False，接回对应字段。比较引擎、武器、脚步、单位语音、选中提示音等位置音频。 | 预期若控制载体声音槽，相关位置声消失/变 2D；若全部无变，它可能只预建空槽或需有音源占用。本类不引用 TSoundDescriptor，不要期望在这里换声效。 |
| T-GFXP-07 | not_run | clone #18536 → `_ShortDatabaseName` 改成新名（如 GfxPorteurTest01），T-34 双 Position 指 clone；另做一次与 #18536 重名的 clone。看能否加载、功能是否变、重名是否报错。 | 预期功能不变（NDF 无其它字符串字段引用该名，全部按对象 id）→ 名字不参与运行期查找；若重名报错/被覆盖，说明有索引作用。 |
| T-GFXP-08 | not_run | 把 T-34 两个 Position 的 `GfxDescriptorPorteur` 分别改指 #113587（BattleGroup）和 #113588（Cadavre），不 clone。部署看能否加载、是否出现不同载体/贴片/报错。 | 仅验证这两个类型正确的对象能否被字段接受及有无可见效果；不能证明其原定用途；无入边且无差别可能是预留/弃用。 |
| T-GFXP-09 | not_run | 只改 TBaseUniteConstantes #18529 的 `GfxPorteur_Ghost_UniteTerrestre`→clone #18532（删 AlwaysTeleportASAP）；不动 372 个 GC.GfxPorteurGhost。给步兵下达移动命令看幽灵是否全体变化。 | 若全体变化 → 证明 0 入边的 TBaseUniteConstantes 是引擎加载的全局常量、该类字段确有作用；若不变 → 该常量可能冗余/只被别的系统用，或 GC 字段优先。 |
| T-GFXP-10 | not_run | clone 一个 TUnitListCompanyModuleDescriptor（如 #58979，多单位共用），测 `PorteurDescriptor`→clone #81168 加 CreeSoundSlot=True 或改指 #18536；部署公司单位，观察合并/选中/移动/音频。 | 预期 #81168 只有短名无 Bool，单改它可能无可见效果；出现差异才说明 PorteurDescriptor 被消费。7 个模块 / 4,454 根共用，务必 clone。 |
| T-GFXP-11 | not_run | 原始属性探针：常规 strict-schema 不应接受 ScaleDependentZCamera / NoInterpolation / DontForceInsideWorld / Decalage / Roll；仅当有 raw 属性表写入通道时，给 clone #18536 写 NoInterpolation=True 或 DontForceInsideWorld=True，进游戏看载体插值/世界边界是否变化。 | 预期常规 NDF 工具直接拒绝；若强行注入成功，才开始判断这 5 个 EXE 字段是否仍被消费。 |

## 11. 来源与检索记录

- `data/reports/schema_reference.json` → `TGfxDescriptorPorteur`（objects 14；5 props）。
- `data/ndf/everything.ndfbin` + `core/ndf.py` / `core/ndf_explore.py`：本轮只读重算 126,019 对象 / 375 类 / 1,996 used 属性 / 385,763 ObjectReference 值 / 382,584 唯一 src→target 边（%TEMP% 只读脚本）。
- `docs/UNIT_SCHEMA.md` L117–118、L341、L384、L511、L570、L588；`docs/modules/06-misc.md` L147–154；`docs/modules/05-identity-logic.md` L117–130。
- `docs/modules/deep/TPositionModuleDescriptor.md` §6.6 L258–270 与 `.json`（58→4 目标、14/5 字段、ResidentMario 引文；TP-T9）；`TGroupeCombatModuleDescriptor.md` §2.3 L117–127 与 `.json`（GfxPorteur #47437 / GfxPorteurGhost #18532；GC-T7）；`TGfxDescriptor.md` L29/L33/L194 与 `.json`（#18535/#114240/#114238 链）；`TGfxBuilder.md` L163–165；`TCompanyUnitModuleDescriptor.md` L167/L305/L317–318；`TWeaponModelHolder.md` L34/L150；`TUniteDescriptor.md` L245/L283。
- `docs/NDF_DATA_GRAMMAR.md` §1.3（严格 schema / 无继承 / 稀疏实例）、§1.4（ObjectReference）；`docs/UNIT_AUTHORING_GUIDE.md`（grep Porteur 0 命中）；`docs/modules/03-visual.md`、`docs/modules/00-overview.md`（grep Porteur/DescriptorPorteur 0 命中）。
- 社区/仓库检索：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（grep Porteur 0 命中）；`archive/research/rd_mod-src/development/docs/*.md`（0 命中）；`archive/research/rd_mod-src/.../*.unit.wsd`（11/14 个文件含 `&"GfxPorteurUniteTerrestre"` / `&"GfxPorteurUniteVolante"` / `&"GfxPorteurCompany"` 名字符号，例 `XJU9_ZTZ_99A_CHI.unit.wsd` L115/L126/L1189）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L5761、L5776–5778、L5798、L5865；`re_xrefs.pkl` + `data/orig/WarGame3.exe.orig`（PE 解析 + capstone：`0x1991750` 类名、`0x9704d0–0x970929` 属性注册、字符串地址）。
- `archive/shelved/docs/archive/handover/HANDOVER.md` L2508、L2539（换模型实验已排除它在模型链上）；`archive/shelved/bigmek_data/schema/class_schema_all.json`（14/5）；`component_audit.json` 同。
- ResidentMario, *Wargame: Red Dragon Internal Mechanics Manual*（2016），<https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex>：GfxDescriptorPorteur「links to a module containing information of interest to the physics engine, which shouldn't be messed with」——本档经 TPosition 深档 §6.6 转引，本会话未重新抓取。
- `web_search` 2026-12-21：`GfxDescriptorPorteur` / `CreeSoundSlot` / `PlaqueSurLeSol` / `AlwaysTeleportASAP` / `AligneSurLeSol` / `GfxPorteur Wargame modding` —— 无相关有效命中（只出现无关的同名英文词/游戏通用维基）。
- 本会话限制：未启动游戏、未改 NDF、未写其它文件；`tests` 均为实验规格、`status=not_run`。
