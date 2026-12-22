# 从《绝命时刻》INI 到红龙 NDF：包结构与对象模型速查

> 2026-12-18 整理。给熟悉 Generals / Zero Hour INI 的人。
> 依据：[PACKAGE_STRUCTURE.md](PACKAGE_STRUCTURE.md)、[NDF_DATA_GRAMMAR.md](NDF_DATA_GRAMMAR.md)、
> [SCRIPTING.md](SCRIPTING.md)、[UNIT_EDITOR.md](UNIT_EDITOR.md)。

## 0. 一眼对照

| Generals / 绝命时刻 | 红龙（Wargame: Red Dragon） |
|---|---|
| `.big` 包 | `.dat` 包（EDAT v2），`Data\WarGame\PC\<修订号>\...`，**11 个修订目录叠加**，同路径高修订覆盖低修订（生效视图 = 叠加，`core/game_data.py`） |
| `Data\INI\Object\*.ini` 等文本 | `pc\ndf\patchable\...\*.ndfbin`（编译后的二进制对象图，没有文本源码）。单位全在 `everything.ndfbin` 一个库 |
| `Object m1a1` … `End` | 一个对象：`class_id` + 若干 `(prop_id, value)` + 终止符 `0xABABABAB` |
| Object 自己的属性（Tag、造价、视野……） | 同一个对象的属性（如 `TUniteAuSolDescriptor` 有 35 个属性，实例只写覆盖的 ~30 个） |
| `Module ... End`（写在 Object 内部） | **模块是独立对象**。单位 `Modules` 是一张 `TModuleSelector` 列表：`{ControllerName, Selection, Default→ObjectReference}`；Default 指向另一个对象（模块描述符） |
| `Weapon 125mmGun ... End`（另一个 ini） | `TMountedWeaponDescriptor`（挂载，4986 个）→ `Ammunition` → `TAmmunition`（2092 个，62 个属性，里面有 `Arme`/`PhysicalDamages`/`PorteeMaximale` 等"武器数值"） |
| `Armor ... End` | 独立的描述符对象：`TPhysicalDamagesEffects`、`TSuppressDamagesEffects`、`TArmorDescriptor`、`TCriticalEffect_*` 等 |
| `End` 结束块 | `0xABABABAB` 结束对象。没有括号、缩进、注释、include |
| 按名字引用 `"125mmGun"` | `ObjectReference`（8 字节 = 对象 id + 序号，弱类型指针，带类 id）；名字只是辅助（调试名/字符串表） |
| 字符串字面量 | 有：TableString（字符串表）、WideString、LocalisationHash（→ `.dic` 本地化）、TransTableReference（→ TRAN 表） |

## 1. 包结构（从外到内）

```text
Data\WarGame\PC\<11 个修订目录>\          48574 49125 49964 58710 59095 59638 68335 72352 116084 130278 131544
  NDF_Win.dat     23 MB   2,664 条
      pc\ndf\patchable\    2,615 个 .ndfbin   ← 可被补丁覆盖（everything.ndfbin 就在这里）
      pc\ndf\nonpatchable\    49 个 .ndfbin   ← 引导/集群
  ZZ_Win.dat      62.7MB  本地化 12 语言 × 323 .dic、shader、pc\python\ 32 个（.xyz 脚本在这）、视频
  ZZ_1.dat       674.8MB  网格 .spk（84）、texturegroup .ndfbin（8,313）、textureproxy .ppk、动画 .apk、音效 .ess/.mpk
  ZZ_2.dat       559.8MB  2D/3D 贴图 .tgv
  ZZ_3a/3b.dat   3972/2927MB  单位贴图（目录与模型同构）
  ZZ_4.dat       292.6MB  16 个 .ppk 贴图包
  DataMap.dat     85.3MB  map\scenario\ 1,673 个地图剧本
  Data.dat       1,039.6MB 视频、字体
```

`.dat` 内部是**前缀树字典**（真正的目录 + 文件条目）；`.spk` 是扁平表（"目录"只是名字约定）。
补丁层只带变动条目，比如 `131544\NDF_Win.dat`（24 MB）就是这一层的单位数据包。
单位数据是 `pc\ndf\patchable\...\everything.ndfbin` 这一个条目（解出来 `data\ndf\everything.ndfbin` 约 1.5 MB）。

### 1.1 NDF 容器（EUG0/CNDF）

```text
CLAS   375 个类名（有实例的 365 个）
PROP   1,996 条属性声明（名字 + 所属类）
STRG   30,362 条字符串
TRAN   16,219 条翻译键
OBJE   126,019 个对象
```

对象语法：

```text
object  := i32 class_id, { u32 prop_id, value }*, 0xABABABAB
value   := 标量 | 字符串 | 引用 | List | MapList | Map | Blob
```

