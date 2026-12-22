# TVisibilityModuleDescriptor — 可见性（隐蔽）模块描述符

> 深度档案 · 2026-12-21 · 作者 `deep-visibility` · 状态 **needs_test** · 一句话置信度 **确定**
> 数据：`data/ndf/everything.ndfbin`（375 类 / 126,019 对象）；对全库重新遍历计数，不沿用旧浅层数字。机器可读版见 [TVisibilityModuleDescriptor.json](../../../data/modules/deep/TVisibilityModuleDescriptor.json)。
> **未实测**：所有 `tests` 都是 `not_run`（子 Agent 不启动游戏）；本页语义来自 Toolkit / 社区资料 + 静态数据，不足以替代游戏内验证。

## 1. 一句话

`TVisibilityModuleDescriptor` 是单位 `Modules['Visibility']` 槽位的最终模块描述符：只存 `ControllerName` 和一个 `Float32 UnitStealthBonus`（**光学隐蔽倍率，1.0 = 无加成，正数越大越难被光学发现，0 当 1**；不是百分比、不是命中率、不是识别概率）。经 20 个共享 `TModuleSelector` + 2 条 FakeTarget 直挂，覆盖 **2,229** 个对象（全部 2,204 个可玩单位 + 23 个 FOB + 2 个假目标）。T-34-85M `#19914` 的链路是 `Modules[9] → #20867 → #34418 → UnitStealthBonus 1.0`，`#34418` 被 **1,631** 个单位共用。

## 2. 数据快照（全库重算）

| 项 | 数值 |
|---|---:|
| `TVisibilityModuleDescriptor` 实例 | **21** |
| 声明属性 | **3**：`ControllerName`、`UnitStealthBonus`、`_ShortDatabaseName` |
| 写 `UnitStealthBonus` 的实例 | **19 / 21**（19 个互异值：0.05–3.0） |
| 引用它的 `TModuleSelector`（ControllerName=`VisibilityController`） | **20**（全部含 `Default`，全部 `Selection=[#34410]`） |
| 直挂它的对象 | **2**（FakeTargetInGeoDB `#114260`、FakeTargetForShowRoom `#115169` → `#114266`） |
| 去重覆盖对象 | **2,229** = 2,204 `TUniteAuSolDescriptor`（100%）+ 23 个 FOB（`TUniteDescriptor`）+ 2 个 FakeTarget（`TUniteDescriptor`） |
| `TUniteDescriptor` 总数 / 有 Visibility 的 | 2,641 / **25** |
| 20 个 selector 共用的 filter | **#34410**（Condition `#47305` = OR(`#47302` ParamId 11=1, `#47303` ParamId 11=2)；无 Descriptor；被 3,741 个 selector 引用） |
| 缺 `UnitStealthBonus` 的实例 | **2**：`#47205`（24 个单位：23 FOB + **Unit_HEMTT_E3**）、`#114266`（2 个 FakeTarget） |

**21 个描述符的共享（按引用它的单位数降序）**

