# TEugBBoolean — EUG-B 布尔（深度档案）

> 状态：`needs_test` · 置信：结构/计数 **确定**，语义 **仅名字证据（EnableHelpF1）** · 作者：`deep-eugbboolean` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / 126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json` + `archive/shelved/reverse_engineering/re_rtti.txt` + `data/orig/WarGame3.exe.orig` 只读名串。
> **没有启动游戏、没有改 NDF；`tests` 全部是 `not_run` 的实验规格。** 同源 JSON：`data/modules/deep/TEugBBoolean.json`（字段/数组更全）。

---

## 0. 一句话

**TEugB* 动态值家族的布尔叶子：class_id 371，唯一声明属性 `Value:Bool`，唯一实例 `#125788=True`。它是 top-level，唯一 EXPR 名 `$/GFX/Everything/EnableHelpF1`（TRAN token 13364）；0 入边、0 出边，不在 T-34 闭包。名字直读是「启用 F1 帮助」的全局开关，True=开启；但消费者未定位，F1 也可能指 FlareHelp 快捷信号，所以只能当名字证据。**

| 指标 | 值 |
|---|---:|
| class_id / 唯一声明属性 | **371** / `Value`（prop_id **1991**） |
| 实例数 / 排序位置 | **1** / 372（375 类中，按 -实例数、class_id 排序；144 类并列 1 实例） |
| 有值 / 无值 | **1 / 0**（fill 100%） |
| top-level / 非 top | **1 / 0** |
| EXPR 导出 | **1** → `$/GFX/Everything/EnableHelpF1` |
| Value | `True`（0x01，1 字节） |
| 出边 / 入边 | **0** / **0** |
| 非 TEugB 入边 | **0** |
| T-34 闭包 | 295 个对象 / 107 个类，**TEugB* = 0** |
| 家族 | TEugB* 6 类 **2,882** 个对象；top-level = EXPR = **2,846** |

---

## 1. 它是什么

### 1.1 TEugB* 家族与类号

`TEugBBoolean` 的 RTTI 名是 `.?AVTEugBBoolean@Eugen@@`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L356），与 `TEugBBase`（L354）、`TEugBInteger`、`TEugBFloat`、`TEugBWideString`、`TEugBListPBaseClass`、`TEugBDicoPBaseClass` 等同属 Eugen 的 TEugB* 动态值（variant / 全局动态值）家族。RTTI 里同族共 28 个 TEugB* 类名，另有 `TEugBMutable*` 可变变体与 `TInScopeMetaClass<TEugBBoolean>`（L399）/`TEugBMutableBoolean`（L400）。

实际在 `everything.ndfbin` 中实例化的只有 6 类 / **2,882** 个对象：

| 类 | class_id | prop_id | 实例 | top-level | EXPR 导出 |
|---|---:|---:|---:|---:|---:|
| TEugBWideString | 366 | 1986 | 2660 | 2659 | 2659 |
| TEugBInteger | 367 | 1987 | 30 | 17 | 17 |
| TEugBFloat | 369 | 1989 | 3 | 1 | 1 |
| TEugBListPBaseClass | 370 | 1990 | 187 | 167 | 167 |
| **TEugBBoolean** | **371** | **1991** | **1** | **1** | **1** |
| TEugBDicoPBaseClass | 374 | 1995 | 1 | 1 | 1 |
| **合计** | | | **2882** | **2846** | **2846** |

- 类号 366–374 之间夹着 3 个**非** TEugB 的枚举单例：`TEnumResourceList`(368)、`TEnumAlertMessageType`(372)、`TEnumUnitTypeForPool`(373)。
- 全家族 **top-level 数 = EXPR 导出数 = 2,846**（每个 top-level 恰有一条导出，非 top 无导出）；本类 1=1。
- 本类是 TEugB* 家族里**唯一实例化的布尔叶子**，也是全库仅有的两个声明 `Value:Bool` 的类之一（另一个是 TConstantBool）。
- RTTI traits 有 `TPropertyTraits<refptr<TEugBBoolean>>`（L2647–2650）、`TPropertyFastAndDumbReadWriteField<refptr<TEugBBoolean>>`（L2698）；mutable 变体 `TEugBMutableBoolean` 见 L562–565/616。选项/存档 RTTI 里的 `TProperty<refptr<TEugBMutableBoolean>, TLoadSaveManagerOption>`（L10301）、`TActionDescriptorLaunchVideo`（L9304）、`TClusterOverrideOptionEugB`（L10296）、`ReloadOptionFromEugB`（L1625）只证明类型生态存在，**不是 #125788 被使用的证据**。

