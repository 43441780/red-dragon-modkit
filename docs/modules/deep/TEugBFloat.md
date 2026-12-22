# TEugBFloat — EUG-B 浮点（深度档案）

> 状态：`needs_test` · 置信：结构/计数 **确定**，语义 **强推断（#125794 曲线） / 仅名字（InfanterieTransitionTime）** · 作者：`deep-eugbfloat` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B / 126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json` + `archive/shelved/reverse_engineering/re_rtti.txt` + `data/orig/WarGame3.exe.orig` 只读名串。
> **没有启动游戏、没有改 NDF；`tests` 全部是 `not_run` 的实验规格。** 同源 JSON：`data/modules/deep/TEugBFloat.json`（字段/数组更全，含 3 个实例逐项、2 条入边、EXE 证据等）。

---

## 0. 一句话

**TEugB* 动态值家族的 32 位浮点叶子：3 个实例只声明 `Value:Float32`。唯一 top-level 的 `#123133` 有唯一 EXPR 名 `$/GFX/Everything/InfanterieTransitionTime`，值 1.0；两个匿名值 `#125800 = 0.2`、`#125802 = 0.5` 是默认压制恢复曲线 `DefaultSuppressDamagesRegenRatio` 前两点的 y。不是单位模块、0 出边、仅 2 条入边（来自两个列表元素）。**

| 指标 | 值 |
|---|---:|
| class_id / 唯一声明属性 | **369** / `Value`（prop_id **1989**） |
| 实例数 / 排名 | **3** / 207（375 类中，按 -实例数、class_id 排序） |
| 有值 / 无值 | **3 / 0**（fill 100%） |
| top-level / 非 top | **1 / 2** |
| EXPR 导出 | **1**（1 个 top-level，另 2 个非 top 无导出） |
| Value 值 | `1.0`、`0.20000000298023224`（0.2 的 float32）、`0.5` |
| 出边 / 入边 | **0** / **2**（全部来自 `TEugBListPBaseClass` 的 `Value[1]`） |
| 非 TEugB 入边 | **0** |
| T-34 闭包 | 295 个对象 / 107 个类，**TEugB* = 0** |
| 家族 | TEugB* 6 类 **2,882** 个对象；top-level = EXPR = **2,846** |

---

## 1. 它是什么

### 1.1 TEugB* 家族与类号

`TEugBFloat` 的 RTTI 名是 `.?AVTEugBFloat@Eugen@@`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L365），与 `TEugBBase`（L354）、`TEugBInteger`、`TEugBWideString`、`TEugBListPBaseClass`、`TEugBDicoPBaseClass` 等同属 Eugen 的 TEugB* 动态值（variant / 全局动态值）家族。RTTI 里同族共 28 个 TEugB* 类名，另有 `TEugBMutable*` 可变变体与 `TInScopeMetaClass<TEugBFloat>`（L389）/`TEugBMutableFloat`（L390）。

实际在 `everything.ndfbin` 中实例化的只有 6 类 / **2,882** 个对象：

| 类 | class_id | 实例 | top-level | EXPR 导出 |
|---|---:|---:|---:|---:|
| TEugBWideString | 366 | 2660 | 2659 | 2659 |
| TEugBInteger | 367 | 30 | 17 | 17 |
| **TEugBFloat** | **369** | **3** | **1** | **1** |
| TEugBListPBaseClass | 370 | 187 | 167 | 167 |
| TEugBBoolean | 371 | 1 | 1 | 1 |
| TEugBDicoPBaseClass | 374 | 1 | 1 | 1 |
| **合计** | | **2882** | **2846** | **2846** |

- 类号 366–374 之间夹着 3 个**非** TEugB 的枚举单例：`TEnumResourceList`(368)、`TEnumAlertMessageType`(372)、`TEnumUnitTypeForPool`(373)。
- 全家族 **top-level 数 = EXPR 导出数 = 2,846**（每个 top-level 恰有一条导出，非 top 无导出）；本类是 1=1 / 2 个非 top 全无导出。
- `TEugBFloat` 的 class_id 是 **369**，`n.classes.index('TEugBFloat') == 369`。
- RTTI traits 另有 `TPropertyTraits<refptr<TEugBFloat>>`、`TPropertyFastAndDumbReadWriteField<refptr<TEugBFloat>>`、`evector<refptr<TEugBFloat>>` 等（re_rtti.txt:2340–2343、2406、9585–9587、10270–10271、10307）；同族还出现在 `TLoadSaveManagerOption` 的 mutable 值等选项/存档语境（见 TEugBWideString 深档 §1）。这只证明类型存在并被反射/选项值生态引用，**不证明这 3 个实例被哪些字段或代码使用**。

