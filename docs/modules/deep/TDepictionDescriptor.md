# TDepictionDescriptor · 外观 LOD 描述符（单状态外观条目）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-depictiondesc` · 状态 **needs_test** · 置信度 **确定**（结构/计数；若干字段语义只有数据+社区旁证，未见游戏内实测）
>
> 机器可读版：`data/modules/deep/TDepictionDescriptor.json`。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读解析）+ `data/reports/schema_reference.json`；本次用只读 Python 重算全部计数、交叉表与 T-34 六条。未启动游戏。

## 0. 一句话

**`TDepictionTemplate.DepictionAlternatives` 里每个 `SelectorId` 对应一条状态记录**：这一档用哪个网格（`MeshDescriptor`）、带哪些附加材质标签、要禁用哪些算子。典型是 6 条（high / mid / low + wreckedhigh / wreckedmid / wreckedlow）；T-34 的 6 条指向 3 个网格，wrecked* 与 live 复用同一 mesh。

**15,909 个实例 / 5 个声明属性 / 5,175 个父模板 / 18,939 条引用**。全部实例都**只**被 `TDepictionTemplate.DepictionAlternatives` 引用，没有例外；`SelectorId` 只有 7 个实际字面量，`SelectorId` 与选择器 Key 的 14,299 条引用核对 **0 失配**。

## 1. 在对象图里的位置

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└ Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #28611
   └ Depiction → TTimelyReceiverFactoryCarrier #41578
      └ DepictionTemplate → TDepictionTemplate #53658
         ├ Selector → TWreckageAndLodSelector #58999（全库 1832 模板共用）
         └ DepictionAlternatives[6] → TDepictionDescriptor #70657..#70662
              ├ #70657 SelectorId "high"          → MeshDescriptor #87908 → T-34.Ase2NdfBin
              ├ #70658 SelectorId "mid"           → MeshDescriptor #87909 → T-34_MID
              ├ #70659 SelectorId "low"           → MeshDescriptor #87910 → T-34_LOW
              ├ #70660 SelectorId "wreckedhigh"   → MeshDescriptor #87908（复用）
              ├ #70661 SelectorId "wreckedmid"    → MeshDescriptor #87909（复用）
              └ #70662 SelectorId "wreckedlow"    → MeshDescriptor #87910（复用）
```

- **分工**：`Selector` 只算“当前状态键”并持有阈值/Key；`TDepictionDescriptor` 只做“键 → 网格 + 材质标签 + 禁用算子名单”的映射。它**不存**阈值、动画、开火逻辑、骨骼——那些在 `Selector`、`TDepictionTemplate.Operators`、`TDepictionTemplate.Actions`。
- **它是叶子**：完整扫描 126,019 个对象的所有 `ObjectReference`，指向本类的只有 `(TDepictionTemplate, DepictionAlternatives)`，共 18,939 次；没有别的类/字段引用本类。
- **它的出引用只有两个**：`MeshDescriptor`（15,906 条）和 `AdditionalMaterialTags`（13,767 条）；`SelectorId` 和 `DisabledOperators` 是字符串，不是引用。
- **T-34 链**：`#19914 → Modules['ApparenceModel'] #28611 → Depiction #41578 → Template #53658 → 6 条 descriptor → 3 个 mesh`。`Selector #58999`：`HighMidLimit 20000 / MidLowLimit 45000 / WreckedHighMidLimit 10000 / WreckedMidLowLimit 25000`，Key = `high/mid/low/wreckedhigh/wreckedmid/wreckedlow`。

## 2. 全库数据画像

### 2.1 声明属性与填充

| 属性 | 类型 | 填充（/15,909） | 目标 / 取值 | 一句话 |
|---|---|---:|---|---|
| `SelectorId` | TableString | 15,909 | 7 个字面量 | 与父模板 Selector 的 Key 匹配 |
| `MeshDescriptor` | ObjectReference | 15,906 | 全部 → `TResourceMultiMaterialMesh` | 本档网格 |
| `AdditionalMaterialTags` | ObjectReference | 13,767 | 全部 → `TAdditionalMaterialTags`（全库仅 4 个对象） | 附加材质标签 |
| `DisabledOperators` | List\<TableString\> | 9,139 | 7 种固定清单、20 个名字 | 本档压掉的算子/效果名 |
| `RequireOthersSkeleton` | Bool | 2 | 两个 `True` | 无 mesh、借其它骨架的哨兵 |

旧浅层 `03-visual.md` 的 `15,909 / 15,906 / 13,767 / 9,139 / 2` 全部复现。

### 2.2 `SelectorId` 全枚举（对象数）

| SelectorId | 对象数 | 含义（按选择器） |
|---|---:|---|
| `high` | 5,143 | 存活单位近档；少数单档模板的唯一档 |
| `mid` | 2,648 | 存活单位中档 |
| `low` | 2,631 | 存活单位远档 |
| `wreckedhigh` | 1,831 | 残骸近档（仅 TWreckageAndLodSelector） |
| `wreckedmid` | 1,827 | 残骸中档 |
| `wreckedlow` | 1,827 | 残骸远档 |
| `none` | 2 | “无模型”哨兵（只有 #94254、#100742 两个对象） |

