# TGfxDescriptorRotorPack · 图形描述符·旋翼包（ListeRotor 列表容器）

> **状态**：`needs_test`（静态结构 2026-12-22；8 条 tests `not_run`） · **置信度**：确定（数据 + EXE 静态）
> 机器可读版：[TGfxDescriptorRotorPack.json](../../../data/modules/deep/TGfxDescriptorRotorPack.json) · 作者 `deep-rotorpacks` · 2026-12-22
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 385,763 条 ObjectReference）只读全量重算 + `data/reports/schema_reference.json`；`WarGame3.exe` 只读静态（PE + capstone，地址为本机 VA）。**未启动游戏、未改 NDF。**

## 0. 一句话

**`TGfxDescriptorRotorPack` 只是旋翼参数的“列表容器”。** 唯一字段 `ListeRotor`（NDF List；EXE 里是 `evector<refptr<TGfxDescriptorRotor>>`）在 **5 个包**里各装 **2 个** `TGfxDescriptorRotor`（共 10 个、无共享）。5 个包分别被 5 个 `TCosmeticRotorPortingDesc`（`OperatorId='Rotors'`）各引用 1 次，经 **263 个模板 → 262 架直升机**（全库全部直升机）+ **1 个无主模板 `#114918`**。**包本身不存转速、轴、骨骼、模糊键**——那些都在 `ListeRotor` 指向的转子对象上（见 [TGfxDescriptorRotor.md](TGfxDescriptorRotor.md)）。

- 5 个包：`#89824 #89837 #89851 #90191 #90563`；全部 `top=False`、无 `ClassNameForDebug`、只有 1 个属性。
- 出边只有 `ListeRotor` 的 **10 条**；入边只有 `TCosmeticRotorPortingDesc.RotorPack` 的 **5 条**（每包 1 条）。
- 共享**不在本类**（5 包各 1 入边、10 rotor 各 1 入边）；共享在上一层的 **operator**：`#74534` 177 模板 / 176 架、`#74518` 62/62、`#75132` 15/15、`#74560` 8/8、`#75770` 1/1。
- **EXE 已找到读点**（本轮新）：`TCosmeticRotorPortingDesc` vtable 里的 **`0xE136D0`** 在创建运行时旋翼算子 `TCosmeticRotorPorting` 时，读 `desc+0x10`（RotorPack）→ 读 `pack+0x34`（数组指针）/ `pack+0x38`（项数）→ 建 **`0x14` 字节/项** 的运行时数组，逐项写入 `rotor` 描述符指针。故 **ListeRotor 的长度就是运行时旋翼通道的数量**（没有把 2 写死）。
- 5 个包只有 **3 种完整取值签名**（`#89824≡#89851`、`#89837≡#90563`、`#90191` 独立）；`#90191` 的 15 架是串列双旋翼，两槽都是主旋翼（242 / −242）。

---

## 1. 数据速览

| 项 | 数 | 说明 |
|---|---:|---|
| `TGfxDescriptorRotorPack` 实例 | **5** | `#89824 #89837 #89851 #90191 #90563`（id 落在 89xxx 的外观资源区） |
| 声明属性 | **1** | 只有 `ListeRotor`；5/5 全填，无缺省、无额外属性、无 `ClassNameForDebug`、全部 `top=False` |
| 属性类型 | `List` → `evector<refptr<TGfxDescriptorRotor>>` | 5 包都是 length **2**、每项都是 `TGfxDescriptorRotor` |
| ObjectReference 出边 | **10** | 5 包 × 2；10 个不同 rotor，每个 rotor 恰 1 条入边（无共享） |
| ObjectReference 入边 | **5** | 全部来自 `TCosmeticRotorPortingDesc.RotorPack`（5 operator 各 1 条） |
| 经 operator 的模板 | **263** | 逐 operator 62 / 177 / 8 / 15 / 1；每模板恰 1 个 rotor operator；下标 2=159、3=103、4=1 |
| 经模板的单位 | **262** | = 全库全部 262 架直升机（`TMouvementHandlerHelicopterDescriptor`，经 `TModuleSelector.Default`），262/262 同时有 `Modules['HeliApparence']=#30805` |
| 无主模板 | **1** | `#114918` ← carrier `#114917`（入边 0）；用 `#74534`；Actions 没有 `FX_Helice` 键 |
| 完整取值签名 | **3** | `#89824≡#89851`（−242,968）、`#89837≡#90563`（242,968）、`#90191`（242,−242） |
| 旧统计的 `units_using=561` | 已解释 | 反向 BFS 口径（262 直接 + 299 经 `Transportable` 的 `TransportListAvailableForSpawn` 间接）；**真实直接使用 = 262**，见 §4.6 |

---

## 2. 唯一声明属性 `ListeRotor`

| 项 | 内容 |
|---|---|
| NDF 名称 / 类型 | `ListeRotor` / `List`（schema_reference：used=5, total=5, fill=1.0, samples `List[2]`） |
| EXE 类型 | `TPropertyFastAndDumbReadWriteField<evector<refptr<TGfxDescriptorRotor>, allocator<…>, TMemoryDomainTag>>` |
| EXE 偏移 | 属性注册 `0x970a30`：`push 0x2c; push 0; push 0x19919c0 ('ListeRotor'); call 0x964450` → **对象偏移 +0x2c** |
| 读方 | `0xE136D0` 读 pack+0x34（**数组指针**）、pack+0x38（**项数**）；同形 `evector` 布局 |
| 填充 | 5/5，全为 2 项；10 条引用全部目标不同且都是 `TGfxDescriptorRotor` |
| 含义 | “哪几个转子描述符属于这一包旋翼”；**仅此而已**，不包含数值 |

### 2.1 它把“转子对象”打包，运行时间接决定“几路旋翼”

