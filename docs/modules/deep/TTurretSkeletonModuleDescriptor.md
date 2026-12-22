# TTurretSkeletonModuleDescriptor · 炮塔骨架模块表（深度档案）

| 项 | 值 |
|---|---|
| 类名 | `TTurretSkeletonModuleDescriptor`（炮塔骨架模块表 / 炮塔骨骼模块描述符） |
| 规模 | **130** 个实例（id 20899–30785）；**2** 个声明属性，全部被使用；无 `ClassNameForDebug` |
| 状态 | `needs_test`（档案完成；6 条实验规格 `not_run`，子 Agent 不启动游戏） |
| 置信度 | **推测**（数据/引用/网格同一性=确定；运行时语义未实机） |
| 档案 JSON | `data/modules/deep/TTurretSkeletonModuleDescriptor.json` |
| Timeline | tree=`tree-e9f89db125b1e7f9` · tasks=`deep-375` · author=`deep-turretskeleton` · 2026-12-21 |

## 0. 一句话

**给 130 个“非空中/非直升机 `MissileCarriage` 宿主”直挂的渲染向模块**：`ControllerName` 固定为 `TurretSkeletonController`，`MeshDescriptor` 指向与本单位 high-LOD、wreckedhigh 及 `TMissileCarriageConnoisseur` **完全同一对象**的 `TResourceMultiMaterialMesh`；没有角度、武器、弹药、可见弹数字段。它最可能是给导弹发射车/导弹舰的可动炮塔与发射架提供“炮塔骨架”的宿主网格，但**到底驱动什么未实机**。

## 1. 它是什么、在哪里、不是什么

- **入口**：`TUniteAuSolDescriptor.Modules["TurretSkeleton"]`，**直挂**本类对象（不经 `TModuleSelector`）。全库 130 条入边，130 个单位各 1 条；`Modules` 列表的下标分布 19:9、20:10、21:99、22:12（列表顺序不固定）。无其它类引用、无 selector 引用。
- **全库只有 130 个对象带 `ControllerName='TurretSkeletonController'`**，全部是本类；全 NDF 该字符串唯一（string id 10450）。
- **它是什么的伴生**：130 个单位 **100% 有 `MissileCarriage`**；反过来，489 个 `MissileCarriage` 宿主中**全部 130 个非空中/非直升机宿主 100% 有本类**（其余 359 个空中/直升机宿主都没有，见 §3.3）。因此数据上它和“地面/舰载导弹挂载”绑定，而不是普通的“有炮塔”单位。
- **不是**：不是炮塔玩法描述符（没有 `AngleRotationMax/MinPitch/VitesseRotation/Tag/NbFX/MountedWeaponDescriptorList/UnitIdleManager`，不在 `WeaponManager.TurretDescriptorList`）；不是 `MissileCarriage`（没有 `Connoisseur/PylonSet/WeaponInfos`）；不是独立的“骨架文件”（`MeshDescriptor` 不是一张单独的 skeleton mesh，见 §3.2）；不存可见导弹数量（在 `TMissileCarriage*`）。
- **T-34 没有**：`Unit_T34_85M #19914` 的 25 项 `Modules` 里既无 `TurretSkeleton` 也无 `MissileCarriage`；其炮塔走 `WeaponManager #41579 → TurretDescriptorList [#53659,#53660] → TTurretTwoAxisDescriptor`。**普通坦克有双轴炮塔 ≠ 需要本类。**

### 1.1 2K12 Kub 的完整定位图

```text
Unit_2K12_Kub #18634 (TUniteAuSolDescriptor)
 └─ Modules[...] MapList
      ├─ {"ApparenceModel" : #20890 TApparenceModelModuleDescriptor}
      │      → Depiction #34439 TTimelyReceiverFactoryCarrier
      │        → DepictionTemplate #47363 TDepictionTemplate
      │          → DepictionAlternatives[6] → TDepictionDescriptor
      │               #59034 SelectorId="high"        ─┐
      │               #59035 "mid"                       │ MeshDescriptor → #81213…（略）
      │               #59036 "low"                       │
      │               #59037 "wreckedhigh"            ─┐ │
      │               #59038 "wreckedmid" / #59039 "wreckedlow"
      │          → Operators[] 含 #59040 TCosmeticTurretOperatorDesc
      │               OperatorId "tourelle1"; ZAxisNode "Tourelle_01"; YAxisNode "Axe_Canon_01"
      │               MinYAngle −0.174533, MaxYAngle 0.785398
      │          → SubDepictionGenerators[0] = #59044 TMissileCarriageSubDepictionGenerator
      ├─ {"MissileCarriage" : #20898 TModuleSelector}
      │      → Default #34447 TMissileCarriageModuleDescriptor
      │        → Connoisseur #47367 TMissileCarriageConnoisseur
      │             ├ MeshDescriptor → #34448            ★ 同一张高模
      │             ├ WeaponInfos → #59050 {WeaponIndex 1, MissileType 1, Count 3}
      │             └ PylonSet → #59051
      ├─ {"WeaponManager" : #20891 TModuleSelector} → Default #34440
      │      → TurretDescriptorList [#47364 TTurretTwoAxisDescriptor]
      │             Tag "tourelle1", TagIndex 1, NbFX 3（→ 外观算子 #59040）
      └─ {"TurretSkeleton" : #20899 TTurretSkeletonModuleDescriptor}   ★ 本类（直挂）
             ├─ ControllerName "TurretSkeletonController"
             └─ MeshDescriptor → #34448 TResourceMultiMaterialMesh
                    FileName       GameData:/Assets/3D/Units/POL/2K12_Kub/2K12_Kub.Ase2NdfBin
                    UsefulnessMask 131074 (0x20002)

#34448 全库恰好 4 条入边：
  TDepictionDescriptor #59034 (high)          ┐
  TDepictionDescriptor #59037 (wreckedhigh)   ├ 同一个 TResourceMultiMaterialMesh 对象
  TMissileCarriageConnoisseur #47367          │
  TTurretSkeletonModuleDescriptor #20899      ┘
```

