# TTransporterCompanyModuleDescriptor · 运输方连队模块描述符（深度档案）

> 数据基准：`data/ndf/everything.ndfbin`（Build 131544；1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象；2,204 个 `TUniteAuSolDescriptor`、2,227 个 `TUniteDescriptor` 公司）。本档全部计数/取值/引用均为 2026-12-22 只读全库重算。
> 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 引用 / 取值）· **推测**（LoadRadius 的运行时语义与米换算）
> 标本：`Unit_AMX13_VTT #18664` / `Company_AMX13_VTT #47520`（5720），`Unit_LCM_8 #20269` / `Company_LCM_8 #55384` 与 `Unit_Type_068_Yuqing #20290` / `Company_Type_068_Yuqing #55562`（11440）
> 机器可读版：[TTransporterCompanyModuleDescriptor.json](../../../data/modules/deep/TTransporterCompanyModuleDescriptor.json) · 作者 deep-transportercompany · 2026-12-22

## 0. 一句话结论

**本类是公司侧的“运输连”模块表，只有两个字段：`ControllerName='TransporterCompanyController'` 与 `LoadRadius`；全库 2 个共享实例（5720.0 ×285、11440.0 ×2），挂在 287 家 `Company_*` 的 `Modules[1]{TransporterCompany}`，覆盖恰是 287 个带 `Transporter` 槽的 `TUniteAuSolDescriptor` 单位。**

| 问题 | 答案 |
|---|---|
| 挂在哪个槽 | `TUniteDescriptor`（`Company_*`）的 `Modules['TransporterCompany']` → **TModuleSelector** → Default → 本类（不是直挂） |
| 实例 / 填充 | 2 个：#81457、#89634；2 个声明属性（ControllerName、LoadRadius）均 2/2 写；均无 `_ShortDatabaseName` / `ClassNameForDebug` |
| 覆盖 | 287 / 2,227 家公司 = 12.89%；287 / 2,204 个 `TUniteAuSolDescriptor` = 13.02%；**恰等于全部 287 个有 `Transporter` 槽的单位** |
| 两档值 | `#81457 LoadRadius=5720.0` → 285 家（211 地面 + 72 直升机 + 2 Barge）；`#89634 LoadRadius=11440.0` → 2 家（LCM_8、Yuqing，均 UnitMovingType=9） |
| 声明字段 | `ControllerName`（TableString）、`LoadRadius`（Float32）——**只有这 2 个** |
| 不是什么 | 不是容量/载员数；不是 `Categories`（在 TTransporterModuleDescriptor）；不是白名单（在 TTransportable）；不是 `RadiusCapture`（在 TCapturable） |
| 怎么改 | clone selector #59376→descriptor #81457（或 #74033→#89634）→ 改 LoadRadius → 改公司 Modules 槽引用；绝不能原位改共享对象 |

## 1. 它做什么、在单位链里的位置

### 1.1 对象链（可回库复算）

```text
Unit_AMX13_VTT #18664  (TUniteAuSolDescriptor；Factory 8；UnitMovingType 5；26 槽)
 └ Modules['CompanyUnit'] = TModuleSelector #21135
    └ Default = TCompanyUnitModuleDescriptor #34674
       └ CompanyDescriptor = Company_AMX13_VTT #47520  (TUniteDescriptor；9 槽)
          ├ Modules[0] = UnitListCompany
          ├ Modules[1] = { "TransporterCompany": TModuleSelector #59376 }
          │    ├ ControllerName = "TransporterCompanyController"
          │    ├ Selection      = [ TModuleSelectorFilter #81171 → Condition #47303 (ParamId 11 == 2) ]
          │    └ Default        = TTransporterCompanyModuleDescriptor #81457
          │                          ├ ControllerName = "TransporterCompanyController"
          │                          └ LoadRadius     = 5720.0
          └ … Label / TargetManager / StateEngine / ModernWarfareOrderable / GroupableUnit / IAStratModule / Selection
```

其余样本：
- 直升机 `Unit_AB204B_NL #20301` → Company #55655 → `#59376` → `#81457`（5720）。
- 登陆艇 `Unit_LCM_8 #20269` → Company #55384 → `#74033` → `#89634`（11440）；`Unit_Type_068_Yuqing #20290` → Company #55562 → `#74033` → `#89634`。
- `Unit_Barge_OTAN #20259` → Company #55252 → `#59376` → `#81457`；`Unit_Barge_PACT #20260` → Company #55256 → `#59376` → `#81457`。
- **T-34_85M #19914 没有 `Transporter` 槽**；`Company_T34_85M #53657`（8 槽）也没有 `TransporterCompany` → 本类在 T-34 链上完全不出现。

### 1.2 单位侧 vs 公司侧（配对表）

| | 单位侧 `TTransporterModuleDescriptor` | 公司侧 **本类** `TTransporterCompanyModuleDescriptor` |
|---|---|---|
| 挂载位置 | `TUniteAuSolDescriptor.Modules['Transporter']` → selector → Default | `TUniteDescriptor Company_*.Modules['TransporterCompany']` → selector → Default |
| 实例 | 3 个：#34680（211 单位）、#43760（72）、#43379（4） | 2 个：#81457（285 家）、#89634（2 家） |
| 声明属性 | `Categories` + 3 个 `WreckUnload*`（共 5 个） | `ControllerName`、`LoadRadius`（共 2 个） |
| 干什么 | 声明能装的货物类别；直升机残骸卸载伤害 | 公司侧的装载交互半径候选（推测） |
| 覆盖 | 287 个单位 | 这 287 个单位各自的公司（287 家） |
| selector filter | #34410（OR(11=1, 11=2)） | #81171（仅 11=2） |

### 1.3 它不是什么（五个最容易混的邻居）

- **不是容量 / 载员数 / 重量**：2 个声明属性里没有任何计数。
- **不是可装货物类别**：`Categories` 在单位侧 `TTransporterModuleDescriptor`（全库只有 `infanterie` / `barge`）。本类没有 `Categories`。
- **不是部署可选载具白名单**：`TTransportableModuleDescriptor.TransportListAvailableForSpawn`（290 个货物描述符、932 条边、189 个目标单位）。
- **不是 `RadiusCapture`**：那是 `TCapturableModuleDescriptor` 的占领半径（#34816 = 52000.0 ≈ 700 m），不是装载半径；Toolkit 只是把两者并排归进 “Interaction distance”。
- **不是 `CompanyMergeRadius` 等公司半径**：`TUnitListCompanyModuleDescriptor` 的 `CompanyMergeRadius`（26000 / 19500 / 5720 等）是另一个字段。
- 字符串名也不同：`ControllerName='TransporterCompanyController'`；`Modules` 槽键=`TransporterCompany`；单位侧 controller=`TransporterController`；`TModernWarfareDamageModuleDescriptor.Transporter='Transporter'`。四个不是同一个东西。

### 1.4 运行时：它确实被引擎读（只读静态证据，未实机）