**注意对象数 ≠ 引用次数**：`none` 只有 2 个对象，却被 828 + 22 + 2,103 = 2,953 个模板位置引用；`high` 对象 5,143 个但被 5,175 个模板位置引用（32 条 high 是共享的）。

### 2.3 五种 Selector × 模板序列（必读）

| Selector 类 | 对象数 / 模板数 | 模板内 SelectorId 序列（模板数） | 阈值 / Key | 主要消费者（字段引用数） |
|---|---:|---|---|---|
| `TWreckageAndLodSelector` | 1 / 1,832 | `(high,mid,low,wreckedhigh,wreckedmid,wreckedlow)` ×1,831；`(high)` ×1（#114918，孤立链） | #58999：HighMidLimit 20000 / MidLowLimit 45000 / WreckedHighMidLimit 10000 / WreckedMidLowLimit 25000；Key=high/mid/low + wreckedhigh/mid/low | `TApparenceModelModuleDescriptor.Depiction` 1,829（3 个孤立） |
| `TLodSelector` | 1 / 828 | `(high,mid,low,none)` ×828 | #94256：HighMidLimit 20000 / MidLowLimit 125000 / LowNoneLimit 250000；Key=high/mid/low/none | `TWeaponModelHolder.GfxWeaponModel` 372、`GfxSecondaryWeaponModel` 370；`TSubDepiction.Depiction` 103 |
| `TDepictionMissileSelector` | 55 / 2,103 | `(high,none)` ×2,103 | 54 个 HighLimit 20000 / HighLimitFar 60000；1 个 1000000 / 1000001；`PhysicalProperty` 55 个不同值（InShowRoom + 54 个 `tourelleN_missileM`）；**无 Key 字段** | `TMissileCarriageSubDepictionMissileInfo.Depiction` 1,824；`TSubDepiction.Depiction` 279 |
| `TDepictionPylonSelector` | 1 / 22 | `(high,none)` ×22 | #102871：HighLimit 20000 / HighLimitFar 60000；**无 Key 字段** | `TDepictionPylonSet.Pylons` 22 |
| `TDebugDepictionSelector` | 1 / 390 | `(high)` ×390 | #18562：无属性；**无 Key 字段** | 394 条 carrier 引用；carrier 的 owner 字段：ApparenceModel 387、`TWeaponModelHolder.GroupDepiction` 372、Halo.Depiction 5、GfxFumigene 1（carrier 可被多字段共用，owner 字段合计 765 次） |

- **Key 核对**：`TWreckageAndLodSelector` + `TLodSelector` 下共 **14,299 条引用**，`SelectorId` 与 `{High,Mid,Low,WreckedHigh,WreckedMid,WreckedLow,None}Key` **逐条一致，0 失配**；没有任何模板重复 SelectorId。
- 其余 4,640 条引用挂在无 Key 字段的选择器上：实际只出现 `high`/`none`（missile、pylon）或 `high`（debug）；键名似乎是引擎硬编码约定，**不是**选择器对象上的字段。
- `TDebugDepictionSelector` 名字叫 debug，实际并非纯调试：387 条是单位主外观（384 个 `TUniteDescriptor` 特效实体/导弹 + 3 个 `TUniteAuSolDescriptor`：`Unit_AH1_Cobra_Sidewinder #20305`、`Unit_MI24_Hind #20417`、`Unit_HEMTT_E3 #113400`）。
- 5,175 个模板的 `DepictionAlternatives` 长度：**6 → 1,831；4 → 828；2 → 2,125；1 → 391**（= 18,939 条）。

### 2.4 `MeshDescriptor`（15,906 条）

- 所有有值者都指向 `TResourceMultiMaterialMesh`（其字段：`FileName`、`UsefulnessMask`）。
- **3 条故意没有 MeshDescriptor**（都是哨兵）：
  - `#94254`：`SelectorId='none'` + `RequireOthersSkeleton=True`（850 个父模板：828 TLodSelector + 22 Pylon）；
  - `#94633`：`SelectorId='low'` + `RequireOthersSkeleton=True`（25 个 TLodSelector 父模板，都是乘员/炮手子外观）；
  - `#100742`：`SelectorId='none'`（2,103 个 TDepictionMissileSelector 父模板）。
- **10,403 个不同 mesh**：4,900 个只用 1 次；5,503 个用 2 次。复用模式只有 4 种：
  - `high ↔ wreckedhigh` 1,831；`mid ↔ wreckedmid` 1,827；`low ↔ wreckedlow` 1,827；`high = mid` 18。
  - 没有任何 mesh 被 3 条以上描述符引用。
- **T-34**：`#70657→#87908`（`GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin`，mask 262146）；`#70658→#87909`（`…/T-34_MID/T-34_MID.Ase2NdfBin`，262146）；`#70659→#87910`（`…/RDA/LODS/T-34_LOW.Ase2NdfBin`，262146）；wrecked* 复用这三个。
- `UsefulnessMask`（目标 mesh 的字段，不属本类）在 T-34 六条上全 262146；按选择器类型也有区分（TLod 的 high/low 是 524289/524290，Debug/Missile/Pylon 多数 81920，Wreckage 则是 262145/262146/131073/… 多种），位义未解。

