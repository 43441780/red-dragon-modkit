# TTypeUnitTag — 旧 Wargame 单位类型标签（深度档案）

> 状态：**needs_test**（计数 / 序列化位置 / EXE 静态证据 = 确定；玩法语义 = 推测）· 置信度：**推测**  
> 数据基准：`data/ndf/everything.ndfbin`（375 类 / 1,996 属性 / 126,019 对象，Build 131544），全部计数本轮重算。  
> 机器可读版：[TTypeUnitTag.json](../../../data/modules/deep/TTypeUnitTag.json) · 作者 deep-typeunittag · 2026-12-21

## 1. 一句话 & 它做什么

**`TTypeUnitTag` 是 11 个只有 `DebugTagName`（纯文本）和 `DescriptorId`（0x1A，16 字节）的顶层旧 Wargame 单位类型标签；NDF 里没有一条 ObjectReference 指向/出自它，但 11/11 都在 TOPO 和 EXPR 导出树里（`$/GFX/Everything/UnitTag_<名>`），而且 EXE 仍有按 8 项固定名字表拼出该导出路径、再 `dynamic_cast<TTypeUnitTag*>` 的查找函数。** 所以旧结论“全库 0 引用 = 引擎不用”要一分为二：**NDF 数据边确实为 0，但对象仍是被注册、可被引擎代码按名解析的活资源**；实际影响什么玩法尚未实测。

```text
EXE 0xa90a70(enum i)                   ← 经 thunk 0xa90a60，有 7 个调用点（实参 1/2/3/7 或变量）
  i = 0..7 → 8 项名字表 [0x2036658]
        Standard  Marine  Para  Airborne  Airport  Harbor  Carrier  Air
  → "$/GFX/Everything/UnitTag_" + name        （前缀 ASCII @0x19a7c74）
  → 对象库查找 → dynamic_cast<TTypeUnitTag*>（RTTI 0x01EACE28）
  → 命中对象：TTypeUnitTag #113392  DebugTagName="Airborne"
                                   DescriptorId=0000000000000000 0a000000 eb030000
```

- **不是模块**：没有 `ControllerName`、`ClassNameForDebug`、`_ShortDatabaseName`，不在任何单位 `Modules` 槽里；11 个对象彼此独立、不互相引用。
- **NDF 引用 0 条**：对 126,019 个对象所有属性值（含 List / MapList / Map 递归）做 ObjectReference 扫描，入边 0、出边 0；把值当字节再扫，11 个 DescriptorId 各只命中自己的字段 1 次，11 个 object id 各只在 TOPO、EXPR 再出现 1 次。对照：`#28609` 有 1 条、`#102864` 有 360 条，扫描有效。
- **仍有引擎侧接线**：EXE 保留类 `TTypeUnitTag` 的 RTTI、类注册（对象大小 0x1c=28 B）、`DebugTagName` 属性注册、`eset<TTypeUnitTag*>` / `evector<TTypeUnitTag*>` / `evector<EugPair<TTypeUnitTag*,I>>` / `TVectorWithInSituStorage<TTypeUnitTag*,4>` 等容器模板，以及 §5 的路径解析器。
- **不是牌组特化**：与 `UnitTypeTokens`（6 个实际出现的 LocalisationHash）和 `Filters[3]`（7 个，含只在 Filters 里出现的 Naval）没有值交集；“Airborne / Marine / Naval”只是与特化名字撞词。11 个标签是另一套旧的纯文本调试名。
- **历史定位**：旧 Wargame 式的单位类型标签枚举（Standard / Marine / Para / Airborne / Airport / Harbor / Carrier / Air 这 8 个仍是 EXE 硬编码名字；另有 3 个 `Naval`、`Air_Airport`、`Air_Carrier` 不在表里）。EXE 里还有旧技术条件类附近残留的 `FilterUnitTag` 字段名（这些类不在当前 NDF）。

## 2. 两个声明属性（全部）