- RTTI：`TTransporterCompanyModuleDescriptor`（re_rtti.txt:9126）→ vtable `0x19cd068`；运行期类 `TTransporterCompanyModule`（9127）→ vtable `0x19cd0b8`。层级：运行期类 → `TModuleInstance`，描述符 → `TModuleDescriptor`。
- 反射注册函数 `0xd92380` 只为本类注册一个字段：`LoadRadius`，对象偏移 **+0x18**（`push 0x18; push 0; push 0x19cd1dc("LoadRadius"); call 0x544860`）。`ControllerName` 不在其中，推断来自基类 `TModuleDescriptor`。
- 描述符 vtable slot 10 工厂 `0xd8e280`：分配 **0x18** 字节、调 `0xb05f60` 把描述符指针存到 runtime `+4`、设置 vtable `0x19cd0b8`、`+0x10 = -1`、`+0x14 = 0`。
- 运行期 vtable slot 11 方法 `0xd943d0` 在 `0xd94413-0xd9441e`：
  `mov eax,[ebx+4]`（descriptor）→ `movss xmm0,[eax+0x18]`（LoadRadius）→ `movss [ebx+0x14],xmm0`。
  即 **LoadRadius 被从描述符复制到运行期 `TTransporterCompanyModule` 的 +0x14**。
- 运行期 vtable slot 2（`0xd92cb0`）、slot 4/6/8（`0xd92c20`）、slot 3/5/7（`0xd92ba0/0xd92d30/0xd92db0`）都读写 `[module+0x14]`（`0xb5dd90→0x52c700` 写 4 字节；`0xb5db60` 读 4 字节）——看起来是 TModuleInstance 的存取/序列化接口。
- RTTI 旁证（**不证明**本字段用途）：`TIALoadCompanyToTransportCompanyMessage`（7148/7173）、`HiddenIdentifierFor_TransporterCompany / TransportableCompany / IsCompanyLoading`（8984-8986）——公司级装载消息系统确实存在。

**局限**：本轮没有定位到“读 LoadRadius → 与距离比较 → 允许/拒绝装载”的 gameplay 代码；只证明了它进入运行期模块并被存取。语义是 Toolkit + 命名 + 距离换算的推断。

## 2. 全库普查（回库重算）

### 2.1 2 个实例的全部值

| descriptor | ControllerName | LoadRadius | 公司数 | 单位数 | selector | 单位构成 |
|---:|---|---:|---:|---:|---:|---|
| #81457 | `TransporterCompanyController` | **5720.0** | 285 | 285 | #59376 | Factory 8×211（地面）+ Factory 11×72（直升机）+ Factory 12×2（Barge_OTAN、Barge_PACT） |
| #89634 | `TransporterCompanyController` | **11440.0** | 2 | 2 | #74033 | Factory 12×2、UnitMovingType 9×2（Unit_LCM_8、Unit_Type_068_Yuqing） |

- 两个对象都只写这 2 个属性（2 properties set），无 `_ShortDatabaseName` / `ClassNameForDebug`；`LoadRadius` 全库仅此 2 个取值；`ControllerName` 的 TableString 索引为 19825，全库仅 4 个属性值使用它（2 descriptor + 2 selector）。
- `schema_reference.json`：`objects=2`；两字段均 `used=2 total=2 fill=1.0`；samples `19825` / `5720.0, 11440.0`。

### 2.2 入边与 selector 链

| selector | ControllerName | Selection | Default | 被谁引用 |
|---:|---|---|---:|---|
| #59376 | `TransporterCompanyController` | `[#81171]` | #81457 | 285 家 `TUniteDescriptor` 的 `Modules[1]{TransporterCompany}` |
| #74033 | `TransporterCompanyController` | `[#81171]` | #89634 | 2 家：`Company_LCM_8 #55384`、`Company_Type_068_Yuqing #55562` |

- 对全库 126,019 对象递归扫所有属性：本类**直接入边恰 2 条**（两个 selector 的 `Default`）；**出边 0**。
- 两个 selector 均 3 属性；`Selection` 只指 **filter #81171**（只有 `Condition`，无 `Descriptor`）→ `#47303 TModuleSelectorCondition_ParamEquals_Integer {ParamId=11, ParamValue=2}`。
- `#81171` 全库被 3 个 selector 使用：本类 2 个 + `TargetManager #58981`。`ParamId=11` 的 1/2 语义仍是 TModuleSelector 深档的未解问题；filter 无 Descriptor 时原版惯例命中回 Default。

### 2.3 覆盖：287 家公司 ↔ 287 个单位

- 全库 `TUniteDescriptor` 2,227 家，287 家有 `TransporterCompany`（**槽位 index 全为 1**，即紧跟 `UnitListCompany`）；`Modules[1]{TransporterCompany}` 的 287 条边分别命中 selector #59376（285）/#74033（2）。
- 经 `CompanyUnit`（TModuleSelector → Default `TCompanyUnitModuleDescriptor` → `CompanyDescriptor`）反查：287 家公司恰好映射 287 个不同 `TUniteAuSolDescriptor`，无重复；又与全库有 `Transporter` 槽的 287 个单位**集合完全相同**（异或 0）。
- 单位分布：Factory 8 = 211、Factory 11 = 72、Factory 12 = 4；UnitMovingType 2=24、3=27、5=37、6=72、7=41、8=84、9=2。
- 287 集合等式（全 xor=0）：有 `TransporterCompany` 的公司 = `Label.IsTransporter=True` 的公司（287；286 个不同 Label 对象）= 有 `Transporter` 槽的单位 = 被 33 个 `Damage.Transporter='Transporter'` 描述符覆盖的单位；这些公司也全部有 `CanLoadUnit` / `CanUnloadFromTransport`。
- **不要按索引读槽**：虽然本类 287/287 都在 `Modules[1]`，其他情形（7/8/9 槽）索引会移动；按字符串 key 找。

### 2.4 交叉分布：同一个 Transporter 模板，两种 LoadRadius

| 公司侧 descriptor | 单位侧 Transporter descriptor | 单位数 |
|---:|---:|---:|
| #81457 | #34680（地面，Categories=['infanterie']） | 211 |
| #81457 | #43760（直升机，['infanterie']） | 72 |
| #81457 | #43379（barge） | **2** |
| #89634 | #43379（barge） | **2** |

**同一 TTransporter #43379（Categories=['barge']）覆盖 4 艘登陆艇，公司侧却两档 LoadRadius**：Barge_OTAN #20259 / Barge_PACT #20260 → 5720；LCM_8 #20269 / Yuqing #20290 → 11440。所以不能从 Categories 推 LoadRadius。

### 2.5 两个 11440 的特殊性（相关，不是因果）

| 事实 | 数据 |
|---|---|
| 全库 `TShowRoomNdfDeckPack.OptionalSuperTransport` | 恰 2 条，目标 **Unit_LCM_8 #20269、Unit_Type_068_Yuqing #20290**（= 两个 11440 单位） |
| `TLimitationPerUnit.SuperTransporter` | 只指 Unit_Type_068_Yuqing #20290（2 个对象）；LCM_8 不在其中 |
| `TShowRoomDeckSerializer` | `MaxNbTransports=32`，`MaxNbSuperTransports=16` |
| 货物白名单（TTransportable.TransportListAvailableForSpawn） | LCM_8 被 6 个货物描述符点名；Yuqing 被 6 个；Barge_OTAN 0；Barge_PACT 0 |
| 四艘登陆艇的字段 | LCM_8：US、1960、MaxPacks 9、MT9、VitesseCombat 31200；Yuqing：CHI、1970、MaxPacks 9、MT9、19500；Barge_OTAN：US、1975、MaxPacks 2、MT7；Barge_PACT：URSS、1973、MaxPacks 2、MT8 |

两个 11440 单位=仅有的 2 个 `OptionalSuperTransport` 目标=4 艘登陆艇里仅有的 2 个 `UnitMovingType=9`（海军）运输船，也都是 `MaxPacks=9`。相关性明确；**因果/设计意图未证**；`SuperTransporter` 限定只覆盖 Yuqing，不能简单把“super transport”当成充分判据。

### 2.6 共享

