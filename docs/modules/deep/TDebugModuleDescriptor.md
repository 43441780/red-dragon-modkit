# TDebugModuleDescriptor · 调试模块表（Debug 直挂槽 / DebugController）

> 状态 **needs_test** · 置信度 **推测**（结构 / 计数 / 字段 / 引用确定；调试行为待测）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a0311…`，Build 131544）全库只读重算，2026-12-21。
> 旧档：`docs/modules/05-identity-logic.md` L166–179、`docs/modules/COVERAGE.md:98`、`docs/modules/NEEDS_USER.md:117–121`。
> 配套 JSON：`data/modules/deep/TDebugModuleDescriptor.json`（全部证据、来源、模块槽解析与实验规格）。

## 一句话

`Modules['Debug']` 的**直挂**模块描述符：全库唯一 **`#20881`**，只有 3 个字段；它的 `Modules` 是 4 个**槽名字符串** `['Damage','Position','Scanner','Visibility']`（不是对象引用）。全部 **2,204 个地面单位 + 23 个 FOB = 2,227 个对象**直接引用它，没有任何 selector。最可能是**调试显示 / 日志的模块名单**（推测，未实测）。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 | `TDebugModuleDescriptor`（class id 88） |
| 实例 | **1** 个：`#20881`；无 `ClassNameForDebug` |
| 声明属性 | **3** 个：`_ShortDatabaseName`、`ControllerName`、`Modules`；`#20881` 三个都写 |
| 出边 | **0** 个 ObjectReference（只有 2 个 TableString + 1 个 `List<TableString>`） |
| 入边 | **2,227** 条 → 2,227 个不同源对象：**2,204** `TUniteAuSolDescriptor` + **23** `TUniteDescriptor` |
| 调用形态 | **直挂**：`Modules['Debug'] -> #20881`；**0** 个 selector 指向它 |
| T-34 | `Unit_T34_85M #19914` → `Modules[23]`（0-based；1-based **第 24 条**）`{Debug}` → **`#20881`** |
| 旧“2,227” | 复算一致 = **2,204 地面 + 23 FOB**（不是 2,227 个地面单位） |
| 定位 | 调试清单（推测）；**不是**可挂接/启用模块的引用表，也不是玩法数值表 |

## 2. 对象与全部声明属性

```text
TDebugModuleDescriptor #20881
  _ShortDatabaseName : TableString      = "DebugModuleDescriptor"
  ControllerName     : TableString      = "DebugController"
  Modules            : List<TableString> = ["Damage", "Position", "Scanner", "Visibility"]
```

- 类声明只有 3 个属性（prop id 510/511/512；`schema_reference.json:7880` 起：objects=1，每项 used 1/1）。没有 `InitStage`、`Default`、`Selection`、`ClassNameForDebug`。
- `Modules` 的底层类型是 `T_LIST`（type 17），4 项均为 `T_TABLESTRING`（type 7）；**不是 ObjectReference，也不是 MapList**。
- 四项无重复、按字母序（Damage → Position → Scanner → Visibility），不是 T-34 的模块表顺序。
- 字符串表索引：`Damage=5942`、`Position=5934`、`Scanner=5947`、`Visibility=5939`；与 T-34 `Modules` 表内这四个 key 的索引**逐一相等** → 它们就是同一批 interned 槽名。
- 出边 0：整个对象没有任何对象引用；它不是一个“调用了四个模块”的父对象。它对四个模块的“选择”发生在**名字匹配**层面，不在对象引用图里。

## 3. `Modules` 里四个名字对应的真实槽

四个名字都是**单位模块表的 key**，不是 controller 名、也不是类名。2,227/2,227 个引用单位都有这四个槽（无缺失），其落点如下：

| `Modules` 项 | T-34 第几条（1-based） | T-34 的槽值 | T-34 的 selector Default | controller | 全库同名槽的落点 |
|---|---:|---|---|---|---|
| `Damage` | 13 | `#21116 TModuleSelector` | `#34656 TModernWarfareDamageModuleDescriptor` | `DamageController` | 2,227/2,227：selector → `TModernWarfareDamageModuleDescriptor` |
| `Position` | 5 | `#21125 TModuleSelector` | `#34664 TPositionModuleDescriptor` | `PositionController` | 2,204 地面：selector → `TPositionModuleDescriptor`；**23 FOB 直挂 `TPositionModuleDescriptor`** |
| `Scanner` | 18 | `#20875 TModuleSelector` | `#34426 TModernWarfareScannerModuleDescriptor` | `ScannerController` | 2,227/2,227：selector → `TModernWarfareScannerModuleDescriptor` |
| `Visibility` | 10 | `#20867 TModuleSelector` | `#34418 TVisibilityModuleDescriptor` | `VisibilityController` | 2,227/2,227：selector → `TVisibilityModuleDescriptor` |