- `ListeRotor` 的每一项是一个**完整的** `TGfxDescriptorRotor` 对象指针（不是名字、不是字符串 id、不是内联结构）。
- 每个转子对象才有 6 个字段：`NbBlade / RotationAxis / RotationSpeed / BladesBoneName / RotorBoneName / BlurActionId`（10 个实例的取值、RPM 单位、骨骼硬约束、FX 键失配等详见 [TGfxDescriptorRotor.md](TGfxDescriptorRotor.md)）。
- 本类自身**没有** `OperatorId`（那是上层 `TCosmeticRotorPortingDesc` 的字段）、没有 `ControllerName`、没有 `Actions`。
- 运行时顺序（静态读法，见 §6.3）：`TCosmeticRotorPortingDesc.RotorPack` → 本类 → `ListeRotor` 的 `n` 个指针 → 运行时的 `n` 个 item（每项 `0x14` 字节）。所以 **n = 运行时转子通道数**；原版 `n=2`，但代码按 n 循环，没有看到写死 2 的常数或上限判断。

### 2.2 5 个包的值

| pack | operator | `ListeRotor[0]` | `ListeRotor[1]` | 速度对 | 模板 / 单位 |
|---:|---:|---|---|---|---:|
| `#89824` | `#74518` | `#100161`（5 叶 / −242） | `#100162`（2 叶 / 968） | (−242, 968) | 62 / 62 |
| `#89837` | `#74534` | `#100172`（5 叶 / 242） | `#100173`（2 叶 / 968） | (242, 968) | 177 / 176（含孤儿 `#114918`） |
| `#89851` | `#74560` | `#100181`（5 叶 / −242） | `#100182`（2 叶 / 968） | (−242, 968) | 8 / 8 |
| `#90191` | `#75132` | `#100338`（5 叶 / 242） | `#100339`（2 叶 / −242） | (242, −242) | 15 / 15（串列双旋翼） |
| `#90563` | `#75770` | `#100483`（5 叶 / 242） | `#100484`（2 叶 / 968） | (242, 968) | 1 / 1（Mi-28A 私有） |

> `[0]` 恒为 `Helice_LS_1 / Bloc_Moteur_1 / FX_Helice_1 / NbBlade 5 / Axis (0,0,1)`；`[1]` 恒为 `Helice_LS_2 / Bloc_Moteur_2 / FX_Helice_2 / NbBlade 2 / Axis (0,0,1)`。差别只在 `RotationSpeed` 的符号（以及 `#90191` 的 [1] 是 −242）。
> `[0]/[1]` 只是列表下标；工程上可把 `[0]` 叫“主旋翼槽”、`[1]` 叫“尾旋翼槽”，但 **`#90191` 不是主+尾**，而是两副反向主旋翼。不要从下标推语义。

### 2.3 改 `ListeRotor` 的边界

- 原版 **5/5 恒 2 项**、没有空项、没有重复目标。
- 长度可变的唯一先例是 **rd_mod FPV 四轴**：`clone #89824 → ListeRotor 4 项`（`verify_data.py:114` 有断言）；`fpv.md:409` 明确四轴“持续匀速转动仍由用户验收”→ **只是静态回读通过，未实机验收**。
- **0 项（空表）/ 1 项 / 3+ 项 / 含重复 rotor / 含空引用**的运行时后果未测：见 §9 的 PACK-T1..T4 与 §10。
- 只想改转速/轴/骨名 → **不用改本类**；改 `ListeRotor` 指向的 `TGfxDescriptorRotor` 六个字段即可（但仍要 clone 链）。

---

## 3. 5 个实例 / 分布

### 3.1 逐包（含 operator 下标分布、样本单位）

| pack | operator | templates | units | operator 下标计数 | 模板内 rotor operator 位置 | 样本单位 |
|---:|---:|---:|---:|---|---|---|
| `#89824` | `#74518` | 62 | 62 | `{2:36, 3:26}` | — | Unit_A109_CM_ITOW_ITA #20295、Unit_AB204B_NL #20301、Unit_UH1H_Huey #20527、Unit_MI_17 #20432、Unit_Lynx_AH1 #20400、Unit_OH58D_Kiowa #20483 |
| `#89837` | `#74534` | 177 | 176 | `{2:114, 3:62, 4:1}` | 唯一 `[4]` 是 `#55675`（Unit_AH1_Cobra_Sidewinder #20305） | Unit_AH1_Cobra #20304、Unit_A109_EOA_1_ITA #20296、Unit_MI24_Hind #20417、Unit_MI_8T #20462、Unit_Ka_50 #20395、Unit_MI26 #20419、Unit_Tigre_HAD_FR #20515 |
| `#89851` | `#74560` | 8 | 8 | `{2:1, 3:7}` | — | Unit_AH64_Apache #20315、Unit_AH64D_Longbow #20316、Unit_A129_Mangusta_CBT_ITA #20298、Unit_MH60_DAP_US #20415、Unit_Rooivalk_SA #20495、Unit_Peten #20489 |
| `#90191` | `#75132` | 15 | 15 | `{2:8, 3:7}` | — | Unit_CH47_Chinook #20358、Unit_CH46 #20355、Unit_CH147 #20353、Unit_CH_47C_ITA #20362、Unit_KV_107_JAP #20392、Unit_Hkp_4A #20386 |
| `#90563` | `#75770` | 1 | 1 | `{3:1}` | — | Unit_MI28A_Havoc #20420 |

- 合计 263 模板（=262 单位各 1 + 无主 `#114918`）；模板内 rotor operator 下标 **2=159 / 3=103 / 4=1**；每个模板恰好 1 个 rotor operator。
- 5 个 operator 全部 `OperatorId='Rotors'`；模板 Operators 的下标分布只是“模板里其它 operator 的顺序”，**不要按下标找**。
- 5 包完整字段签名只有 3 种（见 §2.2 / 速览）。

### 3.2 10 个 `ListeRotor` 目标（转子对象）逐项

