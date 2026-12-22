# THeliApparenceModuleDescriptor · 直升机外观控制器（HeliApparence）

> 状态：**needs_test**　·　置信度：**推测**（数据/字段/计数为确定；运行时效果未实测）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…99dc2c8`；126,019 对象 / 375 类）全库只读重算，2026-12-21。
> 旧档：`docs/modules/03-visual.md` §THeliApparenceModuleDescriptor、`docs/modules/NEEDS_USER.md` 第 5 项。\
> 配套 JSON：[`data/modules/deep/THeliApparenceModuleDescriptor.json`](../../../data/modules/deep/THeliApparenceModuleDescriptor.json)（全部证据、来源、实验规格）。

## 一句话

**直升机专用控制器的“空壳”描述符**：全库只有 `#30805` 一个实例、只有一个字段 `ControllerName='HeliApparenceController'`；262 个 `TUniteAuSolDescriptor` 的 `Modules['HeliApparence']` **直接共用**它，且与“移动类 = `TMouvementHandlerHelicopterDescriptor`”**262/262 一一对应**；T-34 等其它 1,942 个 AuSol 单位都没有。它自己不存任何外观数据——262 架全部另有普通 `ApparenceModel`，旋翼操作符在普通 `TDepictionTemplate` 里。最有力的推断是**把直升机接入引擎 `THeliApparenceModule`／原生旋翼控制器的开关**（不是“纯标记”），但删除/改名后到底会发生什么尚未实测。

## 1. 数据速览

| 项 | 实测值 |
|---|---|
| 类 | `THeliApparenceModuleDescriptor`（NDF 375 类之一；类声明 1 个属性） |
| 实例 | **1 个**：`#30805`；无 `ClassNameForDebug`、无 `_ShortDatabaseName` |
| 声明属性 | **1 个**：`ControllerName: TableString`，1/1 = `"HeliApparenceController"`（100% 填充） |
| 出引用 | **0**（唯一字段是字符串，不是 ObjectReference） |
| 直接入边 | **262 条**，全为 `TUniteAuSolDescriptor.Modules['HeliApparence']`，全是直挂；**无 `TModuleSelector` 包壳** |
| 间接入边 / 其它类引用 | 无。没有经 selector/filter 的第二条路径。 |
| 与移动类关系 | 2,204 个 `TUniteAuSolDescriptor` 中 262 个 `TMouvementHandlerHelicopterDescriptor`；**262/262 都有且仅有这些挂它**。 |
| 非直升机 | 1,942 个 AuSol 单位（1,663 陆车 + 279 固定翼）**0 个**挂它；T-34 也没有。 |
| 普通外观 | **262/262 都有** `TApparenceModelModuleDescriptor`（ControllerName 全 `MainApparenceController`，各有不同实例、carrier、template）。 |
| 旋翼 operator | 262/262 的 `TDepictionTemplate.Operators` 各含 **恰 1 个** `TCosmeticRotorPortingDesc`（`OperatorId='Rotors'`）；非直升机 0 个。 |
| 共享 selector | **260/262** 模板用 `TWreckageAndLodSelector #58999`（T-34 `#53658` 也用它）；**2/262** 用 `TDebugDepictionSelector #18562` 且只有 1 条 alt。 |
| 孤立链 | 另有第 **263** 个含 rotor operator 的模板：`#114917 → #114918`（Mi-24_Hind 网格），无任何单位引用它。 |

### 旧浅层说法需要修正的地方

旧档称它是“262 架直升机共用的单字段标记，实际效果未知”，数据部分基本对，但：
- 它不是 `TModuleSelector`，也**没有共享 selector 包壳**；“262 家共用”是 262 条 **直接** 引用同一个 `#30805`。
- 它与“全部直升机”是 **100% 双向一一对应**（不仅是“262 架共 262 架”的样本）。
- 这 262 架都另有普通外观和 rotor operator；**“单字段标记”不能解释它为何单独存在**——EXE 有对应的 `THeliApparenceModule` 运行时类和独立 controller token，rd_mod 也把它当“原生旋翼控制器”使用。

## 2. 它做什么：事实、EXE 线索、推断

### 2.1 数据能确定的