### 1.2 Schema 与物理形态

- `schema_reference.json` 的 TEugBFloat 条目（[29856–29875](../../../data/reports/schema_reference.json)）：`objects: 3`，唯一 prop `Value`，`type: Float32`，`used: 3`，`total: 3`，`fill: 1.0`，`samples: ["1.0","0.20000000298023224","0.5"]`，`meaning: "值"`（curated，通用）。
- 用 `core/ndf.py` 读：`n.classes.index('TEugBFloat') = 369`；`n.properties[1989] = Value`；3 个实例的 `Value` 值类型全是 **`0x05` Float32**（内联 4 字节小端 IEEE-754 单精度）。
- 每个对象记录都是 **20 字节**：`class_id(4) + prop_id(4) + 类型字(4) + float(4) + END(4)`；`Value.off` 指向 4 字节值（类型字在 `off-4`）。三个实例：
  - `#123133`：obj 偏移 18203017，Value off 18203029，bits `0x3f800000`，值 1.0
  - `#125800`：obj 偏移 18609892，Value off 18609904，bits `0x3e4ccccd`，值 0.20000000298023224（即 float32 的 0.2）
  - `#125802`：obj 偏移 18609932，Value off 18609944，bits `0x3f000000`，值 0.5
- 3/3 有值（fill 1.0）；没有空对象、没有 `Value=0`、负数、NaN/Inf。distinct 3；min 0.2 / max 1.0 / sum 1.7000000029802322 / mean ≈ 0.5666667。
- 唯一属性是标量，**0 条出向 ObjectReference / List / MapList / Map**，没有子对象，也没有 `ClassNameForDebug` / `ControllerName` / `_ShortDatabaseName` / 槽名。

### 1.3 EXPR：top-level 才有名字

EXPR 是 `(u32 token, u32 oid, u32 child_count, child_count×u32 relative offsets)` 的树，token 文本在 `n.trans`；全树 **15,874** 条路径、全部唯一（解析法同 `archive/research/rd_mod-src/development/tools/model_probe/audit_j20_native.py:93–116`）。

| id | Value | top | EXPR 导出 / 对象位置 |
|---:|---:|---|---|
| 123133 | 1.0 | 是 | **`$/GFX/Everything/InfanterieTransitionTime`**（唯一有名字） |
| 125800 | 0.20000000298023224 | 否 | 无导出；`TEugBListPBaseClass #125795.Value[1]` |
| 125802 | 0.5 | 否 | 无导出；`TEugBListPBaseClass #125796.Value[1]` |

- 本类 1 条导出 = 1 个 top-level；2 个非 top 无导出。同家族 6 类 2,846=2,846。
- **EXPR 不是 ObjectReference**：它是按 oid 登记的旁路名字表。#123133 的 ObjectReference 入边是 0，却仍有名字；#125800/#125802 无名字却确实被列表引用。判断一个值有没有被用到要同时看入边和 EXPR。
- 名字是字面量 `InfanterieTransitionTime`（不是字段名、不是 STRG 字符串）；EXE 里完整 ASCII 与 UTF-16LE 搜索 **0 命中**（见 §8）。

### 1.4 ID/对象排布线索

- `#123133` 的 id 紧跟在一组全局 `TEugBInteger` 常量 `#123121–#123132` 之后（Resource_*、RealisationPhase*、Cadavre_Duration_Default、DeploiementPhase/CommandPhase/CampDyn* 等），其后 `#123134` 起是 `TEugBWideString` 的 `ModelFile_*` 路径。它的 EXPR 名也处在 `GhostManagerDescriptor` 之后、各类 `*_PhysicsConfiguration` 之前，属于混杂的全局常量/对象区。
- `#125800`、`#125802` 与 `#125801/#125803/#125804/#125805` 夹在 `#125794–#125799` 的默认压制恢复曲线 pair 组里（`#125800=0.2, #125801=10, #125802=0.5, #125803=30, #125804=40, #125805=50`）。
- 这些位置都指向「全局默认值 / 命名常量」区，不是单位描述符字段。

---

## 2. 3 个实例逐一剖析

