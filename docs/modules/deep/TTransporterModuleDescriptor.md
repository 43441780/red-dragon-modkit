# TTransporterModuleDescriptor · 运输表（运载方模块 · 深度档案）

> 状态：**needs_test**（3 实例 / 5 声明属性 / 3 个共享 selector / 287 单位覆盖 / 全部字段值 = 本轮全库重算，确定；`WreckUnload*` 的精确量纲与实机效果 = 未测）
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544；375 类 / 126,019 对象 / 2,204 个 `TUniteAuSolDescriptor`），本轮回库重算。
> 标本：`Unit_AMX13_VTT #18664`（地面车）、`Unit_AB204B_NL #20301`（直升机）、`Unit_Barge_OTAN #20259`（登陆艇）。
> 机器可读版：[TTransporterModuleDescriptor.json](../../../data/modules/deep/TTransporterModuleDescriptor.json) · 作者 deep-transporter · 2026-12-21

## 0. 一句话结论

**`TTransporterModuleDescriptor` 是“运载方（carrier）”的模块表：`Categories` 声明它能装哪一类货物（全库只有 `infanterie` / `barge` 两种词），三个可选的 `WreckUnload*` 是载具被毁、乘员从残骸卸出时的额外物理/压制/眩晕伤害。** 3 个共享实例经 3 个共享 `TModuleSelector` 覆盖 **287 个 `TUniteAuSolDescriptor`**：**211 辆地面车**（#34680，`['infanterie']`）、**72 架直升机**（#43760，`['infanterie']`，**唯一**写了 WreckUnload*）、**4 艘登陆艇/驳船**（#43379，`['barge']`）。

| 问题 | 答案 |
|---|---|
| 挂在哪个槽 | `TUniteAuSolDescriptor.Modules['Transporter']` → **TModuleSelector** → Default → 本类描述符（**不是直挂**） |
| 覆盖 | 287 / 2,204 个 `TUniteAuSolDescriptor` = 13.0%；`TUniteDescriptor` 0 个 |
| 能装谁 | `Categories` 与货物 `TTransportable.Categories` 同词表相交：`infanterie` → 372 个步兵；`barge` → 1,627 个单位（372 步兵 + 1,255 非步兵） |
| 三个实例 | #34680（211 单位）· #43760（72 单位）· #43379（4 单位）——**全是共享模板** |
| 残骸加成 | 仅 #43760：Physical=12.0、Suppress=1.0、Stun=500.0；其余 2 个**未写**（不是显式 0） |
| 容量/载员/油料 | **本类没有**（5 个声明属性里没有）；TTransportable 也没有 |
| 部署白名单 | **不在本类**；在货物 `TTransportable.TransportListAvailableForSpawn`（932 条边 / 189 个运输单位） |
| T-34 | **没有 Transporter 槽**；T-34 是 cargo（直挂 Transportable #21209），不是 carrier |

## 1. 它做什么、在单位里的位置

`TUniteAuSolDescriptor.Modules` 是 `MapList<TableString → ObjectReference>`。本类的入口链是：

```text
Unit_AMX13_VTT #18664  (TUniteAuSolDescriptor; Factory 8; UnitMovingType 5)
└─ Modules['Transporter']（0 基第 19 项）→ TModuleSelector #21141
     ControllerName = "TransporterController"
     Selection      = [ #34410 ] → Condition #47305 = OR(#47302: ParamId=11→1, #47303: ParamId=11→2)
                                    （filter #34410 没有 Descriptor）
     Default        → TTransporterModuleDescriptor #34680
          ControllerName = "TransporterController"
          Categories      = ["infanterie"]              ← 只写了 2/5 个属性
```

- **不是直挂**：货物侧的 `Transportable` 是直挂（T-34 `Modules[18]` 直接是 `#21209`），而本类 287/287 都隔着 `TModuleSelector`。`Default` 的引用是本类全部的直接入边（3 条）；这 3 个 selector 又分别被 211 / 4 / 72 个单位的 `Modules['Transporter']` 引用。无其它类/字段引用本类。
- **做两件事**：
  1. **兼容类别**：`Categories` 是字符串表（3/3 长度 1），与货物 `TTransportable.Categories` 共用词表——`infanterie`（283 个运载单位）与 372 个步兵货物相交；`barge`（4 个登陆艇单位）与 1,627 个含 `barge` 的货物相交。全库只有这两个 token；没有第三种，也没有运载方同时写两个。数据上原版 932 条白名单边的运载方类别 100% 与货物类别相交（0 反例），但“只看类别是否就够运行时装载”仍未实机（T-TR3）。
  2. **残骸卸载加成**：`WreckUnloadPhysicalDamageBonus` / `...Suppress...` / `...Stun...`（Float32）只写在 #43760（72 个运输直升机单位共享）。社区原文（WGRD-Mod-Toolkit `units.md`）：
     > Carrier-destruction bonuses (`WreckUnloadPhysicalDamageBonus`, `WreckUnloadStunDamageBonus`, `WreckUnloadSuppressDamageBonus`) — Extra passenger damage when the carrier is destroyed.
     
     TK3600 的 cheat sheet 也写“heli transport, extra damage to inf if dead”。RTTI 里存在 `TIAUnloadTransportableFromTransporterWreckMessage`（以及它的异步 message helper/buffer）——一条“从运载方残骸卸出可运单位”的消息。**即在载具被摧毁后、对从残骸被卸出/幸存的乘员生效，不是正常 Unload 下车伤害，不是对敌爆炸（那是 DeathExplosionAmmo/弹药），也不是伤害敌人。**
- **它不是**：容量/人数/油料表；`TTransportableModuleDescriptor`（“我被运”，在货物侧）；`TTransporterCompanyModuleDescriptor`（公司侧，2 实例的 LoadRadius）；也不是 `TModernWarfareDamageModuleDescriptor.Transporter` 那个字符串字段。槽键是 `Transporter`（id 6022），控制器名是 `TransporterController`（id 10488），两者不是一回事。

### 1.1 本轮新查的引擎侧静态证据（只读，未启动游戏）

| 项目 | 结果 |
|---|---|
| RTTI 类名 | `TTransporterModule@IA@Eugen@@`（re_rtti.txt:9122）、`TTransporterModuleDescriptor@IA@Eugen@@`（9125）、`TTransporterCompanyModuleDescriptor`（9126）、`TTransporterCompanyModule`（9127）；`TCommonGameplayUnitModuleIATo3D<VModernWarfareUnitLogicTransporterModuleData>`（9132）、`TModernWarfareUnitLogicTransporterModuleData`（14039） |
| 残骸卸载消息 | `TIAUnloadTransportableFromTransporterWreckMessage@IA@Eugen@@`（re_rtti.txt:7151 / 7174 的 debug helper / async buffer 实例化） |
| 字段偏移（反射注册 `0xd923b0`） | `Categories`→对象 **+0x18**（`0xd923bb`）；`WreckUnloadPhysicalDamageBonus`→**+0x28**（0xd923d0）；`WreckUnloadSuppressDamageBonus`→**+0x2c**（0xd923e9）；`WreckUnloadStunDamageBonus`→**+0x30**（0xd92402）。helper `0x544860` 把 `[ebp+0x10]-[ebp+0xc]` 存为对象 +0xc 的字段偏移（所以那些 push 值是 member offset）。析构 0xd8b880 释放 0x34 字节，与最后字段 +0x30 相符。 |
| 运行期对象 | `TTransporterModule` vtable 0x19cd00c；工厂 `0xd8e320`（该描述符 vtable 的 slot）`new 0x20` 后经 `0xb05f60` 把描述符 this 存到 **[module+4]**。`TTransporterModuleDescriptor` vtable 0x19ccfbc（RTTI COL 0x1bcf778，TD 0x1effa70）。 |
| 消费者调用链 | `TModernWarfareDamageModule` 的 class vtable 0x19c43a4 的方法 `0xc98890 / 0xc98fb0 / 0xc98ea0` 都在 **0xc99603** 调 `0xd93b50`；`0xd93b50` = `mov eax,[ecx+4]; fld dword ptr [eax+0x28]; ret` → 若 ecx 是 `TTransporterModule`，即读其描述符的 **WreckUnloadPhysicalDamageBonus**。随后 `call 0xc02990` 并 `fmul` 该值（0xc99603–0xc99615）。 |