- 本类是只写 `ControllerName` 的 **controller-only 描述符**：没有 `Depiction`、没有 `GfxDescriptor`、没有 `RotorPack`、没有 `Selector`、没有数值或布尔开关。真正的网格/LOD/动作/旋翼都在别处。
- 它是**所有直升机的公共挂点**：`Modules['HeliApparence'] → #30805`（直挂），262/262 直升机都有，所有非直升机都没有；T-34 也没有。
- 所有 262 架还有完整的普通外观链，链上每个模板都有一个 `TCosmeticRotorPortingDesc`，所以**旋翼动画本来就在普通 `ApparenceModel` 里**。
- 262 个直升机模板各有 1 个 rotor operator，但 262 个模板共享的只是 **5 个 `TCosmeticRotorPortingDesc` 对象**；`RotationSpeed` 只有 3 种组合（见 §5）。

### 2.2 EXE 线索（只读扫描，未运行游戏）

`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B；SHA-256 `fe70e785…ecde`）：

- 字符串表里有 `HeliApparenceControllerName`（VA `0x19A6698`，`.text 0xA840BF` 的 push，属于一串 token 注册循环）与 `HeliApparenceModuleName`（VA `0x19AD5A0`，`.text 0xB1D693` 的 push）。另有反射名 `THeliApparenceModuleDescriptor`（VA 约 `0x19C306D`）。
- RTTI（`archive/shelved/reverse_engineering/re_rtti.txt:8568-8569`）同时有：
  - `.?AVTHeliApparenceModuleDescriptor@IA@Eugen@@` → 基类链含 `TModuleDescriptor`（同 `TApparenceModelModuleDescriptor`）
  - `.?AVTHeliApparenceModule@IA@Eugen@@` → 基类 `TModuleInstance`（同 `TApparenceModelModule`、`THaloModule`）
- 也就是说：NDF 不是单纯“多了个名字”；引擎有专门的 **C++ 描述符类 + 运行时模块类**（不是把 Heli 当成普通 `TApparenceModelModule` 的另一种 controller 字符串）。这与“空壳=把单位注册到 C++ 控制器”的架构一致。**但没有函数级反汇编/符号，无法仅凭这些证明它的行为。**

### 2.3 社区线索（rd_mod，很强的工程实践证据）

- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md:106`：`HeliApparence | THeliApparenceModuleDescriptor | 262 | 直升机旋翼外观`。
- `archive/research/rd_mod-src/development/docs/FPV.md:75`：FPV 克隆链“移除旋翼与残骸控制器”。
- `archive/research/rd_mod-src/fpv.md:141` 第 7 步：在给 FPV 建好私有四轴 mesh/depiction、4 个 rotor、rotor-pack、rotor-operator 后，**“恢复 FPV 的 HeliApparence 模块供原生旋翼控制器使用”**。
- `development/tools/runtime/fpv/build_data.py`：`:235` 先 `del modules['HeliApparence']`（注释：*No rotor, crash or corpse controllers may retain a Kiowa mesh reference*）；`:326-346` 在 `if visuals:` 分支克隆完私有外观对象后 `modules['HeliApparence'] = ref(30805)`；`verify_data.py:121` 断言该引用。
- 局限：`fpv.md:409` 明说游戏内“四个旋翼独立轴心和悬停/移动时持续匀速转动仍由用户验收”，所以这是**设计与集成记录**，不是本模块的独立 A/B 实测。
- `loitering/build_data.py:116`、`datalink/build_data.py:42` 还把 `'HeliApparence' in mods` 作为直升机分类条件之一——作者确实把它当直升机标志，但这是启发式，不是行为证据。

### 2.4 目前最合理的推断（未实测）

`THeliApparenceModuleDescriptor` 是挂在直升机 `Modules['HeliApparence']` 的 controller 注册项：引擎按 `ControllerName='HeliApparenceController'` 实例化 `THeliApparenceModule`，后者很可能负责根据直升机状态驱动/启用普通 `DepictionTemplate` 中 `OperatorId='Rotors'` 的 `TCosmeticRotorPortingDesc`（旋翼旋转、模糊 FX `FX_Helice_1/2`、可能还有旋翼相关的状态切换）。**它不直接包含任何旋翼参数**；没有它时，旋翼 operator 是否还会被 tick、是停转还是无模型，未知。

## 3. 声明属性（全部：只有 1 个）

