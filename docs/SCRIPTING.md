# 脚本 / 语句层

> 数据是"名词"，这一层是"动词"：地图事件、战役逻辑、单位生成、effect/camera 序列。
> 结论（2026-12-11 实测）：游戏有**两套并列的语句系统**，外加一套地图对话文本。

## 0. 一句话总览

| 层 | 位置 | 形式 | 作用 |
|---|---|---|---|
| Python 场景脚本 | `pc\python\<ver>\map\scenario\<地图>\scripting\*.xyz` | XYZ0 容器 + zlib + **Python 2.7 marshal 字节码** | 定义 effect map、autoname、战役 alternative 触发 |
| NDF 动作图 | `pc\ndf\patchable\scenario\<地图>\ndfscripting.ndfbin` | 对象图：`TSequencingActionHappening` / `TActionCall` / 常量 / 条件 | 地图生成、镜头、音效、触发器的声明式序列 |
| NDF 战役图 | `...\scenario\<战役>\ndfscriptingforalternative1.ndfbin` | 对象图：战略地图初始化、战斗群、AI 战略动作 | 动态战役的战略层 |
| 对话文本 | `pc\localisation\<lang>\map\scenario\<地图>\scripting\dialog.dic` | TRAD `.dic` | 地图对话/本地化 |

## 1. Python 场景脚本（.xyz）

### 1.1 容器格式

```text
偏移 0   "XYZ0\n\r"                      6 B 魔数
    6   2 字节（版本/保留，实际 f2 b3）
    8   u32 BE 解压后大小                 2298 → 0x8fa
   12  16 字节摘要（md5 类）
   28  zlib(deflate) 流                  → **Python 2.7 marshal 数据**
```

解压后的负载是一个 **CPython 2.7 marshalled code object**，`co_filename` 还保留原始 `.py` 路径，
例如 `gamedata:/map/scenario/_2x2_showroom_v2/scripting/effetmap/__init__.py`。

**重要修正（实测）**：`co_code` 不是 CPython 2.7 的指令流，而是 Eugen 自定义 "python" VM 的
变长字节码：

```text
opcode : u8
operand: u16 LE，仅当 opcode >= 90 时存在（沿用 CPython 的 HAVE_ARGUMENT 约定）
```

已通过 import 序列、kwargs 调用、赋值语句逐条验证（见 §1.4）。26 个 `.xyz` 全部可解析。

### 1.2 VM 指令表（已确认部分）

大部分编号沿用 CPython 2.7，少数本地改动：

| op | 名称 | 说明 |
|---|---|---|
| 83 | `RETURN_VALUE` | 函数返回 |
| 90 | `STORE_NAME` | 模块级赋值 |
| 91 | `EXPORT_NAME` | **自定义**：模块级符号导出，脚本末尾每个全局名一条 |
| 95 | `STORE_ATTR` | 属性赋值（`GR_0.GUID = …`） |
| 100 | `LOAD_CONST` | 常量 |
| 101 | `LOAD_NAME` | 读名字 |
| 103 | `BUILD_LIST` | 列表（`[IR_3]`） |
| 105 | `LOAD_ATTR` | 取属性（CPython 是 106） |
| 107 | `IMPORT_NAME` | import（CPython 是 108） |
| 116 | `LOAD_GLOBAL` | 读全局 |
| 124 / 125 | `LOAD_FAST` / `STORE_FAST` | 局部变量 |
| 131 | `CALL_FUNCTION` | 参数编码 `npos = arg & 0xFF, nkw = arg >> 8` |
| 132 | `MAKE_FUNCTION` | 定义函数 |

反汇编/重建工具：`python core\xyz_dis.py dump "<路径片段>" [--func launch] [--listing]`

**指令普查（全部 26 个脚本、44 个 code object、80,672 条指令）**：只出现上表 14 种
操作码，**没有任何跳转/分支类指令**，所以场景脚本是纯直线代码——语句重建可以完整覆盖，
不存在"控制流未解析"的缺口。

### 1.3 脚本清单