| id | Value | float32 bits | top | EXPR / 位置 | 入度 | 角色 |
|---:|---:|---|---|---|---:|---|
| 123133 | 1.0 | `0x3f800000` | T | `$/GFX/Everything/InfanterieTransitionTime` | 0 | 唯一具名全局常量（名字=步兵过渡时间） |
| 125800 | 0.20000000298023224 | `0x3e4ccccd` | F | `#125795.Value[1]` | 1 | 默认压制恢复曲线点 (1,0.2) 的 y |
| 125802 | 0.5 | `0x3f000000` | F | `#125796.Value[1]` | 1 | 默认压制恢复曲线点 (10,0.5) 的 y |

### 2.1 `#123133`：`InfanterieTransitionTime = 1.0`

- top-level，唯一 EXPR 名 `$/GFX/Everything/InfanterieTransitionTime`；0 条 ObjectReference 入边，0 出边；除 `Value` 外无属性。
- 名字直译「步兵过渡时间」。这是**全局常量式的命名导出**（与同属全局默认值导出的 `DefaultSuppressionDamages=800`、`DefaultValueToGetStunned=300`、`DefaultStunDamagesRegen=5`、`Cadavre_Duration_Default=3000` 以及阶段/资源常量同层）。值 1.0；名字只含 `Time`，**数据里没有单位注明**。若按 FPS/RTS 常见记法可猜「秒」，但这是推断，不是证据。
- 没有同名字段：全库 1,996 个属性里没有任何 `*Transition*Time*` 字段；名字含 transition 的属性只有 `TIAGeneralStrategy.TransitionList`（对象列表，与步兵无关）。也没有任何对象引用它（0 入边）。
- EXE 里完整 `InfanterieTransitionTime` 0 命中；唯一 `TransitionTime` 子串是 `TransitionTimeInSec` @0x15d8ac4，属于 `TDualStateActivableControlUsingCameraHeight`（UI 双态激活控件，附近有 TransitionHeight/TransitionHysteresis），与本类无关，别误当证据。
- **能确定的只有「叫什么、值多少、在哪」**；它到底控制哪种 transition、运行时读不读，未知（见 §4、§7）。

### 2.2 `#125800 = 0.2`、`#125802 = 0.5`：默认压制恢复曲线的两个 y

父对象 `#125794`（top-level、EXPR `$/GFX/Everything/DefaultSuppressDamagesRegenRatio`、0 入边）的 `Value` 是 5 个子列表 `#125795–#125799`，每对 2 个元素：

| 子列表 | 第 0 个元素（x） | 第 1 个元素（y） | 读作 |
|---:|---|---|---|
| 125795 | `#123122` TEugBInteger = 1 | `#125800` **TEugBFloat = 0.2** | (1, 0.2) |
| 125796 | `#125801` TEugBInteger = 10 | `#125802` **TEugBFloat = 0.5** | (10, 0.5) |
| 125797 | `#125803` TEugBInteger = 30 | `#123122` TEugBInteger = 1 | (30, 1) |
| 125798 | `#125804` TEugBInteger = 40 | `#123123` TEugBInteger = 2 | (40, 2) |
| 125799 | `#125805` TEugBInteger = 50 | `#123130` TEugBInteger = 3 | (50, 3) |

- **只有前两对的 y 是 TEugBFloat**；后三对的 y 是 TEugBInteger（1/2/3，分别复用 `#123122/#123123/#123130`）。旧 TEugBWideString 深档写成「5 个 [int,float] pair」不准确；TEugBListPBaseClass 深档已纠正，本档复核确认。
- 5 个 pair 组成曲线 `[[1,0.2],[10,0.5],[30,1],[40,2],[50,3]]`。
- 与 `TModernWarfareCommonDamageDescriptor.SuppressDamagesRegenRatio`（prop_id 776）对比：该类 152 个对象 **152/152 都有**该字段，类型是 `0x11 List` of `0x21 EugFloat2`（每元素 8 字节两 float），不是本类的混型对象列表。值分布：
  - **145/152** = `[(1.0,0.2),(10.0,0.5),(30.0,1.0),(40.0,2.0),(50.0,3.0)]`（与 #125794 数值逐点相同；T-34 的 Common `#47511` 也是这个）
  - 2 个 = `[(1,4),(10,8),(30,12),(40,18),(50,28)]`
  - 2 个 = `[(1,2),(10,4),(30,8),(40,12),(50,18)]`
  - 2 个 = `[(10,1)]`
  - 1 个 = `[(1,8),(10,12),(30,18),(40,28),(50,42)]`
- **没有 Common → #125794 的 ObjectReference 边**：本类全部入边只有 2 条（#125800/#125802），没有任何字段指向它。数值相同 ≠ 共享/引用（§3.5）。

### 2.3 三个实例在家族里的位置