| 描述符 | UnitStealthBonus | selector | 单位数 | 单位示例 |
|---|---:|---:|---:|---|
| `#34418` | 1.0 | `#20867` | **1,631** | Unit_152mm_SpGH_Dana、Unit_2K12_Kub、Unit_2S19_MstaS …（T-34 也是它） |
| `#34541` | 2.0 | `#20995` | 250 | Unit_2eme_REP、Unit_75_Highlanders、Unit_90_Motorstrelki … EF111_Raven |
| `#34653` | 1.5 | `#21113` | 166 | Unit_AMX_10_RC、Unit_AMX_13_90、Unit_ASLAV25_ANZ …（153 车 + 12 机 + 1 舰 Lafayette） |
| `#34555` | 2.5 | `#21012` | 115 | Unit_ANZ_MILAN、Unit_ANZ_NZSAS、Unit_ATGM_Milan_F1 …（Monkija 是唯一非步兵） |
| `#47205` | 缺 | `#34310` | 24 | Building_FOB_ANZ … Building_FOB_YUG、**Unit_HEMTT_E3** |
| `#35959` | 3.0 | `#22480` | 10 | CAN_Scouts、Fernspaher、ITA_Para_Sniper、Kampfschwimmer、SASF_Sniper_SA、Spetsnaz_VMF、F117_Nighthawk 等 10 个 |
| `#43414` | 0.7 | `#30509` | 5 | Unit_Donghae、Unit_Fremantle、Unit_Paek_Ku_52、Unit_Tarantul_III、Unit_Type_62_Shangai |
| `#43504` | 0.6 | `#30603` | 4 | Unit_Muna、Unit_Najin、Unit_Nanuchka_III、Unit_Pohang |
| `#43391` | 0.8 | `#30486` | 4 | Unit_Chamsuri、Unit_LCU1610、Unit_Osa、Unit_Pegasus |
| `#43466` | 0.05 | `#30564` | 3 | Unit_Kongo、Unit_Sovremenny、Unit_Udaloy_II |
| `#43632` | 0.5 | `#30731` | 3 | Unit_Type_037_II、Unit_Type_053HT_Jianghu_III、Unit_Type_21_Frigate |
| `#44849` | 1.6 | `#31952` | 3 | Unit_RFA_Tigre_UHT、Unit_Tigre_HAD_FR、Unit_Tigre_HAP_FR |
| `#43602` | 0.9 | `#30701` | 2 | Unit_Shantou、Unit_Shmel |
| `#114266` | 缺 | 无（直挂） | 2 | FakeTargetInGeoDB、FakeTargetForShowRoom |
| `#43436` | 0.1 | `#30534` | 1 | Unit_Hatsuyuki |
| `#43641` | 0.3 | `#30740` | 1 | Unit_Type_051_Luda |
| `#43531` | 0.4 | `#30630` | 1 | Unit_Oliver_Hazard_Perry |
| `#43552` | 0.75 | `#30651` | 1 | Unit_PC_Chong_ju |
| `#43456` | 1.2 | `#30554` | 1 | Unit_Komar |
| `#46593` | 1.25 | `#33694` | 1 | Unit_Mig29S_Fulcrum |
| `#44774` | 1.75 | `#31877` | 1 | Unit_OH1_Ninja |

**按单位数的取值分布**：`0.05×3、0.1×1、0.3×1、0.4×1、0.5×3、0.6×4、0.7×5、0.75×1、0.8×4、0.9×2、1.0×1,631、1.2×1、1.25×1、1.5×166、1.6×3、1.75×1、2.0×250、2.5×115、3.0×10、缺值×26`（合计 2,229）。1.0 占 73.17%；>1 共 547 个；<1 共 25 个，**全部是 UnitMovingType=9 的舰船**；缺值 26 个。所有 21 个描述符都至少被 1 个单位使用（没有死对象）；没有任何单位同时挂两个描述符。

## 3. 声明属性（全部 3 个）

| 属性 | 类型 | 出现 | 含义与取值 |
|---|---|---:|---|
| `ControllerName` | TableString | 21/21 | 恒 `"VisibilityController"`（schema sample 10427 是字符串索引）。20 个 selector 的 `ControllerName` 也都写这个。**不要改成槽名 `Visibility`**。 |
| `UnitStealthBonus` | Float32 | 19/21 | 基础光学隐蔽倍率。**越高越难被光学发现**（Toolkit）；1.0 基准；0 当 1；<1 原版只给舰船；3.0 给 9 个狙击/蛙人/侦察兵 + F-117。无单位换算，按 Float32 原值写。T-34 = 1.0。 |
| `_ShortDatabaseName` | TableString | 1/21 | 仅 `#114266` 写 `"VisibilityModuleDescriptor"`（schema sample 29614 是字符串索引）。像内部/编辑器短名；其它 20 个（含 T-34）不写。普通单位克隆时不必补。 |

`UnitStealthBonus` 的几个锚点：普通装甲/步兵 1.0；侦察车/侦察机 1.5；步兵 2.0；侦察步兵/ATGM 组 2.5；狙击/蛙人/最高档 3.0；舰船 0.05–0.9（但 5 艘小艇在 1.0、Lafayette 1.5）；MiG-29S 是唯一 1.25。**不要把它当“百分比”**：2.0 是 2 倍，不是 +2%。

## 4. 作用、方向与档位

**Toolkit 原文**（`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md:57`，`units.md:37` 同句）：