**判读**：这给出了此前只凭字段名的“WreckUnload* 是毁车乘员伤害”的**代码层静态旁证**：`TModernWarfareDamageModule` 的 vtable 方法调用的 getter 0xd93b50 读 `[ecx+4]+0x28`，与“TTransporterModule 的描述符 +0x28 = WreckUnloadPhysicalDamageBonus”相符；但 getter 究竟隶属哪个类尚未动态确认（同在 0xd92–0xd94 代码段、构造存 +4 的布局是推断依据）。**它不是实机**：还没证明“12.0 是平添 12 点 / 乘数 / 上限”，也没定位到 Stun/Suppress 的读取点，更没证明具体公式。旧 `TModernWarfareDamageModuleDescriptor` 深档中“推测 Damage 模块用它查到 Transporter 槽以结算 WreckUnload*；未在代码层证实”这句话，本轮只对 **物理字段** 补上了静态读取链。

## 2. 全库普查（回库重算）

### 2.1 三个实例的全部值

类 `TTransporterModuleDescriptor`（class index 117）的 5 个声明属性：`ControllerName`、`Categories`、`WreckUnloadPhysicalDamageBonus`、`WreckUnloadSuppressDamageBonus`、`WreckUnloadStunDamageBonus`。3 个对象都**没有 ClassNameForDebug/短名**；全部被至少一个 selector 引用（无孤儿）。

| 描述符 | selector | Categories | WreckUnload*（Physical / Suppress / Stun） | 覆盖 | Factory | 移动类型 | 槽位 index（0 基） |
|---|---|---|---|---|---|---|---|
| **#34680** | #21141 | `["infanterie"]` | 未写（只写 2 个属性） | **211** | 8×211 | 2×24, 3×27, 5×37, 7×40, 8×83 | 19×183, 18×28 |
| **#43760** | #30862 | `["infanterie"]` | **12.0 / 1.0 / 500.0**（写满 5 个属性） | **72** | 11×72 | 6×72 | 18×70, 17×2 |
| **#43379** | #30472 | `["barge"]` | 未写（只写 2 个属性） | **4** | 12×4 | 7×1, 8×1, 9×2 | 16×2, 17×2 |

- **#34680（211 辆地面车，73.5%）**：Factory 8 全部。例：`Unit_AMX13_VTT #18664`、`Unit_BMP1 #18750`、`Unit_M113 #19340`、`Unit_M621_Truck #19457`、`Unit_OT_810_APC #19598`、`Unit_Amfibiebil_TRANS #18730`。23 国（URSS 22、POL 14、US 14、RDA 13、TCH 12、UK 11、NK 11、ISR 10、FIN 9、YUG 9、RFA 9 …）。**没有 WreckUnload***。
- **#43760（72 架运输直升机，25.1%）**：Factory 11 全部、UnitMovingType=6 全部。例：`Unit_AB204B_NL #20301`、`Unit_AS565_Panther_FR #20326`、`Unit_CH47_Chinook #20358`、`Unit_MI_24D #20437`、`Unit_UH60A_Black_Hawk #20533`、`Unit_Z9_CHI #20551`。23 国。**唯一写了 WreckUnload* 的模板：Physical=12.0、Suppress=1.0、Stun=500.0**。
- **#43379（4 艘登陆艇/驳船，1.4%）**：`Unit_Barge_OTAN #20259`（MT7, US, index16）、`Unit_Barge_PACT #20260`（MT8, URSS, index16）、`Unit_LCM_8 #20269`（MT9, US, index17）、`Unit_Type_068_Yuqing #20290`（MT9, CHI, index17）；Factory 12。**没有 WreckUnload***。

> 完整 287 个单位名单（`ClassNameForDebug` + object id）见文末附录 A；机器可读的 `unit_ids/unit_names` 在 JSON 的 `instances[]` 中。**注意：3 个实例都没有 `ClassNameForDebug`**，按 id 认（`#34680` / `#43760` / `#43379`）。

### 2.2 selector 链（入边侧）

| selector | ControllerName | Selection | Default | 被多少单位的 `Modules['Transporter']` 引用 |
|---|---|---|---|---:|
| #21141 | `TransporterController` | `[#34410]` | #34680 | 211 |
| #30472 | `TransporterController` | `[#34410]` | #43379 | 4 |
| #30862 | `TransporterController` | `[#34410]` | #43760 | 72 |

- 3 个 selector 都只写了 `ControllerName / Selection / Default` 三个属性（没有 `_ShortDatabaseName` / `InitStage`）。3/3 的 ControllerName 与描述符一致。
- 3 个 selector 的 `Selection` 都是 **共享 filter #34410**：它只有 `Condition = #47305`，**没有 `Descriptor`**。`#47305` 是 `TModuleSelectorCondition_OR(A=#47302, B=#47303)`；`#47302` = `ParamEquals_Integer(ParamId=11, ParamValue=1)`，`#47303` 同 ParamId=11 值 2。按原版惯例 filter 无 Descriptor 时不覆盖 Default；但 ParamId 11 的 1/2 语义全库未解，未实机。
- `#34410` 被 **3,741 / 10,918 个 selector** 引用（其全部入边）；Transporter 三个只占 3 条。`#47305/#47302/#47303` 也共享。**这 4 个对象只读，改条件要 clone filter + condition。**
- 全库 `ControllerName='TransporterController'` 的 selector 恰好这 3 个。**直接入边**：全库 126,019 个对象递归扫描 → 指向 3 个描述符的 ObjectReference 只有 `TModuleSelector.Default` 这 3 条，没有其它路径。

### 2.3 覆盖：287 个单位

- **287 = 211 + 72 + 4**，全部是 `TUniteAuSolDescriptor`（287 / 2,204 = **13.02%**）；`TUniteDescriptor` **0**、`TUniteDescriptorBarycentre` **0**。
- 每单位**恰好一个** `Transporter` 键（无重复）；值 100% 是 `TModuleSelector`、Default 落到这 3 个描述符之一。无“Transporter 直挂描述符”的原版样本。
- 槽位 index（0 基）分布：**#34680 是 19×183 / 18×28；#43760 是 18×70 / 17×2；#43379 是 16×2 / 17×2** → 按 key 找，别按固定下标。
- 合计 UnitMovingType：2×24、3×27、5×37、6×72、7×41、8×84、9×2（共 287）。
- **运输车自己也常是 cargo**：287 个里 **211 个（全部地面车）自己有 `TTransportable ['barge']`**（可被登陆艇装）；72 直升机和 4 登陆艇没有 `TTransportable`；372 个步兵里没有任何 Transporter。→ 地面运输车可进入“车辆上登陆艇”的链条，直升机/登陆艇不进入。
- 相关集合等式（和本类 287 集合同为 287，差集 0/0）：`TModernWarfareDamageModuleDescriptor.Transporter='Transporter'` 的 33 个 Damage 模块覆盖 287 单位；287 家 `TUniteDescriptor` 公司有 `Label.IsTransporter=True`（286 个不同 Label 对象，1 个共享了 2 家）；287 家公司有 `Modules['TransporterCompany']`（selector 59376×285→#81457，74033×2→#89634）。

### 2.4 共享

- **3 个描述符全共享、无私有**：#34680 → 211 单位；#43760 → 72；#43379 → 4。3 个 selector 也被同样数量的单位共享。
- **没有“这个单位专属 Transporter 描述符”**：原版 287/287 全部走共享模板。要改任何字段都先 clone（selector 和 descriptor 各一份）。
- 共享的 selector/filter/etc：3 selector；filter #34410（3,741 selectors）；condition #47305/#47302/#47303（全库共享）。

## 3. 五个声明属性逐列

### 3.1 `ControllerName` — TableString（3/3）

- **含义**：控制器分派名；引擎据此创建运行期 `TTransporterModule`。**不是** `Modules` 的槽键 `Transporter`（TableString 6022），也不是公司侧的 `TransporterCompanyController`，也不是 Damage 模块里的 `'Transporter'` 字符串。
- **典型**：3/3 = `TransporterController`（TableString 10488），无第二值；与 selector.ControllerName 3/3 一致。
- **改法**：原样保留。写成别的字符串 NDF schema 不会因值域报错，但运行期可能找不到实现（未测）。

### 3.2 `Categories` — List\<TableString\>（3/3；长度 1）

- **含义**：本运载方兼容的**货物类别**（与货物 `TTransportableModuleDescriptor.Categories` 共用词表；全库只有 `infanterie`、`barge` 两个 token）。**不是容量/重量/人数**。
- **典型**：`#34680` = `["infanterie"]`（211 单位）；`#43760` = `["infanterie"]`（72）；`#43379` = `["barge"]`（4）。3/3 长度 1；无 `["infanterie","barge"]` 运载方样本、无空表。`infanterie` 可与 372 个步兵货物（全部是 `["infanterie","barge"]`）相交；`barge` 可与 1,627 个含 `barge` 的货物相交。
- **改法/坑**：先 clone。`infanterie` 是法语拼写（不是 infantry），大小写敏感；`barge` 不是复数。**只改 Categories 不会自动把运输方放进部署 UI 白名单**——那在各货物的 `TTransportable.TransportListAvailableForSpawn`（填运输**单位** id）。全库无合并类别运载方样本，`["infanterie","barge"]` 能否双装未测。