### 1.2 Schema 与物理形态

- `schema_reference.json` 的 TEugBBoolean 条目（[29896–29913](../../../data/reports/schema_reference.json)）：`objects: 1`；唯一 prop `Value`，`type: Bool`，`used: 1`，`total: 1`，`fill: 1.0`，`samples: ["True"]`，`meaning: "值"`（curated，通用）。`docs/UNIT_SCHEMA.md:621` = `TEugBBoolean | 1 | 1 | Value`。
- 用 `core/ndf.py` 读：`n.classes.index('TEugBBoolean') = 371`；`n.properties[1991] = Value`（class_id 371，**唯一声明属性**）；全类只有 1 个对象 `#125788`。
- 值类型是 **`0x00` Bool**，内联 **1 字节**。对象记录 **17 字节**：`class_id(4) + prop_id(4) + 类型字(4) + bool(1) + END(4)`。
  - `#125788`：obj 偏移 **18609249**，Value 偏移 **18609261**，record = `73 01 00 00 c7 07 00 00 00 00 00 00 01 ab ab ab ab` → class 371、prop 1991、type 0x00、value 0x01(True)、END。
  - 下一个对象 `#125789` 从 18609266 开始（TPositionModuleDescriptor），说明记录长度确实是 17。
- 1/1 有值（fill 1.0）。没有空对象、没有 `Value=False`、没有 List/MapList/Map/ObjectReference、没有子对象；没有 `ClassNameForDebug` / `ControllerName` / `_ShortDatabaseName` / 槽名字段。
- 全库同型数据：27,123 个 Bool 属性值**全部是 True**、0 个 False；Bool 声明 143 个（58 类）；声明 `Value:Bool` 的只有 `TConstantBool`（2 实例：1 True + 1 空）与 `TEugBBoolean`（1 实例 True）。→ 见 §6 的 False 表示坑。

### 1.3 EXPR：唯一 top-level 的名字

EXPR 是 `(u32 token, u32 oid, u32 child_count, child_count×u32 relative offsets)` 的树，token 文本在 `n.trans`；全树 **15,874** 条路径（15,877 节点、15,877 个 token 各用 1 次）、全部唯一（解析法同 `archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py:93–116`）。

| id | Value | top | EXPR 导出 |
|---:|---:|---|---|
| 125788 | True | 是 | **`$/GFX/Everything/EnableHelpF1`**（唯一导出；叶 token 13364） |

- 本类 1 条导出 = 1 个 top-level；没有非 top 实例。同家族 6 类 2,846=2,846。
- 名字是字面量 `EnableHelpF1`（TRAN token 13364；该 token 在 EXPR 只出现 1 次），不是字段名、不是 STRG 字符串。**EXE 里完整 ASCII/UTF-16LE 搜索 0 命中**（见 §8）。
- **EXPR 不是 ObjectReference**：它是按 oid 登记的旁路名字表。#125788 的 ObjectReference 入边 0，却仍有名字。判断一个值有没有被用到要同时看入边和 EXPR：这里两边都指向「只有名字/可能按名查表」，没有字段边。

### 1.4 ID/对象排布线索

`#125788` 夹在一串 `$/GFX/Everything` 全局默认值/常量里：

| id | 类 | EXPR 名 | 值 |
|---:|---|---|---:|
| 125785 | TEugBInteger | BoneOperator_Translate | 1 |
| 125786 | TEugBInteger | BoneOperator_PreRotate | 2 |
| 125787 | TEugBInteger | BoneOperator_PostRotate | 4 |
| **125788** | **TEugBBoolean** | **EnableHelpF1** | **True** |
| 125789 | TPositionModuleDescriptor | PositionModuleDescriptor | （对象，非 TEugB） |
| 125790 | TEnumAlertMessageType | AlertMessage_Enum | Values[17] |
| 125791–125793 | TEugBInteger | DefaultSuppressionDamages / DefaultValueToGetStunned / DefaultStunDamagesRegen | 800 / 300 / 5 |
| 125794 | TEugBListPBaseClass | DefaultSuppressDamagesRegenRatio | 5 对默认曲线 |

