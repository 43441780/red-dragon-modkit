# TSelectionModuleDescriptor · 选中模块（Selection 槽：可选中 / 可高亮开关）

> 状态 **needs_test** · 置信度 **推测**（字段、计数、引用、T-34 链确定；两个 bool 的实际行为待 SEL-01…）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，Build 131544，375 类 / 126,019 对象），2026-12-21 全库只读重算。
> 配套 JSON：[TSelectionModuleDescriptor.json](../../../data/modules/deep/TSelectionModuleDescriptor.json)（全部证据、来源、8 条实验规格、12 条 open questions）。
> 作者 deep-selection。

## 一句话

`Modules['Selection']` 的最终叶子描述符：全库只有 **1 个对象 `#34432`**，3 个字段为
`ControllerName="SelectionController"`、`IsSelectable=True`、`IsHighlightable=True`。
它没有数值、概率或子对象；唯一的共享 selector **`#20882`** 的 `Default` 指向它，
而 `#20882` 被 **4,454 个 `Selection` 模块槽**引用——**2,204 个 TUniteAuSolDescriptor + 2,227 家公司 + 23 个 FOB**。
所以它是一份**全局共享的选中资格开关**，不是每单位一份的可调参数。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 | `TSelectionModuleDescriptor` |
| 实例 | **1** 个：`#34432`（无 `ClassNameForDebug`、无 `_ShortDatabaseName`） |
| 声明属性 | **3** 个：`ControllerName`（TableString）、`IsSelectable`（Bool）、`IsHighlightable`（Bool）；ids 639–641；3/3 全写 |
| 直接入边 | **1** 条：`TModuleSelector #20882.Default`（全库没有别处引用 `#34432`） |
| 间接入边 | `#20882` 被 **4,454** 个 `Modules["Selection"]` 槽引用（4,454 个不同持有者） |
| 出边 | **0**（叶子描述符：只有字符串与布尔） |
| 唯一 selector | `#20882`：`ControllerName="SelectionController"`、`Selection=[#34407]`、`Default=#34432` |
| filter / condition | `#34407`（Condition→`#47302` ParamEquals_Integer: ParamId=11, ParamValue=1；**无 Descriptor**） |
| 共享 filter | `#34407` 被 **4,927** 个 selector 引用（TypeUnit/CompanyUnit 等），不要改 |
| T-34 链 | `Unit_T34_85M #19914` → `Modules[24]{Selection}` → `#20882` → `#34432`；公司 `Company_T34_85M #53657` → `Modules[7]{Selection}` → 同一 `#20882` |
| 旧浅层“2,250 TUniteDescriptor，含公司” | 复算一致，但要补明：**2,227 家公司 + 23 个 FOB = 2,250**（不是 2,250 家公司） |

## 2. 类与唯一实例

### 2.1 声明属性（全部 3 个）

| 属性 | 类型 | 实际值 | 说明 |
|---|---|---|---|
| **`ControllerName`** | TableString | `"SelectionController"` | 控制器分派名；`#20882` 的同名字段也是它。`schema_reference` 的 sample 显示 `10446`，那是 `strings[10446]` 的字符串表索引，解码就是 `SelectionController`。 |
| **`IsSelectable`** | Bool | `True` | 按名：是否可被选中（点选/框选）。全库没有 False、没有省略样本。 |
| **`IsHighlightable`** | Bool | `True` | 按名：是否可被高亮（悬停/选择反馈）。全库没有 False、没有省略样本。 |

`schema_reference.json`（第 10630 行起）：`objects=1`；3 个属性的 `used=total=1`、`fill=1.0`；两个 bool 的 `meaning_source` 是 `auto-partial`（不是人工确认释义）。

### 2.2 唯一实例 `#34432`

```text
TSelectionModuleDescriptor #34432
  ControllerName : TableString = "SelectionController"   (strings[10446])
  IsSelectable   : Bool        = True
  IsHighlightable: Bool        = True
```

- 恰好 3 个属性，无 `_ShortDatabaseName`、无 `InitStage`、无 `ClassNameForDebug`。
- 递归扫全部属性：**出边 0**。
- `#34432` 本身没有任何“数值/半径/颜色/概率”可调；它不是 Halo 的选中圈，不是 `TModuleSelector.Selection` 条件表。