### 2.5 `AdditionalMaterialTags`（13,767 条）

`TAdditionalMaterialTags` 只有 `Tags: List<TableString>`；全库 4 个对象，**只被本类的 AdditionalMaterialTags 引用**：

| 对象 | Tags | 使用条数 | 分布备注 |
|---|---|---:|---|
| `#18565` | `[]`（空） | 12,014 | “无附加标签”的共享占位；T-34 六条全用它 |
| `#103126` | `["dualquaternion"]` | 803 | **全部**是 TLodSelector 的 high 档 |
| `#89821` | `["HasReflection"]` | 764 | high 252 / mid 250 / low 250 / wrecked* 各 4；另含 TDebug high 2 |
| `#89545` | `["UseTriplanarMappingForDamage"]` | 186 | 31 个 TWreckage 模板 × 6 状态（31×6） |

**缺省 2,142**：none 2 / high 2,121 / mid 18 / low 1。四个对象的精确渲染效果（反射、伤害三平面、dual-quaternion 蒙皮）未实测。

### 2.6 `DisabledOperators`（9,139 条）

- **有值 9,139 / 缺省 6,770**。缺省 = 全部 5,143 个 high + 2 个 none + 821 mid + 804 low。**没有空 List 样本**；`high` 一律不写该字段（不是空 List）。
- 有值者长度只有 **11 / 13 / 14 / 16 / 18**；**7 种不同清单**：

| 清单 | 条数 | 出现在哪些档 |
|---|---:|---|
| 11 个基线名 | 1,822 | 全部 mid（1,822） |
| 14 = 基线 + radar + fx_deplacement + fx_deplacement_Amphibious | 7,049 | low 1,697 / wreckedhigh 1,831 / wreckedmid 1,822 / wreckedlow 1,699 |
| 16 = 14 + `tourelle1`+`tourelle1axe` | 131 | low 64 / wreckedlow 62 / wreckedmid 5 |
| 16 = 14 + `tourelle2`+`tourelle2axe` | 70 | low 35 / wreckedlow 35 |
| 16 = 14 + `tourelle3`+`tourelle3axe` | 40 | low 20 / wreckedlow 20 |
| 18 = 14 + `tourelle1`、`tourelle2` 两对 | 22 | low 11 / wreckedlow 11 |
| 13 = 11 + `tourelle1` 一对 | 5 | mid 5 |

**11 个基线名**（每条清单必有，各 9,139 次）：
`physic_impact_effect`、`weapon_effet_tag1_physic_fire_effect`、`weapon_effet_tag2_physic_fire_effect`、`weapon_effet_tag3_physic_fire_effect`、`weapon_effet_tag4_physic_fire_effect`、`Chassis`、`Tracks`、`Wheels`、`chaleur1`、`chaleur2`、`chaleur3`。

**可选名字**：`radar`、`fx_deplacement`、`fx_deplacement_Amphibious` 各 7,312；`tourelle1`/`tourelle1axe` 各 158；`tourelle2`/`tourelle2axe` 各 92；`tourelle3`/`tourelle3axe` 各 40。共 20 个不同名字。

**与 Operator 的关系（重要）**：模板 `Operators` 共 14,168 条引用 / 16 个类，OperatorId 去重 32 个。123,045 次名字出现中仅 **20,514（16.7%）**能在同一模板找到同名 OperatorId。
- `physic_impact_effect`、`weapon_effet_tag1..4_physic_fire_effect` 在任何模板的 OperatorId 中都不存在（0 次）；
- `chaleur1..3` 只在 97 / 65 / 1 个模板里是 `TCosmeticLaunchActionDesc.OperatorId`；
- `radar` 是 38 个 `TCosmeticMvtCarouselOperatorDesc` 的 OperatorId，`fx_deplacement` 是 1,263 个 MovementFX 的 OperatorId；`Chassis`/`Tracks`/`Wheels` 也分别是 1,260 / 776 / 487 个模板里的 OperatorId，但并非每条列表所在模板都有。
- 结论：**不能只按模板 Operators/OperatorId 来校验这个字段**。它既有显式 Cosmetic Operator 名，也有引擎内置效果名；精确匹配规则/屏蔽范围未知（见 §9）。

### 2.7 `RequireOthersSkeleton`（2 个 True）

- 全库只有 2 个对象为 **True**，没有 False：
  - `#94254`：`SelectorId='none'`；对象只有 `SelectorId` + `RequireOthersSkeleton` 两个属性；**850 个父模板**（828 TLodSelector + 22 Pylon）。
  - `#94633`：`SelectorId='low'`；同样只有两个属性；**25 个 TLodSelector 父模板**（乘员/炮手子外观）。实例：`SubDepiction #59727 Anchor='Driver'`、`#68684 Anchor='Driver_2'`、`#72793 Anchor='Tireur_Debout'` 所挂的模板都用它做 low 档。
