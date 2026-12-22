# TIntrinsicCall_NParam · 固有调用·N参数（Evaluable · ToVector）（深度档案）

> 状态：`needs_test`（静态数据 + 文档/RTTI/EXE 字符串研究完成，未进游戏） · 置信度：**确定（结构/分布/引用图）**；`Intrinsic` raw 182 = ToVector、以及标量→向量语义为**高可信推断** · 作者：`deep-intrinsicn-b` · 2026-12-22
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 1,996 属性，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`）只读解析 + `data/reports/schema_reference.json` + `data/editor/project.json` + RTTI + `WarGame3.exe` 字符串 + WSD。
> **没有启动游戏；下文 tests 全部是待执行规格（not_run）。**
> Timeline：`tree=tree-e9f89db125b1e7f9` / `tasks=deep-375`。
> ⚠ `Intrinsic` 的 182 是 **EvaluableIntrinsics 枚举内码（=ToVector）**，**不是 TRAN 下标**：`n.trans[182] = FX_Binder_Deplacement_Roues` 会误导；ToVector 的 TRAN 下标是 194。与 2Param/3Param 的 errata 同一模型（§2.1）。

---

## 0. 一句话

`Eugen::Evaluable` 表达式树里的 **N 参数内建调用**：全库只有 **2 个实例（#106161 / #106162，相邻 ID）**；`Intrinsic` raw = 182（= ToVector），`Params` 是 3 个 `TConstantInteger` 的**有序列表**，把 3 个标量组成一个 3 维向量。两者分别是 **ToVector(0,0,0)** 与 **ToVector(1,1,1)**，只被 3 个 `float3` 的 `TPinnableValue.InitialValue` 引用：`fx_leurre` 干扰弹链的 `parInitialSpeed`（#106161）、`parColor`（#106162），以及全局 impact 链的 `parRadius`（#106161）。**不是单位模块，T-34-85M 不可达。**

- **2 个实例**（与 `schema_reference.json` 一致），两个声明属性 **2/2 填满**：`Intrinsic`、`Params`；**没有 `_ShortDatabaseName`**、没有 `ClassNameForDebug`、**0 个 top-level**。
- `Intrinsic` raw **182 ×2**（唯一值）→ **ToVector**；`Params` 长度 **3 ×2**。
- **入边 3 条** → 3 个 PV（同一 `TPinnableValue.InitialValue`）；**出边 6 条 → 2 个不同目标**（都是 `TConstantInteger`）。
- 宿主 2 族：**fx_leurre 干扰弹外观链**（307 个单位共享）与 **TMimeticWorldDescriptor #113619 的全局 impact 子树**（21 个 TActionCall 共用）。
- T-34 `#19914` 的 295 对象闭包里 **0 个本类**（只有 1 个兄弟 `TIntrinsicCall_2Param` #108478）。

---

## 1. 它做什么：N 元 intrinsic 求值节点 → ToVector 三维向量

RTTI 把本类写在 `Eugen::Evaluable` 命名空间：

- `archive/shelved/reverse_engineering/re_rtti.txt:14110-14113` → `TIntrinsicCall_1Param / 2Param / 3Param / NParam @Evaluable@Eugen`（14113 是本类）。
- 同段 14109-14113 还有 `TFunctionCall`、`TFunctionDeclaration`、`TAlias`。

**结构（只有两个字段）**

```text
TIntrinsicCall_NParam
├─ Intrinsic : TransTableReference   2/2 = 182  →  EvaluableIntrinsics 内码 ToVector
└─ Params    : List                   2/2 长度 3 →  3 个 ObjectReference（Evaluable）
```

**两个实例重建**

```text
#106161  TIntrinsicCall_NParam  (Intrinsic raw=182 → ToVector)
   ├─ Params[0] → TConstantInteger #160  (0 属性，当作 0)
   ├─ Params[1] → TConstantInteger #160
   └─ Params[2] → TConstantInteger #160
   = ToVector(0,0,0)
     ├→ TPinnableValue #99988  parInitialSpeed (float3)   [fx_leurre]
     └→ TPinnableValue #113706 parRadius       (float3)   [global impact]

#106162  TIntrinsicCall_NParam  (Intrinsic raw=182 → ToVector)
   ├─ Params[0..2] → TConstantInteger #102  (Value = 1)
   = ToVector(1,1,1)
     └→ TPinnableValue #99989  parColor (float3)          [fx_leurre；仅在 LocalVariables]
```

**为什么读作 ToVector**

1. **WSD 文本**（`archive/research/rd_mod-src/.../ztz99a_chi/source/units/`）：
   - `XJU9_J20_CHI.unit.wsd:1068-1075`、`XJU9_KJ2000_CHI.unit.wsd:1018-1025`：
     `parInitialSpeed : float3 = TIntrinsicCall_NParam ( Params : [ &object_165 ×3 ] Intrinsic : $/System/EvaluableIntrinsics/ToVector )`
     `parColor : float3 = TIntrinsicCall_NParam ( Params : [ &object_173 ×3 ] Intrinsic : $/System/EvaluableIntrinsics/ToVector )`
   - 同文件里 `object_165` 是**空 TConstantInteger**（837-838），`object_173` 是 `TConstantInteger(Value=1)`（847-848）——与本库 #106161 的 #160×3、#106162 的 #102×3 **逐项同形**。