> 注：本类**不是** WeaponManager 的炮塔；2K12 的炮塔数值（Tag/TagIndex/NbFX/转速/俯仰）在 `#47364 TTurretTwoAxisDescriptor`，外观骨骼在 `#59040 TCosmeticTurretOperatorDesc`，可见导弹在 `#59044 TMissileCarriageSubDepictionGenerator`，**TS 与这些对象之间没有任何引用边**，其关联只体现为“同一单位 + `MeshDescriptor` 同一对象”。

## 2. 字段全表（2 个声明属性，全部 130/130 填充）

> 逐实例重算自 `data/ndf/everything.ndfbin`（`core/ndf.py` 只读）；`schema_reference.json` 的条目与此一致：`objects=130`，`ControllerName` 与 `MeshDescriptor` 均 `used=130/total=130`。

| # | 属性 | 类型 | 填充 | 含义 | 典型值 / 范围 / 改法 |
|---:|---|---|---:|---|---|
| 1 | **`ControllerName`** | `TableString` | 130/130 | 模块控制器名。引擎据此把该描述符接到 `TurretSkeletonController`（EXE RTTI：`TTurretSkeletonModuleDescriptor@IA` 描述符 + `TTurretSkeletonModule@IA` 运行时模块两个类；EXE 另有模块名登记串 `TurretSkeletonModuleName`）。**不是可选项** | **130/130 = `"TurretSkeletonController"`**（全 NDF 唯一字符串，string id 10450）。0 个 `TModuleSelector` 用这个 ControllerName。**原样保留**：没有改成别的 controller 的先例，改后是忽略还是报错未知 |
| 2 | **`MeshDescriptor`** | `ObjectReference → TResourceMultiMaterialMesh` | 130/130 | “炮塔骨架”的网格资源引用。**实测不是单独骨架文件**：与本单位 high-LOD / wreckedhigh 的 `TDepictionDescriptor.MeshDescriptor`、本单位 `TMissileCarriageConnoisseur.MeshDescriptor` 是**同一个对象**（不是同 FileName 的副本） | **130 个目标对象互不相同**（id 34448–43686）；**118 条不同 FileName**（9 组同文件多单位，各持独立对象）。mask：262146:63、131073:28、262145:21、131074:13、2097153:4、2097154:1。例：`#20899 → #34448`（`…/POL/2K12_Kub/2K12_Kub.Ase2NdfBin`, mask 131074）。**正常别改**；要换模型就 high/wreckedhigh/conn/TS 四处一起指向新对象；改 FileName/mask 要克隆 mesh，别就地改 |

## 3. 关系全集（本次全部重算）

### 3.1 入边 / 共享

| 来源 | 条数 | 说明 |
|---|---:|---|
| `TUniteAuSolDescriptor.Modules` 的 `{"TurretSkeleton": <本类>}` | **130** | 130 个不同单位、每单位 1 个；**全部直挂对象**（值直接是本类，不是 `TModuleSelector`）；无别的类引用 |
| 任何 `TModuleSelector.Default` | **0** | 全库 0 个 `ControllerName='TurretSkeletonController'` 的 selector |
| 其它 ObjectReference | **0** | 递归扫描 List/MapList/Map；本类无其它入边 |

- **本类实例不共享**：130 个描述符各只被 1 个单位引用。
- 单位 id 18634–20293；描述符 id 20899–30785；全部 `top=False`；**无 `ClassNameForDebug`**（找它只能靠 `Modules["TurretSkeleton"]` 或 ControllerName）。