### 3.3 `WreckUnloadPhysicalDamageBonus` — Float32（1/3）

- **含义**：载具被摧毁后，乘员从残骸被卸出/幸存时的**额外物理伤害**。Toolkit：*Extra passenger damage when the carrier is destroyed*；TK3600：*heli transport, extra damage to inf if dead*。不是对敌爆炸（那是 `DeathExplosionAmmo`/弹药），也不是正常下车伤害。本轮静态：反射把本字段注册在 **+0x28**；`TModernWarfareDamageModule` vtable 方法（0xc98890/0xc98fb0/0xc98ea0）在 0xc99603 调 getter 0xd93b50（`[TTransporterModule+4]`→+0x28），随后 `fmul`。→ 静态旁证（getter 归属为推断）；没实机。
- **典型**：仅 **#43760 = 12.0**（72 单位共享）；#34680/#43379 **未写**（缺省，不是显式 0）。参考：Factory 6 的 294 个步兵 `MaxDamages` 为 2/5/10/15。12.0 量级偏大，但“平添 12 点”还是乘数/上限未测。
- **改法**：先 clone **selector #30862 + descriptor #43760** 再改。不要原地改 #43760。复制到地面模板 = T-TR4 未测。不要把它和货物侧 `SuppressDamageRatioIfTransporterKilled`（0.75 的压制比例）混淆。

### 3.4 `WreckUnloadSuppressDamageBonus` — Float32（1/3）

- **含义**：载具被毁后乘员额外受的**压制（suppression）**加成。只写 #43760。社区只有总括“Extra passenger damage”；1.0 的单位/量纲未知。相邻但不等同：货物侧 `SuppressDamageRatioIfTransporterKilled=0.75`，ResidentMario 数据字典说它是压制上限（常见 800）的比例 → 约 600 点。
- **典型**：仅 **#43760 = 1.0**；其余 2 个未写。
- **改法**：先 clone。用 T-TR2/T-TR9 只改这一项，看乘员压制条以判定 1.0 是比例还是绝对点、与 0.75 如何组合。不要写成 75/0.75，也不要擅自凑 1.75。

### 3.5 `WreckUnloadStunDamageBonus` — Float32（1/3）

- **含义**：载具被毁后乘员额外受的**眩晕（stun）**伤害。只写 #43760。若按直接加点：Factory 6 步兵 294/294 的 `StunDamagesToGetStunned=300`，500 足以超过阈值（未实机）。
- **典型**：仅 **#43760 = 500.0**；其余 2 个未写。
- **改法**：先 clone；T-TR2 单独清零看是否仍眩晕。类声明顺序是 Physical → Suppress → Stun（+0x28/+0x2c/+0x30）——schema_reference/UNIT_SCHEMA 的列出顺序不同，**按字段名认**。

> 三条 WreckUnload 字段的共同底线：**社区只有一句“Extra passenger damage when the carrier is destroyed”，明确量纲/公式未知；静态只定位到物理字段被 Damage 模块读取。不要把它们当已验证数值。**

## 4. 与 TTransportable 的配对 / 兼容矩阵

货物侧 `TTransportableModuleDescriptor`（290 对象）的 `Categories` 集合：

| TTransportable.Categories | 描述符数 | 单位数 | 组成 |
|---|---:|---:|---|
| `["infanterie","barge"]` | 271 | 372 | 全部 UnitMovingType=1 步兵 |
| `["barge"]` | 19 | 1,255 | 非步兵：MT2 49 / MT3 293 / MT5 516 / MT7 141 / MT8 256 |

| 运载方 Categories | 运载方实例 → 单位数 | 能匹配的货物（类别含该 token） |
|---|---|---:|
| `infanterie` | #34680（211）+ #43760（72）= **283 单位** | 372（全部步兵，`["infanterie","barge"]`） |
| `barge` | #43379（4 单位） | 1,627（372 步兵 + 1,255 非步兵，全部含 barge） |

- **词表共用但语义不同**：运载方 `Categories` 是“我能装什么类别”；货物 `Categories` 是“我属于什么可运类别”。两边取值相同不等于一一对应；`infanterie` 有 283 个运载单位 vs 372 个货物单位；`barge` 4 vs 1,627。
- **部署白名单在货物侧**：`TTransportable.TransportListAvailableForSpawn` — 281/290 描述符有，**932 条描述符级边、189 个不同目标单位**（Factory 8:135 / 11:52 / 12:2）。189/189 目标都属于本类 287 个运载方，932/932 的类别相交（0 反例）。按单位计是 1,881 条引用（1,627 个单位共享 290 个 TTransportable 对象）。
- 哪些运输方进过白名单：189 / 287；**98 个从未进过**。四个登陆艇中只有 `Unit_LCM_8 #20269`（387 个 cargo 单位列表）与 `Unit_Type_068_Yuqing #20290`（268 个）出现；`Unit_Barge_OTAN #20259` / `Unit_Barge_PACT #20260` 在**任何**白名单里都没有。其余 285 个地面/直升机运输方出现在白名单中的共 187 个。
- 单位级：372 个步兵货物里 362 个有白名单命中、10 个没有；1,255 个非步兵货物里 655 个有、600 个没有。**白名单不是运行期兼容本身**（它是部署选项），也不是本类字段；TTransportable 深档的 TT-T4 还没跑。

## 5. 怎么用 / 怎么改

### 5.1 读链 / 选模板

1. 在 `/unit` 或 `ndf_explore.py` 里找 `Modules['Transporter']`（**按 key，不按下标**）→ 得到 TModuleSelector → 看 `Default`。
2. 选模板：
   - **地面运输车/IFV/APC/卡车** → `#34680` + selector `#21141`（211 单位，无 Wreck 字段）。
   - **运输直升机** → `#43760` + selector `#30862`（72 单位，唯一带 WreckUnload*）。
   - **登陆艇/驳船** → `#43379` + selector `#30472`（4 单位，`['barge']`）。
3. T-34_85M #19914 **没有** Transporter 槽；它只有 cargo 侧 `Transportable #21209`。

### 5.2 改一个已有运载方（必须连 selector 一起克隆）

```text
1) new_selector  = clone(原 selector，如 #21141)
2) new_descriptor = clone(Default，如 #34680)
3) new_selector.Default = new_descriptor
4) 改 new_descriptor.Categories / WreckUnload* ...（只写你要的字段）
5) unit.Modules['Transporter'] = new_selector
```

- 只 clone 描述符不够：selector 的 Default 仍指旧对象；只改 selector 而不 clone 会让 211/72/4 个单位一起变（#34680 211；#43760 72；#43379 4）。
- 3 个 selector 也是共享对象；#21141 被 211 个单位、#30472 被 4 个、#30862 被 72 个引用。**都要 clone**。
- 条件链只读：`#34410`（3,741 selector 共用）→ `#47305` → `#47302` / `#47303`。要改条件必须 clone filter 与 condition，并用新 selector.Selection 指过去。
- **当前 `core/unit_editor.py` 的 `data/editor/project.json` 里没有 TModuleSelector 类对象**（link 只建扁平 `controller/default`；TModuleSelector 深档 §6.2）。所以现在 `/unit` 的“添加模块”不替你补 selector；要得到原版结构（或未来导出 NDF）需按深档手动维护 selector 层，不要假想 `link Unit ...` 会自动产生 `Selection=[#34410]`。

### 5.3 改字段与配套改动

- **Categories**：只填 `["infanterie"]` 或 `["barge"]`（原版均长度 1）。原版没有 `["infanterie","barge"]` 运载方；组合是未测（T-TR6）。
- **给某货物增加“部署可选这台运输车”**：改的是该货物的 `TTransportable.TransportListAvailableForSpawn`，值填运输**单位**的 `TUniteAuSolDescriptor` 引用（示例：`#20269 Unit_LCM_8`），**不是**本描述符（34680/43760/43379）也不是 selector。类别还必须相交。只改本类 Categories 不会自动出现在部署选项里。
- **WreckUnload***：只 #43760 有；改数值先 clone selector+descriptor（T-TR2）。把 3 项加到地面模板（T-TR4）或 barge 是实验，不要在原版共享对象上做。
- **验证**：`python core\unit_editor.py check`（errors=0）；`python core\ndf_explore.py object Unit_AMX13_VTT --depth 1`；`python core\ndf_explore.py class-objs TTransporterModuleDescriptor`。
- 当前编辑器是“设计副本”，没有 NDF 导出路径；上述是对象层面的改法，实装仍需 lead 的测试/导出流程。