| 属性 | 类型 | 填充 | 典型值 / 说明 |
|---|---|---|---|
| `ControllerName` | `TableString` | 1/1 | `HeliApparenceController`。唯一的赋值；`#30805` 是唯一对象。 |

- **没有别的属性**：没有 `_ShortDatabaseName`、`ClassNameForDebug`、selector 字段、开关、数值。
- 它和单位 `Modules` 的 **key `HeliApparence`** 不是一回事：key 是槽名，`ControllerName` 是引擎 controller 名。不要把 `HeliApparenceController` 写进 Modules key，或反过来。
- schema_reference 里的 `sample: ["12483"]` 是字符串表索引，不是真实值；按 NDF 字符串表还原是 `"HeliApparenceController"`（和 `TInflammableModuleDescriptor` 的 sample `10423` 同类情况）。

### 怎么改

1. **不要就地改 `#30805`**：262 个单位共用它。要改/做实验，先 clone 描述符，改新对象的 `ControllerName`，只把目标单位的 `Modules['HeliApparence']` 改为指向克隆体。
2. 想换旋翼参数，**不要在本类找字段**：去外观链（§5）改 `TCosmeticRotorPortingDesc` / `TGfxDescriptorRotor`，并且先 clone 链上的共享对象。
3. 克隆体没有名字字段可依赖；本对象没有 `_ShortDatabaseName`/`ClassNameForDebug`。是否要补名/引擎按对象 id 还是 controller 名识别 clone，未测（T-HELI-02）。
4. 目前 `data/editor/project.json` 只有 1 个单位（T-34）且**没有导入 `#30805` 或任何 HeliApparence 模块**；要在 `/unit` 里操作，需先从原版数据导入一架直升机或该对象。

## 4. 谁挂（引用面）

- **262 个 `TUniteAuSolDescriptor`** 的 `Modules` 里都有 `HeliApparence`，值直接是 `#30805`。路径示例：`#20295 → Modules[19]{HeliApparence}`；每条只有一个槽、一个引用。
- 这 262 个 = 全库所有 `TMouvementHandlerHelicopterDescriptor` 单位（`MouvementHandler` 的 `TModuleSelector.Default`）。全库 AuSol 的移动类：1,663 陆车 / 279 固定翼 / 262 直升机。**没有反例**：没有非直升机挂它，也没有缺它的直升机。
- Factory 分布：**11 直升机 167、10 侦察 45、3 后勤 42、12 海军 8**（合计 262）。
- 共同元数据：`UnitMovingType` 262/262=6，`Category` 262/262=2。
- 例：`Unit_A109_CM_ITOW_ITA #20295`、`Unit_AH64_Apache #20315`、`Unit_MI24_Hind #20417`、`Unit_MI28A_Havoc #20420`、`Unit_CH47_Chinook #20358`、`Unit_Ka_50 #20395`。
- 要枚举完整 262 家：扫描 `everything.ndfbin` 中 `TUniteAuSolDescriptor.Modules`，取 key=`HeliApparence` 的对象即可；本次重算的 262 家与全部直升机移动类完全一致。
- **T-34 不用**：`Unit_T34_85M #19914` 的 25 个 Modules 里没有 `HeliApparence`。非直升机的 1,942 个 AuSol 也都没有。

## 5. 关系：共享 selector 与旋翼链（这些不是本类的引用！）

```
运行时关联（EXE；不是 NDF ObjectReference）
  ControllerName "HeliApparenceController"
       ├─ 描述符类 THeliApparenceModuleDescriptor（基类 TModuleDescriptor）
       └─ 运行时类 THeliApparenceModule（基类 TModuleInstance）

TUniteAuSolDescriptor (262 个直升机)
  └─ Modules['HeliApparence'] ──直挂──▶ THeliApparenceModuleDescriptor #30805   ← 本类，唯一字段，0 出引用

同一批 262 个单位的另一条普通外观链（每架各不相同的对象）：
  TApparenceModelModuleDescriptor (ControllerName=MainApparenceController)
    └─ Depiction → TTimelyReceiverFactoryCarrier
         └─ DepictionTemplate
              ├─ Selector：260× TWreckageAndLodSelector #58999
              │             2× TDebugDepictionSelector #18562
              └─ Operators：每个模板恰 1 个 TCosmeticRotorPortingDesc (OperatorId='Rotors')
                    └─ RotorPack (TGfxDescriptorRotorPack)
                         └─ ListeRotor → 2× TGfxDescriptorRotor
```