- 它紧接在最后一个 `ModelFile_*` 宽串 `#125784`（ModelFile_Zastava_MKSk）之后、各种默认值之前；这些是**相邻导出**，彼此没有父子边。
- 排布和命名都指向「全局默认值 / 命名常量」区，而不是单位描述符字段。

---

## 2. 唯一实例 `#125788` 剖析

| id | Value | 字节 | top | EXPR | 入度 | 出度 | 角色 |
|---:|---:|---|---|---|---:|---:|---|
| 125788 | True | 0x01 | T | `$/GFX/Everything/EnableHelpF1` | 0 | 0 | 唯一具名全局布尔开关候选 |

- **确定**：class 371 / prop 1991 / type 0x00 / value True / 长度 1 / 17 字节记录 / top-level / EXPR 路径 / token 13364 / 0 入 0 出 / T-34 闭包 0。
- **名字**：`EnableHelpF1` 可拆成 `Enable` + `Help` + `F1`。最自然的英文义是「启用 F1 帮助」。值 True 与「开」一致；与同区 `Default*` 全局默认值同层，符合「全局可调开关」的用法。
- **但没有字段级证据**：全库没有名为 EnableHelpF1 的 NDF 属性、STRG 或类；0 条 ObjectReference 入边；EXE 里完整名 / HelpF1 / EnableHelp 均 0 命中；社区无文档。名字是**唯一**语义线索。
- **F1 是什么不唯一**：WGRD 的四个快捷交流/发信号键（FlareAttack / FlareDefend / FlareHelp / FlareCustom）在 Steam 指南里被建议绑到 F1–F4；EXE 有 `FlareHelpKey` 键位字段（与 `FlareAttackKey` 等同组）。所以也可能是「把 Help（FlareHelp）信号绑到 F1」的开关，或旧版本遗留。详见 §7。
- 0 入边 ≠ 一定无用：EXPR 是按名查表的旁路注册；若代码按 `$/GFX/Everything/EnableHelpF1` 路径查询，它仍然生效（只是查表点未知）。反过来，有名字也不证明有人查。→ needs_test。

### 2.1 与 TConstantBool 的关系（别混）

| 项 | TConstantBool | TEugBBoolean |
|---|---|---|
| class_id / prop_id | 231 / 1408 | 371 / 1991 |
| 实例 | 2（#103335 True、#106674 props=[]） | 1（#125788 True） |
| EXPR 名 | 无 | 1 条（EnableHelpF1） |
| 入边 | 379（TActionCall.NamedParams / TPinnableValue.InitialValue） | 0 |
| 角色 | Evaluable 字面量（表达式/参数） | TEugB* 动态值叶子/全局命名值 |

两者都声明 `Value:Bool`，但类不同、图不相连，**不可互换**。要改 EnableHelpF1，只能改 class 371 的 `#125788`；不要改 TConstantBool 的 #103335/#106674。

---

## 3. 引用、分发与共享

### 3.1 出边 = 0

唯一属性是 `0x00 Bool` 内联 1 字节。没有 ObjectReference / List / MapList / Map，故 **0 出边、0 子对象**；不存在指向 TEugBInteger/List/Dico 的边。

### 3.2 入边 = 0

逐对象扫描 126,019 个对象的全部属性（递归 List / MapList / Map，含 T_MAP 的 key/value；全库 **385,812** 个 ObjectReference 槽位）：

- 到 #125788 的 ObjectReference **0 条**；inbound_by_target = `{"125788":0}`；distinct targets 0；source objects 0；非 TEugB 来源 0。
- 没有任何 `TEugBListPBaseClass` / `TEugBDicoPBaseClass` 容器引用它；也没有 unit 描述符、module、Common 或 IA 对象。
- #125788 是**0 入边却有 EXPR 名**的典型：名字不是引用边。

### 3.3 T-34 可达性

从 `Unit_T34_85M #19914` 按 ObjectReference（含 List/MapList/Map）闭包：**295 个对象 / 107 个类；TEugB* = 0、TEugBBoolean = 0**。T-34 的 Common `#47511` 等在闭包里，但与本类没有引用或同名字段。改本类不会从数据边影响 T-34。