- 二者都没有 `MeshDescriptor`、没有 `AdditionalMaterialTags`、没有 `DisabledOperators`。T-34 六条都没有这个字段。
- 社区释义：『该外观是否依赖其他单位的骨架』（`field_docs` / `FIELD_GLOSSARY`）。**WRG-Patcher 的 RenderRules.h** 专门把“恰好 `{SelectorId:'none', RequireOthersSkeleton:true}` 两个属性”的对象叫 **SharedTerminal**（共享终点，不再往下遍历），也正是 #94254 的形状。
- rd_mod 的 J-20 WSD 给出实战写法：驾驶员子外观（TLodSelector）的 `low` 与 `none` 只有 `SelectorId + RequireOthersSkeleton=True`、无 mesh，`high`/`mid` 才有 mesh。

### 2.8 引用次数与“父子比例”

- 每模板 `DepictionAlternatives` 的引用次数与对象数：18,939 次 / 15,909 个对象。
- **15,883 个实例只有 1 个父模板**；**26 个实例被多个模板共享**（详见 §3）。
- 父模板数分布：1→15,883；2→18；4→4；25→1（#94633）；26→1（#81200）；850→1（#94254）；2,103→1（#100742）。

## 3. 共享 / 克隆地图（改之前必看）

### 3.1 共享的 `TDepictionDescriptor`（26 个）

| 描述符 | SelectorId | 父模板数 | 谁在用 |
|---|---|---:|---|
| `#100742` | `none` | 2,103 | 全部 TDepictionMissileSelector 模板共享；**只有 SelectorId，无 MeshDescriptor** |
| `#94254` | `none` + RequireOthersSkeleton=True | 850 | 828 个 TLodSelector + 22 个 TDepictionPylonSelector 模板 |
| `#81200` | `high` | 26 | 26 个 TDebugDepictionSelector 模板；mesh=#94137 `Rien.Ase2NdfBin`（空网格，tag #18565） |
| `#94633` | `low` + RequireOthersSkeleton=True | 25 | 25 个 TLodSelector 乘员/炮手子外观模板 |
| `#68078` `#68079` `#68081` `#68082` | mid / low / wreckedmid / wreckedlow | 各 4 | 模板 `#52161/#54467/#54475/#54479` = `Unit_P4_Milan_2_FR`、`Unit_UAZ_469_Faktoria`、`Unit_UAZ_469_Konkurs`、`Unit_UAZ_469_Konkurs_M_URSS` |
| 18 条 | high 或 mid | 各 2 | `#71064/#71065/#71067/#71068`、`#94631/#94632`、`#94738/#94739`、`#94743/#94744`、`#94761/#94762`、`#95969/#95970`、`#96565/#96566`、`#96833/#96834` |

> 共享并非只发生在 sentinel：**常规 high/mid/low 也可能被两个模板共用**（例如 #81681 与 #89021 共享 #94631/#94632）。拷贝模板时不要假设 descriptor 是私有的。

### 3.2 共享的 Mesh / 标签 / 选择器

- **Mesh**：10,403 个目标中 5,503 个被两条描述符引用（live+wrecked；18 个 high=mid）。T-34 的三个 mesh 各被 2 条引用。
- **TAdditionalMaterialTags**：4 个对象都是全局共享（#18565 被 12,014 条引用）；本类 13,767 条引用占满它们全部入引用。
- **Selector**：#58999 被全部 1,832 个 TWreckageAndLodSelector 模板共用；#94256 被 828 个 TLodSelector 模板共用；#102871 被 22 个 Pylon 模板共用；#18562 被 390 个 Debug 模板共用；55 个 TDepictionMissileSelector 各被若干模板共用。**改阈值/Key 前必须克隆 Selector。**

### 3.3 三条孤立链（无单位可达）

- carrier `#114917 → template #114918`（TWreckageAndLodSelector，但只有 `high` 一条；模板带 rotor Operator）
- carrier `#114996 → template #114997`（6 条）
- carrier `#115007 → template #115008`（6 条）
- 三个 carrier 在全库没有任何入引用。1,832 个 TWreckage 模板中只有 1,829 个经 `TApparenceModelModuleDescriptor.Depiction` 可达。

## 4. T-34 的六个 descriptor（#70657–#70662）

| 对象 | SelectorId | MeshDescriptor | FileName（mask） | 附加材质标签 | DisabledOperators | RequireOthersSkeleton |
|---|---|---|---|---|---|---|
| `#70657` | `high` | `#87908` | `…/RDA/T-34/T-34.Ase2NdfBin`（262146） | `#18565`（空） | **字段缺省** | 缺省 |
| `#70658` | `mid` | `#87909` | `…/T-34_MID/T-34_MID.Ase2NdfBin`（262146） | `#18565` | 11 个 | 缺省 |
| `#70659` | `low` | `#87910` | `…/RDA/LODS/T-34_LOW.Ase2NdfBin`（262146） | `#18565` | 14 个 | 缺省 |
| `#70660` | `wreckedhigh` | `#87908` | 同 high | `#18565` | 14 个 | 缺省 |
| `#70661` | `wreckedmid` | `#87909` | 同 mid | `#18565` | 14 个 | 缺省 |
| `#70662` | `wreckedlow` | `#87910` | 同 low | `#18565` | 14 个 | 缺省 |