### 3.2 出边：`MeshDescriptor` → `TResourceMultiMaterialMesh`（关键校正）

- 130/130 → `TResourceMultiMaterialMesh`；**130 个不同对象**（id 34448–43686），**不是 118 个**。
- **118** 是**不同 FileName** 的条数：9 组同文件多单位，各自持有自己的 mesh 对象：
  - `M727_I_Hawk` 路径 4 家：Unit_M727_Hawk_P3_US、Unit_M727_Hawk_PIP_ROK、Unit_M727_I_Hawk、Unit_M727_I_Hawk_ROK；
  - `M727_Hawk` 路径 3 家：Unit_EOTS_Hawk、Unit_M727_Hawk、Unit_M727_I_Hawk_DK；
  - 另 7 组各 2 家：2K12_Kub（Unit_2K12_Kub / Unit_NK_Kub）、9K35_Strela10（Unit_9K35_Strela10 / Unit_MTLB_Strela10_NK）、Hawk_III_ITA、cz_2K12_Kub、M113A1_Dragon、M3A3_Bradley、M48_Chaparral。
  - 例：Unit_2K12_Kub 的 `#34448` 与 Unit_NK_Kub 的 `#39680` FileName 相同但**对象不同**；Unit_9K35_Strela10 `#34608` 与 Unit_MTLB_Strela10_NK `#39440` 亦然。
- **同一性**：对 130 个单位逐一走 `ApparenceModel → Depiction → TTimelyReceiverFactoryCarrier → DepictionTemplate → DepictionAlternatives`：
  - 130/130 的 TS MeshDescriptor == 本单位 `SelectorId="high"` 的 `TDepictionDescriptor.MeshDescriptor`；
  - 130/130 也 == 本单位 `SelectorId="wreckedhigh"` 的 `TDepictionDescriptor.MeshDescriptor`；
  - 130/130 也 == 本单位 `TMissileCarriageConnoisseur.MeshDescriptor`（经 `Modules["MissileCarriage"] → Default → Connoisseur`）。
- 逐对象入边统计：**130 张网格每张恰 4 条** = `TDepictionDescriptor`×2（high、wreckedhigh）+ `TMissileCarriageConnoisseur`×1 + 本类×1。与 `TResourceMultiMaterialMesh` 深档的 `refcount 4→130` 完全一致。
- 因此 `MeshDescriptor` **不是**“另一张骨架网格”，而是对已存在高模对象的一次再引用；也解释了为什么 mid/low 网格没有出现在本类（它只指 high）。

### 3.3 伴生集合：= 非空中/非直升机 `MissileCarriage` 宿主（0 反例）

| 组 | 单位数 | 有 TurretSkeleton? |
|---|---:|---|
| 全部 `MissileCarriage` 宿主 | **489** | 130 有 / 359 无 |
| ├ Factory 13 支援 | 69 | **69 全有** |
| ├ Factory 8 车辆 | 30 | **30 全有** |
| ├ Factory 9 坦克 | 1（Unit_CAN_Centurion_Mk5AT） | **1 全有** |
| ├ Factory 12 海军 | 45 | 22 舰艇有 / 23 **舰载机**无 |
| ├ Factory 10 侦察 | 19 | 8 地面载具有 / 11 **直升机**无 |
| ├ Factory 7 空军 | 261 | **0** |
| └ Factory 11 直升机 | 64 | **0** |

- `TurretSkeleton` 单位 **130/130 有 `MissileCarriage`**；反向：489 个 MC 宿主中 == 130 的正好是“全部**非空中/非直升机**宿主”。
- 无 TS 的 23 架“海军”名册全是舰载机（Unit_F14_Tomcat、Unit_A6F_Intruder、Unit_Su27K_Flanker、Unit_F104_Starfighter…），无 TS 的 11 个“侦察”全是直升机（Unit_AH64D_Longbow、Unit_Ka_52_URSS、Unit_MI_24k_URSS…）。
- **没有任何无 MC 的单位有 TS**。130 个 TS 单位全部是 `TUniteAuSolDescriptor`。
- 130 个 TS 单位中：全部有 `WeaponManager`；共 **250** 个炮塔描述符 = `TTurretTwoAxisDescriptor` **244**（129 单位，每单位 1–14 座）+ `TTurretUnitDescriptor` **6**（5 单位：BOV_Raketas、BVP_M80A、BVP_M80A1_Vidra、BVP_M96_Vidra、IBV_M80AI）。
- **唯一无双轴炮塔的 TS 单位**：`Unit_BOV_Raketas #18777` → TS `#21871` → mesh `#35370`；它的 2 个炮塔都是 `TTurretUnitDescriptor`（#48070/#48071），外观模板 #48069 **没有任何 turret/hinge operator**。说明 TS 不是 `TTurretTwoAxis` 的专属附属。
- **generator 无关**：46/130 有 `SubDepictionGenerator`（支援 42、车辆 3、坦克 1），**84/130 没有**（支援 27、车辆 27、海军 22、侦察 8）。所以不能简单说“TS 只给导弹子外观用”。

