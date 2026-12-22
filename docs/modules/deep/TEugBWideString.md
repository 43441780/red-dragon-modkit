# TEugBWideString · EUG-B 宽字符串（深度档案）

> 状态 `needs_test` · 置信度：结构/统计 **确定**；运行时用途 **推测** · 作者 `deep-eugbwidestring` · 2026-12-21
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / 126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json` + `archive/shelved/reverse_engineering/re_rtti.txt` / `re_xrefs.pkl` + `data/orig/WarGame3.exe.orig` 只读 + 仓库/社区检索。
> **没有启动游戏，未改 NDF；`tests` 全部是 not_run 的实验规格。** 同源 JSON：`data/modules/deep/TEugBWideString.json`（字段/数组更全）。

---

## 0. 一句话

**Eugen 动态值家族 TEugB* 的宽字符串叶子；是“模型文件名 / 本地化字典名”的具名常量注册表，不是本地化文本表。**

| 指标 | 值 |
|---|---:|
| 实例 | **2,660**（按类实例数排 13/375） |
| 声明属性 | **1**：`Value`（prop_id **1986**，NDF 类型 **0x08 WideString**，内联 UTF-16LE） |
| 有值 / 空对象 | **2,658** / **2**（`#124142`、`#124148`，props=[]） |
| top-level | **2,659**；非 top **1**（`#123349 "Damage"`，唯一有 ObjectReference 入边的实例） |
| ObjectReference 入边 | **1**（`TEugBListPBaseClass #123348.Value → #123349`） |
| EXPR 导出路径 | **2,659 / 2,660**（**2,649** 个 `$/GFX/Everything/ModelFile_*` + **10** 个 `$/GFX/Everything/LocalisationConstantes/dico_*`；只缺非 top 的 `#123349`） |
| 出边 | **0**（`Value` 是标量） |
| 不同文本 / 重复 | 2,368 个不同值；218 个值重复、多 290 份（最多 9 次） |
| 值的内容 | **2,647 条 3D 路径 + 10 个 LocalisationConstantes/dico 名 + 1 个 `"Damage"`**；**2,658/2,658 全 ASCII** |
| 长度 | 4–104 字符（均值 66.45、中位 66；字节 8–208） |
| 中文 / 俄文 | **0 / 0**；无语言字段、无翻译表指针 |
| TEugB* 家族 | 6 个有实例的类、**2,882** 个对象 |
| T-34 引用闭包 | 295 个对象，其中 TEugB* = **0**；但 EXPR 有 `ModelFile_T34_85M` → `#125016`（RDA T-34 模型路径） |

所以“宽字符文本 / 本地化字符串对象？”的准确回答是：**是宽字符文本（内联 UTF-16LE）；不是本地化文本表**——10 个 UI 值是 `LocalisationConstantes/dico_*` 的**字典名常量**，不是译文。它的内容以 ASCII 资源路径为主；属性引用图几乎没有入口，但 **EXPR 导出树给 2,659 个实例注册了唯一路径**（见 §1.2、§4.2）。

---

## 1. 它是什么

### 1.1 TEugB*：引擎的动态值（variant）家族

`TEugBWideString` 的 RTTI 名是 `.?AVTEugBWideString@Eugen@@`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L382），与 `TEugBBase@Eugen`（L354）、`TEugBBoolean`、`TEugBInteger`、`TEugBFloat`、`TEugBDicoPBaseClass`、`TEugBListPBaseClass` 等同属一族；同族 RTTI 一共 **28 个 TEugB* 名称**（含基类），还有 **TEugBMutable*** 可变变体和一个 `TInScopeMetaClass<TEugBWideString>`（L409–410）。

- **实际在 everything.ndfbin 实例化的只有 6 类**：`TEugBWideString` 2660、`TEugBListPBaseClass` 187、`TEugBInteger` 30、`TEugBFloat` 3、`TEugBBoolean` 1、`TEugBDicoPBaseClass` 1，合计 **2,882** 个对象。
- 其余同族类（`TEugBString`、`TEugBListInt`、`TEugBPBaseClass`、`TEugBPairPBaseClass`、…）只有 RTTI、NDF **0 实例**。
- 结构上它是一个“通用值树”：标量叶子（Integer/Float/Boolean/WideString…）+ 容器（`ListPBaseClass` / `DicoPBaseClass`，元素/值是 `refptr<TEugBBase>`）。“`PBaseClass`” = 指向 `TBaseClass` 的指针元素（与 RTTI 的 `refptr<TEugBBase>` / `TBaseClass` 吻合）。
- EXE 里字符串块 `0x154d478–0x154d74c` 把全家族类名成排注册；`0x154dc08–0x154e498` 是 `TEugBMutable*` 块。`TEugBWideString_CPP` @0x154d5c0、`TEugBWideString` @0x154d5d4，被 x86 注册点成对 push 后调用 `0x564370`（见 §8）。

### 1.2 它做什么：EXPR 导出树给出的答案（本次关键发现）

EXPR 段此前在旧档是“未解析”；按 `rd_mod` 的 `registration_audit` 解析法（[audit_j20_native.py:93–116](../../../archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py)）：EXPR 是 `(u32 token, u32 oid, u32 child_count, child_count×u32 relative_offset[])` 的导出树，token 文本在 `TRAN`。全树 **15,874 条路径、全部唯一（0 碰撞）**；**2,659/2,660** 个 `TEugBWideString` 各有一条唯一路径（只缺非 top 的 `#123349`）：

| EXPR 前缀 | 条数 | Value 内容 | 例 |
|---|---:|---|---|
| `$/GFX/Everything/ModelFile_*` | **2,649** | `GameData:Assets\3D\...` 路径（2 个对象 Value 缺失） | `ModelFile_T34_85M` → `#125016` = `GameData:Assets\3D\Units\RDA\T-34\T-34.Ase2NdfBin` |
| `$/GFX/Everything/LocalisationConstantes/dico_*` | **10** | `LANG`/`INPUT`/…/`BRIEFING` | `dico_lang` → `#123111` = `LANG` |

- 因此它的数据形态是“**名字（EXPR 路径）→ 内联宽字符串（Value）**”的命名常量：2,649 个 `ModelFile_<模型名>` 像“模型文件名 → 路径”的注册表；10 个 `LocalisationConstantes/dico_*` 像本地化字典的符号常量。
- 2 个空对象也各有导出名：`#124142` → `ModelFile_Soldat_US_Leger_SOLO_Secondary`、`#124148` → `ModelFile_Soldat_Allemand_Leger_SOLO_Secondary`（名字在、Value 缺）。
- 相关容器的导出名：`#123348` → `$/GFX/Everything/DepictionMaterialTags_Damage`；`#125932` → `Test_MissionAndUnitList`；`#119948` → `IA_Test`；102 个 unit wrapper 大多是 `SKIRMISH_TEST_*`；62 个 pool wrapper 多为 `PoolModelList_*`。
- **机制旁证**：同库 `TTypeUnitTag` 深档（§4–§5.3）显示 EXPR 导出路径正是对象库按路径查找的键（`0x55ec40` + dynamic_cast）。所以 2,659 个字符串不是死数据；但本档未定位读取 `ModelFile_*` 或 `LocalisationConstantes/dico_*` 的代码点，因此“被按名消费”是高置信推断而非实测。
- **它不是本地化文本**：没有 `LocalisationHash`/TRAN/.dic 指针或语言字段；值全 ASCII。`LocalisationConstantes` 只是导出路径里的命名空间。

### 1.3 RTTI/EXE 显示它属于 options / 存档 / UI 的动态值系统