> Stealth (`UnitStealthBonus`) — Higher positive values make optical detection harder. Zero uses one

**数据同样指向“越大越隐蔽”**：<1 的 25 个全部是舰船；1.5 组集中了侦察车与 EA-6B/Ka-52/Tornado ECR 等侦察/电子战机；2.0 组的 249 个是步兵；2.5 组是侦察步兵/ATGM 组；3.0 组是 9 个狙击/蛙人/侦察兵 + F-117，全部符合常识。rd_mod 的编辑器帮助也写“数值越高，通常越难被发现”，并把 `UnitStealthBonus` 记成“乘数，1.0=无加成”。

> ⚠ `docs/NDF_WEAPONS.md:132` 与 `archive/shelved/bigmek_data/schema/field_docs.json` 写“越小越难被发现”，与 Toolkit、本库数据分布和同项目 `04-move-sense.md:221/227` 均相反，应视为旧错误直译，不要照抄。`NDF_WEAPONS.md:298` 自己又提醒它是“引擎内部倍率，不是卡片上显示的隐蔽等级”。

**社区档位对照**（百度贴吧 V16.08.23 中文修改教程的搜索摘要，原页 403；不是引擎硬边界）：

| 区间 | 档位 | 数据里出现的值 |
|---|---|---|
| 0–0.5 | 不佳 | 0.05、0.1、0.3、0.4、0.5 |
| 0.6–1 | 差劲 | 0.6、0.7、0.75、0.8、0.9、1.0 |
| 1.1–1.5 | 适中 | 1.2、1.25、1.5 |
| 1.6–2.0 | 优秀 | 1.6、1.75、2.0 |
| 2.1–2.5 | 极佳 | 2.5 |
| 2.6–3.0 | 非凡 | 3.0 |

TK3600 的 cheat sheet 另记本地化标签：`poor stealth`、`med-low stealth 1.25`、`medium stealth 1.5`、`recon inf very good stealth 2.5`；结合 Ground Recon Guide 的观察（Tigre/Ninja 的 stealth 是 Good，Ka-52 是 Medium），1.5/1.6/1.75 的梯度也对得上。**schema_reference 的“0.1 极差 … 3 极好”只是量程概括，实际最小 0.05；0.5 的边界是否属于“不佳”也以原教程为准。**

**公式未实测**：只知道是“倍率”，不知道它是除以发现距离、改写每 tick 发现概率，还是与观察者的 OpticalStrength 做别的运算。Ground Recon Guide 把 optics / stealth / cover / noise 列为四要素；cover 由地形/烟幕的 `TGameplayTerrain.StealthBonus` 另算，noise（开火）会降低隐蔽。具体合成公式见 §8 未知项。

## 5. 引用关系与 T-34 链

```
Unit_T34_85M #19914  (TUniteAuSolDescriptor，25 个 Modules 项)
  Modules 第 10 项 / 0 基索引 9: "Visibility"
    → TModuleSelector #20867
        ControllerName = "VisibilityController"
        Selection      = [ TModuleSelectorFilter #34410 ]
                           Condition #47305 = OR(#47302 {ParamId 11=1}, #47303 {ParamId 11=2})
                           （#34410 无 Descriptor；被 3,741 个 selector 共用）
        Default        → TVisibilityModuleDescriptor #34418
                           ControllerName = "VisibilityController"
                           UnitStealthBonus = 1.0
```