| 对象 | 被多少家公司用 | 私有实例 |
|---|---:|---:|
| descriptor #81457 | 285 | 0 |
| descriptor #89634 | 2 | 0 |
| selector #59376 | 285 | 0 |
| selector #74033 | 2 | 0 |

全部 2 个描述符、2 个 selector 都在用且都是共享模板。改任何字段前：clone selector + clone descriptor，再重指公司引用。

## 3. 两个声明属性逐列

| 属性 | 类型 | 填充 | 含义（置信） | 典型值 | 改法 / 坑 |
|---|---|---|---:|---|---|---|
| `ControllerName` | TableString | 2/2 | controller 分派名；运行期 `TTransporterCompanyModule`（确定） | `TransporterCompanyController`（2/2；索引 19825） | 保持 descriptor 与 selector 一致；不要写成 TransporterController / 槽键 / Damage 的 'Transporter' |
| `LoadRadius` | Float32 | 2/2 | 唯一玩法数值：装载交互半径（推测）；descriptor+0x18→runtime+0x14（确定） | 5720.0 ×285、11440.0 ×2；暗示 77 m / 154 m（推测） | 先 clone；raw Float32；不是容量；不是 RadiusCapture |

### 3.1 `ControllerName`（TableString，2/2）

- **含义**：控制器名字符串，引擎据此分派运行期 `TTransporterCompanyModule`。2 个 descriptor 与 2 个 selector 的该值完全相同。反射只注册了 LoadRadius；ControllerName 推断来自基类 TModuleDescriptor。
- **典型**：只有 `TransporterCompanyController`（TableString 索引 19825）。全库仅 4 个属性值用它（就是这 2+2 个）。
- **改法**：原样保留。若改名，descriptor 与 selector 两处必须同步（两处都要等于同一 controller 名）；否则能否分派未测。不要与 `TransporterController`、`TransporterCompany`（槽键）、`'Transporter'`（Damage.Transporter）互换。

### 3.2 `LoadRadius`（Float32，2/2）

- **含义（推测）**：公司侧运输连的装载交互半径（与货物距离的阈值）。依据：Toolkit units.md:109 把 `LoadRadius` 与 `RadiusCapture` 并列为 “Load / capture radius … Interaction distance”；类名/唯一字段；EXE 证明它被复制进 runtime。
- **典型**：`#81457 = 5720.0`（285 家）；`#89634 = 11440.0`（2 家）。**11440 = 2×5720**；全库只有这两档。按 raw×7/520 换算分别为 **77.0 m / 154.0 m**（未实机）。同库同类的 `RadiusCapture=52000` → 700 m，`CompanyMergeRadius=26000` → 350 m，可作尺度直觉。
- **改法**：raw Float32，可照 米×74.285714 = raw 填（如 50 m ≈ 3714.3；100 m ≈ 7428.6）。先 clone 整链；不要直接改 #81457/#89634。不要把它当容量/人数。未写/0/负数/热更新行为未测（TC-T5/T6）。
- **EXE 静态**：descriptor+0x18 注册于 0xd92380；`0xd943d0` 把 `[descriptor+0x18]` → `[module+0x14]`；runtime 存取方法读写 +0x14。**未定位判断装载距离的消费代码**。

### 3.3 换算（推断，别当实机结论）

Toolkit `values-and-ownership.md` 明说 “conversions apply to controls that use that conversion, rather than every similarly named field”。`units.md` 只把 `LoadRadius` 归到 “Interaction distance” 一行，没有说明控件。故：

| raw | ÷74.2857（若适用） |
|---:|---:|
| 5720.0 | ≈77.0 m |
| 11440.0 | ≈154.0 m |
| 7428.6 | ≈100 m |
| 11142.9 | ≈150 m |

**确定的是**两档 raw 与 2× 关系；**推测的是**米数。原版没有第三档样本。

## 4. 引擎侧静态证据（只读，未启动游戏）

可执行文件：`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，与 `data/orig/WarGame3.exe.orig` 同哈希）。2026-12-22 用 pefile + capstone 只读分析。

| 证据 | 内容 |
|---|---|
| RTTI TD/COL/vtable | descriptor TD `0x1effaa4` → COL `0x1bcf7dc` → vtable `0x19cd068`；runtime TD `0x1effae0` → COL `0x1bcf840` → vtable `0x19cd0b8` |
| 继承 | runtime `TTransporterCompanyModule` → `TModuleInstance`；descriptor → `TModuleDescriptor` |
| 反射注册 | `0xd92380`: `push 0x18; push 0; push 0x19cd1dc("LoadRadius"); call 0x544860; mov esi,[0x20507a4]; push eax; call 0x5658a0 登记`；只注册 LoadRadius |
| 工厂 | descriptor vtable slot 10 = `0xd8e280`：分配 0x18 B；`0xb05f60` 存 descriptor 到 `[obj+4]`；vtable=`0x19cd0b8`；`[+0x10]=-1`；`[+0x14]=0` |
| LoadRadius 复制 | runtime vtable slot 11 = `0xd943d0`；`0xd94413`: `mov eax,[ebx+4]; movss xmm0,[eax+0x18]; movss [ebx+0x14],xmm0` |
| runtime 读写 | slot2 `0xd92cb0`、slot4/6/8 `0xd92c20`、slot3/5/7 `0xd92ba0/0xd92d30/0xd92db0` 读写 `[module+0x14]`（`0xb5dd90→0x52c700` 写 4B；`0xb5db60` 读 4B） |
| 消息旁证 | `TIALoadCompanyToTransportCompanyMessage`（re_rtti 7148/7173）、`HiddenIdentifierFor_IsCompanyLoading` 等（8984-8986） |
| 没找到 | 读 LoadRadius 做距离比较 / 装载判定 / 卸载点计算的代码；也无任何动态验证 |

> 说明：上表是静态反汇编定位的**对象布局与数据流**，不是实机行为证据；函数名（factory/copy）是按模式命名，不是官方符号。

## 5. 怎么用 / 怎么改

### 5.1 先读链（对象页或脚本）

1. `Unit_AMX13_VTT #18664` → `Modules['CompanyUnit']`（selector #21135）→ Default `TCompanyUnitModuleDescriptor #34674` → `CompanyDescriptor #47520`。
2. `Company_AMX13_VTT #47520` → `Modules` 的第 2 项（key=`TransporterCompany`）→ `TModuleSelector #59376`。
3. #59376：`ControllerName=TransporterCompanyController`、`Selection=[#81171]`、`Default=#81457`。
4. #81457：`ControllerName=TransporterCompanyController`、`LoadRadius=5720.0`。
5. 若要看它是否在运输方集合：该 unit 还应有 `Modules['Transporter']`；287 个单位/公司两者严格同集合。

### 5.2 改一个已有运输单位（克隆整链）

```text
new_selector  = clone(#59376)        # 保留 ControllerName, Selection=[#81171]
new_desc      = clone(#81457)        # 复制 ControllerName, LoadRadius
new_desc.LoadRadius = 11440.0        # 例：5720 → 11440（raw；假设翻倍用于对照）
new_selector.Default = new_desc
company.Modules 中 key=="TransporterCompany" 的那一项的值 = new_selector
```

- 只 clone 描述符不够：selector 的 Default 仍指旧对象。
- 只 clone selector 不够：还要新数值时仍须 clone descriptor 并改 Default。
- 一定回读：目标公司指向新 selector、其他 284/1 家原版没变、原版 #81457/#59376 没被改。
- 若是新单位：整套 `Company_*` 走 TCompanyUnitModuleDescriptor §7.2 的克隆流程（7 基础槽 + TargetManager 必须照抄；TransporterCompany 是可选第 9 槽）。