### 3.4 EXPR 总表

- 本类 1 条：`#125788 → $/GFX/Everything/EnableHelpF1`；叶 token 13364（`n.trans[13364]`），EXPR 中只出现 1 次。
- 全树 15,874 条唯一路径（15,877 节点）；同族 2,846 = 2,846。
- 所有路径前缀 `$/GFX/Everything/`；EnableHelpF1 是末段。

### 3.5 共享与「值相等 ≠ 同一对象」

- 本类只有 1 个对象，无共享、无重复值对象。True 也只有一个（这个对象本身）。
- 没有容器列表把 True 当元素；相邻的 `TEugBListPBaseClass` 默认曲线只含 `TEugBInteger` / `TEugBFloat`，**不含**本类。
- 与 TConstantBool 的 True（#103335）**数值相等但对象不同**（class 231 vs 371），两者无任何边。
- 全库 Bool 值全 True 是因为 False 多半被省略，不是所有 True 共享一个对象（比如 TConstantBool #106674 是空；本类 #125788 是独立对象）。

---

## 4. 它到底在干什么（分级结论）

- **确定（数据事实）**：`TEugBBoolean` 是 TEugB* 动态值家族的布尔叶子；class 371、prop 1991 `Value:Bool`（0x00，1 字节）；1 实例 #125788 = True；fill 100%；top-level=1=EXPR `$/GFX/Everything/EnableHelpF1`（token 13364）；0 出边、0 入边；非 TEugB 入边 0；T-34 闭包 0；家族 top=export 2,846=2,846；全库 Bool 值 27,123 全 True。
- **名字推断（仅名字）**：`EnableHelpF1=True` 像「启用 F1 帮助」的全局默认开关：Enable=启用、Help=帮助、F1=功能键 F1，True=开；和相邻默认值同区，符合全局可调默认。**但没有任何字段边/STRG/EXE 名/社区文档证明这个含义是「帮助页」**。
- **替代读法**：F1 快捷交流/FlareHelp 信号的开关（EXE `FlareHelpKey`、WGRD 指南推荐把四个快捷交流键设在 F1–F4）；或旧版本/旧 Wargame 的遗留全局默认值，当前构建可能不读。
- **未知**：消费者代码点；到底是「F1 帮助页」还是「FlareHelp 信号」；True 是不是只是「默认开启」而实际功能在代码里另有默认；哪些运行时模块会读它；是否与选项/存档的 EugB 机制有关。

---

## 5. 怎么用 / 怎么改

### 5.1 只读定位

```python
import sys
sys.path.insert(0, "core")
import ndf
n = ndf.load("data/ndf/everything.ndfbin")
C = n.classes.index("TEugBBoolean")        # 371
L = [o for o in n.objects if o.class_id == C]
print(len(L), [o.id for o in L])           # 1 [125788]
o = L[0]; pid, v = o.props[0]
print(o.id, o.top, pid, n.properties[pid].name, v.type, repr(v.value), v.off, v.length)
# 125788 True 1991 Value 0 True 18609261 1
print(n.data[o.offset:o.offset+17].hex(" "))
# 73 01 00 00 c7 07 00 00 00 00 00 00 01 ab ab ab ab
```

EXPR 名要自行遍历 EXPR 树（`n.sections['EXPR']`；`token → n.trans[token]`）：#125788 得 `$/GFX/Everything/EnableHelpF1`。

`data/editor/project.json` 对 TEugBBoolean / 125788 均 0 命中；`/unit` 与 `unit_editor.py` 当前不覆盖它。它不是单位模块（无 ControllerName/槽），别在单位页/模块表里找。

### 5.2 写改（只在备份副本 / 临时 NDF）

- **单个标量修改**：`core/ndf_edit.NdfEditor(raw)` → `ed.set_scalar(ed.doc.objects[125788], "Value", False)` → `ed.to_bytes()` 写回副本。Bool 用 `bytes([1 if new else 0])` 原地写 1 字节（`core/ndf_edit.py:76–77`；`set_scalar` 支持 T_BOOL）。`#125788` 的 Value 偏移 18609261，`01→00`；EXPR 名和任何引用都不动（0 入边）。
  - 临时副本烟测（未启动游戏）：改后重读 Value 为 `False` / type 0x00 / off 18609261；记录尾部 `... 00 ab ab ab ab`；输出 1,578,005 B（zlib 重写比原件多 1 B，读回正常）。
