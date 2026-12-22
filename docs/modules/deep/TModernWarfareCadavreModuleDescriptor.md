# TModernWarfareCadavreModuleDescriptor · 现代战争残骸模块描述符（残骸表）

> **状态** `needs_test` · **置信度** 确定（结构/计数/字段值）· **作者** deep-cadavre · **更新** 2026-12-21  
> **数据** `data/ndf/everything.ndfbin`（Build 131544；126,019 对象 / 375 类）。本轮用 `core/ndf.py` 全库重算，所有数字可复跑。  
> **配套机器可读档案**：`data/modules/deep/TModernWarfareCadavreModuleDescriptor.json`（DEEP_PLAN §2 全键；key_fields 覆盖全部 14 个声明属性）。  
> **一句话**：它是死亡后残骸/尸体实体的“规则模板”——寿命、淡出、到期爆炸、域类型位、残骸继承哪些模块、坠毁/燃烧 FX、FOB 着色器。5 个实例，覆盖全部 2,227 个地面/建筑单位（2,204 个 `TUniteAuSolDescriptor` + 23 个 FOB），没有实例闲置。

---

## 1. 它做什么（what_it_does）

- **单位死了以后是另一个实体。** rd_mod 的只读逆向记录（`ENGINEER.md`、`native.h`）写：战斗单位被毁 → 生成**独立 UID** 的残骸实体（VT `1995AC0`）；它带一个运行时 VT `19B5330` 的 **Cadavre 模块**，模块 `+0x10` 是阶段（1/4 坠落中，2/3/5 已落地），`+0x18` 是 deadline；描述符 VT `19B52E0`；描述符 `+0x19..+0x1C` 四个**类型字节**至少一个非零才被 `wreck()` 认作残骸（车/步兵/直升机/飞机）。本仓**没有实机验证**这些运行时结论；它们来自 rd_mod 的逆向日志与 `native.h` 摘录。
- **槽位与覆盖。** `unit.Modules['Cadavre']` 在 **2,204/2,204 个 `TUniteAuSolDescriptor`** 和 **23/2,641 个 `TUniteDescriptor`**（恰好全部 `Building_FOB_*`）上出现，共 **2,227**。其余 2,618 个 `TUniteDescriptor`（`Company_*`、`Descriptor_Fire_Incendie`、导弹等）没有此槽。全库只有一个 Cadavre 类、5 个实例、无一闲置。
- **条件链（全 5 个同形）。** `Modules['Cadavre']` → `TModuleSelector`（`ControllerName='CadavreController'`，**没有 Default**，`Selection` 只有 1 个 filter）→ `TModuleSelectorFilter.Condition` 恒为 `#47302`（`ParamEquals_Integer`, `ParamId=11`, `ParamValue=1`）+ `.Descriptor` → 5 个描述符之一。于是“Cadavre 模块是否存在”取决于 `ParamId=11==1` 是否命中。selector、filter、描述符三级全部是**整域共享**的。
- **5 个域模板。** 车/舰 `#47335`（1,291；含 **32 艘舰**）、步兵 `#47439`（372）、直升机 `#55624`（262）、固定翼 `#56846`（279）、FOB `#58911`（23）。每个域的单位同用一条链；单位没有自己的 Cadavre 描述符副本。
- **它不引用模型。** 残骸的 wrecked LOD、烟/火动作在单位原有的 `TDepictionTemplate` 里（`DepictionAlternatives` 的 `wreckedhigh/mid/low` 与 `Actions` 的 `[Fx_Cadavre_*]`）；本类只给**规则**：`CadavreDuration`（存在多久）、`FadingDuration`（淡出多久）、`ExplodeAtEnd`（到期爆炸）、`KillAs*`（类型位）、`ModulesToSteal`（带走原单位哪些模块槽键）、`FxBinder*`（按名绑定 FX）、`BatimentShader`（FOB 专用）。
- **秒与寿命的强旁证：** rd_mod `WRECKAGE_CLEARANCE.md` 写“车辆残骸寿命 3000 秒，`ModulesToSteal` 含移动模块；步兵死亡配置另含 `GroupeCombat`，寿命 10 秒”，并说“车辆残骸配置 47335 及步兵配置 47439 保留移动模块是数据证据”。同引擎系列的 SD2 讨论也写 `CadavreDuration = …*3600`、`CadavreDuration_Infanterie is … * Seconde`。秒单位仍**未在本作实机计时**。

---

## 2. 14 个声明属性（全表）