### 5.1 共享的 DepictionTemplate.Selector

| Selector | 对象数 / 全局用量 | 262 架中的用量 | 备注 |
|---|---|---|---|
| `TWreckageAndLodSelector #58999` | 全库唯一；被 **1,832** 个 `TDepictionTemplate` 引用（1,829 个 AuSol 单位经外观链用它） | **260** | **T-34 的 `#53658` 也用它**；阈值 `HighMidLimit=20000`、`MidLowLimit=45000`、`WreckedHighMidLimit=10000`、`WreckedMidLowLimit=25000`，keys=high/mid/low/wreckedhigh/wreckedmid/wreckedlow。不要为了改一架直升机去改它。 |
| `TDebugDepictionSelector #18562` | 全库唯一、0 个属性；被 **390** 个模板引用 | **2** | 两个异常：`Unit_AH1_Cobra_Sidewinder #20305`、`Unit_MI24_Hind #20417`；这两个模板只有 1 条 `DepictionAlternative`（其他 260 个各 6 条），且缺 `ProductionYear`/`UnitTypeTokens`（#20305 还缺 `Nationalite`）、`MaxDeployableAmount` 全 0——疑为测试/占位单位。 |

> 注意：262 个直升机模板各自不同（262 个不同 template、262 个不同 carrier），共享的只是 selector 这个**全局单例**和 rotor operator 这 5 个对象。**本类与 selector 之间没有 NDF 引用关系。**

### 5.2 5 个共享 `TCosmeticRotorPortingDesc`（旋翼的真正参数）

全库只有 5 个 `TCosmeticRotorPortingDesc`，都有 `OperatorId='Rotors'`，各指 1 个 `TGfxDescriptorRotorPack`（5 个），每包 2 个 `TGfxDescriptorRotor`（10 个，各自入引用 1）。263 个模板的 `Operators` 共引用 263 次。

| operator | 有主直升机模板数 | 备注 | 第 1 个 rotor（5 叶）RotationSpeed | 第 2 个 rotor（2 叶）RotationSpeed |
|---|---:|---|---:|---:|
| `#74518` | 62 | — | −242 | 968 |
| `#74534` | 176 | 另有 1 个孤儿模板 `#114918` 也引用它 → 入边 177 | 242 | 968 |
| `#74560` | 8 | — | −242 | 968 |
| `#75132` | 15 | — | 242 | −242 |
| `#75770` | 1 | `Unit_MI28A_Havoc #20420` 专用 | 242 | 968 |

共同字段（262 架全部一致）：
- 第 1 个 rotor：`NbBlade=5`、`BladesBoneName='Helice_LS_1'`、`RotorBoneName='Bloc_Moteur_1'`、`BlurActionId=['FX_Helice_1']`
- 第 2 个 rotor：`NbBlade=2`、`BladesBoneName='Helice_LS_2'`、`RotorBoneName='Bloc_Moteur_2'`、`BlurActionId=['FX_Helice_2']`
- 两者 `RotationAxis=(0,0,1)`；`RotationSpeed` 只有 3 种组合：`(-242, 968)=70 架 (74518+74560)`、`(242, 968)=177 架 (74534+75770)`、`(242, -242)=15 架 (75132)`。**单位未知，不要把它当 RPM。**
- 262/262 个模板的 `Actions` 都含键 `FX_Helice_1`、`FX_Helice_2`（`BlurActionId` 与它们对应）。例：#55619 的 `FX_Helice_1 → #75369 TSequencingActionHappening → #90325 TActionDescriptorLaunchEffetOnSousMobile`；`FX_Helice_2 → #74625 → #89893`。

### 5.3 第 263 个 rotor 模板是孤儿

`TTimelyReceiverFactoryCarrier #114917 → TDepictionTemplate #114918 → TDepictionDescriptor #114919 → TResourceMultiMaterialMesh #114916`，网格 FileName 为 `GameData:/Assets/3D/Units/URSS/Helicos/Mi-24_Hind/Mi-24_Hind.Ase2NdfBin`。`#114917` **无任何入引用**，`#114918` 只被 `#114917` 引用。它只有 1 条 alt、4 个 Operators（含 rotor operator `#74534`）、Selector `#58999`、16 条 Actions。它不在 262 架直升机链上；来源未知（疑似删掉的重复 Mi-24 Hind 外观）。它使 `#74534` 的入边数变成 177。**不要把它当正常单位模板。**