没有找到 `TEugBWideString` 自己的方法/消费者，但“EugB 值”这套类型在 RTTI 里反复出现在选项和 UI 语境：

| RTTI 行 | 证据 | 说明 |
|---|---|---|
| 201–206 | `TTypedPropertyTraitsDico<TFastToken<4>, refptr<TEugBBase>>` | 以 token 为 key 的 EugB 值字典 trait |
| 5383–5385 | `evector<refptr<TEugBBase>>`、`dico<TEugString, refptr<TEugBBase>>`；紧邻 `TOptionsConfig` 的 traits（5379–5382） | **推测**是 options 配置里的值容器（类型相邻，未反汇编归属） |
| 10296 | `TClusterOverrideOptionEugB@Eugen` | 名字直接带 Option + EugB |
| 10300–10311 | `TLoadSaveManagerOption` 有 `TProperty<refptr<TEugBMutableBoolean>>` 属性；10311 是 `TFastHashMap<wstring, TFastHashMap<string, refptr<TEugBBase>>>` | 存/读选项用的可变 EugB 值 |
| 1625 | `TNamedCallbackItem<TWindowsFormApplication, ReloadOptionFromEugB>` | 窗口应用从 EugB 重载选项的回调 |
| 2696 | `TNamedCallbackItem<TIngameCameraMoverAltitudeInfoInterpolateur, SynchroniseFromEugBCallBack>` | 镜头高度插值器也有 EugB 同步回调 |

**结论（分级）**：类型真实存在 + 属 Eugen 动态值系统 = 确定；被 options/save/UI 代码广泛使用 = RTTI/EXE 强旁证；**本库 2660 个实例究竟谁读** = 未证（见 §10）。

### 1.4 为什么说它不是本地化文本对象

1. **没有本地化所需字段**：类只声明 `Value`；没有语言码、key、token、hash、表名。值本身内联在对象上，不是 `LocalisationHash`（0x1D，u64→`.dic`）也不是 `TransTableReference`（TRAN）。
2. **值不是翻译文本**：2658 个值全 ASCII、0 个非 ASCII 字符；2647 个是模型路径、10 个是 `LocalisationConstantes/dico_*` 的字典名（`LANG`/`INPUT`/…/`BRIEFING`）、1 个 `Damage`。没有中文/俄文样本；也没有同值多语言副本。10 个 UI 名虽然在 LocalisationConstantes 命名空间下，但它们是**字典名/常量**，不是译文。
3. **无语言/翻译表指向它**：全库没有指向本类的 `.dic`/TRAN 式结构，也无语言字段。
4. **对照**：单位显示名 `TUniteAuSolDescriptor.NameInMenuToken` 是 `LocalisationHash 32280711575` → `unites.dic` 的 `KPz T-34/85M`，12 份语言文件（[UNIT_AUTHORING_GUIDE](../../UNIT_AUTHORING_GUIDE.md) §3.8）；`AliasName` 只是内联 WideString 备用名（1626/2204 有）。本类二者都不是。
5. 仓库里没有任何 `.dic` 文件（`data/`/`archive/` 扫描 0 个）；无法直接检查翻译表，但上述结构已经足够否定“它是本地化表”。

---

## 2. 唯一声明属性 `Value`

| 属性 | prop_id | 类型 | 填充 | 说明 |
|---|---:|---|---:|---|
| `Value` | **1986** | `WideString`（0x08） | **2658 / 2660**（99.925%；schema_reference 取整 0.999） | 对象内联的 UTF-16LE 宽字符串；无 key/语言/长度上限等其它字段 |

- `schema_reference.json:29798–29817` 的记录：`objects: 2660`，`Value / WideString / used 2658 / total 2660 / fill 0.999 / samples ["LANG","INPUT","OUTGAME"] / meaning 宽字符串值`。这里是 **WideString 的实际文本**（不是 TableString 的字符串池下标），与本次重算一致。
- **序列化**（[core/ndf.py](../../../core/ndf.py) L297–303）：`u32 n`（字节数）+ `n` 字节 UTF-16LE；`n` 必须是 2 的倍数。本库 `n` 8–208、全为偶数；解码后全部 ASCII，所以 `n = 2 × 字符数`。例：`LANG` → `n=8`，`4C 00 41 00 4E 00 47 00`。
- 2658 个值的类型标签**全部**是 0x08（2658/2658）；没有第 2 个属性。NDF 的 PROP 段不存字段类型，以上类型由实例标签确认。
- **2 个 0 属性对象**：`#124142`、`#124148`（都是顶层、0 入边），不是 `Value=""`。它们位于路径序列中间，并且在 EXPR 里有导出名（名字在、值缺）：
  - `#124140/#124141` = US Infantry Riflemen 路径 → `#124142` 空 → `#124143/#124144` 同 Riflemen 路径 …；`#124142` 导出 `$/GFX/Everything/ModelFile_Soldat_US_Leger_SOLO_Secondary`。
  - `#124146/#124147` = URSS Infantry MotorStrelki 路径 → `#124148` 空 → `#124149` MotorStrelki → `#124150` ..._bazooka；`#124148` 导出 `$/GFX/Everything/ModelFile_Soldat_Allemand_Leger_SOLO_Secondary`。
  - 语义未知（空串/缺省/占位/删除残留），见 §10。**不要擅自补值，不要拿空对象当模板。**
- **EXPR 名**：除 `#123349` 外的 2,659 个实例都有导出路径（2,649 `ModelFile_*` + 10 `LocalisationConstantes/dico_*`）；`Value` 是载荷，导出路径是名字。
- 读取器支持 UTF-16LE；`core/ndf.py` 用 `raw.decode("utf-16-le","replace")`。**写入器不存在**：`core/ndf_edit.py:set_scalar` 只支持数值/Bool；`core/` 里其他 WideString 代码都是读/校验。`core/ndf_build.py` 的 `clone_object()` 可以原样复制记录（含 WideString 载荷），`rebuild()` 负责搬移变长 section；要改文本得自己写 0x08 记录。

---

## 3. 2,660 个实例的全量分布

### 3.1 对象形态 / ID

- 对象 id 范围 **123111–125784**；本类 id 自身只缺两段：`123120→123134`（中间是 123121–123133 的 TEugBInteger/Float 等）与 `123347→123349`（中间是 TEugBListPBaseClass #123348）。
- **2,659 个 top-level**（TOPO），**1 个非 top**：`#123349 "Damage"`（被 #123348 的 `Value` 引用）。“top”不等于“被引用”；所有 2,660 个中只有 1 个有 ObjectReference 入边（另有 2,659 个有 EXPR 导出）。
- 按实例数排名：**13/375**；在 `docs/UNIT_SCHEMA.md:283` 的列表里紧挨 TTimelyReceiverFactoryCarrier(2968) 与 TUniteDescriptor(2641)。

### 3.2 值的三类（2,658 个有值）

| 类别 | 个数 | 长度 / 特征 | 例子 |
|---|---:|---|---|
| 3D 资源路径 | **2,647** | 45–104 字符；`GameData:Assets\3D\...`（反斜杠、冒号后无 `/`）；2646 条 `.Ase2NdfBin` + 1 条 `.Ase2NDFBin` | `#123134 GameData:Assets\3D\Units\ANZ\Stolly\Stolly.Ase2NdfBin` |
| LocalisationConstantes/dico 名 | **10** | 4–8 字符，全大写 ASCII | `#123111 LANG`、`#123112 INPUT` … `#123120 BRIEFING` |
| 其它 | **1** | 6 字符 | `#123349 Damage`（唯一有 ObjectReference 入边；无 EXPR 导出） |

