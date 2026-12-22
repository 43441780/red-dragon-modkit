# TCosmeticTorsoTwisterOperatorDesc — 外观躯干扭转操作符描述（Torso Twister）

> **状态**：`needs_test`（数据全量只读重算 + EXE 只读静态；**8 条 tests 全 `not_run`**） · **置信度**：确定（数据/静态结构）  
> **1 实例**：`#103130` · **2 个声明属性**：`OperatorId`、`OperatedBone` · **2 条入边**（均为 `TCosmeticSkeletalAnimationOperatorDesc.Torso`）· **0 条 ObjectReference 出边**  
> **可达**：742 个 `TDepictionTemplate`（372 主 + 370 副）= 372 个步兵 `TUniteAuSolDescriptor`（主 372 / 副 370；2 个 SOLO 单位只有主）  
> 机读版：[TCosmeticTorsoTwisterOperatorDesc.json](../../../data/modules/deep/TCosmeticTorsoTwisterOperatorDesc.json)  
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类）只读重算 + `data/reports/schema_reference.json`；EXE：`WarGame3.exe` 只读静态（pefile + capstone，经 `archive/shelved/tools_legacy/asm.py`）。**未启动游戏、未改 NDF。**

## 0. 一句话

**它是 `TCosmeticSkeletalAnimationOperatorDesc.Torso` 指向的可选“躯干扭转”子算子描述，不是模板 `Operators` 的列表项。** 全库唯一对象 `#103130` 只有 `OperatorId='torso'`、`OperatedBone='Bip01 Spine'`；只被 2 个共享步兵武器动画算子 `#94255`（372 模板/372 单位）与 `#94263`（370 模板/370 单位）的 `Torso` 引用。静态 EXE 显示：它让双足骨架动画算子在 `Bip01 Spine` 骨上叠加一个由运行时状态 **`torso_rotation`** 驱动、最多 **±90°** 的扭转；NDF 没有角度、轴、速度字段。唯一原版使用路径里 `OperatorId='torso'` 不被读取，实际生效的是 `OperatedBone`。

## 1. 速览

| 口径 | 数值 |
|---|---:|
| 对象 | **1**（`#103130`） |
| 声明属性 / 填充 | **2**：`OperatorId` 1/1、`OperatedBone` 1/1 |
| 全部取值 | `OperatorId="torso"`（str 27906）；`OperatedBone="Bip01 Spine"`（str 27907） |
| 出边 | **0** ObjectReference（两个字段都是 TableString） |
| 入边 | **2**：`#94255.Torso`、`#94263.Torso`（均为 `TCosmeticSkeletalAnimationOperatorDesc`） |
| 直接出现在 `TDepictionTemplate.Operators` | **0 次**（全库扫描） |
| 有效模板 / carrier / holder / group / selector / 单位 | **742 / 742 / 372 / 372 / 372 / 372** |
| 覆盖 | 模板 742/5,175 = 14.34%；Operators 项 742/14,168 = 5.24%；operator 对象 1/196 = 0.51%；单位 372/2,204 = 16.88% |
| 共享 | 1 个对象同时服务 2 个 SA 算子（372 / 370 模板）；一个 `OperatedBone` 改动影响全部 372 单位 |
| 下标 | 742 个模板的 SA 算子全在 `Operators[0]`，且模板只有这 1 个算子 |
| 缺失的字段 | 无 Axis / 角度上下限 / RPM / Weight / 速度；只有 2 个字符串 |

## 2. 它做什么 / 引擎何时用它

### 2.1 数据位置与入口

- 它是 `TCosmeticSkeletalAnimationOperatorDesc` 的可选 `Torso`（ObjectReference）字段的目标；**不是** `TDepictionTemplate.Operators` 元素。全库 `Torso` 字段只用了 2 次，两次都指向 `#103130`（27 个 SA 算子中的 `#94255`、`#94263`）。
- 入口在步兵 `GroupeCombat` 链，不在车辆的 `ApparenceModel` 链：

```text
TUniteAuSolDescriptor
  └─ Modules{ GroupeCombat } → TModuleSelector → .Default
       → TGroupeCombatModuleDescriptor.GfxWeaponModels
            → TWeaponModelHolder
                 ├─ GfxWeaponModel          → TTimelyReceiverFactoryCarrier → DepictionTemplate → TDepictionTemplate
                 │                              └─ Operators[0] = TCosmeticSkeletalAnimationOperatorDesc #94255 → Torso → #103130
                 └─ GfxSecondaryWeaponModel → TTimelyReceiverFactoryCarrier → DepictionTemplate → TDepictionTemplate
                                                └─ Operators[0] = TCosmeticSkeletalAnimationOperatorDesc #94263 → Torso → #103130
```