| 属性 | 声明 / 实际 wire 类型 | 填充 | 含义 / 实测 |
|---|---|---|---|
| **`DescriptorId`** | `DescriptorId`，wire type **0x1A / 16 字节**（`schema_reference` 写 `DescriptorId(u64)` 是误标） | 11 / 11 | 引擎唯一 16 字节标识。11 个是手写序列：`8×00` + `u32 10` + `u32 1000..1010`（Air→Standard 递增）；不是随机 hash。全库 6,958 个带此字段的对象有 6,958 个不同值，无重复。该 16 字节在 NDF 中只命中自身 1 次，在 EXE 中 0 命中。 |
| **`DebugTagName`** | TableString（纯文本，非 LocalisationHash、非 TRAN） | 11 / 11 | `Air, Air_Airport, Air_Carrier, Airborne, Airport, Carrier, Harbor, Marine, Naval, Para, Standard`。字符串表索引 29379–29389，每个索引全库只被自己的该字段使用 1 次（无同文本第二份）。其中 8 个与 EXE 8 项名字表一致；`Naval`、`Air_Airport`、`Air_Carrier` 不在表里。 |

> 两个字段都是内联标量，没有任何 ObjectReference；类里没有第三个属性，也没有未声明属性。  
> `DescriptorId` 不能当 u64：`ndf.py` 里 0x1A 走 raw 16 字节读取（16 字节 payload），不是 8 字节整数。

## 3. 11 实例全表

| #id | DebugTagName | 串 idx | DescriptorId（hex，16 B） | 末 u32 | EXPR 导出路径 |
|---:|---|---:|---|---:|---|
| `#113389` | `Air` | 29379 | `0000000000000000 0a000000 e8030000` | 1000 | `$/GFX/Everything/UnitTag_Air` |
| `#113390` | `Air_Airport` | 29380 | `0000000000000000 0a000000 e9030000` | 1001 | `$/GFX/Everything/UnitTag_Air_Airport` |
| `#113391` | `Air_Carrier` | 29381 | `0000000000000000 0a000000 ea030000` | 1002 | `$/GFX/Everything/UnitTag_Air_Carrier` |
| `#113392` | `Airborne` | 29382 | `0000000000000000 0a000000 eb030000` | 1003 | `$/GFX/Everything/UnitTag_Airborne` |
| `#113393` | `Airport` | 29383 | `0000000000000000 0a000000 ec030000` | 1004 | `$/GFX/Everything/UnitTag_Airport` |
| `#113394` | `Carrier` | 29384 | `0000000000000000 0a000000 ed030000` | 1005 | `$/GFX/Everything/UnitTag_Carrier` |
| `#113395` | `Harbor` | 29385 | `0000000000000000 0a000000 ee030000` | 1006 | `$/GFX/Everything/UnitTag_Harbor` |
| `#113396` | `Marine` | 29386 | `0000000000000000 0a000000 ef030000` | 1007 | `$/GFX/Everything/UnitTag_Marine` |
| `#113397` | `Naval` | 29387 | `0000000000000000 0a000000 f0030000` | 1008 | `$/GFX/Everything/UnitTag_Naval` |
| `#113398` | `Para` | 29388 | `0000000000000000 0a000000 f1030000` | 1009 | `$/GFX/Everything/UnitTag_Para` |
| `#113399` | `Standard` | 29389 | `0000000000000000 0a000000 f2030000` | 1010 | `$/GFX/Everything/UnitTag_Standard` |

- 11 个 id 连续；在 OBJE 里紧跟 `#113388 TConstantFloat`，后面是 `#113400 Unit_HEMTT_E3`（`Descriptor_Unit_HEMTT_E3`）。像一批追加对象（推测）。
- 把 DescriptorId 当前 16 字节当 GUID 文本（`data1-data2-data3-data4`）读：Air = `00000000-0000-0000-000a-0000000003e8`，Standard = `…-0000000003f2`。前 12 字节是固定前缀，只有最后 4 字节递增。
- 11 个对象全 `top=True`，无 `ClassNameForDebug`；在对象页里只能显示 id / DebugTagName。