- 全 ASCII：**0 个非 ASCII 字符**；字符长度 min 4（LANG/MAPS/TUTO）、max 104（`#124014` NOR Marinejegeerkommandoen_bazooka 路径）、均值 **66.4518**、中位 66、p95 85。字节长度 8–208 均为偶数。
- 区分大小写：`#124162` 的路径以 `.Ase2NDFBin` 结尾，其余 2646 条是 `.Ase2NdfBin`；不要“顺手统一大小写”。
- 全部 2,647 条路径以 `GameData:Assets\` 开头（`GameData:` 后直接 `Assets`，无 `/`）；**没有任何一条出现在 STRG 字符串表或 `TableStringFile` 字段中**。

### 3.3 2,647 条路径的分布

- **Units 2,634 条 / Decors 13 条**。Units 下的目录计数（按路径第 4 段）：
  - URSS 240、US 187、ITA 127、POL 123、RDA 122、CHI 117、CZ 115、SA 115、UK 114、FR 112、YUG 112、ISR 111、NK 110、FIN 103、RFA 97、HOL 93、ROK 89、CAN 87、ANZ 84、SWE 77、JAP 76、DAN 76、NOR 75（23 国）
  - Ammo 30、USMC 25、Common 17、Decors 13。
- **2,357 个不同路径**；218 个值重复，多出 **290** 份，最多 9 次（ITA FANTARIA、SA Bokkop 各 9；US Riflemen 8；RDA Schutzen 7；URSS MotorStrelki 6；…）。
- 归一化比较（小写、`\`→`/`、去掉 `GameData:` 前缀与前导斜杠）后，**2,339 / 2,357** 个不同路径等于某个 `TResourceMultiMaterialMesh.FileName`（全部 6,025 个不同 mesh 文件名）；**18 个找不到**（见附录 B）。原样字符串与 mesh 字段**0 个相等**（路径格式：本类 `GameData:Assets\3D\...`，mesh 是 `GameData:/Assets/3D/...`）。
- 这说明它像一份从单位/模型数据派生出的模型路径清单（或旧版快照），但**谁生成/谁读取未证**。不能用它来“改模型引用”——它不是 `TableStringFile`，也不产生任何引用边。
- 13 条 Decors 路径全部是 `GameData:Assets\3D\Decors\campagne_dynamique\...`（动态战役装饰/机场/港口等）。

### 3.4 10 个 `LocalisationConstantes/dico_*` 值

| id | Value | EXPR 导出路径 |
|---:|---|---|
| 123111 | `LANG` | `$/GFX/Everything/LocalisationConstantes/dico_lang` |
| 123112 | `INPUT` | `$/GFX/Everything/LocalisationConstantes/dico_input` |
| 123113 | `OUTGAME` | `$/GFX/Everything/LocalisationConstantes/dico_interface_outgame` |
| 123114 | `OPTIONS` | `$/GFX/Everything/LocalisationConstantes/dico_interface_options` |
| 123115 | `INGAME` | `$/GFX/Everything/LocalisationConstantes/dico_interface_ingame` |
| 123116 | `TROPHIES` | `$/GFX/Everything/LocalisationConstantes/dico_trophies` |
| 123117 | `UNITES` | `$/GFX/Everything/LocalisationConstantes/dico_unites` |
| 123118 | `MAPS` | `$/GFX/Everything/LocalisationConstantes/dico_maps` |
| 123119 | `TUTO` | `$/GFX/Everything/LocalisationConstantes/dico_tutorial` |
| 123120 | `BRIEFING` | `$/GFX/Everything/LocalisationConstantes/dico_briefing` |

- 这 10 个在 EXPR 中位于 `LocalisationConstantes/dico_*` 下：**本地化字典名/符号常量**（例如 `dico_unites` 是否对应 `unites.dic` 未证），不是译文，也不是本地化 key。译文仍在 `.dic`（`LocalisationHash` 查入）。
- EXE 文件偏移 `0x156c0b0` 起有一张 **21 项**同族 ASCII 串表：`LANG, INPUT, OUTGAME, OPTIONS, INGAME, TROPHIES, UNITES, BG, MAPS, CREDITS, EVTPOPUP, TECHNO, MAGIC, TUTO, BRIEFING, MAP, MAPDIALOG, LOADSAVE, VILLES, LVLDESIGN, TRAD`。NDF 的 10 条按同序出现，跳过 `BG/CREDITS/EVTPOPUP/TECHNO/MAGIC` 及 `BRIEFING` 之后的项 —— 像屏幕/菜单枚举的子集；为什么只有这 10 个、谁读取，未证。

### 3.5 `"Damage"` 与 TEugBListPBaseClass #123348

- `#123348`：`TEugBListPBaseClass`，top-level，`Value = List[1]`（唯一元素是对象引用 → `#123349`）；它自己 0 入边；EXPR 导出 `$/GFX/Everything/DepictionMaterialTags_Damage`。
- `#123349`：`TEugBWideString`，**非 top**，`Value = "Damage"`，**全库唯一有入边的本类实例**（1 条），也是**唯一没有 EXPR 导出**的实例。
- 这对对象位于路径序列中（#123347 与 #123350 之间），在 ObjectReference 图里是两节点组件；没有更多的父对象引用 #123348。`#123348` 作为一个导出 List（DepictionMaterialTags_Damage）有名字，其 `Damage` 字符串只是它的元素。
- 游戏里另有 373 处 `TableString "Damage"`（如 `TGroupeCombatModuleDescriptor.DamageModule`、`...Damage` 等），都是不同的 TableString 值：**与本对象没有边**，不要混淆。

### 3.6 重复值与空对象

- **2,368 个不同文本 / 2,658 个有值对象**：218 个文本出现 >1 次，多出 290 份；前 12 个重复值见附录 C。
- 重复 ≠ 共享：每个 `TEugBWideString` 是独立对象（0 或 1 条 ObjectReference 入边，且各有唯一 EXPR 路径）。同一个模型路径出现多次，是因为有多个单位条目共用该路径文本；但它们不是同一个对象。
- 两个空对象见 §2（`#124142`、`#124148`；EXPR 名分别为 `ModelFile_Soldat_US_Leger_SOLO_Secondary`、`ModelFile_Soldat_Allemand_Leger_SOLO_Secondary`）。除此之外 2658/2660 有且仅有 `Value` 一个属性。

### 3.7 代表样本（详见 JSON `representative_instances`）

| id | 值（截断） | EXPR 导出 | 说明 |
|---:|---|---|---|
| 123111 | `LANG` | `LocalisationConstantes/dico_lang` | 第一个；dico 名 |
| 123134 | `GameData:Assets\3D\Units\ANZ\Stolly\Stolly.Ase2NdfBin` | `ModelFile_Alvis_Stalwart_ANZ` | 第一条路径（53 字符） |
| 123349 | `Damage` | **无** | 唯一非 top、唯一有 ObjectReference 入边的实例 |
| 123350 | `GameData:Assets\3D\Decors\campagne_dynamique\control_tower.Ase2NdfBin` | `ModelFile_Airport_DynCamp` | Decors 路径之一 |
| 124014 | `...NOR\Infanterie\Marinejegeerkommandoen\..._bazooka.Ase2NdfBin` | `ModelFile_Marinejegeerkommandoen_Secondary` | 最长（104 字符） |
| 124142 | （无 Value，0 属性） | `ModelFile_Soldat_US_Leger_SOLO_Secondary` | US Riflemen 序列中间的空对象；名字在、值缺 |
| 124162 | `...CZ\Avions\Su25_CZ\Su25_CZ.Ase2NDFBin` | `ModelFile_Su25_CZ` | 唯一 `.Ase2NDFBin` 后缀 |
| 124148 | （无 Value，0 属性） | `ModelFile_Soldat_Allemand_Leger_SOLO_Secondary` | URSS MotorStrelki 序列中间的空对象；名字在、值缺 |