### 5.4 T-34 的对照

`Unit_T34_85M #19914` 无 `HeliApparence`；其外观是 `ApparenceModel #28611 → #41578 → template #53658`，Selector = `#58999`（和 260 架直升机共享同一单例），8 个 Operators 中 **没有** `TCosmeticRotorPortingDesc`。全库含 rotor operator 的 AuSol 模板恰好 = 262 架直升机模板 + 1 条孤儿链。

## 6. 拼装 / 修改步骤

1. **新直升机**：必须有 `MouvementHandler → TMouvementHandlerHelicopterDescriptor`（可经 selector）和普通 `ApparenceModel`（`MainApparenceController`、完整 Depiction 链）；再在 `Modules` 加 `HeliApparence` → **直挂 #30805**。不要包 `TModuleSelector`（数据中 262 家没有一家这么做）。
2. **沿用原件**：共享 #30805 无害。若要在 `/unit` / `unit_editor.py` 里按 controller 链接，用 `HeliApparenceController`（不是 `MainApparenceController`，也不是 key `ApparenceModel`）。当前 `data/editor/project.json` 尚未导入 `#30805`，需先从原版 NDF 导入／克隆。
3. **做隔离实验**：clone `#30805` → 新对象（ControllerName 可保持原值/改错名），把目标单位的 `HeliApparence` 指向克隆体；同时保留 `ApparenceModel #30797` 等其余模块作对照。
4. **调旋翼**：clone 该模板的 `TCosmeticRotorPortingDesc` → 再 clone 它的 `RotorPack` 与两个 `TGfxDescriptorRotor` → 改 `RotationSpeed`/`NbBlade`/`BladesBoneName`/`RotorBoneName`/`BlurActionId` → 回接 template.Operators。**不要就地改**：`#74534` 被 176 架直升机共用（另有 1 孤儿），`#74518` 62 架，`#75132` 15 架，`#74560` 8 架。
5. **只改 LOD/选择器**：改 `DepictionTemplate.Selector`（目标指向 clone 的 selector）；`#58999` 全库 1,832 个模板共享，别直接改。`#18562` 也有 390 个模板用。
6. **不要**：不要用本类替代 `TApparenceModelModuleDescriptor`；不要在非直升机上硬加它来“造旋翼”；不要相信 `ClassNameForDebug`——这个对象没有。

## 7. 坑（先读）

1. `#30805` 是 262 家直接共享的唯一对象；不要就地改、不要就地删。要改只改克隆体，并只把目标单位的 `Modules['HeliApparence']` 指过去。
2. 本类 **不是** `TApparenceModelModuleDescriptor`：262/262 直升机都另有普通外观链。只给单位挂 HeliApparence 不会凭空有模型；只删它是否丢模型未知。
3. 旋翼参数不在本类：`TCosmeticRotorPortingDesc → RotorPack → 2×TGfxDescriptorRotor`。5 个 operator 共享，且 `RotorPack`/rotors 也各只被对应 operator 引用一次，改它们仍须整套 clone。
4. **共享 selector 不是本类的**：260/262 个直升机模板用全局 `TWreckageAndLodSelector #58999`；全库 1,832 个模板用它，T-34 也用。别为一个单位改它。
5. **2 个异常单位**（`#20305`、`#20417`）用 `TDebugDepictionSelector #18562`、仅 1 条 alt、缺多项元数据；可能是测试/占位内容，不应作为正常 6-LOD 模板或“262 架都同构”的证据。
6. **263 个含 rotor 模板** ≠ 262 架直升机：第 263 个是 `#114917/#114918` 的无主 Mi-24_Hind 链；它让 `#74534` 入边为 177（176+1）。别把它当单位。
7. 5 个 rotor operator 的 `RotationSpeed` 只有 3 种组合；`RotationSpeed` 的单位/符号含义没有文档，**不是已验证的 RPM**。正负号是否控制旋转方向未实测。
8. `BlurActionId=['FX_Helice_1']/['FX_Helice_2']` 与模板 `Actions` 的键同名（262/262 都能找到）。只改 `BlurActionId` 或 Actions 键会让模糊效果失配（未测）；别把“动作名”和“operator 字段”混着改。
9. **“单例、只写 ControllerName”并不等于无效占位**：`TInflammableModuleDescriptor`、`TTargetCoordinatorModuleDescriptor`、`TTargetManagerModuleDescriptor`、`TAttacheAeroportModuleDescriptor` 等同样单实例/单字段；它们大多通过 1 个共享 `TModuleSelector.Default` 被 2,227/279 等单位引用（如 TInflammable #34415 的唯一入边是 selector #20863，后者 2,227 条入边）。区别是 HeliApparence 是 262 条**直接**引用、没有 selector。
10. 不要把 Modules key `HeliApparence` 与 ControllerName `HeliApparenceController` 混用；也不要把 EXE 的运行时类 `THeliApparenceModule` 当成 NDF 类。
11. 这里的“262 家”包括 2 个异常隐藏单位；正常可玩单位并非 262 架都有相同 6 条 LOD/正常元数据。做全量批量编辑前先按 `Selector` 和完整字段筛一遍。
12. 不要因为旧文档猜“旋翼/起落架专用”就写死结论：数据中**没有**起落架相关字段/operator 的证据；本类没有任何可见效果被实测。