### 2.3 完整三层链（以 T-34 单位为例）

```text
TUniteAuSolDescriptor #19914  Unit_T34_85M
  └─ Modules[24]{"Selection"}  (25 条里的第 25 条，0 基索引 24)
       → TModuleSelector #20882
            ControllerName = "SelectionController"
            Selection      = [ TModuleSelectorFilter #34407 ]
            Default        → TSelectionModuleDescriptor #34432
                                 ControllerName = "SelectionController"
                                 IsSelectable    = True
                                 IsHighlightable = True
            #34407.Condition → TModuleSelectorCondition_ParamEquals_Integer #47302
                                 { ParamId = 11, ParamValue = 1 }
            #34407 无 Descriptor
```

- `#20882` 恰好 3 个属性，无 `InitStage` / `_ShortDatabaseName`；全库 **10,918** 个 `TModuleSelector` 里 `ControllerName="SelectionController"` 的只有这一个（33 种 controller）。
- 全库 `ControllerName=="SelectionController"` 的对象只有 2 个：selector `#20882` 与 descriptor `#34432`。
- `#34407` 是共享 filter：**4,927** 个 selector 引用它；`#47302` 被 **17 个 filter.Condition + 2 个 OR 操作数 = 19** 条入边引用。ParamId 11 的 `1/2` 语义与 `Selection` 门控/回退语义见 [TModuleSelector.md](TModuleSelector.md) §3，仍未钉死。

## 3. 引用关系（全库 ObjectReference 递归重算）

### 3.1 入边

| 来源 | 路径 | 条数 |
|---|---|---:|
| `TModuleSelector #20882` | `Default → #34432` | **1**（`#34432` 唯一直接入边） |
| `TUniteAuSolDescriptor` | `Modules[…]{Selection} → #20882` | **2,204 / 2,204**（100%） |
| `TUniteDescriptor` | `Modules[…]{Selection} → #20882` | **2,250 / 2,641** |
| 合计 selector 入边 | 全部是 `Modules[…]{Selection}` | **4,454** |

- 4,454 条全部由不同的持有者各出 1 条；没有 TUniteDescriptorBarycentre、没有 TModuleSelectorFilter.Descriptor、没有直挂 `TSelectionModuleDescriptor` 的对象。
- `#20882` 只有 2 条出边：`Default→#34432`、`Selection[0]→#34407`。
- **回答“唯一实例是否被多处引用”**：直接引用只有 **1** 处（`#20882.Default`）；通过 selector 传递到 **4,454** 个 `Selection` 槽。所有单位/公司/FOB 共享同一份 `#34432`，所以改 `#34432` 是全局改动。

### 3.2 谁持有 4,454 个 Selection 槽

| 持有者 | 总数 | 有 Selection | 比例 | 槽索引（0 基）分布 |
|---|---:|---:|---:|---|
| `TUniteAuSolDescriptor` | 2,204 | **2,204** | 100% | 22×12、23×395、24×1,010、25×666、26×109、27×12 |
| `TUniteDescriptor` — `Company_*`（含 23 个 `Company_FOB_*`） | 2,227 | **2,227** | 100% | 6×23、7×1,266、8×938 |
| `TUniteDescriptor` — `Building_FOB_*` | 23 | **23** | 100% | 20×23 |
| `TUniteDescriptor` — 其它 | 391 | **0** | 0% | — |
| **合计** | 4,845（2,204 + 2,641） | **4,454** | — | — |