- **6 条各只被 `#53658` 引用 1 次**，都是私有描述符；**3 个 mesh 各被 2 条引用**（live 与 wrecked 共用）。
- `mid` 的 11 个：`physic_impact_effect`、`weapon_effet_tag1..4_physic_fire_effect`、`Chassis`、`Tracks`、`Wheels`、`chaleur1`、`chaleur2`、`chaleur3`。
- `low` / `wreckedhigh` / `wreckedmid` / `wreckedlow` 的 14 个 = 上述 11 个 + `radar`、`fx_deplacement`、`fx_deplacement_Amphibious`。
- **high 的 DisabledOperators 是“字段缺省”，不是空 List**（全库 5,143 个 high 都没有此字段）。旧浅层文档写“DisabledOperators 0”容易误读。
- T-34 的 Selector #58999：`HighMidLimit 20000 / MidLowLimit 45000 / WreckedHighMidLimit 10000 / WreckedMidLowLimit 25000`；Key=`high/mid/low/wreckedhigh/wreckedmid/wreckedlow`。

## 5. 怎么用 / 怎么改

1. **入口**：不要到单位 Modules 找本类。路径是 单位 → `ApparenceModel.Depiction` → `TTimelyReceiverFactoryCarrier.DepictionTemplate` → `TDepictionTemplate` → `DepictionAlternatives` → 本类（T-34：`#19914 → #28611 → #41578 → #53658 → #70657..#70662`）。
2. **只换模型（保持 T-34 的 6 档）**：整链克隆——`TDepictionTemplate #53658` → 6 个 `TDepictionDescriptor`（逐条 Copy）→ 3 个 `TResourceMultiMaterialMesh`（#87908/#87909/#87910 各 Copy）。6 条 descriptor 的 `MeshDescriptor` 分别指向 3 个新 mesh：high+wreckedhigh→新 high mesh，mid+wreckedmid→新 mid mesh，low+wreckedlow→新 low mesh。新 mesh 的 `FileName` 写目标 `.Ase2NdfBin` 路径，`UsefulnessMask` 抄 262146。
3. **逐字段**：`SelectorId` 原样；`AdditionalMaterialTags` 抄 `#18565`（空 Tags，共享）；`DisabledOperators`：high 不写，mid 抄 `#70658` 的 11 个，low/wrecked* 抄 `#70659` 的 14 个；`RequireOthersSkeleton` 全部不写。
4. **改 LOD 切换距离/状态名**：克隆 `TWreckageAndLodSelector #58999`（1,832 个模板共用，不能就地改），改 `HighMidLimit / MidLowLimit / WreckedHighMidLimit / WreckedMidLowLimit`。改 Key 名时同时改 selector 的 `*Key` 和对应 descriptor 的 `SelectorId`（当前 14,299 条引用全部严格一致）。
5. **档位不同，别照搬 6 档**：
   - `TLodSelector`（828 模板；步兵武器模型 + 乘员子外观）：`high/mid/low/none` 4 档；
   - `TDepictionMissileSelector`（2,103 模板）/ `TDepictionPylonSelector`（22 模板）：`high/none` 2 档；
   - `TDebugDepictionSelector`（390 模板）：仅 `high` 单档（384 个特效实体 + 3 个 AuSol 单位 + 武器 GroupDepiction/Halo/Fumigene）。
6. **共享对象先克隆**：26 个共享 descriptor（尤其 #100742、#94254、#81200、#94633）、4 个 `TAdditionalMaterialTags`、T-34 的 3 个 mesh、#58999/#94256/#102871/#18562 选择器。只改 high 的 MeshDescriptor 指针时 wreckedhigh 还是旧 mesh；要么同时改两条指针，要么克隆 mesh 并改两条。
7. **换材质/着色**：克隆 `TAdditionalMaterialTags`、填 `Tags`，再把某条 descriptor 的 `AdditionalMaterialTags` 指过去（不要就地改 4 个共享对象）。要加反射可从 `#89821` 抄 `HasReflection`；三平面从 `#89545` 抄 `UseTriplanarMappingForDamage`；`#103126` 是 `dualquaternion`。
8. **模型本体**：`FileName` 只是资源指针；网格必须另行进 `mesh_all.spk`（见 `docs/UNIT_AUTHORING_GUIDE.md §4.5`）。写错路径预期静默无模型。
9. **验证**：`unit_editor check`；正常应满足：每个 SelectorId 能对上 Selector Key、模板内不重复、6 条 descriptor 的 mesh 指向新对象（不是仍指 T-34 原 mesh）、1,832 模板共用的对象未被改动。

## 6. 坑