- `TVisibilityModuleDescriptor` **没有任何 ObjectReference 字段**，出边为空。
- **入边**（全库 126,019 对象递归遍历）：21 个描述符共 22 条——20 条 `TModuleSelector.Default`（一 selector 对一个描述符）+ 2 条 `TUniteDescriptor.Modules['Visibility']` 直挂（`#114260`、`#115169` → `#114266`）。没有其它类/属性引用这些描述符。
- **selector → 单位**：20 个 VisibilityController selector 共覆盖 2,227 个单位（20 个 selector 都被 `TUniteAuSolDescriptor` 引用；`#34310` 还被 23 个 FOB `TUniteDescriptor` 引用）。2 个 FakeTarget 走直挂，不经 selector。
- **T-34 变体**：`#19913 Unit_T34B`、`#19914 Unit_T34_85M`、`#19915 Unit_T34_85M1`、`#19992 Unit_T_34_NK`、`#19993 Unit_T_34_URSS` 五个都是 `Modules[9].Visibility → #20867 → #34418`。
- **共享重灾区**：`#20867`、`#34418` 各 1,631 单位；`#34310`、`#47205` 各 24；`#34541` 250；`#34653` 166；`#34555` 115；`#35959` 10。**改任意一个前先克隆 selector + 描述符。**
- **FakeTarget 直挂先例**：`FakeTargetInGeoDB #114260` 与 `FakeTargetForShowRoom #115169` 的 5 个 Modules 里第 3 项（索引 2）是 `Visibility → #114266`（无 selector）。2,204 个可玩单位全部走 selector，无一直挂。
- **过滤条件**：20 个 selector 全都只写 `Selection=[#34410]`，该 filter 只有 Condition、无 Descriptor；所以不管 ParamId 11 是 1 还是 2，最终都是 `Default`。`#34410` 和 `#47302/#47303/#47305` 都是共享只读对象（`#34410` 被 3,741 个 selector 引用），别改。ParamId 11 的 1/2 语义见 `TModuleSelector` 深档，未钉死。

## 6. 怎么用 / 怎么改（拼装）

1. **从 T-34 克隆/改一个单位**：复制 `Unit_T34_85M #19914`；用 `/unit` 或 `core/unit_editor.py` 克隆 `TModuleSelector #20867` 和 `TVisibilityModuleDescriptor #34418`，在新描述符上改 `UnitStealthBonus`，新 selector 的 `Default` 指新描述符，最后把复制单位的 `Modules['Visibility']` 指新 selector。不要原地改 `#34418` 或 `#20867`（1,631 单位共用）。
2. **最小字段**：描述符 `ControllerName="VisibilityController"` + `UnitStealthBonus=<Float32>`；selector `ControllerName="VisibilityController"` + `Default→新描述符` + `Selection=[#34410]`（沿用共享 filter；无 Descriptor）。`_ShortDatabaseName` 只有 `#114266` 写，普通单位不写。
3. **选模板**：普通 1.0 → `#34418`；侦察车/机 1.5 → `#34653`；步兵 2.0 → `#34541`；侦察步兵/ATGM 2.5 → `#34555`；最高档 3.0 → `#35959`；舰船低值 → `#43466`（0.05）等。复制同档描述符后改数最快；没有单位换算。
4. **当前 `/unit` 工程**：`data/editor/project.json:762-770` 有 `tvisibilitymoduledescriptor_34418`（ControllerName=`VisibilityController`、UnitStealthBonus=1.0）；T-34 的扁平 link 在 `data/editor/project.json:4145-4155`（controller=`VisibilityController`、default→该描述符、selection=[`tmoduleselectorfilter_34410`]）。在当前工程的共享对象上直接改数会把引用它的单位一起改掉，先克隆。
5. **别拿它干的活**：改地形/烟幕隐蔽 → `TGameplayTerrain.StealthBonus`（31/31 有值，1.0–4.25）；改发现距离/光学强度 → `TScannerConfigurationDescriptor`；改“发现之后的识别概率”→ `TModernWarfareScannerModuleDescriptor.VisibilityRollRule` → `TModernWarfareVisibilityRollRule`。`TParamShaderModifier_Constante.Stealth` 是 shader 外观参数，不是本字段。

## 7. 坑