| # | 属性 | 类型 | 填 | 含义 / 典型值 / 改法 |
|---:|---|---|---:|---|
| 1 | `ControllerName` | TableString | 5/5 | 全为 `'CadavreController'`（与 5 个 selector 同名）；`Modules` 槽名是 `Cadavre`。改克隆链时两边保持同名。 |
| 2 | `CadavreDuration` | Float32 | 5/5 | 残骸存在时长（按 rd_mod/社区为**秒**，未实机）。车/舰 `#47335`=**3000.0**、直 `#55624`=3000.0、固 `#56846`=3000.0、步 `#47439`=**10.0**、FOB `#58911`=**6.0**。3000 s=50 min，整车残骸几乎整场不消失。实验可克隆后改 20（CD1）。 |
| 3 | `FadingDuration` | Float32 | 5/5 | 淡出时长。4 个战斗模板=**1.0**；FOB=**6.0**。是寿命到点后的另一段，还是占用寿命末 N 秒——未测。 |
| 4 | `ExplodeAtEnd` | Bool | 4/5 | 字面“到期时爆炸”。车/步/直/固=True；FOB 未写。可能配套 `TUniteAuSolDescriptor.DeathExplosionAmmo`（T-34 → `#20901 TAmmunition`）；触发时刻/是否造成伤害未知。 |
| 5 | `ModulesToSteal` | List&lt;TableString&gt; | 4/5 | 要带到残骸上的原单位**模块槽键**（不是引用）。车/直/固=`['WeaponManager','MouvementHandler','Transporter']`；步=`['GroupeCombat','MouvementHandler','Transporter']`；FOB 未写。**缺键是原版常态**（见 §5）。 |
| 6 | `FxBinderStartCrashing` | TableString | 3/5 | 车/直/固=`'Fx_Cadavre_Crashing'`；步/FOB 未写。该串全库只在 3 个描述符出现，0 个 `TDepictionTemplate.Actions` 有同名键。能否解析/何时触发未知。 |
| 7 | `FxBinderOnCrash` | TableString | 3/5 | 车/直/固=`'Fx_Cadavre_OnCrash'`；1,832/1,832 个车/直/固单位模板的 `Actions` 都有 `[Fx_Cadavre_OnCrash]`（T-34 → `#59003`）。 |
| 8 | `FxBinderBurning` | TableString | 3/5 | 车/直/固=`'Fx_Cadavre_Fire'`；1,832/1,832 单位模板都有 `[Fx_Cadavre_Fire]`（T-34 → `#59004`）。它是 Cadavre 的燃烧 FX，不是 `TInflammable`。 |
| 9 | `KillAsVehicule` | Bool | 1/5 | 仅 `#47335`=True（1,291 单位，含 32 舰）。域类型位。 |
| 10 | `KillAsInfanterie` | Bool | 1/5 | 仅 `#47439`=True（372）。 |
| 11 | `KillAsHelico` | Bool | 1/5 | 仅 `#55624`=True（262）。 |
| 12 | `KillAsAirplane` | Bool | 1/5 | 仅 `#56846`=True（279）。 |
| 13 | `KillAsBatiment` | Bool | 1/5 | 仅 `#58911`=True（23 FOB）；不在 `wreck()` 检查的 4 个非建筑位内（工程兵明确排除建筑）。 |
| 14 | `BatimentShader` | ObjectReference → `TParamShaderModifierAnimatedDescriptor` | 1/5 | 仅 `#58911` → `#18570`（全库唯一入边）。`#18570`：Priority=1000、ColorStart=(0,0,0,1)、DureeIn=6.0、DureeStay1=10000.0、Lissage=True；未写 ColorEnd/DureeOut。该类共 12 实例 / 8 属性。 |

> 原版每个模板**恰好一个** `KillAs*` 为 True。5 个模板的字段集不同：FOB 无 `ExplodeAtEnd/ModulesToSteal/FxBinder*`；步兵无 FX；只有 FOB 有 `BatimentShader`。缺失字段的默认值（例如 `ExplodeAtEnd` 未写是否等于 False）NDF 里查不到。

---

## 3. 5 个实例全值

### 3.1 链与覆盖

| 域 | 描述符 | filter | selector | 单位数 | 单位构成（`UnitMovingType`） |
|---|---|---|---:|---:|---|
| 车/舰 | `#47335` | `#34429` | `#20878` | **1,291** | 5:516、3:293、8:258、7:143、2:49、**9(舰):32** |
| 步兵 | `#47439` | `#34549` | `#21003` | **372** | 1:372（Category 3） |
| 直升机 | `#55624` | `#43706` | `#30806` | **262** | 6:262 |
| 固定翼 | `#56846` | `#45205` | `#32308` | **279** | 6:279 |
| FOB 建筑 | `#58911` | `#47211` | `#34315` | **23** | 全为 `TUniteDescriptor`，`Building_FOB_*`；Category 8、Factory 3、无 `UnitMovingType` |

- 5 个 selector 的条件都是 `#47302`（`ParamId=11, ParamValue=1`）；5 个 filter 各只被 1 个 selector 引用；5 个描述符各只有 1 条入边（来自上述 filter）。
- 5 个 selector 只经 `Modules['Cadavre']` 被单位引用：1291+372+262+279+23 = **2,227**；五集**两两不交**，并集恰是全部带 Cadavre 槽的单位。
- 反推：**全库 10,918 个 `TModuleSelector` 只有 6 个没有 `Default`** —— 1 个 GhostManager `#20877` + 这里的 5 个 Cadavre selector；其余 10,912 个都有 Default。
- FOB 23 个名单：`Descriptor_Building_FOB_ANZ/CAN/CHINE/CZ/DK/FIN/FR/HOL/ISR/ITA/JAP/NK/NOR/OTAN/POL/RDA/RFA/ROK/SA/SWE/UK/Varsovie/YUG`。
- 例：车 `Unit_T34_85M #19914`（别名 KPz T-34/85M）、步兵 `Unit_2eme_REP #18648`、直 `Unit_A109_CM_ITOW_ITA #20295`、固 `Unit_A10_Thunderbolt_II #20557`、FOB `Building_FOB_ANZ #20835`。

### 3.2 每个模板的完整取值