| rotor | pack | 位置 | NbBlade | RotationSpeed | BladesBoneName | RotorBoneName | BlurActionId |
|---:|---:|---:|---:|---:|---|---|---|
| `#100161` | 89824 | [0] | 5 | −242.0 | Helice_LS_1 | Bloc_Moteur_1 | `['FX_Helice_1']` |
| `#100162` | 89824 | [1] | 2 | 968.0 | Helice_LS_2 | Bloc_Moteur_2 | `['FX_Helice_2']` |
| `#100172` | 89837 | [0] | 5 | 242.0 | Helice_LS_1 | Bloc_Moteur_1 | `['FX_Helice_1']` |
| `#100173` | 89837 | [1] | 2 | 968.0 | Helice_LS_2 | Bloc_Moteur_2 | `['FX_Helice_2']` |
| `#100181` | 89851 | [0] | 5 | −242.0 | Helice_LS_1 | Bloc_Moteur_1 | `['FX_Helice_1']` |
| `#100182` | 89851 | [1] | 2 | 968.0 | Helice_LS_2 | Bloc_Moteur_2 | `['FX_Helice_2']` |
| `#100338` | 90191 | [0] | 5 | 242.0 | Helice_LS_1 | Bloc_Moteur_1 | `['FX_Helice_1']` |
| `#100339` | 90191 | [1] | 2 | −242.0 | Helice_LS_2 | Bloc_Moteur_2 | `['FX_Helice_2']` |
| `#100483` | 90563 | [0] | 5 | 242.0 | Helice_LS_1 | Bloc_Moteur_1 | `['FX_Helice_1']` |
| `#100484` | 90563 | [1] | 2 | 968.0 | Helice_LS_2 | Bloc_Moteur_2 | `['FX_Helice_2']` |

> 全部 `RotationAxis=(0.0,0.0,1.0)`；字段的完整含义/单位/坑见 [TGfxDescriptorRotor.md](TGfxDescriptorRotor.md)。本表只是为了证明 `ListeRotor` 指向的 10 个对象“确实各不相同、且各自 1 入边”。

---

## 4. 引用关系

### 4.1 出边：10 条（全是 `ListeRotor`）

| pack | ListeRotor[0] | ListeRotor[1] |
|---:|---:|---:|
| `#89824` | `#100161` | `#100162` |
| `#89837` | `#100172` | `#100173` |
| `#89851` | `#100181` | `#100182` |
| `#90191` | `#100338` | `#100339` |
| `#90563` | `#100483` | `#100484` |

全库 385,763 条 ObjectReference 扫描：除这 10 条外本类**没有**其它 ObjectReference，也没有字符串/标量属性。10 个 rotor 各仅 1 条入边（无共享）。

### 4.2 入边：5 条（全是 `TCosmeticRotorPortingDesc.RotorPack`）

| pack | ← operator | OperatorId | 经 operator 的模板 / 单位 |
|---:|---:|---|---:|
| `#89824` | `#74518` | `Rotors` | 62 / 62 |
| `#89837` | `#74534` | `Rotors` | 177 / 176 |
| `#89851` | `#74560` | `Rotors` | 8 / 8 |
| `#90191` | `#75132` | `Rotors` | 15 / 15 |
| `#90563` | `#75770` | `Rotors` | 1 / 1 |

**唯一**的来源类/字段就是 `TCosmeticRotorPortingDesc.RotorPack`；5 个 pack 各 1 条入边，没有第二个 operator 引用同一包。

### 4.3 全链（样本 #20295）

```text
Unit_A109_CM_ITOW_ITA #20295  (TUniteAuSolDescriptor；262 架直升机之一)
  Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #30797
    Depiction → TTimelyReceiverFactoryCarrier #43698
      DepictionTemplate → TDepictionTemplate #55619
        Operators[2] → TCosmeticRotorPortingDesc #74518    { OperatorId='Rotors' }
          RotorPack → TGfxDescriptorRotorPack #89824      ← 本类
            ListeRotor[0] → TGfxDescriptorRotor #100161  (5, −242, Helice_LS_1, Bloc_Moteur_1, FX_Helice_1)
            ListeRotor[1] → TGfxDescriptorRotor #100162  (2,  968, Helice_LS_2, Bloc_Moteur_2, FX_Helice_2)
```

### 4.4 上游统计（全量重算）

| 层 | 条数 | 说明 |
|---|---:|---|
| `TCosmeticRotorPortingDesc.RotorPack` | **5** | 5 个 operator 各 1；5 个 pack 各 1 |
| `TDepictionTemplate.Operators`（rotor 类项） | **263** | 逐 operator 62/177/8/15/1；263 个不同模板；每个恰 1 个；下标 2/3/4=159/103/1 |
| `TTimelyReceiverFactoryCarrier.DepictionTemplate`（这些模板） | 263 | 262 正常模板 + 1 孤儿模板 |
| `TApparenceModelModuleDescriptor.Depiction` | 262 | 每单位 1 个、模板 1:1 对应单位 |
| `TUniteAuSolDescriptor.Modules['ApparenceModel']` | 262 | = 全库 262 架直升机（`TMouvementHandlerHelicopterDescriptor`；262/262 还有 `HeliApparence` #30805） |

### 4.5 明确“不相关 / 别误连”

| 类 | 事实 | 与本类关系 |
|---|---|---|
| `TViewVariantDescriptor` | 只有 `RenderLayerName`（28/28） | 无关 |
| `TMouvementHandlerHelicopterDescriptor` | 69 实例，有 `RotorArea`(Float32, 69/69, 85–800) | 无 NDF 边；`RotorArea` 是气动面积，不是旋翼列表 |
| `THeliApparenceModuleDescriptor` | 1 实例 `#30805`，只 `ControllerName='HeliApparenceController'` | 262 架直挂；与本类**无 NDF 边**；不含旋翼参数；是否驱动 rotor operator 未实测 |
| `TDepictionDescriptor.DisabledOperators` | 全库 123,045 条，无 `'Rotors'` | 原版没有按名禁用 rotor operator 的先例 |
| `TDepictionTemplate.Actions` | 262/262 正常模板有 `FX_Helice_1/2` 键 | 这是 rotor 的 `BlurActionId` 字符串匹配对象，**与本类无关**（本类无字符串字段） |
| 基类 `TGfxDescriptor` | 25 实例，`SousElements` / `_ShortDatabaseName` | RTTI 上本类继承它；5 个实例不填这两个基类字段 |
| T-34 / 陆上 / 固定翼 | T-34 #19914 的 295 个可达对象 0 命中；固定翼模板 0 命中 | 不适用；给非直升机加旋翼只有 rd_mod 静态先例 |