- 槽索引**不固定**：单位在 22–27，公司在 6–8，FOB 在 20；按 `Modules` 的 MapList key `"Selection"` 查，不要按索引。
- `TUniteDescriptor` 的 2,641 个 = 2,227 公司 + 23 FOB + 391 个非可玩对象。无 Selection 的 391 个 = `Missile_*` 360、`Smoke_*` 14、`Fire_*` 8、`FireWithHighSpreadProba` 1、`BatimentGhost` 1、`UniteGhost` 1、`WargameGroup` 1、`FakeTargetInGeoDB` 1、`VictoryPoint` 1、`FakeTargetForShowRoom` 1、`WargameFireForTestIA` 1、`WargameSmokeForTestIA` 1。这些没有 Selection 槽是**正常的**。
- 2,227 个 `Company_*` = **2,204 个普通 `Company_*` + 23 个 `Company_FOB_*`**：槽索引 6 的 23 个正是 `Company_FOB_*`，索引 20 的 23 个是 `Building_FOB_*`。按 `CompanyUnit → Default → TCompanyUnitModuleDescriptor.CompanyDescriptor` 逐级追踪，2,204 个 `TUniteAuSolDescriptor` 与 2,204 个普通 `Company_*` **一一对应**（无重复、无缺、集合相等）；每个 FOB 还有一条 `Company_FOB_*` 公司实体 + 一条 `Building_FOB_*` 建筑实体。4,454 = 2,204 单位 + 2,204 普通公司 + 23 FOB 公司 + 23 FOB 建筑。
- **公司 vs 单位共享**：独立的两套槽（单位 `Modules[24]`、公司 `Modules[7]`）都指同一个 `#20882`。T-34 的公司 `#53657` 只有一条入边（`#41577`），但其 Selection 仍共享全局 selector，并非公司私有。

### 3.3 T-34 家族全链

| 单位 | 公司 | 槽 |
|---|---|---|
| `#19913 Unit_T34B` | `#53652 Company_T34B` | 单位 `[24]`、公司 `[7]` → `#20882` → `#34432` |
| `#19914 Unit_T34_85M` | `#53657 Company_T34_85M` | 同上 |
| `#19915 Unit_T34_85M1` | `#53662 Company_T34_85M1` | 同上 |
| `#19992 Unit_T_34_NK` | `#54049 Company_T_34_NK` | 同上 |
| `#19993 Unit_T_34_URSS` | `#54054 Company_T_34_URSS` | 同上 |

T-34 的 25 条模块（`#19914`）中 `Selection` 是最后一条；公司 8 条中 `Selection` 是最后一条。20 个 selector 里 17 个共享（`#20882` 为 4,454 条入边之一）。T-34 的 `CompanyUnit` 链是 `#28610 → #41577 → #53657`。

## 4. EXE / RTTI 证据（只读扫描，未启动游戏）

- `data/orig/WarGame3.exe.orig`（30,103,040 B）字节搜索：
  - offset **22,740,012** `TSelectionModuleDescriptor`、**22,740,040** `IsSelectable`、**22,740,056** `IsHighlightable` 相邻；各出现 1 次。说明这三个名字是引擎的属性注册串，不是只存在于 NDF 的字符串。
  - offset **22,725,704** 的模块名串表含 **`SelectionModuleName`**（邻居：ScannerModuleName、ScannerConfigurationModuleName、SkillModuleName、SoldiersModuleName、StateEngineModuleName…）；模块确实是引擎模块命名表中的一员。
  - offset **28,053,300** RTTI：`.?AVTSelectionModuleDescriptor@IA@Eugen@@`；**28,053,352** `.?AVTSelectionModuleInstance@IA@Eugen@@`；**28,053,480/567** `.?AVTUnitLogicDataSelectionModule@Eugen@@` 与 `TCommonGameplayUnitModuleIATo3D<...>`。
  - `archive/shelved/reverse_engineering/re_rtti.txt:7594-7599` 同样有这 4 个 RTTI 名。
- 解读（**只是推断**）：`@IA@Eugen` 的 Descriptor + Instance 与 `TUnitLogicDataSelectionModule` + `TCommonGameplayUnitModuleIATo3D<>` 表明它是 **gameplay / IA 层、每单位实例化并桥接到 3D** 的模块，而不是单纯 UI 表。RTTI 只证明类存在，不证明两个 bool 的行为。
- `SelectionController` 不在 EXE 的 ASCII 串里；它是 NDF 字符串表里的值（`strings[10446]`），不是引擎类型名。引擎相关 RTTI 另有 `TSelectionHandlerInGame`、`TMouseSelectionHandlerInGame`、`TSelectionDisplayOrderWargame`、`TSelectionUpdater_Wargame`、`TSelectionnableObjectProxy` 等。

## 5. 社区 / 文档检索（查过什么）