| 属性 | `#47335` 车/舰 | `#47439` 步兵 | `#55624` 直升机 | `#56846` 固定翼 | `#58911` FOB |
|---|---|---|---|---|---|
| `ControllerName` | CadavreController | 同左 | 同左 | 同左 | 同左 |
| `CadavreDuration` | **3000.0** | **10.0** | 3000.0 | 3000.0 | **6.0** |
| `FadingDuration` | 1.0 | 1.0 | 1.0 | 1.0 | **6.0** |
| `ExplodeAtEnd` | True | True | True | True | — |
| `KillAs*`（唯一的 True） | `KillAsVehicule` | `KillAsInfanterie` | `KillAsHelico` | `KillAsAirplane` | `KillAsBatiment` |
| `ModulesToSteal` | `['WeaponManager','MouvementHandler','Transporter']` | `['GroupeCombat','MouvementHandler','Transporter']` | 同车 | 同车 | — |
| `FxBinderStartCrashing` | `'Fx_Cadavre_Crashing'` | — | 同左 | 同左 | — |
| `FxBinderOnCrash` | `'Fx_Cadavre_OnCrash'` | — | 同左 | 同左 | — |
| `FxBinderBurning` | `'Fx_Cadavre_Fire'` | — | 同左 | 同左 | — |
| `BatimentShader` | — | — | — | — | → `#18570` |

属性个数：`#47335`=9、`#47439`=6、`#55624`=9、`#56846`=9、`#58911`=5。NDF 属性顺序（class 声明顺序）：`ControllerName, ExplodeAtEnd, KillAsVehicule, CadavreDuration, FxBinderStartCrashing, FxBinderOnCrash, FxBinderBurning, FadingDuration, ModulesToSteal, KillAsInfanterie, KillAsHelico, KillAsAirplane, KillAsBatiment, BatimentShader`。

`#47335` 全部 9 个字段（T-34 的完整值）：

```text
ControllerName        = 'CadavreController'
ExplodeAtEnd          = True
KillAsVehicule        = True
CadavreDuration       = 3000.0
FxBinderStartCrashing = 'Fx_Cadavre_Crashing'
FxBinderOnCrash       = 'Fx_Cadavre_OnCrash'
FxBinderBurning       = 'Fx_Cadavre_Fire'
FadingDuration        = 1.0
ModulesToSteal        = ['WeaponManager', 'MouvementHandler', 'Transporter']
```

---

## 4. T-34 的链与两个“无 Default”selector

```text
Unit_T34_85M #19914  (TUniteAuSolDescriptor; _ShortDatabaseName='Descriptor_Unit_T34_85M';
                      AliasName='KPz T-34/85M'; UnitMovingType=5; 25 条 Modules)
  第 20 条 key='GhostManager' → TModuleSelector #20877   (ControllerName='GhostManagerController')
      (无 Default)
      Selection = [TModuleSelectorFilter #34428]
          Condition  → #47303  ParamEquals_Integer {ParamId=11, ParamValue=2}
          Descriptor → #47334  TGhostManagerDescriptor
  第 21 条 key='Cadavre'      → TModuleSelector #20878   (ControllerName='CadavreController')
      (无 Default)
      Selection = [TModuleSelectorFilter #34429]
          Condition  → #47302  ParamEquals_Integer {ParamId=11, ParamValue=1}
          Descriptor → #47335  TModernWarfareCadavreModuleDescriptor  ← 本类（9 个字段见 §3.2）
```

**特殊性**

1. `#20878` 与 `#20877` 都**没有 `Default`**，只有 `ControllerName` + `Selection`（各 1 项）。全库 10,918 个 selector 里只有 6 个如此：这 1 个 GhostManager + 5 个 Cadavre。`unit_editor.py check` 对 T-34 报的 `模块 CadavreController 没有默认模块（Unset）` 是**原版正常警告**（`UNIT_AUTHORING_GUIDE.md` L510-518），不要补 Default。
2. 两者条件**互斥**：GhostManager 走 `#47303`（11=2），Cadavre 走 `#47302`（11=1）。T-34 同时把它们放在 #20 / #21 两槽；`#20877` 被 **2,227** 个单位引用（全部），`#20878` 被 **1,291** 个（这些全都有 #20877）。
3. 这两个 selector 也是**共享件**：`#20877` 2,227 单位、`#20878` 1,291 单位；`#20878→#34429→#47335` 三级都不能原地改。
4. `ParamId=11` 的 1/2 到底代表什么场景，仍是未决问题（`data/modules/deep/TModuleSelector.json` / `TModuleSelectorFilter.json` 都未钉死）。数据只能说：**Cadavre 只在 11=1 条件**；不能说这一定是“战场”或“军械库”。
5. `#47302` 全库被 17 个 filter 用（16 个带 Descriptor = 5 Cadavre + 11 Position；另 1 个是无 Descriptor 的公共 `#34407`，被 4,927 个 selector 用）。共享 condition **不要改**。GhostManager 的 `#47303` 别和它弄反。

---

## 5. 调用关系、共享与“缺键”校正