## 8. 未决问题

- **核心**：`HeliApparence` 槽 / `THeliApparenceModule` 的运行时效果到底是什么？删除、改错 ControllerName 后：旋翼停转？模糊 FX 消失？整机模型还在吗？起落架/悬停特效/残骸会不会变？没有 A/B 数据。
- **机制**：EXE 只有 RTTI/字符串，没有函数级符号；它读不读 movement 状态、是否真的驱动 `TCosmeticRotorPortingDesc`、还是独立视觉效果，未知。
- 为何 262 架直接共享同一空描述符，而其他 controller-only 模块常经共享 `TModuleSelector`？是省对象还是引擎要求？
- 两个 `TDebugDepictionSelector` 异常单位（`#20305`、`#20417`）与第 263 条孤儿模板 `#114917/#114918` 的来源；是不是开发残留/占位，能否在游戏中出现。
- `RotationSpeed` 的单位、符号语义；`74518↔74560` 与 `74534↔75770` 两对值完全重复的原因。
- 把 `HeliApparence` 加到 T-34/固定翼/导弹会怎样（校验拒绝、崩溃、沉默还是副作用）；把克隆体的 `ControllerName` 改成 `MainApparenceController` 或无效串会怎样。
- WARNO/Wargame 其他作品是否沿用同类 `THeliApparence`：本次 web_search 与本地 archive 未找到；WARNO Steam guide 只泛述 Aerial depiction，未提该类。

## 9. 实验规格（全部 `not_run`，由 lead 统一测试通道执行；本次未启动游戏）