---

## 4. 引用关系：谁引用它 / 它引用谁

### 4.1 全库唯一入边

**扫描方法**：遍历全部 126,019 个对象的全部 props，递归 List / MapList / Map（含 `T_MAP` 单元），收集所有 `ObjectReference` 目标；再反查本类 2,660 个 id。

**结果**：

| 源对象 | 源类 | 字段 | 目标 | 值 |
|---:|---|---|---:|---|
| `#123348` | `TEugBListPBaseClass` | `Value`（List 的元素） | `#123349` | `"Damage"` |

- 入边总计 **1 条**，来自 **1 个源对象**；目标仅 `#123349`。
- **2,659 个实例 0 入边**（包括 10 个 UI 名、全部路径文本、两个空对象）。
- 本类**出边 0**（`Value` 是标量，不是引用）。
- 非 TEugB 类 → 任意 TEugB* 对象：**0 条**；TEugB* 内所有引用都来自 TEugB 容器。
- `#123348` 本身 0 ObjectReference 入边；它不是任何单位/模块/UI 字段可达的对象。但它有 EXPR 导出 `$/GFX/Everything/DepictionMaterialTags_Damage`（见 §4.2）。
- **EXPR 导出（不是 ObjectReference，但同样是对象接到引擎的机制）**：2,659/2,660 个实例各有一条全局唯一导出路径 —— 2,649 个 `$/GFX/Everything/ModelFile_*` + 10 个 `$/GFX/Everything/LocalisationConstantes/dico_*`；只有 `#123349` 没有。详见 §4.2。

### 4.2 EXPR 导出树：2,659 条宽字符串路径（本次关键）

（解析法：`rd_mod` 的 `audit_j20_native.py:93–116` —— `token/oid/child_count` 三元组递归；完整 15,874 条路径、全部唯一；详见 §1.2。）

| 导出前缀 | 条数（属于本类） | 对应 Value | 代表 |
|---|---:|---|---|
| `$/GFX/Everything/ModelFile_*` | **2,649** | 2,647 条非空 `GameData:Assets\...` + 2 个空对象 | `$/GFX/Everything/ModelFile_T34_85M` → #125016 = `GameData:Assets\3D\Units\RDA\T-34\T-34.Ase2NdfBin` |
| `$/GFX/Everything/LocalisationConstantes/dico_*` | **10** | 10 个 dico 名 | `dico_lang` → #123111 = `LANG` |

**T-34 家族的 `ModelFile_*` 导出**（非 ObjectReference）：

| 导出路径 | id | Value |
|---|---:|---|
| `ModelFile_T34_85M` | 125016 | `GameData:Assets\3D\Units\RDA\T-34\T-34.Ase2NdfBin` |
| `ModelFile_T34_85M1` | 124920 | `GameData:Assets\3D\Units\POL\T-34\T-34.Ase2NdfBin` |
| `ModelFile_T34B` | 125772 | `GameData:Assets\3D\Units\YUG\T34B\T34B.Ase2NdfBin` |
| `ModelFile_T_34_NK` | 124776 | `GameData:Assets\3D\Units\NK\T-34\T-34.Ase2NdfBin` |
| `ModelFile_T_34_URSS` | 125524 | `GameData:Assets\3D\Units\URSS\T-34\T-34.Ase2NdfBin` |

**相关容器的导出名**：`#123348` → `DepictionMaterialTags_Damage`；`#125932` → `Test_MissionAndUnitList`；`#119948` → `IA_Test`；`#125807` → `SKIRMISH_TEST_Buratino_HighLvl_Simple`；`#125957` → `PoolModelList_AirStrikeNeut`。

- 导出路径不是字段边，也不是“谁引用了它”的直接证明；它证明这些对象被登记为可按名查找的全局资源。TTypeUnitTag 深档 §5.3 的 `0x55ec40`（按导出路径查对象库 + dynamic_cast）是同库的机制旁证；**本类没有定位到读取 `ModelFile_*` 或 `LocalisationConstantes/dico_*` 的代码点**。
- EXPR 导出不改变“本类没有 ObjectReference 出边”的结论；`#123349` 不在 EXPR 中，恰因为它是非 top 的 list item。

### 4.3 TEugB* 家族的形态（上下文，不是本类消费者）

- 6 类 / 2,882 对象；**唯一的非 TEugB 出边**是从这些容器到 `TUnitSpawnInfos`（166 条）和 `TPoolModel`（107 条）。
- 187 个 `TEugBListPBaseClass` 的拆解：
  - 102 个 `TUnitSpawnInfos` wrapper（共 166 条引用）；
  - 62 个 `TPoolModel` wrapper（共 107 条引用，覆盖 78 / 84 个 `TPoolModel`）；
  - 16 个 nested（15 个 dico 内层 list + `#125794`）；
  - 5 个 `[int,float]` pair list（`#125795–#125799` = `[1,0.2]`、`[10,0.5]`、`[30,1.0]`、`[40,2]`、`[50,3]`）；
  - 1 个 `["Damage"]`（`#123348`）；
  - 1 个 0 属性空对象（`TEugBListPBaseClass #125925`，未写 Value；不是写出来的空 List）。
- 30 个 `TEugBInteger` 多为 1..15 的 key/常量（另有 48、86400、3000、800、300、5 等；`#123121` 是空对象）；3 个 `TEugBFloat` 是 1.0、0.2、0.5；1 个 `TEugBBoolean` = True；1 个 `TEugBDicoPBaseClass` = `#125932`。
- **没有任何一个容器节点引用本类的 2,659 个其它宽字符串**；它们在 ObjectReference 图里是孤立的（但每个都有唯一 EXPR 导出路径，见 §4.2）。只有 `#123349 "Damage"` 例外：它有 1 条对象引用入边，却没有 EXPR 导出。

### 4.4 镜像：`TEugBDicoPBaseClass #125932` ≡ `TIASkirmishDescriptor #119948.MissionAndUnitList_OnlyForTest`

- `#125932`：top-level，0 入边；`Value` 是 `MapList[15]`，key 是 `TEugBInteger` 对象（值 **1..15**：123122、123123、123130、123131、123132、125938、125940、125942、125944、125801、125947、125949、125951、125953、125955），value 是 15 个 `TEugBListPBaseClass`（125933…125956 去掉 key 对象）。
- 程序比对（解包 `TEugBInteger.Value` 后）：**15/15 个 key 的嵌套列表逐对象 id 完全等同**于 `TIASkirmishDescriptor #119948.MissionAndUnitList_OnlyForTest`。每个 key 的外层 list 长度是 `[6,8,5,9,9,18,11,8,5,6,3,2,3,4,1]`。
- 两边共享 **102 个 unit wrapper**：这些 wrapper 的 `Value` 里共有 166 条指向 TUnitSpawnInfos 的入边（166 个不同对象）；在 `MissionAndUnitList` 树中因 wrapper 被复用，展开后是 150 条引用。TUnitSpawnInfos 是 IAStrat（skirmish）的“生成单位信息”，同类的 `MissionAndTargetList_OnlyForTest`（61 条）/`MissionAndFriendList_OnlyForTest`（3 条）没有被 TEugB 镜像（TEugB 的 dico 只覆写 MissionAndUnitList）。
- 这说明 #125932 是那个测试用 AI 列表的一个 **generic-value 镜像**（可能是同一来源生成两份，也可能是静态复制的副本）。运行时读哪一份 / “OnlyForTest” 是否仅测试用：**未知**（见测试 EWS-T4）。**这两个结构都不是本类的消费者**。