- **出边**：只有 `BatimentShader → #18570`（`TParamShaderModifierAnimatedDescriptor`，8 个声明属性、12 个实例），且 `#18570` 全库也只有这一条入边。`#18570` 的 5 个字段：Priority=1000、ColorStart=(0,0,0,1)、DureeIn=6.0、DureeStay1=10000.0、Lissage=True（ColorEnd、DureeOut 未写）。`ModulesToSteal` 是字符串列表，`FxBinder*` 是字符串，均不产生 ObjectReference。
- **入边**：5 个 filter 的 `Descriptor`（5 条）→ 5 个描述符，一一对应。没有 `Default` 直挂，没有其它类引用。每个描述符、每个 filter 都只被引用 1 次；**selector 不是**（每域成百上千单位共用）。
- **共享面**（谁能被一改连坐）：`#47335`+`#34429`+`#20878` = 1,291 单位（含 32 舰）；`#47439`+`#34549`+`#21003` = 372；`#55624`+`#43706`+`#30806` = 262；`#56846`+`#45205`+`#32308` = 279；`#58911`+`#47211`+`#34315` = 23。**5 个模板都全在用，没有 unused / 模板备用件。**
- **“车”1,291 不是纯车辆**：履带 516 + 轮式轻 293 + 两栖履带 258 + 两栖轮 143 + 轮式重 49 + **舰 32**。32 艘舰（`UnitMovingType=9`，Chamsuri `#20261` … Zippo `#20294`）与地面车共用 `#47335`；rd_mod 工兵用 GUID 表排除舰船残骸。原版没有舰船专用模板/flag。
- **`ModulesToSteal` 的缺键校正**（与旧浅层 06-misc 说法不同，这点是数据硬事实）：

| 组（模板值） | 单位数 | WeaponManager | MouvementHandler | Transporter | GroupeCombat |
|---|---:|---:|---:|---:|---:|
| 车/舰 `#47335`：W,M,T | 1,291 | 1,161 | **1,291** | 215 | — |
| 步兵 `#47439`：G,M,T | 372 | (372 有) | **372** | **0** | 372 |
| 直升机 `#55624`：W,M,T | 262 | 196 | **262** | 72 | — |
| 固定翼 `#56846`：W,M,T | 279 | 279 | **279** | **0** | — |
| FOB `#58911`：无 | 23 | — | — | — | — |

  → 步兵 **372/372**、固定翼 **279/279** 都没有 `Transporter`，模板却都写着 `Transporter`；车 130 个没有 `WeaponManager`、直 66 个没有 `WeaponManager`，也一样共用模板。**“列表里的键必须真实存在”不可能是硬条件**；更合理解释是“有则带、无则跳过”。反过来也别为了对齐列表给单位补模块。
- **FX 键的匹配**：`FxBinderOnCrash='Fx_Cadavre_OnCrash'`、`FxBinderBurning='Fx_Cadavre_Fire'`。全库 1,833 个 `TDepictionTemplate` 的 `Actions` 都各有一个键 `[Fx_Cadavre_OnCrash]` / `[Fx_Cadavre_Fire]` / `[Fx_Cadavre_Sticker]`（也是 1,833 个）；其中 **1,832 个正被车/直/固 1,291+262+279 个单位使用**（各域 distinct 模板数恰等于单位数、互不重叠），1 个未用模板 `#114918`。**1,832/1,832** 个车/直/固单位模板同时有这三个键。  
  `Fx_Cadavre_Crashing` **只在 3 个描述符出现**（strings[15238]），0 个模板 Actions 有它。`Fx_Cadavre_Sticker` **只在 1,833 个模板出现**（strings[15227]），没有任何本类字段值指向它。T-34 的模板 `#53658`：`[Fx_Cadavre_OnCrash]→#59003`、`[Fx_Cadavre_Fire]→#59004`、`[Fx_Cadavre_Sticker]→#59005`。
- **`ExplodeAtEnd` 与弹药**：全库 2,202 单位有 `DeathExplosionAmmo`（T-34 → `#20901 TAmmunition`，Name=3733148、Arme=4）。`TUniteAuSolDescriptor` 中仅 `Star_266_Transport #19881`、`Trabant01 #20015` 没有 `DeathExplosionAmmo`，却仍走 ExplodeAtEnd=True 的 `#20878`；23 个 FOB 都没有 `DeathExplosionAmmo`（且未写 `ExplodeAtEnd`）。所以 `ExplodeAtEnd=True` 不保证一定有爆炸。

---

## 6. 怎么用 / 怎么改（how_to_use）

### 6.1 找到它

`单位 → Modules['Cadavre'] → TModuleSelector（ControllerName='CadavreController'，无 Default）→ Selection[0] → filter → Condition #47302 + Descriptor → 本类`。

当前 `data/editor/project.json`（T-34）把它展平成：

```text
{controller: 'CadavreController', default: null, selection: [{$ref: 'tmoduleselectorfilter_34429'}]}
```

并含 `tmodernwarfarecadavremoduledescriptor_47335`、`tmoduleselectorfilter_34429`、`tmoduleselectorcondition_paramequals_integer_47302`，**没有** `tmoduleselector_20878` 对象。所以只读 `link.default` 会看到空；要沿 `selection[0].Descriptor` 读 `#47335`（或克隆后的 filter）。**不要把 `default: null` 当坏数据去补 Default。**

### 6.2 选模板（按单位域，不要跨域）

| 新单位是 | 用 | 克隆模板例 |
|---|---|---|
| 地面车辆 / 舰 | `#47335` | `Unit_T34_85M #19914`（1,291 单位共用） |
| 步兵 | `#47439` | `Unit_2eme_REP #18648`（372） |
| 直升机 | `#55624` | `Unit_A109_CM_ITOW_ITA #20295`（262） |
| 固定翼 | `#56846` | `Unit_A10_Thunderbolt_II #20557`（279） |
| FOB | `#58911` | `Building_FOB_ANZ #20835`（23） |

最稳是整个“同域单位”一起复制，它的 selector/filter/descriptor 链会自己指向该域模板；不要从车辆单位只搬一个 `#47335` 给步兵/飞机。克隆整单位后**还得确认 Cadavre 链没有被共享回原版**（见 6.3 与坑）。

### 6.3 改一个数（例：T-34 寿命 3000→20，自底向上克隆）