| 来源 | 结果 |
|---|---|
| `archive/research/WGRD-Mod-Toolkit-src/.../parameters/*.md`（12 篇，含 units.md / decks.md / interface.md / weapons.md） | grep `Selection` / `selectable` / `highlight`：只有 deck selection、Specular-highlight 等无关词；**没有本模块/字段级说明** |
| `archive/research/rd_mod-src/development/docs/*.md` | 全篇 grep 只有 `DATA_MODEL.md:80` 一行（Selection → TSelectionModuleDescriptor → 4,454 → 可选中/高亮）；没有行为说明 |
| `archive/research/rd_mod-src/.../fpv/build_data.py:225-232` + `docs/FPV.md:5,13,75` | **经验旁证**：FPV 克隆 `Selection` selector 并 `Selection=[]`（注释：CreateSpawnedUnit 的 ParamId 11=1 spawned-object context）；FPV.md 记录独立 FPV 兵牌可选中、可右键移动。它是“空 Selection 可用”的旁证，不是对 `IsSelectable/IsHighlightable` 的对照实验 |
| `archive/shelved/bigmek_data/schema/` | `component_audit.json:24370-24438` 对两 bool 标 `documented=false`；`field_docs.json` 只有 `PickableObject`（“是否可被鼠标拾取”）的释义 |
| `docs/modules/*` 旧浅层 | `05-identity-logic.md:150-164` 的字段/计数复核一致；`05` 的 “2,250 TUniteDescriptor，含 2,227 公司” 本次补明 **还含 23 个 FOB** |
| web_search / TK3600 cheat sheet | `TSelectionModuleDescriptor`、`IsSelectable`、`IsHighlightable`、`SelectionController` 等查询无游戏字段级权威说明；抓取的 TK3600 cheat sheet 也无 Selection 条目（其余结果多为无关 API/其它引擎）。grep.app 429、wgrd-cons-tools fetch ECONNRESET。 |

**结论**：目前没有官方/社区/反编译的字段级释义；“可选中/可高亮”是**按字段名 + 全库分布**的强推断，不是已实测事实。

## 6. 怎么用 / 怎么改

### 6.1 看链

`Unit_T34_85M #19914` 的 `Modules` 25 条、公司 `#53657` 的 8 条里，按 key 找到 `Selection`，就会看到
`#20882 → #34432` 这条链。`/unit` 的工程 JSON（`data/editor/project.json`）把 selector 展平成 link：
T-34 最后一条是 `{controller:"SelectionController", default:{$ref:"tselectionmoduledescriptor_34432"}, selection:[{$ref:"tmoduleselectorfilter_34407"}]}`；
工程里没有 `TModuleSelector` 对象（`core/unit_model.py:265-319`）。过滤器在编辑器中只读保留（`docs/UNIT_EDITOR.md:144`）。

### 6.2 只改一个单位的选择开关（推荐）

1. 克隆 selector `#20882` → `S′`；克隆描述符 `#34432` → `D′`。**两者都克隆**（只 clone 单位不隔离：克隆单位仍指全局 `#20882`）。
2. `S′.ControllerName = D′.ControllerName = "SelectionController"`；`S′.Default = D′`；`S′.Selection` 保留 `[#34407]`（共享 filter，不要改）。
3. 在克隆单位的 `Modules` 里把 key=`Selection` 的项改指 `S′`。
4. 按实验目的改 `D′.IsSelectable` / `D′.IsHighlightable`（原版只有 True/True，False 无原版样本）。
5. 想要公司层也一起变：公司 `TUniteDescriptor #53657` 是独立实体；要克隆公司链 `#28610 → #41577 → #53657`，再把它 `Modules[7]` 换成另一组 `S′→D′`（见 [TCompanyUnitModuleDescriptor.md](TCompanyUnitModuleDescriptor.md)）。单位级 vs 公司级谁生效未测。

```text
D′ = clone(#34432);  D′.IsSelectable = False;  D′.IsHighlightable = True
S′ = clone(#20882);  S′.Default = D′;  S′.Selection = [#34407]
clone_unit.Modules["Selection"] = S′        # 公司仍指原 #20882 时，先只测单位级
```

### 6.3 加给新单位 / 替换