- **方向**：见 §4。`NDF_WEAPONS.md:132` / bigmek `field_docs.json` 的“越小越难被发现”是错的；Toolkit + 数据支持“越大越难”。`NDF_WEAPONS.md:298` 也承认它是内部倍率，不是卡片等级。
- **共享**：`#20867` + `#34418` 各 1,631 单位；只克隆描述符、不改 selector，等于没改（或改错所有人）。20 个 selector 共用 `#34410`（3,741 个 selector 引用）；不要改 filter/condition。
- **0 不是隐形**（Toolkit: Zero uses one）；缺字段的 2 个描述符（`#47205` 24 单位、`#114266` 2 单位）也不能当 0/隐身，默认值未测。
- **`#47205` 的 24 个单位不是全建筑**：23 个 FOB + **Unit_HEMTT_E3 #113400**（2,204 个可玩单位中唯一没有 `UnitStealthBonus` 的）。`#114266` 的 2 个是 FakeTarget `TUniteDescriptor`。
- **2,229 ≠ 可玩单位数**：2,229 = 2,204 个 `TUniteAuSolDescriptor` + 23 个 FOB（`TUniteDescriptor`，非可玩）+ 2 个 FakeTarget。`TUniteDescriptor` 2,641 中只有 25 个有 Visibility 槽。
- **低值不是清一色**：<1 的 25 个全是舰船，但 5 艘小艇在 1.0（Unit_Combat_Boat、Unit_Howitzer、Unit_LCM_8、Unit_Type_068_Yuqing、Unit_Zippo），Unit_Lafayette 在 1.5；MiG-29S 唯一 1.25、Komar 1.2、Monkija 2.5 里唯一非步兵。别拿类别当规则。
- **社区档位表**（0–0.5 不佳 … 2.6–3.0 非凡）是教程归纳，不是引擎硬限制；边界 0.5/1.0 的 UI 显示未实测。
- **直挂**：可玩单位全部走 selector；直挂只在 2 个 FakeTarget 出现。给可玩单位直挂是否有效未测（TV6）。
- **只读 EXE** 只证明类/属性/`VisibilityControllerName`/RTTI/`Private_CB_On_Can_Stealth` 符号存在，不证明函数内公式；`REVEALED/SPOTTED/INVISIBLE` 串在 `TVisibilityModule` 附近。

## 8. 相关系统（都不是本类字段）