### 4.5 62 个 TPoolModel wrapper

- 62 个 `TEugBListPBaseClass`（无入边，top-level）：每个元素是 `TPoolModel` 引用，共 107 条，**78 个不同** `TPoolModel`；62 个 tuple 里 **60 个不同**。
- 与 AI 宏动作的 `PoolModelList` 比较：`TMacroActionDescriptor_*` 共 193 个对象，**108 个**带 `PoolModelList`（249 条引用、**52 个不同 tuple**）。wrapper 的 tuple 集合 **包含全部 52 个**，另有 **8 个不同 tuple**；覆盖 78/84 个 TPoolModel（6 个没被任何 wrapper/宏引用：120967、121197、121228、121256、121259、121268）。
- 所以它不是一个与宏动作一一对应的列表；来源/用途未证。详见 `docs/modules/deep/TIAStratModuleDescriptor.md:225–241` 的 AI 池背景。

### 4.6 T-34 可达性：ObjectReference 为 0，但 EXPR 有 `ModelFile_T34_85M`

- `Unit_T34_85M` = `#19914`（TUniteAuSolDescriptor，30 props；`Modules` List[25] 的每个元素是 Map: slot→selector）。从它出发按 ObjectReference（含 map）做闭包：**295 个对象**，其中 TEugB* **0 个**、TEugBWideString **0 个**。
- **但** EXPR 树有 T-34 模型名的具名导出 `$/GFX/Everything/ModelFile_T34_85M` → **#125016**，Value = `GameData:Assets\3D\Units\RDA\T-34\T-34.Ase2NdfBin`，与 T-34-85M 的模型文件同名（仅分隔符/前缀格式不同）。另外 4 个 T-34 家族 export 见 §4.2。
- 所以 T-34 的武器/外观/公司链里不会通过字段遇到本类，但它的模型文件名在 EXPR 中有对应常量；该路径是否真被引擎用于模型查找／加载，见 `EWS-T6`。

---

## 5. 与相近类型/类的区别

| 名称/概念 | 存在形式 | 存储 | 本库数量 | 用途 / 要点 |
|---|---|---|---:|---|
| `WideString` | **内建值类型 0x08**（不是类） | 内联：u32 字节长 + UTF-16LE | 出现在多类字段中（本类 2,658 个值；`TConstantWideString.Value` 9 个；`AliasName` 等） | 真正的内联 UTF-16 文本；本类 `Value` 就是它 |
| `TEugBWideString` | **NDF 类**，class_id 366 | 一个对象 = 一个 `Value` + EXPR 名 | **2,660** | TEugB* 动态值叶子；EXPR 名 = `ModelFile_*` (2,649) / `LocalisationConstantes/dico_*` (10)；本档 |
| `TConstantWideString` | NDF 类（另一族） | 一个对象 = 一个 `Value` | 9 | Evaluable 常量叶子；全部 9 个被 `TIntrinsicCall_2Param.Param1` 引用；值 ATGM/Artillery/SAM/…（与 TEugB 家族不同，别混） |
| `TableString` | 内建值类型 0x07 | 4 字节 STRG 下标 | 全库 30,362 条 STRG | 名字/代码/枚举串；本类的值不在 STRG 里 |
| `TableStringFile` | 内建值类型 0x1C | 4 字节 STRG 下标 | 大量资源字段 | 资源路径；`TResourceMultiMaterialMesh.FileName` 用它（`GameData:/Assets/...`），与本类不同 |
| `LocalisationHash` | 内建值类型 0x1D | u64 → `.dic` TRAD 表 | 例：NameInMenuToken 32280711575 | 真正的本地化文本 |
| `TransTableReference` | 内建值类型 0xAA… | 4 字节 TRAN 下标 | 例：TextureMotherCountryForInterface | 翻译/渲染表引用 |
| `TWideString` | **不存在** | — | — | 375 类里没有 `TWideString`；只有 `WideString` 值类型和 `TEugBWideString`/`TConstantWideString` 两个类 |
| `TEugBString` | RTTI 有，NDF 无 | — | **0** | 同族的 ANSI string 叶子；本库没实例 |

> `LocalisationConstantes/dico_*` 只是本类 10 个实例的 EXPR 命名空间/字典名常量；它不等于 `LocalisationHash`，也不存任何译文。

---

## 6. 怎么用 / 怎么改

**定位**：这不是单位模块，也不是能挂进 `TUniteAuSolDescriptor.Modules` 的 `TModuleSelector` 目标；没有任何 `*ControllerName`、没有 `_ShortDatabaseName`、没有槽名。**不要**在 `/unit` 的单位页中找它，也不要试图用 `unit_editor.py link` 接它。**但它在 EXPR 有具名导出**：如 `$/GFX/Everything/ModelFile_T34_85M` → `#125016`，这可能是引擎按名查模型路径的入口（未定位调用点）。

**编辑通道现状**：

- `data/editor/project.json` 的 `modules` 中没有本类（grep `TEugBWideString`/`123111` 均 0）→ `unit_editor.py clone-module/set`、`/unit` 对象页当前都操作不到它。
- `core/ndf_explore.py class-objs TEugBWideString` 能确认 2660 个对象，但不显示 `Value` 文本；用核心 reader 自己遍历更可靠（见 §8 片段）。
- 读：`core/ndf.py` 的 `ndf.Value` 对 `T_WIDESTRING` 已解码为 Python `str`（L297–303）；`v.off` 是 UTF-16 载荷起始偏移，`v.length` 是字节数。
- **读 EXPR 名**：按 §4.2 的 (token,oid,count) 树算；`#125016` → `$/GFX/Everything/ModelFile_T34_85M`、`#123111` → `$/GFX/Everything/LocalisationConstantes/dico_lang`。这是“名字”，不是字段引用。
- **克隆**：`core/ndf_build.py` 的 `clone_object(cont, doc, oid)` 原样复制整条对象记录（含 0x08 payload）并扩 OBJE/CHNK/TOPO；`rebuild()` 重算 section/TOC。克隆后：新 id 由 CHNK 计数决定，需改父容器引用（如把克隆的 `TEugBListPBaseClass.Value` 指向新 id）。
- **改文本**：没有现成 setter（`ndf_edit.set_scalar` 只认数值/Bool）。两个途径：
  1. **等长调试**：按 `Value.off` 写 `len(utf16le(new)) == v.length` 的字节（如 `LANG`→`LNGX`）；NDF 压缩容器还要重打包（`ndf_container` 的 dirty/to_bytes，见 `ndf_edit.NdfEditor.to_bytes` 范式）。
  2. **变长**：自行构造一条新对象记录：`class_id 366` + `prop_id 1986` + `type 0x08` + `u32 n` + UTF-16LE bytes + `END_MARK`，加入 OBJE、更新 CHNK/TOPO、rebuild；或 clone 原记录后重写其 payload 并重建容器。**本轮没有做**（只用只读脚本）。
- **要改“显示文本”**：用 `TUniteAuSolDescriptor.NameInMenuToken` 的 LocalisationHash + `.dic`（需要写 12 份语言文件；仓库现有工具不写），或改单位 `TTypeUnitModuleDescriptor.NameInMenuToken`；如果只是内部备用名，改 `TUniteAuSolDescriptor.AliasName`（它自己内联 WideString 值，和本类对象无关）。
- **要改模型**：改 `TResourceMultiMaterialMesh.FileName`（TableStringFile），或通过 `TDepictionDescriptor.MeshDescriptor` 换 mesh。若想改“ModelFile_* 具名注册”的路径（如 `#125016` 的 `Value`），先做 EWS-T6 确认它是否真的被读；不要把它和 mesh.FileName 混为一谈。
- **新增/改名具名常量**：对象、`TRAN` token、`EXPR` 节点三处要同步（`ndf_build` 只管 OBJE/CHNK/TOPO，不管 EXPR）；只 clone 对象不会得到新的可按名查找路径。EXPR 变长要重建，无现成工具。
- **要做实验**：见 §9。任何改 NDF 的测试都要备份、用副本、记录哈希/对象数，先验证能加载。