- 本类 3 个实例只占据两个角色：一个命名导出常量（#123133）和两个匿名曲线坐标（#125800/#125802）。
- top-level = 有名字：#123133 单独一条；#125800/#125802 是叶子、非 top、无 EXPR。
- 全库 `TEugBFloat` 没有任何实例同时是「top-level 且无导出」或「非 top 却有导出」；符合家族一般规律。

---

## 3. 引用、分发与共享

### 3.1 出边 = 0

3/3 个对象的唯一属性是 `0x05 Float32` 内联标量。没有 ObjectReference / List / MapList / Map，故 **0 出边、0 子对象**；不存在指向 TEugBInteger/List/Dico 的边。

### 3.2 入边 = 2（全部来自 TEugBListPBaseClass）

逐对象扫描 126,019 个对象的全部属性（递归 List / MapList / Map，含 T_MAP 的 key/value；全库 **385,812** 个 ObjectReference 槽位）。

| source | source class | 字段/位置 | target |
|---:|---|---|---:|
| 125795 | TEugBListPBaseClass | Value[1] | 125800 |
| 125796 | TEugBListPBaseClass | Value[1] | 125802 |

- 入度分布：`#123133: 0`、`#125800: 1`、`#125802: 1`；0 入边对象数 1。
- **非 TEugB 来源 0 条**；没有 TUniteAuSolDescriptor、module descriptor、TModernWarfareCommonDamageDescriptor、TIASkirmishDescriptor 等任何字段指向 `TEugBFloat`。
- 同族容器只把本类当叶子：TEugBListPBaseClass 的 2 条；TEugBDicoPBaseClass 0 条（它不直接引用 TEugBFloat）；没有 TPoolModel/TUnitSpawnInfos 引用。
- `#123133` 0 入边但有 EXPR 名；不能只凭入边为 0 就判断「无用」。

### 3.3 T-34 可达性

从 `Unit_T34_85M #19914` 按 ObjectReference（含 List/MapList/Map）做闭包：**295 个对象 / 107 个类；TEugB* = 0、TEugBFloat = 0**。T-34 的伤害 Common `#47511` 在闭包内，`SuppressDamagesRegenRatio` 是内联 `List<EugFloat2>` = `[(1,0.2),(10,0.5),(30,1),(40,2),(50,3)]`，与 #125794 同值但无引用边。因此改本类不会改 T-34 的这个字段，反过来也一样（除可能的按 EXPR 名查找外，无法从数据边证明）。

### 3.4 EXPR 总表 / 非 top

- 本类 1 条导出：`#123133 → $/GFX/Everything/InfanterieTransitionTime`。非 top 2 个（#125800、#125802）0 条导出。
- 全树 15,874 条唯一路径；同族 2,846 = 2,846（WideString 2659、Integer 17、Float 1、List 167、Boolean 1、Dico 1）。
- EXPR 路径全部以 `$/GFX/Everything/` 开头；名字是 `InfanterieTransitionTime` 的末段。

### 3.5 共享与「值相等 ≠ 同一对象」

1. **两个 float 各自独立**：#125800 只被 #125795 引一次、#125802 只被 #125796 引一次；没有其它 float 共用它们。本类 3 个值互不重复（1.0、0.2、0.5 各 1 个对象）。
2. **改 pair 的 x 或后 3 个 y 会动共享整数**：
   - `#123122`（值 1）同时是 EXPR `Resource_PoliticPoints`、dico `#125932` 的 key1、pair (1,0.2) 的 x、pair (30,1) 的 y —— 3 条入边（dico+2 list）。
   - `#123123`（值 2）= `Resource_MoralPoints`、dico key2、pair (40,2) 的 y；`#123130`（值 3）= `CampDynEnvoiOrdrePhase`、dico key3、pair (50,3) 的 y；`#125801`（值 10）= dico key10、pair (10,0.5) 的 x（后三者各 2 条入边）。
   - 因此改 #125795–#125799 的 x 或后三个 y 会连带改 dico key/资源/阶段常量；**只改 y 的 float #125800/#125802 则相对孤立**（各 1 条入边）。
3. **与 Common 的内联值只是值相等**：`TModernWarfareCommonDamageDescriptor.SuppressDamagesRegenRatio` 是每对象内联 `List<EugFloat2>`，152/152 有字段、145 个等于默认五对；没有 Common 指向 #125794，也没有 #125794 指向 Common。
4. **同值不必同对象**：即使数值都是 1.0/0.2/0.5，它们也是不同对象；本类没有重复值对象。不要把「值相同」当共享，也不要把「共享」当「同义」。

---