- **地形/烟幕的 cover**：`TGameplayTerrain.StealthBonus`，31/31 有值：基准 1.0；`ChampFriche` 1.25、`BocageMoyen` 1.75、`ForetDense/RocherForet/BocageLourd` 2.75、`Batiment..Batiment5` 3.75、`LightSmoke` 3.75、`MediumSmoke` 4.0、`HeavySmoke` 4.25（`ForetLegere` 1.0）。同对象还有 `DissimulationModifierGroundGround` / `GroundAir`（林 10/12、建筑 7.5/10.5、烟 20–30）。Ground Recon Guide 的 cover 项与之相关；它们和 `UnitStealthBonus` 是乘/加/取大，未实测（TV4）。
- **识别规则**：`TModernWarfareScannerModuleDescriptor.VisibilityRollRule → TModernWarfareVisibilityRollRule → TModernWarfareVisibilityRollRuleDescriptor #59026 / TModernWarfareDistanceMultiplierRollRuleDescriptor #59027`。这是“发现之后”的识别概率链，数据上与本类无任何引用关系；别把 0.133/0.2667/8 秒等数字当成 `UnitStealthBonus`。stealth 是否间接影响识别待 TV5。
- **同名的其它东西**：`TParamShaderModifier_Constante.Stealth`（外观 shader，1 个实例）、`MultiRenderTypeMaterialPack_*Stealth` 材质名；`TUniteAuSolDescriptor.HitRollSizeModifier`（命中/体型相关）。都不是 `UnitStealthBonus` 的别名字段。
- **EXE 侧**：`TVisibilityModuleDescriptor` + `UnitStealthBonus` 注册串相邻 @0x15b8ed4；`VisibilityControllerName` @0x15a5614；`VisibilityModuleName` @0x15ac62c；RTTI `. ?AVTVisibilityModuleDescriptor@IA@Eugen@@` / `. ?AVTVisibilityModule@IA@Eugen@@`；`Private_CB_On_Can_Stealth` @0x1acebc4；`ReinitVisionForCampJoueur`、`GetVisibilityLevel`、`TVisibilityModule`、`REVEALED`、`SPOTTED`、`INVISIBLE` 相邻；`BonusDissimulationDesUnitesIntervientPourLeurEtatDeStealth` @0x15b5feb 与 `VisionParams_Default_Check3DMLos` / `CheckObstacles` 相邻。EXE = `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B；SHA-256 `fe70e785b8961a4f579f4911…`；只读扫描、未运行）。

## 9. 关键证据（详细展开见 JSON 的 `evidence`）

- `schema_reference.json:9784-9829`：objects=21；ControllerName 21/21、UnitStealthBonus 19/21、_ShortDatabaseName 1/21；samples 10427/29614 是 TableString 索引（→ "VisibilityController" / "VisibilityModuleDescriptor"）。
- 全库重算：`TUniteAuSolDescriptor` 2,204、`TUniteDescriptor` 2,641、`TModuleSelector` 10,918；Visibility selector 恰 20 个（全 `VisibilityController`、全 `Selection=[#34410]`、全有 Default）。
- 入边：22 条 = 20 selector.Default + 2 FakeTarget 直挂；覆盖 2,229 = 2,204 + 25（23 FOB + 2 FakeTarget）；无重复挂载、无死实例。
- 取值：19 个互异值；1.0 有 1,631 单位（73.17%）；按值分组单位名单见 JSON `value_distribution`；<1 的 25 个全是 UnitMovingType 9。
- T-34 五变体 `Modules[9] → #20867 → #34418 → 1.0`；`#20867/#34418` 各 1,631 单位。
- 20 个 selector 的 filter 均为 `#34410`（被 3,741 个 selector 引用），Condition `#47305=OR(#47302 P11=1, #47303 P11=2)`，无 Descriptor。
- 当前 `/unit` 工程只含 T-34 的 `tvisibilitymoduledescriptor_34418`；扁平 link 的 selection 引用 `tmoduleselectorfilter_34410`。

## 10. 测试规格（全部 not_run，待 lead 统一测试通道）

| id | 状态 | 目的 / 做法 |
|---|---|---|
| `TV1-stealth-direction-and-magnitude` | not_run | 复制 T-34 两/三份：对照 1.0、克隆 selector+#34418 设 3.0、可加 0.5；静止、不射击、开阔地，对同一敌方高光学侦察单位测首次被发现的时间/距离。预期 3.0 的发现距离约为 1/3、0.5 更早暴露；若只变慢/概率变低，如实记录。 |
| `TV2-zero-and-missing-default` | not_run | T-34 克隆：0.0、删掉该属性（模拟 #47205/#114266）、直指 #47205、原样 1.0，同开阔地对比。验证“0 当 1”与缺字段默认是否也≈1.0。 |
| `TV3-values-above-vanilla-and-negative` | not_run | 4.0 / 10.0 / −1.0：看是否按 1/4、是否被 3.0 钳制、是否接受、负值怎么算（原版仅 0.05–3.0；rd_mod FPV 写过 4.0，未测）。 |
| `TV4-terrain-cover-multiplication` | not_run | 1.0 与 3.0 的 T-34 放 DefaultTerrain(1.0)、ForetDense(2.75)、Batiment(3.75)、Light/Medium/HeavySmoke(3.75/4.0/4.25)，比较是否 `UnitStealthBonus × TGameplayTerrain.StealthBonus`（如 1.0 森林≈3.0 平原；3.0 森林≈8.25×1.0 平原）。 |
| `TV5-identification-and-other-channels` | not_run | 看 SPOTTED→REVEALED 的识别耗时/概率是否随 stealth 变（不改 VisibilityRollRule）；用对空/对海 SpecializedDetections 单位看 stealth 是否也作用于非地面光学通道。 |
| `TV6-direct-attach-and-filter-context` | not_run | 在 T-34 复制品把 Modules[9].Visibility 直挂 #34418（或 3.0 描述符副本，照 FakeTarget 先例）；再克隆 #20867 设 Selection=[] 或换 [#34407]，进军械库/实战看 P11 上下文与 Selection 是否影响加载。 |

## 11. 未知 / 开放问题

1. **公式**：`UnitStealthBonus` 是发现距离的除数、概率乘数，还是与 `OpticalStrength` 的其它合成？Toolkit 只说“越高光学发现越难”，rd_mod 只说“乘数，1.0 无加成”；无公式。
2. **与地形/烟幕 cover 的合成**：`TGameplayTerrain.StealthBonus`（1.0–4.25）与 `DissimulationModifierGroundGround/GroundAir` 如何和本字段合并，是否乘法；TV4 未跑。
3. **缺字段默认值**：`#47205`（24 单位）与 `#114266`（2 单位）不写 `UnitStealthBonus`；缺省是 0（→Toolkit 的 1.0）还是别的？类声明只有类型、没有默认值可读；TV2 未跑。
4. **0 与负值**：0 是否严格等价 1.0（Toolkit 说“Zero uses one”）；负值行为未知。
5. **>3.0**：原版最大 3.0；4.0、10.0 是否生效/是否钳制（rd_mod 用 4.0、编辑器帮助最大 10）；TV3 未跑。
6. **通道范围**：是否只作用于光学发现（地面/低空/对空/对海/反雷达）还是所有探测通道？Toolkit 说 optical detection；数据里 TScannerConfiguration 有多条通道；TV5 未跑。
7. **识别**：是否影响发现之后的识别耗时/概率（独立的 TModernWarfareVisibilityRollRule 链）？数据无引用关系，未实测；TV5。
8. **直挂**：可玩单位能否不经 selector 直挂描述符（只有 2 个 FakeTarget 先例）；TV6。
9. **档位边界**：社区 0–0.5/0.6–1/… 表是教程归纳；0.5/1.0 的 UI 显示、与 schema“0.1 极差…3 极好”的边界未实测。
10. **异常值的意图**：MiG-29S 唯一 1.25、Komar 1.2、Monkija 是 2.5 中唯一非步兵、5 艘舰 1.0、Lafayette 1.5、HEMTT_E3 缺值——静态数据看不出理由。
11. `_ShortDatabaseName` 仅 `#114266` 写，是否只供编辑器/内部用未知。
12. EXE 只有字符串/RTTI/回调名，没有函数级公式；不能把名字当实测证据。

## 12. 来源（查过什么）

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json:9784-9829`；`docs/modules/04-move-sense.md:219-233`、`:21`；`docs/modules/00-overview.md:34`；`docs/UNIT_AUTHORING_GUIDE.md:201-250`、`:349`；`docs/UNIT_SCHEMA.md:371`；`docs/NDF_DATA_GRAMMAR.md` §4.2；`docs/NDF_WEAPONS.md:39/132/298`（132 的方向错误）；`docs/modules/deep/TModuleSelector.md:125/62/75/172/210`；`data/editor/project.json:762-770/4145-4155`。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md:46-57`、`units.md:37`（Stealth 的两句原文）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:87/201/306`、`modern data/SENSOR_MODEL.md:13/43/73`、`development/tools/editor/model.py:98`、`development/tools/runtime/fpv/build_data.py:221`；`archive/shelved/bigmek_data/schema/field_docs.json`（反向错误）。
- [Ground Recon Guide（2021-06-20）](https://intrepidtoad.com/pijove/articles/Ground-Recon.html)：optics/stealth/cover/noise 四要素；Ka-52/Tigre/Ninja 的 stealth 例外。
- [百度贴吧《战争游戏红龙-V16.08.23中文版+修改教程》](http://c.tieba.baidu.com/p/5304514963?pid=119749880992&see_lz=1#119749880992#1)：隐匿性能的 UnitStealthBonus 档位（403，仅搜索摘要）。
- [TK3600 cheat sheet](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)：poor / med-low 1.25 / medium 1.5 / recon inf very good 2.5 的本地化标签。
- [ResidentMario Wargame Values Manual](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Values_Manual.pdf) 的 Stealth 节（Poor/Medium/Good/Very Good/Exceptional；与 optics、terrain 交互）；[Quarter To Three 讨论 #311](https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/311)（光学/识别机制分开）。
- [3DM WARNO 修改帖](https://bbs.3dmgame.com/thread-6559930-5-1.html)（仅搜索摘要：树林隐蔽 2.75 倍；WARNO 旁证，非 WGRD 实测）。
- 本机只读 EXE 扫描：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B；SHA-256 `fe70e785b8961a4f579f4911…`；2026-12-21）；RTTI 名亦见 `archive/shelved/reverse_engineering/re_rtti.txt:7919`（TVisibilityModule）、`:7937`（Private_CB_On_Can_Stealth）、`:7976`（TVisibilityModuleDescriptor）。
- 查过未得：web_search `UnitStealthBonus` / `VisibilityController` / `TVisibilityModuleDescriptor` / `StealthBonus` terrain / 红龙 隐蔽 公式 / 隐匿性能 等；无官方公式、无函数级反编译；本地 archive grep 只有用法、编辑器帮助和互相矛盾的直译。