- 四槽的类/槽**全部真实存在**，而且每一个引用单位都有。列表里写的是槽名（`Damage`），不是 `DamageController` / `TModernWarfareDamageModuleDescriptor`；`Scanner` 也不是另一个槽 `ScannerConfiguration`。
- 特别地，`Position` 槽在 23 个 FOB 上是**直挂** `TPositionModuleDescriptor`（不是 selector），但槽名仍是 `Position`；说明本清单看的是单位 `Modules` 的 key，而不是槽的包装形态。
- 这类“槽名清单”在别处也有先例（如 `TModernWarfareCadavreModuleDescriptor.ModulesToSteal` = `['WeaponManager','MouvementHandler','Transporter']` 等），但本类的消费端尚未证实。

## 4. 引用关系（全库递归重算）

### 4.1 入边：2,227 条，全部是 `Modules['Debug']`

| 来源 | 路径 | 条数 |
|---|---|---:|
| `TUniteAuSolDescriptor`（可玩地面单位） | `Modules[...]{Debug} -> #20881` | **2,204 / 2,204**（100%） |
| `TUniteDescriptor`（FOB 建筑） | `Modules[19]{Debug} -> #20881`（1-based 第 20 条） | **23**（23/2,641） |
| `TModuleSelector.Default` / `Selection[]` / 其他任何属性 | — | **0** |
| 其他类 | — | **0** |

- 23 个 FOB 恰好是 `Building_FOB_ANZ #20835` … `Building_FOB_YUG #20857`（连续 23 个）：ANZ、CAN、CHINE、CZ、DK、FIN、FR、HOL、ISR、ITA、JAP、NK、NOR、OTAN、POL、RDA、RFA、ROK、SA、SWE、UK、Varsovie、YUG。
- 2,227 条引用 = 2,227 个不同源（无重复引用）；非 `Modules` 路径 0 条。
- 全库含 `ControllerName='DebugController'` 的对象只有 `#20881` 自己：没有 Debug 的 `TModuleSelector`，也没有第二个 Debug 描述符。
- Debug 项在来源模块表中的 1-based 位置：20×23（FOB）、22×12、23×395、**24×1,010（含 T-34）**、25×666、26×109、27×12。位置不固定，但 key 恒为 `Debug`。

### 4.2 T-34 的完整链

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor, 25 条 Modules)
  └─ [23] (0-based) / 第 24 条（1-based） key="Debug"
       └─ TDebugModuleDescriptor #20881    ← 直挂；不是 TModuleSelector
            ├─ _ShortDatabaseName = "DebugModuleDescriptor"
            ├─ ControllerName     = "DebugController"
            └─ Modules            = ["Damage","Position","Scanner","Visibility"]
                 （只是 4 个字符串；不会沿它们产生引用边）
```

**同一单位的四个被点名槽（对照）**：`#21116/Damage`、`#21125/Position`、`#20875/Scanner`、`#20867/Visibility`（见 §3 表）。T-34 的 25 条模块表 = 20 个 selector + 5 个直挂；Debug 是 5 个直挂之一（另四个：Flags #20917、LinkTeam #20864、ApparenceModel #28611、Transportable #21209）。

### 4.3 谁没有这个槽（边界）

- 2,204 个 `TUniteAuSolDescriptor` **全部有**，无一缺失。
- 2,641 个 `TUniteDescriptor` 中只有 23 个 FOB 有；其余 2,618 个（公司、导弹、火焰/烟幕、其它 World 实体等）没有。
- 因此没有任何原版对象可以充当“没有 Debug 槽”的天然对照 → 删除槽只能做克隆实验（DBG-T3）。

### 4.4 当前 `/unit` 工程里的形态

`data/editor/project.json` 里有一个 `tdebugmoduledescriptor_20881`（3 个 props 与原库一致）；`Unit_T34_85M` 的 Debug link 是：

```json
{"controller":"DebugController","default":{"$ref":"tdebugmoduledescriptor_20881"},"selection":[],"direct":true,"key":"Debug"}
```

`core/unit_model.py:291-301` 对非 `TModuleSelector` 的直接值会写 `"direct": true`。而 `core/assemble_model.py:275-297` 的 `add_unit_module` 只生成 `{controller, default, selection: []}`，**不带 `direct`**；重建直挂槽时不要走那个通用路径（见 §7）。