- 典型样本 `Unit_2eme_REP #18648`：`Modules[13]{GroupeCombat}` → `#20999` selector → `#34545` group → `#47438` holder → 主 `#59217` carrier / 副 `#59218` carrier → `#81338` / `#81339` 模板 → `Operators[0]` `#94255` / `#94263` → `Torso` `#103130`。
- 742 个模板每个只有 1 个 Operators 项（`Operators[0]`，全是 SA 算子），模板本身各只有 1 条入边（来自自己的 carrier）。**模板每单位独立，但 SA 算子、Torso 对象是共享的。**

### 2.2 为什么是“躯干扭转”：Bip01 Spine 的骨架侧证据

- `OperatedBone='Bip01 Spine'` 是 3ds Max **Bip01 双足骨架**的脊柱骨：`bip01 → pelvis → spine → spine1 → neck → head`。`driver_stand.baf` 的骨骼名表里有 `bip01 spine`（`docs/SKELETON_SKINNING.md` §34）；步兵标准 Bip01 骨架 41 骨（`docs/MODEL_PATTERNS.md` L95–96）。
- 双足动画是上下半身分开的 mask 叠加：上半身 mask `#108520`（TOP）对 `Bip01 Spine` 权重 **1.0**，下半身 `#108522`（BOTTOM）权重 **0.0**；`Bip01 Spine` 也在 TOP/BOTTOM 权重交集里（`THierarchicalASEModelSkeletonMask.md` §2.2）。所以把扭转施加在 Spine 上语义上就是“上身/躯干扭转”，腿与根不受此骨影响。
- 这不是 `TCosmeticTurretOperatorDesc` 的炮塔逻辑：没有 ZAxisNode/YAxisNode、MinY/MaxY/MinZ/MaxZ、游戏 Tag/TagIndex。字段名 `Torso` + `OperatedBone` + 运行时类名 `TCosmeticTorsoTwisterOperator` 一起支持“上身扭转子算子”的解释。

### 2.3 EXE 只读静态：运行时时到底怎么用这两个字段（**未实机**）

> 地址为 `WarGame3.exe` 32 位 VA（image base 0x400000）；这是静态阅读，不是游戏内验证。所有 tests 仍 `not_run`。

1. **RTTI 继承**：`TCosmeticTorsoTwisterOperatorDesc`（TD `0x1F16598`，COL `0x1BDF838`，vtable `0x19D7E64`，13 个方法）基链是 `TAbstractCosmeticMvtBoneOperatorDesc → TAbstractCosmeticMvtOperatorDesc → …`；前者给 `OperatedBone`、后者给 `OperatorId`。runtime `TCosmeticTorsoTwisterOperator`（TD `0x1F158A0`，COL `0x1BDF7D4`，vtable `0x19D7E48`，6 个方法）的基类是 `TAbstractCosmeticMvtOperator`。`Torso` 字段的 RTTI 类型为 `TPropertyFastAndDumbReadWriteField<refptr<const TCosmeticTorsoTwisterOperatorDesc>>`（`re_rtti.txt` L9806）。
2. **SA runtime 继承了 TorsoTwister runtime**：`TCosmeticSkeletalAnimationOperator` 的 runtime 类基链 = 自己 → `TCosmeticTorsoTwisterOperator` → `TAbstractCosmeticMvtOperator`。SA runtime 构造函数 `0xE10AE0` 在 `desc.Torso`（`desc+0x10`）非空时，取 `word [Torso+0x10]`（即 `OperatedBone` 的 16-bit token），与 SA 自己的 `OperatorId`（`biped`）一起传给基类构造 `0xE15480`；没 Torso 时 token=0。**本对象自己的 `OperatorId='torso'` 在这个构造路径中没有被读取**（`OperatorId` 槽实际是 SA 的 `biped`）。
3. **激活条件**：SA update `0xE11FD0` 在 `0xE12370` 调 `0xE17610`（`cmp word [this+0xC],0; setne al`）；token 非 0 才在 `0xE12389` 直接调用 Torso update `0xE16230`。25 个乘员 SA 算子没有 Torso → token=0 → 不调用。
4. **角度来源 = 状态 `torso_rotation`**：`0xE16230` 开头取全局 `[0x202E388]+0x90` 的 intern token，传 key 给 `0x1492CD0`，查 `arg2+0x8C` 的 per-instance 状态表。该 token 来自 `0xF76350` 的全局构造函数：对字符串 `0x19EDAE4="torso_rotation"` 调 `0x4E8A20` 取 token，并写入 `[global+0x90]`（相邻 `+0x94` 是 `world_layer`）。desc 的 vtable 第 12 号方法 `0xE175C0` 也返回同一个 token（返回结构 `{0, token, 0}`），等于本算子声明的状态依赖。
5. **更新逻辑**：`0xE16230` 读到的状态值若 entry `[+0x50]` 标志非 0 且当前时间 ≥ `[+0x8]`，就在 `[+0x0]..[+0x10]` 之间按 `[+0x8]..[+0x18]` 线性插值，否则取 `[+0x58]` 现值；angle == 0 跳过；否则取 `this+8` 的骨骼索引，`0x6A4D60` 取骨矩阵，把 angle **clamp 到 [−π/2, +π/2]（±90°）**，用 `0x540FF0`（X 轴旋转矩阵 builder；对比 `0x541130` 是 Z 轴版）与骨骼矩阵复合，`0x6A5B50` 写回骨骼。
6. **独立工厂路径**：本类 desc 的 vtable 第 10 号方法 `0xE17000` 会分配 0x10 字节 runtime（`vptr=0x19D7E4C`；`rt+4=desc+0xC` OperatorId、`rt+8=-1`、`rt+0xC=word desc+0x10` bone token）。但原版 **0 个**模板把 `#103130` 放进 `Operators`，这条路径是不是会被通用 operator 管理器触发，没有 NDF 先例（见 TT-T7）。
7. **未证实**：`torso_rotation` 由谁写入、是否等于“瞄准目标的上身角度”；旋转轴在骨架局部基向量中的实际方向；这些要实机看（TT-T5/T8）。