---

## 7. 坑

1. **别被类名骗成“本地化文本”**：`宽字符串` 只是存储格式；没有 locale/key/hash/.dic。2658 个值全 ASCII，0 个非 ASCII 字符。10 个 UI 值虽在 `LocalisationConstantes/dico_*` 导出下，是**字典名常量**，不是译文。
2. **别把它当资源引用**：`Value` 是内联 WideString 而非 `TableStringFile`；路径带反斜杠且 `GameData:Assets\...`（冒号后无斜杠），与 `TResourceMultiMaterialMesh.FileName` 的 `GameData:/Assets/...` 不同；归一化后 2339/2357 匹配只是文本比较，**0 条 ObjectReference 边**。
3. **不是所有实例都有值**：`#124142`、`#124148` 是 0 属性对象，不是 `Value=""`；它们的 EXPR 导出名（`ModelFile_Soldat_US_Leger_SOLO_Secondary` / `ModelFile_Soldat_Allemand_Leger_SOLO_Secondary`）在、Value 缺。别把它们当空串/模板；别“修好”。
4. **“0 入边”不等于死数据**：2,659/2,660 个实例 0 条 ObjectReference 入边，唯一入边来自同样 0 入边的 `#123348`。但 2,659 个实例在 EXPR 导出树各有一条唯一路径（2,649 `ModelFile_*` + 10 `LocalisationConstantes/dico_*`）；按 TTypeUnitTag 深档的机制，那是对象库按路径查找的键（T-34 就有 `ModelFile_T34_85M` → `#125016`）。很可能被按名消费；具体调用点未定位。
5. **别和 `TConstantWideString` / `AliasName` / `TableString` / `LocalisationHash` 混**：同名字段 `Value`、同为 WideString 但属于不同系统；`TConstantWideString` 是 Evaluable 常量（9 个、有入边），本类是 TEugB 动态值。本库没有 `TWideString` 这个类。
6. **值重复 ≠ 共享对象**：2,368 个不同文本、218 个重复；每个宽字符串对象独立（各有唯一 EXPR 路径）。改一个不影响同文本的其它对象。
7. **TEugB 容器有共享和镜像**：`#125932` dico 15 个 key 全部逐项等于 `TIASkirmishDescriptor.MissionAndUnitList_OnlyForTest`（导出名 `Test_MissionAndUnitList`），共享 102 个 unit wrapper；62 个 pool wrapper 覆盖全部 52 个不同宏池 tuple 再加 8 个。改一个 wrapper 可能同时改多个 dico key；镜像是否被读取未知。
8. **`"Damage"` 不是 Damage 模块的 "Damage"**：全库 373 处 `TableString "Damage"`（如 `DamageModule`）与本对象无关；它只在 `#123348.Value` 的 List[1] 里。`#123348` 的导出名是 `DepictionMaterialTags_Damage`。
9. **10 个 UI/dico 名不是本地化 key**：它们导出为 `$/GFX/Everything/LocalisationConstantes/dico_*`（见 §3.4 映射），是本地化字典名/符号常量；与 EXE 0x156c0b0 的 21 项屏幕名串表同序子集。
10. **EXPR 不是“无关索引”**：全树 15,874 条路径、唯一无碰撞；2,659 个宽字符串有导出，仅 `#123349` 没有。解析法 `(token,oid,child_count)`，不是 ObjectReference 属性边；不要和字段引用混为一谈。
11. **UTF-16LE 不能写成 ASCII/UTF-8**：本库 `n=2×字符数`；改值要同步 n/长度，变长要重建容器。NDF 压缩包还要正确重压（本轮没改）。
12. **新增/改名具名常量**：对象、`TRAN` token、`EXPR` 节点要同步；只 clone 对象或只改 `Value` 不会被按路径找到。EXPR 变长需重建，仓库无现成工具；是否可注册成功未测。

---

## 8. 证据与来源

- **数据**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`）只读全量重算 126,019 对象 / 375 类 / 30,362 STRG。
- **schema**：`data/reports/schema_reference.json:29798–29817`；`core/schema_reference.py:165`（"宽字符串值"）；`core/class_gloss.py:127`（"EUG-B 宽字符串"）；`docs/UNIT_SCHEMA.md:283`。
- **语法/指南**：`docs/NDF_DATA_GRAMMAR.md:35–84`（0x08 WideString 内联、与 0x07/0x1C/0x1D/TRAN 区别）；`docs/UNIT_AUTHORING_GUIDE.md:84–91,393–401`（NameInMenuToken = LocalisationHash + .dic；AliasName 只是备用名）。
- **RTTI**：`archive/shelved/reverse_engineering/re_rtti.txt` L201–206、354–382、409–410、5383–5385、10296、10300–10311、1625、2696（详见 §1.1/§1.3 与 JSON `sources`）。
- **EXPR 导出树**（254,028 B）：按 `archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py:93–116` 的 `(token,oid,child_count)` 三元组递归解析；15,874 条路径全部唯一。本类 2,659 条：2,649 `$/GFX/Everything/ModelFile_*` + 10 `$/GFX/Everything/LocalisationConstantes/dico_*`；`#123349` 无导出。详见 §1.2 / §4.2。机制旁证：`docs/modules/deep/TTypeUnitTag.md:57–68,99–107`（EXPR 路径是对象库按名查找的键，0x55ec40）。
- **EXE**：`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`）只读字符串/xref/局部反汇编：
  - 名称块 `0x154d478–0x154d74c`；`TEugBWideString_CPP` @`0x154d5c0`、`TEugBWideString` @`0x154d5d4`；mutable 块 `0x154dc08–0x154e498`（`TEugBMutableWideString` @`0x154e2d4`）。
  - `re_xrefs.pkl`：`0x194e1c0` → `0x568e8a`、`0x194e1d4` → `0x568e94` / `0x55a1c6`；`0x568e94` 后 `call 0x564370`（`[0x201377c]` 的类注册管理器）。
  - RTTI 名串：`0x19e90d0`（`TEugBWideString`，`.?AV` 前缀在附近）、`0x19e95a0`（`TInScopeMetaClass@TEugBWideString`）、`0x19e95d8`（`TEugBMutableWideString@Eugen`）。
  - UI 屏幕名串表 `0x156c0b0` 起 21 项（见 §3.4）。
  - `ReloadOptionFromEugB` @`0x1a0bbbc`、`SynchroniseFromEugBCallBack` @`0x1a29ac8`、`TClusterOverrideOptionEugB` @`0x15ddfac`/`0x1b258e4`。
  - 未做函数级反汇编；未定位直接读取 `TEugBWideString::Value` 的代码点。