2. **RTTI / EXE**：`re_rtti.txt:14906-14926` 有 6 个 `TTypedNAryEvaluableWithEvaluator<TEvaluatorToVector<…>>` 特化：
   - `<H,3>`（14906-14909：含 `TFixedArityTypedEvaluableWithInplaceValues<EugVector<H,3>,3>`）、`<H,2>`（14910-14913）、`<H,1>`（14914-14916）
   - `<M,3>`（14917-14920）、`<M,2>`（14921-14923）、`<M,1>`（14924-14926）
   - `H=int32`、`M=float`；说明一个 N 元节点把 N 个标量合成 `EugVector<T,N>`。
   - `WarGame3.exe`（`data/orig/WarGame3.exe.orig`，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）的字符串/RTTI 扫描同样有 `TEvaluatorToVector`、`ToVector`（offset 23244000）和 6 个特化符号。
3. **枚举内码模型**：2Param 的 31–38/266–268、3Param 的 30、1Param 的 37 已由 3Param 深档/errata 建立为 `EvaluableIntrinsics` 内码；NParam 的 raw 182 是同一序列里的 **ToVector**。按 TRAN 下标读会得到 `n.trans[182] = FX_Binder_Deplacement_Roues`（“车轮位移绑定”），与上下文、类型、公式都不符——这是和 2Param/3Param 同一类误读。

**不是数组下标、不是二元/三元运算**：本类没有 `_ShortDatabaseName`，也没有 Param0/1/2；全部实参都在可变长 `Params` 列表里。`Params` 里的项是 `ObjectReference → Evaluable`，不是值；可重复引用同一个对象（原版 3 项全指同一个 `TConstantInteger`）。

---

## 2. 声明属性（全部 2 个）

| 属性 | 类型 | 填充 | 一句话 |
|---|---|---:|---|
| `Intrinsic` | `TransTableReference` | **2 / 2** | `EvaluableIntrinsics` 枚举内码，raw **182 = ToVector**（不是 TRAN 下标；见 §2.1） |
| `Params` | `List` | **2 / 2** | 有序实参列表，长度 3：`[#160,#160,#160]` / `[#102,#102,#102]`（Evaluable 引用） |

`data/reports/schema_reference.json` 条目：`objects: 2`；`Intrinsic` = `used 2 / total 2 / fill 1.0`，samples `["TRAN FX_Binder_Deplacement_Roues"]`；`Params` = `used 2 / total 2 / fill 1.0`，samples `["List[3]"]`。本次只读重解析：`class_id=232`，PROP ids **1409=Params / 1410=Intrinsic**，两个对象都**有且仅有**这 2 个属性；无 `ClassNameForDebug`；两个 `top=False`。

> ⚠ 与 2Param/3Param 头号差异：**本类没有 `_ShortDatabaseName`**。不要照搬 4 属性模板，也别给它补 `BinopCall_"[]"`。

### 2.1 `Intrinsic`：raw 182 = ToVector（EvaluableIntrinsics 内码）

- 2/2 实例 raw 都是 **182**；上下文是 3 个 `TConstantInteger` 标量 + `float3` 消费 PV；WSD 文本写作 `$/System/EvaluableIntrinsics/ToVector`。
- **不是 TRAN 下标**。同一个数字按 `n.trans` 读会变成：

| 读法 | 字面字符串 | 说明 |
|---|---|---|
| `Intrinsic` raw 182（语义） | **ToVector** | EvaluableIntrinsics 内码；本类唯一值 |
| `n.trans[182]`（误读） | `FX_Binder_Deplacement_Roues` | “车轮位移绑定”，与本类上下文无关 |
| `n.trans[194]`（ToVector 的 TRAN 下标） | `ToVector` | 这是字符串池下标，**不要**填进 `Intrinsic` 字段 |

- 与兄弟类的枚举内码对照（由 2Param/3Param 深档与 errata 建立）：

| 类 | raw 值 → 语义 |
|---|---|
| `TIntrinsicCall_3Param` | 30 → ifte（三目） |
| `TIntrinsicCall_2Param` | 31 Mul、32 Greater、33 Add、34 Sub、35 Div、36 Lesser、37 round、38 Equal、266 And、267 GreaterEqual、268 Or（推断） |
| `TIntrinsicCall_1Param` | 37 → round（推断，唯一实例 #196） |
| `TIntrinsicCall_NParam` | **182 → ToVector**（本类唯一值，2/2） |

### 2.2 `Params`：3 个标量求值器的有序列表

- 类型是 `List`（元素为 `ObjectReference` → Evaluable），**不是** `MapList`、不是 `Param0/1/2`。
- #106161 的 `Params[0..2]` 均 → `#160`（`TConstantInteger`，**0 属性**）；#106162 的 `Params[0..2]` 均 → `#102`（`TConstantInteger`，`Value=1`）。
- 同一对象可以重复出现（原版 3 项全指同一个常量）：3 项是 3 条引用边，不是“1 项”。
- RTTI 的 `TEvaluatorToVector<T,N>` 有 N=1/2/3 特化，但 **NDF 数据只有 N=3**；没有 1 项、2 项或空列表样本。
- 原版两个实例三个分量全相同，所以**看不出分量顺序**；推测列表顺序 = x,y,z（未测）。

### 2.3 关于 `#160` 的“0”

`#160` 是 `TConstantInteger` 且 `props=[]`（0 个属性），全库**没有**显式 `Value=0` 的 `TConstantInteger`。把它当作 0，是以下几处一致指向的**推断**：