### 4.6 共享面与“旧统计 561”的更正

- **本层不共享**：5 个 pack 各 1 条入边、10 个 rotor 各 1 条入边。
- **共享在 operator**：`#74534` 177 模板 / 176 单位，`#74518` 62/62，`#75132` 15/15，`#74560` 8/8，`#75770` 1/1（Mi-28A）。改 `#89837.ListeRotor` → 176 架一起变；改 `#89824` → 62 架；改 `#90191` → 15 架；改 `#89851` → 8 架。
- **“pack 入度 1”不等于安全**：引用那个 pack 的 operator 本身是共享的；改包=改 operator 后面的整个组。
- **旧统计 `units_using=561` 不是“561 个单位用了旋翼”**：`archive/shelved/bigmek_data/schema/property_classification.json`、`editor_property_map.json` 与 `docs/UNIT_PROPERTY_SCHEMA.md:233` 写 561。本轮从 5 个 pack 反向 BFS：可达 3,497 个对象，其中 561 个 `TUniteAuSolDescriptor`。拆分：**262** 个走 `Modules['ApparenceModel']` 正常到；**299** 个经 `Modules[...]` 里 key=`Transportable` 的 `TTransportableModuleDescriptor.TransportListAvailableForSpawn` 绕到真正的直升机（例 `#19062 → Transportable #23641 → #20301 → ApparenceModel #30857 → carrier #43755 → template #55656 → operator #74518 → pack #89824`）。所以真实直接使用单位 = **262**，与直升机集合 0 对称差。

---

## 5. 样本链

| 组 | 单位 → … → 本类 → ListeRotor | 说明 |
|---|---|---|
| `#89824` | A109_CM_ITOW_ITA #20295 → ApparenceModel #30797 → carrier #43698 → template #55619 → Operators[2] #74518 → pack **#89824** → [#100161 (−242), #100162 (968)] | 62 架；Actions `FX_Helice_1→#74521`、`FX_Helice_2→#74522` |
| `#89837` | AH1_Cobra #20304 → ApparenceModel #30883 → carrier #43782 → template #55669 → Operators[3] #74534 → pack **#89837** → [#100172 (242), #100173 (968)] | 最大组 177 模板/176 架 |
| `#89851` | AH64_Apache #20315 → ApparenceModel #30953 → carrier #43852 → template #55739 → Operators[3] #74560 → pack **#89851** → [#100181 (−242), #100182 (968)] | 8 架 |
| `#90191` | CH47_Chinook #20358 → ApparenceModel #31213 → carrier #44110 → template #55921 → Operators[3] #75132 → pack **#90191** → [#100338 (242), #100339 (−242)] | 15 架串列双旋翼 |
| `#90563` | MI28A_Havoc #20420 → ApparenceModel #31561 → carrier #44458 → template #56192 → Operators[3] #75770 → pack **#90563** → [#100483 (242), #100484 (968)] | 1 架；四对象全是 Mi-28A 私有 |
| 下标 4 | AH1_Cobra_Sidewinder #20305 → ApparenceModel #30889 → carrier #43788 → template #55675 → Operators[4] #74534 → pack #89837 | 全库唯一 rotor 下标 4 的模板（前 3 项是 Hinge） |
| 孤儿 | carrier #114917（0 入边）→ template #114918 → Operators=[#58991,#74559,#74517,#74534] → pack #89837 | Actions 没有 `FX_Helice_*`；**死数据，别当模板** |

---

## 6. EXE 静态：本类如何被消费

> `WarGame3.exe`：`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B。只读静态分析（PE + capstone）；地址均为本机 VA。**不是实测。**

### 6.1 RTTI / 继承 / vtable

- RTTI 名 `.?AVTGfxDescriptorRotorPack@Eugen@@` 在 `0x1E8EF88`（TDR `0x1E8EF80`）；**COL `0x1B84510`，CHD `0x1B84524`**。
- 继承链（8 个基类项）：`TGfxDescriptorRotorPack → TGfxDescriptor → TBaseClass@RTTI → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor`。
- vtable COL 槽 `0x1991910`、方法表 `0x1991914`，**14 个方法**。与 `TGfxDescriptorRotor` 的 vtable 共享 10 个方法、4 个槽不同 → 符合同级 `TGfxDescriptor` 子类。
- 基类 `TGfxDescriptor` 在 NDF 上有 `SousElements` / `_ShortDatabaseName`；本类 5 个实例**都没填**（NDF 上只有 1 个属性）。

### 6.2 属性注册：`ListeRotor` 是 `evector<refptr<TGfxDescriptorRotor>>`，偏移 `+0x2C`

- 类上下文：`0x96a760` 以类名串 `0x19919a8='TGfxDescriptorRotorPack'` 创建类元数据（global `0x202d478`）。
- 属性注册函数 **`0x970a30`**：`push 0x2c; push 0; push 0x19919c0 ('ListeRotor'); call 0x964450` → 属性对象；随后构造 vtable `0x1992670` 的对象：
  `TPropertyFastAndDumbReadWriteField<evector<refptr<TGfxDescriptorRotor>, allocator<…>, TMemoryDomainTag>>`，`[+0x10]=4, [+0x20]=4`，`call 0x5658a0` 入类属性表 → **ListeRotor @ +0x2c**。
- 读方的偏移：`0xE136D0` 用 `pack+0x34` 取**数组指针**、`pack+0x38` 取**项数**（同形 `evector` 布局：字段 `+8` = 数据指针，`+0xC` = 项数）。
- ⚠️ **EXE 异常项**：同一 `0x970a30` 在 ListeRotor 之后还注册了第二个对象，vtable `0x1992328` = `TProperty<MVTGfxDescriptorRotorPack>`，名串 `0x19919cc = 'TransitionDuration'`（`[+0x10]=4, [+0x20]=4`；也进 `0x5658a0` → 同一类表 `0x202d478`）。NDF 的 PROP 段里本类只有 `ListeRotor`，5 个对象也都没有这个字段。**语义不明** → open_questions。

### 6.3 读点：工厂 `0xE136D0`（`TCosmeticRotorPortingDesc` vtable 里的方法）

`TCosmeticRotorPortingDesc` 的 vtable 在 `0x19D7B44`（COL `0x1BDEF7C`，13 个方法；`0xE136D0` 是其中之一）。这是创建**运行时旋翼算子** `TCosmeticRotorPorting` 的函数：

```text
# 0xE136D0 — 按静态反汇编整理（变量名为本报告所加）
rt = alloc(0x28)                 # vtable = 0x19d7b80 (TCosmeticRotorPorting)
rt.operatorId = desc[0x0C]       # OperatorId
p  = desc[0x10]                  # RotorPack 指针（refptr → TGfxDescriptorRotorPack）
arr = p[0x34]                    # ListeRotor 数组指针（refptr<TGfxDescriptorRotor>[]）
n   = p[0x38]                    # ListeRotor 项数
rt.items = alloc(n * 0x14)       # 运行时转子数组（item 0x14 字节）
rt.count = n                     # rt+0x14
for i in range(n):
    rt.items[i].desc  = arr[i]   # item+0x00 = TGfxDescriptorRotor*
    rt.items[i].angle = 0        # item+0x0C = 累计角 float
    rt.items[i].flags = 0        # item+0x10 / +0x11 两个字节