- **哨兵共享**：#100742（2,103 模板）、#94254（850）、#81200（26）、#94633（25）——就地改会波及几百到两千个模板。
- **常规共享**：18 个 descriptor 各被 2 个模板共用（high/mid），4 个 descriptor 各被 4 个模板共用（mid/low/wreckedmid/wreckedlow）；15,883 个单父、26 个共享。拷贝模板时不要假设私有。
- **live = wrecked 的 mesh 共享**：全库 high↔wreckedhigh 1,831、mid↔wreckedmid 1,827、low↔wreckedlow 1,827、high=mid 18。T-34 的 3 个 mesh 各被 2 条引用。
- **AdditionalMaterialTags** 4 个对象全全局共享（#18565 就 12,014 条）；T-34 六条全是空标签 #18565。
- **high 不写 DisabledOperators ≠ 空 List**；全库没有空 List 样本。
- **SelectorId 必须精确匹配 Key**（14,299/14,299 一致，0 重复）；阈值在 Selector 上，且 #58999 被 1,832 个模板共用。
- **档位因选择器而异**：6 / 4 / 2 / 2 / 1 档；不要把 T-34 的 6 条硬套给 TLod/导弹/挂架/Debug 模板。
- **3 条孤立链**（#114917→#114918、#114996→#114997、#115007→#115008）；别拿它们当可用模板，也别以为 1,832 个 TWreckage 模板都有单位引用。
- **3 个 TUniteAuSolDescriptor 主外观用 TDebug（单 high 无 LOD）**：`Unit_AH1_Cobra_Sidewinder #20305`、`Unit_MI24_Hind #20417`、`Unit_HEMTT_E3 #113400`。
- **none 只有 2 个共享哨兵对象**（#94254 带 RequireOthersSkeleton、#100742 只有 SelectorId）；别把它当可画状态。
- **`schema_reference.json` 的 SelectorId samples 是数字 5909/19798/19807，实际是 7 个字面量**（疑似采样 bug），以直接解析为准。
- **DisabledOperators 不能只看 Operators**：11 个名字每条必带；`physic_impact_effect`、`weapon_effet_tagN_physic_fire_effect` 从不是任何模板的 OperatorId；仅 16.7% 名字出现能对上同模板 OperatorId。

## 7. 实验规格（全部 not_run）

| ID | 做什么 | 预期 / 看什么 |
|---|---|---|
| T-DEP-01 | 克隆 T-34 6 条 descriptor + 3 个 mesh；只把 high（#70657）的 MeshDescriptor 改指克隆的 mid mesh（FileName=T-34_MID） | 近景换中模；其余 5 档不变；残骸 high 仍 #87908 |
| T-DEP-02 | 克隆 low #70659，从 DisabledOperators 删 `radar`、`fx_deplacement`、`fx_deplacement_Amphibious` 后接回 #53658；拉远到 low 档 | 雷达旋转/移动尘土在 low 档恢复；验证列表是 LOD 算子开关 |
| T-DEP-03 | 克隆 high #70657，SelectorId 改 'hi'；另组同时改克隆 Selector #58999 的 HighKey='hi' | 第一组近景 high 不命中（掉到 mid 或空白）；第二组新键生效 |
| T-DEP-04 | 克隆 high #70657 与 TAdditionalMaterialTags，Tags 设为 `['HasReflection']`（或 `['UseTriplanarMappingForDamage']` / `['dualquaternion']`） | 至少某些标签改变材质/着色；无变化则说明标签对该 mesh 或 shader 无效 |
| T-DEP-05 | T-34 high 克隆删 MeshDescriptor 并加 RequireOthersSkeleton=True；另克隆 TLod 模板（如 #81681 / J-20 驾驶员子外观）把 #94633/#94254 的 ROS 去掉或换自建带 mesh 的 descriptor | 前者 high 不画自己的 mesh；后者 low/none 表现改变（可能空白/报错） |
| T-DEP-06 | 克隆 TLod 模板（如 #81681）和共享 none #94254，克隆后给 none 加 MeshDescriptor；相机拉到超出 LowNoneLimit 250000 | 原本消失的最远档重新显示该 mesh；验证 none=不显示档；验证共享坑 |
| T-DEP-07 | 克隆 mid #70658，把 DisabledOperators 清空（空 List）或删字段；另组把 low 的 14 名给 mid | 看 mid 是否保留更多/更少效果；缺省 vs 空 List 是否等价 |
| T-DEP-08 | 克隆 #58999，HighMidLimit 20000→2000、MidLowLimit 45000→4000，接回 T-34 克隆模板 | LOD 切换距离随之变化；顺便测出距离单位/边界比较 |
| T-DEP-09 | 克隆 #81681（high/mid #94631/#94632 被 #81681 与 #89021 共享；low=#94633；none=#94254）：先只改共享 #94631 的 MeshDescriptor；再拆成独立 descriptor 只改一条 | 改共享对象会同时影响 #81681/#89021；拆分后可单独改 high，验证共享坑 |

## 8. 证据（本次复核记录）

