# TCosmeticCaterpillarTrackOperatorDesc — 外观·履带行动作操作符描述（Tracks：高模履带贴图滚动算子）

> **状态**：`needs_test`（数据 + EXE 全部只读静态；**8 条 tests 全 `not_run`**） · **置信度**：确定（结构 / 字段 / 引用拓扑 / LOD / 覆盖）· 推测（可见行为） · **作者**：`deep-caterpillar` · **更新**：2026-12-22
> **1 实例**：`#59042` · **被 776 个模板 / 776 个单位引用**
> 机读版：[TCosmeticCaterpillarTrackOperatorDesc.json](../../../data/modules/deep/TCosmeticCaterpillarTrackOperatorDesc.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读全量重算 + `data/reports/schema_reference.json`；EXE 只读静态（pefile + capstone，`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`，30,103,040 B）。**未启动游戏、未改 NDF、未改 EXE。**

## 0. 一句话

**`TCosmeticCaterpillarTrackOperatorDesc` 是 `TDepictionTemplate.Operators` 里的「履带行走 / 履带贴图滚动」外观算子：唯一对象 `#59042`，唯一属性 `OperatorId='Tracks'`，无任何可调参数；被 776 个履带/两栖履带车辆模板共用，原版只在 `high` LOD 启用（mid/low/wrecked* 五档都由 `DisabledOperators` 里的 `'Tracks'` 关掉）。** 引擎静态线索指向硬编码的 `Chenille_Vscroll`；真正可见的行为尚未游戏实测。

| 口径 | 数值 |
|---|---:|
| 对象 | **1**：`#59042`（class_id **175**，top=True，无 `ClassNameForDebug`） |
| 声明属性 / 填充 | **1**：`OperatorId` 1/1（TableString，`strings[19804]='Tracks'`） |
| 出边 | **0** ObjectReference（整个对象只有一个 TableString） |
| 入边 | **776**，全部来自 `TDepictionTemplate.Operators`；776 个不同模板、每模板恰 1 次 |
| 模板 / carrier / 外观模块 / 单位 | **776 / 776 / 776 / 776**，逐级 1:1（无共享模板） |
| 覆盖率 | 776/5,175 模板 = 14.99%；776/14,168 Operators 项 = 5.48%；1/196 operator 对象 = 0.51%；776/2,204 地面单位 = 35.21% |
| 单位移动类型 | 5 履带 **516**、8 两栖履带 **258**（774/774 履带车全覆盖）+ 7 两栖轮 **2** 异常（Barge / ProtoBatal） |
| 下标 | Operators[3]=13、[4]=368、[5]=369、[6]=26（**不能写死 5**；T-34 是 [5]） |
| LOD | 776/776 用 `TWreckageAndLodSelector #58999`，6 档；**high 776 不禁用**，**其余 5 档 776×5=3,880 个替代档都含 `'Tracks'`** |
| 共享 | 只在 operator 层：**一个 #59042 服务 776 个模板/单位**；模板→单位逐级 1:1 |

## 1. 它做什么 / 引擎何时用它

1. **对象位置**：不是单位 `Modules` 模块，而是 `TDepictionTemplate.Operators`（`List<ObjectReference>`）的列表项。入口链：
   `TUniteAuSolDescriptor.Modules['ApparenceModel'] → TApparenceModelModuleDescriptor.Depiction → TTimelyReceiverFactoryCarrier.DepictionTemplate → TDepictionTemplate.Operators[i] → TCosmeticCaterpillarTrackOperatorDesc`。
2. **唯一字段 `OperatorId='Tracks'`**（`TableString`，STRG 19804）。没有速度/角度/骨骼名/幅度/资源指针，没有任何 ObjectReference 出边。行为完全由引擎按类（和这个 ID）硬编码。
3. **引擎侧静态线索**：RTTI 有运行时 `TCosmeticCaterpillarTrackOperator`（vtable **0x19D74A8**，6 槽）和描述符 `TCosmeticCaterpillarTrackOperatorDesc`（vtable **0x19D74C4**，13 槽）。runtime 槽 4 的 **0xE0EF90** 做 3 分量浮点/向量运算，并在 `0xE0F19C` 推入字符串 `0x19D74F8 = 'Chenille_Vscroll'` 后调用 `0x4E73A0`——这个字符串在 30 MB EXE 里只出现 1 次、唯一 imm32 引用就是这处（§4.3）。结合社区 Toolkit 的 **Tracks (`IndexedChenilles`) = Track-texture scrolling** 与 rd_mod 的记录，最合理的解释是：**本类负责履带贴图的 V 向滚动（履带行走外观）**，由车体运动驱动（是否也驱动轮轴骨骼转动待测）。
4. **LOD 启用方式**：776 个模板的 6 个替代档中，`high` 全部不写 `DisabledOperators`（字段缺省，不是空 List）；`mid` 11 名、`low` 14 或 16 名、`wreckedhigh`/`wreckedmid` 14 名、`wreckedlow` 14 或 16 名——**这 5 档全部包含 `'Tracks'`**（3,880/4,656 条）。原版只在近景 high 启本算子，中低模/残骸档声明式关闭。
5. **覆盖**：776 个 `TUniteAuSolDescriptor` = `UnitMovingType=5` 的 **516 个全部** + `=8` 的 **258 个全部** + `=7` 的 **2 个异常**（`Unit_Barge_OTAN #20259`、`Unit_ProtoBatal_OTAN #20281`）。所以它几乎等价于「履带车外观算子」的判定器，但不是 `UnitMovingType` 的严格函数。
6. **不负责**：车体悬挂/姿态（`TCosmeticChassisPortingDesc` / `TGfxDescriptorChassis`）、炮塔（Turret）、移动尘烟（MovementFX）、移动音效（MovementSound）、状态写入（StateDBWriter）、武器开火（Actions）、暴击履带受损（`TCriticalEffectModuleDescriptor.CriticalEffectModule_Chenilles` 等）。它与 `TUniteBehaviourDescriptor`（372 对象 / 46 属性，步兵行为参数）**0 条引用边**；没有同名 gameplay Tag，也没有名为 `'Tracks'` 的 Actions 键。
7. **别和 Wheels 混**：全库另有 `TCosmeticWheelsOperatorDesc`（1 对象 `#58996`，只写 `OperatorId='Wheels'`，487 模板）。本类 776 模板中有 4 个同时带 Tracks 与 Wheels（OT-810 系列等，§2.4）。T-34 **没有** Wheels 算子，见 §8。

## 2. 全量实例图景

### 2.1 唯一实例 #59042

| 项 | 值 |
|---|---|
| class / class_id | `TCosmeticCaterpillarTrackOperatorDesc` / **175** |
| top / ClassNameForDebug | `True` / 无 |
| 声明属性（PROP 1072） | `OperatorId`（TableString） |
| 值 | `strings[19804] = 'Tracks'` |
| 属性个数 | 1（fill 1.0） |
| ObjectReference 出边 | 0 |
| 入边 | 776，全来自 `TDepictionTemplate.Operators` |

- `schema_reference.json` 的 `samples: ["19804"]` 是**字符串表下标**，不是字面值；本轮已解析 `strings[19804]='Tracks'`。写入时写 `Tracks`，不要写数字。
- 对象 `top=True`（属于 30,258 个顶层对象）；`top` 不影响它的被引用方式。无 `ClassNameForDebug` 是正常（多数 operator 都没有）。

### 2.2 下标、长度、共现

- Operators 下标分布：**3 = 13、4 = 368、5 = 369、6 = 26**。T-34 是 [5]（`template #53658`）。
- Operators 列表长度（776 模板）：**6 项×3、7×153、8×340、9×206、10×67、11×7**。
- 共现（按该算子项的出现次数计）：
  - `TCosmeticSetToPoseOperatorDesc` 776、`TCosmeticStateDBWriterOperatorDesc` 776、`TCosmeticChassisPortingDesc` 776、`TCosmeticMovementSoundOperatorDesc` 776：**每个模板都有**；
  - `TCosmeticTurretOperatorDesc` **1,184** 项（776 个模板都有至少 1 个炮塔；部分有 2–4 个）；
  - `TCosmeticMovementFXOperatorDesc` **1,045** 项（部分模板有 2 个：`fx_deplacement` + `fx_deplacement_Amphibious`，4 个混合车还有重复的 `fx_deplacement`）；
  - `TPointCloudProviderOperatorDesc` 265、`TCosmeticMvtCarouselOperatorDesc` 32、`TCosmeticWheelsOperatorDesc` 4。
  - **无** DegatFX / Halo / LaunchAction / SkeletalAnimation。
- 每个模板恰好 1 个本类对象（重复 0）；本类在 776 模板里从未出现多个实例。OperatorId 在 4 个混合车模板内有重复（都是 `fx_deplacement`，不是 Tracks）——别假设 OperatorId 一定唯一。

### 2.3 单位覆盖与两个异常

- 776 条链 1:1：776 模板 → 776 `TTimelyReceiverFactoryCarrier` → 776 `TApparenceModelModuleDescriptor`（全部为 `Depiction`）→ 776 `TUniteAuSolDescriptor`（全部在 `Modules['ApparenceModel']`，Modules 列表索引 10）；每条边都只有一个父。
- `UnitMovingType`：5 = **516**、8 = **258**、7 = **2**。全库 MT5 516 / MT8 258 恰好 **774/774 全覆盖**（100%）；其余 MT1/2/3/6/9 为 0。
- **例外（MT7 但有 Tracks 的 2 个两栖轮单位）**：

| 单位 | 对象 | ApparenceModel | carrier | 模板 | 下标 | 备注 |
|---|---:|---:|---:|---:|---:|---|
| `Unit_Barge_OTAN` | #20259 | #30468 | #43375 | #55253 | [4] | 7 个 operators，标准高 Tracks；MT7、Category 2、US |
| `Unit_ProtoBatal_OTAN` | #20281 | #30688 | #43589 | #55482 | [4] | 同构；MT7 |

- **4 个同时有 Tracks + Wheels 的模板**（全 MT5，且都有 2 个 `fx_deplacement` 项）：

| 单位 | 对象 | 模板 | Tracks 下标 | Wheels 下标 |
|---|---:|---:|---:|---:|
| `Unit_OT_810` | #19597 | #52100 | 4 | 7 |
| `Unit_OT_810_APC` | #19598 | #52104 | 4 | 7 |
| `Unit_OT_M5_Internacional` | #19599 | #52108 | 4 | 7 |
| `Unit_Zachlam` | #20203 | #55018 | 4 | 7 |

- Category 分布（参考）：3=369、2=155、1=140、5=101、6=11；覆盖 23 个国家（URSS 86、US 65、NK/ISR/RFA 各 41…），但这只是分布，不是语义。

### 2.4 LOD 启用矩阵（776 模板 × 6 替代档）

| SelectorId | 档数 | `DisabledOperators` 填充 | 含 `'Tracks'` | 说明 |
|---|---:|---|---:|---|
| high | 776 | **0 / 776**（字段缺省） | **0** | 本算子启用 |
| mid | 776 | 11 名 | **776** | 基线 11 名（含 Tracks） |
| low | 776 | 14 名×704、16 名×72 | **776** | 14=基线+radar+fx_deplacement+fx_deplacement_Amphibious；16 另加炮塔名 |
| wreckedhigh | 776 | 14 名 | **776** | |
| wreckedmid | 776 | 14 名 | **776** | |
| wreckedlow | 776 | 14 名×706、16 名×70 | **776** | |

- 776/776 模板的 `Selector` 都是同一个共享的 **`TWreckageAndLodSelector #58999`**；共 4,656 个 `TDepictionDescriptor`。
- **high 的 `DisabledOperators` 是字段缺省**，不是空 List（全库也没有空 List 样本）。不要把“0 条”理解成“写了一个空列表”。
- `'Tracks'` 是全局 DisabledOperators 的 **11 个基线名之一**：全库 9,139 个有该字段的 descriptor **每个都含它**（high 从不写 DisabledOperators）。本类所在 776 模板里的 3,880 次只是其中一部分（3,880/9,139=42.46%）。因此**不能只看禁用名单就反推本对象存在**（例如轮式车的 mid/low 也有 Tracks 但根本没有 Tracks operator）。

## 3. 字段速查（全部 1 个声明属性）

| 字段 | 类型 | 归属 / EXE 偏移 | 含义 / 典型 | 改法 / 坑 |
|---|---|---|---|---|
| `OperatorId` | `TableString` | 本类唯一属性（PROP 1072）；desc +0xC（构造器 `0xE0FC80` 置 0） | 外观算子的字符串 ID。**1/1 = `'Tracks'`**（STRG 19804）。和 `TDepictionDescriptor.DisabledOperators` 的 `'Tracks'` 同名：本类 776 模板的 mid/low/wrecked 档共 3,880 条都含它；high 0 条。全库 `'Tracks'` 9,140 次 = 本字段 1 + DisabledOperators 9,139。不是 ObjectReference，不是 Actions 键，不是 gameplay Tag | 写字符串 `'Tracks'`，别写 19804。要保留原版 LOD 开关就保持大小写。要改名 → **先 clone #59042**，再改 clone，替换模板 Operators 中的引用，并同步 5 个非-high 档的 DisabledOperators（机制未实测，CCT-T3）。本类没有第二个字段，严格 schema 下不能加别的属性 |

### 3.1 `'Tracks'` 字符串的全库去向（全量重算）

- `strings[19804] == 'Tracks'`；全库 **9,140 次**：
  - `TCosmeticCaterpillarTrackOperatorDesc.OperatorId`：**1**（`#59042`）
  - `TDepictionDescriptor.DisabledOperators`：**9,139**（每一个非空名单都含它）
  - 其余字段 / Actions 键 / gameplay Tag：**0**。
- 所以 `'Tracks'` 只说明「外观算子禁用名单里的一个名字」，不是玩法标签，不是履带伤害/装甲字段。
- 与 T-34 相关：T-34 的 mid #70658 11 名含 Tracks；low #70659 / wrecked×3 14 名含 Tracks；high #70657 不写字段。

### 3.2 EXE 里的 `OperatorId`

- desc 构造器 `0xE0FC80`：`alloc(0x18)`、vtable=`0x19D74C4`、`[+0xC]=0`、`[+0x10]=[+0x14]=0`。`+0xC` 是 `OperatorId` 槽（与同族 `TAbstractCosmeticMvtOperatorDesc` 的字段布局一致；HANDOVER 的崩溃 dump 里 `this+0xC=0x236f` 不是表索引而是运行时值，不要拿它当 schema）。
- `'Tracks'` 本身不在 EXE 里（搜 `b'Tracks'` 0 次）；它是 NDF 字符串表里的 TableString 运行时 intern，两个入口才有的值并不互相绑定。
- 本类没有第二个 EXE 字段名；EXE 的类名字符串附近（0x19D74F8）出现的是 **`Chenille_Vscroll`**（runtime 方法里的硬编码名，不是 desc 属性）——见 §4.3。

## 4. 引擎侧（EXE 静态，只读；未启动、未 patch）

地址均为 VA（imagebase 0x400000）。RTTI 名来自 `re_rtti.txt` L9767–9768。

### 4.1 RTTI / COL / vtable

- runtime：`.?AVTCosmeticCaterpillarTrackOperator@Eugen@@`（TD 0x1F14BDC，名 0x1F14BE4）；COL **0x1BDE4B0**；vtable **0x19D74A8**，6 槽：
  `0xE0D770, 0xE10090, 0x4D7EA0, 0xE0DD50, 0xE0EF90, 0x59DAB0`。
- desc：`.?AVTCosmeticCaterpillarTrackOperatorDesc@Eugen@@`（TD 0x1F14C14，名 0x1F14C1C）；COL **0x1BDE4FC**；vtable **0x19D74C4**，13 槽：
  `0xE0D8A0, 0x149A260, 0xE105F0, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x55D190, 0x55D5D0, 0x563B90, 0xE0F540, 0x4DE3B0, 0x9AD140`。
- 继承链（COL→CHD 实解，8 个 base class）：`TCosmeticCaterpillarTrackOperatorDesc → TAbstractCosmeticMvtOperatorDesc → TBaseClass@RTTI@Eugen@@ → TAbstractBaseClass@RTTI → TWeakAndRefCountableWithVirtualDestructor@RTTI → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor@RTTI`；runtime 链只有 2 层：`TCosmeticCaterpillarTrackOperator → TAbstractCosmeticMvtOperator`。

### 4.2 desc 构造器与 per-mesh 缓存（0xE0F540）

- 构造器 `0xE0FC80`：`0x18` 字节；`vtable=0x19D74C4`；`[+0xC]=0`（OperatorId）；`[+0x10]=0`、`[+0x14]=0`（每个 desc 自带的哈希表，按网格缓存运行时对象）。
- desc 槽 10 **`0xE0F540`**（与 HANDOVER 里“崩溃函数”一致）：
  ```
  new(0x168) ... // 大对象
  test dword [this+0x10], 0x7ffffff   // 缓存表是否有条目
  ...
  arg1->+4 = edi = mesh 对象/ id; arg1->+8 = esi = container
  miss → new(0xB8) + call 0xE0C680(mesh=edi, container=esi)
  hit  → 取缓存里的 0xB8 对象；最后 0xE0C510 插回表
  ```
- 旧的反汇编已确认 `edi` 的 vtable `0x01a2facc` RTTI = `TMultiMaterialMesh`，调用链为 `0xE0F540 → 0xE0F624 → 0xE0C680 → 0xE0C77F → 0x146DBE0`。**旧网格包注入实验**中“新增/改名网格节点 → 点击部署卡片崩 0x146DBE2”就是因为 `arg1->8`（容器）为 NULL，而这条兜底路径没有效处理 miss（`ENGINE_LOAD_RE.md` §1.2、`HANDOVER.md` 9.x）。这说明本类运行时确实会**按 `TMultiMaterialMesh` 逐个建立/缓存自己的 0xB8 对象**；正常原版网格不会 miss 到这条坏路径。
- 这也解释了一个实践边界：只改 NDF 外观链（换 template / 重指 carrier / 克隆对象）不触碰新网格节点时，chain 能正常工作；若你给模型包加新网格，先看 §8 的坑。

### 4.3 runtime 0xE0EF90 与 `Chenille_Vscroll`（关键行为线索）

- runtime vtable 槽 4 = `0xE0EF90`。它不是普通 getter：函数内有 3 个 float 的向量/浮点运算（读取 `[this+8]` → `+0xb0` 的计数循环、调用 `0x6E82C0` 与 `0x1816246` 等数学辅助）。
- **唯一字符串**：`0xE0F19C push 0x19D74F8` → `0x19D74F8 = 'Chenille_Vscroll'`；随后 `mov ecx, esi; call 0x4E73A0`。整个 30,103,040 B 的 EXE 里 `Chenille_Vscroll` 仅出现 1 次；对它的 4 字节指针引用只有这一处（`.text` 的 0xE0F19D）。NDF 的 30,362 个字符串里也**没有**它。
- 解读：本算子很可能在运行时每帧/按状态算出一个标量并向引擎提交名字为 `Chenille_Vscroll` 的参数（V = 贴图 V 方向；scroll = 滚动）。社区 Toolkit 的材质字段 `IndexedChenilles` 说明是 **Track-texture scrolling**，与之方向一致。**没有实测**：无法仅凭字符串断定它最终写的是材质 UV、顶点变形还是别的通道，也无法断定是否同时驱动 `Roue_D*` 轮轴。
- 旁证（**不是本算子专属**）：EXE `0x1A2FDF4='IndexedChenilles'` 被 `0x146C35B` / `0x146D795` 引用；`Chenille_Droite_01/02`、`Chenille_Gauche_01/02` 在 `0x1937660/0x1937674/0x1937698/0x19376AC`，由 `0x4EC8xx` 的集中登记函数逐个 add（同表还有大量其它骨名）。`NormalAndChenilleIndexIn01` 顶点格式（vtype2）也在 EXE 字符串中出现。它们共同支持“履带走贴图/骨骼动画”的大方向，但不能证明都由本算子直接调用。

### 4.4 与其它算子的边界（同模板、无互相引用）

- **ChassisPorting**（`#59083` 等，4 个对象）：`ChassisDescriptor → TGfxDescriptorChassis`，带弹簧/阻尼/Coef/`Operator_Translate_Vertical`/`Rotate_Pente`/`Rotate_Roulis`。它管车体悬挂姿态；与 Tracks 是两个并列列表项，**互相没有 ObjectReference**。
- **Wheels**（`#58996`）：仅 `OperatorId='Wheels'`；487 模板。4 个模板同时有它和 Tracks。职责分工未实测（CCT-T6 来分辨）。
- **MovementFX**（`#58997` / `#59084` 等）：`FXName` + `SousMobile` 挂点；T-34 的 `fx_deplacement` 链指向 `FX_Fumee_Chenille_G1/D1` 烟尘。那是尘烟，不是履带滚动。
- **StateDBWriter / SetToPose / Turret**：都在同模板的 Operators 列表里，各管状态写入、静止姿态、炮塔角度；本类不引用它们。

## 5. 引用图与对账

### 5.1 出边 / 入边

- **出边 0 条**：唯一属性是 TableString；没有 ObjectReference。`Chenille_Vscroll` 是引擎字面量，不是 NDF 引用。
- **入边 776 条，100% 来自 `TDepictionTemplate.Operators`**：按对象仅 `#59042`，按模板 776 个各 1；无其它类/字段入边。全量递归扫描 126,019 个对象的全部 ObjectReference（含 nested list/map）中，没有别的消费者。
- **上游**：776 模板 → 776 carrier → 776 app module → 776 unit；全都 1:1。`Modules['ApparenceModel']` 都在 `Modules` 第 10 项。
- **TUniteBehaviourDescriptor**：372 对象 / 46 属性，全量扫描到本类 0 条边；没有 `OperatorId`/`Operators` 字段。用户点名的「TUniteBehaviour 等」在**引用层面不成立**（别去那里找）。
- **字符串 `'Tracks'`**：1 个 OperatorId + 9,139 个 DisabledOperators（§3.1）；没有第三处。

### 5.2 T-34 链（本类在 T-34 上，是典型样本）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor, MT5)
 └ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #28611
    └ Depiction → TTimelyReceiverFactoryCarrier #41578
       └ DepictionTemplate #53658
          ├ Selector → TWreckageAndLodSelector #58999
          ├ Operators[8]:
          │   [0] #58991 SetToPose
          │   [1] #59082 Turret (tourelle1)
          │   [2] #58993 Turret (tourelle2)
          │   [3] #59334 StateDBWriter
          │   [4] #59083 ChassisPorting (Chassis)
          │   [5] #59042 TCosmeticCaterpillarTrackOperatorDesc (Tracks)  ← 本类
          │   [6] #58997 MovementFX (fx_deplacement)
          │   [7] #59203 MovementSound
          └ DepictionAlternatives:
              high       #70657  (无 DisabledOperators)
              mid        #70658  (11 名，含 Tracks)
              low        #70659  (14 名，含 Tracks)
              wreckedhigh #70660 (14 名，含 Tracks)
              wreckedmid  #70661 (14 名，含 Tracks)
              wreckedlow  #70662 (14 名，含 Tracks)
```

- **T-34 确实用本类**；旧文 `T34_SUSPENSION_ANALYSIS.md` §1 写的 `TCosmeticWheelsOperatorDesc #58996` 不在当前 #53658。当前 #53658 的 8 项里没有 #58996（#58996 全库被 487 个其它模板用）。本类在 T-34 是 **Operators[5]**。
- T-34 的 mid only 11 baseline；low/wrecked 14。high 无 DisabledOperators = 本类在 high 启用。

### 5.3 其它典型样本

- **Unit_BMP1 #18750**（MT8）：app #21706 → carrier #35207 → template #47932 → `Operators[4]` #59042；9 个算子，另有 `fx_deplacement_Amphibious` 与 `PointCloudProvider`。high `#60195` 无禁用；mid #60196 / low #60197 / wrecked #60198–#60200 都含 Tracks。
- **Unit_ZTZ_88A #20202**（MT5）：app #30180 → carrier #43093 → template #55012 → Operators[5] #59042。
- **Unit_OT_810 #19597**（MT5，Tracks+Wheels 混合）：app #26760 → carrier #39911 → template #52100 → Operators[4] #59042，[7] #58996 Wheels；[8] 又是 #58997 MovementFX（OperatorId 重复 `fx_deplacement`）。同类的还有 #19598 / #19599 / #20203。
- **Unit_Barge_OTAN #20259**（MT7）：app #30468 → carrier #43375 → template #55253 → Operators[4] #59042；7 个算子、无 Wheels。`Unit_ProtoBatal_OTAN #20281` 同形。

## 6. 怎么用 / 怎么改

1. **最稳的来源**：从 776 个已含本类的模板里挑同族模板整体克隆（T-34 `#53658`、BMP-1 `#47932`、ZTZ-88A `#55012` …），复制整条 carrier/app/unit 链（如果新建单位）；要保留履带滚动就保留 `Operators` 里对 `#59042` 的引用。**不要按固定下标**，按类或 `OperatorId` 找（下标 3–6 都有）。
2. **给现有的履带模板加**：在 `TDepictionTemplate.Operators` 里追加 `ObjectReference → #59042`（`#59042` 无参数，不需要建新对象）。若同时想照原版只在 high 生效：给 6 个 alternative 的 mid/low/wrecked* 的 `TDepictionDescriptor.DisabledOperators` 加 `'Tracks'`（high 不要写该字段）。high 已有 5 个 baseline 名字，按原样抄即可。
3. **改 LOD 行为**：
   - 想让某档启用 → clone 那一档的 `TDepictionDescriptor`，从 `DisabledOperators` 删除 `'Tracks'`，把模板 alternatives 的对应项换成 clone（CCT-T4）。
   - 想关 high → clone high descriptor（#70657），拷贝 mid 的 11 名或用只含 `'Tracks'` 的 List 写进 `DisabledOperators`；不要改共享的 `#58999` selector。
4. **改 `OperatorId`**：只有要换字符串时才需要。clone `#59042` → 改 clone.OperatorId → 替换目标模板 Operators 对应引用；**绝对不要原地改 #59042**（776 模板共享）。若新名字不是 `'Tracks'`，同步改 5 个非-high 档的 `DisabledOperators`（否则原名单不再匹配；是否行为仍运行未知，CCT-T3）。
5. **删履带外观（只一台）**：这 776 条链的模板/carrier/app module/单位都是 1:1 独享，克隆该台模板/从 `Operators` 删除该引用即可，不需要动共享的 #59042；也可给该台 high descriptor 的 `DisabledOperators` 加 `'Tracks'`（先 clone descriptor）。**不要**改共享的 `#59042` 或共享的 `#58999`/模板。要删全车族履带外观？才考虑改共享对象，但会 776 台一起变。
6. **模型前提**：社区文档：`IndexedChenilles` 材质属性决定 track-texture scrolling；履带 UV 必须沿履带方向连续并配好材质槽（`tank_model_creation.md` L75–76）。旧 T-34 分析还给出引擎硬编码骨名 `Chenille_Droite_01/02`、`Chenille_Gauche_01/02` 与 vtype2 `NormalAndChenilleIndexIn01`。新模型没有这些，即便算子引用还在也可能看不到滚动。想改履带滚动速度/方向：本类没有字段；先改移动参数（`TMouvementHandlerLandVehicleDescriptor.Maxspeed` 等）或网格材质/UV，不要试图给本类加属性。
7. **别接错**：`TTurretTwoAxisDescriptor.Tag` 只对 Turret 生效（本类 0 匹配）；`Actions` 无 `'Tracks'` 键；`TUniteBehaviourDescriptor` 无任何算子引用；`TCriticalEffectModuleDescriptor` 的 `CriticalEffectModule_Chenilles` 是暴击履带损坏，不是本类。

## 7. 坑

- **共享**：`#59042` 一个对象服务 776 个模板/776 单位。原地改它的 `OperatorId` 会让全部外观链的字符串匹配/所有 LOD 同时变化。先 clone，再接回目标模板。
- **下标**：3=13、4=368、5=369、6=26。T-34 是 [5] 纯属它这台的 8 项列表；写死 [5] 的脚本会错过 407 个模板。
- **无参数**：唯一字段是 OperatorId。想调履带滚动速度/幅度/骨名会失望——这些不在本类。严格 schema，别加别的属性。
- **schema 样本 19804 是下标**，要写 `'Tracks'`。
- **`'Tracks'` 全库 9,139 次 DisabledOperators**：是全局 11 个基线名之一，日常轮式模板也写它。有 `'Tracks'` ≠ 有本算子。本类模板的 high 776 个不写它，其余 5 档全写。**high 无字段 = 缺省**，不是空 List。
- **改名与 LOD 匹配未测**：`DisabledOperators` 按 OperatorId 字符串匹配只是强推断；CCT-T3/T4/T5 才验证。不要在没测的情况下依赖「改 ID 还能跑」。
- **T-34 无 Wheels**：`docs/T34_SUSPENSION_ANALYSIS.md` §1 里的 `TCosmeticWheelsOperatorDesc #58996` 是旧版本错误/混淆；当前 #53658 只有上述 8 个算子，T-34 用本类 #59042。
- **混合车模板不是普通履带**：4 个模板同时有 Tracks 和 Wheels（OT-810 ×2、OT-M5、Zachlam），且有重复的 `fx_deplacement`。另 2 个 MT7 Barge 异常带 Tracks。别拿它们当标准履带模板照抄。
- **不要和履带损伤混**：`CriticalEffectModule_Chenilles`（#34437 等）的 `EffectsOn...` 是暴击后果，不是本算子；`Tracks` 也不是装甲/伤害字段。
- **T-34 只是样本，不要拿 T-34 的 index=5 去改所有**；也不要改共享 selector #58999（1,832 模板）或共享模板（本类 776 个模板虽然 1:1，但跨其它路径可能共享？这里 776 个的 carrier 入边只有 1，已验证）。
- **模型/加网格**：runtime 按 `TMultiMaterialMesh` 缓存对象；旧网格注入实验的崩因（新节点不在引擎表）在 `0xE0F540 → 0xE0C680 → 0x146DBE0` 链暴露，如果改模型 SPK 新增节点，可能崩 0x146DBE2。不是本类把正常数据弄坏，但改模型前要知悉。
- **静态不能证明的**：`Chenille_Vscroll` 是否就是最终材质 UV 的 V 滚动、是否同时转轮、速度公式、low 网格是否支持、空 List 语义、给轮式车强加是否崩——都进 open_questions / 实验。
- **别把旧 `TUniteBehaviourDescriptor` 当引用方**：它没有 `OperatorId`/`Operators`，全库 0 条边。

## 8. 测试规格（8 条，全 `not_run`）

> 由 lead 统一测试通道执行；expected 为静态推断，不是实测结果。

| ID | 状态 | 实验（what） | 预期 / 判读（result） |
|---|---|---|---|
| CCT-T1 | not_run | T-34 #19914 原样（template #53658，[5]=#59042）：high / mid / low / wrecked 各录 ≥5 s 前进+倒车+转向 | 仅 high 有履带贴图滚动（及可能轮组滚），低/残骸档无；进退方向反转。若无滚动先查材质/UV/骨 |
| CCT-T2 | not_run | clone #53658→T′，删 Operators[5] #59042，其余 7 算子不变；让 T-34 用 T′，high 录移动/转向/开火 | 履带滚动停止（轮组可能停）；炮塔/悬挂/烟尘/音效/开火不变 → 本类是必要入口。若仍滚，归因另有来源 |
| CCT-T3 | not_run | clone #59042→C，改 C.OperatorId='TracksX'，替换 T-34 模板 [5]，其他不动（mid/low 仍禁 'Tracks'）；比对 high/low | 若 low 恢复滚 → 按 OperatorId 字符串匹配、行为不靠字面 Tracks；若 high 也停 → 'Tracks' 是必需触发；若 high 仍滚、low 不滚 → 匹配另有条件 |
| CCT-T4 | not_run | clone low #70659→D，删 D.DisabledOperators 的 'Tracks'（其余 13 名保留）；模板 low 指 D；强制 low 观察 | 若 low 恢复滚动 → 名单有效且 low 网格支持；若仍无 → low 材质/骨不足或匹配非按名（需 CCT-T3 区分） |
| CCT-T5 | not_run | clone high #70657→H，写 H.DisabledOperators=mid 的 11 个基线名；变体 H2 只含 ['Tracks']；high 用 H / H2，观察 | 预期 high 履带滚动关闭而炮塔/悬挂/烟尘不变；H2 验证只要 'Tracks' 即关。若部分/无效果，记下 |
| CCT-T6 | not_run | Unit_OT_810 #19597（#52100，[4]Tracks、[7]Wheels）：克隆两份，A 删 [4]，B 删 [7]；high 录前进/转向 | A 只剩轮组转/履带贴图不滚，B 反之 → 职责分工；若仍全滚/全不滚 → 两算子重叠或引擎另有驱动 |
| CCT-T7 | not_run | Unit_152mm_SpGH_Dana #18633（#47328，8 算子，[5]=Wheels，无 Tracks）：克隆模板并追加 #59042；high 录前进/转向 | 多半无效果（没有履带/IndexedChenilles/骨），也可能崩溃 → 记录能否“只加引用复用”；轮式车勿盲加 |
| CCT-T8 | not_run | 克隆 #53658→T′，把 #59042 从 Operators[5] 移到列表最后（其它顺序不变）；T-34 用 T′，high 对照 CCT-T1 | 预期与基线一致（按类/OperatorId 识别，不靠列表下标）；若不同 → 记录 Operators 顺序语义 |

## 9. 未知项（open_questions）

1. **精确可见效果**：`Chenille_Vscroll` 是材质 UV 的 V 向滚动、顶点/骨骼履带变形还是别的？轮轴 `Roue_D*` 是否也由本类转？CCT-T1/T2。
2. **速度/转向映射**：0xE0EF90 的 3-float 运算未被反汇编到底；滚动量来自速度、位移差、轮轴角速度还是悬挂压缩？改 MovementHandler.Maxspeed 是否线性改滚动速度？未测。
3. **OperatorId ↔ DisabledOperators 机制**：是否逐字匹配？改名会影响行为触发吗（CCT-T3）？high 缺省是否等于“无任何禁用”？空 List 与缺省等价吗（CCT-T5）？
4. **low/wrecked 能否启用**：去掉 `'Tracks'` 后 low 网格是否有 IndexedChenilles/履带骨/连续 UV 支撑（CCT-T4）。
5. **模型前置条件**：材质 IndexedChenilles、UV、vtype2 `NormalAndChenilleIndexIn01`、`Chenille_Droite/Gauche_*` 骨，哪个是硬条件？缺哪项静默无效或崩？
6. **两个 MT7 Barge 异常**（#20259/#20281）：为何带 Tracks？是沿用坦克模板/历史遗留，还是真显示履带滚动？是否实际可玩/被引用？
7. **4 个 Tracks+Wheels 混用模板**：两算子的更新顺序/叠加/职责如何？原版为什么两者都开（半履带？）→ CCT-T6。
8. **给轮式模型强加本类**会无效果还是崩？（CCT-T7）；**同模板两个 Tracks** / 同对象引用两次是否叠加？原版无样本。
9. **low/wrecked 去掉禁用后**是否还受骨架差异（low LOD 可能没有履带骨）限制；CCT-T4 的结果解释。
10. **per-mesh 缓存的 0xB8 对象**是什么，除 `Chenille_Vscroll` 外还调哪些函数/通道；本次只静态追到缓存与字符串；0xE0EF90 没完全 decompile。
11. **是否有全局/其它启用门控**：例如载具残骸、静止、速度 0、履带受损（CriticalEffectModule_Chenilles 的 Detracked/Lost track）会不会让 Tracks 停滚？NDF 无直接连边，未测。
12. 编辑器/预览工具是否会按 LOD 名自动生成 `'Tracks'`；本次没有 UI 数据。

## 10. 证据与来源

### 10.1 全量只读重算（`%TEMP%` 脚本，不写仓库）

- 126,019 对象 / 375 类；`TCosmeticCaterpillarTrackOperatorDesc` class_id 175 / 1 对象 `#59042` top=True；PROP 1072 `OperatorId`，T_TABLESTRING value 19804 → `strings[19804]='Tracks'`；fill 1.0；0 出边。
- 递归扫全库的全部 ObjectReference：776 条入边全部 `TDepictionTemplate.Operators`，776 个不同模板，每模板恰 1 次；无其它类/字段入边（包括 `TUniteBehaviourDescriptor` 372 个 / 46 字段的 0 条）。
- 下标：3=13 / 4=368 / 5=369 / 6=26；模板 Operators 长度 6:3、7:153、8:340、9:206、10:67、11:7；共现 Turret 1,184、MovementFX 1,045、SetToPose/StateDBWriter/ChassisPorting/MovementSound 各 776、PointCloud 265、MvtCarousel 32、Wheels 4。
- 776 模板→776 carrier→776 app module→776 unit（全部 Modules['ApparenceModel']，index 10）1:1；776/5,175、776/14,168、1/196、776/2,204=35.21%。
- `UnitMovingType`：5=516、8=258、7=2；MT5+MT8 774/774 全覆盖；MT7 异常 #20259/#20281。4 个同时有 Wheels 的模板与 4 个重复 `fx_deplacement` 的模板一致（#52100/#52104/#52108/#55018）。
- LOD：776/776 `TWreckageAndLodSelector #58999`；6 个 alternative / 4,656 总；high 0 个有 DisabledOperators；其余 5 档 776 个都含 Tracks（3,880）；mid 全 11；low 14/16 = 704/72；wreckedhigh 14=776；wreckedmid 14=776；wreckedlow 14/16=706/70；`'Tracks'` 全库 9,140=1 OperatorId+9,139 DisabledOperators。
- 样本链：T-34 #19914→#28611→#41578→#53658→[5] #59042（high #70657；mid #70658 11；low #70659 14；wrecked #70660–#70662 14）；BMP-1 #18750→#21706→#35207→#47932→[4] #59042；OT-810 #19597→#26760→#39911→#52100→[4] #59042 + [7] #58996 Wheels。

### 10.2 EXE 静态（只读 pefile + capstone；未启动）

- RTTI/COL/vtable：§4.1；desc 构造器 0xE0FC80、desc 槽 10 0xE0F540（per-mesh 缓存、0xB8 对象、0xE0C680）§4.2；runtime 槽 4 0xE0EF90 与唯一字符串 0x19D74F8 `Chenille_Vscroll` §4.3；材质 `IndexedChenilles`（0x1A2FDF4）与 Chenille 骨名/顶点格式（0x1937660…、NormalAndChenilleIndexIn01）§4.3。
- 旧逆向（只读）证据：`ENGINE_LOAD_RE.md` §1.2、`HANDOVER.md` L319–530 / L3395–3566 的 0xE0F540→0xE0C680→0x146DBE2 链；这轮复查了 vtable/COL 与函数起止，不启动游戏、未改 EXE。
- 本轮没有内存断点 / 游戏内实测；所有“预期”都是静态推断。

### 10.3 来源

- [DEEP_PLAN.md](../DEEP_PLAN.md) §2（深度档案字段规范）
- [schema_reference.json：TCosmeticCaterpillarTrackOperatorDesc](../../../data/reports/schema_reference.json)（objects=1，1 属性，fill 1.0，samples ['19804']）
- [TDepictionTemplate.md](./TDepictionTemplate.md)（Operators 14,168 项 / 196 对象 / 16 类；本类 776）
- [TDepictionDescriptor.md](./TDepictionDescriptor.md)（DisabledOperators 9,139 条、20 名字、Tracks 为 11 基线名；high 缺省）
- [TCosmeticChassisPortingDesc.md](./TCosmeticChassisPortingDesc.md)（同族算子方法学、Chassis 1,260、4 预设、T-34 链对照）
- [TCosmeticMvtCarouselOperatorDesc.md](./TCosmeticMvtCarouselOperatorDesc.md)（同形单 OperatorId 算子；测试/档案格式）
- [TCosmeticMovementFXOperatorDesc.md](./TCosmeticMovementFXOperatorDesc.md)（同 776 模板；fx_deplacement → FX_Fumee_Chenille_G1/D1）
- [TCosmeticMovementSoundOperatorDesc.md](./TCosmeticMovementSoundOperatorDesc.md)、[TCosmeticTurretOperatorDesc.md](./TCosmeticTurretOperatorDesc.md)（同模板并列算子）
- [docs/modules/03-visual.md](../03-visual.md) L22–46 / L92–128（旧浅层 T-34 链）
- [docs/modules/00-overview.md](../00-overview.md)、[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1.2–1.4 / §5.1、[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L538、[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.7
- [docs/T34_SUSPENSION_ANALYSIS.md](../../T34_SUSPENSION_ANALYSIS.md) §1–§4（T-34 链、引擎硬编码 Chenille 骨名；§1 的 Wheels 条目已用本轮数据更正）
- [visuals.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md) L8–18（Tracks (`IndexedChenilles`) → Track-texture scrolling）
- [tank_model_creation.md](../../../archive/research/rd_mod-src/tank_model_creation.md) L74–76（履带、IndexedChenilles、连续 UV/材质槽）
- [model.md](../../../archive/research/rd_mod-src/model.md) §10（原版高模启用 Chassis+Tracks，中低/损毁禁用）
- [ENGINE_LOAD_RE.md](../../../archive/shelved/docs/archive/research/ENGINE_LOAD_RE.md) §1.2、[HANDOVER.md](../../../archive/shelved/docs/archive/handover/HANDOVER.md) L319–530 / L3395–3566（0xE0F540、vtable、0x146DBE2 崩溃链）
- [re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L9767–9768（RTTI）
- [asm.py](../../../archive/shelved/tools_legacy/asm.py)（本轮 EXE 只读工具）；`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe` 30,103,040 B
- web_search 关键词：`TCosmeticCaterpillarTrackOperatorDesc`、`Chenille_Vscroll`、`IndexedChenilles Wargame Red Dragon`、`Wargame Red Dragon Tracks operator modding`、`TDepictionTemplate Operators` —— 无字段级命中；只命中泛泛的 [WGRD-Mod-Toolkit visuals](https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/visuals/) 等 Modding 资料（其 Tracks/IndexedChenilles 行只讲材质属性，不谈本 operator 类）。

> 只读复核脚本：`%TEMP%\WGRD_caterpillar_analysis.py`（入边/API/共现）、`WGRD_caterpillar_analysis2.py`（下标/LOD/单位）、`WGRD_caterpillar_samples.py`（样本链/T-34/异常）、`WGRD_build_caterpillar_dossier.py`（生成 JSON）。**未启动游戏、未改 NDF、未改 EXE；本轮没有其它文件落盘。**