rt.pack = p                      # rt+0x18 = RotorPack 指针（缓存；用途未追清）
# rt+0x1C=0, rt+0x20=1.0, rt+0x24=1.0 初始化
```

要点：

- **项数来自 `ListeRotor` 的 count（`pack+0x38`）**，不是固定 2；这支持“可变长列表”“4 项 FPV 先例”的静态解读。
- 运行时只保存 **rotor 描述符指针** 到 item[0]；后续 0xE143D0 / 0xE11AF0 只读这个指针指向的 rotor 对象，**不再读 pack**。所以 ListeRotor 是**创建时输入**（改 NDF 要重新载入），也没有每帧遍历列表字符串之类的问题。
- 数组被分配成 `n * 0x14` 字节；计数循环没看到对 n 的硬上限。

### 6.4 后续消费（验证“ListeRotor 的项就是运行时转子”）

`TCosmeticRotorPorting` vtable `0x19D7B7C`（COL `0x1BDEFE0`）的 6 个方法：`0xE113C0, 0xE143D0, 0x4D7EA0, 0xE11AF0, 0x5C6100, 0xE12AE0`。

| 方法 | 作用（读的是 item[0]→rotor 对象） |
|---|---|
| `0xE143D0` | 逐 item：`rotor+0x42`（BladesBoneName）→骨索引→item[4]；`rotor+0x40`（RotorBoneName）→item[8] |
| `0xE11AF0` | 逐 item：`rotor+0x30` RotationSpeed（×2π/60→rad/s、mod 2π）、`+0x34..3c` RotationAxis（z→y→x）、`+0x2c` NbBlade（π/2 阈值分支），写 item[4] 的骨矩阵 |
| `0xE12AE0` | 逐 item：读 `rotor+0x44`（BlurActionId 列表）并按 item[0x10]/[0x11] 切换模糊 |

→ 本类只是把 `n` 个 rotor 指针交给运行时；**每个 item 的所有数值都来自 `TGfxDescriptorRotor`**。详见 [TGfxDescriptorRotor.md](TGfxDescriptorRotor.md)。

### 6.5 地址速查

| 项 | VA |
|---|---:|
| RTTI 名 / TDR | `0x1E8EF88` / `0x1E8EF80` |
| COL / CHD | `0x1B84510` / `0x1B84524` |
| vtable（COL 槽 / 方法表） | `0x1991910` / `0x1991914`（14 方法） |
| 类上下文 `0x96a760`；属性注册 `0x970a30` | — |
| ListeRotor 名字串 / 类名串 | `0x19919c0` / `0x19919a8` |
| evector 属性对象 vtable / TProperty 属性对象 vtable | `0x1992670` / `0x1992328` |
| `TCosmeticRotorPortingDesc` vtable / COL | `0x19D7B44` / `0x1BDEF7C` |
| **工厂 `0xE136D0`** | `0xE136D0` |
| `TCosmeticRotorPorting` vtable / COL | `0x19D7B7C` / `0x1BDEFE0` |
| 骨解析 / 旋转更新 / 模糊切换 | `0xE143D0` / `0xE11AF0` / `0xE12AE0` |

---

## 7. 怎么用 / 怎么改

### 7.1 看 / 找

- `/unit` 面包屑：`Unit → Modules['ApparenceModel'] → Depiction → DepictionTemplate → Operators[i]`（按 `OperatorId='Rotors'` 找，不按下标）→ `RotorPack` → **本类** → `ListeRotor[0]/[1]` → rotor。
- 本类 / 5 个包 / 10 个 rotor 都**没有名字**（无 `ClassNameForDebug`、top=False）；只能按 id 或顺着引用找：pack=`89824 89837 89851 90191 90563`，operator=`74518 74534 74560 75132 75770`，rotor=`100161 100162 100172 100173 100181 100182 100338 100339 100483 100484`。
- 当前 `data/editor/project.json` 是 T-34 草稿，**不含任何 rotor 对象**；要在 `/unit` 里看/改旋翼，先把直升机外观链导入/克隆进 project。

### 7.2 只改一架：逐层 clone（顺序别乱）

1. 选目标单位（模板本来就是每单位私有：262 模板 = 262 单位）；找其模板 `Operators[i]` 的 `TCosmeticRotorPortingDesc`。
2. **clone 两个 `TGfxDescriptorRotor`**（改数值/骨名/键）。
3. **clone `TGfxDescriptorRotorPack`**，把 `ListeRotor` 指向 2 个新 rotor。
4. **clone `TCosmeticRotorPortingDesc`**（`OperatorId` 保持 `'Rotors'`），`RotorPack` 指向新 pack。
5. 模板的 `Operators[i]` 改为新 operator（只回接这一架）。
6. 若改的是 FX（`BlurActionId` 键 / `parPale*` / `SousMobile`）：还要 clone `TSequencingActionHappening → TActionDescriptorLaunchEffetOnSousMobile → TActionCall`（→ `TConstantInteger`）整条链；因为 FX happening 目标也被多模板共用。

> 只测某一架且不想 clone：`#75770`（Mi-28A）的 operator/pack/2 rotor 是私有链（1 架），可临时改；但仍是原版对象，事后要还原。