- **不要写 4 字节 Int32**：Bool 是 0x00 + 1 字节；写 `struct.pack("<i")` 会改错位置/破坏后续对象。
- **新增对象**：`core/ndf_build.clone_object(cont, doc, 125788)` 复制 17 字节记录，追加 CHNK/OBJE/TOPO（烟测新 id 126019、top=True、Value True）；**不写 EXPR/TRAN**（烟测 EXPR 仍 15,874 条、无新 id）。NDF 中也没有 type=TEugBBoolean 的字段可挂（入边=0），所以新 clone 只能做匿名 top-level 附件，不能等价替换具名 #125788。要给名字需自写 EXPR/TRAN 编辑（仓库无 helper）。
- **EXPR 名**：叶 token 13364 在 EXPR 只出现 1 次；若改名需改 `n.trans[13364]`（并重排/重建 TRAN section，保持编码/长度合法）；仓库无现成工具。测试 EBB-T2 只做同长度改名探针。
- **不要把它当作玩法/单位数值入口**：改帮助行为先确认它是否被读（§7）；改单位数值请找对应 module 字段，本类与 T-34 闭包无关。
- 只改副本，不动原版 `data/ndf/everything.ndfbin`。

---

## 6. 坑

1. **不是单位模块**：无 ControllerName / _ShortDatabaseName / 槽；T-34 闭包 TEugB*=0；`data/editor/project.json` 对 TEugBBoolean / 125788 全 0。`/unit`/`unit_editor.py` 操作不到，别在 Modules 里找。
2. **「值」不是语义**：schema meaning 只是通用「值」。唯一语义来源是 EXPR 名 `EnableHelpF1`（Enable+Help+F1），没有同名 NDF 属性、没有字段边。
3. **别与 TConstantBool 混淆**：全库只有两个类声明 `Value:Bool`：TConstantBool（class 231，2 实例，379 条入边）与 TEugBBoolean（class 371，1 实例，0 条入边/出边）。两者无任何边、不可互换；要改 EnableHelpF1 只能改 #125788。
4. **0 入边 ≠ 没作用，名字 ≠ 有作用**：EXPR 是旁路按名注册；0 入边不能判死，EXE 0 命中也不能证明没按路径查。这就是 status=needs_test 的原因。
5. **F1 有歧义**：它可能是 F1 帮助页/操作提示开关，也可能是 FlareHelp（快捷交流信号）在 F1 上的开关（EXE 有 FlareHelpKey；攻略推荐 F1–F4 给四个交流键），或旧版本遗留。别只凭名字写结论。EXE 的 AB_HELP/AH_HELP 与 curl 的 HELP 字符串不是证据。
6. **Bool 只有 1 字节**：0x00 + 1 字节；不是 4 字节 Int32。`ndf.decode_scalar` 以 `raw[0]!=0` 解码；NdfEditor `bytes([1 if new else 0])` 写。写错会破坏对象。
7. **False 无样本**：全库 27,123 个 Bool 属性值全为 True，0 个 False；唯一「False 形态」候选是 TConstantBool #106674 的 props=[]（强推断省略=默认 False，未实测）。给 #125788 写 0x00 在字节层可行（副本重读 False），但游戏是否接受/是否等价省略未测（EBB-T3/T5）。
8. **别外推省略规则**：TConstantBool 的 #106674 是 0 属性对象，但本类 1/1 都写显式 Value=True；不能据此知道缺 Value 的 TEugBBoolean 读作什么，也别假设删属性就一定 False。
9. **clone 没有名字**：`clone_object` 只复制对象/追加 TOPO，不写 EXPR/TRAN；新 id 126019 无名。NDF 又没有 TEugBBoolean 字段可挂，clone 不能替代具名导出。
10. **改 EXPR 名要小心**：叶 token 13364 在 EXPR 只出现 1 次（全树 15,877 节点/15,877 个 token 各 1 次）。改 `n.trans[13364]` 需重建 TRAN，且该 token 是唯一的。不要改错别的 token。
11. **RTTI 不是用途证据**：`refptr<TEugBBoolean>` traits 只证明类型存在；选项/存档 RTTI 指向 TEugBMutableBoolean，不是 #125788；不能当它被选项系统读的证据。
12. **邻近 ≠ 关系**：BoneOperator_*、Default*、默认曲线是相邻全局导出；它们不是本类的字段/父子对象。不要因同区就以为 EnableHelpF1 参与 BoneOperator 或默认压制曲线。
13. **容器/zip 重写副作用**：NdfEditor.to_bytes() 重写 zlib 容器；烟测大小 1,578,004→1,578,005 B（clone→1,578,007 B）但语义只动 1 字节/加 1 对象。写回后必须用 core/ndf.py 重读确认对象数、Value、EXPR 正常。
14. **只改备份副本**；不要对原版 `data/ndf/everything.ndfbin` 写入。