- 原版 **4,454/4,454** 个 `Selection` 槽都是 selector 引用，**0 个直挂** `TSelectionModuleDescriptor`；新单位照 T-34 包一层 `TModuleSelector`：`ControllerName="SelectionController"`、`Selection=[#34407]`、`Default→新描述符`。
- 要换选择行为就换描述符/布尔；不要试图把 selector 的 `Selection` 改成“升级条件”——它只认 6 个条件对象，词表封闭。

### 6.4 不要做

- **不要原地改** `#34432`（4,454 条槽共享）、`#20882`（4,454 条入边）、`#34407`（4,927 个 selector 共用）或 `#47302`（19 条入边）。任何改动都会跨单位、跨公司、跨 FOB。
- 不要把 `schema_reference` 里的 `10446` 当字符串抄；它只是 `strings[10446]` 的下标。
- 不要把 selector 展平后漏掉 selector 层：`/unit` 工程用扁平 link，但原版 NDF 是 selector 包装；落盘时按原版补回。
- 不要只看 `IsSelectable`：`TApparenceModelModuleDescriptor.PickableObject` 可能是 3D 鼠标拾取的另一半（见 §7）；两者关系未测。

## 7. 相邻系统与边界（不要混淆）

| 名字 | 是什么 | 与本类的关系 |
|---|---|---|
| `TModuleSelector.Selection`（字段） | `List<ObjectRef→TModuleSelectorFilter>`，条件列表；本 selector 是 `[#34407]` | 与 `Modules` 的 key `"Selection"` 同名但不同物；前者是条件，后者是模块槽 |
| `TModuleSelectorFilter` / `Condition` `/ Descriptor` | 条件包装；`#34407` 无 Descriptor，`#34410` 等另有共享 | 决定 selector 是否生效/回退；`#34407`/`#47302` 共享，不要改 |
| `THaloModuleDescriptor` → Depiction → `TCosmeticHaloDesc` | 用 `haloSelect` / `haloHighlight` 动画参数与 `TMetaCircleDrawer` 画出选择/高亮圆环（5 个模板覆盖 2,227 实体） | **视觉圆环不是本类**；`IsHighlightable` 是否联动 Halo 未知 |
| `TApparenceModelModuleDescriptor.PickableObject` | Bool，1,878/2,263 有值且全 True；社区释义“是否可被鼠标拾取”；T-34 直挂 ApparenceModel `#28611` 有 True；372 个步兵无 ApparenceModel 但仍有 Selection；23 个 FOB 两者都有；391 个无 Selection 的 TUniteDescriptor 也都没有 PickableObject=True | 可能是 3D 拾取的另一半，分工未测（SEL-06） |
| `TSelectionDisplayOrderWargame #115154` | 只有 `NATOIconOrder`，全局图标排序 | 全局 UI 显示顺序，不是每单位可选开关 |
| `TWorldInterface #115030.SelectionFeedbackManager` → `TCurrentSelectionFeedbackManager #115034` | `TacticalFeedbackResource` / `UnitsToken` / `SpawnLocationFeedback` | 全局选择反馈资源，不是本类 |
| `TSelectHappening`（16 个） | depiction 的 happening 选择器（Criteria / SubHappenings） | 动画/特效“选择”，与单位可选性无关 |
| 其他 `Select*` 类（`TSelectHappening`、`TSelectionUpdater_*` 等） | 选择系统/UI/动画的其它类 | 不要把类名含 Selection/Select 的都当本模块 |

## 8. 坑（TSelectionModuleDescriptor 版）