1. **clone 描述符** `#47335` → 新对象；`CadavreDuration=20.0`，其余 8 个字段保留（`FadingDuration=1.0`、`ExplodeAtEnd=True`、`KillAsVehicule=True`、3 个 FX 串、`ModulesToSteal` 原样）。
2. **clone filter** `#34429` → 新 filter：`Descriptor` 指向新描述符；`Condition` 仍指向**共享** `#47302`（不要克隆/改 condition）。
3. **clone selector** `#20878` → 新 selector：`ControllerName='CadavreController'`；`Selection=[新 filter]`；**不写 Default**（原版没有）。
4. 单位复制品的 `Modules['Cadavre']` 引用改指新 selector；若使用扁平 project 模型，就是改该 link 的 `selection[0].$ref` 为新 filter。

只改 `#47335` 会连环影响 1,291 个单位；只克隆 `#47335` 不够——旧 filter `#34429` 还指向旧描述符；只克隆 selector 也仍共享旧 filter。**三级必须成套**：descriptor → filter → selector → unit。

### 6.4 改 FX

`FxBinderOnCrash` / `FxBinderBurning` 是本单位 `TDepictionTemplate.Actions` 的**键名**（键是 `List<TableString>`：`[Fx_Cadavre_OnCrash]`，不是裸串）。两条路： (a) 把字段值改成该单位模板 Actions 已有的键； (b) 克隆模板，在 Actions 加/改同名键再指过去。T-34 模板 `#53658` 现有的：`[Fx_Cadavre_OnCrash]→#59003`、`[Fx_Cadavre_Fire]→#59004`、`[Fx_Cadavre_Sticker]→#59005`。`Fx_Cadavre_Crashing` 当前没有模板有——要验证它，得先在克隆模板加 `[Fx_Cadavre_Crashing]→#59003`（CD6）。

### 6.5 改 `ModulesToSteal`

照抄原版 **槽键字符串**：`'WeaponManager'`、`'MouvementHandler'`（原版拼写）、`'Transporter'`、`'GroupeCombat'`。按本单位 `Modules` 实际槽位增删；键不存在是常态（§5 表）。想关掉“残骸继承某模块”就删条目（CD4），不要改成对象引用/类名/ControllerName。FOB 没有该字段，别硬加。

### 6.6 FOB 专用

`#58911` 有 `BatimentShader → #18570`（TParamShaderModifierAnimatedDescriptor）；要改颜色/时长就 clone `#18570` 再把 `#58911` 的引用改指克隆件。`#18570`：Priority=1000、ColorStart=(0,0,0,1)、DureeIn=6.0、DureeStay1=10000.0、Lissage=True；ColorEnd/DureeOut 未写。FOB 同时 `CadavreDuration=FadingDuration=6.0`。其他域没有 `BatimentShader`。

### 6.7 校验与工具现状

- `unit_editor.py check` 对 T-34 的 `CadavreController 没有默认模块（Unset）` 与 GhostManager 的 Unset 都是**原版正常**；不要补 Default。
- `core/unit_model.py` `clone_module` 只浅拷 JSON（引用仍共享）；`core/deep_clone.py` 的 `CLONE_CLASSES` **不含** `TModuleSelectorFilter` 和 `TModernWarfareCadavreModuleDescriptor` → 深克隆整个单位后，Cadavre selector 仍会指旧的共享 filter/描述符；必须手工克隆/重指。
- `core/assemble_model.py` 的 `add_unit_module` 固定写 `{controller, default:{ref}, selection:[]}` 并按 controller 替换；它**不能**表达“无 Default、只有 Selection”的原版形态，用它会破坏 Cadavre 条件链。要在 NDF 层按 `TModuleSelector{ControllerName, Selection, 无 Default}` 写。
- rd_mod 的 FPV 工具在 `development/tools/runtime/fpv/build_data.py` 有 `del modules['Cadavre']`（合成 FPV 单位不生成残骸；`FPV.md`：“移除旋翼与残骸控制器”）——这是删槽的先例，但属工具代码，不是受控实验。

---

## 7. 坑（pitfalls）