- **同库 AI 上下文**：`docs/modules/deep/TIAStratModuleDescriptor.md:225–241`（`TMacroActionDescriptor_*.PoolModelList` → TPoolModel 计数；另有 TEugBListPBaseClass.Value 107 条）；`docs/modules/deep/TUniteAuSolDescriptor.md:317–343`（TUnitSpawnInfos 上下文）。
- **EXPR 解析法与凭据**：`docs/modules/deep/TTypeUnitTag.md:57–68,99–107`（EXPR 导出树 = 15,874 条路径的按名查找注册表；0x55ec40）；`archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py:93–116`（`visit` 的实际算法）。
- **旧审计**：`archive/shelved/bigmek_data/schema/component_audit.json:723–740`（旧只列 count=2660、prop_count=1、Value 未释义）；`archive/shelved/projects/editor/zh_labels.json:1550`（“宽字符串”）。
- **社区检索（无结果，如实记录）**：`archive/research/WGRD-Mod-Toolkit-src`、`rd_mod-src/development/docs`、`WRG-Patcher-src`、`WGRD-Mod-Manager-src` 对 `EugB`/`WideString`/`PBaseClass`/`TUnitSpawnInfos`/`TPoolModel` 均 **0 命中**；web_search `"TEugBWideString"`、`"TEugBListPBaseClass"`、`Wargame Red Dragon "EugB"` 等无相关公开文档。
- 完整 evidence/sources 列表（每条带行号）在 JSON。

**复现片段**（只读）：

```python
import sys, collections
sys.path.insert(0, 'core')
import ndf
n = ndf.load('data/ndf/everything.ndfbin')
W = n.classes.index('TEugBWideString')          # 366
pid = next(p.id for p in n.properties if p.name == 'Value' and p.class_id == W)   # 1986
objs = [o for o in n.objects if o.class_id == W]
print(len(objs))                                # 2660
vals = [dict(o.props)[pid].value for o in objs if pid in dict(o.props)]
print(len(vals), collections.Counter(v.startswith('GameData:') for v in vals))
# 2658 True:2647 / False:11

# EXPR 导出名（token 文本在 n.trans）
import struct
off, size = n.sections['EXPR']; t = n.data[off:off+size]
exp = {}
def visit(off, prefix):
    tok, oid, cnt = struct.unpack_from('<III', t, off)
    p = prefix + [n.trans[tok]]
    if oid != 0xffffffff and n.classes[n.objects[oid].class_id] == 'TEugBWideString':
        exp[oid] = '/'.join(p)
    for rel in struct.unpack_from('<' + 'I' * cnt, t, off + 12):
        visit(off + 12 + rel, p)
visit(0, [])
print(len(exp), exp.get(125016))   # 2659 $/GFX/Everything/ModelFile_T34_85M
```

> `dict(o.props)` 只是示例（Value 只出现一次）；全量统计以 JSON `data_snapshot` / `field_distributions` 为准。

---

## 9. 实验规格（全部 `not_run`，由 lead 的统一测试通道执行）

| id | 问题 | 做法（简述） | 判读 |
|---|---|---|---|
| `EWS-T1-top-level-sentinel` | 顶层宽字符串会不会被运行时读？ | 备份副本里对 `#123111` 的 `Value` 做等长 UTF-16LE patch（`LANG`→`LNGX`）；启动到主菜单、遍历菜单，查日志哨兵 | 菜单异常/日志命中→被读；完全正常→可能不读（不能证明全没用） |
| `EWS-T2-non-ascii-wide-roundtrip` | WideString 是否支持非 ASCII？ | clone `#123111`，用 0x08 记录写 `Value="测试Тест"`，经 TEugBList 引用，先用 ndf 读回，再启动 | 读回正确且能加载→类型支持 UTF-16；失败→写入格式/引擎限制 |
| `EWS-T3-empty-value-semantics` | 缺 Value 与 `Value=""` 是否同义？ | clone `#124142`（空）与 clone 后写空串的 B；分别挂到克隆的 `#123348.Value` | 同行为→缺省≈空串；A 崩/B 正常→不要补空对象 |
| `EWS-T4-mirror-dico-live` | `#125932` 镜像树是否被 AI 读？ | 改 dico key 1 内层 list 的首个 wrapper（`#125810`→`#125808`），保持 `TIASkirmishDescriptor` 不动；跑固定种子的 AI skirmish | 行为随 dico 变→镜像被读；不变→死数据/仅编辑器 |
| `EWS-T5-path-list-preload` | 2647 条路径是不是预载/注册表？ | 对 `#123134`（`ModelFile_Alvis_Stalwart_ANZ`）做等长路径改坏（`Stolly`→`StolXX`）；启动/进军械库，查缺失资源日志 | 报缺失/加载失败→读取；无反应→旧清单或不读 |
| `EWS-T6-modelfile-t34-lookup` | EXPR 的 `ModelFile_T34_85M` 是否被用于 T-34 模型查找？ | 只改 `#125016` 的 Value 到另一个现有模型路径（按 0x08 重建/rebuild），不改 T-34 的 mesh.FileName/ApparenceModel；开局看 T-34-85M 模型是否变 | 变→ModelFile_* 被按名读；不变→模型仍走 mesh.FileName |

（详细步骤/判读写在 JSON `tests`。**都不涉及实际启动游戏或改 NDF；本轮只是 spec。**）

---

## 10. 开放问题

1. **哪些代码按 EXPR 导出路径读这些常量？** EXPR 给 2,659 个实例各注册一条唯一路径（2,649 `ModelFile_*` + 10 `LocalisationConstantes/dico_*`）；按 TTypeUnitTag 深档的机制（0x55ec40 按路径查对象库 + dynamic_cast），引擎可按名取到它们。但本档没有定位到查询 `ModelFile_*`（含 T-34 的 `ModelFile_T34_85M`）或 `LocalisationConstantes/dico_*` 的调用点，运行时语义未证。
2. **2,647 条路径是做什么的？** 它们的 EXPR 名是 `ModelFile_*`、Value 是 `GameData:Assets\...` 路径：很像“模型文件名 → 路径”的注册表（或供预载/加载/单位浏览查表）。归一化后 2,339/2,357 匹配 mesh FileName（18 个旧名不匹配）。生成器与消费者未定位。
3. **10 个 `LocalisationConstantes/dico_*` 常量**（`dico_lang`→LANG、`dico_unites`→UNITES、…、`dico_briefing`→BRIEFING）：是否是本地化字典的载入名（如 `dico_unites` 对应 `unites.dic`）？为什么恰好这 10 个（EXE 的 21 项屏幕名串表同序子集，跳过 `BG/CREDITS/EVTPOPUP/TECHNO/MAGIC` 等）？用途未证。
4. **两个空对象 `#124142`、`#124148`** 的导出名是 `ModelFile_Soldat_US_Leger_SOLO_Secondary` 与 `ModelFile_Soldat_Allemand_Leger_SOLO_Secondary`，Value 缺失。是空串、缺省、占位还是删除残留？引擎遇到“有名字无值”的 ModelFile 条目时如何处理？
5. **镜像树**：`#125932` 的 15 个 key 与 `TIASkirmishDescriptor.MissionAndUnitList_OnlyForTest` 完全相同（导出名 `Test_MissionAndUnitList`）；运行时读哪个？`OnlyForTest` 是否是测试/开发专用？62 个 pool wrapper ⊃ 52 个不同宏池 tuple（+8）的来源？
6. **TEugB 的 “B” 是什么缩写？** RTTI/EXE 只证明它是 Eugen 的动态值系统，options/save-load/镜头参数等 C++ 类型使用 `TEugBBase`/`TEugBMutable*`；没有源码级语义。
7. **EXPR 已解析**：全树 15,874 条唯一路径，2,659/2,660 个宽字符串有路径（缺 `#123349`），0 路径碰撞。下一步是找查询这些路径的代码/数据，以及确认是否有按名查对象的运行时缓存。
8. **非 ASCII 支持**：类型是 UTF-16LE，但原库值全 ASCII、无写入器；中文/俄文的加载、保存、显示都未验证。
9. 这些对象是否只是编辑器/测试遗留、运行时是否会被裁剪？没有构建配置/日志证据（但 EXPR 的 2,659 条导出说明它们至少被序列化/导出系统登记）。
10. 本地化方向：仓库无 `.dic` 文件；本档的“不本地化”判断基于对象无语言字段、无 hash/TRAN、值全 ASCII（10 个 dico_* 是名字不是译文），不是运行期验证。