1. **共享即全局**：`#34432` 只有 1 个；直接入边 1，间接 4,454（2,204 单位 + 2,227 公司 + 23 FOB）。改原对象 = 全库改动。
2. **必须 clone 三个层次**：单位 link / selector / descriptor。只 clone 单位或只改 Default 都可能无效或全局串改。
3. **`#34407` 是别的 4,927 个 selector 的共享 filter**（TypeUnit 2,227、CompanyUnit 2,227、GroupeCombat 372、ScannerConfiguration 97、Experience 2、Selection 1、Label 1），`#47302` 也共享；不要顺手改条件。
4. **同名陷阱**：模块槽 key `Selection` ≠ selector 的 `Selection` 字段 ≠ `SelectionController` ≠ `TSelectionModuleDescriptor`；搜索时不要串。
5. **`TUniteDescriptor` 不是只有公司**：2,250 个持有者 = 2,227 公司 + 23 FOB；391 个无 Selection 的是导弹/烟/火/工具，不是漏挂。
6. **索引不固定**：单位 22–27、公司 6–8、FOB 20；按 key 不按 index。
7. **不要把 `IsHighlightable` 当 Halo**：选择/高亮圆环是 `THaloModuleDescriptor` 的 `Depiction`→`TCosmeticHaloDesc`/`TMetaCircleDrawer`；是否联动未测。
8. **原版没有 False/省略样本**；`IsSelectable=False`、`IsHighlightable=False`、缺字段的默认值/后果都只能实验。
9. **ParamId 11 未解**：`#34407` = 11==1、无 Descriptor；“命中落回 Default”还是“门控”数据分不出；FPV 注释说 11=1 是 spawned context 却又要清空 Selection，互相矛盾，别写死。
10. **不要漏公司层**：T-34 公司也有 Selection 槽（`Modules[7]`），它没有 ApparenceModel/PickableObject；只改单位层可能不改变公司层行为。
11. **`PickableObject` 是可能的下半截**：社区释义是可被鼠标拾取；不要以为改 `IsSelectable` 一个 bool 就一定“不可选”（SEL-06）。
12. **`schema_reference` 的 `10446` 是字符串表 index**，不是控制器名；两个 bool 的 meaning 只是 auto-partial 直译。
13. **当前 /unit 工程把 selector 展平**：project 的 link 里没有 `TModuleSelector` 对象；修改工程 link 的 default 只改该 link（不改 `#20882`），但落盘 NDF 要补 selector 层；`Selection` 条件在编辑器里只读。
14. **没有 `_ShortDatabaseName` / `ClassNameForDebug`**：不要凭空补；clone 是否被引擎完整接受未测。
15. **删除槽未必无感**：2,204/2,204 可玩单位都有它，原版无可玩负样本；删槽/空 Selection 需实验（SEL-04/05）。

## 9. 实验规格（全部 not_run，待 lead 统一测试通道；详细 what 见 JSON `tests`）

| id | 一句话做法 | 要看什么 |
|---|---|---|
| **SEL-01** `selectable-false-unit` | 克隆 T-34 单位，只把克隆 selector→描述符的 `IsSelectable=False`（其他不动，公司仍指原 #20882） | 点选/框选/快捷键/兵牌/悬停/右键命令/AI 是否变化；是否崩溃 |
| **SEL-02** `highlightable-false-unit` | 同上但只把 `IsHighlightable=False` | 悬停高亮是否消失；选中 Halo 圆环是否仍在；选择是否仍可 |
| **SEL-03** `company-vs-unit` | 只改克隆公司 `Modules[7]` 的 Selection（`IsSelectable=False` / `IsHighlightable=False` 两臂），单位级保留原样 | 公司兵牌/编队/标签与单位模型，分别由哪层控制；只改一方是否生效 |
| **SEL-04** `condition-gate` | 克隆 selector 把 `Selection` 设 `[]` / `[#34407]` / `[#34410]` / 自造 filter（改 ParamValue） | 空 Selection 是否无条件；P11=1 是否门控；未命中是否回退 Default；flag 与 gate 的优先级 |
| **SEL-05** `remove-slot` | 克隆单位/公司的 Modules 删掉 `Selection` 项（A 单位、B 公司、C 两者、D 原版） | 能否点选/右键/加载，是否崩溃或日志报缺失 |
| **SEL-06** `pickable-object` | 克隆直挂 ApparenceModel `#28611`，`PickableObject=False`（Selection 原样）对照 `IsSelectable=False`（PickableObject 原样） | 3D 点模型 vs 列表/快捷键选择；区分「拾取」与「选择资格」 |
| **SEL-07** `global-shared-confirm` | 隔离 NDF 副本上把共享 `#34432.IsSelectable=False`（再单独试 `IsHighlightable=False`） | 4,454 个持有者是否全受影响、是否崩溃；证明共享链 |
| **SEL-08** `controller-name-and-direct` | 单边改 `ControllerName` / 两边同步改 / 把 `Modules[24]` 直挂 descriptor（不经 selector） | 是否报 controller 不匹配；selector 包装是否必需；加载/选择行为 |