## 4. 它到底在干什么（分级结论）

- **确定（数据事实）**：`TEugBFloat` 是 TEugB* 动态值家族的 32 位浮点叶子；class 369、prop 1989 `Value:Float32`；3 实例=3 值（1.0、0.2、0.5），fill 100%；1 top-level=1 EXPR `InfanterieTransitionTime`；2 个非 top 无导出，是 `#125795/#125796.Value[1]`；0 出边、2 条入边；非 TEugB 入边 0；T-34 闭包 0；全库 top-level = EXPR 在家族成立（2846=2846）。
- **强推断 A（默认压制恢复曲线）**：#125800=0.2 与 #125802=0.5 位于 `#125794 DefaultSuppressDamagesRegenRatio` 的五个 pair 子列表 #125795/#125796 的 y 位；整条五对曲线与 `TModernWarfareCommonDamageDescriptor.SuppressDamagesRegenRatio` 的 145/152 个内联 `List<EugFloat2>` 逐值相同，名字也直译「默认压制伤害恢复比例」。因此它们很可能是这条全局默认曲线的头两个 y 值（后三个 y 用 TEugBInteger 是混型写法）。但没有字段边、也没有缺字段样本，是否是运行时回退来源仍未证（§7）。
- **强推断 B（全局命名常量）**：#123133 的唯一 EXPR 名 `InfanterieTransitionTime`、值 1.0，与 TEugBInteger 的全局默认/阶段/资源常量处于同一导出层；名称与位置都指向「全局可调常量」。具体是哪种 transition、是不是秒，只有名字/数值线索，**不能确定**。
- **未知**：谁读取这三个对象（EXE 完整名 0 命中）；`InfanterieTransitionTime` 的语义/单位；#125794 是否是 Common 缺字段时的默认回退（152/152 都有字段，原版观察不到）；混合型 pair 是否被引擎当数值读取；TEugB 的「B」是什么缩写；以及这些导出属于运行时查表、编辑器默认还是旧构建遗留。

---

## 5. 怎么用 / 怎么改

### 5.1 只读定位

```python
import sys, struct, collections
sys.path.insert(0, "core")
import ndf
n = ndf.load("data/ndf/everything.ndfbin")
C = n.classes.index("TEugBFloat")        # 369
L = [o for o in n.objects if o.class_id == C]
print(len(L), [o.id for o in L])         # 3 [123133, 125800, 125802]
for o in L:
    pid, v = o.props[0]
    print(o.id, o.top, pid, v.type, repr(v.value),
          hex(struct.unpack("<I", n.data[v.off:v.off+4])[0]))
# 123133 True 1989 5 1.0 0x3f800000
# 125800 False 1989 5 0.20000000298023224 0x3e4ccccd
# 125802 False 1989 5 0.5 0x3f000000
```

EXPR 名要自行遍历 EXPR 树（`n.sections['EXPR']` 的 `(offset,size)`；`token → n.trans[token]`）。#123133 得到 `$/GFX/Everything/InfanterieTransitionTime`；#125800/#125802 没有。

`data/editor/project.json` 对 TEugBFloat / 123133 / 125800 / 125802 均 0 命中；`/unit` 与 `unit_editor.py` 当前不覆盖它。它不是单位模块（无 ControllerName/槽），别在单位页/模块表里找。

### 5.2 写改（只在备份副本 / 临时 NDF）

- **单个标量修改**：3 个实例都可 `core/ndf_edit.NdfEditor.set_scalar(obj, "Value", new)` 原地改 4 字节（它会把 Float32 用 `struct.pack("<f")` 打包）。
  - 改 `#123133` = 改全局命名常量 `InfanterieTransitionTime`（0 入边；没东西因引用边跟着变，但按名字查表的消费者可能受影响，未知）。
  - 改 `#125800` / `#125802` = 改 `#125795/#125796` 的 y（默认曲线的头两点）；各只有 1 条入边，不会动到别的对象。
- **新增独立值**：`core/ndf_build.clone_object(cont, doc, oid)` → 新 id（追加到 TOPO，**不新增 EXPR/TRAN 名**）→ 改 clone 的 Value → 改父列表里第 i 个元素 8 字节 ObjectReference 指向新 id。仓库没有现成 List/MapList 写 helper，需要等长 OREF patch（`Value.off` 附近）或重建 object record。
- **新增/改 EXPR 名**：没有现成工具；EXPR 是相对偏移树，需要自写。只 clone 对象或只改 Value 不会得到名字。
- **不要把它当作玩法数值的入口**：要改压制恢复，改 `TModernWarfareCommonDamageDescriptor.SuppressDamagesRegenRatio`（152/152 都有；内联 `List<EugFloat2>`）。要改「步兵过渡时间」的玩法，也先确认它是否被读取（§7 EF-T1）。
- **改整条默认曲线**：若必须改 #125794，注意后 3 个 y 是共享的 TEugBInteger，x 也一样；先 clone 共享整数再改 OREF，否则会连带改 dico key / 资源 / 阶段常量（§3.5）。仅改 y 的 float 不会连带。
- 只改副本，不动原版 `data/ndf/everything.ndfbin`。