## 3. 全量实例图景

### 3.1 唯一实例与入边

- `#103130`，仅 2 个属性且都填；无 `ClassNameForDebug`、无 ObjectReference 出边。两个字段都是 TableString，是引用图的叶子。
- 全库递归引用扫描（List/MapList/Map）中指向它的只有：
  - `#94255 TCosmeticSkeletalAnimationOperatorDesc .Torso`
  - `#94263 TCosmeticSkeletalAnimationOperatorDesc .Torso`
- 没有任何 `TDepictionTemplate.Operators` 项直接引用它（0 次）；`Torso` 字段只在 `TCosmeticSkeletalAnimationOperatorDesc` 中声明（属性 id 1348）；27 个 SA 算子中仅 2 个有 Torso。
- 字符串表里 `'torso'` 全局只有 1 条（27906，就是本对象的 OperatorId）；`'Bip01 Spine'` 只有 1 条（27907）。没有值为 torso/biped 的 `DisabledOperators` 项。

### 3.2 可达链与共享

反向 BFS（从 `#103130` 沿所有 ObjectReference 反边）：

| 距离 | 对象 | 数量 |
|---:|---|---:|
| 0 | 本类 | 1 |
| 1 | `TCosmeticSkeletalAnimationOperatorDesc` | 2（`#94255`、`#94263`） |
| 2 | `TDepictionTemplate` | 742（主 372 + 副 370） |
| 3 | `TTimelyReceiverFactoryCarrier` | 742 |
| 4 | `TWeaponModelHolder` | 372 |
| 5 | `TGroupeCombatModuleDescriptor` | 372 |
| 6 | `TModuleSelector` | 372 |
| 7 | `TUniteAuSolDescriptor` | 372 |

- 742 个模板的入边都是 1（carrier）；每个模板 4 个 `DepictionAlternatives`，Selector 全为同一个 `TLodSelector #94256`；共 2,227 个不同 `TDepictionDescriptor`（2,226 个各自 1 入边 + 共享 `none #94254` 850 入边），SelectorId 分布 high 742 / mid 742 / low 742 / none 1。**这 2,227 个描述符都没有设置 `DisabledOperators` 属性**，没有 `'torso'`/`'biped'` 禁用项。
- 主副：主 `#94255` 372 模板/372 单位；副 `#94263` 370 模板/370 单位；交集 370。只有主、没有副的 2 个单位：`Unit_Soldat_Allemand_Leger_SOLO #19862`、`Unit_Soldat_US_Leger_SOLO #19866`。模板 per unit：2 个=370，1 个=2。
- 372 单位：`Category` 全 3；`Factory` 6:294、10:55、3:23；23 个国家（URSS 25、ITA 23、SA 22、US 20、FR 18、UK 18、TCH 17、POL 17、RDA 17、FIN 16、CAN/ISR/YUG/CHI 各 15、RFA/NOR/NK/ROK 各 14、ANZ/DAN/HOL 各 13、SWE/JAP 各 12）。名称都是步兵班：`Unit_2eme_REP #18648`、`Unit_75_Highlanders #18650`、`Unit_90_Motorstrelki #18651`、`Unit_ANZ_90_Commando #18686`、`Unit_Barkan #18843` 等。
- **全部共享**：1 个 Torso 对象 → 2 个 SA 算子 → 372 个单位。只改 `#103130.OperatedBone` = 改全部步兵武器外观的扭转骨；只改 `#94255`/`#94263` = 改 372/370 个单位的主/副外观。模板（每单位独立）可以单独换，但必须先克隆共享 SA 算子。