## 4. 序列化位置：TOPO、EXPR、0 条引用

| 位置 | 实测 |
|---|---|
| TOPO（顶层/根对象集合） | 共 **30,258** 个对象号；11 个 tag 各出现 **1 次**（11/11 `top=True`）。 |
| EXPR（导出树；token/oid/count 三元组递归） | 共 **15,874** 条导出路径；11 个 tag 各唯一一条 `$/GFX/Everything/UnitTag_<DebugTagName>`；路径无重复。解析方法同 `rd_mod .../audit_j20_native.py:93-116`。 |
| ObjectReference 边 | 入边 **0**、出边 **0**（全库 126,019 对象、全嵌套）。 |
| DescriptorId 原字节（16 B） | 解压 NDF 全文件扫描：每个 tag 只命中自身 `DescriptorId` 字段 **1 次**（=它自己）。EXE 中 0 命中。 |
| object id（u32 LE） | 每个 tag 在自身对象之外只再命中 **2 次**：TOPO 1 次、EXPR 1 次。 |
| 同名 / 相似项 | 375 类里含 Tag 的只有 `TAdditionalMaterialTags`、`TTypeUnitTag`；属性名含 Tag 的只有 `AdditionalMaterialTags, DebugTagName, EffectTag, LevelBuildHierarchyTag, Tag, TagIndex, Tags`；没有第二个 UnitTag 类或字段。 |

> 旧浅层 `05-identity-logic.md` 的“全库 ObjectReference 0 入边/0 出边；DescriptorId 只在自身命中”数据核实无误；**但它漏掉了 TOPO 和 EXPR 登记**。TOPO/EXPR 不是 ObjectReference，却说明引擎序列化层认识并导出这 11 个对象（下面 §5 的 EXE 查找正依赖 EXPR 路径）。

## 5. EXE 证据（WarGame3.exe，静态只读）

二进制：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B，PE32，imagebase 0x400000，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`（与 TDebugModuleDescriptor 档案同一 build）。**未启动游戏**。

### 5.1 RTTI：类仍存在，内存里有多种 TTypeUnitTag* 容器

`archive/shelved/reverse_engineering/re_rtti.txt`：

| 行 | RTTI 项 | 含义 |
|---:|---|---|
| 6890 | `.?AVTTypeUnitTag@IA@Eugen@@` @0x01EACE28 | 类本体 |
| 7830 | `TProperty<TEugString, TTypeUnitTag>` @0x01ECC580 | 类里有一个 **字符串属性** 访问器（对应 `DebugTagName`） |
| 7785 / 7845 | `eset<TTypeUnitTag*>` 的 traits / ReadWriteField | 某处有 **tag 指针的集合** 字段 |
| 7502 / 7546 | `evector<TTypeUnitTag*>` traits / ReadWriteField | 某处有 tag 指针向量 |
| 7503–7506 / 7547 | `evector<EugPair<TTypeUnitTag*, I>>` 及 Pair traits / ReadWriteField | 某处有 **(tag*, uint) 对** 的向量（像 tag→计数/权重） |
| 6870 / 6936 | `TVectorWithInSituStorage<const TTypeUnitTag*, 4>` 的 traits / ReadWriteField | 某处有 **内联 4 项的 tag 指针向量** |
| 7710–7716 / 7763–7764 | `refptr<TTypeUnitTag>`、`refptr<const TTypeUnitTag>` traits / ReadWriteField | 某处有单个 tag 的引用字段 |

> 这些只是**类型模板**：证明引擎编译进了这些内存结构，不再证明当前 NDF 有值（数据侧仍是 0 条边）。具体哪个类/字段持有它们未逐个对上，见 open questions。  
> 旧浅层引过的 `TVectorWithInSituStorage<PBVTTypeUnitTag,4>` 只是其中一条；本轮补到 `eset`、`evector`、`EugPair`、`refptr`、`TProperty<TEugString>` 与 `TTypeUnitTag` 类本体。

### 5.2 类注册 & 属性注册

| 项 | 证据 |
|---|---|
| 类名 | ASCII `TTypeUnitTag` @0x19b6f28；唯一 xref 在 0xb94953 `push 0x19b6f28`，调用类工厂注册（push size **0x1c=28** B、构造 0xb965d0、注册表全局 0x204a3fc）。构造器写 vptr=0x19b5764。 |
| 属性名 | ASCII `DebugTagName` @0x19b49a8；xrefs 0xb987f7 与 0xb80adb。0xb987f7 处分配 0x30 B 字段描述符、vtable=0x19b7164（属性注册）。另一处 0xb80adb 附近有 `TTeamFilterDescriptor` 等旧名字，归属未深究。 |
| 含义 | 类在反射系统里是**可实例化、可反序列化**的；这不是只留在字符串表里的名字。 |

### 5.3 按导出路径查 TTypeUnitTag：0xa90a70

手工 capstone 反汇编（0xa90a70 起；调用入口 0xa90a60 thunk，先 `mov ecx, [0x20366cc]`）：

1. `[0x2036658]` 是 **8 项 char\* 名字表** 的指针；按参数 `ebx` 取 `names[ebx]`。
2. 用 `$/GFX/Everything/UnitTag_`（ASCII @0x19a7c74，xref 0xa90b27）+ `name` 拼字符串（0x4d9320）。
3. 在对象库（全局 0x2013774）里查这个导出路径（0x55ec40）。
4. `dynamic_cast<TTypeUnitTag*>`（push 0x1EACE20 / RTTI 0x01EACE28 一带），再按参数写 hash 缓存。

**8 项名字表**（0x4a45d3–0x4a4669 的静态初始化器建到 0x2036650，`0x2036658` 为元素指针）：

| index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| name | Standard | Marine | Para | Airborne | Airport | Harbor | Carrier | Air |
| 对应 tag | `#113399` | `#113396` | `#113398` | `#113392` | `#113393` | `#113395` | `#113394` | `#113389` |