### 3.4 分布（130 单位）

- Factory：13 支援 **69**、8 车辆 **30**、12 海军 **22**、10 侦察 **8**、9 坦克 **1**。
- 国家（23 国）：US 18、YUG 16、URSS 9、CHI 9、JAP 8、UK 6、FR 5、SA 5、NK 5、SWE 5、POL 4、ISR 4、DAN 4、ANZ 4、RFA 4、ROK 4、TCH 3、CAN 3、ITA 3、HOL 3、NOR 3、RDA 3、FIN 2。
- Category（遗留字段，社区手册说可忽略；标签仅是数据推断）：5:70、2:45、1:13、3:1、6:1。
- 装备印象：防空导弹（2K12 Kub、9K35 Strela-10、9K37 Buk、I-Hawk/M727、Crotale、Roland、Patriot、Chaparral、Tor、HQ-7…）、反坦克导弹载具（BMP1P、Bradley、M113 Dragon、BOV Raketas、Ferret Entac…）、导弹艇/驱护舰（Najin、Sovremenny、Udaloy II、Type 88 SSM、Tarantul III…），以及唯一“坦克”名册的 Centurion Mk5 AT；不是所有带炮塔的坦克。

### 3.5 EXE / RTTI 旁证

- `archive/shelved/reverse_engineering/re_rtti.txt` **L9167–9168**：` .?AVTTurretSkeletonModuleDescriptor@IA@Eugen@@`（VA 0x1F00F98）与 ` .?AVTTurretSkeletonModule@IA@Eugen@@`（VA 0x1F00FD0）——描述符 + 运行时模块成对存在。
- `data/orig/WarGame3.exe.orig` 只读扫描：字符串 `TTurretSkeletonModuleDescriptor` @0x19CD7F0（0xDA2B27 push）、`TTurretSkeletonModule` @0x19CD814（0xD9C872 / 0xD9DE7F / 0xDA3719 写入）；模块名登记串 `TurretSkeletonModuleName` @0x19AD720 在 **0xB1D837** 的连续登记序列（id 0x1A4、**0x1A8**、0x1AC…）中被 push。
- **查不到的**：EXE 没有字面量 `TurretSkeletonController`（只有 ModuleName 与 RTTI 类名）；没有定位到 `TTurretSkeletonModule` 的 vtable/消费 `MeshDescriptor` 的方法，未做完整反汇编。所以“引擎拿 MeshDescriptor 做什么”仍属未验证。

## 4. 样本

| 单位 | unit id | TS id | mesh id | FileName 尾 | mask | 备注 |
|---|---:|---:|---:|---|---:|---|
| **Unit_2K12_Kub** | 18634 | **20899** | **34448** | `POL/2K12_Kub/2K12_Kub.Ase2NdfBin` | 131074 | 1×双轴炮塔 #47364；6 LOD；有 generator #59044 |
| Unit_9K35_Strela10 | 18656 | 21069 | 34608 | `URSS/9K35_Strela10/…` | 262146 | 1×双轴；无 generator |
| Unit_9K37_Buk | 18657 | 21077 | 34616 | `URSS/9K37_Buk/…` | 131074 | 1×双轴；有 generator |
| Unit_BOV_Raketas | 18777 | 21871 | 35370 | `YUG/BOV_Raketas/…` | 262145 | **唯一无双轴**：2×TTurretUnit；无 turret operator；无 generator |
| Unit_BpzV_Svatava | 18851 | 22296 | 35789 | `CZ/BpzV_Svatava/…` | 262146 | 2×双轴；9K35 旁的侦察车 |
| Unit_CAN_Centurion_Mk5AT | 18868 | 22418 | 35899 | `CAN/Centurion_Mk5_AT/…` | 262145 | **Factory 9 唯一**；2×双轴 |
| Unit_Type_88_SSM | 20074 | 29484 | 42446 | `JAP/Type_88/Type_88.Ase2NdfBin` | 262146 | 舰；1×双轴 |
| Unit_Najin | 20273 | 30617 | 43518 | `NK/Bateaux/Najin/Najin.Ase2NdfBin` | 262146 | 舰；14×双轴；无 generator |

> 2K12 Kub 的 130 张中的 4 条入边、旁链 ID 见 §1.1 与 JSON `relations.example_chain_2k12_kub`。

## 5. 怎么用 / 怎么改

