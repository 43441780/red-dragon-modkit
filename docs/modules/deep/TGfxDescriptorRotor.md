# TGfxDescriptorRotor · 图形描述符·旋翼（旋翼叶片 / 转速 / 旋转轴 / 模糊 FX）

> **状态**：`needs_test`（静态结构 2026-12-21；全部 11 条 tests `not_run`） · **置信度**：确定（数据与 EXE 静态）
> 机器可读版：[TGfxDescriptorRotor.json](../../../data/modules/deep/TGfxDescriptorRotor.json) · 作者 `deep-gfxrotor` · 2026-12-21
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类 / 385,763 ObjectReference）只读全量重算 + `data/reports/schema_reference.json`；EXE 只读反汇编。**未启动游戏、未改 NDF。**

## 0. 一句话

**`TGfxDescriptorRotor` 是旋翼的“叶片节点”参数：一项 = 一根被转的叶片骨 + 桨毂骨 + 转速(RPM) + 旋转轴 + 模糊动作键。** 全库只有 **10** 个节点，按 **5 个 `TGfxDescriptorRotorPack`** 两两成对（多数 = 主旋翼 + 尾旋翼；15 架串列双旋翼 = 两个主旋翼），经 **5 个 `TCosmeticRotorPortingDesc`（OperatorId='Rotors'）** 挂在 **262 架直升机的 `TDepictionTemplate.Operators`** 里。本类 **0 条 ObjectReference 出边、0 共享**（每个节点恰好 1 条入边）；共享发生在上一层 operator（#74534 → 176 架）。

- 取值全部固定成两种“节点形状”：slot 0 = `NbBlade 5 / Helice_LS_1 / Bloc_Moteur_1 / FX_Helice_1`；slot 1 = `2 / Helice_LS_2 / Bloc_Moteur_2 / FX_Helice_2`；`RotationAxis` 全 `(0,0,1)`；`RotationSpeed` 只有 **−242 / +242 / 968** 三个值，组成 **3 种配对**。
- 5 个 operator 只有 **3 种**不同取值：`(−242, 968)` 70 架、`(242, 968)` 177 架、`(242, −242)` 15 架（后者的两槽都是主旋翼，串列双旋翼）。
- **单位已由 EXE 反汇编坐实**：更新函数把 `RotationSpeed` 乘 **2π/60 = 0.104719758** 转成 rad/s，再按 **2π** 取模 → **RPM**，符号 = 方向；主旋翼 242 RPM ≈ 4.03 圈/秒，尾旋翼 968 ≈ 16.13 圈/秒（4 倍）。
- `BlurActionId` 是**字符串键**不是对象引用：`['FX_Helice_1']/['FX_Helice_2']` → 同模板 `Actions` 的同名键（262/262 模板都有）→ 挂在 `SousMobile`（=`RotorBoneName`，524/524 全等）上的模糊盘 FX。
- `NbBlade` **不是真实桨叶数**：原版恒 5/2，而模板 FX 的 `parPaleCount` 是 2–11；EXE 里它只参与「`|NbBlade × 本帧角增量| > π/2`」的矩阵分支（推测：高速时隐藏真实叶片、交给模糊盘）。

---

## 1. 数据速览

| 项 | 数 | 说明 |
|---|---:|---|
| `TGfxDescriptorRotor` 实例 | **10** | `#100161 #100162 #100172 #100173 #100181 #100182 #100338 #100339 #100483 #100484`（id 簇 100xxx） |
| 声明属性 | **6** | `NbBlade, RotationAxis, RotationSpeed, BladesBoneName, RotorBoneName, BlurActionId`；10/10 全填，无缺省、无额外属性 |
| 实例形态 | 10× `top=False`，无 `ClassNameForDebug` | 嵌套参数对象，按名字 `find()` 找不到 |
| `TGfxDescriptorRotorPack` | **5** | `#89824 #89837 #89851 #90191 #90563`；每包 `ListeRotor` 恰 2 项 |
| `TCosmeticRotorPortingDesc` | **5** | `#74518 #74534 #74560 #75132 #75770`；`OperatorId` 全=`'Rotors'` |
| 入边（ObjectReference） | **10** | 全部来自 `TGfxDescriptorRotorPack.ListeRotor[0]/[1]`；每 rotor 恰 1 条 |
| 出边（ObjectReference） | **0** | 6 个属性全是标量 / Vector / TableString / List\<TableString\> |
| 经 operator 到达的模板 | **263** | 逐 operator 62 / 177 / 8 / 15 / 1；每个模板恰 1 个 rotor operator |
| 经模板到达的单位 | **262** | 1 模板 = 1 单位；= 全库全部 262 架直升机（`TMouvementHandlerHelicopterDescriptor` 单位） |
| 孤儿模板 | **1** | `#114918`（carrier `#114917` 0 入边）使用 `#74534`；Actions 缺 `FX_Helice_*`；别当模板 |
| 值签名 | 2 种节点 / 3 种配对 | 见 §3 |

---

## 2. 声明属性逐项（6 个）

`key_fields` 已覆盖全部 6 个声明属性；下表是速查，逐字段细节在后面。

| 属性 | 类型 | 填充 | 取值分布（10 实例） |
|---|---|---:|---|
| `NbBlade` | UInt32 | 10/10 | **5**（slot 0 的 5 个）/ **2**（slot 1 的 5 个） |
| `RotationAxis` | Vector | 10/10 | 全 `(0.0, 0.0, 1.0)` |
| `RotationSpeed` | Float32 | 10/10 | **−242.0 ×3 / 242.0 ×3 / 968.0 ×4** |
| `BladesBoneName` | TableString | 10/10 | `Helice_LS_1` ×5（slot 0）/ `Helice_LS_2` ×5（slot 1） |
| `RotorBoneName` | TableString | 10/10 | `Bloc_Moteur_1` ×5（slot 0）/ `Bloc_Moteur_2` ×5（slot 1） |
| `BlurActionId` | List | 10/10 | 长 1：`['FX_Helice_1']` ×5 / `['FX_Helice_2']` ×5 |

NDF 属性顺序：`NbBlade, RotationAxis, RotationSpeed, BladesBoneName, RotorBoneName, BlurActionId`。
EXE 内存偏移顺序（见 §6.2）：`NbBlade +0x2C, RotationSpeed +0x30, RotationAxis +0x34..+0x40, RotorBoneName +0x40, BladesBoneName +0x42, BlurActionId +0x44` —— 两个顺序不同，别混。

### 2.1 `NbBlade` — UInt32，恒 5 / 2，**不是真实叶片数**