> 另有第二份完全相同的 8 项表 @0x202dce8（初始化器 0x495300 起）。  
> **`Naval`、`Air_Airport`、`Air_Carrier` 不在这张表里**，所以它们没有这条查找入口——是否还有别的入口未知。

**7 个调用点（都调 thunk 0xa90a60）**：

| 调用点 VA | 传入的 tag 序号 | 对应标签 |
|---|---:|---|
| 0xd56a3c | 3 | Airborne |
| 0xd6363f | 3 | Airborne |
| 0xd71a73 | `[ebp+8]` | 变量（运行期参数） |
| 0xd71cbb | `[ebp+8]` | 变量（运行期参数） |
| 0xd8185d | 7 | Air |
| 0xd88520 | 2 | Para |
| 0xd88561 | 1 | Marine |

> 只看到常量 1/2/3/7 的调用点；没有 0(Standard)、4(Airport)、5(Harbor)、6(Carrier) 的直接调用点。  
> 调用者函数名、玩法含义未追；这 7 条是**静态代码证据**，不等于“这些标签在每一局里都生效”。

### 5.4 旧痕迹

- ASCII `FilterUnitTag` @0x19b4db8，紧邻 `TTechnoActionLaunchUnitEffectInTeam` / `TTechnoActionRaiseTag` / `TTechnoConditionTagRaised` 等类名；这些类**不在当前 NDF 的 375 类里**。像旧引擎里“用 TTypeUnitTag 做过滤条件”的字段名遗产（推测）。
- EXE 里的 8 个 enum 名（Standard, Marine, Para, Airborne, Airport, Harbor, Carrier, Air）是共享词表；**未证明** 8 项表所属枚举的声明名（不要直接叫它 `TTypeUnit::Type`——NDF 的 `TypeUnitValue` 有 33 种值，不是这 8 项）。

## 6. 和 UnitTypeTokens / Filters / TypeUnitValue 的关系

**结论：没有数据关系，是两套独立系统。** 逐项核对：