1. **只看不改（最常见）**：`/unit` → 单位 → `Modules["TurretSkeleton"]` → 本类对象页 → 唯一子对象 `MeshDescriptor → TResourceMultiMaterialMesh`。要理解导弹发射车的炮塔数字，进的是 `WeaponManager → TurretDescriptorList → TTurretTwoAxisDescriptor`；要理解骨骼转动，看外观 `TDepictionTemplate.Operators` 的 `TCosmeticTurretOperatorDesc`。
2. **克隆已有 TS 单位**：原样保留本模块即可。`core/deep_clone.py` 的 `CLONE_CLASSES` **包含本类**（L30）——深克隆单位会复制 TS 描述符；但**不含 `TResourceMultiMaterialMesh`**，所以克隆后的 `MeshDescriptor` 仍指原单位的 mesh。要独立换模型，必须自己克隆 `TResourceMultiMaterialMesh` 并同步重接下面四处。
3. **换模型（必须四处一致，130/130 原版如此）**：`high` 的 `TDepictionDescriptor.MeshDescriptor`、`wreckedhigh` 的 `TDepictionDescriptor.MeshDescriptor`、`TMissileCarriageConnoisseur.MeshDescriptor`、`TTurretSkeletonModuleDescriptor.MeshDescriptor`。同一张 `TResourceMultiMaterialMesh` 克隆一次并让四处指向它；`UsefulnessMask` 按供体抄（本类 130 张共 6 种，不是统一值）。
4. **改 FileName / UsefulnessMask**：别就地改 `#34448` 这类对象（被本单位 high、wreckedhigh、conn、TS 4 路共享；改一处同时改外观与导弹挂载）。先克隆 `TResourceMultiMaterialMesh` 再重接；`FileName` 是 `TableStringFile` 字符串，不是 `@id`；路径大小写/包内存在性等见 TResourceMultiMaterialMesh 深档。
5. **新增/删除直挂项**：原版是 `Modules` MapList 的 `{"TurretSkeleton": <descriptor>}` 直接引用。追加/删除时直接改这个 MapList 项；**不要**用 selector（0 个原版 selector 用 `TurretSkeletonController`）。新增 TS 是否需要和 `MissileCarriage` 同时存在，没有原版反例（只加 TS 不给 MC 的单位不存在），要实验。
6. **模板选择**：`Unit_2K12_Kub` 的 `#20899 → #34448`（几何/旁链最全）；同模型复用可看 `Unit_NK_Kub`（FileName 同但 mesh 对象 #39680 不同）；简单无 generator 的看 `Unit_9K35_Strela10`；海军舰艇看 `Unit_Najin` / `Unit_Type_88_SSM`；唯一非双轴例外看 `Unit_BOV_Raketas`。**唯一 Factory 9 的 TS 单位是 Unit_CAN_Centurion_Mk5AT**。
7. **不要做**：不要写进 `TurretDescriptorList`；不要加到飞机/直升机；不要因“有炮塔”给普通坦克加；不要把 TS 当可见导弹数/弹药池改（那些在 `TMissileCarriageConnoisseur` / `TMissileCarriageSubDepictionGenerator` / `TMountedWeaponDescriptor` / `Salves`）。

## 6. 坑（编辑前逐条核对）

1. **不是炮塔玩法表**：角度、转速、Tag、NbFX、挂载、待机管理器都不在；在 `TTurretTwoAxisDescriptor`/`TTurretUnitDescriptor`。`TWeaponManagerModuleDescriptor` 深档也明确警告不要把 `TTurretSkeletonModuleDescriptor` 写进 `TurretDescriptorList`。
2. **不是独立骨架文件**：130/130 `MeshDescriptor` 与本单位 high-LOD、wreckedhigh、conn 的 `MeshDescriptor` **同一对象**。130 张网格 refcount=4。就地改会连带外观/导弹挂载。
3. **118 vs 130**：旧 `06-misc.md` 的“118 个不同 mesh”不对——**118 条不同 FileName**、**130 个不同 `TResourceMultiMaterialMesh` 对象**。同文件多单位各有自己的对象（9 组，见 §3.2）。别按 FileName 反查，会改错副本。
4. **直挂形态**：130/130 是 `Modules` MapList 直挂值；全库 0 个 `TurretSkeletonController` 的 `TModuleSelector`。加 selector 会多一层、与全库形态不符。
5. **别“有炮塔就加”**：2204 个 `TUniteAuSolDescriptor` 中只有 130 个有；T-34 有双轴×2 + 完整 turret operator 却没有 TS，也没有 MC。它与“非空中 MC 宿主”同集。
6. **飞机/直升机别加**：359 个 MC 宿主（空军 261、直升机 64、舰载机 23、侦察直升机 11）没有 TS；489 个 MC 宿主中只有这 130 个有。
7. **无 `ClassNameForDebug` / 无数值参数**：靠 `Modules["TurretSkeleton"]` 或 `ControllerName` 找；实例 id 20899–30785，全部 `top=False`。
8. **mask 不是统一值**：本类网格 262146/131073/262145/131074/2097153/2097154 六种；它是网格对象级属性（同 high-LOD），不是 LOD 开关；不要统一改成 262146。
9. **与 generator 无关**：46/130 有 `SubDepictionGenerator`、84/130 没有（海军 22、侦察 8、支援 27、车辆 27 都没有）；可见弹数/导弹组在 `TMissileCarriageConnoisseur` / `TMissileCarriageSubDepictionMissileInfo`。
10. **与 `TTurretTwoAxis` 非绑定**：129/130 有双轴炮塔（共 244 个），但 `Unit_BOV_Raketas` 无双轴、无 turret operator，仍有 TS。
11. **`ControllerName` 固定**：`"TurretSkeletonController"` 全 NDF 只出现 1 次（string 10450）；EXE 无该字面量，只有 `TurretSkeletonModuleName` 与 RTTI 类名。不要用它来切换模块类型。
12. **深克隆覆盖**：`core/deep_clone.py` 的 `CLONE_CLASSES` 含本类（L30）但不含 `TResourceMultiMaterialMesh`；深克隆后 TS 的 mesh 仍与原单位共享；只改 TS 的 mesh 不改 high/conn 会破坏“四处同一对象”。
13. **删/改错的后果未测**：可能只少导弹子外观或骨架动画，也可能炮塔不转/蒙皮错位/加载失败；不要把“推测”当结论，也不要在共享对象上就地试。