- 名义含义：schema 直译“数量桨叶”。10/10 填入，值恒为 slot 0 = 5、slot 1 = 2。
- 反证「真实叶片数」：同组里既有 2 叶的 UH-1/AH-1、5 叶的 Mi-8/17、3 叶的 CH-47，还有共轴 Ka-50/52 —— 全部 `NbBlade=5/2`。**真正决定模糊贴图叶片数的是模板 Actions 的 `parPaleCount`**（524 次调用分布 2–11，5 只出现 87 次；见 §4.5）。
- EXE 里的唯一已见用途（`0xE11AF0`）：uint→double 后乘「本帧角增量」，取绝对值与 **π/2（0x194B4C4=1.5707964）** 比较，超过时把 `[item+0x11]=1` 并给叶片骨写**全零矩阵**（否则写算出来的旋转矩阵）。**推测**：叶片每帧转得太快（`NbBlade × 角增量 > 90°`）时隐藏真实叶片，让 `BlurActionId` 的 FX 显示模糊盘。
- 改法/坑：改它不会把模型桨叶数改成 N，只可能挪「转多快开始切模糊」的阈值；`0/1/大值` 的后果未测。要改真实叶片表现去改模型骨与 `parPaleCount`。原版 5/2 是“常量占位”的可能性很高。

### 2.2 `RotationAxis` — Vector，全 `(0.0, 0.0, 1.0)`（局部 Z 轴）

- 10/10 完全相同：`(0, 0, 1)`，即模型局部 **Z 轴（竖轴）**。
- EXE `0xE11AF0` 读 `+0x34`(x)/`+0x38`(y)/`+0x3C`(z)：**依次**判 z→y→x，非零分量分别调用 `0x541130`（绕 Z）/`0x541090`（绕 Y）/`0x540FF0`（绕 X）构造旋转矩阵。它**不是**任意轴角/四元数：非轴对齐向量会得到逐分量组合旋转（未测）。
- 改法：保持 `(0,0,1)`；换 `(1,0,0)`/`(0,1,0)` 是换旋转平面。不要写角度、不要写非单位向量。

### 2.3 `RotationSpeed` — Float32，单位 **RPM**；符号 = 方向

- 取值：`−242.0 ×3`、`242.0 ×3`、`968.0 ×4`。成对见 §3。
- **单位证据（本轮新，EXE 静态）**：`0xE11AF0` 把该 float 乘 **`0x19D7D50 = 0.104719758 = 2π/60`** 得到 rad/s，累加进 `[item+0xC]` 的角度，再按 **`0x194B4EC = 6.283185482 = 2π`** 取模。角增量 = **spinState³ × RotationSpeed × 2π/60 × (帧步长/24)**。`2π/60` 就是 rpm→rad/s 的换算因子，所以 **RPM**（不是度/秒、不是倍率）。rd_mod 的 DATA_MODEL 也写“−242 / 968 rpm”，其 fpv README 措辞谨慎（“未擅称 RPM”）—— 本轮找到常数后才升为“EXE 静态支持”。
- 量级：主 242 RPM ≈ **4.03 圈/秒**；尾 968 RPM ≈ **16.13 圈/秒**（4 倍）；负号 = 反向。`0` 预期停转（未测）。
- **起转不是瞬间**：`[this+0x1C]` 是 0..1 的 spin state，按 **三次方** 进角速度；`[this+0x24]=1/max(param,1e-5)`，参数来自 `0x1492EC0/0x1492C50` 读取的运行时字段（`+0x84/+0x88/+0x8C`，属谁未定）。还有未声明的 `[desc+0x14]` float 参与起转累加。
- 改法：改 magnitude = 改转速；改符号 = 翻方向（未测）。主/尾桨配对、串联双旋翼的 ± 等值关系要保持。**这是纯外观，不影响机动/极速**（机动在 `TMouvementHandlerHelicopterDescriptor`）。

### 2.4 `BladesBoneName` — “被转的叶片骨”，`Helice_LS_1` / `Helice_LS_2`

- 10/10：slot 0 全是 `Helice_LS_1`；slot 1 全是 `Helice_LS_2`。
- 运行时：`0xE143D0` 从描述符 **`+0x42`** 取 16-bit TableString id → 经 `0x146DBE0` 解析成骨骼索引 → 存进运行项 `[item+4]`；`0xE11AF0` 最后把旋转矩阵写给这个骨（`0x6A5B50`）。是**真正被旋转**的那根骨。
- 改法：必须等于模型骨架（Ase2NdfBin/FBX）里真实存在的骨骼名，逐字一致；拼错/改名预期不转或报错（未测）。不要与 `RotorBoneName` 对调（角色不同）。

### 2.5 `RotorBoneName` — “桨毂 / 父参考系骨”，`Bloc_Moteur_1` / `Bloc_Moteur_2`

- 10/10：slot 0 = `Bloc_Moteur_1`；slot 1 = `Bloc_Moteur_2`。
- 运行时：`0xE143D0` 从 **`+0x40`** 取字符串 id → `[item+8]`；`0xE11AF0` 先取它的矩阵（`0x6A4D60`）当基准，叠加旋转后写叶片骨。决定轴的是 `RotationAxis`，它只是**父框/挂点**。
- 模板 `Actions` 的 `FX_Helice_n` 链里 `SousMobile` 也写这个名字：**524/524 条全等**（262 模板 × H1/H2）。改它必须同步 Actions 的 SousMobile。
- 改法：必须与骨架一致；改前先 clone 整链。

### 2.6 `BlurActionId` — `List<TableString>`，`['FX_Helice_1']` / `['FX_Helice_2']`

- 10/10 都是**长度 1** 的字符串列表（**不是 ObjectReference**）。slot 0 → `['FX_Helice_1']`；slot 1 → `['FX_Helice_2']`。
- **匹配关系**：`TDepictionTemplate.Actions` 的键也是列表，原版唯一写法就是单元素 `['FX_Helice_1']` / `['FX_Helice_2']`；**262/262 个正常模板都有这两个键**（唯一没键的是孤儿 `#114918`）。
- **FX 链**：`Actions['FX_Helice_n']` → `TSequencingActionHappening`（H1 **28** 个不同目标 / H2 **32** 个，最多被 40/41 个模板共用）→ `TActionDescriptorLaunchEffetOnSousMobile` → `TActionCall`：
  - `Action = TRAN[122]` `SFX_Tir_CanonAP_3_Instant_02_LR`（名字带 CanonAP 但被旋翼模糊复用；`TConstantInteger` 档案也记了这一点）
  - `NamedParams = { parPaleLength: TConstantInteger, parPaleCount: TConstantInteger }`
  - **`SousMobile` = `Bloc_Moteur_1`/`Bloc_Moteur_2`（262/262 = `RotorBoneName`）**
  - 样本：模板 `#55619` 的 `FX_Helice_1 → #74521 → #89826 → #100166`，`parPaleLength=1419`、`parPaleCount=4`；`FX_Helice_2 → #74522 → #89827 → #100167`，`237 / 4`。
- 改法：改键名 → 同步模板 Actions；`BlurActionId=[]` 可关模糊（**rd_mod FPV 四轴先例**，`verify_data.py` 断言 `not rotor['BlurActionId']`）；改 `parPaleLength/Count` 要 clone 共享 FX 链。**具体谁在何时读这个字段、模糊是常开还是按速度触发，本轮未在反汇编中定位**（§10）。

### 2.7 附：基类 `TGfxDescriptor` 的字段（本类 NDF 上**没有**）

EXE RTTI 显示 `TGfxDescriptorRotor : TGfxDescriptor`，基类有 `SousElements`(MapList) / `_ShortDatabaseName`(TableString)。但 **10 个 rotor 实例都只设 6 个声明属性**，没有 SousElements、没有短名（也无 `ClassNameForDebug`）；不要把它和 `TGfxDescriptor`（25 实例、GFx 3D 反馈面板族）混为一谈。