### 3.3 T-34 不适用

`Unit_T34_85M #19914` 的 Modules 里没有 `GroupeCombat`，走 `ApparenceModel #28611 → carrier #41578 → TDepictionTemplate #53658`。`#53658.Operators[0..7]` 依次是：`#58991 TCosmeticSetToPoseOperatorDesc`、`#59082/#58993 TCosmeticTurretOperatorDesc`、`#59334 TCosmeticStateDBWriterOperatorDesc`、`#59083 TCosmeticChassisPortingDesc`、`#59042 TCosmeticCaterpillarTrackOperatorDesc`、`#58997 TCosmeticMovementFXOperatorDesc`、`#59203 TCosmeticMovementSoundOperatorDesc`。**没有 `TCosmeticSkeletalAnimationOperatorDesc`/Torso/TorsoTwister**；T-34 也不在反向可达的 372 个单位里。不要拿 T-34 当本类模板。

## 4. 字段速查（全部 2 个声明属性）

| 属性 | 类型 | 值 / 填充 | 含义、证据与改法 |
|---|---|---|---|
| `OperatorId` | TableString | 1/1，`"torso"`（str index 27906） | 算子的字符串标识/名字（继承自 `TAbstractCosmeticMvtOperatorDesc`）。schema 直译“操作符 ID”。**唯一路径中不被读取**：SA 构造只取 `Torso->OperatedBone` token；全库无同名 Tag、无 `torso` 的 DisabledOperators、字符串表只出现这一次。改名按静态预期不影响扭转（TT-T4），但保留 `torso` 便于对照。不要拿它当绑定键。 |
| `OperatedBone` | TableString | 1/1，`"Bip01 Spine"`（str index 27907） | 要旋转的骨架骨骼名（schema 直译“操作的骨骼”）。不是 ObjectReference：骨架在 `.Ase2NdfBin`/`.baf` 资源里；NDF 只存 16-bit token，`0x146DBE0` 把它解析为骨骼索引。`Bip01 Spine` 是 Bip01 脊柱链第一根 spine，上半身 mask 权重 1.0、下半身 0.0。**换骨必须选目标骨架里真实存在的名字**（如 `Bip01 Spine1`，未实测）；保持原大小写/空格。写错骨名有风险（见 §6）。 |

## 5. 怎么用 / 怎么改

1. **确认对象**：打开单位对象页 → `Modules{GroupeCombat}` → `TModuleSelector.Default` → `TGroupeCombatModuleDescriptor.GfxWeaponModels` → `TWeaponModelHolder.GfxWeaponModel`（主）/ `GfxSecondaryWeaponModel`（副）→ `TTimelyReceiverFactoryCarrier.DepictionTemplate` → `TDepictionTemplate.Operators[0]`（SA 算子）→ `Torso` → `#103130`。车辆/坦克链（`ApparenceModel → Operators`）没有 Torso。
2. **只改一个单位的扭转骨（推荐的最小改法）**：克隆 `#103130 → T`，改 `T.OperatedBone`；克隆对应 SA 算子（`#94255` 主 / `#94263` 副）`→ A`，设 `A.Torso = T`；把该单位模板（`#81338` 主 / `#81339` 副）的 `Operators[0]` 改为 `A`。模板 1 入边、每单位独立，所以模板这一步只影响该单位；但 SA 算子与 Torso 原对象共享，**不能只改 #94255/#94263/#103130**。
3. **只想换 Torso 指针不变骨名**：同样要克隆 SA 算子 `A`，设 `A.Torso = #103130`（共享原 Torso），模板 `Operators[0] → A`；不要改共享算子的 Torso。
4. **主副分别改**：主 `#94255`、副 `#94263` 都指向同一个 `#103130`；要分别处理就分别克隆两个 SA 算子。只有 2 个 SOLO 单位（`#19862`、`#19866`）没副算子。
5. **全局改**：直接改 `#103130.OperatedBone` 会同时影响 372 单位/742 模板（主副都变）。先备份；只建议做对照实验。NDF 没有可调角度/轴/速度的字段——静态看到的 ±90° clamp、X 轴旋转、状态 `torso_rotation` 都是引擎常量/输入，改不了。
6. **不要做**：不要改 `OperatorId` 当绑定；不要把 `#103130` 直接加入 `Operators` 列表当“独立算子”；不要给 25 个乘员 SA 算子批量加 Torso（原版 0 例）；不要在正式单位上填不存在的骨名。
7. **验证**：改后进入战斗，让单位朝不同方向瞄准/开火，观察上身（Bip01 Spine 上段）是否相对下身扭转。纯 NDF 看不到效果时先确认单位确实走 GroupeCombat 链。所有实验规格见 §8（全部 `not_run`）。