| ID | 改法 | 判据 / 预期 |
|---|---|---|
| **T-HELI-01** | 克隆 `Unit_A109_CM_ITOW_ITA #20295` 两份：A 原样；B 只删 `Modules['HeliApparence']`（保留 ApparenceModel #30797 及 carrier/template）。同场看静止/悬停/移动时模型、旋翼、模糊、残骸等。 | B 仍显示但旋翼停/模糊消失 → 本类影响旋翼控制器；B 整机无模型 → 普通外观也依赖它；A/B 无差 → 此版本非必需或纯标记。 |
| **T-HELI-02** | clone #30805 → D 保持 `HeliApparenceController`；E 改 `HeliApparenceControllerX`；F 改 `MainApparenceController`。三架 Unit_A109 克隆分别只改挂到 D/E/F，原件不动。 | D=A → clone 等价、对象 id 无魔力；E 若失效应支持字面匹配注册；F 看是否误解为普通外观 controller；无差→该字段/注册路径不影响行为。 |
| **T-HELI-03** | 给 T-34 #19914 克隆和一辆固定翼克隆的 Modules 各加 `HeliApparence → #30805`（保留 ApparenceModel）。 | 看是否接受/报错/崩溃；两者模板无 rotor operator，预期无旋翼；不要在唯一原版安装上做。 |
| **T-HELI-04** | 克隆 A109，删 `ApparenceModel` 槽但留 `HeliApparence` 与其余模块。 | 预期无模型 → 证明本类不存外观数据、不是普通外观的替代。 |
| **T-HELI-05** | 克隆 `Unit_MI28A_Havoc #20420` 的私有 rotor 链（operator #75770、pack #90563、rotor #100483/#100484），改第 1 个 rotor 的 RotationSpeed（242→−242/600）与 NbBlade；或改 BlurActionId 不匹配。 | 若旋转方向/速度/模糊随 operator 字段变 → 旋翼真实配置在普通外观链；可判读 RotationSpeed 符号/单位与 BlurActionId 关系。 |
| **T-HELI-06** | 隔离安装：只改共享 `TCosmeticRotorPortingDesc #74518` 的 RotationSpeed（不 clone），看使用它的 62 架（A109 #20295、AB204B #20300 等）是否一起变；再 clone 并只回接一架。 | 预期 62 架同变 → 实证共享面与“必须 clone operator/pack/rotors”。 |
| **T-HELI-07** | 检查异常单位 `Unit_AH1_Cobra_Sidewinder #20305`、`Unit_MI24_Hind #20417` 能否在军械库/战斗出现，对比 `Unit_AH1_Cobra #20304`；能否把 selector 换成 #58999 并补 6 条 alt。 | 若不可用/LOD 怪异 → 确认是测试/占位残留；若可用，进一步问 TDebug 选择器语义。 |

## 10. 证据与来源（简）

- **数据重算**：`everything.ndfbin` 126,019 对象/375 类；1 实例 `#30805`；1 属性 `ControllerName` 1/1 = `HeliApparenceController`；0 出引用；262 条直接入边全部来自 `TUniteAuSolDescriptor.Modules['HeliApparence']`；与 262 架 `TMouvementHandlerHelicopterDescriptor` 100% 一一对应，1942 个非直升机 0。
- **外观交叉**：262/262 有 `TApparenceModelModuleDescriptor`（Main，各有不同实例）→ 262 个 carrier → 262 个 template；每个 template 1 个 `TCosmeticRotorPortingDesc`；260 个用 `#58999`（全库 1,832 模板，T-34 同用）、2 个用 `#18562`（全库 390 模板）；262/262 的 Actions 含 `FX_Helice_1/2`。
- **Rotor**：5 个 operator（62/176+1孤/8/15/1）→ 5 个 pack → 10 个 rotor；Bones `Helice_LS_1/2`+`Bloc_Moteur_1/2`，5/2 叶，轴 `(0,0,1)`，3 种 Speed 组合；第 263 个模板是 `#114917/#114918` 孤儿 Mi-24_Hind。
- **EXE**：RTTI 描述符+运行时类；token `HeliApparenceControllerName` / `HeliApparenceModuleName`；`THeliApparenceModule` 的基类 `TModuleInstance`；`THeliApparenceModuleDescriptor` 基类 `TModuleDescriptor`。
- **社区**：rd_mod `DATA_MODEL.md:106`、`fpv.md:75/141/409`、`build_data.py:235/346`、`verify_data.py:121`（删除后恢复 #30805 供原生旋翼控制器；游戏内旋转仍待验收）。
- **查过但没有**：Mod-SDK `visuals.md/units.md/weapons.md` grep `HeliApparence`/`Rotor` 无字段说明；web_search 多关键词无游戏相关权威结果；WARNO Steam guide 摘要只提 Aerial depictions，未提 HeliApparence。`archive/shelved/reverse_engineering/re_rtti.txt:8568-8569`、`9799-9800` 是 RTTI 来源。
- 完整来源清单、证据全文与 7 条实验规格见配套 JSON 的 `evidence`、`sources`、`tests`、`open_questions`。

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- web_search（2026-12-21）："HeliApparence" Wargame Red Dragon / "HeliApparenceController" / "THeliApparenceModuleDescriptor" / "TCosmeticRotorPortingDesc" / WARNO "HeliApparence" OR "HelicopterApparence" — 无游戏相关权威结果；WARNO Steam modding guide https://steamcommunity.com/sharedfiles/filedetails/?id=3354349933 的摘要只提 Aerial depictions，未提 HeliApparence（整页 fetch 超时）