---

## 6. 坑

1. **不是单位模块**：没有 ControllerName / _ShortDatabaseName / 槽；T-34 闭包 TEugB*=0；`data/editor/project.json` 对 TEugBFloat / 123133 / 125800 / 125802 全 0。`/unit`/`unit_editor.py` 操作不到，别在 Modules 里找。
2. **「值」不是语义**：`schema_reference` 的 meaning 只是通用「值」。唯一语义来源是 EXPR 名（`InfanterieTransitionTime`）与容器位置（`DefaultSuppressDamagesRegenRatio` 的 pair y）。#125800/#125802 本身没有名字。
3. **float32 精度**：0.2 在 NDF 里是 `0.20000000298023224`（0x3e4ccccd），不是精确 0.2。比较/写回用 float32 容差；别把 Python repr 当精确十进制。没有空值/0/负值/NaN/Inf 样本。
4. **只有 top-level 有名字**：#123133 有唯一导出；#125800/#125802 非 top 无导出。别给匿名两个硬编名字。`clone_object()` 会把新对象加入 TOPO 却不写 EXPR/TRAN，所以克隆不会得到名字；父列表仍指旧 id。
5. **五个 pair 是混合型**：只有前两个 y 是 TEugBFloat；后三个 y 是 TEugBInteger（1/2/3），并且 x 全是 TEugBInteger。不要按「List<EugFloat2>」去理解 #125794 的五个子列表，也不要只改 Float 节点就以为改了整条曲线。
6. **共享整数**：改 pair 的 x 或后 3 个 y 会动 `#123122`（Resource_PoliticPoints、dico key1、两处曲线值；3 入边）、`#123123`（Resource_MoralPoints、dico key2）、`#123130`（CampDynEnvoiOrdrePhase、dico key3）、`#125801`（dico key10）。先 clone 再改单条 OREF。
7. **值相等 ≠ 引用**：Common 的 `SuppressDamagesRegenRatio` 是内联 `List<EugFloat2>`，152/152 都有；无字段边指向 #125794。改 TEugB 默认树不保证改单位行为；改 Common 字段也不改 #125794。
8. **缺省回退未证**：152 个 Common 都有该字段（没有缺字段样本）；不要假设缺字段会回退到 #125794（要实验 EF-T3）。
9. **名字 ≠ 语义**：`InfanterieTransitionTime` 只在 EXPR 里；EXE 完整名 0 命中、没有同名字段、无入边。不要把它直接当移动速度/部署时间/某动画长度；也不要把 EXE 里的 `TransitionTimeInSec`（UI 双态控制）误当它。
10. **别破坏字节**：NdfEditor.set_scalar 对 Float32 支持，但写 NaN/Inf 或超出 float32 范围会破坏数据或 `struct.error`；改后先在副本重载验证。
11. **EXE/RTTI 不是用途证据**：RTTI traits（refptr<TEugBFloat> 等）只证明类型存在；没有证明 3 个实例被这些字段引用（本题 0 条此类字段边）。

---

## 7. 不确定项与建议实验（tests 全部 not_run）

以下实验规格与 `TEugBFloat.json.tests` 一致；由 lead 的统一测试通道执行，子 Agent 不启动游戏。