---

## 3. 10 实例 / 5 pack / 5 operator / 3 种速度组合

### 3.1 operator → pack → 2 rotors（主表）

| operator | OperatorId | pack | rotor[0]（speed） | rotor[1]（speed） | 模板数 | 单位数 | 组特征 |
|---|---|---|---:|---:|---:|---:|---|
| `#74518` | `Rotors` | `#89824` | `#100161` (**−242**) | `#100162` (**968**) | 62 | 62 | A109/A109_CM_ITOW、AB204B/AB206、Lynx、UH-1 系、UH-1H、Mi-17、OH-58、AS565 等 |
| `#74534` | `Rotors` | `#89837` | `#100172` (**242**) | `#100173` (**968**) | **177** | **176** | 最大组：A109 EOA、AH-1 系、Mi-8/17/24、Mi-26、Tigre、Ka-50/52、WZ-9 等；**含 1 孤儿模板 `#114918`** |
| `#74560` | `Rotors` | `#89851` | `#100181` (**−242**) | `#100182` (**968**) | 8 | 8 | AH-64/AH-64D、A129 CBT、MH-60 DAP、Rooivalk、Peten |
| `#75132` | `Rotors` | `#90191` | `#100338` (**242**) | `#100339` (**−242**) | 15 | 15 | 串列双旋翼：CH-46 / CH-47 / CH-147 / CH-47C / Hkp 4A / KV-107 … |
| `#75770` | `Rotors` | `#90563` | `#100483` (**242**) | `#100484` (**968**) | 1 | 1 | `Unit_MI28A_Havoc #20420` 专用私有链；值与 `#74534` 完全相同 |

> **3 种配对**：`(−242, 968)` = 74518+74560 → **70 架**；`(242, 968)` = 74534+75770 → **177 架**；`(242, −242)` = 75132 → **15 架**。合计 262 架。
> 5 个 operator = 3 种取值；`#74518`≡`#74560`、`#74534`≡`#75770`（数值上完全等价，但对象不同）。
> `Operators` 里的下标不是固定的：263 个模板中 rotor operator 在 index **2 (159 个) / 3 (103 个) / 4 (1 个)**；同一模板内从不出现第二个 rotor operator。

### 3.2 10 个 rotor 逐实例

| id | 槽 | pack | operator | NbBlade | RotationAxis | RotationSpeed | BladesBoneName | RotorBoneName | BlurActionId |
|---|---:|---:|---:|---:|---|---:|---|---|---|
| `#100161` | 0 | 89824 | 74518 | 5 | (0,0,1) | −242.0 | Helice_LS_1 | Bloc_Moteur_1 | [FX_Helice_1] |
| `#100162` | 1 | 89824 | 74518 | 2 | (0,0,1) | 968.0 | Helice_LS_2 | Bloc_Moteur_2 | [FX_Helice_2] |
| `#100172` | 0 | 89837 | 74534 | 5 | (0,0,1) | 242.0 | Helice_LS_1 | Bloc_Moteur_1 | [FX_Helice_1] |
| `#100173` | 1 | 89837 | 74534 | 2 | (0,0,1) | 968.0 | Helice_LS_2 | Bloc_Moteur_2 | [FX_Helice_2] |
| `#100181` | 0 | 89851 | 74560 | 5 | (0,0,1) | −242.0 | Helice_LS_1 | Bloc_Moteur_1 | [FX_Helice_1] |
| `#100182` | 1 | 89851 | 74560 | 2 | (0,0,1) | 968.0 | Helice_LS_2 | Bloc_Moteur_2 | [FX_Helice_2] |
| `#100338` | 0 | 90191 | 75132 | 5 | (0,0,1) | 242.0 | Helice_LS_1 | Bloc_Moteur_1 | [FX_Helice_1] |
| `#100339` | 1 | 90191 | 75132 | 2 | (0,0,1) | −242.0 | Helice_LS_2 | Bloc_Moteur_2 | [FX_Helice_2] |
| `#100483` | 0 | 90563 | 75770 | 5 | (0,0,1) | 242.0 | Helice_LS_1 | Bloc_Moteur_1 | [FX_Helice_1] |
| `#100484` | 1 | 90563 | 75770 | 2 | (0,0,1) | 968.0 | Helice_LS_2 | Bloc_Moteur_2 | [FX_Helice_2] |

- **节点形状只有 2 种**（除速度外 5 个字段全同）：slot 0（5 叶模板）与 slot 1（2 叶模板）。
- **“槽 0 = 主旋翼、槽 1 = 尾旋翼”** 只对单主旋翼直升机成立；`#75132` 的 15 架串列双旋翼两槽都是主旋翼（242 与 −242 反转）。
- 所有属性 10/10 填满（`schema_reference` 的 `used=10,total=10,fill=1.0`）；没有第三个值或缺失值。

### 3.3 模板 / 单位 / 孤儿

- 263 个含 rotor operator 的 `TDepictionTemplate`：**262** 个是正常直升机模板（每个模板 → 1 个 unit，无模板被 2 单位共用），**1** 个是孤儿 `#114918`。
- 逐 operator 模板数 62/177/8/15/1 → 单位数 62/**176**/8/15/1（`#74534` 的 177 里减去孤儿）。
- 262 架 = 全库全部 `TMouvementHandlerHelicopterDescriptor` 单位；262/262 同时有普通 `ApparenceModel` 与 `HeliApparence`（`THeliApparenceModuleDescriptor #30805` 直挂）。
- **孤儿链**：`TTimelyReceiverFactoryCarrier #114917`（0 入边）→ `TDepictionTemplate #114918`（1 alt、4 Operators、16 Actions、Selector #58999）→ `Operators[3] #74534` → pack #89837 → #100172/#100173。它**没有 `FX_Helice_1/2` 的 Actions 键**（但 `BlurActionId` 有值）→ 模糊键失配；是死数据（疑似被删的重复 Mi-24 Hind 外观），**不要当正常模板用**。

---

## 4. 引用关系

### 4.1 出边：0 条

6 个属性全是 `UInt32 / Vector / Float32 / TableString×2 / List<TableString>`。**没有 ObjectReference**。
唯一的“软关联”是 `BlurActionId` 的字符串值 ↔ 同模板 `Actions` 的键（`FX_Helice_1/2`），以及 `SousMobile`/骨骼名与模型骨架的字符串匹配。

### 4.2 入边：10 条，逐条列出

| 目标 rotor | 来源 | 字段 |
|---|---|---|
| #100161 | `TGfxDescriptorRotorPack #89824` | `ListeRotor[0]` |
| #100162 | `TGfxDescriptorRotorPack #89824` | `ListeRotor[1]` |
| #100172 | `TGfxDescriptorRotorPack #89837` | `ListeRotor[0]` |
| #100173 | `TGfxDescriptorRotorPack #89837` | `ListeRotor[1]` |
| #100181 | `TGfxDescriptorRotorPack #89851` | `ListeRotor[0]` |
| #100182 | `TGfxDescriptorRotorPack #89851` | `ListeRotor[1]` |
| #100338 | `TGfxDescriptorRotorPack #90191` | `ListeRotor[0]` |
| #100339 | `TGfxDescriptorRotorPack #90191` | `ListeRotor[1]` |
| #100483 | `TGfxDescriptorRotorPack #90563` | `ListeRotor[0]` |
| #100484 | `TGfxDescriptorRotorPack #90563` | `ListeRotor[1]` |