## 6. 坑（重点）

- **共享极重**：`#103130` 同时服务 2 个共享 SA 算子 → 742 模板 → 372 单位。改 `OperatedBone` 前必须克隆；只克隆 Torso 不够，SA 算子还指着旧 Torso。
- **不是 `Operators` 成员**：全库 `TDepictionTemplate.Operators` 对 `#103130` 的引用 = 0；只有 `Torso` 指针。不要用“Operators 列表里找不到”判断它不存在；也不要因为它在 `Torso` 下就以为它在模板的 Operators 里。
- **`OperatorId='torso'` 不是键**：`Torso` 是 ObjectReference；SA 构造只读取 `Torso->OperatedBone`。全库 `'torso'` 只出现 1 次（本对象 OperatorId），没有 gameplay Tag、没有 `DisabledOperators` 项。
- **只有 2/27 个 SA 算子有 Torso**：两个共享步兵武器算子 `#94255/#94263`；25 个乘员 SA 算子（每乘员模板 1 个）全没有。给乘员加 Torso 无先例、结果未知（TT-T6）。
- **2 个 SOLO 单位**：`#19862`、`#19866` 只有主算子；主副克隆别想当然。
- **没有角度/轴/速度字段**：不要在本类找 MinYAngle/MaxYAngle/Axis/RPM/Weight。静态 clamp 是 ±π/2（±90°），输入来自运行时状态 `torso_rotation`；NDF 不能调。
- **无效 `OperatedBone` 有风险**：token 非 0 后 update 直接拿解析出的骨骼索引调用 `0x6A4D60`/`0x6A5B50`；在 `0xE16230` 可见路径里没看到 `boneIndex < 0` 的守卫（同族 carousel 有显式 `js` 跳过）。写错骨名可能不转，也可能异常/崩溃/骨骼错位；仅限隔离副本测试（TT-T3）。
- **不要用 DisabledOperators 禁用它**：本链 742 模板的 2,227 个 LOD 描述符 **0 个**设置 `DisabledOperators`（无 `'torso'`/`'biped'` 项）。低/残骸 LOD 是否仍执行扭转未测；想按字符串禁用先试验。
- **不要照抄 T-34**：T-34 没有 GroupeCombat、没有 SA、没有 TorsoTwister；其模板 Operators 是 SetToPose/Turret/StateDBWriter/ChassisPorting/CaterpillarTrack/MovementFX/MovementSound。本类在步兵 `GroupeCombat → GfxWeaponModels` 链。
- **不要和炮塔/铰链算子混**：没有 ZAxisNode/YAxisNode、Tag/TagIndex、Axis 引用或 `TTurretTwoAxisDescriptor` 角度对账。
- **LOD 共享对象顺带提醒**：本链 2,227 个描述符中 2,226 个各自 1 入边，`none #94254` 共享 850 入边；Selector 是同一个 `TLodSelector #94256`。不要把这些共享对象当成本类对象来改。
- **状态输入在 NDF 外**：`torso_rotation` 不在 NDF，单位状态由引擎代码写；纯改 NDF 只改“用哪根骨、谁带 Torso”，改不了“扭转多少/何时扭转”。实机观测需要 TT-T5/T8。

## 7. 样本链

```text
Unit_2eme_REP #18648  (FR, Category=3)
  Modules[13]{GroupeCombat} → TModuleSelector #20999
    → TGroupeCombatModuleDescriptor #34545
      → TWeaponModelHolder #47438
        ├─ GfxWeaponModel #59217 → carrier → TDepictionTemplate #81338
        │    → Operators[0] = #94255 TCosmeticSkeletalAnimationOperatorDesc
        │         → Torso = #103130 (OperatorId=torso, OperatedBone=Bip01 Spine)
        └─ GfxSecondaryWeaponModel #59218 → carrier → TDepictionTemplate #81339
             → Operators[0] = #94263 → Torso = #103130
```