- 本类 #106161 的 3×#160 与 #106162 的 3×#102(=1) 成对出现，像 (0,0,0) vs (1,1,1)；
- 2Param 里 `>= #160`、`== #160`；3Param 的 0 档分支返回 #160；`TFunctionDeclaration #136 TypeValueEvaluator.Code = #160`；
- `rd_mod` 笔记把 `parInitialShotDelay` 的 #160 述为“缺省 float 零”；
- 但 Toolkit 文档说 Unset≠零、回退依字段；**未实测**（见 `intrn_t02`）。

---

## 3. 两个实例与分布

| # | `Intrinsic` | `Params` | 表达式（推断） | 直接消费者 |
|---:|---:|---|---|---|
| **106161** | 182（ToVector） | `[#160, #160, #160]` | `ToVector(0,0,0)` | PV `#99988 parInitialSpeed`、PV `#113706 parRadius` |
| **106162** | 182（ToVector） | `[#102, #102, #102]` | `ToVector(1,1,1)` | PV `#99989 parColor` |

- ID 相邻（106161、106162），共 2 个；无 `ClassNameForDebug`；都不是 top-level。
- `Params` 项边 6 → 2 个不同目标（#160、#102）；**向下闭包**：`#106161+#160`=2 对象、`#106162+#102`=2 对象（并集 4）。
- **入边 3 条** → 3 个 `TPinnableValue`（2 个不同 NParam）；0 孤儿。

---

## 4. 引用关系与宿主链

### 4.1 直接入边（3 条，全部是 `TPinnableValue.InitialValue`）

| 父 PV | 变量名（`_ShortDatabaseName`） | `ExpectedType` | `InitialValue` | 该 PV 的入边数 |
|---|---|---|---|---:|
| `#99988` | `parInitialSpeed` | `float3` | **#106161** | 3（#89562.LocalVariables、#91901.LocalVariables、#99992.NamedParams） |
| `#99989` | `parColor` | `float3` | **#106162** | 2（#89562.LocalVariables、#91901.LocalVariables） |
| `#113706` | `parRadius` | `float3` | **#106161** | 42（21 个 TActionCall × LocalVariables + NamedParams） |

- 没有其它类/属性直接引用本类（全库递归扫描）；也不由 TFunctionDeclaration.Code / TActionCall.NamedParams 直接指。
- 3 个 PV 的 `ExpectedType` 都是 `float3`，输入的 Params 却是 `TConstantInteger`（int32）→ 有类型转换/提升问题（§9）。

### 4.2 出边（6 条 → 2 个不同目标）

| NParam | Params 项 | 目标 | 目标属性 |
|---|---:|---|---|
| #106161 | 3 | `#160`（×3） | `TConstantInteger`，0 属性（当作 0） |
| #106162 | 3 | `#102`（×3） | `TConstantInteger`，`Value=1` |

- `Intrinsic` 的 182 不是对象引用，不产生对象边；本类**不引用**任何 PV / 模块 / 单位 / 资源 / 其它 IntrinsicCall。

### 4.3 宿主 A：`fx_leurre` 干扰弹外观链（307 个单位）

```text
307 × TUniteAuSolDescriptor（Modules 槽；例 Unit_F15C_Akef #20617、Unit_Chamsuri #20261、Unit_F16A_Netz #20632）
  → TApparenceModelModuleDescriptor (307)  [Modules→ApparenceModel…的 module]
  → Depiction → TTimelyReceiverFactoryCarrier (307)
  → DepictionTemplate → TDepictionTemplate (307)
  → Actions 的 ['fx_flare'] 键
      → TSequencingActionHappening #73876  (300 个模板：270 固定翼 + 30 舰船)
      → TSequencingActionHappening #77978  (7 个模板：7 架 F-15)
  → ActionDescriptor → TActionDescriptorLaunchEffetOnSousMobile
      #89562 (SousMobile='fx_leurre')   /   #91901 (SousMobile='fx_leurre_1')
  → LocalVariables 6 个 TPinnableValue：
      #99986 parIntensite=1
      #99987 parTaille=1
      #99988 parInitialSpeed (float3) → #106161
      #99989 parColor       (float3) → #106162
      #99990 parTimeBetweenFlare=0.5
      #99991 parSweepAngle=空#160→0
  → EffetToLaunch → TActionCall #99992
      Action = TRAN[120] FX_Tir_Rocket_S5
      NamedParams（5 项）：parIntensite→#99986、parTaille→#99987、
                            parInitialSpeed→#99988、parSweepAngle→#99991、
                            parTimeBetweenFlare→#99990
      ⚠ 没有 parColor（#99989 只在 LocalVariables）
```

- **2 个描述符 #89562/#91901 共用**同一组 `LocalVariables` 和同一个 `TActionCall #99992`；只有 `SousMobile` 不同。
- **307** 个 TDepictionTemplate / TApparenceModelModuleDescriptor / 直接单位都恰好一对一（307 条 TTimely…链）。300 模板（#73876）+ 7 模板（#77978）来自 TFlareModuleDescriptor_MW 深档的拆分（270 固定翼 + 30 舰船；7 架 F-15）。
- **parColor 没在 NamedParams 里**：在数据中 #99989 的入边只有 2 个描述符的 LocalVariables；#106162 是否被求值未知（§9，`intrn_t04`）。
- `#106161` 是 fx_leurre 与 impact 两套系统共用的同一个对象（不是拷贝）。