| 系统 | 本体 | 值（实测） | 与 TTypeUnitTag 的关系 |
|---|---|---|---|
| `UnitTypeTokens` | `TUniteAuSolDescriptor`×2,176 + `TUniteDescriptor`×23（2,199 件，8,779 项） | LocalisationHash，6 个不同：`976660035166` Motorized、`976660060122` Support、`62506242455587` Marine、`62506242979595` Airborne、`4000399303472732` Armored、`4000399501350027` Mechanized；出现次数 1722 / 1641 / 997 / 1222 / 1549 / 1648 | 无交集。Token 是 64-bit hash，tag 是 16 B DescriptorId + 纯文本。 |
| `Filters[3]`（`TTypeUnitModuleDescriptor.Filters` 的 map key=3） | 2,163 个有 Filters 的 TypeUnit 主件 | 7 个 LocalisationHash = 上面 6 个 + `62506243794138` **Naval**（只出现在 77 件 Filters[3]，`UnitTypeTokens` 全库 0 Naval） | 无交集。旧的“7 个特化 token”实际是 filters 的并集；UnitTypeTokens 本身只出现 6 个。 |
| `TypeUnitValue` + `TypeUnitHintToken` | 4,457 个 TTypeUnitModuleDescriptor（2,830 有 TypeUnitValue） | 33 种整数，1..37（缺 5/13/18/28）；T-34=4，hint hash `935153265904` = Cavalry Tank | 无交集。这是现行“单位职能”分类，与 11 个 tag 无关。 |
| `TEnumUnitTypeForPool` #125806 | 1 个对象 | `Values` 是 70 个 TableString（DEFAULT, ADATSveh, …, Supply…） | 无关的“池类别”枚举，不是 UnitTag。 |

- 社区 & 仓库文档的现行做法：WGRD Mod Toolkit `parameters/decks.md` 明说 **Specialization tags (`UnitTypeTokens`) = deck-type eligibility**；`units.md` 的卡面标签用 `TypeUnitValue`/`Training`。这两份文档和 TK3600 的 “TTypeUnit filter related” 速查（map 1..4 讲 unit types / categories / spec decks / misc）**都没有提到 TTypeUnitTag**。
- 想让单位进入某类牌组 / 显示某职能，改 `UnitTypeTokens` + `Filters[3]`、`TypeUnitValue` + `TypeUnitHintToken`，不要碰本类。

## 7. 在编辑器 / 拼装里怎么用

1. **不要把它当模块**：它不在任何 `Modules` 槽；没有 `ControllerName`，不是 TModuleSelector 的目标；不要往 `Modules` 里加，不要为它造 selector。
2. **没有 NDF 引用入口**：两个声明字段都是内联值。不要给 `TTypeUnitModuleDescriptor`、`TUniteAuSolDescriptor` 等强加一个 `UnitTypeTags` 字段——全库没有这种字段/值。
3. **要分类 / 筛选请走现行系统**：`TypeUnitValue` + `TypeUnitHintToken`（职能）、`unit.UnitTypeTokens` + `TTypeUnitModuleDescriptor.Filters[3]`（牌组特化）、`Filters[1]`/`Filters[4]`（悬停/杂项）、`ProductionYear` + `Filters[2]`（年代）。
4. **它唯一的“引擎侧入口”是固定名字的导出路径**（§5.3）：`$/GFX/Everything/UnitTag_<8 项表里的名字>` + 对象库 + dynamic_cast。8 项表硬编码，克隆新标签没有已知入口；`Naval`/`Air_Airport`/`Air_Carrier` 也没有。
5. **若只是整理/研究**：可读 `DebugTagName` 当标签名显示；不要改 `DescriptorId`（全局身份，6,958/6,958 唯一）。真要改，先备份 `everything.ndfbin`，再按 §9 做对照；改 `DebugTagName` 不等于改 EXE 路径（路径取 EXPR 名，不取本字段）。
6. 工具里若出现“类型标签”select，建议按**只读遗留表**展示（就像旧 05 档案的定位），但别再说“没引擎代码”——§5 已证有查找器。