全库无其它对象引用这 10 个 id（全 126,019 对象 ObjectReference 扫描）。每个 rotor 入度 **1** → 本层零共享；5 个 pack 各只被 1 个 operator 引用（也无共享）。

### 4.3 全链（样本 #20295）

```text
Unit_A109_CM_ITOW_ITA #20295  (TUniteAuSolDescriptor；262 架直升机之一)
  Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #30797 (MainApparenceController)
    Depiction → TTimelyReceiverFactoryCarrier #43698
      DepictionTemplate → TDepictionTemplate #55619
        Operators[2] → TCosmeticRotorPortingDesc #74518   { OperatorId='Rotors' }
          RotorPack → TGfxDescriptorRotorPack #89824
            ListeRotor[0] → TGfxDescriptorRotor #100161   ← 本类
              NbBlade=5  RotationAxis=(0,0,1)  RotationSpeed=-242.0
              BladesBoneName='Helice_LS_1'  RotorBoneName='Bloc_Moteur_1'
              BlurActionId=['FX_Helice_1']
            ListeRotor[1] → TGfxDescriptorRotor #100162
              NbBlade=2  RotationAxis=(0,0,1)  RotationSpeed=968.0
              BladesBoneName='Helice_LS_2'  RotorBoneName='Bloc_Moteur_2'
              BlurActionId=['FX_Helice_2']
        Actions['FX_Helice_1'] → TSequencingActionHappening #74521
          → TActionDescriptorLaunchEffetOnSousMobile #89826 (SousMobile='Bloc_Moteur_1')
          → TActionCall #100166  { Action=TRAN[122] SFX_Tir_CanonAP_3_Instant_02_LR
                                  NamedParams={parPaleLength→#106210 Value=1419,
                                               parPaleCount →#106211 Value=4} }
        Actions['FX_Helice_2'] → #74522 → #89827 → #100167 (SousMobile='Bloc_Moteur_2'; 237 / 4)
```

### 4.4 上游统计

- `TCosmeticRotorPortingDesc.RotorPack`：**5** 条（5 operator 各 1；5 pack 各 1）。
- `TDepictionTemplate.Operators`：**263** 条（62/177/8/15/1），263 个不同模板，全部恰 1 个 rotor operator。
- `TTimelyReceiverFactoryCarrier.DepictionTemplate`：263（262 正常 + 1 孤儿）。
- `TApparenceModelModuleDescriptor.Depiction`：262（=262 单位，1:1）；`TUniteAuSolDescriptor.Modules['ApparenceModel']`：262。
- 另外 `HeliApparence`（`THeliApparenceModuleDescriptor #30805`）262 直挂、`MouvementHandler → TMouvementHandlerHelicopterDescriptor` 262 —— 但**与本类没有 NDF 引用边**（概念相关，见 §4.5）。

### 4.5 明确“不相干 / 不要误连”的类

| 类 | 事实 | 与本类关系 |
|---|---|---|
| `TViewVariantDescriptor` | 只有 `RenderLayerName`（28/28） | **无关**；不是旋翼变体表 |
| `TMouvementHandlerHelicopterDescriptor` | 69 实例、有 `RotorArea`(Float32, 69/69, 85–800) | **无 NDF 边**；RotorArea 是气动面积，不是旋翼外观/速度 |
| `THeliApparenceModuleDescriptor` | 1 实例 `#30805`，仅 `ControllerName='HeliApparenceController'`；262 架 `Modules['HeliApparence']` 直挂 | **无 NDF 边**；只有 ControllerName，不含旋翼参数；推测是原生旋翼控制器的注册开关（THeliApparence 档案），是否驱动本类算子未实测 |
| `TDepictionDescriptor.DisabledOperators` | 全库无 `'Rotors'` 字符串 | 原版**没有**用 DisabledOperators 关旋翼 operator |
| `TDepictionTemplate.Actions` | 262/262 有 `FX_Helice_1/2` 键 | 通过**字符串键**关联 `BlurActionId`，不是 ObjectReference |
| `TGfxDescriptor`（基类，25 实例） | `SousElements` / `_ShortDatabaseName` | 仅 RTTI 继承；本类 NDF 不填这两个字段 |
| T-34 / 陆上 / 固定翼模板 | T-34 的 295 可达对象 0 命中；279 个固定翼模板 0 命中；只有 263 个直升机侧模板 | 不适用；不要用它做坦克/固定翼螺旋桨 |

---

## 5. 典型样本链（3 条）

**A. A109_CM_ITOW_ITA `#20295`（74518 组，62 架）**：`#20295 → ApparenceModel #30797 → carrier #43698 → template #55619 → Operators[2] #74518 → pack #89824 → #100161 (−242) / #100162 (968)`；Actions：`FX_Helice_1→#74521`、`FX_Helice_2→#74522`。模板 17 条 Actions（含 8 条 `weapon_effet_tag1,tir,1..8` 等）。

**B. Unit_MI28A_Havoc `#20420`（75770 组，1 架，最私有）**：`#20420 → ApparenceModel #31561 → carrier #44458 → template #56192 → Operators[3] #75770 → pack #90563 → #100483 (242) / #100484 (968)`。该 operator/pack/两个 rotor 全是 Mi-28A 私有（未与 #74534 共用）；Actions：`FX_Helice_1→#75515`、`FX_Helice_2→#75772`。适合做隔离实验（无需 clone 也不会波及别人）。

**C. Unit_CH47_Chinook `#20358`（75132 组，15 架串列双旋翼）**：`#20358 → ApparenceModel #31213 → carrier #44110 → template #55921 → Operators[3] #75132 → pack #90191 → #100338 (242) / #100339 (−242)`。两槽都是主旋翼；Actions：`FX_Helice_1→#75133`、`FX_Helice_2→#75134`。

**D. Unit_AH64_Apache `#20315`（74560 组，8 架）**：`#20315 → ApparenceModel #30953 → carrier #43852 → template #55739 → Operators[3] #74560 → pack #89851 → #100181 (−242) / #100182 (968)`；Actions：`FX_Helice_1→#74769`。该模板还带 2 个 `TCosmeticLaunchActionDesc`（Operators[4]/[5]）。

---

## 6. EXE / RTTI / 运行时语义（本轮新证据）

> 本机 `WarGame3.exe`：`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`。只读静态分析（`pefile` 解析节区 + `capstone` 反汇编；地址均为本机 VA）。**不是实测。**

### 6.1 RTTI / vtable