1. **EF-T1 `infantry-transition-live`**：只把 `#123133` 的 1.0 → 5.0（等长 float32），固定地图/种子/初始存档，与未改副本对照，记录步兵候选「过渡」耗时：(a) 上下运输车/直升机，(b) 移动↔停火/开火，(c) 进出建筑，(d) 部署 ghost→实体。某过渡随值从约 1s 变约 5s → 语义与消费者被证；全无变化 → 此导出未被该路径读（或 transition 是未观测机制）。
2. **EF-T2 `default-suppress-curve-live`**：只改 `#125800` 0.2→0.05、`#125802` 0.5→0.1（不改任何 Common/内联值；T-34 #47511 保持默认）。固定图/种子，用 T-34 机枪/火箭累积可量化压制后停火，按秒记录压条恢复与归零，与未改副本比。恢复速度变 → 引擎读 TEugB 默认树；不变 → 显式 Common 内联字段优先。
3. **EF-T3 `missing-field-fallback`**：克隆 T-34 的 Common `#47511`，手写 OBJE 记录删掉 prop_id 776（或按 object_record 改写/重建），让 T-34 克隆的伤害字段指向这个缺字段 Common；另做一份同时把 #125800/#125802 改成 0.05/0.1 的副本。跑压制-停火-恢复。缺字段副本跟随 TEugB 改动 → #125794 是缺字段回退；固定内置默认 → 回退不在 TEugB；加载错误 → 该字段运行时必填，TEugB 树更像编辑器/遗留默认副本。
4. **EF-T4 `expression-name-consumer-probe`**：保持 #123133 对象/值不变，只把 EXPR 树该叶子 token 改成另一个等长 ASCII 唯一名（如 `InfanterieTransitXXX`；或改值为 0.0/100.0 做极端值），启动看日志/UI/行为异常。需自写 EXPR/TRAN 改写（仓库无现成工具，仅规格）。异常 → 消费者按 EXPR 路径查；无反应 → 名字未被本构建消费。

**open questions**（完整列表见 JSON）：`InfanterieTransitionTime` 到底指哪种过渡、单位是否秒；EXPR 导出层是否真被运行期按名查表；#125794 与 Common 同值是否只是默认副本；混合 Int/Float 的 pair 是否被引擎按数值读取；为何复用 dico key/枚举整数；TEugB 的 `B` 缩写与动态值选项生态的关系；读取三个对象/C++ 代码点在哪。

---

## 8. 证据、来源与复现

### 8.1 数据指纹与关键计算

- `data/ndf/everything.ndfbin` = 1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 30,362 STRG / 16,219 TRAN / 30,258 top-level；EXPR 15,874 条路径全部唯一；全库 385,812 个 ObjectReference 槽位（递归 List/MapList/Map 含 key/value）。本档所有计数为只读重算。
- Schema：`schema_reference.json:29856–29875`；`docs/UNIT_SCHEMA.md:465`；`ndf_dictionary.json:3534`；旧 bigmek `component_audit.json`（TEugBFloat：count 3、sample_ids [123133,125800,125802]、Value type 5、numeric_range [0.2,1.0]、documented=False / missing_props ['Value']）。
- 3 实例（id, 值, bits, top, EXPR, 入度）：如上 §2 表。`#123133` 位于 TEugBInteger 全局常量区之后、ModelFile_* 之前；OBJE 偏移：`#123133` 18203017 / Value 18203029；`#125800` 18609892 / 18609904；`#125802` 18609932 / 18609944。
- EXPR：1 条 / 1 top-level；路径 `$/GFX/Everything/InfanterieTransitionTime`；另两个 None。全族 top=export 2846=2846。
- 入边：2 条（125795 Value[1]→125800；125796 Value[1]→125802）；target 分布 {123133:0, 125800:1, 125802:1}；source 只有 2 个 TEugBListPBaseClass；非 TEugB 来源 0；出边 0。
- T-34 闭包：295 对象 / 107 类；TEugB*=0；含 Common #47511、Cadavre #47335；#47511 内联 `SuppressDamagesRegenRatio = [(1.0,0.2),(10.0,0.5),(30.0,1.0),(40.0,2.0),(50.0,3.0)]`。
- 默认曲线：`#125794` top / EXPR `DefaultSuppressDamagesRegenRatio` / 0 入边；五对见 §2.2；152/152 Common 有 prop 776，145 默认 + 7 变体（2+2+2+1）见 §2.2；无字段边。

### 8.2 RTTI / EXE 只读证据