---

## 附录 A：代表实例

| id | class / top | 值 | EXPR 导出（`$/GFX/Everything/` 下） | 入边 | 备注 |
|---:|---|---|---|---:|---|
| 123111 | TEugBWideString / top | `LANG` | `LocalisationConstantes/dico_lang` | 0 | 第 1 个 |
| 123112 | top | `INPUT` | `LocalisationConstantes/dico_input` | 0 | dico 名 |
| 123114 | top | `OPTIONS` | `LocalisationConstantes/dico_interface_options` | 0 | dico 名 |
| 123120 | top | `BRIEFING` | `LocalisationConstantes/dico_briefing` | 0 | dico 名最后一个 |
| 123134 | top | `GameData:Assets\3D\Units\ANZ\Stolly\Stolly.Ase2NdfBin` | `ModelFile_Alvis_Stalwart_ANZ` | 0 | 第 1 条路径 |
| 123349 | **非 top** | `Damage` | **无** | **1**（#123348.Value） | 唯一有 ObjectReference 入边；唯一无导出 |
| 123350 | top | `GameData:Assets\3D\Decors\campagne_dynamique\control_tower.Ase2NdfBin` | `ModelFile_Airport_DynCamp` | 0 | Decors |
| 124014 | top | `...NOR\Infanterie\Marinejegeerkommandoen\...bazooka.Ase2NdfBin` | `ModelFile_Marinejegeerkommandoen_Secondary` | 0 | 最长 104 字符 |
| 124142 | top | （无 Value；0 属性） | `ModelFile_Soldat_US_Leger_SOLO_Secondary` | 0 | US Riflemen 序列中；名字在值缺 |
| 124148 | top | （无 Value；0 属性） | `ModelFile_Soldat_Allemand_Leger_SOLO_Secondary` | 0 | URSS MotorStrelki 序列中；名字在值缺 |
| 124162 | top | `...CZ\Avions\Su25_CZ\Su25_CZ.Ase2NDFBin` | `ModelFile_Su25_CZ` | 0 | 唯一 `.Ase2NDFBin` |
| 125784 | top | `...YUG\Zastava_MKSk\Zastava_MKSk.Ase2NdfBin` | `ModelFile_Zastava_MKSk` | 0 | 最大 id |
| 123348 | TEugBListPBaseClass / top | `List[1] → #123349` | `DepictionMaterialTags_Damage` | 0 | 唯一 ObjectReference 入边的源；有导出，0 字段入边 |

## 附录 B：归一化后仍找不到 `TResourceMultiMaterialMesh.FileName` 的 18 条

（原样大小写；全部只出现 1 次）

- `GameData:Assets\3D\Units\Ammo\Armes\G3A3ZF.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\ITA\FOLGORE_RR\FOLGORE_RR.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\ITA\M12\M12.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\ITA\M18_RR\M18_RR.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\ITA\T148\T148.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\SA\B_10\B_10.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\SA\Denel_FT5\Denel_FT5.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\SA\Denel_NTW_20\Denel_NTW_20.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\SA\HK21\HK21.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\SA\Milkor_Y2\Milkor_Y2.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\SA\RO_107_Inflict\RO_107_Inflict.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\SA\Vektor_Mini_SS\Vektor_Mini_SS.Ase2NdfBin`
- `GameData:Assets\3D\Units\Ammo\Armes\SA\Vektor_SS_77\Vektor_SS_77.Ase2NdfBin`
- `GameData:Assets\3D\Units\Common\BG\OTAN\NOR_Mec_12brigade\M113A1_MID.Ase2NdfBin`
- `GameData:Assets\3D\Units\Common\BG\OTAN\UK_Mar_3commandobrigade\FV107_Scimitar_MID.Ase2NdfBin`
- `GameData:Assets\3D\Units\Common\BG\PACTE\URSS_Arm_227tankrgt\T-72A_MID.Ase2NdfBin`
- `GameData:Assets\3D\Units\POL\BRDM2_Konkurs\BRDM-2_Konkurs.Ase2NdfBin`
- `GameData:Assets\3D\Units\POL\WZ_77_Dana\152mm_SpGH_Dana.Ase2NdfBin`

## 附录 C：重复次数最多的 12 个值

| 次数 | 值 |
|---:|---|
| 9 | `GameData:Assets\3D\Units\ITA\Infanterie\FANTARIA\FANTARIA.Ase2NdfBin` |
| 9 | `GameData:Assets\3D\Units\SA\Infanterie\Bokkop\Bokkop.Ase2NdfBin` |
| 8 | `GameData:Assets\3D\Units\US\Infanterie\Riflemen\Riflemen.Ase2NdfBin` |
| 7 | `GameData:Assets\3D\Units\RDA\Infanterie\Schutzen\Schutzen.Ase2NdfBin` |
| 6 | `GameData:Assets\3D\Units\URSS\Infanterie\MotorStrelki\MotorStrelki.Ase2NdfBin` |
| 5 | `GameData:Assets\3D\Units\CHI\Infanterie\Hong_Ying_5A\Hong_Ying_5A.Ase2NdfBin` |
| 5 | `GameData:Assets\3D\Units\POL\Infanterie\Desantowa\Desantowa.Ase2NdfBin` |
| 5 | `GameData:Assets\3D\Units\JAP\Infanterie\JSDF_Riflemen\JSDF_Riflemen.Ase2NdfBin` |
| 5 | `GameData:Assets\3D\Units\US\M2_Bradley_IFV\M2_Bradley_IFV.Ase2NdfBin` |
| 4 | `GameData:Assets\3D\Units\CHI\Infanterie\Zhanshi\Zhanshi_75.Ase2NdfBin` |
| 4 | `GameData:Assets\3D\Units\US\M727_I_Hawk\M727_I_Hawk.Ase2NdfBin` |
| 3 | `GameData:Assets\3D\Units\US\Helicos\CH-47B_Chinook\CH-47B_Chinook.Ase2NdfBin` |

## 附录 D：10 个 LocalisationConstantes/dico_* 导出

| id | EXPR 导出路径 | Value |
|---:|---|---|
| 123111 | `$/GFX/Everything/LocalisationConstantes/dico_lang` | `LANG` |
| 123112 | `$/GFX/Everything/LocalisationConstantes/dico_input` | `INPUT` |
| 123113 | `$/GFX/Everything/LocalisationConstantes/dico_interface_outgame` | `OUTGAME` |
| 123114 | `$/GFX/Everything/LocalisationConstantes/dico_interface_options` | `OPTIONS` |
| 123115 | `$/GFX/Everything/LocalisationConstantes/dico_interface_ingame` | `INGAME` |
| 123116 | `$/GFX/Everything/LocalisationConstantes/dico_trophies` | `TROPHIES` |
| 123117 | `$/GFX/Everything/LocalisationConstantes/dico_unites` | `UNITES` |
| 123118 | `$/GFX/Everything/LocalisationConstantes/dico_maps` | `MAPS` |
| 123119 | `$/GFX/Everything/LocalisationConstantes/dico_tutorial` | `TUTO` |
| 123120 | `$/GFX/Everything/LocalisationConstantes/dico_briefing` | `BRIEFING` |

---

*本文件与同名 JSON 同源；所有数字由 `data/ndf/everything.ndfbin` 只读重算，未启动游戏、未改任何 NDF/EXE 文件。*