### 4.4 宿主 B：`TMimeticWorldDescriptor #113619` 的全局 impact 子树（21 个 TActionCall）

```text
TMimeticWorldDescriptor #113619   (全库唯一；top=True；0 条对象入边)
  Happenings (MapList, 4 键)：
    'impact'             → TCompositeHappening #113622
    'impactWithoutSound' → TImpactHappening #113623
    'Bushmaster'         → TContinuousSoundImpactHappening #113620
    'Mitrailleuse'       → TContinuousSoundImpactHappening #113621
  #113622.SubHappenings = [#113623 (画面层), #113629 (声音层)]
  TImpactHappening #113623  (闭包 55 对象；21 TActionCall、21 TSequencingActionHappening、4 TSelectHappening、5 PV、2 TConstantInteger、1 NParam)
    → … → 21 个 TActionCall
        LocalVariables 与 NamedParams 都指同一组 5 个 PV：
          #113703 parPower   (float; InitialValue #184=5)
          #113704 parPosition
          #113705 parDirection
          #113706 parRadius  (float3; InitialValue #106161)   ← 本类
          #113707 parTerrain (float)
        #113706 入边 42 = 21 个 TActionCall × 2 个属性槽
```

- 21 个 TActionCall：直接 14 个 `#113662…113682` + 经 4 个 TSelectHappening 的 7 个 `#113708…113714`。Action 有 13 个 UI/镜头/材质类（Typeface3D_Default #113662、Zoom34 #113663、Zoom3ForWG #113664、Zoom2ForWGandUpper #113665、Zoom1 #113668、Typeface3D_Bold_CompensatePostProcess #113671、MaterialInterface2D_BlendOverlay_CompensatePostprocess #113672、Scene_3D_Principale #113673、LayerArray_Labels #113674、Typeface3D_Default_CompensatePostProcess #113677、MaterialText_CartoucheText3DBordureDefined_Compensate3DPostProcess #113679、Typeface3D_Bold #113680、IngameCameraMoverHelperProxy #113681）和 8 个 Fx/WorldImpact 类（Fx_BulletOnGroundUnit #113682、Fx_BulletOnAirUnit #113708、New_Water_Impact_Binder #113709、WorldImpact_CanonAP_MissUnit_MissCollider_NearGround #113710、Fx_APShellOnAirUnit #113711、WorldImpact_CanonHE_FarGround #113712、WorldImpact_HE_Artillery_NearGround_MissCollider #113713、WorldImpact_ClusterBomb_OnGround #113714）。
- `#113623` 的入边 2 条（`#113619.Happenings['impactWithoutSound']` 与 `#113622.SubHappenings[0]`）；它同时是"impact"的 [0] 与"impactWithoutSound"的值。
- 这条子树是 **全局单例**、0 条单位/模板入边；TImpactHappening 深档指出它可能是主菜单/展示场景而未必是实战命中。

### 4.5 祖先计数与“1359 个单位”的读法

- 反向 ObjectReference BFS（含 T_MAP 内联）：**#106161 6448 个对象**、**#106162 6397 个对象**。
- 共同部分：307 TApparenceModelModuleDescriptor、307 TDepictionTemplate、307 TTimelyReceiverFactoryCarrier、2 TActionDescriptorLaunchEffetOnSousMobile、2 TSequencingActionHappening；以及大量外层容器（TLimitationPerUnit 2730、TWargameNationDeck 883、TTransportableModuleDescriptor 240、TShowRoomNdfDeckPack 101、TUnitSpawnInfos 75、TEugBListPBaseClass 70 …）。
- **TUniteAuSolDescriptor 祖先 1359**：其中 **307 个**直接拥有 ApparenceModelModuleDescriptor（fx_flare 链）；其余 **1052** 个是经 `TTransportableModuleDescriptor` 的装载/货物引用到达（例：`Unit_Monkija #19541 → TTransportableModuleDescriptor #21599 → Unit_Type_068_Yuqing #20290 → … → #99988 → #106161`）。**别把这 1052 个算成直接使用本类的单位。**
- 差异：#106161 的祖先有 1 TMimeticWorldDescriptor、1 TImpactHappening、21 个 impact TActionCall（TActionCall 总数 22 = #99992 + 21）、23 TSequencingActionHappening（fx_leurre 2 + impact 21）；#106162 的祖先没有 impact 分支、**0 个 TActionCall**，只有 fx_leurre 的 2 个描述符/2 个 sequencing。

### 4.6 T-34-85M：0 个本类

`Unit_T34_85M #19914` 的 295 个可达对象里：

- `TIntrinsicCall_NParam`：**0**
- `TIntrinsicCall_2Param`：1 个（`#108478`，DeathExplosionAmmo 烟链 `TPinnableValue(Radius) × 0.8`）
- `#89562 / #99988 / #106161 / #113619` 均不在闭包；T-34 没有 FlareModule/fx_flare 外观链。
- 当前 `data/editor/project.json`：0 个本类、0 个宿主对象；206 个 module 里没有本类。`/unit` 现阶段看不到它。

---

## 5. 怎么用 / 怎么改

**它不是“添加模块”那类东西**：0 个 top-level、不在任何单位 `Modules`、也不在 T-34 闭包；`core/assemble_model.py` 的 op（unit/module/ref/set_prop）没有表达式构造；`data/editor/project.json` 0 个本类。只能用通用 NDF 表编辑器 / 对象图导入。

实际改法（按优先级）：