### 7.3 想改什么 → 动哪里

| 目标 | 动哪里 | 说明 |
|---|---|---|
| 改转速 / 方向 | rotor.`RotationSpeed` | RPM；符号=方向；见 rotor 深档 |
| 改旋转平面 | rotor.`RotationAxis` | 原版全 (0,0,1) |
| 换骨 / 改模糊键 | rotor.`BladesBoneName` / `RotorBoneName` / `BlurActionId` | 骨名必须对模型真实存在；键必须对模板 Actions |
| 增/减一路旋翼 | **本类 `ListeRotor`**（加/删项） | 原版恒 2；FPV 4 项静态先例；空/1 项未测 |
| 换整套转子参数 | operator.`RotorPack` 指另一已有 pack，或把本类 clone 后改 ListeRotor | 原版 operator 共享，改前 clone |
| 改模糊尺寸/数量 | 模板 Actions 的 `FX_Helice_n` 链 | 与 pack 无关；共享，先 clone |
| 改起转/切换阈值 | rotor.`NbBlade` | 不是真实叶片数；见 rotor 深档 |

### 7.4 加旋翼 / 改成 4 项：rd_mod FPV 的做法（静态先例，未实机）

`archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py` L333–345：

```python
for index, direction in enumerate((-1, 1, 1, -1), 1):
    rotor = e.clone(100161, f'quad-rotor/{index}')
    e.patch(rotor, NbBlade=3, RotationAxis=[0.0, 0.0, 1.0],
        RotationSpeed=direction*visuals['rotation_speed'],    # 1200
        BladesBoneName=f'FPV_Rotor_{index}', RotorBoneName=f'FPV_Motor_{index}',
        BlurActionId=[])
    rotors.append(ref(rotor))
pack = e.clone(89824, 'quad-rotor-pack')
e.patch(pack, ListeRotor=rotors)                 # ← 本类；4 项
operator = e.clone(74518, 'quad-rotor-operator')
e.patch(operator, RotorPack=ref(pack))
```

`verify_data.py` L112–120 断言 `quad-rotor-operator.RotorPack == quad-rotor-pack`、`quad-rotor-pack.ListeRotor == [quad-rotor/1..4]`，以及各 rotor 的 `NbBlade=3`、骨名、±1200、`BlurActionId=[]`。**`fpv.md` L409 明确：四轴持续匀速转动仍待用户验收**——这是静态回读通过，不是实机确认。

### 7.5 校验清单

- 该模板的 `Operators[i]` 是否确实指到新 operator（OperatorId 仍 `'Rotors'`）？新 operator.RotorPack 是否指到新 pack？
- 新 pack.ListeRotor 的长度、每项目标 class 是否 `TGfxDescriptorRotor`、有无空引用/重复？
- 原共享 operator 的入度是否仍是 62/177/8/15/1（没有误改原包/原 operator）？
- 改 `RotorBoneName` → 同步模板 Actions 里 `FX_Helice_n` 的 `SousMobile`；`BlurActionId` 的键必须在同模板 Actions 里同名（262/262 正常模板有 `FX_Helice_1/2`，孤儿 `#114918` 没有）。
- 一次只动一个字段；所有实验先 clone，保还原点。

---

## 8. 坑

1. **不是模块**：只在 `TDepictionTemplate.Operators[i]` 的 `TCosmeticRotorPortingDesc.RotorPack` 后面；没有 `ControllerName`，不能从单位 `Modules` 直接找到它。
2. **共享在上层 operator**：5 operator 覆盖 263 模板/262 架；直接改 `#89837.ListeRotor` → 176 架一起变；`#89824` 62 架；`#90191` 15 架；`#89851` 8 架；`#75770` 只 1 架。改前逐层 clone（2 rotor→pack→operator→template.Operators[i]）。
3. **“pack 入度 1” ≠ 可原地改**：引用它的 operator 是共享的；只 clone operator 而 RotorPack 仍指原包，或只 clone pack 但 operator 仍指原包，都不生效/仍共享。
4. **5 包只有 3 种取值**：`#89824≡#89851`、`#89837≡#90563`、`#90191` 独立。别从数值相同推断对象相同，也别找所谓“主/尾”或“功能差异”。
5. **原版 2 项是库存事实，不是硬上限**：运行时按 count 循环（0xE136D0），rd_mod 有 4 项静态先例；但 0/1/3+/重复/空项**都未实测**，别拿未验证长度直接上正式 mod。
6. **包里没有数值**：不要在 pack 上找 `RotationSpeed/RotationAxis/NbBlade/骨名/BlurActionId`——都在 `ListeRotor` 指向的 `TGfxDescriptorRotor`。pack 也没有 `OperatorId`；`'Rotors'` 是上层 operator 的值。
7. **ListeRotor 是创建时输入**：0xE136D0 把它复制成运行时 item 数组；之后 0xE11AF0 只用复制后的 rotor 指针。改 NDF 要重新载入，别指望去热改已载入的运行时对象。
8. **空 ListeRotor ≠ 已证实的关闭旋翼**：rd_mod FPV 关的是每个 rotor 的 `BlurActionId=[]`（不是清空 pack）。空表的后果未测，可能无旋翼也可能崩溃/异常；先用 PACK-T1 验证。
9. **别塞空引用/重复 rotor**：原版 5/5 都是 2 个不同目标；运行时会按 item 指针解 `rotor+0x42/+0x40`（骨名）与 `+0x30`（转速），空项很可能崩；重复项会同一根骨写两次，行为未知。
10. **263 模板 ≠ 262 单位**：唯一多出的是无主 `#114918`（carrier `#114917` 0 入边，用 `#74534`），且它缺 `FX_Helice` Actions——别照它抄“FX 可省”。
11. **#55675 的 rotor 在 Operators[4]**：AH-1 Cobra Sidewinder #20305 的模板以 3 个 Hinge 开头；全库 rotor 下标 2=159/3=103/4=1。只按类 / `OperatorId='Rotors'` 找，不按下标。
12. **`#90191` 不是主+尾**：15 架串列双旋翼（CH-46/47/147、CH-47C、Hkp 4A、KV-107…）的 `ListeRotor[0]/[1]` 是两副反向主旋翼（242/−242）。不要拿“尾旋翼 968”的直觉套。
13. **旧统计 561 是口径问题**：262 直接 + 299 经 `TTransportableModuleDescriptor.TransportListAvailableForSpawn` 间接 → 反向 BFS 561；真实直接单位 262。详见 §4.6。
14. **T-34 / 陆上 / 固定翼不适用**：T-34 #19914 的 295 可达对象 0 命中；279 个固定翼模板 0 rotor operator；给非直升机加旋翼只有 rd_mod 静态先例、未实机验收。
15. **基类字段别补**：`TGfxDescriptor.SousElements/_ShortDatabaseName` 在本类 5 个实例都不填；NDF 里本类只有 `ListeRotor`。
16. **EXE 的 `'TransitionDuration'`**：在 NDF 中不存在（PROP 段/5 个对象都没有）；不要往对象里写这个字段；语义未明。
17. **角色别对调**：pack = “几路旋翼、哪几个 rotor 对象”；rotor = “怎么转/转多快/转哪根骨/模糊 FX 键”。
18. **无名字**：5/5 `top=False`、无 `ClassNameForDebug`；只能按 id 或引用找。
19. **id 邻近不代表层级**：pack 在 89xxx 的外观资源区、rotor 在 100xxx 区；邻近的 `TDepictionTemplate #89825` 不是它的子对象。
20. **项目当前没有旋翼对象**：`data/editor/project.json` 是 T-34 草稿；先导入/克隆目标直升机链。实验只在副本上做。