## 7. 实验规格（全部 `not_run`；子 Agent 不启动游戏）

| id | 改法（隔离副本） | 观察 / 判定 |
|---|---|---|
| **TS-T1**（旧 E22） | 复制 `Unit_2K12_Kub`，仅删 `Modules["TurretSkeleton"]`（保留 WeaponManager/MissileCarriage/Appearance） | 炮塔/发射架是否不再随目标水平转/俯仰；导弹模型是否静止或消失；军械库 + 实战各看一次。无变化=对地面是冗余/只影响别处 |
| **TS-T2**（旧 E23） | 克隆 TS `#20899`，`MeshDescriptor` 从 `#34448` 改 `#34608`（Strela-10）；high/wreckedhigh/conn 仍 `#34448` | 若 TS 以 MeshDescriptor 为骨架来源：错位/蒙皮坏/模型消失/报错；若按 FileName 查找或不用，则可能正常 |
| **TS-T3** | 复制 `Unit_T34_85M`；克隆 `#20899` 并把 `MeshDescriptor` 改 T-34 high `#87908`，在 Modules 追加 `{"TurretSkeleton"→g_ts}` | 有无第二套骨架/模型重复/炮塔异常；若无变化=需要 MissileCarriage 旁链配合。另可试加在 `Unit_A10_Thunderbolt_II`（有 MC、无 TS 的空中宿主） |
| **TS-T4** | 复制 `Unit_Najin`（14×双轴、无 generator、有 TS `#30617→#43518`），仅删 TS | 与 2K12 的 TS-T1 对照：无 generator 的 84 个 TS 单位上删掉是否有可见变化（区分“只为子外观”假设） |
| **TS-T5** | 在隔离副本里把 2K12 的 high、wreckedhigh、conn、TS 四处 MeshDescriptor 全部改到 `#34608`（只改引用，不克隆 mesh） | “四处一致”是否能让整套模型/动画工作；对照 TS-T2 的只改 TS。验证对象身份一致是否引擎硬约束 |
| **TS-T6** | 克隆 `#20899`，只把 `ControllerName` 改成 `"TurretSkeletonControllerX"` 或 `"MissileCarriageController"` 后替换 Modules 项 | 被忽略（未知模块）/报错/仍按类 RTTI 生效？区分 controller 字符串与对象类型哪个是匹配键 |

## 8. 待解 / 不确定

1. **真实运行时职责**：是给导弹子外观/炮塔算子提供“第二套骨架实例”，还是只作标记/兼容旧模型？数据无法证明；TS-T1/T2/T3/T4 才能回答。
2. **为什么只给非空中/非直升机 MC 宿主**：引擎要求（地面/舰载导弹挂载必须走 TurretSkeleton）还是批量作者惯例？
3. **84/130 没有 `SubDepictionGenerator` 却仍有 TS**（支援 27、车辆 27、海军 22、侦察 8）：若 TS 主要服务导弹子外观，这 84 个为何要它？它是否主要是 `TTurretTwoAxis` 的视觉骨架入口？
4. **MeshDescriptor 是对象身份校验还是 FileName 查找**？与 high/conn 同一对象是引擎硬要求还是惯例？TS-T2/T5 可分辨。
5. **BOV_Raketas 例外**：2×`TTurretUnitDescriptor`、无 turret operator、无 generator，却有 TS——是 TS 不依赖双轴的证据，还是作者遗留？
6. **只影响视觉还是也影响 WeaponManager 瞄准/射界**？本类不引用任何炮塔/武器（倾向纯渲染），未实机。
7. **LOD**：TS 只指 high 网格；删 TS 后 mid/low（2K12 的 #81213/#81214）是否受影响未测。
8. **EXE 消费者未定位**：`TTurretSkeletonModule` 的 vtable/方法未找；`TurretSkeletonController` 字面量不在 EXE（只有 ModuleName 与 RTTI）；数据 controller 名如何映射到运行时类未解。
9. **UsefulnessMask 六种值对 TS 是否有作用**（随 high mesh 继承）未解；是否是加载/预载分组也未知。
10. **`MeshDescriptor` 若为空/指向 mid-low/别的 mesh** 时的具体失败模式未测。