1. **改前必克隆，且三级成套**：`#47335↔#34429↔#20878` 被 1,291 单位共用（含 32 舰）；其它四域各 372/262/279/23。只改描述符/只克隆描述符/只换 selector 都会出现“以为改了其实没生效”或“连带整类”。
2. **5 个 selector 无 Default 是原版写法**（全库仅 6 个无 Default）。不要给它们补 Default 来消 Unset 警告；`check` 的原版警告正常。
3. **不要把 `#47302`（11=1，Cadavre）与 `#47303`（11=2，GhostManager）弄混**；T-34 第 20 条 GhostManager `#20877` 与第 21 条 Cadavre `#20878` 并列且都无 Default。
4. **编辑器扁平 link 的 `default: null` 不是坏数据**；只读 default 会把 Cadavre 当空。`add_unit_module` 的 `{default, selection:[]}` 扁平写法会丢掉条件分支，不适合这个槽。
5. **`clone_module` 浅拷 / `deep_clone` 白名单不含本类和 filter**：整单位深克隆仍共享旧链，须手工重指。
6. **别混模板**：FOB 无 `ExplodeAtEnd/ModulesToSteal/Fx`、有 `BatimentShader`；步兵无 FX；四域 `KillAs*` 不同；FOB 的 6/6 不代表别的域。车模板套 FOB、或 FOB 模板套车都缺字段。
7. **“车”`#20878` 包括 32 艘舰**（`UnitMovingType=9`）；1291 = 履带 516 + 轮轻 293 + 两栖履带 258 + 两栖轮 143 + 轮重 49 + 舰 32。没有舰专用 flag/模板；别按名字猜模板。
8. **`ModulesToSteal` 的键经常不存在**：步兵 372/372 无 `Transporter`、固定翼 279/279 无 `Transporter`、车 130/1291 无 `WeaponManager`、直 66/262 无 `WeaponManager`。不要把“缺键”当错误，也别为凑列表补模块；反之也不要假定列表里的每个键都一定会带过去。
9. **FX 名是晚绑定字符串**：必须等于本单位模板 Actions 的键（List<TableString>）。`Fx_Cadavre_Crashing` 0 模板有；`Fx_Cadavre_Sticker` 模板有而本类无字段指向。不要擅自“修正”。改模板要克隆 `TDepictionTemplate`。
10. **`ExplodeAtEnd=True` 未必有爆炸**：`#19881 Star_266_Transport`、`#20015 Trabant01` 没有 `DeathExplosionAmmo` 却仍用 `#20878`；FOB 全无 `DeathExplosionAmmo`。
11. **FOB 的 BatimentShader** 仅 `#58911→#18570`（唯一入边）；`#18570` 里 `DureeStay1=10000` 与 6 秒寿命并存，语义别猜；改它要 clone `#18570`。
12. **别给公司/弹药找 Cadavre**：只有 2,204 `TUniteAuSolDescriptor` + 23 FOB `TUniteDescriptor` 有，其余 2,618 `TUniteDescriptor` 没有是正常的。全库只有这 1 个类、5 个实例、全在用。
13. **秒不是 NDF 里声明的**：`CadavreDuration=3000` 等单位来自 rd_mod 笔记/社区旁证；不要当 tick/帧。开火前先跑 CD1/CD2。
14. **同域共享无“私有副本”**：5 个描述符与 5 个 filter 都各只有 1 条入边，但 selector 被整域共用；改动会即时影响所有引用同一对象的单位。运行期是否给 corpse 复制副本，静态数据看不出。

---

## 8. 数据证据（本轮全库重算）

- **实例与字段**：5 实例，class_id=141；`#47335` 9 属性、`#47439` 6、`#55624` 9、`#56846` 9、`#58911` 5；14 个声明属性填率：ControllerName 5/5、CadavreDuration 5/5、FadingDuration 5/5、ExplodeAtEnd 4/5、ModulesToSteal 4/5、三个 FxBinder 各 3/5、BatimentShader 1/5、五个 KillAs 各 1/5。与 `data/reports/schema_reference.json` 一致（其 samples 为字符串索引，如 `'10441'` 实为 `'CadavreController'`）。
- **反向引用**：5 描述符各 1 条入边 ← 5 filter 各 1 条 ← 5 selector 各 1 条（`Selection`）← `Modules['Cadavre']` 的 1291/372/262/279/23 条。**没有第二入边**。
- **selector 总体**：10,918 个 TModuleSelector；无 Default 仅 6 个（`#20877` + 5 个 Cadavre）；5 个 Cadavre selector 都只有 `ControllerName` 与 `Selection`（1 项），没有 InitStage/_ShortDatabaseName。
- **condition 总体**：`#47302` 被 17 个 filter 引用（16 带 Descriptor = 5 Cadavre + 11 Position；1 个无 Descriptor 的公共 `#34407` 被 4,927 selector 用）；`#47303` 是 GhostManager 的 11=2。
- **覆盖**：2,204/2,204 `TUniteAuSolDescriptor` + 23/2,641 `TUniteDescriptor`（全为 FOB）；无重叠；并集 2,227。
- **Units 构成**：车组 `UnitMovingType` 5:516、3:293、8:258、7:143、2:49、9:32；步兵组全 1；直/固组全 6；FOB 无该字段。
- **ModulesToSteal 槽存在率**：见 §5 表（重算值）。
- **FX 模板**：1,833 个 `TDepictionTemplate` 含 `[Fx_Cadavre_OnCrash]` / `[Fx_Cadavre_Fire]` / `[Fx_Cadavre_Sticker]`；其中 1,832 个被车/直/固单位使用（1291+262+279），1 个未用（`#114918`）。`Fx_Cadavre_Crashing` 出现 3 次（全在描述符），0 个模板。T-34 `#53658` 的 Actions 目标：`#59003/#59004/#59005`。
- **ExplodeAtEnd 配套**：2,202 单位有 `DeathExplosionAmmo`；`TUniteAuSolDescriptor` 中仅 `#19881`、`#20015` 没有；T-34 → `#20901 TAmmunition`。23 FOB 都没有 `DeathExplosionAmmo`。
- **BatimentShader**：`#58911→#18570`；`#18570` 只有这条入边；该类 12 实例 / 8 属性，另 11 个与 Cadavre 无关。`#18570` 值：Priority=1000、ColorStart=(0,0,0,1)、DureeIn=6.0、DureeStay1=10000.0、Lissage=True。
- **T-34**：`Unit_T34_85M #19914`；`_ShortDatabaseName='Descriptor_Unit_T34_85M'`、`AliasName='KPz T-34/85M'`、`UnitMovingType=5`；25 条 Modules，第 21 条（0 基 20）是 Cadavre → `#20878`；第 20 条是 GhostManager → `#20877`。

### 8.1 运行时/逆向证据（rd_mod，只读，非本仓实测）