- 两个模板各 1 个 Operators 项，都是 `[0]` 的 SA 算子；两个 SA 算子的 `OperatorId='biped'`、`DefaultAnimationKey='STAND'`、`Camera DefaultWorld`，区别只有 `AnimationFastAccessor #103129 / #103138`（见 SA 深档）。
- 2 个 SOLO 例外：
  - `Unit_Soldat_Allemand_Leger_SOLO #19862` → `#28301 → #41303 → #53386 → #70223 → #87659 → Operators[0] #94255 → Torso #103130`（无副）
  - `Unit_Soldat_US_Leger_SOLO #19866` → `#28322 → #41323 → #53410 → #70248 → #87677 → Operators[0] #94255 → Torso #103130`（无副）

## 8. 实验规格（**全部 not_run**）

| id | 状态 | 做什么 | 预期 / 观察点 |
|---|---|---|---|
| **TT-T1** | not_run | 在 `#18648` 的独立副本链上：克隆 `#94255→A`，去掉 A.Torso（保留 accessor）；克隆 `#81338→T'`，`T'.Operators[0]=A`，单位副本换 T'；副武器保持原样对照。进战斗多方向瞄准/开火。 | 预期没有 Torso 的 A 照常播动画但上身不再相对下身扭转；原版有 Torso 的会扭转 → 证明 Torso 是激活条件。若仍扭转，说明另有默认路径。 |
| **TT-T2** | not_run | 克隆 `#103130→T`，`T.OperatedBone='Bip01 Spine1'`；克隆 `#94255→A`，`A.Torso=T`；克隆 `#81338→T'`，`Operators[0]=A`，单位副本换 T'。与 `Bip01 Spine` 原版对照。 | 预期扭转支点上移到 spine1（或分布改变）；若完全一样/完全不转，检查骨名、大小写、骨架资源或解析。 |
| **TT-T3** | not_run | 风险探针：克隆 T，`T.OperatedBone='Bip01_NoSuch'`，其余同上。仅在隔离副本、先备份、低优先。 | 结果未知：可能不转/异常/崩溃/骨骼错位。`0xE16230` 没看到 boneIndex<0 守卫；观察到什么都要记录（包括崩溃日志）。 |
| **TT-T4** | not_run | 克隆 T，改 `T.OperatorId='torsoX'`（骨仍 Bip01 Spine）；克隆 SA 算子并指 T，替换单位模板。 | 预期与原名完全一致 → 支持 OperatorId 只是名字。若变化/不转，说明存在按 OperatorId 的隐藏消费，需修档。 |
| **TT-T5** | not_run | 若测试通道可注入 per-instance 状态 `torso_rotation`（引擎脚本/内存写状态；纯 NDF 不行）：依次设 0、+0.5 rad、−0.5 rad、+2.0 rad，量角/截图。 | 静态预期：0 不扭；±0.5≈±28.6°；+2.0 被 clamp 到 +π/2=90°；仅上身（Spine 子树）变，腿不变。若似按度而非弧度需记录。 |
| **TT-T6** | not_run | 取无 Torso 的乘员 SA 算子（如 `#94634`）克隆→A，给 A 加 Torso=#103130（或克隆它）；对应乘员体表模板 `Operators[0]→A`；同单位未改乘员对照。 | 原版 0/25；可能有效、无效或异常（乘员骨架/状态是否具备 Bip01 Spine 与 torso_rotation 未知）。验证能否推广到乘员。 |
| **TT-T7** | not_run | 独立 Operators 入口：克隆 `#81338` 模板；克隆 `#94255→A` 并去掉 A.Torso；把克隆的 `#103130`（Bip01 Spine）追加到 `T'.Operators` 第 2 项；单位副本换 T'。 | 若追加后可扭 → 通用 operator 管理器会调用本类工厂 `0xE17000`，本类可独立用；若不 → 必须有 SA 宿主。注意还要看 `torso_rotation` 状态是否存在。 |
| **TT-T8** | not_run | 不改 NDF，对常见带本类的步兵（`#18648`、`#18651`、`#18650` 等）在静止/站立瞄准/移动/射击/转向时从侧面和俯视截图，记录上身与瞄准方向关系、最大外观扭转角。 | 预期上身相对骨盆有额外旋转；记录是否只在瞄准/开火时、是否随目标方位、是否封顶 ±90°、低 LOD/残骸是否还生效。这是“像不像瞄准上身扭转”的实机证据。 |

## 9. 未决问题