- `TGfxDescriptorRotor`：RTTI 名 `. ?AVTGfxDescriptorRotor@Eugen@@` 在 `0x1E8EF60`（TypeDescriptor+8），TDR `0x1E8EF58`；继承链：
  `TGfxDescriptorRotor : TGfxDescriptor : TBaseClass@RTTI : TAbstractBaseClass : TWeakAndRefCountableWithVirtualDestructor : TWeakAndRefCountable : TSafeCountable : TClassWithVirtualDestructor`
  COL `0x1B844AC`，CHD `0x1B844C0`，**vtable 的 COL 槽 `0x19918D4`、首个方法 `0x19918D8`（14 个方法）**。`re_rtti.txt` L5779/L9784 等也有。
- `TGfxDescriptorRotorPack`：vtable COL 槽 `0x1991910`、首个方法 `0x1991914`（14 方法），COL `0x1B84510`。
- `TCosmeticRotorPortingDesc`：RTTI 名 `0x1F157D8`，TDR `0x1F157D0`，COL `0x1BDEF7C`；vtable COL 槽 `0x19D7B44`、首方法 `0x19D7B48`（13 方法）。
- `TCosmeticRotorPorting`（运行时类）：RTTI 名 `0x1F15808`，TDR `0x1F15800`，COL `0x1BDEFE0`；**vtable COL 槽 `0x19D7B7C`、首方法 `0x19D7B80`（6 方法，slot 3 = `0xE11AF0`）**。`re_rtti.txt` L9799–9800。

### 6.2 字段注册 / 内存偏移

函数 `0x970990` 起把 6 个属性挂到类注册表（`0x5658A0` = register helper）：

| 属性 | 名字串 VA | 对象偏移 | 类型 helper | 备注 |
|---|---:|---:|---:|---|
| `NbBlade` | 0x1991960 | **+0x2C** | 0x5447E0 | UInt32 |
| `RotationAxis` | 0x1991968 | **+0x34** | 0x544C60 | Vector（12 B：+0x34/38/3C） |
| `RotationSpeed` | 0x19895B8 | **+0x30** | 0x544860 | Float32 |
| `BladesBoneName` | 0x1991978 | **+0x42** | 0x94E600 | TableString 16-bit id（注意排在 +0x42） |
| `RotorBoneName` | 0x1991988 | **+0x40** | 0x94E600 | TableString 16-bit id |
| `BlurActionId` | 0x1991998 | **+0x44** | 0x964350 | List |

- 类名/属性名块在 `0x199194C` 起；`RotationSpeed` 的字符串不在这个块里（它复用别处的 `0x19895B8`，同名 token 在其它类也出现）。
- 旁证：`0xE143D0` 用 `movzx eax, word ptr [eax+0x42]` / `[eax+0x40]` 读两个骨名字符串 id → 证实 16-bit TableString 与偏移。

### 6.3 运行时更新函数 `0xE11AF0`（`TCosmeticRotorPorting` vtable slot 3）

- 签名 `ret 0xC`（`this` + 3 个栈参）；遍历 `this+0x10` 的数组（元素 0x14 字节，count=`this+0x14`）；每项 `[0]=TGfxDescriptorRotor*`、`[4]=blades 骨索引`、`[8]=rotor 骨索引`、`[0xC]=累计角(float)`、`[0x10]/[0x11]=字节状态`。
- **角度**：`[item+0xC] += state³ × RotationSpeed × (2π/60) × (帧因子/24)`；再对 **2π** 取模（含负数修正，归到 `[0,2π)`）。
- **轴**：读 `+0x3C(z)/+0x38(y)/+0x34(x)`；z→y→x 依次判断 !=0 并调 `0x541130`/`0x541090`/`0x540FF0` 生成绕各轴的矩阵。
- **骨骼**：先取 `[item+8]`（RotorBoneName）的矩阵（`0x6A4D60`），与旋转组合后写到 `[item+4]`（BladesBoneName，`0x6A5B50`）。
- **NbBlade 分支**：读 `+0x2C`，uint→double，乘本帧角增量，`abs()` 与 **π/2** 比较；`>` 且全局 `[obj+0x18]==0` 时 `[item+0x11]=1` 并把给叶片骨的矩阵**清零**（否则走取矩阵的普通分支）。→ 强推测：高速/多叶时隐藏真实叶片，由模糊 FX 表现。
- **起转**：`[this+0x1C]` 0..1（`state³` 进入角速度）；`[this+0x24]=1/max(x,1e-5)`；另有 `[desc+0x14]` 的未声明 float；前三个参数经过 `0x1492EC0`/`0x1492C50` 读取某运行时对象的 `+0x84/+0x88/+0x8C` 字段（可能来自直升机移动模块的速度/高度标签，未定）。
- 伪代码（只示意，矩阵乘法顺序/参数角色未逐条证）：

```text
spin = clamp(this.spin, 0, 1)                          # this+0x1C
for item in this.items:                                 # this+0x10, count this+0x14
    d = item.desc                                       # TGfxDescriptorRotor*
    dt = frameFactor / 24
    dAngle = spin^3 * d.RotationSpeed * (2*PI/60) * dt
    item.angle = fmod(item.angle + dAngle, 2*PI)        # item+0xC
    R = rotationFromComponents(d.RotationAxis)         # z→y→x，非零才乘
    base = boneMatrix(item.rotorBone)                  # item+8
    if abs(d.NbBlade * dAngle) > PI/2 and !globalFlag:  # 0x194B4C4
        item.flag11 = 1
        writeZeroMatrix(item.bladesBone)                # item+4
    else:
        writeMatrix(item.bladesBone, base * R)
```

- 常量表：

| VA | float | 意义 |
|---|---:|---|
| `0x19D7D50` | 0.104719758 | **2π/60**：RPM→rad/s |
| `0x194B4EC` | 6.283185482 | **2π**：角度取模 |
| `0x19D7D4C` | 0.041666668 | 1/24：帧步长因子 |
| `0x194B4C4` | 1.5707964 | **π/2**：NbBlade 阈值 |
| `0x194A07C` | 0.5 | — |
| `0x19407B8` | 1.0 | — |
| `0x19631CC` | 1e-5 | 最小参数钳制 |
| `0x194B460` | 0.0 | — |
| `0x194B630` | 0x7FFFFFFF 掩码 | abs |
| `0x194B2D0/E0/F0` | (1,0,0,0)/(0,1,0,0)/(0,0,1,0) | 单位矩阵列 |

### 6.4 字符串

- EXE 有：`TGfxDescriptorRotor`、`TGfxDescriptorRotorPack`、6 属性名、`Helice_LS_1/2`（通用骨名池 0x1537DB4 附近）、`Bloc_Moteur_1/2`（0x1536520 附近）。
- EXE **没有**：`FX_Helice`、`parPaleLength`、`parPaleCount`（都来自 NDF 数据/动作参数）→ 键名/id 不是硬编码，引擎按数据查表。
- `re_rtti.txt` 里 `TGfxDescriptorRotor` 的 26 处命中主要是 `TPropertyTraits<refptr<...>>` / `evector<refptr<...>>` 等类型套用，没有带 Rotor 的普通导出函数名。

---

## 7. 怎么用 / 怎么改

### 7.1 看 / 找