## 8. 坑

- **“0 引用”≠“无声无息”**：NDF 0 边是事实；TOPO/EXPR 登记 + EXE 按名查找 + 7 个调用点也是真的。删这 11 个导出对象或改其 EXPR 路径，可能让某些旧逻辑拿到空指针（未测）。
- **别把标签名撞词当成牌组特化**：`Airborne`/`Marine`/`Naval` 同样出现在 UnitTypeTokens 体系（LocalisationHash 数值）。它们不是同一个东西，值域也不相交。
- **DescriptorId 类型**：0x1A，16 字节；不是 u64、不是 LocalisationHash、不是 ObjectReference。11 个是“零×8 + 10 + 1000..1010”的手写枚举，不要拿 hash 规则去解释。
- **不要复制 DescriptorId**：全库该字段 6,958/6,958 唯一；克隆 tag 必须给新 16 字节 ID（并处理 TOPO/EXPR）。
- **DebugTagName 不是本地化显示名**：它是纯 TableString；没有 `.dic` / LocalisationHash，玩家界面看不到。改它不会改 EXE 查找名字。
- **8 项表只覆盖 8 个**：Naval / Air_Airport / Air_Carrier 没有通过 0xa90a70 的入口；别假设对它们做改动有同样效果。
- **EXE 地址会随版本变**：以上是当前安装 build（SHA-256 FE70…ECDE，与 131544 数据配套）的偏移；换补丁/平台要重找。
- **旧浅层 05 的结论要修正**：`05-identity-logic.md` 说“全库 0 入边/0 出边，推测旧标签系统 / 未迁移数据；不要用”在数据层正确，但它漏了 TOPO/EXPR 和 EXE 查找器；别把它作为“已被引擎抛弃”的证据。
- **别把 `TTypeUnitTag` 与 `TTypeUnitModuleDescriptor` 的 RTTI `eset<TTypeUnitTag*>` 自动对号入座**：那个容器在哪个类哪个字段（描述符？运行时 module？）尚未解；NDF 的 TTypeUnitModuleDescriptor 声明字段里也没有 tag 集合。

## 9. 实验规格（全部 `not_run`，本轮未启动游戏）

| id | 改法 | 看什么 / 判读 |
|---|---|---|
| **TUT-T1** | 只把 `#113392` 的 `DebugTagName` 从 `Airborne` 改成 `Airborne_X`；EXPR 路径仍是 `$/GFX/Everything/UnitTag_Airborne`；其余不动（可再做 `#113398 Para → Para_X`）。 | 载入含空降兵/陆战队/伞兵的战斗或牌组，看是否照常进入、空降/运输/筛选是否变化、是否报错。全照常 → DebugTagName 仅调试；有变化 → 该字段被消费。 |
| **TUT-T2** | 只改 EXPR：把 `#113392` 的 `$/GFX/Everything/UnitTag_Airborne` 改成 `…UnitTag_Airborne_X`（DebugTagName 不动）；另做删节点的组。 | 检验 0xa90a70 的路径是否真被用。路径 miss → 查找失败；若 Airborne 的 2 个常量调用点参与真实逻辑，应出现可观察变化；若无变化，只说明常用玩法未触发这些调用点。 |
| **TUT-T3** | 只把 `#113392` 的 16 B DescriptorId 改为新的随机唯一值；另做一组把它改成与 `#113389` 相同。 | 普通行为应不变（路径按名找）；若异常或重 ID 被拒 → DescriptorId 参与加载身份检查。 |
| **TUT-T4** | 克隆 `#113392` 为新 TTypeUnitTag（DebugTagName=`Airborne_X`，新 DescriptorId），加入 TOPO 并在 EXPR 加 `$/GFX/Everything/UnitTag_Airborne_X`；看有没有 UI/筛选/调试列表出现新标签、或引擎报错。 | 预期无入口（8 项名字表硬编码），新标签不会出现在任何单位筛选；若出现 → 还有按 `UnitTag_` 前缀发现的其他活代码。 |