1. **谁写 `torso_rotation`、由什么驱动**：EXE 里 `0xD0F730`、`0xD11980` 等函数用同一 key 调 `0xF79AA0` 写状态，但未能把调用者命名到具体 gameplay/动画模块；NDF 无此字段。它是否=瞄准/炮塔/目标方位、不同单位状态何时更新，未实机确认。
2. **旋转轴的确切骨架语义**：update 用 `0x540FF0`（X 轴旋转矩阵 builder，区别于 Z 轴 `0x541130`）再与骨骼矩阵复合；Bip01 Spine 的局部基/绑定姿态如何映射到“左右扭转”未验证。视觉上是水平扭转、侧弯还是混合？见 TT-T5/T8。
3. **无效 OperatedBone**：`0x146DBE0` 对不存在骨名返回什么（是否 -1）？`0xE16230` 未见 boneIndex<0 守卫；缺少完整调用路径验证。
4. **OperatorId='torso' 是否本路径外有用**：SA 构造只读 Torso->OperatedBone；全库无同名 Tag/DisabledOperators。编辑器/调试/通用 operator 管理器是否按它注册/显示，未查清。
5. **独立 runtime 路径**：desc vtable 方法10 的工厂 `0xE17000` 在原版 NDF 结构从未被触发（0 次入 Operators）；手动加入 Operators 是否会被通用管理器更新未知（TT-T7）。
6. **25 个乘员 SA 算子为什么没有 Torso**：不需要？骨架/状态不具备？没配？给乘员克隆加 Torso 未知（TT-T6）。
7. **状态过渡字段语义**：entry 的 +0x50 标志、+0x8/+0x18 时间、+0x0/+0x10 两值、+0x58 现值及其线性插值由谁设置、是否平滑转向、时间单位为何，未定位。
8. **LOD/DisabledOperators 交互**：本链 2,227 个描述符均无 DisabledOperators；给 low/wrecked 写 `'torso'`/`'biped'` 是否能禁用扭转？原版无先例，未测。低 LOD 是否还播骨骼动画/消费状态未知。
9. **与上下半身 mask/动画 accessor 的依赖**：改变 accessor、DefaultAnimationKey 或 mask 权重是否影响扭转量，未测。
10. **不同兵种/国家是否观感一致**：数据上 372 单位都指向同一对象、同骨名、同状态逻辑；但状态写入者可能随兵种/武器不同，未实机确认。

## 10. 证据与来源

### 10.1 数据（全量只读重算）

- `data/ndf/everything.ndfbin`：126,019 对象 / 375 类。本类 1 个对象 `#103130`；声明属性恰 2 个（`OperatorId`、`OperatedBone`）；该对象属性集合恰为这两个且 1/1 填充；0 ObjectReference 出边；无 `ClassNameForDebug`。
- 全库递归入边：仅 `#94255.Torso`、`#94263.Torso`。`Torso` 字段只在 `TCosmeticSkeletalAnimationOperatorDesc` 声明；27 个 SA 算子里 2 个有 Torso；25 个乘员没有；0 个模板 Operators 直接引用本类。
- 反向 BFS 可达：742 模板 / 742 carrier / 372 `TWeaponModelHolder` / 372 `TGroupeCombatModuleDescriptor` / 372 `TModuleSelector` / 372 `TUniteAuSolDescriptor`；每条模板 in-degree=1；742 模板各自只有 1 个 Operators 项且在 `Operators[0]`。
- 372 单位：Category 全 3；Factory `6:294 / 10:55 / 3:23`；23 国（完整表见 JSON `instance_stats.unit_countries`）；2 个 SOLO 单位只有主算子：`#19862`、`#19866`。
- LOD：742 模板 × 4 alternatives → 2,227 个不同 `TDepictionDescriptor`（2,226 个 1 入边 + 共享 `none #94254` 850 入边）；Selector 全 `TLodSelector #94256`；**0 个**描述符设置 `DisabledOperators`，无 `torso`/`biped` 项。
- T-34 `#19914` 不在可达集；`#53658.Operators` 为 SetToPose、2×Turret、StateDBWriter、ChassisPorting、CaterpillarTrack、MovementFX、MovementSound，无 SA/Torso。
- 样本链 `#18648`：`Modules[13]{GroupeCombat} → #20999 → #34545 → #47438 → #59217/#59218 → #81338/#81339 → #94255/#94263 → Torso #103130`。

### 10.2 EXE 只读静态（全部地址见 JSON evidence）