- 对象页（`/unit`）：`Unit → Modules['ApparenceModel'] → Depiction → DepictionTemplate → Operators[i]`（`OperatorId='Rotors'`）→ `RotorPack → ListeRotor[0]/[1]`。
- id 固定：10 个 rotor = `100161 100162 100172 100173 100181 100182 100338 100339 100483 100484`；5 pack = `89824 89837 89851 90191 90563`；5 operator = `74518 74534 74560 75132 75770`。
- **没有名字**（无 `ClassNameForDebug`）；不能按 debug 名搜，只能用 id 或顺着引用找。
- 当前 `data/editor/project.json` 是 T-34 草稿，**不含任何 rotor 对象**；要在 `/unit` 里看/改旋翼，先把目标直升机外观链导入/克隆进 project。

### 7.2 改一架直升机的旋翼（逐层 clone，顺序别乱）

1. 选好目标单位（模板本来就是每单位私有：262 模板 = 262 单位）；找到其 `TDepictionTemplate` 中 `Operators[i]` 的那个 `TCosmeticRotorPortingDesc`。
2. **clone 两个 `TGfxDescriptorRotor`**（改数值/骨头/键）。
3. **clone `TGfxDescriptorRotorPack`**，把 `ListeRotor` 指向 2 个新 rotor。
4. **clone `TCosmeticRotorPortingDesc`**（OperatorId 保持 `'Rotors'`），把 `RotorPack` 指向新 pack。
5. 把该模板的 `Operators[i]` 改为新 operator；只回接这一架。
6. 若改的是 FX（`BlurActionId` 键/`parPale*`/SousMobile）：还要 clone 对应 `TSequencingActionHappening` → `TActionDescriptorLaunchEffetOnSousMobile` → `TActionCall`（→ `TConstantInteger`）整条链，并改模板 Actions 的键值；因为 28/32 个目标里大的被 40+ 模板共用。
7. 校验：把单位、模板、operator、pack、rotor 都过一遍引用一致性；一次只动一个字段。

> 仅想测试某一架且不想 clone：`#75770`（Mi-28A）的 operator/pack/2 rotors 是私有的（1 架），可直接改；但 `#75770` 仍属原版对象，做完要还原/用备份。

### 7.3 想改什么 → 动哪里

| 目标 | 字段/对象 | 说明 |
|---|---|---|
| 旋翼转速 | `RotationSpeed` | RPM；改大小=变快慢（242 主 / 968 尾；主:尾 1:4）。spin-up 有三次方渐起 |
| 旋转方向 | `RotationSpeed` 的符号 | 负=反向（未测）；串联双旋翼两槽必须互为相反数（242, −242） |
| 旋转平面/轴 | `RotationAxis` | 原版全 (0,0,1)；非轴对齐的行为未测 |
| 换/自建模型骨 | `BladesBoneName` + `RotorBoneName` | 必须与骨架真实节点逐字一致；顺便同步 Actions 的 SousMobile |
| 关模糊盘 | `BlurActionId=[]` | rd_mod FPV 先例（静态回读通过）；或删模板 Actions 的 FX_Helice 键（未测） |
| 模糊的尺寸/数量/样式 | 模板 `Actions[['FX_Helice_n']]` → happening → `TActionCall.NamedParams`（`parPaleLength`、`parPaleCount`）+ `Action` | 共享链，先 clone；`parPaleLength` 100–3548、`parPaleCount` 2–11 |
| 起转/切换阈值 | `NbBlade`（阈值）；起转 state 在引擎内部 | 不是真实叶片数；`NbBlade` 只在 |NbBlade×本帧角增量|>π/2 时切矩阵 |
| 加一路旋翼（四轴） | 克隆 4 个 rotor（3 叶、±1200 交替、唯一骨名、`BlurActionId=[]`）+ 4 项 pack + 1 operator | 见 §7.4 |
| 保留/移除原生旋翼控制 | 单位 `Modules['HeliApparence']`（#30805） | 与本类无 NDF 边；推测移除会让旋翼 operator 不 tick（T-HELI-01） |

### 7.4 加旋翼：rd_mod FPV 四轴的原生做法（数据级先例）

`archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py` L333–345：

```python
for index, direction in enumerate((-1, 1, 1, -1), 1):
    rotor = e.clone(100161, f'quad-rotor/{index}')
    e.patch(rotor, NbBlade=3, RotationAxis=[0.0, 0.0, 1.0],
            RotationSpeed=direction * visuals['rotation_speed'],   # 1200.0
            BladesBoneName=f'FPV_Rotor_{index}', RotorBoneName=f'FPV_Motor_{index}',
            BlurActionId=[])
pack = e.clone(89824, 'quad-rotor-pack'); e.patch(pack, ListeRotor=rotors)
operator = e.clone(74518, 'quad-rotor-operator'); e.patch(operator, RotorPack=ref(pack))
e.patch(depiction, DepictionAlternatives=[ref(visible)], Operators=[ref(operator)])
modules['HeliApparence'] = ref(30805)
```

- 说明 `ListeRotor` **可以不是 2 项**（EXE 的 count 循环也支持）；四轴各槽独立 `BladesBoneName`/`RotorBoneName`，方向 ±1200 交替，`NbBlade=3`，**模糊关闭**（`BlurActionId=[]`）。
- `verify_data.py` L112–120 断言：4 项、`NbBlade==3`、骨名逐槽匹配、`RotationSpeed==direction*1200`、`RotationAxis==[0,0,1]`、`not BlurActionId`。
- `fpv.md` L141 记录该构建；**L409 明确「四个旋翼……悬停/移动时持续匀速转动仍由用户验收」**，未把静态回读当旋转实测。`DATA_MODEL.md` L269 写 “−242 / 968 rpm”；`assets/fpv/README.md` L3 则谨慎说“未将其单位擅称为 RPM”。

---

## 8. 坑（精简；JSON `pitfalls` 有 24 条全文）