## 5. 语义：调试用途的证据与边界

### 5.1 名称与结构上的证据

- `_ShortDatabaseName='DebugModuleDescriptor'`、`ControllerName='DebugController'`、类名/ RTTI 都带 Debug；`TDebugModule`（运行时类）在 EXE 中也有 RTTI。
- 四个名字恰好是“血量/护甲（Damage）、位置（Position）、探测规则（Scanner）、隐蔽（Visibility）”——单位调试显示最常用的四类概要信息；`WeaponManager` 等大量其它槽不在清单中。
- 但因为 `Modules` 只是字符串，不是引用，也没有任何数值/开关字段，**它本身不改变这四个模块的存在或加载**。最合理的解读是：它告诉某个调试显示/日志端“列出哪些槽的调试信息”（白名单），而不是“打开哪些模块”。这是推测。

### 5.2 EXE / RTTI 证据（只读，未启动游戏）

- `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`。
- `DebugControllerName` @VA `0x19a5d60`（TControllerNamesManager 名称注册段；代码 xref `0xa8386b`）；`DebugModuleName` @`0x19acd94`（TModuleNamesManager 注册段；xref `0xb1ce8c`）；`TDebugModuleDescriptor` @`0x19a6db4`（类工厂注册处；xref `0xa89973`）。
- RTTI：`.?AVTDebugModuleDescriptor@IA@Eugen@@` @`0x1eab948`、`.?AVTDebugModule@IA@Eugen@@` @`0x1eab978`（`archive/shelved/reverse_engineering/re_rtti.txt:6854-6855` 同见）。说明不是纯占位类，有配套的运行时 `TDebugModule` 类。
- 引擎有 debug 显示基础设施的字符串：`TVisualDebugInfoHandler` @`0x19699d0`、`THudDebugManager` @`0x19a08d3`、`DisplayDebugMessage` @`0x1dac8a4`、`GfxTextDebugIA` @`0x19b9e78`、文件 `VisualDebugInfoHandler.NdfBin` @`0x193e730`。
- **但**没有找到“这些 debug 显示设施读取 `#20881.Modules`”的引用链或函数级证据；`ShowDebug` @`0x19af414` 位于 `TPathDrawingManager` 附近（路径显示），不能当成本模块的开关证据。
- 结论：EXE 证明有 `TDebugModule` / controller 注册与 debug 显示生态；不能证明 release build 里本描述符真的被读取、输出到哪里、如何开启。

### 5.3 社区 / 文档检索

- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/units.md`、`decks.md`：grep `debug` 无命中。
- `archive/research/rd_mod-src/development/docs/*.md`：只有 `DATA_MODEL.md:91` 把 `Debug` 列为 2,227 个单位的“辅助”槽，无行为说明。
- Web 搜索 `TDebugModuleDescriptor` / `TDebugModule` / `DebugController` / `DebugModule` 等没有找到本类的社区说明或反编译笔记。
- 旧 3DM 的《战争游戏：空地一体战》moddingSuite 教程在 `TUniteAuSolDescriptor.Modules` 的说明中列到 `Debug` 并写 **“Debug : nothing for us to touch.”**（仅搜索摘要可读，页面 fetch 为空；AirLand Battle 时代的教程，证据力弱，但和“调试内部用途”一致）。
- 因此：**行为未实证，置信度记推测**；所有实验规格见 §8。

## 6. 怎么用 / 怎么改

1. **原样复用（推荐）**：从原版单位/公司/模板克隆新单位时，把 `Modules['Debug'] -> #20881` 这一条原样保留。它是**直挂**：不要包 `TModuleSelector`，不要补 `Default`/`Selection`。
2. **改某单位的调试清单**（调试用途才会做）：
   - 先克隆单位（`/unit` 的克隆此单位，或 `core/unit_editor.py new-unit --clone ...`）；
   - **clone `#20881`**（唯一原件被 2,227 个对象共享，绝不能原地改）；在 `/unit` 里对应模块名 `tdebugmoduledescriptor_20881`；
   - 把克隆单位的 `Modules['Debug']` 从 `#20881` 换成克隆件；其余 24 条模块表项不动；
   - 编辑克隆件的 `Modules`：原版唯一值 `['Damage','Position','Scanner','Visibility']`；要新增就追加**该单位已有槽的精确 key**（例如 `WeaponManager`、`MouvementHandler`、`ScannerConfiguration`、`IAStratModule`、`StateEngine`、`CriticModule`）。
3. **不要写错名字**：只能写 `Damage` 这类 key，不能写 `DamageController` 或 `TModernWarfareDamageModuleDescriptor`；`Scanner` 与 `ScannerConfiguration` 是两个不同槽。列表中的字符串与单位 `Modules` 的 key 共用字符串表。
4. **要删调试槽**：在克隆单位里删掉 `Debug` 整条 link（共享 `#20881` 不动），按 DBG-T3 验证。**不要删 `#20881` 对象本体**。
5. **要“加功能”**：改对应槽的 selector/描述符；不要往 `Debug.Modules` 里加名字，那不会挂接模块。
6. **落盘限制**：改 `Modules` 会变对象大小，`NdfEditor.set_scalar` 不够；需要 deep clone / `ndf_build` 重建（当前 `data/editor/project.json` 只是草稿，`UNIT_AUTHORING_GUIDE.md §4.8` 说明尚不能直接导出 NDF）。`/unit` 的 `add_unit_module` 生成的 link 无 `direct:true`（`core/assemble_model.py:275-297`），重建 Debug 这种直挂槽时不要用它。
7. **没有公开的 debug 显示入口**：公开资料/EXE 字符串都没找到开启方式；改完若游戏内看不到调试信息，不能据此认为字段无作用（DBG-T1）。

## 7. 坑

- **共享原件**：`#20881` 被 2,227 个对象直挂（2,204 地面 + 23 FOB）。原地改 `Modules`/`ControllerName` → 全库联动。先 clone。
- **直挂不是 selector**：`#20881` 绝不通过 `TModuleSelector` 被引用（全库 0 条 Default/Selection 链）。不要给它补包装器/条件。
- **`Modules` 是纯名字列表**：`List<TableString>`，不是对象引用。改它不改变四个模块的加载；引用统计也不会把它算成对象边。
- **同名不同义**：本类的 `Modules` 是 4 个字符串；单位的 `Modules` 是 `List<Map<TableString,ObjectRef>>` 槽表。
- **名字必须是槽 key**：`Damage` / `Position` / `Scanner` / `Visibility`；不是 controller、不是类名、不是 `ScannerConfiguration`。
- **改 list 必须重建对象**：不是同尺寸 scalar 补丁；现有 `project.json` 不能直接导出 NDF。
- **`/unit` 添加路径的 `direct` 丢失**：`add_unit_module` 不写 `direct:true`，而原 Debug link 写；要保留/编辑原 link 或确认工具补上。
- **`_ShortDatabaseName` 没有 `Descriptor_` 前缀**：别按其他模块的习惯重命名；不要把它当槽 key。
- **不要改 `ControllerName` 做玩法开关**：换其他 controller 没有数据支持，可能加载失败/不生效。
- **无天然缺槽样本**：2,227/2,227 都有 Debug；删槽、空列表、未知名字、重复的安全性均未测。
- **不要混淆**：`TDebugDepictionSelector #18562`、`TGfxDescriptorDebugLabel`（4 个）、`TDebugLabelDescriptor`（4 个）都是独立 Debug 表现类，与本类无引用关系。
- **对象 id 是数据基准相关**：`#20881` 只对 Build 131544 的这个库；换版本按类/字符串名查。

## 8. 实验规格（全部 `not_run`，待 lead 统一测试通道）

- **DBG-T1 · 白名单 / 单槽贡献**：克隆 `Unit_T34_85M #19914` 做 4 组：A=克隆的 `#20881` 全四项；B=`Modules=[]`；C=只留 `['Damage']`；D=只留 `['Visibility']`（可加只留 Position / Scanner 的变体）。每组都先克隆 `#20881`，把克隆单位的 `Modules['Debug']` 换成克隆件，其他 24 条模块不动。先找该 build 的 debug 显示/日志开启方式（公开资料未找到）；在同一地图、同一选中单位/同一时刻对比 overlay/标签/日志。判读：B 四类信息消失、C 只剩伤害/护甲、D 只剩隐蔽 → 白名单成立；全都无变化或 debug 不可达 → 不能判定。
- **DBG-T2 · 追加既有槽 / 未知名 / 重复 / 顺序**：在克隆 T-34 + 克隆 `#20881` 上分别：A=原四项 + `'WeaponManager'`；B=原四项 + `'IAStratModule'`；C=原四项 + 不存在槽名（如 `'NoSuchDebugSlot'`）；D=原四项 + 重复 `'Damage'`；E=反转顺序。逐组加载兵工厂/遭遇战看 debug 输出与是否报错/崩溃。
- **DBG-T3 · 删整个 Debug 槽**：复制 `Unit_T34_85M #19914`，在克隆单位 `Modules` 里 unlink `Debug` 项（共享 `#20881` 不动）；可选再克隆 FOB `Building_FOB_ANZ #20835` 做同样处理。检查加载/崩溃/日志、选中/悬停/移动/射击/伤害/探测与 AI。B 与原版无差别 → 支持仅调试用途；任何异常 → 运行期所需。
- **DBG-T4 · ControllerName / _ShortDatabaseName**：克隆 T-34 + `#20881` 后：A=`ControllerName` 改成 `'FlagsController'`（与 `DebugController` 同为 15 字符，便于同尺寸写回）或 `'DamageController'`；B=清空/改为不存在字符串；C=只改 `_ShortDatabaseName='X_DebugModuleDescriptor'`。看加载与日志。改长字符串需要重建对象。

## 9. 未知项（open questions）

1. `Modules` 的准确语义：调试显示白名单、日志模块选择、排除清单，还是已废弃的遗留数据？没有找到消费代码/文档。
2. release build 是否有可开启 debug 显示/日志的入口？`THudDebugManager`/`TVisualDebugInfoHandler`/`DisplayDebugMessage` 存在，但未建立到 `#20881.Modules` 的引用链。
3. 删除 Debug 槽或 `Modules=[]` 是否完全无副作用？（2,227/2,227 都有，无天然缺槽对照；DBG-T1/T3 未跑。）
4. 追加 `WeaponManager`/`IAStratModule`/未知名字/重复/换顺序：被当 set 忽略、记日志、还是崩溃？它按单位 `Modules` key 精确匹配，还是支持 controller 名等别名？
5. 为什么是 Damage/Position/Scanner/Visibility 四项？WeaponManager、ScannerConfiguration、MouvementHandler、IAStratModule 不在列，选择标准未知。
6. `TDebugModule` 运行时是否真被创建、常驻、是否有性能成本？在 release build 中是否仍生效？
7. `_ShortDatabaseName`/`ControllerName` 修改的具体后果（仅显示 vs 派发失败）未测。
8. FOB 的 Position 是直挂 `TPositionModuleDescriptor` 而地面单位是 selector；debug 端是否都读得到，未证。
9. 这是历史模板留在每个单位的调试辅助，还是引擎必需模块？为何 23 个 FOB 也挂？

## 10. 来源与检索记录

- 仓内数据：`data/reports/schema_reference.json:7880` 起；`data/ndf/everything.ndfbin`（SHA-256 见上）；`data/editor/project.json`（`tdebugmoduledescriptor_20881`、`Unit_T34_85M` 的 `direct:true` link）。
- 文档：`docs/modules/DEEP_PLAN.md` §2；`docs/modules/00-overview.md:48,25-49`；`docs/modules/05-identity-logic.md:166-179`；`docs/modules/COVERAGE.md:98`；`docs/modules/NEEDS_USER.md:117-121`；`docs/UNIT_AUTHORING_GUIDE.md:231`、244、547-548、§4.8；`docs/NDF_DATA_GRAMMAR.md:229-259`；`docs/UNIT_SCHEMA.md:523`；`docs/modules/deep/TModuleSelector.md:149,174`。
- 社区/仓库：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:91,119`；`archive/research/WGRD-Mod-Toolkit-src/.../parameters/units.md`、`decks.md`（grep 无 debug）；`archive/shelved/reverse_engineering/re_rtti.txt:6854-6855`；`core/unit_model.py:291-301`；`core/assemble_model.py:275-297`。
- EXE：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B；SHA-256 `FE70E785…ECDE`），只读 ASCII 串/RTTI/代码 xref 扫描；具体 VA 见 §5.2 与 JSON `exe_evidence`。
- 外部检索：`https://bbs.3dmgame.com/thread-4176597-2-1.html`（3DM 空地一体战 moddingSuite 教程，搜索摘要“Debug : nothing for us to touch.”；页面 fetch 为空）；`https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets`（已读，无 Debug 说明）。
- 查过但没找到：`TDebugModuleDescriptor`、`TDebugModule`、`DebugController`、`DebugModule`、`DebugModuleDescriptor` 的社区说明/函数级反编译；多语种 web_search 只有上述 3DM 一句。EXE 只证明类、controller 注册和 debug 显示设施的存在，**不证明实际行为**。