```text
pc\python\<ver>\map\scenario\<地图>\scripting\effetmap.xyz             场景 effect map
pc\python\<ver>\map\scenario\<地图>\scripting\effetmap\__init__.xyz    包初始化（149 B 空模块）
pc\python\<ver>\map\scenario\<地图>\scripting\effetmap\autoname_*.xyz   自动命名（autoname）脚本
pc\python\<ver>\map\scenario\<战役>\scriptingforalternative1\effetmap.xyz  战役替代结局脚本
```

共 26 个文件，分布在版本目录 `0110` / `1000`（同一脚本的新旧版本并存）。

### 1.4 脚本里用的 API（从名字/常量表还原）

模块导入：

```text
leveldesign               leveldesign.descriptor
leveldesign.launcheffetmap  leveldesign.operator       leveldesign.variable
leveldesign_specific.camps  leveldesign_specific.game_rules
leveldesignsolo.condition   leveldesignsolo.fx         leveldesignsolo.ld_tags
leveldesignsolo_specific.dynamic_campaign
```

DSL 对象（脚本里构造的描述符）：

| 名字 | 含义（从用法推断） |
|---|---|
| `DescriptorLaunchEffetMap` | 场景 effect map 描述符 |
| `DescriptorSequential` / `DescriptorLoadingDone` | 顺序执行 / 加载完成触发 |
| `IR_1`…`IR_n` | 指令/事件引用（Instruction Ref） |
| `GR_0`…`GR_n` | 组引用（Group Ref） |
| `ER_207` | effect 引用 |
| `VariableCamp` / `leveldesign.variable` | 战役变量 |
| `LDPosition` | 关卡坐标/位置 |
| `GUID1`…`GUID4` / `GUID` | 场景对象 GUID |
| `EndGameEnabled_MaxTurn` / `_NoUnit` / `_PointLimit` / `_VictoryEvent` | 战役结束条件 |
| `BattleGroupName` / `BP_USA_Mar13_TR` 等 | 战斗群引用（与 `TWargameNationDeck` 的牌组同名） |
| `WargameNationalite` / `NATO` / `Otan` / `Pact` | 阵营/国家 |
| `TProfils` / `ProfilStandard` / `NiveauIA` | AI 难度/玩家档案 |
| `camps` / `leveldesign_specific.camps` | 战役/营地集合 |

典型模块结尾会定义一个函数并调用它：

```python
def launch(leveldesign):
    leveldesign.launcher.launch('ER_207')
```

### 1.5 语句重建样例

`python core\xyz_dis.py dump "campdyn_debug\scriptingforalternative1\effetmap.xyz"`：

```python
import _enum_for_game_play
import leveldesign.descriptor
import leveldesign.launcheffetmap
import leveldesign_specific.camps
import leveldesignsolo.ld_tags
import leveldesignsolo_specific.dynamic_campaign

GR_0  = leveldesignsolo.ld_tags.LDPosition(GUID1=-1766539906, GUID2=-208059,
                                           GUID3=-1786620294, GUID4=126449343)
GR_1  = leveldesignsolo.ld_tags.LDPosition(...)          # 共 GR_0..GR_10
IR_1  = ...DynamicCampaignPostEventPopup_WithLocalizedContent(
            TypeModale=...StrategicEventPopUpModaleType.Event, Title=...,
            Allegiance=...Allegiance.Otan, Action0=None, Action1=None)
IR_2  = leveldesign_specific.camps.VariableCamp(Profil=...TProfils.ProfilStandard,
            NiveauIA=...NiveauIA.Player, Nationalite=...WargameNationalite.NATO, ...)
IR_3  = ...DynamicCampaignCardDescriptor(Scenarios=[], PickCount=1, CardCount=1,
            Active=True, Action=IR_1)
IR_4  = ...DynamicCampaignDeckDescriptor(NameForWeakReference='deck_debug',
            NBCarteAPiocher=1, Cards=[IR_3], Active=True)
IR_5  = ...DescriptorDynamicCampaignManager(Decks=[IR_4])
IR_6  = leveldesign.descriptor.DescriptorSequential(SubActions=[IR_5], NbExecutions=1)
ER_7  = leveldesign.launcheffetmap.DescriptorLaunchEffetMap(
            TagList=[GR_0, GR_1, ..., GR_10], PostInit=[IR_2], EffetMap=IR_6,
            CampList=[IR_2], ActionKlassOverride='DynamicCampaign', ...)
GR_0.EditorName = '~/GdItems/Sector/PlayableSector_3'
GR_0.GUID       = 13457
# …其余 GR/IR/ER 的 EditorName / GUID 赋值
# export GR_0 … IR_6
```