1. **共享在 operator/pack，不在 rotor**：5 operator 覆盖 262 架（#74534 176、#74518 62、#75132 15、#74560 8、#75770 1）。直接改 #74534 的 pack/rotor 会让 176 架一起变。逐层 clone（2 rotor→pack→operator→template.Operators[i]）。
2. 本类 10 节点入度 1（零共享）、5 pack 入度 1；但只 clone rotor 不够——pack/operator 仍指回共享。
3. 5 个 operator 只有 3 种取值；`#75770`≡`#74534`、`#74518`≡`#74560`（数值完全等价）。别找它们之间的功能差别，也别以为 #74534/#74518 是“主/尾”什么的。
4. **`NbBlade` 不是叶片数**：全部 5/2（UH-1 2 叶、CH-47 3 叶、Ka-50 共轴也 5/2）；FX 的 `parPaleCount` 是 2–11（524 次：2×123、3×187、4×114、5×87、6×2、7×5、8×1、11×5）。改 `NbBlade` 不会改模型几何。
5. **`RotationSpeed` 单位是 RPM**（2π/60 换算），不是度/秒；负=方向；0 预期停转。不要乘 180/π；不要把 242 当“度/秒”。
6. **`RotationAxis` 恒 (0,0,1)**；EXE 是 z→y→x 逐分量套旋转，不是任意轴角。非轴对齐未测。
7. 骨骼名 `BladesBoneName`/`RotorBoneName` 必须与模型骨架逐字一致（NDF 里查不到骨对象）；偏移是 +0x42 / +0x40（Rotor 在前）；两者角色不能对调——被转的是 Blades，父框是 Rotor。
8. **`BlurActionId` 不是 ObjectReference**：是 `List<TableString>`；必须与同模板 `Actions` 的键（原版单元素列表 `['FX_Helice_1']`/`['FX_Helice_2']`）一致。改键名不改 Actions → 静默失配；`[]` 可关（rd_mod FPV）。
9. FX 链也共享：H1 仅 28 目标、H2 32 目标（#75369×40、#74596×30、#74521×22；#74625×41、#74597×30、#75740×17）；改 `parPaleLength/parPaleCount` 先 clone 整条 happening→actiondescriptor→actioncall→constant。
10. **`SousMobile` 必须 = `RotorBoneName`**（524/524 全是 `Bloc_Moteur_1/2`）；改 RotorBoneName 不同步会挂错点（未测）。
11. **孤儿 `#114918`**（carrier #114917 0 入边）用 #74534、16 Actions 但**没有 `FX_Helice` 键**，尽管 BlurActionId 有值；别照它抄“FX 可省”。263（含孤儿）vs 262（有 FX 的正常模板）的差就来自这里。
12. **Rotor[1] 不一定是尾桨**：15 架串列双旋翼（#75132）两槽都是主旋翼，`(242,−242)`；不要拿“尾旋翼 968”的直觉套它们。
13. `TMouvementHandlerHelicopterDescriptor.RotorArea` 是气动面积（85–800，69/69），与本类无引用；`THeliApparenceModuleDescriptor #30805` 是单字段壳（262 直挂、无 NDF 边），不含旋翼参数但推测是原生旋翼控制器开关。**TViewVariantDescriptor 无关**（只有 RenderLayerName）。
14. `TDepictionDescriptor.DisabledOperators` 全库**不含 'Rotors'**；`OperatorId='Rotors'` 在全库只出现 5 次（5 个 operator）。不要靠 DisabledOperators 关旋翼。
15. 10 个对象无 `ClassNameForDebug`、`top=False`；NDF 属性序 ≠ EXE 内存序；按 id 查、不要按名 `find()`。
16. 别用本类改坦克/固定翼螺旋桨：279 固定翼模板 0 个 rotor operator；263 个含 rotor 的模板全是直升机侧（262 单位 + 1 孤儿）。
17. 起转有 spin state（三次方）与 `[desc+0x14]` 未声明 float；别以为改 `RotationSpeed` 立刻满速。EXE 的 NbBlade 分支还有 `[obj+0x18]` 全局开关会关掉该分支；实验无变化时先怀疑它。
18. 别原地改共享 FX 目标/模板 Actions；别在无备份的原版 NDF 上做实验；一次只动一个字段。

---

## 9. 实验规格（全部 `not_run`；由 lead 统一测试通道执行；本次未启动游戏）

| ID | 改法 | 判据 / 预期 |
|---|---|---|
| **ROTOR-T1** | 克隆 A109 `#20295` 链（op #74518→pack #89824→rotor #100161/#100162）；只把新 rotor0 的 `RotationSpeed −242→0`，接回模板 `#55619`.Operators[2] | 只主旋翼停、尾旋翼仍转 → slot0=主、RotationSpeed 控速；若停的是尾 → 槽位语义反；都不停 → 另查 |
| **ROTOR-T2** | 同上克隆，只改 rotor0 `−242→+242` | 反转方向 → 符号=方向、绝对值为转速；不变/变慢 → 与 EXE 推测冲突，重审 |
| **ROTOR-T3** | 克隆 A109，只改 rotor0 `−242→−2420`（10×）；另做 `−121` 对照；录屏数每秒圈数与起转过程 | 满速应≈RPM/60 rps（242→4.03、968→16.13）；观察三次方渐起 |
| **ROTOR-T4** | 克隆 A109，只把 rotor0 `NbBlade 5→1/2/3` | 桨叶几何不变但“何时切模糊”的阈值改变 → 支持 |NbBlade×角增量|>π/2；无差 → NbBlade 可能是遗留字段 |
| **ROTOR-T5** | 克隆 A109：A 两 rotor `BlurActionId=[]`；B 改 `['FX_Helice_1X']`（模板无此键）；C 从 Actions 删 `['FX_Helice_1']`（先 clone） | `[]` → 无模糊盘、真叶片继续转；不存在键 → 静默失效或报错；删键 → 失配 |
| **ROTOR-T6** | 克隆 A109：A `BladesBoneName→'Helice_LS_1X'`；B 两骨名对调；C `RotorBoneName→'Bloc_Moteur_1X'` 且同步 Actions 的 SousMobile | A/B 停转或模糊消失 → 骨名硬约束；C 主旋翼仍转但模糊挂点消失 → SousMobile 独立；看日志/崩溃 |
| **ROTOR-T7** | 克隆 A109：依次只改 `RotationAxis` 为 (1,0,0)、(0,1,0)、(−1,0,0) | 换旋转平面/看起来异常 → 证实轴语义与 z→y→x 分量模型；错位/消失 → 记录为不支持非 Z 轴 |
| **ROTOR-T8** | 先原地改共享 `#74534.RotationSpeed 242→0`（事后还原），抽看 AH-1/MI-8/Ka-50 是否一起停；再 clone 全套只回接一架 | 多架同变 → 共享面实证；clone 后仅一架变 → clone 流程正确 |
| **ROTOR-T9** | CH-47 `#20358` 链（模板 #55921→op #75132→pack #90191→rotor #100338/#100339）；只把 rotor1 `−242→+242` | 原版 (242,−242) 是前后反转；改同向后明显不自然/两盘同向 → 证实 rotor1 是第二主旋翼且符号=方向 |
| **ROTOR-T10** | 克隆 A109：A 原样；B 删 `Modules['HeliApparence']`（保留 ApparenceModel 与整条 rotor 链） | B 旋翼停转但模型/静止叶片仍在 → HeliApparence 原生控制器驱动；B 仍转 → 非必需/另有驱动 |
| **ROTOR-T11** | 按 build_data.py 给克隆直升机做 4 个 rotor（NbBlade=3、±1200 交替、FPV_Rotor_n/FPV_Motor_n、BlurActionId=[]）+ 4 项 pack + 1 op；模板只放该 op | 四轴各绕自轴、交替方向 → ListeRotor 可任意长度且多 rotor 可用；否则模型骨架/挂点也有约束 |

完整 what/result 见 JSON `tests`。

---

## 10. 不确定项（完整 17 条见 JSON `open_questions`）