> 所有实验都需要先备份原版 `everything.ndfbin`，最好在独立 mod 副本里做；改 EXPR/TOPO 或克隆对象需重建对象/树，不能只做同尺寸 scalar 补丁。**不要在没有备份的情况下**改 `DescriptorId` 或 EXPR 路径。

## 10. 未知（open questions）

1. **7 个调用点是什么逻辑**：常量 3(Airborne)×2、2(Para)、7(Air)、1(Marine) 与 2 个变量参数，分别对应哪些玩法/校验？未见 0/4/5/6 的直接调用。调用者函数名未追（无反编译符号）。
2. **8 项枚举的声明名**：这张名字表属于哪个 enum/类型？不要直接套 `TTypeUnit::Type`——NDF 的 `TypeUnitValue` 有 33 种值，与这 8 项不是一套。
3. **`Naval` / `Air_Airport` / `Air_Carrier`**：8 项表里查不到；有其它入口、只给编辑器、还是纯遗留？未知。
4. **运行期实际效果**：静态只证到“有路径查找 + dynamic_cast + 7 个调用点”；影响战斗/牌组/显示哪一块，需 TUT-T2/T3。
5. **RTTI 容器的归属**：`eset<TTypeUnitTag*>`、`evector<TTypeUnitTag*>`、`evector<EugPair<TTypeUnitTag*,I>>`、`TVectorWithInSituStorage<const TTypeUnitTag*,4>`、`refptr<TTypeUnitTag>` 各是哪个类的字段、是否还活？未逐个对应。
6. **旧类/旧字段**：`FilterUnitTag` 附近的 `TTechnoActionLaunchUnitEffectInTeam` / `TTechnoActionRaiseTag` / `TTechnoConditionTagRaised` 不在当前 375 类里；是否曾与这 11 个 tag 对接（老 Wargame 遗产）未证。
7. **DescriptorId / DebugTagName 的真实作用**：改它们会不会破坏加载/缓存？是否只是调试名？需 TUT-T1/T3。
8. **加载是否真的实例化全部 11 个**：11/11 在 TOPO/EXPR 是确定；引擎启动时是否都注册进对象库未直接观测（静态推理）。

## 11. 主要证据与来源

- 数据：`data/ndf/everything.ndfbin` 全库重算（375 类 / 1,996 属性 / 126,019 对象）；`data/reports/schema_reference.json` → TTypeUnitTag；`data/reports/schema_classes.json`。
- 文档：`docs/modules/05-identity-logic.md` §TTypeUnitTag（旧浅层；计数核实、EXE 结论修正）；`00-overview.md`；`NDF_DATA_GRAMMAR.md` §4.1（DescriptorId 0x1A 16 字节）；`UNIT_SCHEMA.md` 行 398；`UNIT_AUTHORING_GUIDE.md` §3.1（DescriptorId 不要改）；`docs/modules/deep/TTypeUnitModuleDescriptor.md`（Filters/UnitTypeTokens 全表、eset<TTypeUnitTag*> RTTI 出处）。
- 社区/仓库：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/decks.md`；`…/units.md`；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:119`；`archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py:93-116`（EXPR 解析方法）；[TK3600's cheat sheets](https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（查过：TypeUnit filter 只讲 UnitTypeTokens + Filters 4 轴，无 TTypeUnitTag）。
- EXE：`archive/shelved/reverse_engineering/re_rtti.txt` 行 6870–6875, 6890, 6936, 7502–7506, 7546–7547, 7710–7716, 7763–7764, 7785, 7830, 7845；`re_xrefs.pkl` 参考；WarGame3.exe 本机安装（SHA-256 FE70…ECDE）用 capstone 直接复核类/属性注册、8 项名字表、0xa90a70 路径查找与 7 个调用点。
- 检索：web_search 关键词 `TTypeUnitTag`、`DebugTagName`、`UnitTag_Air`、`Wargame unit tag NDF` —— 没有直接命中的社区资料；本地 grep（含 EXE 字符串 / RTTI）见上。