---

## 7. 不确定项与建议实验（tests 全部 not_run）

以下实验规格与 `TEugBBoolean.json.tests` 一致；由 lead 的统一测试通道执行，子 Agent 不启动游戏。

1. **EBB-T1 `f1-help-toggle-live`**：只把 `#125788` 的 True→False（1 字节 01→00），与未改副本对照。先用未改副本建立 F1 基线：(a) 主菜单、(b) 军械库/牌组、(c) 遭遇战部署、(d) 战斗中选中单位；若 F1 是快捷通讯，另按 F1 看是否发出 FlareHelp 信号（聊天/信号各测）。某上下文有可见效果、改 False 后消失 → 该 F1 功能由它控制；全无变化 → 未被该路径消费或 F1 未绑定；加载报错 → 有校验/它被其它系统读。
2. **EBB-T2 `export-name-rename-probe`**：不动对象/值，只把 EXPR 叶 token 13364 的文本改成同长度唯一名（如 `EnableHelpFZ`；该 token 只出现 1 次）后启动，看 F1/日志/报错。改后帮助消失或报找不到路径 → 消费者按路径名查找；无变化 → 该名未被本构建读取（或按 oid/别的方式访问）。
3. **EBB-T3 `explicit-false-vs-missing`**：副本 A=Value 字节 0x00；副本 B=把 #125788 记录重建为 8 字节 `class_id 371 + END`（删 Value 属性；重排 OBJE/CHNK/TOC，id/EXPR 不变）；副本 C=原样。比较加载与（若有）F1 行为：A≈B → 显式 0 与缺值等价；只有 B 失败 → Value 必填；只有 A 失败 → 显式 0 非法、False 只能省略。
4. **EBB-T4 `clone-discovery-probe`**：用 `clone_object(cont,doc,125788)` 加一个 class 371 匿名克隆（Value=True；另做 Value=False 副本），原 #125788 不动。启动对比：无变化 → 引擎不按类枚举全部 TEugBBoolean（单例只能靠名/引用访问）；变化或报错 → 有按类枚举/拓扑约束。
5. **EBB-T5 `bool-byte-validation`**：把 Value 字节依次改 0x02、0xFF 启动，看是当 True、报错还是被丢弃；另写 0x00 重读确认 False。检验 Bool 是否只接受 0/1 还是按非零解释，以及显式 False 是否会被重写省略。

**open questions**（完整列表见 JSON）：`EnableHelpF1` 具体指 F1 帮助页还是 FlareHelp 快捷信号？消费者在哪（EXE 完整名 0 命中，0 入边）？为什么它是家族唯一布尔/显式 True？False 是显式 0 还是省略？与选项/存档的 EugB 机制（`TLoadSaveManagerOption` 的 `TEugBMutableBoolean` 等）有无关系？`TEugB` 的 `B` 是什么缩写？其它 NDF（gdconstanteoriginal/input/集群选项等）里是否有按名引用（本档只解析 everything.ndfbin；从 orig 抽出的 config/input 等不是可解 EUG0/CNDF 形态）？原版 F1–F4 默认绑什么？是否为旧版本遗留？

---

## 8. 证据、来源与复现

### 8.1 数据指纹与关键计算