1. **`NbBlade` 的真义**：EXE 只见阈值分支（推测=高速切模糊/隐藏真叶片）；为何全库恒 5/2（含 2 叶 UH-1、3 叶 CH-47、共轴 Ka-50）？是遗留常量、提示值，还是还影响其它渲染（叶片重影数）？需要 ROTOR-T4。
2. **RPM 的精确性**：`2π/60` 支持 RPM，但还有 /24、`[0x1FDDDB8]` 帧因子、spinState³、`[this+0x24]=1/max(param)`；满速是否精确 = RotationSpeed/60 rps、起转多久、由什么信号控制（`0x1492EC0/0x1492C50` 读的 +0x84/+0x88/+0x8C 属于谁）未定。
3. **负号→方向**、**0→停转**、**倒转特效** 都未实测；`RotationAxis` 非轴对齐向量的视觉效果未测。
4. `[item+0x11]` 与 `[obj+0x18]` 两个开关的实际含义（暂停/LOD/画质？）未知。
5. `[desc+0x14]` 的 float（非 6 个声明属性，可能来自基类/引擎内存）在起转累加中被用；NDF 改不到，身份未知。
6. `BlurActionId` 的运行时读取点**未定位**（未在已反汇编的方法里确认 +0x44 的读取）；模糊盘何时启动（常开？仅高速？谁触发 Actions 查找）未定。
7. `OperatorId='Rotors'` 是否被引擎消费（按名索引/调试）？全库 'Rotors' 只在 5 个 OperatorId、DisabledOperators 无它。
8. 为何 5 operator 分 3 组 speed？(−242,968) 与 (242,968) 的区别是模型资产朝向/旋翼转向？为何 #75770 值同 #74534 却给 Mi-28A 单独一份？#74518/#74560 等值。
9. 共轴 Ka-27/29/50/52 在 #74534 组用 (242, 968)+5/2 模板：模型里到底是两根轴还是只画一层？为何不是反向同速？
10. 串列双旋翼（#75132，15 架）的 NbBlade 仍 5/2，而 CH-46/47 真实 3 叶；真实叶片数只在模型中？未解析 spk。
11. 孤儿 `#114917/#114918` 的来源/用途；是否可被引擎按 id 直读？疑似删掉的重复 Mi-24 Hind 外观。
12. `BlurActionId` 能否含多个键（原版全为长度 1）；`[]` 是否等价“关闭”已由 rd_mod 静态验证但未在游戏内验收。
13. 对固定翼/陆上单位/非直升机模板加 rotor operator 是否生效/崩溃？279 固定翼单位均无；rd_mod AGENTS 只提“涡桨分开匀速旋转，参考直升机转速”，无 NDF 样例。
14. 两个异常直升机 `#20305`（AH-1 Cobra Sidewinder）、`#20417`（MI-24 Hind）用 `TDebugDepictionSelector #18562`、只有 1 alt；仍属 #74534 组（有 2 rotor/模板 FX）。是否可玩/显示正常未测（THeliApparence T-HELI-07）。
15. 10 个实例 `top=False`、无 `ClassNameForDebug`；是否还有引擎硬编码路径不使用 ObjectReference？本轮只证 NDF 引用图（385,763 条）。
16. 模型骨架（Ase2NdfBin/spk）未解析：262 架都引用同组骨名 `Helice_LS_1/2`、`Bloc_Moteur_1/2`；是否全部真有这四根骨、父子关系如何，只能从“游戏能显示”推断。
17. 5 个 operator 的 `OperatorId` 全为 'Rotors'，但模板 Operators 里的其他 operator 各有各的 OperatorId；本类没有“按 OperatorId 查 DisabledOperators”的入口；引擎是否把 'Rotors' 当固定名字（例如所有旋翼算子统一叫 Rotors）未知。

---

## 11. 来源

**仓库文档**
- `docs/modules/DEEP_PLAN.md` §2（格式与验收标准）
- `docs/modules/00-overview.md` §2–§3（外观链、共享结论）
- `docs/modules/03-visual.md` L93–127（TDepictionTemplate；无旋翼专节）
- `docs/UNIT_SCHEMA.md` L405（TGfxDescriptorRotor | 10 | 6 | 六属性）、L431（TCosmeticRotorPortingDesc | 5 | 2）、L432（TGfxDescriptorRotorPack | 5 | 1）
- `docs/UNIT_AUTHORING_GUIDE.md` L363–370 / L485–493（DepictionTemplate→Operators/Actions；未给旋翼字段说明）
- `docs/NDF_DATA_GRAMMAR.md` L183/L194/L503（TDepictionTemplate.Actions / 外观链）
- `docs/modules/deep/THeliApparenceModuleDescriptor.md` §5.2–§5.3（L126–146）：5 operator 表、3 组 speed、262 单位、孤儿；同目录 JSON
- `docs/modules/deep/TDepictionTemplate.md` L126/L238（Operators 16 类统计，RotorPorting 263 条；OperatorId 与 Actions 键）
- `docs/modules/deep/TConstantInteger.md` L148/L319/L334（parPaleLength/parPaleCount 无字段文档；rd_mod 用在 FX_Binder_Rotor 的 FX_Helice_1/2；原版 57 个调用）
- `docs/modules/deep/TGfxDescriptor.md`（同名基类 TGfxDescriptor 属 GFx 反馈标签族；仅 RTTI 继承）

**社区 / 源码归档**
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（Models/LODs/Animation；grep Rotor/Helice/RotationSpeed/NbBlade 0 命中，无字段文档）
- `archive/research/rd_mod-src/fpv.md` L133–142（§2.11：4 个原生 rotor、NbBlade=3、±1200 交替、BlurActionId=[]）、L409（旋转持续匀速仍待用户验收）、L419
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L266–273（“叶片数、转轴、转速（−242/968 rpm）、模糊 FX”；骨骼命名硬约束 `Helice_LS_1`）
- `archive/research/rd_mod-src/development/tools/runtime/fpv/build_data.py` L333–345（克隆 #100161 ×4、#89824、#74518 的精确写法）
- `archive/research/rd_mod-src/development/tools/runtime/fpv/verify_data.py` L112–120（断言）
- `archive/research/rd_mod-src/development/mod/assets/fpv/README.md` L3/L11（“未将其单位擅称为 RPM”）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_FPV_Visual_CHI.unit.wsd` L326–349（原始文本 NDF：OperatorId='Rotors'→RotorPack→ListeRotor[2]→TGfxDescriptorRotor，类型 t03/t0b/t05/t07/t11）

**数据 / 逆向**
- `data/ndf/everything.ndfbin` + `core/ndf_explore.py`（`Model`）：126,019 对象 / 375 类全量计数、引用、取值、模板-单位映射（只读）
- `data/reports/schema_reference.json`、`data/reports/schema_classes.json`
- `archive/shelved/reverse_engineering/re_rtti.txt` L5779–5781 / L9799–9805 等（RTTI）
- `WarGame3.exe`（`D:/Program Files/Epic Games/WargameRedDragon/WarGame3.exe`，30,103,040 B，SHA-256 `FE70E785…82ECDE`）只读静态：PE + capstone 反汇编（RTTI/COL/vtable/注册函数/更新函数；地址见 §6）
- `web_search` 2026-12-21 关键词：`TGfxDescriptorRotor NbBlade`、`BlurActionId NbBlade`、`Wargame Red Dragon "Helice_LS_1" OR "Bloc_Moteur_1"`、`Eugen NDF "TGfxDescriptorRotor"` —— 无相关结果（只返回风力机 NbBlades、WGRD 攻略等无关项）。**查过但没有**：Mod-SDK visuals/units/weapons 的字段说明、rd_mod 的 rotor 字段文档。