### 5.3 加 / 删 / 新造

- 原版 **287/287** 都有本模块，无“缺省”样本。新造运输方照抄全套：`unit.Modules['Transporter']`（TTransporterModuleDescriptor，含 Categories） + `company.Modules['TransporterCompany']`（本类） + `Label.IsTransporter=True`（287/287）+ 建议 `Damage.Transporter='Transporter'`（33 个 Damage 描述符；287 单位）+ 相应 Orderable 命令位（CanLoadUnit/CanUnloadFromTransport）。只加本类、只删本类、缺配套的后果均未测（TC-T3/T4）。
- 想同时装步兵+车辆的组合原版没有（Categories 见 TTransporter 深档），不要靠改本类实现。
- 白名单要改货物侧 `TTransportable.TransportListAvailableForSpawn`（填运输**单位**，不是 selector/descriptor 号）。

### 5.4 选模板速查

| 场景 | 公司侧模板 | 单位侧（配套） |
|---|---|---|
| 普通地面 APC/IFV/卡车（211） | 公司 `#59376` → `#81457` (5720) | Transporter `#21141` → `#34680`（infanterie） |
| 运输直升机（72） | 公司 `#59376` → `#81457` (5720) | Transporter `#30862` → `#43760`（infanterie，带 WreckUnload*） |
| 小型 Barge（2：OTAN/PACT） | 公司 `#59376` → `#81457` (5720) | Transporter `#30472` → `#43379`（barge） |
| 超级登陆舰（2：LCM_8/Yuqing） | 公司 `#74033` → `#89634` (11440) | Transporter `#30472` → `#43379`（barge） |

## 6. 坑（按风险排序）

1. **共享很重**：#81457 被 285 家、#89634 被 2 家共享；#59376/#74033 同样共享。要改先 clone selector + descriptor，并改公司 `Modules['TransporterCompany']` 的引用；不要原位改。
2. **只 clone 一半**：只 clone descriptor（selector.Default 还指旧对象）或只 clone selector（数值还是旧 descriptor）都不完整。
3. **把 LoadRadius 当容量**：它不是人数/载具数/重量。容量字段不在本类；`Categories` 在 TTransporterModuleDescriptor，白名单在 TTransportable。
4. **与 RadiusCapture / CompanyMergeRadius 混**：`RadiusCapture`（52000≈700 m）是 TCapturable 的占领半径；`CompanyMergeRadius`（26000/19500/5720 等）是 TUnitListCompanyModuleDescriptor 的合并半径。都只是同单位尺度。
5. **拿 Categories 推 LoadRadius**：4 艘 barge 全是同一个 Transporter #43379（['barge']），但 2 艘 5720、2 艘 11440。
6. **把 7/520 当实机结论**：Toolkit 明说换算只适用于对应控件；units.md 只是把两个字段并列为 “Interaction distance”。未实机前只按 raw 做相对对照。
7. **四个名字互相混**：ControllerName 值 `TransporterCompanyController` / 槽键 `TransporterCompany` / 单位侧 `TransporterController` / Damage.Transporter 值 `'Transporter'`。
8. **忘了 P11=2 的门**：两个 selector 的 Selection 都是 #81171（ParamId 11，值为 2），与 TargetManager 共用；filter 无 Descriptor → 命中回 Default。P11 语义未解，别假设模块在所有上下文常驻。
9. **只加本类造不出运输方**：原版 287/287 同时有 Transporter 槽、Label.IsTransporter=True、Damage.Transporter='Transporter'、命令位与白名单；照抄全套更安全，因果未测。
10. **按索引读槽**：本类 287/287 都在 `Modules[1]`，但这是这 287 家的结构；其他公司 7/8/9 槽会移。永远按 key 找。
11. **只读静态定位的读取时机**：LoadRadius 在构造时从 descriptor 复制到 runtime+0x14；运行时热更新、联网同步、保留 runtime 对象改 NDF 是否生效全部未测（TC-T6）。
12. **把两个 11440 当普通模板**：它们只是 LCM_8/Yuqing 两个 super transport；全库普通运输全是 5720。

## 7. 证据（全部可回库复算）

- 全库：126,019 对象 / 375 类 / 1,996 属性；本类 2 个对象（#81457、#89634）；2 个声明属性；均 2/2 写；无 debug 名。
- 全值：#81457 `TransporterCompanyController` + 5720.0；#89634 同 + 11440.0；LoadRadius 全库仅此两值；ControllerName 的 19825 全库仅 4 个属性值使用。
- 入边 2 条（#59376.Default→#81457、#74033.Default→#89634）；无其它入边；出边 0。
- #59376 ← 285 家 `TUniteDescriptor`；#74033 ← 2 家（#55384 Company_LCM_8、#55562 Company_Type_068_Yuqing）；287 条边全在 `Modules[1]{TransporterCompany}`。
- 287 家 ↔ 287 个唯一 `TUniteAuSolDescriptor`，= 有 `Transporter` 槽的 287 个单位（xor 0）；Factory 8=211、11=72、12=4；MT 2=24、3=27、5=37、6=72、7=41、8=84、9=2。
- 按 descriptor：81457=285 家 / 285 单位；89634=2 家 / 2 单位。
- 交叉表：81457×34680=211、81457×43760=72、81457×43379=2、89634×43379=2。
- 两个 11440 = 2 条 `OptionalSuperTransport` 目标；Yuqing 另有 2 条 `SuperTransporter`；白名单 6/6 vs 0/0；`MaxNbSuperTransports=16`。
- selector chain：`Selection=[#81171]`；#81171 → Condition #47303 {ParamId 11, ParamValue 2}；#81171 共 3 个 selector 用（另一个 TargetManager #58981）。
- 287 集合等式：TransporterCompany = Label.IsTransporter=True（287，286 label）= Transporter 槽（287）= Damage.Transporter='Transporter'（33 描述符/287 单位）；且有 CanLoadUnit/CanUnloadFromTransport（xor 0）。
- T-34：单位 #19914 无 Transporter；公司 #53657 8 槽无 TransporterCompany；本类 0 引用。
- `schema_reference.json`：objects=2；ControllerName / LoadRadius used=2 total=2 fill=1.0；`UNIT_SCHEMA.md:481`。
- EXE：RTTI TD/COL/vtable（见 §4）；反射 0xd92380 只注册 LoadRadius@+0x18；工厂 0xd8e280 分配 0x18；0xd943d0 复制 +0x18→runtime+0x14；runtime vtable 多方法存取 +0x14。
- 行级映射：本档 JSON `coverage.full_list`（287 行：company_id/company/unit_id/unit/selector/descriptor/slot_index）。

## 8. 资料（查过的）