- `ENGINEER.md` L27-28：战斗单位 VT `199440C` 被毁后生成独立残骸实体 VT **`1995AC0`**，带 Cadavre 模块 VT **`19B5330`**；Cadavre 模块 `+0x10` 为阶段，描述符 VT **`19B52E0`**，类型位 `+0x19..+0x1C` 为车/步兵/直升机/飞机。
- `logs/2026-12-10-engineer.md` L10：残骸是独立 UID 实体 `1995AC0`，Cadavre 阶段 2/3/5；坠落中阶段 1/4，排除建筑与 32 种舰船 GUID。L13：复用原生寿命到期入口 `A75D30(unit)` 的 Disappear 流程。
- `native.h` L12-22 的 `wreck()`：要求 vtable `1995AC0`、Cadavre 模块 `19B5330`、state∈{2,3,5}、描述符 vtable `19B52E0`、`spec+0x19..0x1C` 任一非零；再按 32 舰 GUID 排除。
- `inspect_live.py` L35：读 corpse 的 `state=+0x10`、`deadline=+0x18`、`flags`。
- `WRECKAGE_CLEARANCE.md` L25：车辆 3000 秒、`ModulesToSteal` 含移动模块、步兵另含 `GroupeCombat`、10 秒；L44-45：47335/47439 保留移动模块是数据证据。
- **注意**：这些是逆向/工具文档，不是本仓受控实验；`A75D30` 那条不能用来否定 `ExplodeAtEnd` 的到期爆炸（可能绕过该路径）。

### 8.2 社区资料搜索（只作旁证）

- WGRD Steam 帖 **“MODDING munition crater lifetime”**（app 251060）：搜索摘要 `"i modded the 'cadavre module' to make all destroyed vehicles and infantry stay forever, as well as making the destroyed buildings stay destroyed."` → 旁证：“cadavre module”的寿命可改、影响车/步/建筑残骸留存。**web_fetch 该页超时，只见搜索摘要。**
- Steel Division 2（同引擎系列，非本作）Steam 帖 **“Workshop Q&A → On the wrecks and bodies”**（app 919640）：搜索摘要 `CadavreDuration = 999999910*3600`、`CadavreConstantes.ndf`、`CadavreDuration_Infanterie is 999999910 * Seconde` → 旁证该族字段按**秒**。**非本作数据，勿直接引用其路径。**
- WGRD-Mod-Toolkit `parameters/units.md`、`visuals.md`、`effects.md`：以 `Cadavre` / `CadavreDuration` / `FadingDuration` / `ExplodeAtEnd` / `ModulesToSteal` / `FxBinderBurning` grep **无本类条目**；`units.md` L110 只有 `WreckUnload*`（载具被毁乘客伤害，属 `TTransporter` 不是本类）。
- 公开检索 `"TModernWarfareCadavreModuleDescriptor"`、`"CadavreDuration" "FadingDuration"`、`"ModulesToSteal"`、`"ExplodeAtEnd"` 没找到本类的公开文档；只有上面两帖与无关结果。

---

## 9. 实验规格（全部 not_run；待 lead 统一测试通道）

完整可执行描述在 JSON 的 `tests`，这里列判读要点：

| id | 状态 | 改动 / 判读 |
|---|---|---|
| `CD1-cadavre-duration-t34` | not_run | 克隆 T-34 链，`#47335.CadavreDuration` 3000→20；同图同时刻击毁对照/实验体，记击毁到消失的 tick。预期实验体 ~20 秒后消失（±淡出），原版在观察窗内不消失。旁证：`inspect_live` 的 `deadline(+0x18)` 是否变短。 |
| `CD2-fading-duration` | not_run | 固定 `CadavreDuration=15`，比较 `FadingDuration` 1 / 8 / 0 的淡出起点与完全消失时刻；区分“到点后另淡出 F 秒(total=15+F)”/“占寿命最后 F 秒(total=15)”/“仅视觉不影响消失”。 |
| `CD3-explode-at-end` | not_run | `CadavreDuration=12`，A=True、B=False；C=True 但 unit `DeathExplosionAmmo` 清空；D=无弹药单位 `#19881/#20015`。分别看击毁瞬间与 12 秒到期是否有爆炸/伤害；判 ExplodeAtEnd 是到期爆炸还是死亡表现开关、是否依赖 `DeathExplosionAmmo`。 |
| `CD4-modules-to-steal` | not_run | T-34 模板 `ModulesToSteal` 置空 [] / 只留 `MouvementHandler`；击毁后扫 corpse 模块、能否被推、是否阻挡、工程兵能否清。另克隆 `#47439` 去 `GroupeCombat`，看步兵尸体模型是否消失。基线：步兵全无 `Transporter` 却正常 → 缺键应被忽略。 |
| `CD5-kill-as-flags` | not_run | 克隆 `#47335`：全 5 个 False / 把 `KillAsInfanterie` 也 True / 加 `KillAsBatiment` / 只留 `KillAsVehicule`。看是否生成残骸、工程兵 `wreck()` 是否认、模型/击杀提示是否按类型变。 |
| `CD6-fx-binders` | not_run | 交换/改 `FxBinderOnCrash`、`FxBinderBurning` 为模板已有键；改不存在名看消失/报错；克隆 T-34 模板加 `[Fx_Cadavre_Crashing]→#59003` 看 `Fx_Cadavre_Crashing` 是否生效；并看 `Fx_Cadavre_Sticker` 在对照里是否本来就会触发。 |
| `CD7-no-default-selector-condition` | not_run | 克隆 #20878/#34429/#47335：A 原样；B 补 Default（保留 Selection）；C 条件改 `#47303`（11=2）；D 改 `#47305`（OR 1,2）；E `Default` + `Selection=[]`。进军械库/战斗，看残骸是否生成、Cadavre 是否加载 → 反推 11 的 1/2 与 Default/空 Selection 语义。 |
| `CD8-fob-building-cadavre` | not_run | FOB 链克隆：`CadavreDuration` 6→20；`FadingDuration` 6→20；`#18570` DureeIn 6→2 / ColorStart 改色 / 清 BatimentShader；补 `ExplodeAtEnd=True`。毁 FOB，记存活、颜色淡入、爆炸与残骸模块。 |