### 5.4 新造一台运载方（原版 287 家都有的全套）

| 侧 | 需要的对象/字段 | 原版数据 |
|---|---|---|
| 单位模块 | `Modules['Transporter']` → selector → 本类 descriptor | 287 单位（211/72/4） |
| 公司模块 | `Company.Modules['TransporterCompany']` → `TTransporterCompanyModuleDescriptor` | 287 家公司；2 个实例 #81457 `LoadRadius=5720`（285 家）、#89634 `LoadRadius=11440`（2 家） |
| 公司 Label | `TWargameLabelModuleDescriptor.IsTransporter = True` | 287 家公司；286 个 Label 对象（1 个共享 2 家） |
| 单位 Damage | `TModernWarfareDamageModuleDescriptor.Transporter = "Transporter"` | 33 个 Damage 模块 → 287 单位，集合与 Transporter 槽完全相等（因果未证，建议照抄） |
| 残骸 | `TModernWarfareCadavreModuleDescriptor.ModulesToSteal` 含 `'Transporter'`（车/直/固模板） | 原版字符串表；是否必需未证 |

TK3600 的 cheat sheet 也写“create transporter module …; CompanyUnit > CompanyDescriptor > Modules create TransporterCompany; Label > IsTransporter = True”，可作历史旁证；**但它给的 selector 号是旧版本的，在 131544 已不是本类**（18863=Unit_CAN_85_PPLI；27329=TTransportable 对象；27675=WeaponManager selector）。当前本类 selector 只有 21141 / 30472 / 30862。

## 6. 坑（按风险排序）

1. **共享先 clone**：三个描述符与三个 selector 全部共享（211/72/4）。原地改 = 全模板一起变；只 clone 描述符 = selector 还指旧对象。必须“clone selector → clone descriptor → 改 Default → 改单位引用”。
2. **不是直挂**：`Modules['Transporter']` 的值是 `TModuleSelector`，3/3 descriptor 都靠 `Default` 被引用。不要仿照 Transportable 直接挂描述符。
3. **槽位不是固定 index**：287 单位里在 16–19 之间变（#34680 18/19、#43760 17/18、#43379 16/17）。按 key `Transporter` 找。
4. **Categories 词表只有两个**：`infanterie`（法语拼写，不是 infantry）/ `barge`；3/3 长度 1。写错不会在 schema 层报错，但匹配不上。没有运载方合并类别样本。
5. **只改 Categories 不给部署白名单**：部署具体运输载具在货物 `TTransportable.TransportListAvailableForSpawn`（281/290 描述符，932 条边，189 个目标单位）。本类没有任何白名单字段。
6. **没有容量/人数/油料字段**：本类 5 个属性里没有；别把 `LoadRadius`、`Categories`、或 `MaxPacks` 当容量。
7. **WreckUnload 只对“载具被毁、乘员从残骸卸出/幸存”的乘员**：不是正常 Unload 下车；不是对敌爆炸（DeathExplosionAmmo 是另一件事）；不是伤害敌人。
8. **只有 #43760 有 WreckUnload***：Ground #34680、barge #43379 都没有；2/3 是缺省（不是 0）。不要为了“统一”给它们补。
9. **量纲未证**：Physical=12.0、Suppress=1.0、Stun=500.0 具体是平添/比例/乘数/上限未知；静态只验证了物理字段的读取链。**不要把 12 / 1.0 / 500 当已验证伤害。**
10. **缺省 ≠ 显式 0**：未写三个字段的两个模板，运行时默认值（0 或无额外）未测。
11. **共享 filter 只读**：#34410 被 3,741/10,918 selector 引用；改它=全局事故。条件 #47305/#47302/#47303 同样共享。要改条件请 clone filter+condition。
12. **ParamId 11 的 1/2 语义未知**；三个 selector 都挂同一个 OR(11=1,11=2) 无 Descriptor filter。不要把它当“军械库/战场”或“等级”。
13. **旧教程 ID 已过期**：TK3600 的 18863 / 27329 / 27675 在 131544 是别的对象（见 §5.4）。本类 selector 只有 21141 / 30472 / 30862。
14. **ControllerName ≠ 槽键 ≠ 公司控制器 ≠ Damage 字符串**：`TransporterController`（10488）、`Transporter`（6022）、`TransporterCompanyController`、`Transporter`（Damage 字段）四者不同。不要互换。
15. **新造单位要三件套**：光加本类不够；原版 287 家都同时有 TransporterCompany、Label.IsTransporter、Damage.Transporter='Transporter'（还有 Cadavre.ModulesToSteal 的 'Transporter'）。因果未测，但照模板补是 safer。
16. **当前编辑器没有 selector 对象**：`unit_editor.link` 只扁平写 `controller/default`；不要以为 link 后就有原版 `Selection` 条件。当前 project.json 没有 TModuleSelector（TModuleSelector 深档 §6.2）。
17. **两艘大 Barge 不在任何 cargo 白名单**：`Unit_Barge_OTAN #20259` / `Unit_Barge_PACT #20260` 0 条；原版白名单只出现 LCM_8（387 个 cargo 单位）与 Yuqing（268）。它们怎么用未测，别“补全”。

## 7. 证据（全部可回库复算）