- 只读解析 `data/ndf/everything.ndfbin`（`ndf_explore.Model`，126,019 对象 / 375 类）：TDepictionDescriptor **15,909** 实例、**5** 个声明属性（SelectorId 331、MeshDescriptor 332、AdditionalMaterialTags 333、DisabledOperators 980、RequireOthersSkeleton 1344）；与 `schema_reference.json` objects=15909、5 props 一致。
- 填充计数：SelectorId 15,909；MeshDescriptor 15,906；AdditionalMaterialTags 13,767；DisabledOperators 9,139；RequireOthersSkeleton 2。
- 全对象扫描：指向本类的只有 `(TDepictionTemplate, DepictionAlternatives)` **18,939** 次；无其他类/字段；无孤立实例。
- 父模板数分布：1→15,883；2→18；4→4；25→1（#94633）；26→1（#81200）；850→1（#94254）；2,103→1（#100742）；共享对象共 26。
- 5,175 个模板的 DepictionAlternatives 长度：6→1,831；4→828；2→2,125；1→391（合计 18,939）。
- SelectorId 对象分布：high 5,143 / mid 2,648 / low 2,631 / wreckedhigh 1,831 / wreckedmid 1,827 / wreckedlow 1,827 / none 2。
- 模板 Selector 类 × 序列：TDepictionMissileSelector 2,103×`(high,none)`；TWreckageAndLodSelector 1,831×6 档 + 1×`(high)`（#114918 孤立）；TLodSelector 828×`(high,mid,low,none)`；TDebugDepictionSelector 390×`(high)`；TDepictionPylonSelector 22×`(high,none)`；无模板重复 SelectorId。
- Key 核对：带 Key 字段的 14,299 条引用与 `{High,Mid,Low,WreckedHigh,WreckedMid,WreckedLow,None}Key` 逐条一致；0 失配。
- 选择器值：TWreckage #58999 单例（1,832 模板）阈值 20000/45000、残骸 10000/25000；TLod #94256 单例（828）20000/125000/250000；Pylon #102871 单例 20000/60000；Debug #18562 单例无属性；Missile 55 个对象（HighLimit 20000/HighLimitFar 60000 ×54，1000000/1000001 ×1；PhysicalProperty 55 个不同值：1 个 InShowRoom + 54 个 `tourelleN_missileM`）。
- Mesh：15,906 条全部 → TResourceMultiMaterialMesh；3 条缺省 = #94254（none/ROS=True，850 父）、#94633（low/ROS=True，25 父）、#100742（none，2,103 父）；10,403 个不同 mesh，4,900 个 ×1、5,503 个 ×2（high↔wreckedhigh 1,831；mid↔wreckedmid 1,827；low↔wreckedlow 1,827；high=mid 18）。
- 标签：13,767 条 → 4 个对象：空 #18565 12,014；#103126 dualquaternion 803（全 TLod high）；#89821 HasReflection 764（high 252/mid 250/low 250/wrecked 各 4，含 TDebug high 2）；#89545 UseTriplanarMappingForDamage 186（31×6）；缺省 2,142（none 2/high 2,121/mid 18/low 1）；4 个对象的入引用全部来自本类 AdditionalMaterialTags。
- DisabledOperators：有值 9,139 / 缺省 6,770（全部 high 5,143、none 2、mid 821、low 804）；长度 11/13/14/16/18，无空 List；7 种清单（见 §2.6），20 个名字。与 OperatorId 对照：出现 123,045 次中仅 20,514（16.7%）在同模板有同名 OperatorId；`physic_impact_effect` 与 `weapon_effet_tagN_physic_fire_effect` 在任何模板的 OperatorId 中都是 0 次。
- RequireOthersSkeleton：2 个 True、0 False；#94254（none，仅 2 属性，850 父=828 TLod+22 Pylon）、#94633（low，仅 2 属性，25 个 TLod 父模板，均为乘员/炮手子外观）；两者均无 MeshDescriptor/标签/禁用算子。
- T-34 六条：见 §4；各只被 #53658 引用 1 次；3 个 mesh 各被 2 条引用；high 的 DisabledOperators 字段缺省；6 条全部无 RequireOthersSkeleton；都指向 #18565 空标签。
- 消费者：TLod 模板经 carrier 的 owner 为 TWeaponModelHolder.GfxWeaponModel 372、GfxSecondaryWeaponModel 370 与 TSubDepiction.Depiction 103；Missile 模板来自 TMissileCarriageSubDepictionMissileInfo.Depiction 1,824 与 TSubDepiction.Depiction 279；Pylon 22 全来自 TDepictionPylonSet.Pylons；TWreckage 1,832 中 1,829 经 TApparenceModelModuleDescriptor.Depiction，3 个孤立；Debug 390 模板的 394 条 carrier 引用 → carrier owner 字段 387 Apparence / 372 GroupDepiction / 5 Halo / 1 GfxFumigene。
- 旧浅层文档的 15,909、SelectorId 分布、mid 11 / low 14、wrecked 复用 mesh 全部复现；唯一需纠正的是“high DisabledOperators 0”=字段缺省（没有 high 写空 List）。
- `schema_reference.json` 的 `TDepictionDescriptor.SelectorId.samples = ['5909','19798','19807']` 与真实 15,909 条（7 个字面量）不一致；同文件其他字段计数正常，疑似采样/字段串位 bug，本档案以直接解析为准。
- 社区代码：`RenderRules.h` 的 `SharedTerminal`（L145–159）只把恰好 `{SelectorId, RequireOthersSkeleton}` 两属性且 SelectorId='none'、RequireOthersSkeleton=True 的对象认定为共享终点；L345–360 对 TDepictionDescriptor 只允许 SelectorId/RequireOthersSkeleton/MeshDescriptor/AdditionalMaterialTags。
- rd_mod WSD：`XJU9_J20_CHI.unit.wsd` 驾驶员子外观（TLodSelector）high 有 mesh、mid 复用同 mesh、low 与 none 只有 SelectorId+RequireOthersSkeleton=True；`XJU9_ZTZ_99A_CHI.unit.wsd` 等 6 条 TDepictionDescriptor 复现 11 名/14 名 DisabledOperators 清单。