## 9. 查过什么 / 来源

- **仓库必读**：`docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` 的 `TTurretSkeletonModuleDescriptor` 条目；`docs/modules/00-overview.md`、`06-misc.md` L237–253（旧浅档；本档复核并纠正“118 个不同 mesh”）、`03-visual.md` L137、`COVERAGE.md` L120、`NEEDS_USER.md` §17（旧 E22/E23）。
- **手册/语法**：`docs/UNIT_AUTHORING_GUIDE.md` §3.3 L256（130 TurretSkeleton 模块）；`docs/NDF_DATA_GRAMMAR.md` L250–258；`docs/UNIT_SCHEMA.md` L326；`docs/NDF_WEAPONS.md` L138（旧 Category/Factory 口径混用，只作参考）。
- **深度档案互证**：`TResourceMultiMaterialMesh.md/.json`（refcount 4→130、16,525 入边、UsefulnessMask 非 LOD、FileName 共享与大小写坑）、`TDepictionDescriptor.md`、`TDepictionTemplate.md`、`TMissileCarriageModuleDescriptor.md` §3–4/§7（489 宿主、conn.MeshDescriptor=宿主 high、generator 统计、WeaponIndex↔TagIndex）、`TTurretTwoAxisDescriptor.md/.json`、`TTurretUnitDescriptor.md` L270（421 个使用单位中仅 5 个有 TurretSkeleton）。
- **社区资料**：`WGRD-Mod-Toolkit-src/.../parameters/units.md`、`visuals.md`、`mounts-loadouts.md` 全查 `TurretSkeleton`/`TurretSkeletonController` = **0 命中**（只有通用 unit/模型/炮塔说明）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L108（“TurretSkeleton | TTurretSkeletonModuleDescriptor | 130 | 可动炮塔骨架（导弹发射车）”）；`rd_mod-src/development/logs/2026-12-05/README_v0.1.1.md` L31（modules 记录 ApparenceModel、TurretSkeleton 引用）；`model.md`/`tank_model_creation.md` 只谈模型骨架导入，无本类专门说明。
- **逆向**：`archive/shelved/reverse_engineering/re_rtti.txt` L9167–9168；`data/orig/WarGame3.exe.orig` 只读 PE 字符串/立即数扫描（`TurretSkeletonModuleName` @0x19AD720、类名 @0x19CD7F0/0x19CD814；RTTI 类地址 0x1F00F98/0x1F00FD0）；`archive/shelved/bigmek_data/schema/field_docs.json`（旧词表）与 `component_registry.json`（`type=turret`, `label=TurretSkeletonController`, outgoing 1 → mesh）。
- **工具**：`core/ndf.py` 只读解析 `data/ndf/everything.ndfbin`（130 实例、2 字段、递归引用扫描、逐对象 mesh 同一性、集合对比）；`core/deep_clone.py` L19–32（CLONE_CLASSES 含本类，不含 TResourceMultiMaterialMesh）；`core/export_units.py` CATEGORY 推断标签（仅 Category 旁证）。
- **Web search**：`TTurretSkeletonModuleDescriptor`、`TurretSkeletonController`、`TurretSkeletonModuleName`、`TTurretSkeletonModule`、`Wargame TurretSkeleton`、`"TurretSkeleton" WARNO`、`红龙 炮塔骨架 NDF` 等——**没有找到直接讲解本类的社区文档**（结果多为同名/无关）；只找到 Steam 的 MissileCarriage 改弹教程（https://steamcommunity.com/app/251060/discussions/0/558752450924292432/ ，整页抓取超时，仅摘要）。`rd_mod` 日志里也只有“记录了 TurretSkeleton 引用、可定位参照单位”的一句话。

## 附录：130 个单位名册（按 Factory）