1. **类与对象**：`TTransporterModuleDescriptor` class index 117；3 个对象 `#34680/#43379/#43760`；5 个声明属性。3/3 ControllerName=`TransporterController`、Categories（List\<TableString\> 长度 1）；Physical/Suppress/Stun 各 1/3 有值且全部只在 #43760（12.0 / 1.0 / 500.0）；3 个对象都无 ClassNameForDebug。
2. **所有值**：#34680 = {ControllerName, Categories `['infanterie']`}；#43379 = {同上，Categories `['barge']`}；#43760 = {ControllerName, Categories `['infanterie']`, Physical 12.0, Suppress 1.0, Stun 500.0}。无其它字段；`TTransporterModuleDescriptor` 的 3 个对象没有一个多写属性。
3. **入边**：递归扫描全库 126,019 对象的全部属性 → 指向 3 个描述符的 ObjectReference **只有 3 条**，全为 `TModuleSelector.Default`：`#21141→#34680`、`#30472→#43379`、`#30862→#43760`。`TModuleSelectorFilter.Descriptor` / 单位直挂 / 其它类入边 = 0。
4. **selector**：3 个 selector 都只写 ControllerName / Selection / Default；Selection=[#34410]；3/3 ControllerName='TransporterController'。分别被 **211 / 4 / 72** 个单位的 Modules['Transporter'] 引用（合计 287，无重复，无其它引用）；全库 `ControllerName='TransporterController'` selector 恰好 3 个（10,918 中的 3 个）。
5. **filter**：#34410 的 Condition=#47305；#47305=OR(#47302(ParamId=11→1), #47303(11→2))；filter 无 Descriptor。#34410 被 3,741 个 selector 引用（入边数=3,741）；#47305/#47302/#47303 共享。
6. **覆盖**：287 全为 TUniteAuSolDescriptor（287/2,204=13.02%）；TUniteDescriptor 0、Barycentre 0；每单位恰好 1 个 Transporter 槽、无重复。Factory 8×211 / 11×72 / 12×4。MT 2×24、3×27、5×37、6×72、7×41、8×84、9×2；分实例：#34680（2×24,3×27,5×37,7×40,8×83）、#43760（6×72）、#43379（7×1,8×1,9×2）。槽位：#34680 19×183/18×28；#43760 18×70/17×2；#43379 16×2/17×2。
7. **国家**：#34680 23 国（URSS22 POL14 US14 RDA13 TCH12 UK11 NK11 ISR10 FIN9 YUG9 RFA9 ANZ8 SA8 ROK8 CHI8 HOL7 ITA7 SWE6 NOR6 FR5 CAN5 JAP5 DAN4）；#43760 23 国（URSS8 US5 RDA5 POL5 ITA4 TCH4 FR3 ISR3 NOR3 CAN3 ANZ3 UK3 CHI3 ROK3 HOL2 SA2 SWE2 RFA2 YUG2 JAP2 NK2 FIN2 DAN1）；#43379 US2 URSS1 CHI1。
8. **配对**：TTransportable 290 对象 = 271 `['infanterie','barge']` → 372 单位（全 MT1 步兵）+ 19 `['barge']` → 1,255 单位。287 个运载方中 211 个（全部地面车）自己有 TTransportable['barge']；72 直升机 + 4 登陆艇没有；372 步兵没有 Transporter。类别匹配：283 infanterie 单位 ↔ 372；4 barge 单位 ↔ 1,627。
9. **白名单**：281/290 个 TTransportable 有 `TransportListAvailableForSpawn`；932 条描述符级边、189 个目标单位（Factory 8:135, 11:52, 12:2），189/189 属于 287 运载方，932/932 类别相交（0 反例）。单位级 1,881 条引用（1,627 单位）。LCM_8 #20269 被 387 个 cargo 单位的列表引用、Yuqing #20290 被 268 个；Barge_OTAN/#20259、Barge_PACT/#20260 0 个；98/287 运载方从未进任何白名单。步兵 362/372 有命中、非步兵 655/1255 有命中。
10. **相关等式**：有 Transporter 槽的 287 单位 = Damage.Transporter='Transporter' 的 33 个 Damage 模块覆盖集合（差集 0/0）；287 家公司 Label.IsTransporter=True（286 个 Label 对象）；287 家公司有 TransporterCompany（selector 59376×285→#81457，74033×2→#89634）。`TTransporterCompanyModuleDescriptor` 2 实例：#81457 LoadRadius=5720、#89634=11440（按 7/520 m 约 77m/154m，未实机）；不是容量。
11. **T-34**：Unit_T34_85M #19914 的 25 条 Modules = 20 selector + 5 直挂，**无 Transporter 键**；只有第 19 条（0 基 18）直挂 Transportable #21209。287 个持有者里没有 T-34 变体。
12. **旧浅层核对**：docs/modules/06-misc.md §TTransporterModuleDescriptor 的 3 实例、3 selector id、287（211/72/4）、12/500/1、三属性 1/3、[34410]、T-34 无 Transporter —— 全部复算一致。旧文“本类没有容量字段”复核为真（5 属性里无）。

## 8. 资料（查过的）

- **项目内**：`docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json`（TTransporterModuleDescriptor 3 objects / 5 props / used）；`docs/UNIT_SCHEMA.md:224-232`；`docs/modules/06-misc.md:54-74`；`docs/modules/00-overview.md`；`docs/NDF_DATA_GRAMMAR.md:446-470`；`docs/UNIT_AUTHORING_GUIDE.md` §3.2/§3.3/§5；深档 [TTransportableModuleDescriptor](TTransportableModuleDescriptor.md)、[TModuleSelector](TModuleSelector.md)（§2/§6/§7）、[TModernWarfareDamageModuleDescriptor](TModernWarfareDamageModuleDescriptor.md) §4.4、[TModernWarfareCadavreModuleDescriptor](TModernWarfareCadavreModuleDescriptor.md)、[TCompanyUnitModuleDescriptor](TCompanyUnitModuleDescriptor.md)。
- **社区（本仓 archive）**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/units.md:103-112`（*Carrier-destruction bonuses … Extra passenger damage when the carrier is destroyed*；Categories = *Transport size or compatibility categories*）。同目录 `mounts-loadouts.md`、`movement-sensors.md` 已查，无 Transporter/WreckUnload 字段（0 命中）。
- **rd_mod**：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:103,243` 只有 `Transporter` 287 / Categories 等计数，**没有** WreckUnload 语义；其文档全文 grep WreckUnload 0 命中。
- **网页**：[TK3600's cheat sheets](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)（“change unit to transport”四步；heli transport 旧 id 注 “presumably heli transport, extra damage to inf if dead”）；[ResidentMario/wargame-data README](https://raw.githubusercontent.com/ResidentMario/wargame-data/master/README.md)（`SuppressDamageRatioIfTransporterKilled` = % of total suppression ceiling if transporter destroyed and unit survives；SuppressionCeiling 通常 800；IsTransporter）；[Wargame Internal Values Manual](https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex)（只有 TTransportable 小节；无 TTransporter 小节）。
- **检索过但没找到**：web_search `"WreckUnloadPhysicalDamageBonus"`、`"WreckUnloadStunDamageBonus"`、`"WreckUnloadSuppressDamageBonus"`、`"TTransporterModuleDescriptor"`、`"SuppressDamageRatioIfTransporterKilled"`、`"UnloadTransportableFromTransporterWreck"`、Wargame Red Dragon WreckUnload → 除 Toolkit 一行外无独立解释；GitHub code search 需登录、grep.app 429。→ 公开资料不存在更多 WreckUnload 的公式/单位说明。
- **逆向（本仓存档）**：`archive/shelved/reverse_engineering/re_rtti.txt:7151,7174,9122,9125,9126,9127,9130,9132,14039`（见 §1.1）。本轮还只读反汇编了 `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（RTTI 地址与 re_rtti 对应）：反射注册 0xd923b0、运行期工厂 0xd8e320、TModernWarfareDamageModule 0xc99603 → getter 0xd93b50。**未改 EXE、未启动游戏**。

## 9. 实验规格（全部 `not_run`，由 lead 统一测试通道执行）

| id | 做什么 | 判定/观察 | 状态 |
|---|---|---|---|
| **T-TR1** | clone `Unit_AB204B_NL` 的 selector #30862 + descriptor #43760；三项 WreckUnload 全设 0.0；留未改对照。载步兵后击毁直升机，记录幸存 HP/压制/眩晕 | 清零组比对照更少伤亡/压制 → 三字段是毁机乘员伤害 | not_run |
| **T-TR2** | 在 T-TR1 基础上做 A 只 Physical=0、B 只 Suppress=0、C 只 Stun=0、D 三项全 0；同击毁方式比较 | 分通道效果、是否加算/乘算/独立 | not_run |
| **T-TR3** | clone `Unit_AMX13_VTT` 的 #21141+#34680，Categories 改 `['barge']`；让 T-34 试 Load 它。反向 clone #43379 为 `['infanterie']` 载步兵 | Categories 是否运行期兼容门；集合相交读法是否成立 | not_run |
| **T-TR4** | clone #21141+#34680，给新 descriptor 加 WreckUnload* =12.0/1.0/500.0；载步兵后被击毁，与未改对照比 | 该字段是否与载具类型无关、地面车能否获得；缺省=无加成还是 0 | not_run |
| **T-TR5** | 用 T-TR4 的大伤害地面车，先正常 Unload 下车（不是车毁），记录乘员 HP/压制/眩晕；再击毁同车 | 验证“只在载具被毁时”而非正常下车 | not_run |
| **T-TR6** | clone #34680 descriptor，Categories 设 `['infanterie','barge']`；另设 `['vehicule']` 非法 token；分别试装步兵/坦克 | 合并类别是否合法；未知 token 是否静默失败/报错 | not_run |
| **T-TR7** | clone 带 Transporter 的地面车，Categories 改 `['infanterie','barge']`：不改任何 cargo 白名单先进牌组/部署看选项；再把某步兵的白名单加这车看是否出选项 | 确认 Categories 与 cargo 白名单是两套门；白名单要填单位 id | not_run |
| **T-TR8** | 给非运输单位补全套：本类 selector→descriptor + Company TransporterCompany + Label.IsTransporter=True + Damage.Transporter='Transporter'；做 2×2×2 省略对照（先只加本类） | 哪些是必需；部署 UI/Load/能否成军 | not_run |
| **T-TR9** | 在 #43760 克隆上只改 WreckUnloadSuppressDamageBonus =0/0.1/1.0/10.0（其余两项保留；cargo 的 0.75 不动）；记录乘员压制上限/实测值；再用 MaxSuppressionDamages≠800 的乘员 | 推断 1.0 是比例还是绝对点、与 0.75 加/乘 | not_run |
| **T-TR10** | clone #21141 的 Selection filter #34410 与 condition 树，改成 #47302 / #47303 / #47305 / 空表，分别在军械库/部署/实战观察模块是否还在、能否装载 | ParamId 11 的 1/2 语义与 filter 无 Descriptor 的回退 | not_run |

（完整 `what`/预期见 JSON 的 `tests`；全部 status=not_run，本轮没有启动游戏、没有改 NDF。逆向发现只作为静态证据，不代替测试。）

## 10. 未解问题（open questions）

1. **WreckUnload 三字段的精确量纲与公式**：直接加点、乘数、比例、上限？Stun/Suppress 的读取点未定位（只找到 Damage 模块调用一个疑似读 +0x28 的 getter（归属为推断）），具体公式未证。
2. **Suppress=1.0 与货物侧 0.75 的关系**：加、乘、替换？是否以 800 为基数？是否 Clamp？
3. **Stun=500 与 300 阈值**：是否必定眩晕、持续多久？是否对全体乘员生效？
4. **缺省的默认值**：2 个没写 WreckUnload* 的模板是 0、无加成还是别的？NDF unset 的运行时默认未测。
5. **“乘员存活”与概率**：`SuppressDamageRatioIfTransporterKilled` 的描述说 “and the unit survives”；什么决定存活？WreckUnload* 是否只在幸存者身上生效？
6. **把 WreckUnload* 复制到地面/登陆艇**是否有效（只看字段还是按载具类型分支）。原版只有直升机有。
7. **Categories 匹配**是否就是集合相交、允许多类别合并吗、未知 token 是否被接受？原版无合并样本。
8. **部署白名单与 Categories 的优先级**：静态运行时是否只看 Categories、白名单只影响部署 UI？TTransportable 深档的 TT-T4 仍未跑。
9. **ParamId 11 的 1/2 语义**（全局未解）；filter 无 Descriptor 是否一定回 Default；空 Selection 是否无条件（TModuleSelector 深档 TS2）。
10. **为什么只有 #43760（72 个运输直升机单位）有 WreckUnload***？是坠机乘员必死的历史设计，还是其它？原版没有地面/登陆艇带这三字段的样本。
11. **Barge_OTAN #20259 / Barge_PACT #20260** 不在任何 TTransportable 白名单（0 条）——它们如何参与装载？场景/海图专用？LCM_8、Yuqing 是唯二白名单 barge。
12. **287 家公司的 Label.IsTransporter、Damage.Transporter、TransporterCompany 的必要性/因果**：原版 100% 同现但无受控删改；T-TR8 待跑。
13. **实际运输容量/人数**由哪个模块或引擎规则决定？本类/ TTransportable 都没有容量字段（LoadRadius 不是容量）；引擎侧未知。
14. **LoadRadius 5720/11440** 的换算与作用（约 77m/154m 是 7/520 m 推算，未实机）。

## 附录 A：287 个被覆盖单位（完整名单）

> 名字取自 `ClassNameForDebug`；`#id` 为 NDF object id。`slot` 为该单位 `Modules` 中 `Transporter` 项的 0 基下标。完整 `unit_ids` / `unit_names` 也在 JSON 的 `instances[]`。**这些对象无 ClassNameForDebug/短名，按 id 认。**

### A.1 #34680 → selector #21141 → `Categories=["infanterie"]`（211 辆，Factory 8）

共 211 个。格式：`name (#id) [country, MT, slot]`。

```text
Unit_AMX13_VTT                           #18664  [FR, MT5, slot 19]
Unit_AMX_10_P                            #18666  [FR, MT8, slot 19]
Unit_AMX_PRI_NL                          #18684  [HOL, MT5, slot 19]
Unit_ASLAV_PC_ANZ                        #18710  [ANZ, MT7, slot 19]
Unit_AVGP_Grizzly                        #18722  [CAN, MT7, slot 19]
Unit_Achzarit                            #18724  [ISR, MT5, slot 19]
Unit_Alvis_Stalwart_ANZ                  #18727  [ANZ, MT7, slot 18]
Unit_Alvis_Stalwart_UK                   #18728  [UK, MT7, slot 18]
Unit_Amfibiebil_TRANS                    #18730  [SWE, MT7, slot 18]
Unit_BMD1P_URSS                          #18745  [URSS, MT8, slot 19]
Unit_BMD1_URSS                           #18746  [URSS, MT8, slot 19]
Unit_BMD2_URSS                           #18748  [URSS, MT8, slot 19]
Unit_BMD3                                #18749  [URSS, MT8, slot 19]
Unit_BMP1                                #18750  [URSS, MT8, slot 19]
Unit_BMP1D                               #18751  [URSS, MT5, slot 19]
Unit_BMP1P                               #18753  [URSS, MT8, slot 19]
Unit_BMP1_Fin                            #18755  [FIN, MT8, slot 19]
Unit_BMP1_SP1                            #18756  [RDA, MT8, slot 19]
Unit_BMP1_SP2_RDA                        #18757  [RDA, MT8, slot 19]
Unit_BMP2                                #18761  [URSS, MT8, slot 19]
Unit_BMP2_No_missile                     #18762  [RDA, MT8, slot 19]
Unit_BMP2D                               #18763  [URSS, MT5, slot 19]
Unit_BMP2_Fin                            #18764  [FIN, MT8, slot 19]
Unit_BMP2_obr_1986                       #18765  [URSS, MT8, slot 19]
Unit_BMP3                                #18766  [URSS, MT8, slot 19]
Unit_BMP_1_NK                            #18768  [NK, MT8, slot 19]
Unit_BOV_M86                             #18776  [YUG, MT2, slot 19]
Unit_BTR40                               #18800  [POL, MT3, slot 19]
Unit_BTR40B                              #18802  [RDA, MT3, slot 19]
Unit_BTR60PB_Fin                         #18805  [FIN, MT7, slot 19]
Unit_BTR60PZ                             #18806  [URSS, MT7, slot 19]
Unit_BTR70                               #18807  [URSS, MT7, slot 19]
Unit_BTR80                               #18810  [URSS, MT7, slot 19]
Unit_BTR80A_NK                           #18811  [NK, MT7, slot 19]
Unit_BTR80A_URSS                         #18812  [URSS, MT7, slot 19]
Unit_BTR90_URSS                          #18813  [URSS, MT7, slot 19]
Unit_BTRT_URSS                           #18814  [URSS, MT5, slot 19]
Unit_BTR_152_ISR                         #18817  [ISR, MT3, slot 19]
Unit_BTR_152_NK                          #18818  [NK, MT3, slot 19]
Unit_BTR_50                              #18821  [FIN, MT8, slot 19]
Unit_BTR_50PK_NK                         #18822  [NK, MT8, slot 19]
Unit_BTR_60PB_NK                         #18825  [NK, MT7, slot 19]
Unit_BTR_60P_NK                          #18826  [NK, MT7, slot 19]
Unit_BTR_D                               #18827  [URSS, MT8, slot 19]
Unit_BTR_RD_Robot                        #18828  [URSS, MT8, slot 19]
Unit_BTR_ZD_Skrezhet                     #18829  [URSS, MT8, slot 19]
Unit_BVP1                                #18830  [TCH, MT8, slot 19]
Unit_BVP1P                               #18832  [TCH, MT8, slot 19]
Unit_BVP2                                #18833  [TCH, MT8, slot 19]
Unit_BVP2_vz86                           #18834  [TCH, MT8, slot 19]
Unit_BVP_M80A                            #18835  [YUG, MT8, slot 19]
Unit_BVP_M80A1_Vidra                     #18836  [YUG, MT8, slot 19]
Unit_BVP_M96_Vidra                       #18837  [YUG, MT8, slot 19]
Unit_BWP1                                #18838  [POL, MT8, slot 19]
Unit_BWP2                                #18839  [POL, MT8, slot 19]
Unit_BWP2D                               #18840  [POL, MT5, slot 19]
Unit_Bardelas                            #18842  [ISR, MT8, slot 19]
Unit_Buffel_APC_SA                       #18856  [SA, MT3, slot 19]
Unit_CAN_Bison                           #18865  [CAN, MT7, slot 19]
Unit_CAN_TH495                           #18879  [CAN, MT5, slot 19]
Unit_CV9030NO                            #18922  [NOR, MT5, slot 19]
Unit_Casspir_APC_SA                      #18927  [SA, MT3, slot 19]
Unit_Casspir_KCar_SA                     #18929  [SA, MT3, slot 19]
Unit_DAF4440_NL                          #18962  [HOL, MT2, slot 18]
Unit_FIAT_6614_APC_ITA                   #18985  [ITA, MT7, slot 19]
Unit_FV103_Spartan                       #19003  [UK, MT5, slot 19]
Unit_FV432                               #19006  [UK, MT5, slot 19]
Unit_FV4333_Stormer_UK                   #19009  [UK, MT8, slot 19]
Unit_FV510_Warrior                       #19012  [UK, MT5, slot 19]
Unit_FV510_Warrior_ERA_UK                #19013  [UK, MT5, slot 19]
Unit_FV510_Warrior_MILAN                 #19014  [UK, MT5, slot 19]
Unit_FV603_Saracen                       #19018  [UK, MT3, slot 19]
Unit_Hamer                               #19082  [ISR, MT3, slot 19]
Unit_Iveco_ACM80_ITA                     #19142  [ITA, MT2, slot 18]
Unit_JAP_BDX10                           #19146  [JAP, MT3, slot 19]
Unit_K200_ROK                            #19173  [ROK, MT8, slot 19]
Unit_K63_NK                              #19178  [NK, MT8, slot 19]
Unit_KM113A1_ROK                         #19189  [ROK, MT8, slot 19]
Unit_KM250_truck_ROK                     #19194  [ROK, MT2, slot 18]
Unit_KM900_ROK                           #19196  [ROK, MT7, slot 19]
Unit_KM900_reco_ROK                      #19197  [ROK, MT7, slot 19]
Unit_LVT4_NL                             #19259  [HOL, MT8, slot 19]
Unit_LVTP_7                              #19261  [US, MT8, slot 19]
Unit_LVTP_7A1                            #19262  [US, MT8, slot 19]
Unit_LVTP_7_ITA                          #19263  [ITA, MT8, slot 19]
Unit_LVTP_7_ROK                          #19264  [ROK, MT8, slot 19]
Unit_LVT_4_ROK                           #19265  [UK, MT8, slot 19]
Unit_M113                                #19340  [US, MT8, slot 19]
Unit_M113A1_3030_ANZ                     #19341  [ANZ, MT8, slot 19]
Unit_M113A1_3050_ANZ                     #19342  [ANZ, MT8, slot 19]
Unit_M113A1_Dragon                       #19344  [US, MT8, slot 19]
Unit_M113A1_ITA                          #19346  [ITA, MT8, slot 19]
Unit_M113A1_LRV_ANZ                      #19347  [ANZ, MT8, slot 19]
Unit_M113A1_NL                           #19349  [HOL, MT8, slot 19]
Unit_M113A1_minigun                      #19351  [ANZ, MT8, slot 19]
Unit_M113A2                              #19352  [US, MT8, slot 19]
Unit_M113A3                              #19353  [US, MT5, slot 19]
Unit_M113A3_DK                           #19354  [DAN, MT5, slot 19]
Unit_M113A3_Super_Dragon_US              #19355  [US, MT5, slot 19]
Unit_M113GA1                             #19356  [RFA, MT8, slot 19]
Unit_M113_ACAV                           #19358  [US, MT8, slot 19]
Unit_M2A1_Bradley_IFV                    #19404  [US, MT5, slot 19]
Unit_M2A3_Bradley_US                     #19405  [US, MT5, slot 19]
Unit_M2_Bradley                          #19406  [US, MT5, slot 19]
Unit_M325_NumNum                         #19407  [ISR, MT2, slot 18]
Unit_M35_Truck                           #19411  [US, MT2, slot 18]
Unit_M621_Truck                          #19457  [NOR, MT2, slot 18]
Unit_M6_Mosegris                         #19459  [DAN, MT2, slot 18]
Unit_M998_Humvee                         #19487  [US, MT3, slot 19]
Unit_MD_Jupiter                          #19496  [RFA, MT2, slot 18]
Unit_MTLB                                #19505  [URSS, MT8, slot 19]
Unit_MTLB_23M_Krak                       #19507  [POL, MT8, slot 19]
Unit_MTLB_RDA                            #19509  [RDA, MT8, slot 19]
Unit_Marder_1                            #19521  [RFA, MT5, slot 19]
Unit_Marder_1_A1                         #19522  [RFA, MT5, slot 19]
Unit_Marder_1_A2                         #19523  [RFA, MT5, slot 19]
Unit_Marder_1_A3                         #19524  [RFA, MT5, slot 19]
Unit_Marder2_RFA                         #19526  [RFA, MT5, slot 19]
Unit_Merkava_IIA                         #19534  [ISR, MT5, slot 19]
Unit_NM_135                              #19568  [NOR, MT5, slot 19]
Unit_Nagmachon                           #19573  [ISR, MT5, slot 19]
Unit_OT62_TOPAS                          #19588  [POL, MT8, slot 19]
Unit_OT62_TOPAS_2A                       #19589  [POL, MT8, slot 19]
Unit_OT62_TOPAS_2AP                      #19590  [POL, MT8, slot 19]
Unit_OT62_Vydra_I                        #19591  [TCH, MT8, slot 19]
Unit_OT62_Vydra_II                       #19592  [TCH, MT8, slot 19]
Unit_OT_810_APC                          #19598  [TCH, MT5, slot 19]
Unit_OT_M5_Internacional                 #19599  [YUG, MT5, slot 19]
Unit_OT_M60P                             #19600  [YUG, MT5, slot 19]
Unit_OT_M60PB                            #19601  [YUG, MT5, slot 19]
Unit_PBV_302A                            #19617  [SWE, MT8, slot 19]
Unit_Patgb_XA180                         #19662  [SWE, MT7, slot 19]
Unit_Pinzgauer                           #19666  [UK, MT2, slot 18]
Unit_Pinzgauer_ANZ                       #19667  [ANZ, MT2, slot 18]
Unit_Pinzgauer_Yug                       #19668  [YUG, MT2, slot 18]
Unit_Promet                              #19672  [POL, MT8, slot 19]
Unit_RAM_Recce                           #19685  [ISR, MT3, slot 19]
Unit_ROK_KAFV_25                         #19713  [ROK, MT8, slot 19]
Unit_ROK_KAFV_4050                       #19714  [ROK, MT8, slot 19]
Unit_Ratel_20mm_MILAN_SA                 #19740  [SA, MT3, slot 19]
Unit_Ratel_20mm_SA                       #19741  [SA, MT3, slot 19]
Unit_Ratel_60mm_SA                       #19742  [SA, MT3, slot 19]
Unit_Ratel_90mm_SA                       #19745  [SA, MT3, slot 19]
Unit_SAMIL_50_SA                         #19786  [SA, MT3, slot 18]
Unit_SKOT2                               #19798  [POL, MT7, slot 19]
Unit_SKOT2A                              #19799  [POL, MT7, slot 19]
Unit_SKOT2AM                             #19800  [POL, MT7, slot 19]
Unit_SKOT2AP_POL                         #19801  [POL, MT7, slot 19]
Unit_SPW80                               #19810  [RDA, MT7, slot 19]
Unit_SPW_152K                            #19811  [RDA, MT3, slot 19]
Unit_SPW_50PK                            #19818  [RDA, MT8, slot 19]
Unit_SPW_60PB                            #19821  [RDA, MT7, slot 19]
Unit_SPW_70                              #19822  [RDA, MT7, slot 19]
Unit_SPZ_BMP_1PC                         #19824  [RDA, MT8, slot 19]
Unit_SPZ_BMP_2                           #19825  [RDA, MT8, slot 19]
Unit_SX250                               #19831  [CHI, MT2, slot 18]
Unit_Saxon_UK                            #19840  [UK, MT3, slot 19]
Unit_Sisu_XA180                          #19860  [NOR, MT7, slot 19]
Unit_Star_266_Transport                  #19881  [POL, MT2, slot 18]
Unit_Strf_9040                           #19894  [SWE, MT5, slot 19]
Unit_TAB71                               #19985  [YUG, MT7, slot 19]
Unit_Tatra_148                           #19995  [TCH, MT2, slot 18]
Unit_Tgb_13                              #20004  [SWE, MT3, slot 18]
Unit_Tgb_m42                             #20005  [SWE, MT3, slot 19]
Unit_Tpz_Fuchs                           #20013  [RFA, MT7, slot 19]
Unit_Tpz_Fuchs_MILAN                     #20014  [RFA, MT7, slot 19]
Unit_Truck_Toyota_Type_73_JAP            #20019  [JAP, MT2, slot 18]
Unit_Type96_JAP                          #20021  [JAP, MT3, slot 19]
Unit_Type_531C_CHI                       #20022  [CHI, MT8, slot 19]
Unit_Type_55_CHI                         #20023  [CHI, MT3, slot 19]
Unit_Type_56_APC_CHI                     #20024  [CHI, MT3, slot 19]
Unit_Type_63_A531_CHI                    #20037  [CHI, MT8, slot 19]
Unit_Type_73_APC_JAP                     #20044  [JAP, MT8, slot 19]
Unit_Type_77_CHI                         #20055  [CHI, MT8, slot 19]
Unit_Type_89_JAP                         #20075  [JAP, MT5, slot 19]
Unit_Unimog_ANZ                          #20113  [ANZ, MT2, slot 18]
Unit_Ural_375D                           #20116  [URSS, MT2, slot 18]
Unit_V150_MG                             #20122  [US, MT7, slot 19]
Unit_VAB                                 #20123  [FR, MT7, slot 19]
Unit_VAB_T20_13                          #20127  [FR, MT7, slot 19]
Unit_VCC1_ITA                            #20132  [ITA, MT8, slot 19]
Unit_VCC1_Mk3_ITA                        #20133  [ITA, MT5, slot 19]
Unit_VLRA_Transport                      #20139  [FR, MT2, slot 18]
Unit_VM90P_Protetto_ITA                  #20140  [ITA, MT3, slot 19]
Unit_VTT_323_Malyutka_NK                 #20146  [NK, MT8, slot 19]
Unit_VTT_323_NK                          #20147  [NK, MT8, slot 19]
Unit_VTT_323_Strela_NK                   #20148  [NK, MT8, slot 19]
Unit_WZ551                               #20160  [CHI, MT7, slot 19]
Unit_XA180                               #20168  [FIN, MT7, slot 19]
Unit_XA180_Musti                         #20171  [FIN, MT7, slot 19]
Unit_XA185X                              #20173  [FIN, MT7, slot 19]
Unit_XA185_KRKK                          #20174  [FIN, MT7, slot 19]
Unit_XA_186NO                            #20175  [NOR, MT3, slot 19]
Unit_YP408_PWI_NL                        #20181  [HOL, MT3, slot 19]
Unit_YPR765_25_NL                        #20184  [HOL, MT8, slot 19]
Unit_YPR765_50_NL                        #20185  [HOL, MT8, slot 19]
Unit_ZIL_130_truck_NK                    #20192  [NK, MT2, slot 18]
Unit_ZIL_157                             #20193  [FIN, MT2, slot 18]
Unit_ZSD_89_II_CHI                       #20195  [CHI, MT8, slot 19]
Unit_Zachlam                             #20203  [ISR, MT5, slot 19]
Unit_Zelda                               #20209  [ISR, MT5, slot 19]
Unit_can_M113A2                          #20213  [CAN, MT8, slot 19]
Unit_can_M35_Truck                       #20218  [CAN, MT2, slot 18]
Unit_cz_OT62_TOPAS                       #20225  [TCH, MT8, slot 19]
Unit_cz_OT62_TOPAS_2A                    #20226  [TCH, MT8, slot 19]
Unit_cz_SKOT2A                           #20228  [TCH, MT7, slot 19]
Unit_cz_SKOT2AM                          #20229  [TCH, MT7, slot 19]
Unit_dan_M113A1                          #20236  [DAN, MT8, slot 19]
Unit_dan_MD_Jupiter                      #20240  [DAN, MT2, slot 18]
Unit_nor_M113A1                          #20243  [NOR, MT8, slot 19]
Unit_rda_Ural_375D                       #20257  [RDA, MT2, slot 18]
```

### A.2 #43760 → selector #30862 → `Categories=["infanterie"]`（72 架，Factory 11；唯一带 WreckUnload*）

共 72 个。格式：`name (#id) [country, MT, slot]`。

```text
Unit_AB204B_NL                           #20301  [HOL, MT6, slot 18]
Unit_AS565_Panther_FR                    #20326  [FR, MT6, slot 18]
Unit_Anafa                               #20335  [ISR, MT6, slot 18]
Unit_Atlas_Oryx_SA                       #20336  [SA, MT6, slot 18]
Unit_Bell204_NOR                         #20339  [NOR, MT6, slot 18]
Unit_Bell412_NOR                         #20340  [NOR, MT6, slot 18]
Unit_Bell_205A                           #20341  [ISR, MT6, slot 18]
Unit_CH118                               #20350  [CAN, MT6, slot 18]
Unit_CH135                               #20351  [CAN, MT6, slot 18]
Unit_CH147_CAN                           #20354  [CAN, MT6, slot 18]
Unit_CH46                                #20355  [SWE, MT6, slot 18]
Unit_CH46_Phrog_US                       #20356  [US, MT6, slot 18]
Unit_CH47_Chinook                        #20358  [US, MT6, slot 18]
Unit_CH47_Chinook_ANZ                    #20359  [ANZ, MT6, slot 18]
Unit_CH_47C_ITA                          #20362  [ITA, MT6, slot 18]
Unit_Dornier_205                         #20366  [RFA, MT6, slot 18]
Unit_HO42_Gazela                         #20379  [YUG, MT6, slot 18]
Unit_HT40                                #20380  [YUG, MT6, slot 18]
Unit_HU_1H_Hiyodori_JAP                  #20384  [JAP, MT6, slot 18]
Unit_Hkp_3C                              #20385  [SWE, MT6, slot 18]
Unit_KHS_MI_8TV                          #20389  [RDA, MT6, slot 18]
Unit_KV_107_JAP                          #20392  [JAP, MT6, slot 18]
Unit_Ka_29TB                             #20394  [URSS, MT6, slot 18]
Unit_Lynx_AH1                            #20400  [UK, MT6, slot 18]
Unit_Lynx_AH7                            #20402  [UK, MT6, slot 18]
Unit_Lynx_DK                             #20405  [DAN, MT6, slot 18]
Unit_MI24_Hind                           #20417  [URSS, MT6, slot 18]
Unit_MI2T                                #20424  [POL, MT6, slot 18]
Unit_MI_17                               #20432  [URSS, MT6, slot 18]
Unit_MI_17_CZ                            #20433  [TCH, MT6, slot 18]
Unit_MI_17_POL                           #20434  [POL, MT6, slot 18]
Unit_MI_24A                              #20435  [URSS, MT6, slot 18]
Unit_MI_24A_LSK                          #20436  [RDA, MT6, slot 18]
Unit_MI_24D                              #20437  [URSS, MT6, slot 18]
Unit_MI_24D_LSK                          #20438  [RDA, MT6, slot 18]
Unit_MI_25                               #20444  [TCH, MT6, slot 18]
Unit_MI_4_NK                             #20457  [NK, MT6, slot 18]
Unit_MI_4_Transport                      #20459  [TCH, MT6, slot 18]
Unit_MI_8P                               #20460  [FIN, MT6, slot 18]
Unit_MI_8TV                              #20463  [URSS, MT6, slot 18]
Unit_MI_8TVK                             #20464  [URSS, MT6, slot 18]
Unit_MI_8TVK_LSK                         #20465  [RDA, MT6, slot 18]
Unit_MI_8TV_LSK                          #20466  [RDA, MT6, slot 18]
Unit_MI_8_CHI                            #20470  [CHI, MT6, slot 18]
Unit_MI_8_NK                             #20472  [NK, MT6, slot 18]
Unit_Mi40_URSS                           #20476  [URSS, MT6, slot 18]
Unit_Pum_HC1                             #20490  [UK, MT6, slot 18]
Unit_RFA_CH53_Trans                      #20493  [RFA, MT6, slot 17]
Unit_S70_ANZ                             #20496  [ANZ, MT6, slot 18]
Unit_SA_330H_Puma                        #20498  [FR, MT6, slot 18]
Unit_SA_330H_Puma_Pirate                 #20503  [FR, MT6, slot 18]
Unit_SA_330H_Puma_SA                     #20504  [SA, MT6, slot 18]
Unit_SuperPuma                           #20512  [FIN, MT6, slot 18]
Unit_UH14_NL                             #20520  [HOL, MT6, slot 18]
Unit_UH1B_ROK                            #20523  [ROK, MT6, slot 18]
Unit_UH1D_Huey                           #20526  [NOR, MT6, slot 18]
Unit_UH1H_Huey                           #20527  [US, MT6, slot 18]
Unit_UH1H_Huey_ANZ                       #20528  [ANZ, MT6, slot 18]
Unit_UH1H_ROK                            #20530  [ROK, MT6, slot 18]
Unit_UH1N_Twin_Huey                      #20532  [US, MT6, slot 18]
Unit_UH60A_Black_Hawk                    #20533  [US, MT6, slot 18]
Unit_UH_1H_Huey_ITA                      #20536  [ITA, MT6, slot 18]
Unit_UH_1N_ITA                           #20537  [ITA, MT6, slot 17]
Unit_UH_1N_MG_ITA                        #20539  [ITA, MT6, slot 18]
Unit_UH_60JA_JAP                         #20540  [ROK, MT6, slot 18]
Unit_W3T_Sokol                           #20541  [POL, MT6, slot 18]
Unit_Yasur_Nimrod                        #20547  [ISR, MT6, slot 18]
Unit_Z5_CHI                              #20549  [CHI, MT6, slot 18]
Unit_Z9_CHI                              #20551  [CHI, MT6, slot 18]
Unit_cz_MI_8T                            #20553  [TCH, MT6, slot 18]
Unit_pol_MI_24D                          #20554  [POL, MT6, slot 18]
Unit_pol_MI_8T                           #20555  [POL, MT6, slot 18]
```

### A.3 #43379 → selector #30472 → `Categories=["barge"]`（4 艘，Factory 12）

共 4 个。格式：`name (#id) [country, MT, slot]`。

```text
Unit_Barge_OTAN                          #20259  [US, MT7, slot 16]
Unit_Barge_PACT                          #20260  [URSS, MT8, slot 16]
Unit_LCM_8                               #20269  [US, MT9, slot 17]
Unit_Type_068_Yuqing                     #20290  [CHI, MT9, slot 17]
```

---

*档案完。所有数据回库自 `data/ndf/everything.ndfbin`（Build 131544）；所有测试均为 not_run；静态逆向仅只读分析、未启动游戏。*