---

## 10. 未知项（open_questions）

1. **ParamId 11 的 1/2 语义**未定；数据只说 Cadavre 仅在 11=1 命中。“1=战场/2=军械库”不能写死；另一个上下文里是否完全无 Cadavre 模块也未测。
2. **秒制与计时起点**：`CadavreDuration`/`FadingDuration` 秒单位来自逆向备注与 SD2 旁证，本作未计时；从“被击毁”还是“落地”起算、是否含淡出、FadingDuration 与寿命怎么相加/相含均未知。
3. **`ExplodeAtEnd`**：到期爆炸 vs 死亡瞬间表现；是否读 `DeathExplosionAmmo`；无弹药的 `#19881/#20015` 与 FOB 的表现；与 `A75D30` Disappear 的关系。
4. **`KillAs*` 五位的各自效果**：多 True/全 False/跨域时会怎样；`KillAsBatiment` 的偏移与行为；运行时 `wreck()` 只查四个非建筑位，其余逻辑未知。
5. **`ModulesToSteal` 的精确语义**：是“死亡时按 key 从原单位模块表取模块挂到 corpse”，还是别的合并方式？缺键是否静默忽略（数据强暗示）、删 `MouvementHandler` 是否让残骸不再阻挡、`GroupeCombat` 是否直接决定步兵尸体模型、`WeaponManager` 在残骸上做什么、能加哪些其它模块。
6. **`FxBinderStartCrashing`**：`'Fx_Cadavre_Crashing'` 0 模板有同名 Actions 键；解析在哪、对车意味着什么、“StartCrashing”到底何时触发，未知。
7. **`Fx_Cadavre_Sticker`**：1,833 个模板都有该 Actions 键，但本类没有任何字段指向它；谁触发、与 FxBinder* 的先后关系未知。
8. **`BatimentShader`** 的渲染效果；`#18570` 未写的 ColorEnd/DureeOut 默认值；`DureeStay1=10000` 与 6 秒寿命的关系。
9. **缺失字段默认值**（FOB 的 ExplodeAtEnd/ModulesToSteal/Fx；是否等于 False/空表）；类默认是否存在于类定义。静态读只确认“未写”。
10. **第 6 个模板 / 新域**（如给导弹加 Cadavre）是否被引擎接受；舰船与地面车同模板是否有额外舰船逻辑（浮沉/消失）；引擎只认 ControllerName 还是也认标志位。
11. **运行期是否复制描述符**给 corpse（数据只显示共享引用）；改共享描述符对已存在残骸的影响未知。
12. **KillAs 命名歧义**：只做残骸分类还是也影响击杀统计/死亡方式，无公开文档。

---

## 11. 来源（sources）

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → `TModernWarfareCadavreModuleDescriptor`；`data/ndf/everything.ndfbin`（本轮用 `core/ndf.py` 只读重算）。
- `docs/modules/06-misc.md` §TModernWarfareCadavreModuleDescriptor（L95-116）、§先读条件选择器（L22-32）；`docs/modules/00-overview.md` L26-32、L62、L98。
- `docs/NDF_DATA_GRAMMAR.md` §4.2-4.4（L229-324）；`docs/UNIT_AUTHORING_GUIDE.md` §3.2（L201-236）、§3.7（L355-392）、§4.6（L499-518）；`docs/UNIT_SCHEMA.md` L430、L71-80、L285。
- `data/modules/deep/TModuleSelector.json`、`TModuleSelectorFilter.json`、`TDepictionTemplate.json`、`TApparenceModelModuleDescriptor.json`、`TActionDescriptorLaunchEffetOnSousMobile.json`、`TActionCall.json`、`TAmmunition.json`。
- `data/editor/project.json`；`core/unit_model.py` L95-106；`core/deep_clone.py` L19-32；`core/assemble_model.py` L231-305。
- `archive/research/rd_mod-src/development/docs/ENGINEER.md` L27-28、L33-37；`docs/WRECKAGE_CLEARANCE.md` L25、L44-46；`logs/2026-12-10-engineer.md` L10-13；`docs/DATA_MODEL.md` L91；`docs/FPV.md` L75。
- `archive/research/rd_mod-src/development/tools/runtime/engineer/native.h` L12-22；`inspect_live.py` L35；`.../fpv/build_data.py` L236。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md` L103-112、`effects.md` L27 起、`visuals.md`（grep 本类关键字无命中）。
- `archive/shelved/projects/editor/zh_labels.json`（旧标签：CadavreDuration='残骸持续时间'、FadingDuration='持续时间'、FxBinderStartCrashing='特效起步'）。
- 社区（仅搜索摘要；web_fetch 两次超时）：
  - https://steamcommunity.com/app/251060/discussions/0/596265478613156718 —— WGRD “MODDING munition crater lifetime”。
  - https://steamcommunity.com/app/919640/discussions/0/3338785229798860570/ —— SD2 “On the wrecks and bodies”（同引擎系列，仅秒制旁证）。