`launch()` 函数（每个脚本末尾）：

```python
def launch():
    leveldesign = import leveldesign.launcher
    return leveldesign.launcher.launch(ER_7)
```

结论：这些脚本是**关卡编辑器的导出产物**——用 Python 语法写成的声明式 effect map：
`GR_n`（GUID 位置）、`IR_n`（中间描述符）、`ER_n`（入口 effect），最后 `launch(ER_n)` 启动。

### 1.6 effect-map DSL 参数表

52 个描述符类的字段/取值类型/样例由 `core/script_dsl.py` 自动汇总，
完整表格见 [SCRIPT_DSL.md](SCRIPT_DSL.md)（21 KB）。概览：

| 类别 | 描述符（实例数） |
|---|---|
| 动作/流程 | `DescriptorSequential`(408) `DescriptorIfThenElse`(36) `DescriptorSimultaneous`(112) `DescriptorWaitCondition`(370) |
| 条件 | `ConditionDynamicCampaignIsSectorControlledByAllegiance`(286) `ConditionAnd`(60) `OperatorIntegerCompare`(144) |
| 战役状态 | `DynamicCampaignDialogLine`(428) `DynamicCampaignPostDialog`(418) `DynamicCampaignUnlockPurchasableBattleGroup`(338) |
| 变量 | `DescriptorModifieVariableInteger`(98) `VariableInteger`(30) `VariableCamp`(32) |
| 生成/镜头 | `DescriptorDynamicCampaignSpawn`(78) `DescriptorStartCameraPath`(32) |
| 入口 | `DescriptorLaunchEffetMap`(22) |

`DescriptorLaunchEffetMap` 的 14 个参数（全部脚本统一）：`TagList`（位置组）、`PostInit`、
`EffetMap`（主 effect 图）、`CampList`、`GameRules`、`ManualLoadingDone`、
`ActionKlassOverride`、`AllianceTokenName1..4`、`OldTagList`、`RelationsList`、`MapChapterPos`。

## 2. NDF 声明式语句图

### 2.1 地图：`ndfscripting.ndfbin`（例：`_2x2_showroom_v2`，32 个对象）

```text
TShowRoomUnitSpawnManager           地图生成管理器
  CameraMover / FakeTargetUnitDescriptor
TSequencingActionHappening          动作序列（顶层）
  ActionDescriptor -> TActionDescriptorLaunchEffetOnSousMobile
TActionCall                         一次动作调用
  NamedParams: 12 项                参数字典（parShotOnGround / parDestination /
                                    parTravelDuration / parWaitBetweenShot …）
  Action -> TRAN[2]
TPinnableValue ×8                   局部变量（InitialValue / ExpectedType）
TConstantBool / TConstantInteger×2 / TConstantFloat×4   常量
TSoundHappening                     音效动作
TModuleSelectorFilter ×3            条件过滤器
TModuleSelectorCondition_ParamEquals_Integer ×2 / _OR
```

即：**动作（happening/action）+ 参数 + 条件** 的对象图，字符串参数名在 STRG 段里直接可读
（`parShotOnGround`、`parDestination` 等），不需要解 Python。

### 2.2 战役：`ndfscriptingforalternative1.ndfbin`（例：`campdyn_pusan_pocket`，206 个对象）

```text
TStrategicMapInitialisationParameters ×3   初始政治点/士气/预备区/初始控制区/生产槽
TStrategicMapInitialisationParametersList  战役参数（MaxTurnCount=20、网格间距…）
TBattleGroupInstanceDescriptor ×70         战斗群实例（NOR_Mec_4brigade、URSS_Mot_367MRR…）
TBattleGroupTargetDescriptor ×32           战斗群目标（Zone: Pusan/Seoul/…）
TBattleGroupPurchaseList / InitialisationParameters
TIAStrategicAction ×15 / TIASTrategicActionLaunch   AI 战略动作
TStrategicMapInitialisationParametersList  AlternativeId "Alternative1"
```