---

## 9. 实验规格（全部 `not_run`；由 lead 统一测试通道执行；本次未启动游戏）

| ID | 改法 | 判据 / 预期 |
|---|---|---|
| **PACK-T1** | A109 `#20295` 的 `#55619.Operators[2]`：clone `#74518`→C、clone `#89824`→P、clone 2 rotor；令 **P.ListeRotor=[]**、C.RotorPack=P、回接模板；对照：P.ListeRotor=[R0,R1]。进遭遇战看悬停/飞行 | 全部旋翼不转且无模糊 → 列表项数是运行时通道的唯一来源，空表可关闭旋翼；仍转/崩溃 → 有回退/缓存或空表不安全 |
| **PACK-T2** | 同 clone 链；P.ListeRotor=[clone-of-#100161]（只保留主旋翼项，−242）；回接 | 只主旋翼转、尾旋翼停 → 1 项可用且 n 由列表决定；两路照旧 → 有第二条路径/缓存 |
| **PACK-T3** | 按 rd_mod FPV 做 4 项（clone #100161×4 → NbBlade 3、±1200 交替、FPV_Rotor_n/FPV_Motor_n、BlurActionId=[]）；clone `#89824` 改 ListeRotor 4 项；clone `#74518` 的 RotorPack 指新包；模板只挂该 op | 4 个旋翼都出现/各自转 → ListeRotor 可变长（与 0xE136D0 的循环一致）；仍只有 2 路/异常 → 硬编码或骨架约束 |
| **PACK-T4** | clone A109 链；把 P.ListeRotor 设成 `[clone-of-#100162, clone-of-#100161]`（反转顺序），回接 | 外观与原版一致 → 顺序只是遍历顺序、无槽位语义；主尾互换/异常 → 按 index 有特判 |
| **PACK-T5** | 在可还原副本上**直接**把 `#89837.ListeRotor` 从 [100172,100173] 改成 [100172]；抽看 AH1_Cobra #20304、MI_8T #20462、Ka-50 #20395 | 三架（及同组）都只剩主旋翼 → 证实改包经共享 operator 波及 177 模板/176 单位；只一架变 → 有按单位缓存 |
| **PACK-T6** | clone `#74518`→C1，只把 C1.RotorPack 指 `#89837`（只读，不改包），回接 `#55619.Operators[2]`；对照原版 A109（−242/968） | A109 主旋翼 −242→+242、尾 968 不变 → RotorPack 在实例化时真被读取（0xE136D0 读 desc+0x10）；不变 → 指针被缓存/未读取 |
| **PACK-T7** | 按标准链 clone A109 的 operator/pack/2 rotors；新 pack.ListeRotor=[clone-of-#100161]（1 项），回接；看 A109 #20295 与同属 #74518 的 UH1H_Huey #20527 | 只有 A109 尾旋翼停、UH-1H 仍两路；原 #89824.ListeRotor 仍 2 项、#74518 入度仍 62 → clone 流程正确 |
| **PACK-T8** | 把 clone 的 #74518→C2（仍指共享 #89824）挂到 UH1H #20527 的 clone 模板；此时 #89824 被原 #74518 与 C2 两个 operator 引用（原版 1:1 无此例）；再把 #89824.ListeRotor 临时改 1 项，看两架 | 两架都转、改 1 项两架都受影响 → pack 可被多 operator 共享；后接入无效/崩溃 → 实例化对 1:1 有约束 |

完整 what/result 见 JSON `tests`。

---

## 10. 不确定项（完整 12 条见 JSON `open_questions`）

1. **0xE136D0 的调用时点/频率**：它把 pack 的 ListeRotor 复制成 runtime item 数组；推测在创建 TCosmeticRotorPorting 时每次模板实例化/单位生成调一次。之后 0xE11AF0 只读复制后的数组（本轮只找到这个读 desc+0x10 的读点）。因此改 ListeRotor 后是否需要重新加载/重进遭遇战未实测；运行时有没有重建/热重载机制未知。
2. **空/1/3+ 项、重复 rotor、空引用**的行为未知；原版 5/5 恒 2；FPV 4 项只有静态回读；能否安全用空表关旋翼需 PACK-T1..T3。
3. **项数上限**：0xE136D0 按 count 分配 `0x14*n` 字节并逐项复制，未见硬上限/下限判断；大项数的性能/骨骼限制未测。
4. **顺序语义**：0xE136D0 顺序复制，0xE143D0/0xE11AF0 逐项按各自描述符处理，未见按 index 0/1 的特判；HUD/编辑器是否依赖顺序未定（PACK-T4）。
5. **EXE 第二个注册名 `'TransitionDuration'`**（`TProperty<MVTGfxDescriptorRotorPack>`，0x1992328，名串 0x19919cc）不在 NDF 的 PROP 段、也不在任何对象上；是引擎内部/遗留/隐藏字段/编辑器元数据？有没有运行时效果？未知。
6. **runtime+0x18 缓存 pack 指针**（0xE136D0 写入）之后谁读？可见的 0xE143D0/0xE11AF0/0xE12AE0 没看到它被用；是保引用防悬空，还是留给 blur/重建，未知。
7. **是否有第二个消费 pack 的引擎路径**（不经 0xE136D0 虚方法，例如编辑器预览/重载/静态反射）？本轮只枚举 NDF 引用图 + RTTI 定位到的函数；图外硬编码路径不能排除。
8. **为何 5 包分为这 5 组**；为何 Mi-28A 单独 `#90563`（与 `#89837` 取值等价）、`#74518/#74560` 也等价——历史遗留还是为单独调参留私有链？没有设计文档。
9. **一包多 operator** 的效果（PACK-T8）；原版每包恰 1 入边。
10. runtime item 的 `[item+0x10]/[item+0x11]` 字节与 `0xE12AE0` 的 BlurActionId 切换机制属 rotor 层；含义见 rotor 深档。
11. **NDF 属性顺序 ≠ EXE 内存序**：本类 NDF 只有一个 ListeRotor，EXE 属性偏移 +0x2c（不是 0），且父类 TGfxDescriptor 的 `SousElements/_ShortDatabaseName` 未被 NDF 填充；别的工具/版本重建时不要假设字段在 0。
12. **编辑器支持**：/unit 对象页/克隆器是否覆盖“非模块 operator 的深层 clone”本轮未验证（只做了静态档案，未动项目、未改 NDF）。

---

## 11. 来源

**仓库文档**
- `docs/modules/DEEP_PLAN.md` §2（格式 / 验收标准）
- `docs/modules/00-overview.md` L55/L60/L69（外观链；共享是常态，改前 clone）
- `docs/modules/03-visual.md` L7–11、L92–128（TApparenceModel / THeliApparence / TDepictionTemplate / Operators / Actions）
- `docs/UNIT_SCHEMA.md` L432（`TGfxDescriptorRotorPack | 5 | 1 | ListeRotor`）、L431（TCosmeticRotorPortingDesc）、L405（TGfxDescriptorRotor）、L278/L282（模板/载体）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7（L355–388）/ §4（L484–496）
- `docs/NDF_DATA_GRAMMAR.md` L183/L194/L503（TDepictionTemplate.Actions / 外观链）
- `docs/modules/deep/TGfxDescriptorRotor.json` + `.md`（batch22：10 rotor、6 属性、RPM、BlurActionId/FX 链、0xE11AF0/0xE143D0）
- `docs/modules/deep/TCosmeticRotorPortingDesc.json` + `.md`（batch24：5 operator、OperatorId='Rotors'、RotorPack→pack、263 模板/262 单位）
- `docs/modules/deep/TDepictionTemplate.md` L126/L238（Operators 14,168 项、16 类，RotorPorting 263 条；OperatorId 与 Actions 键）
- `docs/modules/deep/THeliApparenceModuleDescriptor.md` §5.2–5.3（L126–146：5 operator / 5 pack / 2 rotor / 3 组速度、262 单位、孤儿）
- `docs/modules/deep/TGfxDescriptor.md` / `TGfxBuilder.md` L163（同名基类 / 同名前缀族）
- `docs/modules/deep/TCosmeticHingeOperatorDesc.md` L168–176（#55675 的 rotor 在 [4]）

**社区 / 源码归档**
- `archive/research/rd_mod-src/fpv.md` L139–141、L409（FPV 四轴：4 个原生 rotor、pack、operator；BlurActionId=[]；游戏内旋转待验收）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L266–273（叶片数、转轴、转速、模糊 FX、骨名硬约束）
- `archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py` L333–345（clone #100161 ×4 → pack #89824.ListeRotor 4 项 → operator.RotorPack 新包）
- `archive/research/rd_mod-src/development/tools/runtime/fpv/verify_data.py` L112–120（RotorPack 指向新 pack、ListeRotor 4 项断言）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_FPV_Visual_CHI.unit.wsd` L329–352（原始文本 NDF 的 RotorPack → ListeRotor[2] 写法）
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（查过：只有 Models/LODs/Animation；Rotor/ListeRotor/RotorPack/RotationSpeed 0 命中）

**数据 / 逆向**
- `data/reports/schema_reference.json`、`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 385,763 引用）、`core/ndf.py` 的 `Model`（只读；全量重算脚本在 `%TEMP%`，未入仓）
- `archive/shelved/reverse_engineering/re_rtti.txt` L5780–5781 / L9784–9805（TGfxDescriptorRotorPack RTTI、`refptr<TGfxDescriptorRotorPack>` 的 Property traits）
- `WarGame3.exe`（`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B，只读静态：PE + capstone）RTTI/COL/CHD/vtable、类属性注册 `0x96a760`/`0x970a30`、工厂 `0xE136D0`、`0xE143D0`/`0xE11AF0`/`0xE12AE0`（地址见 §6.5）
- `archive/shelved/bigmek_data/schema/property_classification.json`、`editor_property_map.json`、`all_units_property_stats.json`、`docs/UNIT_PROPERTY_SCHEMA.md` L233（旧 `units_using=561`；本轮已用反向 BFS 拆为 262 直接 + 299 间接）
- `web_search`（2026-12-22）关键词：`"TGfxDescriptorRotorPack"`、`"ListeRotor" Wargame Red Dragon`、`"TGfxDescriptorRotor" OR "RotorPack" Wargame Red Dragon mod`、`Wargame Red Dragon helicopter rotor NDF mod RotationSpeed` —— **无相关社区结果**（只返回无关的 SdfIcon、wiki、贴吧修改教程等）