- RTTI：desc TD `0x1F16598` / COL `0x1BDF838` / vtable `0x19D7E64`（13 方法，`0x19D7E68` 起）；runtime TD `0x1F158A0` / COL `0x1BDF7D4` / vtable `0x19D7E48`（6 方法，`0x19D7E4C` 起）；SA runtime TD `0x1F15868` / COL `0x1BDF090` / vtable `0x19D7BC0`（6 方法），基类含 `TCosmeticTorsoTwisterOperator`。
- desc 方法：`10=0xE17000`（工厂，alloc 0x10；rt+4=desc+0xC、rt+8=-1、rt+0xC=word desc+0x10）、`12=0xE175C0`（返回 `torso_rotation` token `{0, [0x202E388]+0x90, 0}`）。runtime 方法：`1=0xE17B80`（token→骨索引）、`3=0xE16230`（update）。
- 状态键来源：`0xF76350` 全局构造函数把 `0x19EDAE4` 的 `"torso_rotation"` 经 `0x4E8A20` 取 token 后写入 `[edi+0x90]`（`0xF7681C`）；下一个 `"world_layer"` 写到 `+0x94`。
- SA 构造 `0xE10AE0`：`desc+0x10`=Torso；非空取 `word[Torso+0x10]`=OperatedBone token，传基类 `0xE15480`；没有 Torso 时 token=0；SA 的 `OperatorId` 槽是 `biped`（本对象 `torso` 未读）。
- SA update `0xE11FD0`：`0xE17610` 判 word[this+0xC] 非 0 → `0xE12389` 调 `0xE16230`。后者读 per-instance 状态 `torso_rotation`（`0x1492CD0` on arg2+0x8C）、可选 t0/t1 线性插值、angle==0 跳过、clamp ±π/2（`0x194B504/0x194B4C4`）、`0x540FF0` X 轴旋转矩阵、`0x6A4D60` 取骨矩阵/`0x6A5B50` 写回。
- `0x540FF0` 与 `0x541130` 的矩阵对照显示前者是 X 轴旋转、后者是 Z 轴旋转；骨架局部基如何映射未测。

### 10.3 文档 / 社区

- `docs/modules/DEEP_PLAN.md` §2（档案格式；key_fields 须覆盖全部声明属性）。
- `data/reports/schema_reference.json` → `TCosmeticTorsoTwisterOperatorDesc`（objects=1；2 props）；`data/schema/unit_schema/class_schema_all.json` 同。
- `docs/UNIT_SCHEMA.md` L549：`TCosmeticTorsoTwisterOperatorDesc | 1 | 2 | OperatedBone, OperatorId`。
- `docs/modules/deep/TCosmeticSkeletalAnimationOperatorDesc.md`/`.json`（Torso 2/27→#103130；#94255/#94263 372/370；25 乘员无 Torso；Torso RTTI）。
- `docs/modules/deep/TWeaponModelHolder.md` §4.2、L104–115、L149–162（742 个顶级模板各 1 个 Operators、只有 #94255/#94263；步兵 372 units 的 GroupeCombat→GfxWeaponModels 链；模板 1 入边）。
- `docs/modules/deep/TCosmeticMvtCarouselOperatorDesc.md`/`.json`（同族 `TAbstractCosmeticMvtBoneOperatorDesc`/`TAbstractCosmeticMvtOperatorDesc`；OperatorId/OperatedBone 的继承；EXE 静态方法先例）。
- `docs/modules/deep/THierarchicalASEModelSkeletonMask.md` L80–110（Bip01 Spine：TOP 权重 1.0、BOTTOM 0.0）；`docs/SKELETON_SKINNING.md` §34 L673–699（.baf 的 bip01 spine、骨层次）；`docs/MODEL_PATTERNS.md` L95–96（步兵 Bip01 骨架）。
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7 L355–382（车辆 ApparenceModel→carrier→模板→Operators 链，仅作对比）；`docs/NDF_DATA_GRAMMAR.md` §1 L54/59/75–79（TableString / ObjectReference）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L266–268（`TCosmeticSkeletalAnimationOperatorDesc` 的 `Torso`；铰链同族 `OperatedBone`）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md` §Cosmetic rotation（只讲 ZAxisNode/YAxisNode 炮塔；未提 TorsoTwister）；`.../visuals.md` §Animation（只讲动画绑定 FileName）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L9788–9825（desc/runtime 名称及 Torso 属性字段类型）。
- `web_search` 2026-12-22 查询 `TCosmeticTorsoTwisterOperatorDesc`、`Wargame Red Dragon torso twister operator Bip01 Spine`、`torso_rotation Wargame Eugen`：无相关公开结果；社区依据取仓库 `archive/` 的 Toolkit/rd_mod 文档。
- EXE：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe` 只读静态（pefile + capstone，`archive/shelved/tools_legacy/asm.py`）；未启动游戏。

> 本档案文件：`docs/modules/deep/TCosmeticTorsoTwisterOperatorDesc.md`；机读：`data/modules/deep/TCosmeticTorsoTwisterOperatorDesc.json`。作者 `deep-torsotwister`，更新 2026-12-22。