## 10. 未知项（open questions；下面归纳为 10 组，JSON 里是 12 条）

1. `IsSelectable` / `IsHighlightable` 的**真实效果**、缺省值，以及是否只影响玩家 UI 选择（还是也影响 AI 索敌、目标获取、单位列表等）——全未测。
2. `IsHighlightable=False` 与 THalo 的 `haloSelect`/`haloHighlight` 圆环是否联动；会不会选择圈也一起消失。
3. `#34407`（P11=1、无 Descriptor）是门控还是回退 Default；ParamId 11 的 1/2 是哪两个上下文；FPV 的 spawned-context 注释与清空 Selection 的矛盾未解。
4. 删 `Selection` 槽 / `Selection=[]` 的引擎反应（原版无空 Selection 样本；FPV 是经验旁证，不是受控实验）。
5. 单位级 vs 公司级 Selection 的职责分工：都指同一 `#20882`；改一层是否生效、AND/OR？
6. 与 `TApparenceModelModuleDescriptor.PickableObject`（1,878 全 True；释义“是否可被鼠标拾取”）的联动；372 步兵无外观但仍有 Selection。
7. `TSelectionModuleInstance` / `TUnitLogicDataSelectionModule` / `TCommonGameplayUnitModuleIATo3D<>` 只有 RTTI，无字段/反编译；`SelectionController` 的调用点未定位。
8. 其它 NDF / DLC / 后续版本是否有别的 `TSelectionModuleDescriptor`；本次只扫 `everything.ndfbin`（Build 131544）。
9. 槽顺序（单位 22–27、公司 6–8、FOB 20）是否对新增/删除有约束；clone 出的无 `_ShortDatabaseName` 描述符是否完全被接受；未测。
10. 没有 `_ShortDatabaseName`/`ClassNameForDebug` 时的日志/验证行为未知。

## 11. 来源（完整 20 条见 JSON `sources`）

- 仓内：`docs/modules/DEEP_PLAN.md §2`；`data/reports/schema_reference.json:10630`；`docs/modules/05-identity-logic.md:150-164`；`docs/modules/00-overview.md:49,64,98`；`docs/UNIT_AUTHORING_GUIDE.md:201-260`；`docs/NDF_DATA_GRAMMAR.md:229-289`；`docs/UNIT_SCHEMA.md:528`；`docs/UNIT_EDITOR.md:144`；`core/unit_model.py:265-319`；`data/editor/project.json`。
- 深档：`docs/modules/deep/TModuleSelector.{json,md}`；`TCompanyUnitModuleDescriptor.{json,md}`；`THaloModuleDescriptor.{json,md}`；`TApparenceModelModuleDescriptor.{json,md}`。
- 社区/工具：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:80`；`docs/FPV.md:5,13,75`；`development/tools/runtime/fpv/build_data.py:213-232`；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（12 篇，无字段级命中）；`archive/shelved/bigmek_data/schema/component_audit.json:24370-24438`、`field_docs.json:3542-3558`。
- EXE/RTTI：`data/orig/WarGame3.exe.orig`（只读字节扫描，offset 22,740,012 / 22,740,040 / 22,740,056；22,725,704；28,053,300…）；`archive/shelved/reverse_engineering/re_rtti.txt:7594-7599`。
- 外部：<https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets>（fetch 过，无 Selection 条目）；web_search 关键词 `TSelectionModuleDescriptor` / `IsSelectable` / `IsHighlightable` / `SelectionController` — **没找到**游戏字段级说明。

## 12. 复核状态

- 全库重算已做两遍（独立脚本）：实例数、三属性、入边/出边、4,454 拆分、槽索引、filter 共享数、T-34 家族链、391 个无 Selection 的构成、PickableObject 分布均一致。
- 未启动游戏，未写 `data/ndf/everything.ndfbin`，未改其它文件；行为类结论全部留在 `needs_test` / `open_questions`，实验见 §9 与 JSON `tests`（全部 `not_run`）。