1. **先找父槽**：本类的直接消费者只有 3 个 `TPinnableValue.InitialValue`（三个都是 `ExpectedType=float3`）：
   - `#99988 parInitialSpeed`（fx_leurre 的 `#89562/#91901.LocalVariables` + `TActionCall #99992.NamedParams['parInitialSpeed']`）→ #106161；
   - `#99989 parColor`（fx_leurre 的 `#89562/#91901.LocalVariables`，**不在 NamedParams**）→ #106162；
   - `#113706 parRadius`（全局 impact 的 21 个 TActionCall 共用；`LocalVariables` 与 `NamedParams` 都指它）→ #106161。
2. **只改叶子，不动骨架**：克隆 NParam → 把 `Params` 的三项改成新建 `TConstantInteger`（或 `TConstantFloat`）的克隆 → 把目标 PV 的 `InitialValue` 指向新 NParam。**不要**直接改共享的 `#160`（38 边/36 父）或 `#102`（36 边/34 父）。
3. **想只改一个单位/动作 → 必须沿父链克隆**：
   - fx_leurre：克隆 `#89562/#91901`、`#99988/#99989`、`#106161/#106162` 以及 `TDepictionTemplate → TSequencingActionHappening` 的整段；`#73876` 有 300 个模板父、`#77978` 7 个，`#89562/#91901` 共用 `#99988/#99989/#99992`，**不要动共享对象**。
   - impact：克隆 `#113706` + `#106161` 并只改所需 TActionCall 的 `LocalVariables`/`NamedParams`；21 个调用共享 5 个 PV（#113703–#113707），`#113619` 是全局单例。
4. **新建/复制 NParam**：以 #106161 或 #106162 为模板，属性只有 2 个：
   - `Intrinsic`：保持 raw **182**（WSD 写法 `$/System/EvaluableIntrinsics/ToVector`）；**不要**写成 194（TRAN 下标）或字符串。
   - `Params`：List 放 3 个 Evaluable 引用的标量（当前样本是 `TConstantInteger`）。三项可以分别指向不同对象；原版三项全指同一个对象是合法写法。
   - 不要加 `_ShortDatabaseName`、Param0/1/2（本类没有这些声明属性）。
5. **接回 PV**：改 `InitialValue` 指针即可；新增变量时同时进 `LocalVariables` 与（若动作按名读取）`NamedParams`。`parColor` 只在 `LocalVariables` 里——不能凭它推断“不列 NamedParams 也能用”（未测）。
6. **类型**：三个 PV 都是 `ExpectedType=float3`，原版却用 `TConstantInteger`（int32）作为 Params。RTTI 同时有 `ToVector<int,N>` 与 `ToVector<float,N>` 特化；int→float3 是消费端强转还是实例化 float evaluator 未知。**缺省照抄原版 int 常量**；要换 float 先做 `intrn_t03`。

---

## 6. 坑（pitfalls）

1. **`Intrinsic` 是枚举内码，不是 TRAN 下标**：raw 182 读作 ToVector。`n.trans[182] = FX_Binder_Deplacement_Roues` 是误读；`n.trans[194] = ToVector` 是字符串池下标，**不要**填进字段。沿用 2Param/3Param 的 errata 模型；拷贝时保持 raw 182。
2. **本类没有 `_ShortDatabaseName`**：只有 `Intrinsic` + `Params` 两个属性；别从 2Param 模板照搬 4 属性，别补 `BinopCall_"[]"`，也别补 Param0/1/2。
3. **两个实例的 3 个 Params 都指向同一个对象**： (0,0,0)/(1,1,1) 看不到分量顺序；不要认为 ToVector 只接受均匀向量。RTTI 有 N=1/2/3 特化，NDF 只有 N=3 样本。
4. **`#160` 不是显式 0**：它是 0 属性空 `TConstantInteger`，“当作 0”只是推断；它全库 38 边/36 父；`#102`=1 36 边/34 父。直接改会外溢到 2Param/3Param/其它 PV/TActionCall。
5. **共享**：#106161 同时被 PV #99988 与 #113706 用；#113706 有 42 条入边（21 个 TActionCall × 2 槽）；#106162 的 PV #99989 被 2 个 fx_leurre 描述符共用。改 #106161 会影响 **fx_leurre 与全局 impact 两个无关系统**。
6. **fx_leurre 链 307 个单位共享**：#73876 300 个模板（270 固定翼 + 30 舰船）、#77978 7 个（7 架 F-15），再汇到 #89562/#91901→#99988/#99989。别在共享链上直接改来做“只改一架飞机”的实验。
7. **impact 链是全局单例**：#113619 top=True、0 入边；21 个 TActionCall 共享 #113703–#113707。改 #106161 或 #113706 = 改全游戏（如果它真被求值）。
8. **parColor 没被 NamedParams 引用**：#99989 只在 #89562/#91901.LocalVariables；#106162 是否会被求值/影响颜色未知（可能引擎按名注入，也可能死声明）。别拿“改 parColor 没变”就断定 ToVector 错。
9. **类型错配**：`ExpectedType=float3` 而 Params 是 `TConstantInteger`；RTTI 有 int/float 两套 ToVector 特化；int→float3 的转换未测。别随意把 Params 换成 float。
10. **不是模块**：0 top-level、0 个 T-34 闭包、project.json 0 个、assemble_model.py 无表达式 op；`/unit` 模板里也没有。
11. **别与 2Param #108478 混淆**：T-34 的 DeathExplosionAmmo 烟半径公式是 `TIntrinsicCall_2Param #108478`（`Radius × 0.8`），不是 NParam；T-34 里 0 个 NParam。
12. **`Params` 是 List，不是 MapList**：顺序推测有意义（x,y,z）；别把列表写回成 map，也别把 3 项合并成 1 项（边数/arity 会变）。
13. **“N 参数”不代表有一般 N 的可变用法**：全库只有 3 参数实例，没有 1/2/0 参数样本；未知 arity 不要直接进生产数据。
14. **WSD 注意**：`object_165` 是空 TConstantInteger（不是 float 0），`object_173` 的 `Value=1` 是 int；把 (0,0,0)/(1,1,1) 写成 3 个 `TConstantFloat` 会改变类型，原版是 int 常量。