- `data/orig/WarGame3.exe.orig`：30,103,040 B；SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`（与既有深档同一构建；未改、未启动）。
- 类名注册块 0x154d478 起（`_CPP` 与类名成对）：`TEugBFloat_CPP @0x154d518`、`TEugBFloat @0x154d4c4`；`TEugBFloat2/3/4/4x4`、`TEugBDouble`、`TEugBInteger`、`TEugBWideString` 等相邻。
- RTTI：`.?AVTEugBFloat@Eugen@@ @0x19e8e80`；`.?AVTInScopeMetaClass@TEugBFloat@Eugen@@ @0x19e9204`；`.?AVTEugBMutableFloat@Eugen@@ @0x19e9238`。`re_rtti.txt` 行 365 / 389 / 390（TEugBBase L354；同族 Float2/3/4/4x4 L361–364）。
- traits：`TPropertyTraits<refptr<TEugBFloat>>` 等（re_rtti.txt:2340–2343、2406、9585–9587、10270–10271、10307；同族 mutable 2637–2640、2695）。
- **字符串搜索**：完整 `InfanterieTransitionTime` 的 ASCII 与 UTF-16LE 均 **0 命中**；同族所有实例的导出名在 EXE 也未出现。唯一 `TransitionTime` 子串 `TransitionTimeInSec`（0x15d8ac4）属于 `TDualStateActivableControlUsingCameraHeight`（0x15d8b0c）与 TransitionHeight/TransitionHysteresis 等 UI 字段，无关。
- 边界：只做字符串/RTTI 局部检查，未做函数级反汇编；无法证明这 3 个实例的运行时用途。

### 8.3 来源

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json:29856–29875`；`docs/UNIT_SCHEMA.md:465`；`data/reports/ndf_dictionary.json:3534`；`data/reports/schema_classes.json`。
- `docs/modules/deep/TEugBListPBaseClass.json/.md`（§2.4 五对与 #125794、§3.1 出边表、§3.2 入边、§3.5 共享）；`TEugBInteger.json/.md`（全局常量、dico key）；`TEugBWideString.json/.md`（家族 6 类 2,882 的框架；其 §4.3 `[int,float]` 粗表述在本档/List 档被纠正）。
- `docs/NDF_DATA_GRAMMAR.md:50–59,79`；`docs/UNIT_AUTHORING_GUIDE.md:75–91,116–146`；`core/ndf.py:67–110,238–330`；`core/ndf_edit.py:56–85`；`core/ndf_build.py:52–136`。
- `archive/shelved/reverse_engineering/re_rtti.txt:354,365,389–390,2340–2343,2406,9585–9587,10270–10271,10307`；`archive/shelved/projects/_ref/tk/moddingSuite-master/ndfbin_reversing.txt:16,48`（0x05 single float；TEugBMutableInt2 的 Value 例）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:37`；`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/values-and-ownership.md`（Value controls / Unset ≠ 0；一般规则）。
- 社区检索 2026-12-22：`ev1313/wgrd-cons-tools`、`ev1313/wgrd-cons-parsers` README 仅通用 WGRD 文件解析工具，未提 EugB/TEugBFloat；本地 `archive/research` 的 WGRD-Mod-Toolkit-src、rd_mod-src、WRG-Patcher-src、WGRD-Mod-Manager-src 对 TEugBFloat / EugBFloat / InfanterieTransitionTime 0 命中；web_search 多关键词无相关命中（grep.app 429，GitHub code search API 401）。

### 8.4 复现片段

```python
# 入边：递归遍历所有对象所有 props 的 T_OBJECTREF/T_LIST/T_MAPLIST/T_MAP
# -> 125800:[(125795,'Value[1]')], 125802:[(125796,'Value[1]')], 123133:[]
# 五个 pair（TEugBListPBaseClass 的 prop 1990）：
for lid in (125795, 125796):
    print([(it.value[0], n.classes[n.objects[it.value[0]].class_id],
            n.objects[it.value[0]].props[0][1].value)
           for it in dict(n.objects[lid].props)[1990].items])
# -> [(123122,'TEugBInteger',1),(125800,'TEugBFloat',0.2)]
#    [(125801,'TEugBInteger',10),(125802,'TEugBFloat',0.5)]
# Common 内联（prop_id 776）：
pid = 776
objs = [o for o in n.objects if any(p == pid for p, _ in o.props)]  # 152
# Counter(...) -> 145 default [(1.0,0.2),(10.0,0.5),(30.0,1.0),(40.0,2.0),(50.0,3.0)] + 7 variants
```

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- 社区检索（2026-12-22）：ev1313/wgrd-cons-tools 与 ev1313/wgrd-cons-parsers 的 README 仅描述通用 WGRD 文件解析工具，未提 EugB/TEugBFloat（https://github.com/ev1313/wgrd-cons-tools 、 https://github.com/ev1313/wgrd-cons-parsers ）；本地 archive/research 的 WGRD-Mod-Toolkit-src、rd_mod-src、WRG-Patcher-src、WGRD-Mod-Manager-src 对 TEugBFloat/EugBFloat/InfanterieTransitionTime 均 0 命中；web_search 以 "InfanterieTransitionTime"、"TEugBFloat"、"WGRD EugB" 等查询无相关命中（grep.app 429、GitHub code search API 401，未做代码全文检索）