- `data/ndf/everything.ndfbin` = 1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 30,362 STRG / 16,219 TRAN / 30,258 top-level；EXPR 15,874 条路径（15,877 节点、15,877 个 token 各用 1 次）全部唯一；全库 385,812 个 ObjectReference 槽位（递归 List/MapList/Map 含 key/value）。本档所有计数只读重算。
- Schema：`schema_reference.json:29896–29913`；`docs/UNIT_SCHEMA.md:621`；`ndf_dictionary.json` 的 TEugBBoolean 条目；旧 bigmek `component_audit.json:7600` 一带（count 1、sample_ids [125788]、Value type 0、documented=False / missing_props ['Value']）与 `class_schema_all.json:3510`（objects 1 / Value Bool occurrences 1）。
- 类/属性：`n.classes.index('TEugBBoolean')=371`；PROP 中 class_id=371 的声明只有 prop_id 1991 `Value`。唯一实例 #125788 的 raw record = `73 01 00 00 c7 07 00 00 00 00 00 00 01 ab ab ab ab`（obj 18609249 / Value 18609261 / 17 B / 下一个对象 #125789 @18609266）。
- EXPR：1 条 / 1 top-level；`$/GFX/Everything/EnableHelpF1`；叶 token 13364；同族 top=export 2846=2846。
- 入边 0 / 出边 0：385,812 OREF 槽位无指向 #125788；target 分布 {125788:0}；source 0；非 TEugB 0。
- T-34 闭包：295 对象 / 107 类；TEugB*=0；含 Common #47511 等。
- 家族：6 类 2,882 = WideString 2660 + Integer 30 + Float 3 + List 187 + Boolean 1 + Dico 1；top/export 2,846。排序名次 372/375（−实例数, class_id）；并列单实例类 144。
- 全库 Bool：27,123 个 Bool 属性值全 True、0 False；143 个 Bool 声明 / 58 类；`Value:Bool` 只在 TConstantBool（2）与本类（1）。
- 静态写回烟测（%TEMP%，未启动游戏）：`NdfEditor.set_scalar(obj,'Value',False)` → 重读 False、type 0x00、off 18609261；输出 1,578,005 B。`clone_object` → 新 id 126019、top=True、Value True，EXPR 仍 15,874 条无新 id；输出 1,578,007 B。
- 编辑器：`data/editor/project.json` 对 TEugBBoolean / 125788 均 0 命中。

### 8.2 RTTI / EXE 只读证据