---

## 7. 证据与来源

**只读数据（全部从 `data/ndf/everything.ndfbin` 重算）**

- `schema_reference.json`：objects 2；`Intrinsic`/`Params` 均 used 2 / total 2 / fill 1.0；samples 见 §2。
- 重解析：class_id 232；PROP 1409=Params、1410=Intrinsic；两实例各有且仅有这 2 个属性；都 `top=False`、无 `ClassNameForDebug`。
- 实例值：#106161 `Params=[#160,#160,#160]`，`Intrinsic=182`；#106162 `Params=[#102,#102,#102]`，`Intrinsic=182`；#160 是 0 属性 `TConstantInteger`，#102 的 `Value=1`。
- 入边 3、去重 3 个 PV（全部 `InitialValue`）；出边 6 → 2 个不同目标；0 孤儿/0 top-level。
- 祖先：#106161 6448；#106162 6397；307 个 TApparence/TDepictionTemplate/TTimelyReceiver；1359 个 TUniteAuSolDescriptor（307 直接 + 1052 经 TTransportableModuleDescriptor）。
- T-34 闭包 295 个对象、0 个 NParam、1 个 2Param (#108478)；`project.json` 0 个本类/宿主。

**宿主链交叉**

- fx_leurre：`TActionDescriptorLaunchEffetOnSousMobile #89562/#91901` → `LocalVariables #99986..#99991` → PV #99988/#99989 → #106161/#106162；`TActionCall #99992`（FX_Tir_Rocket_S5）的 5 个 NamedParams 不含 parColor；`#73876` 300 模板 / `#77978` 7 模板（合计 307 个 TDepictionTemplate → 307 个单位）。
- impact：`#113619`（top=True，0 入边）→ `#113622` → `#113623`（同时为 impactWithoutSound）→ 21 个 TActionCall（14 直接 + 7 经 select）共享 #113703–#113707；#113706 入边 42 = 21×2。
- 深档交叉：TFlareModuleDescriptor_MW（307/315 有 fx_flare；270 固定翼+30 舰船+7 架 F-15）、TImpactHappening（#113619→#113623；21 TActionCall）、TActionDescriptorLaunchEffetOnSousMobile（6 变量、#99992 只命名 5 个）、TConstantInteger（NParam 6 边）、TPinnableValue（InitialValue 3 条 NParam）。

**RTTI / EXE / WSD**

- `re_rtti.txt:14113` `TIntrinsicCall_NParam@Evaluable@Eugen`；`:14110-14112` 是 1/2/3Param。
- `re_rtti.txt:14906-14926`：`TTypedNAryEvaluableWithEvaluator<TEvaluatorToVector<H,3/H,2/H,1/M,3/M,2/M,1>>` 及基类 `TBaseTypedNAryEvaluableWithEvaluator` / `TBaseBaseTyped…` / `TFixedArityTypedEvaluableWithInplaceValues<EugVector<…>,N>`。
- `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`）字符串/RTTI 扫描：`TEvaluatorToVector` 名字表、`ToVector`（offset 23244000）与 6 个特化符号；`EvaluableIntrinsics` 路径串只出现在 `GoodPrecisionRcp` / `IntrinsicOperatorMul` 两条（23228129/23228273）。
- WSD：`XJU9_J20_CHI.unit.wsd:837-848,1068-1075`；`XJU9_KJ2000_CHI.unit.wsd:787-800,1018-1025`（`Intrinsic : $/System/EvaluableIntrinsics/ToVector`；object_165 空、object_173=1）。
- 旧浅层：`docs/modules/03-visual.md:240`（`InitialValue … TIntrinsicCall_NParam 3`）、`docs/UNIT_SCHEMA.md:484`（`| TIntrinsicCall_NParam | 2 | 2 | Intrinsic, Params |`）。

**社区与仓库文档**

- Toolkit `parameters/movement-sensors.md:78-92` 的 Flares 节只讲 `TimeBetweenFlare` / `ProjectileSpeed` / `SweepAngle` 等，**无** `TIntrinsicCall_NParam` / `EvaluableIntrinsics` / `ToVector` 条目。
- Mod-SDK `parameters/*` 全量、rd_mod-src 的 `docs/*` 全量 grep：无 TIntrinsicCall_NParam / ToVector / EvaluableIntrinsics / parColor / fx_leurre 命中（仅两个 mod unit WSD 有 ToVector）。
- web_search `TIntrinsicCall_NParam` / `EvaluableIntrinsics ToVector` / `TEvaluatorToVector` / `fx_leurre parColor`：无相关公开资料。
- 查过 `docs/SCRIPTING.md`、`docs/SCRIPT_DSL.md`、`docs/modules/00-overview.md`：讲场景脚本/总览，无 Evaluable/NParam 说明。
- 完整 sources 列表见 JSON（20 条）。

**数据文件的哈希**：`everything.ndfbin` 1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`。

---

## 8. 待测实验（全部 `not_run`）

| id | 规格 | 期望/判别 |
|---|---|---|
| `intrn_t01_tovector_semantics_order` | 克隆一个单位的 fx_flare 链（#73876/#89562/#99988/#99989/#106161/#106162 等，勿动共享）；把克隆 Params 的三个 #160 换成 3 个新建 TConstantInteger（非对称值，如 100000/200000/300000 或 (300000,0,0)），改克隆 #99988.InitialValue 指过去，触发 flare。 | 若 ToVector 按 Params 顺序组成 (x,y,z)，初速/方向随非对称三项变；比较排列可定 x/y/z 顺序。完全无变化则先查 parInitialSpeed 是否被消费。 |
| `intrn_t02_empty160_is_zero` | 克隆 #106161，Params 三项改指新建 TConstantInteger(Value=0)，不要改共享 #160；同一克隆链与原版 #160×3 比 parInitialSpeed 求值/视觉。 | 等价→支持 #160=0 / ToVector(0,0,0)；不等价→空常量在本类有 Unset 语义。 |
| `intrn_t03_int_to_float3_coercion` | 克隆 #106162，Params 改指三个新建 TConstantFloat（如 0.25/0.5/0.75），接到 float3 PV 的克隆 #99989.InitialValue；加载并触发。可对照混合 int/float 参数。 | 若接受→`TEvaluatorToVector<M,3>` 分支可用；若报类型错→原版 int→float3 是消费端强转，不能随意换 float。 |
| `intrn_t04_parcolor_consumed` | 克隆 fx_leurre 链，把克隆 #99989.InitialValue 改成各分量不同的 ToVector 新 NParam（如 (1,0,0)/(0,1,0)），保持 #106161 不变；触发 flare 看颜色。 | 颜色变→LocalVariables 的 parColor 确实被按名注入；不变→可能死声明或对颜色无效（#99992 NamedParams 没有它）。 |
| `intrn_t05_arity_1_or_2` | 克隆 #106161，把 Params 截成 2 项 / 1 项（ToVector<int,2>/<int,1>），接到 float3 PV（克隆 #99988）上，加载并求值。 | RTTI 有 ToVector<H,1..3>；能工作→按长度选特化且 N 泛化；报错→NDF 实际只支持 3。 |
| `intrn_t06_shared_parradius_clone` | 克隆 #113706 + #106161；只把 #113662 的 LocalVariables 与 NamedParams 的 parRadius 改指克隆 PV（NParam.Params 设非零如 42×3）；看其它 20 个调用是否仍指原 #113706。 | 只有 #113662 的绑定变→证明 42 条边共享；全变→检查是否误改共享 NParam/常量。 |
| `intrn_t07_intrinsic_field_read` | 保留 #106161 的 Params=[#160×3]；克隆上只把 Intrinsic 182 改成 30（ifte）或 37（round），接回克隆 #99988，观察是否报错/结果改变。 | 若报错/变→引擎读 Intrinsic；若无变化→可能按类/Params 数量直接选 ToVector（本类无 SDN 可对照）。 |

---

## 9. 未解问题（open_questions）

1. `Intrinsic` raw 182 = ToVector 是枚举内码模型的高可信推断（WSD + 1/2/3Param + 上下文），但**没有导出的 EEvaluableIntrinsics 枚举表或反编译字段读取证据**。182 是 “ToVector” 这一项，还是 `ToVector<int,3>` 专用项？6 个 `TEvaluatorToVector` 特化的选择依据（Params 个数？操作数类型？消费端 float3？）未知。
2. 引擎读 `Intrinsic` 还是按 “Params 有 3 项/类名” 直接选求值器？本类没有 `_ShortDatabaseName` 可对照（2Param 有 SDN 可比较）。需要 `intrn_t07`。
3. 空 `TConstantInteger #160` 是否真等于 0？本类 (0,0,0) 读法完全依赖它；全库没有显式 Value=0 的 TConstantInteger，Toolkit 又说 Unset≠零。需要 `intrn_t02`。
4. 原版消费 PV 的 `ExpectedType=float3`，但 Params 是 `TConstantInteger`；RTTI 同时有 ToVector<int,3> / ToVector<float,3>。引擎是 int 向量→float3 转换、按 float3 需求实例化 float evaluator，还是仅隐式提升？把 Params 换成 TConstantFloat 是否合法，未测。
5. ToVector 的分量顺序是否就是 Params 列表顺序（推测 x,y,z）？两实例三值相同，静态无法验证。
6. NParam 是否真能放 1/2 项（RTTI 有 ToVector<…,1>/<…,2>）？长度与所需维度不符时是加载报错、补零、截断还是当 0？NDF 只有 3 项样本。
7. `parColor` (#99989→#106162) 只在 LocalVariables，不在 #99992.NamedParams：会被引擎按名注入/求值，还是死声明？若从不求值，#106162 实际运行不到。
8. fx_leurre 的 parInitialSpeed/parRadius 是否真影响可见干扰弹？TFlareModuleDescriptor_MW 另有 ProjectileSpeed/SweepAngle，这条动作参数与 FlareModule 的注入关系、`#113619` 的 impact 子树是否在实战生效，都未实测。
9. 21 个 impact TActionCall（13 个 UI/镜头/材质 + 8 个 Fx/WorldImpact）共享 `parRadius=ToVector(0,0,0)`：这些调用是否只是主菜单/展示脚本？parRadius 对它们是否有意义？（TImpactHappening 深档认为该子树可能只用于菜单/展示，未定论。）
10. 为什么 `#106161` 同时给 parInitialSpeed（fx_leurre）与 parRadius（impact）？是同一对象的跨系统复用（都是 0 向量）还是有意共享？克隆时要知道它有两个不同的父 PV。
11. 只扫了 `data/ndf/everything.ndfbin`；其它 .ndfbin（scenario 等）或运行时 NDF 是否还有 TIntrinsicCall_NParam 未统计（WSD 的 mod 单位 J20/KJ2000 是文本示例，不在本库）。
12. ToVector 对负值/大整数/NaN 的行为，以及 int32→float32 的数值精度，未测。

---

## 附录 A — 2 个实例（全部字段）

| id | 类名 | 属性 | 值 |
|---:|---|---|---|
| 106161 | `TIntrinsicCall_NParam` | `Params` / `Intrinsic` | `[REF #160, REF #160, REF #160]` / `182` |
| 106162 | `TIntrinsicCall_NParam` | `Params` / `Intrinsic` | `[REF #102, REF #102, REF #102]` / `182` |

两者均 `top=False`、无 `ClassNameForDebug`、无 `_ShortDatabaseName`、无其它属性。

## 附录 B — 直接消费者与关键上游对象

| 对象 | 类型 | 关键字段 / 角色 |
|---:|---|---|
| 99988 | `TPinnableValue` | `_ShortDatabaseName=parInitialSpeed`, `ExpectedType=float3`, `InitialValue=#106161`；父：89562.LocalVariables、91901.LocalVariables、99992.NamedParams |
| 99989 | `TPinnableValue` | `_ShortDatabaseName=parColor`, `ExpectedType=float3`, `InitialValue=#106162`；父：89562.LocalVariables、91901.LocalVariables（无 NamedParams） |
| 113706 | `TPinnableValue` | `_ShortDatabaseName=parRadius`, `ExpectedType=float3`, `InitialValue=#106161`；42 条入边 = 21 TActionCall × 2 槽 |
| 89562 / 91901 | `TActionDescriptorLaunchEffetOnSousMobile` | `SousMobile='fx_leurre'` / `'fx_leurre_1'`；共享 LocalVariables（#99986–#99991）与 EffetToLaunch #99992 |
| 73876 / 77978 | `TSequencingActionHappening` | `ActionDescriptor=#89562` (300 模板) / `#91901` (7 模板)；由 `TDepictionTemplate.Actions['fx_flare']` 进入 |
| 99992 | `TActionCall` | `Action=TRAN[120] FX_Tir_Rocket_S5`；NamedParams 5 项，**无 parColor** |
| 113619 | `TMimeticWorldDescriptor` | 唯一实例；top=True，0 入边；Happenings 4 键；impact 子树的全局根 |
| 113623 | `TImpactHappening` | 入边 2；闭包 55 对象（21 TActionCall … 1 NParam #106161） |
| 113706 | `TPinnableValue` | 21 个 impact TActionCall 共用的 parRadius；见上 |
| 106161 / 106162 | `TIntrinsicCall_NParam` | 本类；Params→#160×3 / #102×3；Intrinsic=182 |

## 附录 C — 自检

在仓库根目录运行（Python：`C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe`，需 `$env:PYTHONIOENCODING='utf-8'`）：

```python
import sys, collections
sys.path.insert(0, "core")
import ndf
n = ndf.load("data/ndf/everything.ndfbin")
pname = {p.id: p.name for p in n.properties}
by = {o.id: o for o in n.objects}
cls = lambda i: n.classes[by[i].class_id]
parents = collections.defaultdict(list)

def walk(v, oid, prop):
    t = v.type
    if t == ndf.T_OBJECTREF:
        if v.value[0] in by: parents[v.value[0]].append((oid, prop))
    elif t == ndf.T_LIST:
        for it in v.items or []: walk(it, oid, prop)
    elif t == ndf.T_MAPLIST:
        for k, val in v.items or []: walk(val, oid, prop)
    elif t == ndf.T_MAP and v.items:
        walk(v.items[0], oid, prop); walk(v.items[1], oid, prop)

for o in n.objects:
    for pid, v in o.props:
        walk(v, o.id, pname.get(pid))

objs = [o for o in n.objects if cls(o.id) == "TIntrinsicCall_NParam"]
for o in objs:
    print(o.id, [(pname[pid],
                  v.value if v.type == ndf.T_TRANSTABLE else [i.value[0] for i in v.items])
                 for pid, v in o.props])
    print("  parents:", [(p, pr) for p, pr in parents[o.id]])
print("incoming edges:", sum(len(parents[o.id]) for o in objs))
```

输出：

```text
106161 [('Params', [160, 160, 160]), ('Intrinsic', 182)]
  parents: [(99988, 'InitialValue'), (113706, 'InitialValue')]
106162 [('Params', [102, 102, 102]), ('Intrinsic', 182)]
  parents: [(99989, 'InitialValue')]
incoming edges: 3
```

（全部统计的日期：2026-12-22；数据文件 SHA-256 见 §7。）