字符串表里是完整的地图区划与战斗群名单（`Busan`、`Seoul`、`Yeongdeok`…，
`USA_Arm194armoredbrigade`、`URSS_Air_104VDV`…），与牌组/战役数据同名，可直接 join。

### 2.3 动作树导出

```powershell
python core\script_tree.py dump "campdyn_debug\ndfscripting.ndfbin"
python core\script_tree.py dump "<...>" --json --out data\out\tree.json
```

样例（`campdyn_debug`，1,627 个对象里 34 个属于动作图）：

```text
#51 TSequencingActionHappening
  ActionDescriptor  -> #63 TActionDescriptorLaunchEffetOnSousMobile
      LocalVariables [
        #65 TPinnableValue  parShotOnGround      Initial=True   ExpectedType=bool
        #66 TPinnableValue  parDestination       (无初始值)      ExpectedType=float3
        #67 TPinnableValue  parTravelDuration    ExpectedType=float
        #68 TPinnableValue  parShotCount         Initial=1      ExpectedType=float
        #69 TPinnableValue  parWaitBetweenShot   Initial=1.0    ExpectedType=float
        #71 TPinnableValue  parImpactOnGround    Initial=True   ExpectedType=bool
        #72 TPinnableValue  parInitialSpeed      Initial=180000.0
      ]
      MaxDuration     3.0
      EffetToLaunch -> #73 TActionCall
          NamedParams {
            parPower         #79 TConstantFloat 3.0
            parDestination   #66 TPinnableValue
            parTirPhysic     True
            parTirTendu      True
            parFluidFriction 0.01
            parInitialSpeed  #72 TPinnableValue
            parFlyDuration   #67 TPinnableValue
            ...
          }
          Action       TRAN: VFX_Bank
          SousMobile   'Fx_tourelle1_tir_01'

#52 TSoundHappening
  SoundDesc    TRAN: Pion_CampagneDynamique_Unknown_Pact
  SoundDescLR  TRAN: Pion_CampagneDynamique_Unknown_Neutre

#28 TModuleSelectorFilter
  Condition -> #34 TModuleSelectorCondition_OR
      A -> ParamEquals_Integer(ParamId=11, ParamValue=1)
      B -> ParamEquals_Integer(ParamId=11, ParamValue=2)
```

这就是游戏内 **effect map 程序**：动作序列 + 局部变量（pin 值）+ 具名参数 + 条件。
参数名（`parPower`、`parDestination`…）直接来自 `TPinnableValue._ShortDatabaseName`，
不用猜；`Action` 是 TRAN 里的特效库名（如 `VFX_Bank`），`SousMobile` 是挂点动画。

## 3. 地图对话

每张地图另有 `dialog.dic` + `localization.dic`（每语言一份，`pc\localisation\<lang>\map\scenario\<地图>\scripting\`），
格式就是 TRAD `.dic`（`{u64 hash, u32 off, u32 len}` + UTF-16），与主本地化同一套。

## 4. 工具

```powershell
python core\xyz_script.py list                  # 列出叠加视图里所有 .xyz
python core\xyz_script.py dump "<路径片段>"      # 解出模块名/源码路径/函数/字符串/全局名
python core\xyz_script.py dump "<路径片段>" --depth 3
python core\xyz_script.py json "<路径片段>" --out data\out\script.json
```

`dump` 输出示例：

```text
file:    pc\python\0110\map\scenario\_2x2_showroom_v2\scripting\effetmap.xyz
xyz:     729 B -> marshal 1309 B
module:  <module>  (line 5)
source:  gamedata:/map/scenario/_2x2_showroom_v2/scripting/effetmap/autoname_99c4ea2d.py
names:   _enum_for_game_play, leveldesign.launcheffetmap, leveldesign, ...
```

## 5. 下一步

1. ✅ 指令普查完成：全部脚本为直线代码（80,672 条指令、0 个跳转），语句重建完整；
2. ✅ effect-map DSL 参数表完成（[SCRIPT_DSL.md](SCRIPT_DSL.md)）；
3. 把 `ndfscripting.ndfbin` 的动作图导出成可读"动作树"（action → params → conditions）；
4. 建立"Python 脚本 ↔ NDF 动作图 ↔ dialog.dic"三者的引用对照；
5. 单位模块参数表翻译：补全 `docs/UNIT_SCHEMA.md` 含义列。