四条硬规则：① 对象只能带本类声明过的属性（60 万次属性使用，越界 0）；
② 类之间**没有继承**，属性在各类重复声明；③ 实例稀疏（只写需要的）；
④ 引用是弱类型指针（对象 id + 类 id）。

**没有"模块类型"这一层抽象**：所谓"模块"就是一个描述符对象，单位用 `TModuleSelector`
把它挂到某个 `ControllerName` 上（可带 `Selection` 条件）。一个对象能被多个单位共享——
这也是我们在编辑器里强调"先克隆再改"的原因。

## 2. 实例：T-34-85 的链条（真实对象）

```text
Unit_T34_85M : TUniteAuSolDescriptor                               (2204 个实例)
  Modules : List<TModuleSelector>
    + TypeUnitController        -> ttypeunitmoduledescriptor_41576 (TTypeUnitModuleDescriptor)
    + CriticalEffectController  -> tcriticaleffectmoduledescriptor_34437 (TCriticalEffectModuleDescriptor)
        EffectsOnFront -> [5 个 TCriticalEffect_* ...]
    + WeaponManagerController   -> ... TWeaponManagerModuleDescriptor  (2008 个实例, 6 属性)
        TurretDescriptorList    -> TTurretTwoAxisDescriptor  (1874 个实例, 13 属性)
            MountedWeaponDescriptorList -> TMountedWeaponDescriptor  (4986 个实例, 7 属性)
                Ammunition -> TAmmunition  (2092 个实例, 62 属性)
                    Arme, PhysicalDamages, PorteeMaximale, ...
```

翻译成绝命时刻的脑子：**单位 ≈ Object；单位模块 ≈ Object 里写一条 `WeaponManagerController = <对象引用>`；
`TAmmunition` ≈ `Weapon` 定义；`TTurretTwoAxisDescriptor`/`TMountedWeaponDescriptor` ≈ 更细的
`Module` 子对象**。差别是红龙把模块拆成了独立对象、用引用连接，武器数值还分在"挂载→弹药"两层里。

## 3. "语句"在哪：数据是名词，语句是动词

红龙有**两套并列的语句系统 + 一套对话文本**：

| 层 | 位置 | 形式 |
|---|---|---|
| Python 场景脚本 | `pc\python\<ver>\map\scenario\<地图>\scripting\*.xyz` | XYZ0 容器 + zlib → **Python 2.7 marshal 的 code object**，`co_code` 是 Eugen 自定义 VM 字节码 |
| NDF 动作图（声明式） | `pc\ndf\patchable\scenario\<地图>\ndfscripting.ndfbin` | 对象图：`TSequencingActionHappening` → `ActionDescriptor` → `TActionDescriptor*`、`TActionCall`（`NamedParams` map + `Action` TRAN）、`TCompositeHappening`、`TSoundHappening`、常量、`TPinnableValue`、`TModuleSelectorFilter` 条件 |
| 战役图 | `...\scenario\<战役>\ndfscriptingforalternative1.ndfbin` | 同上的战役版本（战略地图初始化、战斗群、AI 战略动作） |
| 地图对话 | `pc\localisation\<lang>\map\scenario\<地图>\scripting\dialog.dic` | TRAD `.dic`（u64 哈希 + UTF-16 文本） |

已知（2026-12-18 复核仍可跑）：

- `.xyz`：**26 个文件**，44 个 code object，**80,672 条指令**，只出现 14 种操作码，**无任何跳转**
  → 全是直线代码，语句可以完整重建。容器：`"XYZ0\n\r"` + 2B + u32 大端解压大小 +
  16B 摘要 + zlib 流。`co_filename` 还留着 `gamedata:/map/scenario/.../__init__.py`。
- `ndfscripting.ndfbin`：**271 个**（`script_tree.py list` 可列），`script_tree.py dump "<地图>"` 渲染动作树。
- effect-map DSL：`script_dsl.py` 已从 52 个描述符类抽出参数表（`data/reports/script_dsl.json`）。
- 工具：`core\xyz_script.py list`、`core\xyz_dis.py dump "<路径片段>" [--func launch] [--listing]`、
  `core\script_tree.py list|dump`、`core\script_dsl.py`。

### 3.1 还没做的（"研究语句"可以接的地方）

1. **三方对照**：Python 脚本 ↔ NDF 动作图 ↔ `dialog.dic` 的引用对应（`SCRIPTING.md` §5 的第 4 项）；
2. 把 `.xyz` 的直线字节码**还原成可读伪代码**（目前有指令级 listing 与常量/名字，没有整理成源代码样式的清单）；
3. 把每个地图的动作树导出成可读文档（工具已有，批量汇总没有）；
4. 搞清楚一场地图里"哪些行为由 Python 触发、哪些由 NDF 动作图触发、哪个先"。