- **Factory 13 支援（69）**：Unit_2K12_Kub, Unit_9K35_Strela10, Unit_9K37_Buk, Unit_9K37_Buk_M1, Unit_Crotale_FR, Unit_Crotale_SA, Unit_Crotale_SAHV_SA, Unit_Drakon, Unit_EOTS_Hawk, Unit_FlaRakRad_ROLAND_2, Unit_Flakpanzer_Gepard_A2, Unit_HQ_61, Unit_HQ_7_CHI, Unit_ITO_79, Unit_ITO_96, Unit_I_Hawk_III_ITA, Unit_I_Hawk_ITA, Unit_I_Hawk_JAP, Unit_JAP_CloseArrow, Unit_KubM4_CZ, Unit_M1097_Avenger, Unit_M48A3_Chaparral, Unit_M48_Chaparral, Unit_M48_Chaparral_MIM72F, Unit_M727_Hawk, Unit_M727_Hawk_P3_US, Unit_M727_Hawk_PIP1_NL, Unit_M727_Hawk_PIP2_NL, Unit_M727_Hawk_PIP_ROK, Unit_M727_I_Hawk, Unit_M727_I_Hawk_DK, Unit_M727_I_Hawk_ROK, Unit_M727_Ihawk_NL, Unit_MAZ543_Newa, Unit_MTLB_Strela10_NK, Unit_MTLB_Strela10_POL, Unit_Machbeth, Unit_NASAMS, Unit_NK_Kub, Unit_NK_S125_Neva, Unit_NM_195, Unit_NOAH, Unit_PGZ95_CHI, Unit_Patriot, Unit_RBS67_Hawk, Unit_RL_4M_Pracka, Unit_RS_PVO_KUB_M, Unit_RS_PVO_M90_Sava, Unit_RS_PVO_Neva_M1, Unit_RS_PVO_Neva_M1T, Unit_RS_PVO_Strela_10, Unit_Rapier_FSA, Unit_Rapier_FSA_ANZ, Unit_Rooikat_ZA_HVM_SA, Unit_Rover_RBS70, Unit_Rover_RBS90, Unit_SPADA_ITA, Unit_Shenav, Unit_Shenav_II, Unit_Stormer_HMV_UK, Unit_Tan_SAM_JAP, Unit_Tor_RDA, Unit_Tor_URSS, Unit_Tracked_Rapier, Unit_Tracked_Rapier_ANZ, Unit_WZT1_Newa, Unit_Wolverine_CAN, Unit_cz_2K12_Kub, Unit_rda_2K12_Kub
- **Factory 8 车辆（30）**：Unit_BMP1P, Unit_BOV_1_POLO, Unit_BOV_Raketas, Unit_BRDM1_HJ73, Unit_BRDM_2_Malyutka_P, Unit_BVP_M80A, Unit_BVP_M80A1_Vidra, Unit_BVP_M96_Vidra, Unit_CAN_LAV_TUA, Unit_FV510_Warrior_MILAN, Unit_Ferret_Entac_ANZ, Unit_Ferret_Entac_SA, Unit_Jaguar_1, Unit_Jaguar_2, Unit_Kyu_MAT_JAP, Unit_LAV_AT_US, Unit_LT_M80A_POLO, Unit_M113A1_Dragon, Unit_M113A3_Super_Dragon_US, Unit_M113_MILAN_ANZ, Unit_M2A1_Bradley_IFV, Unit_M2A3_Bradley_US, Unit_M2_Bradley, Unit_P4_Milan_2_FR, Unit_Pvptjgb_1111, Unit_SPZ_BMP_2, Unit_Type_89_JAP, Unit_ZLF_92, Unit_Zastava_Drug, Unit_Zastava_Fagot
- **Factory 12 海军（22）**：Unit_Berliet_Exocet, Unit_Combat_Boat, Unit_Hatsuyuki, Unit_Komar, Unit_Kongo, Unit_Lafayette, Unit_MOBA, Unit_Najin, Unit_Nanuchka_III, Unit_Oliver_Hazard_Perry, Unit_Osa, Unit_Paek_Ku_52, Unit_Pegasus, Unit_Pohang, Unit_Sovremenny, Unit_Tarantul_III, Unit_Type_037_II, Unit_Type_051_Luda, Unit_Type_053HT_Jianghu_III, Unit_Type_21_Frigate, Unit_Type_88_SSM, Unit_Udaloy_II
- **Factory 10 侦察（8）**：Unit_BpzV_Svatava, Unit_Eland_90_ENTAC_SA, Unit_FV712_Ferret_UK, Unit_IBV_M80AI, Unit_M3A1_Bradley_CFV, Unit_M3A3_Bradley_US, Unit_M3_Bradley, Unit_VBL_Mistral_FR
- **Factory 9 坦克（1）**：Unit_CAN_Centurion_Mk5AT

> 本次只读解析 + 只写本档案的两个文件（`data/modules/deep/TTurretSkeletonModuleDescriptor.json` / `docs/modules/deep/TTurretSkeletonModuleDescriptor.md`）；未改 NDF/其它文件、未启动游戏。