## 9. 未解 / 不确定

1. **阈值单位与比较**：20000/45000/10000/25000/125000/250000 是 cm、米还是引擎坐标？边界 `<` 还是 `≤`？残骸阈值是死亡后独立套用还是与存活阈值叠加？未测。
2. **DisabledOperators 匹配机制**：仅 16.7% 与同模板 OperatorId 同名；`physic_impact_effect`、`weapon_effet_tagN_physic_fire_effect` 全库无 OperatorId；11 个名字每条必带。注册位置、删/拼错后果、缺省是否等值空 List，未知。
3. **RequireOthersSkeleton 的“others”**：是同 SubDepiction 的其它部件骨架、载具主骨架还是引擎默认骨架？给有 mesh 的条目设 True 会怎样？未测。
4. **AdditionalMaterialTags 的精确渲染效果**：HasReflection / UseTriplanarMappingForDamage / dualquaternion 各做什么；为何 dualquaternion 只在 TLod high 803 条（25 条 TLod high 没有）、导弹/挂架/大部分残骸没有？未解。
5. **共享规则**：26 个共享 descriptor（18 对共享 high/mid，4 个模板共享 mid/low/wreckedmid/wreckedlow）是历史遗留还是有意共享？无运行时验证。
6. **3 条孤立链 / #114918 单 high**：是 WIP/测试/废弃数据吗？carrier 无入引用是否仍会被引擎加载？不可知。
7. **schema_reference.json 的 SelectorId samples bug**：需 lead 修复参考文件（本档案未改它）。
8. **UsefulnessMask 位义**：T-34 262146；TLod 524289/524290；Debug/Missile 多为 81920；Wreckage 还有 262145/131073/2097154 等。它是目标 mesh 字段，不属本类，但影响 LOD 用途判断。
9. **“不写”字段的默认值**：high 从不写 DisabledOperators、RequireOthersSkeleton 只有 True 没有 False、3 条空 Mesh 全是哨兵——缺省是否等值 False/空/继承，无对照样本。
10. **无 Key 的选择器**：TDepictionMissileSelector 的 PhysicalProperty（54 个 `tourelleN_missileM` + InShowRoom）与 HighLimit/HighLimitFar 如何决定 high/none；Missile/Pylon/Debug 的 SelectorId 似为硬编码约定。

## 10. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式）
- `docs/modules/03-visual.md` §TDepictionDescriptor / T-34 链（旧浅层底稿；high 的 DisabledOperators 实为字段缺省）
- `data/modules/deep/TApparenceModelModuleDescriptor.json` / `docs/modules/deep/TApparenceModelModuleDescriptor.md`（T-34 外观链）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7、§4.5
- `docs/NDF_DATA_GRAMMAR.md` §5.1（模型链）、§6（对象最多类）
- `docs/UNIT_SCHEMA.md`（TDepictionDescriptor 15909/5 属性行；TAdditionalMaterialTags 4/1 行）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（§Models and LODs 只有一句“active model selects the part being edited”；查到但无字段级内容）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（外观链：DepictionAlternatives → TDepictionDescriptor，LOD/变体）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd`（TLodSelector + 驾驶员子外观 low/none RequireOthersSkeleton=True、无 MeshDescriptor 的实例）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd`（6 条 TDepictionDescriptor + DisabledOperators 的 WSD 实写）
- `archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h` L145–159 `SharedTerminal`、L345–360
- `archive/shelved/bigmek_data/schema/field_docs.json`（社区字段释义）
- `archive/shelved/docs/FIELD_GLOSSARY.md`（旧释义）
- https://steamcommunity.com/app/251060/discussions/0/558752450924292432 （Steam “help for modding”：导弹链 `Depiction > DepictionAlternatives > ObjectReference > MeshDescriptor`；搜索摘要可见，web_fetch 全文超时）
- https://docs.google.com/document/u/0/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic （Wargame Red Dragon Modding guide；搜索摘要，web_fetch 超时）
- web_search 关键词：`"TDepictionDescriptor"`、`"DepictionAlternatives"`、`"SelectorId" "wreckedhigh"`、`"DisabledOperators" wargame`、`"RequireOthersSkeleton"`、`"AdditionalMaterialTags"`、`"Wargame Red Dragon" LOD DepictionTemplate` —— 未找到 TDepictionDescriptor 的字段级社区/官方文档；命中主要是 Steam modding 串、mod 工具链仓库与本工作区旧档。