- `data/orig/WarGame3.exe.orig`：30,103,040 B；SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`（与既有深档同一构建；未改、未启动）。
- 类名注册块：`TEugBBoolean_CPP @0x154d5e4`、`TEugBBoolean @0x154d5f8`（与 TEugBWideString @0x154d5d4、TEugBRGB @0x154d618 等同族相邻）。
- RTTI：`.?AVTEugBBoolean@Eugen@@ @0x19e8d48`；`.?AVTInScopeMetaClass@TEugBBoolean@Eugen@@ @0x19e93dc`；`.?AVTEugBMutableBoolean@Eugen@@ @0x19e9410`。`re_rtti.txt` 行 356 / 399 / 400；traits 2647–2650 / 2698；mutable 562–565 / 616。
- 选项/存档类型（只证明生态）：`TProperty<refptr<TEugBMutableBoolean>, TLoadSaveManagerOption>` L10301、`TActionDescriptorLaunchVideo` L9304、`TClusterOverrideOptionEugB` L10296、`ReloadOptionFromEugB` L1625、`evector<refptr<TEugBFloat>>` 等。
- **字符串搜索**：完整 `EnableHelpF1` 的 ASCII 与 UTF-16LE 均 **0 命中**；`HelpF1`、`EnableHelp` 也 0。同族导出名都不在 EXE，故不能以此证明无按路径查表。
- 易误认：`FlareAttackKey/FlareDefendKey/FlareHelpKey/FlareCustomKey` @0x15aa54c–0x15aa57c 是键位字段名（FlareHelpKey @0x15aa56c）；`AB_HELP/AH_HELP` @0x160cf18/0x160cf20 是热键名；`HELP` @0x16fdd88 是 curl SMTP 字符串。均非本类消费者的证据。
- 边界：只做字符串/RTTI 局部检查与 NDF 全量解析；未做函数级反汇编/读取断点，故不能证明这个实例的运行时用途。

### 8.3 来源

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json:29896–29913`；`docs/UNIT_SCHEMA.md:621`；`data/reports/schema_classes.json:97`；`data/reports/ndf_dictionary.json`；旧 bigmek `component_audit.json:7600–7608` / `class_schema_all.json:3510–3515`。
- `docs/modules/deep/TEugBFloat.json/.md`（batch30，家族 6 类 2,882；本类在其 §1.1 表 371/1/1/1）；`TEugBListPBaseClass.json/.md`（batch14，L45 表 371/1991/1/1/1；L108 的 #125788 EnableHelpF1=True）；`TEugBInteger.json/.md`（batch17，全局常量/邻居/家族）；`TEugBWideString.json/.md`（batch12，家族背景）；`TConstantBool.json/.md`（L48/99/329，另一个 Value:Bool，2 实例/379 入边，无关联；False 省略推断）。
- `docs/NDF_DATA_GRAMMAR.md:40–58,62–67,79`；`docs/UNIT_AUTHORING_GUIDE.md:75–91,116–146`；`core/ndf.py:31,238–330,313–315`；`core/ndf_edit.py:56–85`；`core/ndf_build.py:52–136`。
- `archive/shelved/reverse_engineering/re_rtti.txt:354,356,399,400,562–565,616,1625,2647–2650,2698,9304,9591–9593,10296,10301,10311`；`archive/shelved/projects/_ref/tk/moddingSuite-master/ndfbin_reversing.txt:16,48`（0x05 single float；TEugBMutableInt2 的 Value 例，仅旁证）。
- 社区检索 2026-12-22：本地 `archive/research` 的 WGRD-Mod-Toolkit-src、rd_mod-src、WRG-Patcher-src、WGRD-Mod-Manager-src 与本仓文本对 TEugBBoolean / EnableHelpF1 / HelpF1 **0 命中**；全仓 grep "EugB" 的命中仅 RTTI、zh_labels、bigmek 与已写好的 TEugB 深档。
- 社区旁证（不是 WGRD 证据）：Act of War: High Treason ParNDF 手册搜索摘要 `MyBoolean is TEUGBBoolean ( Value = TRUE )` + `Equal(... = True)`（[链接](https://actofwar.fandom.com/wiki/Archives/High_Treason_Modding_Wiki/The_ParNDF_language_reference_manual)，fetch 超时）；[TK3600 WGRD modding wiki cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（提到 gdconstanteoriginal 是 general parameters，未提本类）；[Steam 指南《红龙详尽指北》](https://steamsolo.com/guide/wargame-red-dragon/)（Kynn，2021-08-16；建议 F1–F4 给四个快捷交流键，未提本类）。
- web_search 以 "EnableHelpF1"、"TEugBBoolean"、"TEugBBoolean Eugen"、"TEugBMutableBoolean"、"WGRD EugB Boolean dynamic value modding" 等查询无 WGRD 相关命中；grep.app API 429、GitHub code search API 401，未能做公共代码全文检索。

### 8.4 复现片段

```python
import sys, struct
sys.path.insert(0, "core")
import ndf
n = ndf.load("data/ndf/everything.ndfbin")
C = n.classes.index("TEugBBoolean")            # 371
L = [o for o in n.objects if o.class_id == C]  # [#125788]
o = L[0]; pid, v = o.props[0]
print(o.id, o.top, o.offset, pid, v.type, v.value, v.off, v.length)
# 125788 True 18609249 1991 0 True 18609261 1
print(n.data[o.offset:o.offset+17].hex(" "))
# 73 01 00 00 c7 07 00 00 00 00 00 00 01 ab ab ab ab

# EXPR: (u32 token,u32 oid,u32 child_count, child_count×u32 relative offsets)
# off,size = n.sections["EXPR"]; tree = n.data[off:off+size]; visit(0,...)
# -> exproot[125788] == ["$/GFX/Everything/EnableHelpF1"], leaf token 13364

# inbound: recursive walk OREF/LIST/MAPLIST/MAP over all objects -> {125788: []}
# bool hist: Counter(v.value for x in n.objects for _,v in x.props if v.type==0)
# -> Counter({True: 27123})   (0 False)

# temp copy only:
# ed = ndf_edit.NdfEditor(raw); ed.set_scalar(ed.doc.objects[125788], "Value", False)
# out = ed.to_bytes(); ndf.load(...).objects[125788].props -> False (0x00)
# ndf_build.clone_object(cont, doc, 125788) -> 126019 (top, Value True, no EXPR name)
```