- `docs/modules/DEEP_PLAN.md` §2（深度标准）；`data/reports/schema_reference.json` 本类条目。
- `docs/UNIT_SCHEMA.md:481`；`docs/NDF_DATA_GRAMMAR.md` §4.8（只列 TTransportable / TTransporter 两表，未写本类）；`docs/UNIT_AUTHORING_GUIDE.md` §3.3/§5；`docs/modules/06-misc.md`（旧浅层：287 TransporterCompany）；`docs/modules/00-overview.md`（换算）。
- 深档：`TTransporterModuleDescriptor`、`TTransportableModuleDescriptor`、`TCompanyUnitModuleDescriptor`、`TModuleSelector`、`TModuleSelectorFilter`、`TModuleSelectorCondition_ParamEquals_Integer`、`TUniteDescriptor`、`TModernWarfareOrderableModuleDescriptor`、`TWargameLabelModuleDescriptor`、`TCapturableModuleDescriptor`、`TUnitListCompanyModuleDescriptor`（以上均 docs/modules/deep/*.md 与 data/modules/deep/*.json）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md:103-112`（“Load / capture radius (`LoadRadius`, `RadiusCapture`) | Interaction distance”）；同目录 `values-and-ownership.md`（raw/74.2857=米；仅适用于对应控件）。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（旧构建的 Transporter/barge 计数，无 LoadRadius 语义）；rd_mod 全 docs grep `LoadRadius` / `TransporterCompany` 0 命中。
- `archive/shelved/reverse_engineering/re_rtti.txt:7148,7173,8984,8986,9126,9127`；`archive/shelved/projects/editor/zh_labels.json`（旧中文标签：类=“运输车连队模块描述符”，LoadRadius=“半径”）。
- 只读 EXE：`WarGame3.exe`（SHA-256 `fe70e785…ecde`）——RTTI/反射/vtable/工厂/复制/存取（见 §4；未启动游戏、未改 EXE）。
- 社区：TK3600 cheat sheet（历史，旧构建数字 ID 已失效；只取“CompanyUnit > CompanyDescriptor > Modules create TransporterCompany; Label > IsTransporter=True”的概念）。
- Web 搜索（2026-12-22）：`Wargame Red Dragon LoadRadius`、`TransporterCompany`、`TTransporterCompanyModuleDescriptor`、`Eugen LoadRadius NDF`、`Wargame Red Dragon transport loading radius` → 无独立解释，只有 Toolkit units.md 的 “Interaction distance” 行。

## 9. 实验规格（全部 `not_run`，待 lead 统一测试通道）

| id | status | 做什么 | 观察 / 判定 |
|---|---|---|---|
| **TC-T1** | not_run | 克隆 `Unit_AMX13_VTT` + 公司 + selector#59376→#81457 链，做 LoadRadius=5720 / 30000 两版；把运输连与步兵/货物摆在 30/60/80/100/200 m 逐档试 Load 命令 | 若阈值随 LoadRadius 移 → 是装载交互距离，并可反推换算（5720 是否≈77m）；若无关 → 它不控制装载距离 |
| **TC-T2** | not_run | 克隆 LCM_8 的 #74033→#89634 链，把 11440 改回 5720；对比原版与改小版测装载有效距离（同一 cargo） | 验证 11440 的 2× 是否给出更远装载范围；不改 `SuperTransporter`/`OptionalSuperTransport` |
| **TC-T3** | not_run | 克隆 AMX13_VTT + 公司，删 Modules 的 `TransporterCompany` 槽；对比含槽版的部署/选中/Load/装载与 error log | 判断槽是必需、只影响半径、还是只影响 P11=2 上下文；有无崩溃 |
| **TC-T4** | not_run | 给非运输单位（如 T-34_85M #19914）克隆公司，只加 `TransporterCompany`；再试 `Transporter`+`TransporterCompany`+`Label.IsTransporter=True`+`Damage.Transporter='Transporter'` 的 2×2×2 省略对照 | 哪些是必需；只加本类是否出现任何新行为 |
| **TC-T5** | not_run | clone 链后分别设 LoadRadius=0.0 / -1.0 / 1e6 / 删字段（仅在测试副本），试 Load/部署/选中 | 未写时的默认、0 是否禁用、负值/极大值行为 |
| **TC-T6** | not_run | 在一次性副本把 **原版** #81457 5720→11440（不 clone），加载看 285 家是否一起变；再在已进图存档试热更新 | 验证共享的实机影响与读取时机（初始化复制 vs 实时） |
| **TC-T7** | not_run | clone descriptor #81457 为新对象但先不改 selector#59376.Default；再加另一家公司指向新 selector#新→新descriptor | 验证 selector.Default 是唯一入口、避免“只 clone 描述符”错误 |

## 10. 未解问题

- LoadRadius 的**消费公式**：是装载命令的接受距离、自动就近装载搜索半径、卸载点/上车交互半径，还是仅 UI/其它公司级半径？静态只证明它被复制到 runtime+0x14 并进入存取。
- 5720/11440 是否就是 77/154 m（raw×7/520）？Toolkit 的 “Interaction distance” 是否等于 Converted distance 控件？未实机。
- 为什么恰是 LCM_8 与 Yuqing 用 11440=2×？它们是仅有的两个 OptionalSuperTransport、仅有的两个 MT9 海军运输船、都是 MaxPacks9；但 `TLimitationPerUnit.SuperTransporter` 只指 Yuqing。设计意图/触发条件未知。
- 缺省/0/负数/极大值 LoadRadius 的行为；未写在 NDF 里时默认值是什么。
- 删掉 TransporterCompany 槽会怎样（只丢半径/装载命令，还是崩溃）？只加给非运输单位会怎样？
- ParamId 11 的 1/2 是什么？TransporterCompany 只在 P11=2 命中；未命中时模块是否不存在、filter 无 Descriptor 时如何回退。
- 每次使用都读 [module+0x14] 还是初始化复制一次？热更新/联机同步会怎样？
- ControllerName 在反射里不出现（只注册 LoadRadius）；是否真继承自 TModuleDescriptor？分派以 selector 还是 descriptor 的 ControllerName 为准？
- 为什么 Barge_OTAN/Barge_PACT（5720、白名单 0 条）也带 TransporterCompany？它们只在场景/非部署用途吗？
- LoadRadius 与 RadiusCapture 共用 Toolkit 一行 “Load / capture radius”，是否用同一种控件/换算？仅同列，未证实。
- 287 家同时有 Label.IsTransporter=True / Damage.Transporter='Transporter' / CanLoadUnit / CanUnloadFromTransport；移除任一项会怎样？集合相等只是相关。
- 是否存在完全不读 LoadRadius 的硬编码运输判定（本字段是装饰/遗留）？未证明。

## 附录 A：287 家 TransporterCompany 映射（完整）

> 每行 `Unit_X #unit_id → Company_X #company_id`；selector 与 descriptor 见每组标题。完整 287 行亦见 JSON `coverage.full_list`。

### A.1 #81457 / selector #59376 / LoadRadius 5720.0（285 家）

#### MT2 轮式重（24）

Unit_BOV_M86 #18776 → Company_BOV_M86 #48064, Unit_DAF4440_NL #18962 → Company_DAF4440_NL #48975, Unit_Iveco_ACM80_ITA #19142 → Company_Iveco_ACM80_ITA #49872, Unit_KM250_truck_ROK #19194 → Company_KM250_truck_ROK #50137, Unit_M325_NumNum #19407 → Company_M325_NumNum #51168, Unit_M35_Truck #19411 → Company_M35_Truck #51183, Unit_M621_Truck #19457 → Company_M621_Truck #51397, Unit_M6_Mosegris #19459 → Company_M6_Mosegris #51405, Unit_MD_Jupiter #19496 → Company_MD_Jupiter #51584, Unit_Pinzgauer #19666 → Company_Pinzgauer #52444, Unit_Pinzgauer_ANZ #19667 → Company_Pinzgauer_ANZ #52447, Unit_Pinzgauer_Yug #19668 → Company_Pinzgauer_Yug #52450, Unit_SX250 #19831 → Company_SX250 #53223, Unit_Star_266_Transport #19881 → Company_Star_266_Transport #53484, Unit_Tatra_148 #19995 → Company_Tatra_148 #54064, Unit_Truck_Toyota_Type_73_JAP #20019 → Company_Truck_Toyota_Type_73_JAP #54168, Unit_Unimog_ANZ #20113 → Company_Unimog_ANZ #54631, Unit_Ural_375D #20116 → Company_Ural_375D #54640, Unit_VLRA_Transport #20139 → Company_VLRA_Transport #54735, Unit_ZIL_130_truck_NK #20192 → Company_ZIL_130_truck_NK #54972, Unit_ZIL_157 #20193 → Company_ZIL_157 #54975, Unit_can_M35_Truck #20218 → Company_can_M35_Truck #55086, Unit_dan_MD_Jupiter #20240 → Company_dan_MD_Jupiter #55175, Unit_rda_Ural_375D #20257 → Company_rda_Ural_375D #55245

#### MT3 轮式轻（27）

Unit_BTR40 #18800 → Company_BTR40 #48162, Unit_BTR40B #18802 → Company_BTR40B #48170, Unit_BTR_152_ISR #18817 → Company_BTR_152_ISR #48233, Unit_BTR_152_NK #18818 → Company_BTR_152_NK #48237, Unit_Buffel_APC_SA #18856 → Company_Buffel_APC_SA #48421, Unit_Casspir_APC_SA #18927 → Company_Casspir_APC_SA #48795, Unit_Casspir_KCar_SA #18929 → Company_Casspir_KCar_SA #48803, Unit_FV603_Saracen #19018 → Company_FV603_Saracen #49237, Unit_Hamer #19082 → Company_Hamer #49552, Unit_JAP_BDX10 #19146 → Company_JAP_BDX10 #49893, Unit_M998_Humvee #19487 → Company_M998_Humvee #51544, Unit_RAM_Recce #19685 → Company_RAM_Recce #52532, Unit_Ratel_20mm_MILAN_SA #19740 → Company_Ratel_20mm_MILAN_SA #52824, Unit_Ratel_20mm_SA #19741 → Company_Ratel_20mm_SA #52828, Unit_Ratel_60mm_SA #19742 → Company_Ratel_60mm_SA #52832, Unit_Ratel_90mm_SA #19745 → Company_Ratel_90mm_SA #52844, Unit_SAMIL_50_SA #19786 → Company_SAMIL_50_SA #53025, Unit_SPW_152K #19811 → Company_SPW_152K #53137, Unit_Saxon_UK #19840 → Company_Saxon_UK #53268, Unit_Tgb_13 #20004 → Company_Tgb_13 #54103, Unit_Tgb_m42 #20005 → Company_Tgb_m42 #54106, Unit_Type96_JAP #20021 → Company_Type96_JAP #54175, Unit_Type_55_CHI #20023 → Company_Type_55_CHI #54183, Unit_Type_56_APC_CHI #20024 → Company_Type_56_APC_CHI #54187, Unit_VM90P_Protetto_ITA #20140 → Company_VM90P_Protetto_ITA #54738, Unit_XA_186NO #20175 → Company_XA_186NO #54903, Unit_YP408_PWI_NL #20181 → Company_YP408_PWI_NL #54927

#### MT5 履带（37）

Unit_AMX13_VTT #18664 → Company_AMX13_VTT #47520, Unit_AMX_PRI_NL #18684 → Company_AMX_PRI_NL #47620, Unit_Achzarit #18724 → Company_Achzarit #47822, Unit_BMP1D #18751 → Company_BMP1D #47935, Unit_BMP2D #18763 → Company_BMP2D #47989, Unit_BTRT_URSS #18814 → Company_BTRT_URSS #48219, Unit_BWP2D #18840 → Company_BWP2D #48335, Unit_CAN_TH495 #18879 → Company_CAN_TH495 #48537, Unit_CV9030NO #18922 → Company_CV9030NO #48766, Unit_FV103_Spartan #19003 → Company_FV103_Spartan #49174, Unit_FV432 #19006 → Company_FV432 #49186, Unit_FV510_Warrior #19012 → Company_FV510_Warrior #49212, Unit_FV510_Warrior_ERA_UK #19013 → Company_FV510_Warrior_ERA_UK #49216, Unit_FV510_Warrior_MILAN #19014 → Company_FV510_Warrior_MILAN #49220, Unit_M113A3 #19353 → Company_M113A3 #50920, Unit_M113A3_DK #19354 → Company_M113A3_DK #50924, Unit_M113A3_Super_Dragon_US #19355 → Company_M113A3_Super_Dragon_US #50928, Unit_M2A1_Bradley_IFV #19404 → Company_M2A1_Bradley_IFV #51152, Unit_M2A3_Bradley_US #19405 → Company_M2A3_Bradley_US #51157, Unit_M2_Bradley #19406 → Company_M2_Bradley #51163, Unit_Marder2_RFA #19526 → Company_Marder2_RFA #51721, Unit_Marder_1 #19521 → Company_Marder_1 #51700, Unit_Marder_1_A1 #19522 → Company_Marder_1_A1 #51704, Unit_Marder_1_A2 #19523 → Company_Marder_1_A2 #51708, Unit_Marder_1_A3 #19524 → Company_Marder_1_A3 #51712, Unit_Merkava_IIA #19534 → Company_Merkava_IIA #51766, Unit_NM_135 #19568 → Company_NM_135 #51958, Unit_Nagmachon #19573 → Company_Nagmachon #51983, Unit_OT_810_APC #19598 → Company_OT_810_APC #52103, Unit_OT_M5_Internacional #19599 → Company_OT_M5_Internacional #52107, Unit_OT_M60P #19600 → Company_OT_M60P #52111, Unit_OT_M60PB #19601 → Company_OT_M60PB #52116, Unit_Strf_9040 #19894 → Company_Strf_9040 #53559, Unit_Type_89_JAP #20075 → Company_Type_89_JAP #54430, Unit_VCC1_Mk3_ITA #20133 → Company_VCC1_Mk3_ITA #54710, Unit_Zachlam #20203 → Company_Zachlam #55017, Unit_Zelda #20209 → Company_Zelda #55043

#### MT6 空中 / 直升机（72）

Unit_AB204B_NL #20301 → Company_AB204B_NL #55655, Unit_AS565_Panther_FR #20326 → Company_AS565_Panther_FR #55790, Unit_Anafa #20335 → Company_Anafa #55824, Unit_Atlas_Oryx_SA #20336 → Company_Atlas_Oryx_SA #55828, Unit_Bell204_NOR #20339 → Company_Bell204_NOR #55846, Unit_Bell412_NOR #20340 → Company_Bell412_NOR #55850, Unit_Bell_205A #20341 → Company_Bell_205A #55854, Unit_CH118 #20350 → Company_CH118 #55890, Unit_CH135 #20351 → Company_CH135 #55894, Unit_CH147_CAN #20354 → Company_CH147_CAN #55905, Unit_CH46 #20355 → Company_CH46 #55909, Unit_CH46_Phrog_US #20356 → Company_CH46_Phrog_US #55913, Unit_CH47_Chinook #20358 → Company_CH47_Chinook #55920, Unit_CH47_Chinook_ANZ #20359 → Company_CH47_Chinook_ANZ #55924, Unit_CH_47C_ITA #20362 → Company_CH_47C_ITA #55934, Unit_Dornier_205 #20366 → Company_Dornier_205 #55947, Unit_HO42_Gazela #20379 → Company_HO42_Gazela #56003, Unit_HT40 #20380 → Company_HT40 #56007, Unit_HU_1H_Hiyodori_JAP #20384 → Company_HU_1H_Hiyodori_JAP #56025, Unit_Hkp_3C #20385 → Company_Hkp_3C #56029, Unit_KHS_MI_8TV #20389 → Company_KHS_MI_8TV #56042, Unit_KV_107_JAP #20392 → Company_KV_107_JAP #56057, Unit_Ka_29TB #20394 → Company_Ka_29TB #56067, Unit_Lynx_AH1 #20400 → Company_Lynx_AH1 #56103, Unit_Lynx_AH7 #20402 → Company_Lynx_AH7 #56111, Unit_Lynx_DK #20405 → Company_Lynx_DK #56123, Unit_MI24_Hind #20417 → Company_MI24_Hind #56176, Unit_MI2T #20424 → Company_MI2T #56206, Unit_MI_17 #20432 → Company_MI_17 #56244, Unit_MI_17_CZ #20433 → Company_MI_17_CZ #56249, Unit_MI_17_POL #20434 → Company_MI_17_POL #56254, Unit_MI_24A #20435 → Company_MI_24A #56259, Unit_MI_24A_LSK #20436 → Company_MI_24A_LSK #56266, Unit_MI_24D #20437 → Company_MI_24D #56273, Unit_MI_24D_LSK #20438 → Company_MI_24D_LSK #56280, Unit_MI_25 #20444 → Company_MI_25 #56319, Unit_MI_4_NK #20457 → Company_MI_4_NK #56387, Unit_MI_4_Transport #20459 → Company_MI_4_Transport #56397, Unit_MI_8P #20460 → Company_MI_8P #56401, Unit_MI_8TV #20463 → Company_MI_8TV #56412, Unit_MI_8TVK #20464 → Company_MI_8TVK #56416, Unit_MI_8TVK_LSK #20465 → Company_MI_8TVK_LSK #56421, Unit_MI_8TV_LSK #20466 → Company_MI_8TV_LSK #56427, Unit_MI_8_CHI #20470 → Company_MI_8_CHI #56444, Unit_MI_8_NK #20472 → Company_MI_8_NK #56455, Unit_Mi40_URSS #20476 → Company_Mi40_URSS #56470, Unit_Pum_HC1 #20490 → Company_Pum_HC1 #56526, Unit_RFA_CH53_Trans #20493 → Company_RFA_CH53_Trans #56538, Unit_S70_ANZ #20496 → Company_S70_ANZ #56555, Unit_SA_330H_Puma #20498 → Company_SA_330H_Puma #56562, Unit_SA_330H_Puma_Pirate #20503 → Company_SA_330H_Puma_Pirate #56582, Unit_SA_330H_Puma_SA #20504 → Company_SA_330H_Puma_SA #56586, Unit_SuperPuma #20512 → Company_SuperPuma #56619, Unit_UH14_NL #20520 → Company_UH14_NL #56665, Unit_UH1B_ROK #20523 → Company_UH1B_ROK #56675, Unit_UH1D_Huey #20526 → Company_UH1D_Huey #56688, Unit_UH1H_Huey #20527 → Company_UH1H_Huey #56692, Unit_UH1H_Huey_ANZ #20528 → Company_UH1H_Huey_ANZ #56696, Unit_UH1H_ROK #20530 → Company_UH1H_ROK #56705, Unit_UH1N_Twin_Huey #20532 → Company_UH1N_Twin_Huey #56715, Unit_UH60A_Black_Hawk #20533 → Company_UH60A_Black_Hawk #56719, Unit_UH_1H_Huey_ITA #20536 → Company_UH_1H_Huey_ITA #56731, Unit_UH_1N_ITA #20537 → Company_UH_1N_ITA #56735, Unit_UH_1N_MG_ITA #20539 → Company_UH_1N_MG_ITA #56743, Unit_UH_60JA_JAP #20540 → Company_UH_60JA_JAP #56747, Unit_W3T_Sokol #20541 → Company_W3T_Sokol #56751, Unit_Yasur_Nimrod #20547 → Company_Yasur_Nimrod #56780, Unit_Z5_CHI #20549 → Company_Z5_CHI #56790, Unit_Z9_CHI #20551 → Company_Z9_CHI #56799, Unit_cz_MI_8T #20553 → Company_cz_MI_8T #56806, Unit_pol_MI_24D #20554 → Company_pol_MI_24D #56810, Unit_pol_MI_8T #20555 → Company_pol_MI_8T #56817

#### MT7 两栖轮（41）

Unit_ASLAV_PC_ANZ #18710 → Company_ASLAV_PC_ANZ #47753, Unit_AVGP_Grizzly #18722 → Company_AVGP_Grizzly #47814, Unit_Alvis_Stalwart_ANZ #18727 → Company_Alvis_Stalwart_ANZ #47835, Unit_Alvis_Stalwart_UK #18728 → Company_Alvis_Stalwart_UK #47838, Unit_Amfibiebil_TRANS #18730 → Company_Amfibiebil_TRANS #47844, Unit_BTR60PB_Fin #18805 → Company_BTR60PB_Fin #48182, Unit_BTR60PZ #18806 → Company_BTR60PZ #48186, Unit_BTR70 #18807 → Company_BTR70 #48190, Unit_BTR80 #18810 → Company_BTR80 #48202, Unit_BTR80A_NK #18811 → Company_BTR80A_NK #48206, Unit_BTR80A_URSS #18812 → Company_BTR80A_URSS #48210, Unit_BTR90_URSS #18813 → Company_BTR90_URSS #48214, Unit_BTR_60PB_NK #18825 → Company_BTR_60PB_NK #48265, Unit_BTR_60P_NK #18826 → Company_BTR_60P_NK #48269, Unit_Barge_OTAN #20259 → Company_Barge_OTAN #55252, Unit_CAN_Bison #18865 → Company_CAN_Bison #48467, Unit_FIAT_6614_APC_ITA #18985 → Company_FIAT_6614_APC_ITA #49085, Unit_KM900_ROK #19196 → Company_KM900_ROK #50144, Unit_KM900_reco_ROK #19197 → Company_KM900_reco_ROK #50148, Unit_Patgb_XA180 #19662 → Company_Patgb_XA180 #52424, Unit_SKOT2 #19798 → Company_SKOT2 #53080, Unit_SKOT2A #19799 → Company_SKOT2A #53084, Unit_SKOT2AM #19800 → Company_SKOT2AM #53088, Unit_SKOT2AP_POL #19801 → Company_SKOT2AP_POL #53092, Unit_SPW80 #19810 → Company_SPW80 #53133, Unit_SPW_60PB #19821 → Company_SPW_60PB #53177, Unit_SPW_70 #19822 → Company_SPW_70 #53181, Unit_Sisu_XA180 #19860 → Company_Sisu_XA180 #53373, Unit_TAB71 #19985 → Company_TAB71 #54021, Unit_Tpz_Fuchs #20013 → Company_Tpz_Fuchs #54140, Unit_Tpz_Fuchs_MILAN #20014 → Company_Tpz_Fuchs_MILAN #54144, Unit_V150_MG #20122 → Company_V150_MG #54664, Unit_VAB #20123 → Company_VAB #54668, Unit_VAB_T20_13 #20127 → Company_VAB_T20_13 #54684, Unit_WZ551 #20160 → Company_WZ551 #54835, Unit_XA180 #20168 → Company_XA180 #54873, Unit_XA180_Musti #20171 → Company_XA180_Musti #54885, Unit_XA185X #20173 → Company_XA185X #54894, Unit_XA185_KRKK #20174 → Company_XA185_KRKK #54899, Unit_cz_SKOT2A #20228 → Company_cz_SKOT2A #55124, Unit_cz_SKOT2AM #20229 → Company_cz_SKOT2AM #55128

#### MT8 两栖履带（84）

Unit_AMX_10_P #18666 → Company_AMX_10_P #47528, Unit_BMD1P_URSS #18745 → Company_BMD1P_URSS #47911, Unit_BMD1_URSS #18746 → Company_BMD1_URSS #47915, Unit_BMD2_URSS #18748 → Company_BMD2_URSS #47923, Unit_BMD3 #18749 → Company_BMD3 #47927, Unit_BMP1 #18750 → Company_BMP1 #47931, Unit_BMP1P #18753 → Company_BMP1P #47944, Unit_BMP1_Fin #18755 → Company_BMP1_Fin #47954, Unit_BMP1_SP1 #18756 → Company_BMP1_SP1 #47958, Unit_BMP1_SP2_RDA #18757 → Company_BMP1_SP2_RDA #47962, Unit_BMP2 #18761 → Company_BMP2 #47980, Unit_BMP2_Fin #18764 → Company_BMP2_Fin #47993, Unit_BMP2_No_missile #18762 → Company_BMP2_No_missile #47985, Unit_BMP2_obr_1986 #18765 → Company_BMP2_obr_1986 #47997, Unit_BMP3 #18766 → Company_BMP3 #48001, Unit_BMP_1_NK #18768 → Company_BMP_1_NK #48011, Unit_BTR_50 #18821 → Company_BTR_50 #48249, Unit_BTR_50PK_NK #18822 → Company_BTR_50PK_NK #48253, Unit_BTR_D #18827 → Company_BTR_D #48273, Unit_BTR_RD_Robot #18828 → Company_BTR_RD_Robot #48277, Unit_BTR_ZD_Skrezhet #18829 → Company_BTR_ZD_Skrezhet #48282, Unit_BVP1 #18830 → Company_BVP1 #48288, Unit_BVP1P #18832 → Company_BVP1P #48296, Unit_BVP2 #18833 → Company_BVP2 #48300, Unit_BVP2_vz86 #18834 → Company_BVP2_vz86 #48304, Unit_BVP_M80A #18835 → Company_BVP_M80A #48308, Unit_BVP_M80A1_Vidra #18836 → Company_BVP_M80A1_Vidra #48314, Unit_BVP_M96_Vidra #18837 → Company_BVP_M96_Vidra #48321, Unit_BWP1 #18838 → Company_BWP1 #48327, Unit_BWP2 #18839 → Company_BWP2 #48331, Unit_Bardelas #18842 → Company_Bardelas #48343, Unit_Barge_PACT #20260 → Company_Barge_PACT #55256, Unit_FV4333_Stormer_UK #19009 → Company_FV4333_Stormer_UK #49200, Unit_K200_ROK #19173 → Company_K200_ROK #50045, Unit_K63_NK #19178 → Company_K63_NK #50068, Unit_KM113A1_ROK #19189 → Company_KM113A1_ROK #50118, Unit_LVT4_NL #19259 → Company_LVT4_NL #50464, Unit_LVTP_7 #19261 → Company_LVTP_7 #50474, Unit_LVTP_7A1 #19262 → Company_LVTP_7A1 #50478, Unit_LVTP_7_ITA #19263 → Company_LVTP_7_ITA #50483, Unit_LVTP_7_ROK #19264 → Company_LVTP_7_ROK #50487, Unit_LVT_4_ROK #19265 → Company_LVT_4_ROK #50491, Unit_M113 #19340 → Company_M113 #50863, Unit_M113A1_3030_ANZ #19341 → Company_M113A1_3030_ANZ #50867, Unit_M113A1_3050_ANZ #19342 → Company_M113A1_3050_ANZ #50871, Unit_M113A1_Dragon #19344 → Company_M113A1_Dragon #50880, Unit_M113A1_ITA #19346 → Company_M113A1_ITA #50890, Unit_M113A1_LRV_ANZ #19347 → Company_M113A1_LRV_ANZ #50894, Unit_M113A1_NL #19349 → Company_M113A1_NL #50904, Unit_M113A1_minigun #19351 → Company_M113A1_minigun #50912, Unit_M113A2 #19352 → Company_M113A2 #50916, Unit_M113GA1 #19356 → Company_M113GA1 #50934, Unit_M113_ACAV #19358 → Company_M113_ACAV #50942, Unit_MTLB #19505 → Company_MTLB #51623, Unit_MTLB_23M_Krak #19507 → Company_MTLB_23M_Krak #51630, Unit_MTLB_RDA #19509 → Company_MTLB_RDA #51639, Unit_OT62_TOPAS #19588 → Company_OT62_TOPAS #52061, Unit_OT62_TOPAS_2A #19589 → Company_OT62_TOPAS_2A #52065, Unit_OT62_TOPAS_2AP #19590 → Company_OT62_TOPAS_2AP #52069, Unit_OT62_Vydra_I #19591 → Company_OT62_Vydra_I #52073, Unit_OT62_Vydra_II #19592 → Company_OT62_Vydra_II #52077, Unit_PBV_302A #19617 → Company_PBV_302A #52191, Unit_Promet #19672 → Company_Promet #52471, Unit_ROK_KAFV_25 #19713 → Company_ROK_KAFV_25 #52679, Unit_ROK_KAFV_4050 #19714 → Company_ROK_KAFV_4050 #52683, Unit_SPW_50PK #19818 → Company_SPW_50PK #53165, Unit_SPZ_BMP_1PC #19824 → Company_SPZ_BMP_1PC #53189, Unit_SPZ_BMP_2 #19825 → Company_SPZ_BMP_2 #53193, Unit_Type_531C_CHI #20022 → Company_Type_531C_CHI #54179, Unit_Type_63_A531_CHI #20037 → Company_Type_63_A531_CHI #54251, Unit_Type_73_APC_JAP #20044 → Company_Type_73_APC_JAP #54283, Unit_Type_77_CHI #20055 → Company_Type_77_CHI #54337, Unit_VCC1_ITA #20132 → Company_VCC1_ITA #54706, Unit_VTT_323_Malyutka_NK #20146 → Company_VTT_323_Malyutka_NK #54766, Unit_VTT_323_NK #20147 → Company_VTT_323_NK #54770, Unit_VTT_323_Strela_NK #20148 → Company_VTT_323_Strela_NK #54774, Unit_YPR765_25_NL #20184 → Company_YPR765_25_NL #54939, Unit_YPR765_50_NL #20185 → Company_YPR765_50_NL #54943, Unit_ZSD_89_II_CHI #20195 → Company_ZSD_89_II_CHI #54983, Unit_can_M113A2 #20213 → Company_can_M113A2 #55066, Unit_cz_OT62_TOPAS #20225 → Company_cz_OT62_TOPAS #55113, Unit_cz_OT62_TOPAS_2A #20226 → Company_cz_OT62_TOPAS_2A #55117, Unit_dan_M113A1 #20236 → Company_dan_M113A1 #55158, Unit_nor_M113A1 #20243 → Company_nor_M113A1 #55186


### A.2 #89634 / selector #74033 / LoadRadius 11440.0（2 家）

Unit_LCM_8 #20269 → Company_LCM_8 #55384, Unit_Type_068_Yuqing #20290 → Company_Type_068_Yuqing #55562

---

## 审计补录 · JSON 外部来源 URL（2026-12-22）

以下来源原文已在 JSON 的 `sources` 中，为同步完整来源列表补入：

- https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets（历史 cheat sheet：'CompanyUnit > CompanyDescriptor > Modules create TransporterCompany' + 'Label > IsTransporter = True'；它的数字 ID 已过期：53756 现为 TTurretTwoAxisDescriptor）
