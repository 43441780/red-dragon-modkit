# TModernWarfareUniteDescriptorConstantes 深度档案 — 现代战争单位描述符常量

> 深度档案（[DEEP_PLAN.md](../DEEP_PLAN.md) §2）· 2026-12-22 · 作者 `deep-mwuniteconst` · 状态 **needs_test** · 置信度 **推测**（数据 / EXE 静态确定；字段的运行时效果未实测）
>
> 机器可读版：[`data/modules/deep/TModernWarfareUniteDescriptorConstantes.json`](../../../data/modules/deep/TModernWarfareUniteDescriptorConstantes.json)。
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 126,019 对象 / 1,996 属性 / 30,362 STRG / 16,219 TRAN / 30,258 TOPO / 15,874 EXPR；解压 data 21,188,634 B）。EXE：`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`，imagebase `0x400000`）。**本轮只读；没有启动游戏，也没有改 NDF 或任何游戏文件。**

## 0. 一句话

**`TModernWarfareUniteDescriptorConstantes` 是 Army General（内部类名前缀 ModernWarfare）的全局“模板索引”单例**：全库唯一对象 **#114259** 只有 **6 个 ObjectReference**，分别指向单位幽灵 #114236、建筑幽灵 #114233、geo 库假目标 #114260、胜利点 #114261、战略队伍 #114262（TModularUnitDescriptor）、战略联盟 #114263（TModularUnitDescriptor）。它不是模块：0 条 NDF 入边、没有 EXPR 名，靠 `TSingleton<TModernWarfareUniteDescriptorConstantes>`（EXE 实例指针 **0x204B40C**）取用；EXE 静态找到 5 个字段读点（+0x1C/+0x20/+0x24/+0x2C×2/+0x30），**+0x28（VictoryPoint）没有直接读点**。

```text
TModernWarfareUniteDescriptorConstantes #114259   class 290 · top=True · 6/6 字段 · 0 in / 6 out · 无 EXPR
├─ UnitGhostDescriptor               → #114236 TUniteDescriptor  UniteGhost       (Descriptor_Unit_Ghost)
│    └─ Modules[0] Flags             → #114237 [33,41,50,53]
├─ BatimentGhostDescriptor           → #114233 TUniteDescriptor  BatimentGhost    (Descriptor_Batiment_Ghost)
│    ├─ Modules[0] Flags             → #114234 [33,34,38,41,50,53]
│    └─ Modules[1] Label             → #114235 (LabelController; IsSupply=True; IsBuilding=True)
├─ FakeTargetInGeoDBDescriptor       → #114260 TUniteDescriptor  FakeTargetInGeoDB (无 EXPR)
│    ├─ Flags #114264 [104,105,57,24,17]
│    ├─ Position #114265 (InGeoDb=True, Radius=1300, Gfx #113586, HasNearlyNullBBox=True)
│    ├─ Visibility #114266
│    ├─ ScannerConfiguration #113843
│    └─ Scanner #113841 → VisibilityRollRule #113842 → #59026 / #59027
├─ ModernWarfareVictoryPointDescriptor → #114261 TUniteDescriptor VictoryPoint (WorldIndex=9)
│    ├─ Flags #114267 [102] (VictoryFlagsController)
│    ├─ VictoryPosition #114268 (只有 ControllerName)
│    └─ VictoryCapturable #114269 (只有 ControllerName)
├─ ModernWarfareStrategicTeamDescriptor → #114262 TModularUnitDescriptor (WorldIndex=4)
│    ├─ [0] TeamStrategicActionModule #114270
│    ├─ [1] TeamCurrencyManagerModule #114271 → #114275(CurrencyType=1), #114276(CurrencyType=2)
│    ├─ [2] TeamDescription #114272
│    ├─ [3] ModernWarfareStrategicTeamInviteMode #114273
│    └─ [4] LinkAlliance #114254 ← 与经典 Team #114244 共享
└─ ModernWarfareStrategicAllianceDescriptor → #114263 TModularUnitDescriptor (WorldIndex=3)
     └─ [0] StrategicAllianceDescription #114274 (AllianceDescriptionController)
```

---

## 1. 数据事实速览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TModernWarfareUniteDescriptorConstantes`（现代战争单位描述符常量） | schema_reference、`class_schema_all.json`、[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L582 |
| class 索引 | **290**（0-based） | `core/ndf.py` 只读重算 |
| 声明属性 | **6**，prop_id **1612–1617**；全部 `ObjectReference`（NDF type `0xBBBBBBBB`） | PROP 段；schema_reference `objects=1`，6 props 均 `used=1/total=1/fill=1.0` |
| 实例 | **1**：#114259；OBJE offset **17,336,549**（`0x10888E5`，解压 data） | `n.objects[114259]` |
| 填充 | **6/6**（100%）；没有别的字段 | `n.objects[114259].props` |
| 名字字段 | **无** `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId` / `ControllerName` | `n.objects[114259].props` |
| top-level | **True**（30,258 个 TOPO 成员之一） | TOPO |
| EXPR 导出 | **0 条**（15,874 条唯一路径中没有指向 #114259 的） | 自写 EXPR 树遍历 |
| ObjectReference | **出 6 / 入 0**（126,019 对象、385,812 槽递归扫描） | 自写全量扫描 |
| 闭包 | **30 对象 / 21 类**（ids 见 JSON `closure.ids`） | BFS |
| T-34 | **不可达**：T-34-85M #19914 闭包 295 对象 / 107 类，不含它 | BFS |
| 全包唯一 | `_ndfL_131544.orig` 的 2,664 个 ndfbin 全解析（0 失败）→ 仅 `pc\ndf\patchable\gfx\everything.ndfbin` | 自写扫描 |
| 全 VFS | 12,093 个 ndfbin 全解析（0 失败）→ 仅 everything（#114259 一个） | 自写扫描 |
| 历史层 | 11 个 `_ndfL_*.orig` 全部：1 实例、6 字段同顺序、同目标类；id 随层迁移 | §7 |
| 原生 | **TSingleton**；工厂 0xCC3E50（0x34 B 对象），实例指针 0x204B40C，classinfo 0x204DEEC | §4 |

对照 schema_reference 的 6 个自动中文直译（仅线索）：UnitGhostDescriptor「单位描述符」、BatimentGhostDescriptor「BatimentGhostDescriptor」、FakeTargetInGeoDBDescriptor「目标地理描述符」、ModernWarfareVictoryPointDescriptor「现代战争描述符」、ModernWarfareStrategicTeamDescriptor「现代战争描述符」、ModernWarfareStrategicAllianceDescriptor「现代战争描述符」。这些直译不能替代下文语义。

> 旧资料：`archive/shelved/bigmek_data/schema/component_audit.json` 记 `count=1`、`sample_ids=[114259]`、`prop_count=6`、`documented_props=0`、`missing_props` 为全部 6 个字段、`zh_class="现代战争单位描述符"`；`class_schema_all.json` 记 `objects=1, property_count=6`。旧 `docs/modules/05-identity-logic.md` **没有收录本类**（它只覆盖 14 个 Identity/Logic 类）。

## 2. 唯一实例的字段全表

存盘顺序 = prop_id 顺序（**不是** schema_reference 的字母序）：

| # | prop_id | 属性 | native 偏移 | ObjectReference 值 | 目标类 | 目标短名 / EXPR | 静态字段读点 |
|---:|---:|---|---|---|---|---|---|
| 1 | 1612 | `UnitGhostDescriptor` | +0x1C | (114236, 82) | TUniteDescriptor | Descriptor_Unit_Ghost / `$/GFX/Everything/Descriptor_Unit_Ghost` | 0xBA112B |
| 2 | 1613 | `BatimentGhostDescriptor` | +0x20 | (114233, 82) | TUniteDescriptor | Descriptor_Batiment_Ghost / `$/GFX/Everything/Descriptor_Batiment_Ghost` | 0xBA112B |
| 3 | 1614 | `FakeTargetInGeoDBDescriptor` | +0x24 | (114260, 82) | TUniteDescriptor | Descriptor_Unit_FakeTargetInGeoDB / **无 EXPR** | 0xBB38EC |
| 4 | 1615 | `ModernWarfareVictoryPointDescriptor` | +0x28 | (114261, 82) | TUniteDescriptor | WargameVictoryPointUnitDescriptor / `$/GFX/Everything/WargameVictoryPointUnitDescriptor` | **无直接读点** |
| 5 | 1616 | `ModernWarfareStrategicTeamDescriptor` | +0x2C | (114262, 278) | TModularUnitDescriptor | WargameStrategicTeamUnitDescriptor / `$/GFX/Everything/WargameStrategicTeamUnitDescriptor` | 0xD7D385、0xD7D7FC |
| 6 | 1617 | `ModernWarfareStrategicAllianceDescriptor` | +0x30 | (114263, 278) | TModularUnitDescriptor | WargameStrategicAllianceUnitDescriptor / `$/GFX/Everything/WargameStrategicAllianceUnitDescriptor` | 0xD7CB73 |

- 6 个 ObjectReference 是 NDF 的 `0xBBBBBBBB`（8 B：u32 object id + u32 classId），**不是** `0x09+0xAAAAAAAA` 的 IMPR import；DEEP_ERRATA E-001/E-004 的 import 误读不适用于本条目的六个字段。
- 闭包里的 `TWargameLabelModuleDescriptor #114235.DisplayDescriptor` 则确实是 **0xAAAAAAAA raw 98 → IMPR slot 98 → `$/UI/Components/UIInGameCompanyLabelResources`**（不要按 TRAN[98] 读）。
- 没有 `_ShortDatabaseName` / `ClassNameForDebug` / `DescriptorId` / `WorldIndex`；本类不是 TUniteDescriptor 也不是 TModularUnitDescriptor。
- `schema_reference.json` 把属性按字母序列出（BatimentGhost…、UnitGhost 末尾）；**写回按 prop_id 或字段名**。

### 2.1 六个字段各自是什么、怎么改

#### ① UnitGhostDescriptor → #114236 `UniteGhost`

- 目标：`TUniteDescriptor`，top=True，`_ShortDatabaseName='Descriptor_Unit_Ghost'`，`ClassNameForDebug='UniteGhost'`，DescriptorId `00000000000000000000000002000000`，`StickToGround=True`，EXPR `$/GFX/Everything/Descriptor_Unit_Ghost`。
- 只有 **1 个模块**：`Modules[0]['Flags'] → #114237`（`TFlagsModuleDescriptor`，ControllerName `FlagsController`，`InitialFlagSet=[33,41,50,53]`）。没有 GhostManager / Cadavre / LinkTeam / Selection / StateEngine / ApparenceModel。
- 语义：0xBA112B（函数 0xBA1110）在类型 flag 的 0x10 位为 0 时取本字段；随后 0xBA1280 解析该幽灵描述符并把它返回的 16 B 记录复制进 0xA98100(...) 的结果。运行时 RTTI 有 `TUniteGhost`（rd_mod 的 FPV 现场记录：TUniteGhost 是命令预览用虚拟单位，可能复用真实单位描述符、无 Movement）。
- 改法：最小试验改 #114237.InitialFlagSet（#114237 只被 #114236 引用，in=1）。换整套：克隆 #114236+#114237，新 DescriptorId，再改本字段 OREF 为 (新 id, class 82)。不要加无关槽。

#### ② BatimentGhostDescriptor → #114233 `BatimentGhost`

- 目标：`TUniteDescriptor`，top=True，`_ShortDatabaseName='Descriptor_Batiment_Ghost'`，`ClassNameForDebug='BatimentGhost'`，DescriptorId `00000000000000000000000001000000`，`StickToGround=True`，EXPR `$/GFX/Everything/Descriptor_Batiment_Ghost`。
- 2 个模块：
  - `Flags → #114234`（FlagsController，`InitialFlagSet=[33,34,38,41,50,53]`）
  - `Label → #114235`（`TWargameLabelModuleDescriptor`；LabelController；`DisplayDescriptor=IMPR 98`→`$/UI/Components/UIInGameCompanyLabelResources`；`IsSupply=True`；`IsBuilding=True`；`CompanyName=25981062837`）
- 语义：0xBA112B 的 flag 0x10 **置位**时取本字段（+0x20）。它是全库**唯一非公司 Label** 的宿主（其余 2,195 个 label 来自公司链），比 UnitGhost 多了建筑标签显示信息。
- 改法：34、38 是这套 ghost 独有 flag；33 与 UnitGhost 共用，41/50/53 与地面单位套重叠，语义多未知，不要“整理”。#114235 的 DisplayDescriptor 不是标量整数而是 IMPR。换整套：克隆 #114233+#114234+#114235，更新 DescriptorId，改字段 OREF（class 82）。

#### ③ FakeTargetInGeoDBDescriptor → #114260 `FakeTargetInGeoDB`

- 目标：`TUniteDescriptor`，top=True，`_ShortDatabaseName='Descriptor_Unit_FakeTargetInGeoDB'`，`ClassNameForDebug='FakeTargetInGeoDB'`，DescriptorId `00000000000000000000000006000000`，`StickToGround=True`；**没有 EXPR 路径**。
- 5 个模块：`Flags → #114264`（[104,105,57,24,17]）；`Position → #114265`（InGeoDb=True，Radius=1300.0，GfxDescriptorPorteur→#113586 `GfxPorteurUniteTerrestrePlaqueSurSol`，PorteurMustBeVisible=True，RelativeScanningPosition=(0,0,520)，HasNearlyNullBBox=True）；`Visibility → #114266`；`ScannerConfiguration → #113843`；`Scanner → #113841`（VisibilityRollRule→#113842→#59026/#59027）。没有 Selection / ApparenceModel / StateEngine。
- 语义：0xBB38EC（函数 0xBB36D0）读 +0x24，把描述符与坐标（[ebp+0xB8..0xC0]）传给通用 0xAFCED0（“由描述符创建实体”的 helper，全库 17 个调用者）；运行时 RTTI 有 `TUniteFakeTarget`。即 geo 库假目标模板。
- 改法：共享很多——#114264/#114266/#113841/#113843 与 #115169 FakeTargetForShowRoom 共享；#114265 私有但 Gfx #113586 被 4 处共用；#113842 只挂 #113841，但 #59026/#59027 各被 27 个 rule 共用。要改扫描/可见性/flag 就克隆整条链。Radius 1300 按全库口径（米≈raw×7/520）≈122.5 m（推断，未实测）。

#### ④ ModernWarfareVictoryPointDescriptor → #114261 `VictoryPoint`

- 目标：`TUniteDescriptor`，top=True，`_ShortDatabaseName='WargameVictoryPointUnitDescriptor'`，`ClassNameForDebug='VictoryPoint'`，DescriptorId `00000000020000000000000001000000`，**WorldIndex=9**（TUniteDescriptor 唯一值），无 StickToGround；EXPR `$/GFX/Everything/WargameVictoryPointUnitDescriptor`。
- 3 个模块：`Flags → #114267`（**VictoryFlagsController**，[102]）；`VictoryPosition → #114268`（`TPositionModuleDescriptor`，**只有 ControllerName='VictoryPositionController'**）；`VictoryCapturable → #114269`（`TCapturableModuleDescriptor`，**只有 ControllerName='VictoryCapturableController'**，**没有 RadiusCapture**）。
- 语义：Army General 胜利点实体模板。**唯一的疑点**：全部 10 处 [0x204B40C] 引用中没有 `[reg+0x28]` 的直接读取，也没有发现把实例指针拷贝到别处的代码。它可能经 EXPR 名（场景/脚本）访问，也可能是遗留字段，未证。
- 改法：不要因静态没有读点就删。要试改可就地改 #114267.InitialFlagSet，或克隆 #114261+#114267/#114268/#114269（三者 in=1，只被 #114261 引用）后把本字段指向克隆。WorldIndex 如果改，从 1..9 取值域选，未实测。

#### ⑤ ModernWarfareStrategicTeamDescriptor → #114262（TModularUnitDescriptor）

- 目标：`TModularUnitDescriptor`，top=True，`_ShortDatabaseName='WargameStrategicTeamUnitDescriptor'`，DescriptorId `00000000000000000000000033000000`（u32 [0,0,0,51]），**WorldIndex=4**，EXPR `$/GFX/Everything/WargameStrategicTeamUnitDescriptor`；无 ClassNameForDebug。
- 5 个模块（**T_LIST of 单键 T_MAP**，不是 TModuleSelector）：
  - `[0] TeamStrategicActionModule → #114270`（TTeamStrategicActionModuleDescriptor，TeamStrategicActionController）
  - `[1] TeamCurrencyManagerModule → #114271`（StrategicTeamCurrencyManagerController，PiggyBanks=[#114275 CurrencyType=1, #114276 CurrencyType=2]）
  - `[2] TeamDescription → #114272`（TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor，TeamDescriptionController）
  - `[3] ModernWarfareStrategicTeamInviteMode → #114273`（ModernWarfareStrategicTeamInviteModeController）
  - `[4] LinkAlliance → #114254`（LinkAllianceController，**与经典 Team #114244.Modules[7] 共享**）
- 语义：Army General 战略 Team 模板。两个静态读点 0xD7D385（函数 0xD7D170）与 0xD7D7FC（函数 0xD7D590）读 +0x2C 并调用 0xAFCED0 创建实体；这证明它是战略团队实体的创建入口（触发流程未测）。
- 改法：**别原地改 #114254**（经典 Team 也用）；#114270..#114273 与 #114271 的 piggybank 均只被 #114262 链引用，可克隆。克隆需新 16 B DescriptorId + 唯一 _ShortDatabaseName；保持 5 项单键 map 形状。改战略货币种类去 #114275/#114276，改初始政治点去战役配置（不在本表）。

#### ⑥ ModernWarfareStrategicAllianceDescriptor → #114263（TModularUnitDescriptor）

- 目标：`TModularUnitDescriptor`，top=True，`_ShortDatabaseName='WargameStrategicAllianceUnitDescriptor'`，DescriptorId `01234000000000000000000034000000`（u32 [4203265,0,0,52]），**WorldIndex=3**，EXPR `$/GFX/Everything/WargameStrategicAllianceUnitDescriptor`；无 ClassNameForDebug。
- 1 个模块：`[0] StrategicAllianceDescription → #114274`（`TStrategicAllianceDescriptionModuleDescriptor`，ControllerName `AllianceDescriptionController`）。
- 语义：Army General 战略 Alliance 模板；0xD7CB73（函数 0xD7C830）读 +0x30 并调用 0xAFCED0。经典 Alliance #114245 用的是 `TAllianceDescriptionModuleDescriptor` #114255，**不同对象/类、controller 字符串同名**，不要混。
- 改法：克隆 #114263 时连 #114274（in=1）一起；对象没有文本/图标字段，改文案请另找类或运行时。

## 3. 引用关系、登记与可达性

### 3.1 0 入边，但绝不是孤儿

- 对 `data/ndf/everything.ndfbin` 全部 **126,019 个对象 / 385,812 个 ObjectReference 槽**（含 List / MapList / Map 的 key 与 value）递归扫描：**指向 #114259 的入边 0 条**；#114259 自身出边 6 条。
- 6 个目标对象**各自恰有 1 条入边**，来源全是 #114259；没有别的类/对象引用它们（这是模板专属关系）。
- 从 #114259 的引用闭包 **30 对象 / 21 类**（ids 见 JSON）。闭包内共享子对象（in≥2）：#114254（2）、#114264（2）、#114266（2）、#113841（2）、#113843（2）、#113586（4）、#59026（27）、#59027（27）；其余 21 个 in=1。
- T-34-85M #19914 的引用闭包 295 对象 / 107 类与它 **0 交集**。`/unit` 的 T-34 引用树、nest_graph 都到不了它。
- **TOPO**：`#114259 ∈ n.top_objects`（30,258 个之一）。
- **EXPR**：15,874 条唯一路径里 0 条指向 #114259。六个目标中 #114236、#114233、#114261、#114262、#114263 各有一条导出；#114260 没有。
- **为什么不是孤儿**：EXE RTTI 有 `TSingleton<TModernWarfareUniteDescriptorConstantes>`（re_rtti L8766），类元数据 0x204DEEC、工厂 0xCC3E50、实例指针 **0x204B40C**、属性绑定 0xCC6670 与 5 个字段读点都在（§4）。

### 3.2 经典对照（不要混）

| 类 | class 索引 | 唯一实例 | 字段 |
|---|---:|---:|---|
| `TUniteDescriptorConstantes` | 277 | #114243 | `TeamUnitDescriptor→#114244`、`AllianceUnitDescriptor→#114245`、`GroupUnitDescriptor→#114246`（WargameGroup，WorldIndex=1 的 TUniteDescriptor） |
| `TModernWarfareUniteDescriptorConstantes` | 290 | #114259 | 6 个（见 §2） |

经典三件套 → 8 模块 Team #114244 / 1 模块 Alliance #114245 / WargameGroup #114246；Army General 六件套多了 ghost ×2、FakeTarget、VictoryPoint，**没有 Group**。两者互不引用、各自 0 入边。

## 4. EXE 静态证据

文件：`data/orig/WarGame3.exe.orig`（与安装目录 WarGame3.exe 同 SHA-256；只读）。地址为 imagebase 0x400000 下的 VA。

### 4.1 RTTI / 注册 / 工厂 / 字段绑定

- **RTTI**：`re_rtti.txt` L8765 = 0x1EF27E8 `.?AVTModernWarfareUniteDescriptorConstantes@IA@Eugen@@`；L8766 = 0x1EF2828 `.?AV?$TSingleton@VTModernWarfareUniteDescriptorConstantes@IA@Eugen@@$0A@@Meta@Eugen@@`。→ C++ 单例，非普通 NDF 对象。
- **字符串**：类名串 VA **0x19C7794**；6 个属性名串 VA 0x19C77BC / 0x19C77D0 / 0x19C77E8 / 0x19C7804 / 0x19C7828 / 0x19C7850（依次 UnitGhost/BatimentGhost/FakeTargetInGeoDB/VictoryPoint/StrategicTeam/StrategicAlliance）。
- **类注册** 0xCBCFA0 起：`cmp [0x2011CD4],0` →（需要时 0x557E30）→ 读 `[0x204DEEC]` 判空 → `push 0; push 0x34; push 0x19C7794; push 0xCC3E50; push [0x2011CD4]; call 0x54F140` → `mov [0x204DEEC],eax`。classinfo = **0x204DEEC**，对象大小 **0x34 B**。
- **工厂** **0xCC3E50**：`push 0x34; call 0x556F90` 分配；`call 0x54EC90` 基类构造；**`0xCC3EC2 mov [0x204B40C],edi`（单例实例指针）**；`0xCC3ECD mov [edi],0x19C7764` 设 vtable；`0xCC3EDE–0xCC3F01` 把 +0x1C/+0x20/+0x24/+0x28/+0x2C/+0x30 六字段清 0。
- **字段绑定** **0xCC6670**：`mov esi,[0x204DEEC]`；对 6 个名字串分别 `push offset; push 0; push 名字串`，前 4 个用 binder **0xBBED70**（+0x1C/+0x20/+0x24/+0x28），后 2 个用 **0xA7E5F0**（+0x2C/+0x30），然后 `call 0x5658A0` 放进 classinfo。调用点 0xCC6680 / 0xCC6699 / 0xCC66B2 / 0xCC66CB / 0xCC66E4 / 0xCC66FD。偏移与 NDF 的 prop 顺序完全一致。
- **vtable 0x19C7764**（10 slot）：0xCBBCD0, 0x5690B0, **0xCC9A70**, 0x557690, 0x55AB50, 0x55AC80, 0x530B30, 0x55D190, 0x55D5D0, 0x563B90。slot2 `0xCC9A70` = `mov eax,[0x204DEEC]; ret`（classinfo getter）；slot7 通用 0x55D190，**没有本类专用 apply**。
- **析构** 0xCBA400：依次释放 +0x30→+0x1C 六个引用并重置 vtable；另有 0xCBA4xx / 0xCBB4xx 的清理路径把 [0x204B40C] 清 0。

### 4.2 实例指针 [0x204B40C] 的 10 处引用

| 类别 | 地址 |
|---|---|
| 工厂写 | 0xCC3EC2 |
| 析构/清理（读实例+0xC 调 0x514C30 后清零） | 0xCBA523、0xCBA543、0xCBB40B、0xCBB42B |
| **字段读点** | **0xBA112B、0xBB38EC、0xD7CB73、0xD7D385、0xD7D7FC** |

→ 5 个读点覆盖 5 个字段；**+0x28 没有直接读取**。

### 4.3 5 个字段读点

| 读点 | 所在函数 | 读取字段 | 指令/上下文 | 解读 |
|---|---|---|---|---|
| **0xBA112B** | 0xBA1110 | +0x1C / +0x20（二选一） | `test byte ptr [eax],0x10` 后 `mov eax,[0x204B40C]`；ZF=0 → `mov ecx,[eax+0x20]`（BatimentGhost）；ZF=1 → `mov ecx,[eax+0x1C]`（UnitGhost）；`call 0xBA1280` 后把 16 B 记录复制到 `0xA98100(...)` 的结果；再按 0x400/0x4000/0x800 位调 `0xA97440(…, 0x2A/0x0E/0x0B)` | flag 0x10 置位 = 建筑幽灵，否则单位幽灵；疑似 ghost/预览实体的类型记录填充 |
| **0xBB38EC** | 0xBB36D0 | +0x24 | `mov eax,[0x204B40C]; mov ecx,[eax+0x24]; … push ecx; … call 0xAFCED0`；上下文有 [ebp+0xB8..0xC0] 坐标 | 用 FakeTargetInGeoDB 模板创建假目标实体（Runtime RTTI `TUniteFakeTarget`） |
| **0xD7CB73** | 0xD7C830 | +0x30 | `mov eax,[0x204B40C]; push 0; push 1; push [eax+0x30]; … call 0xAFCED0` | 用战略 Alliance 模板创建实体 |
| **0xD7D385** | 0xD7D170 | +0x2C | `mov eax,[0x204B40C]; … push [eax+0x2C]; … call 0xAFCED0`（直接调用者 0xD83571） | 用战略 Team 模板创建实体 |
| **0xD7D7FC** | 0xD7D590 | +0x2C | 同上模式；`push [eax+0x2C]` → `call 0xAFCED0`（直接调用者 0x9E8C1B） | 另一条战略 Team 创建路径 |

- 0xAFCED0 是通用“由描述符创建实体”的 helper（全 .text 17 个调用者），它先按描述符的 [esi+0x20] 选表、再 `call 0xB012C0/0xAFCF10` 初始化实体。本次未完全解码其参数 1/0 的语义。
- 0xBA1280 会返回一个带 [0] flags、[4]、[0xC] 的结构（16 B 从 [esi] 复制进 0xA98100 结果）；其具体类/字段未完全解码。
- **没有**发现 `[reg+0x28]` 的直接读取，也没有找到把实例指针复制到其它全局的代码。

### 4.4 社区 / 旧资料检索

- `archive/research` 全目录 grep：`TModernWarfareUniteDescriptorConstantes`、`ModernWarfareStrategicTeamDescriptor`、`UnitGhostDescriptor`、`BatimentGhost`、`FakeTargetInGeoDB` 等 → **没有**直接说明。
- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/*.md`：Ghost / Strategic / VictoryPoint / UniteDescriptorConstantes **0 命中**。
- rd_mod 的 FPV 现场笔记 `archive/research/rd_mod-src/fpv.md` L379–385：命令预览曾出现 `TUniteGhost`（描述符可与真实单位相同，无 Movement，Experience 回调曾崩）；`.../runtime/smoke_self/runtime.cpp` L255 也写 “Orders create TUniteGhost previews without a movement module”。这只能证明运行时 TUniteGhost 的用途，**不能**直接等同本常量读点。
- web_search（2026-12-22）8 组查询（类名/字段名 + Wargame / NDF / Army General / modding）没有找到直接讲解本类的社区页面；只返回通用 NDF 编辑器教程与工具（如 [moddingSuite](https://github.com/is-consulting/moddingSuite)、[Wargame Red Dragon Modding guide](https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic)）。因此本档的语义主要来自只读数据 + EXE 静态。

## 5. 怎么用 / 怎么改（操作口径）

1. **定位**：表编辑器按类 `TModernWarfareUniteDescriptorConstantes`（class 索引 290）或对象 id **114259** 打开；对象页显示 6 个 ObjectReference，可沿它们钻到 6 个模板及其模块。`/unit` 从普通单位（包括 T-34）**点不到**。
2. **不要克隆这层常量**：0 入边、无 EXPR；引擎读 TSingleton 的实例指针 [0x204B40C]。克隆 #114259 得到的是无引用新对象（测 MWU-T7 验证）。要改就在隔离副本里改原对象/模板。
3. **换整套模板**：改 #114259 的 16 B OREF（id+classId）。前四字段 classId 必须 = 82（TUniteDescriptor），后两字段必须 = 278（TModularUnitDescriptor）。要保留原版先 clone 目标对象与其模块，再把字段改指 clone。
4. **改模板内部**：
   - ghost flags：#114237（unit）/ #114234（building）
   - building label：#114235（DisplayDescriptor 是 IMPR，不是普通 int；无贴图/文案字段）
   - fake target：Position #114265（Radius、InGeoDb、HasNearlyNullBBox 等）、Flags #114264、Visibility #114266、Scanner #113841/#113842、ScannerConfiguration #113843
   - victory point：#114267 Flags [102]、#114268 Position（只有 controller）、#114269 Capturable（只有 controller）
   - strategic team：#114270、#114271→#114275/#114276、#114272、#114273、#114254（**共享**）
   - strategic alliance：#114274
5. **共享先克隆**：#114254 与经典 Team；#114264/#114266/#113841/#113843 与 #115169；#113586 有 4 个引用者；#59026/#59027 各 27 个。原地改这些会波及闭包外的对象。
6. **影响面**：全局，没有 per-unit / per-map 覆盖。先备份 `everything.ndfbin`，一次一字段、读回 6/6，再按 §6 的 tests 去实机验证。

## 6. 实验规格（全部 not_run；由 lead 的统一通道执行）

| id | 改法 | 期望/判据 |
|---|---|---|
| **MWU-T1** unit-ghost-flags | 只把 #114237.InitialFlagSet [33,41,50,53] → [41,50,53]（删 33）或 []；原版对照 | 进 Army General/触发 ghost 预览；若预览异常/消失→常量 ghost 模板被此处消费；若不变→预览走真实单位描述符（rd_mod 观察）或未触发 |
| **MWU-T2** swap-ghost-templates | #114259.UnitGhostDescriptor 改作 (114233,82)（建筑幽灵）或反向 BatimentGhostDescriptor→(114236,82) | 预览若随模板变（带 Label/缺 Flags/报错）→+0x1C/+0x20 二选一被消费 |
| **MWU-T3** building-ghost-label | 克隆 #114233 链，克隆的 #114235 IsBuilding 改 False 或移除 Label 槽，再改常量字段指向克隆 | 标签/显示变化→BatimentGhost 模板被消费；不变→该读点在测试场景未触发 |
| **MWU-T4** fake-target-position | #114265.Position.Radius 1300→2600，或 #114264.InitialFlagSet 删 104；在能生成 FakeTargetInGeoDB 的剧本/命令中测侦查/扫描距离 | 发现距离/可见性随之变→+0x24 读点与 FakeTarget 链被消费；否则换触发点 |
| **MWU-T5** victory-point | A：#114267.InitialFlagSet 102→[104,105,57,24,17]；B：克隆 #114261+#114267/#114268/#114269 改 WorldIndex=1 后重指 #114259 的 +0x28；C 原版 | 胜利点表现/得分变化→+0x28 被实际消费（可能经 EXPR 或其它路径）；完全不变→继续查 EXPR 查找/legacy |
| **MWU-T6** team-currency | #114276.CurrencyType 2→1（或反向）；开 Army General 战略层新局 | 若 2 个 piggybank 被初始化，应看到两种货币绑定变化/报错；不变→战略货币初始化另有路径 |
| **MWU-T7** clone-constant-no-effect | `clone_object(#114259)` 得新 top 对象 X 原样不改；不改原版 | 行为应与原版完全相同（X 0 入边、无 EXPR、TSingleton 仍指原对象）→ 证克隆常量本身无效 |
| **MWU-T8** shared-linkalliance | 隔离副本改共享 #114254.ControllerName（需选库内合法 controller），读回 #114244.Modules[7] 与 #114262.Modules[4] | 两模式都变化→共享确认；只有一边变化→可能按模式复制/缓存，复查引用 |

**不要**在没有备份的副本里改；尤其不要同时改共享子对象。

## 7. 历史层与全包分布

- `_ndfL_131544.orig`：2,664 个 ndfbin 全解析 0 失败 → 仅 `pc\ndf\patchable\gfx\everything.ndfbin`，仅 #114259。
- VFS（`core/game_data.py`）：12,093 个 ndfbin 全解析 0 失败 → 仅 everything 的 #114259。
- 11 个历史 everything 全部：**1 实例 / 6 字段 / 顺序与目标类一致**；对象 id 随层迁移：

| 层 | 常量对象 | UnitGhost | BatimentGhost | FakeTargetInGeoDB | VictoryPoint | StrategicTeam | StrategicAlliance |
|---|---:|---:|---:|---:|---:|---:|---:|
| 48574 / 49125 / 49964 | 103669 | 103646 | 103643 | 103670 | 103671 | 103672 | 103673 |
| 58710 | 108741 | 108718 | 108715 | 108742 | 108743 | 108744 | 108745 |
| 59095 | 108942 | 108919 | 108916 | 108943 | 108944 | 108945 | 108946 |
| 59638 / 68335 / 72352 / 116084 | 108944 | 108921 | 108918 | 108945 | 108946 | 108947 | 108948 |
| 130278 / 131544 | 114259 | 114236 | 114233 | 114260 | 114261 | 114262 | 114263 |

- 所有层 class 索引恒 290，top=True，六个目标类恒 4×TUniteDescriptor + 2×TModularUnitDescriptor。没有源 `.ndf` 可查（VFS 只有编译产物 ndfbin）。
- 没有发现第二个实例；`TModernWarfareUniteDescriptorConstantes` 不在其它 ndfbin 文件里出现。

## 8. 坑（务必先读）

1. **不是模块**：无 ControllerName / Modules / DescriptorId / _ShortDatabaseName；挂不进任何单位 Modules、不在 selector 链上、T-34 引用树不可达。
2. **0 入边 + 无 EXPR ≠ 死数据**：TSingleton RTTI、类注册、工厂、实例指针 0x204B40C、5 个读点都在。不要删 #114259 / 六个模板。
3. **克隆 #114259 无效**：引擎读 class singleton，不读 NDF 入边；克隆件无 EXPR 名。
4. **全局单例**：改一处影响所有 Army General 对局/战役；先备份、隔离、一次一字段。
5. **classId 必须匹配**：前 4 项 class 82（TUniteDescriptor），后 2 项 class 278（TModularUnitDescriptor）。只改 id 不改 classId 会按错类型解释。
6. **共享不能原地改**：#114254（经典 Team）、#114264/#114266/#113841/#113843（FakeTargetForShowRoom）、#113586（4 个 Position）、#59026/#59027（27 个 visibility rule）。
7. **ghost 模板极简**：UniteGhost 仅 Flags，BatimentGhost 仅 Flags+Label；无 Movement/GhostManager/Selection/StateEngine。0xBA112B 只复制 16 B 记录并设置类型位，不是克隆整单位。
8. **#114235 的 Label 唯一**：DisplayDescriptor 是 IMPR slot 98（`$/UI/Components/UIInGameCompanyLabelResources`），不是 TRAN[98]；IsSupply+IsBuilding 都为 True。不要按常见公司 label 的 6 个 token 字段去补。
9. **FakeTargetInGeoDB 无 EXPR**，但 +0x24 读点确实从常量进入；不要因 EXPR 表没有就认为无效。
10. **VictoryPoint 的 +0x28 没找到直接读点**；不要删、不要下“废字段”结论。其模板 #114261 还有 EXPR `WargameVictoryPointUnitDescriptor`。
11. **VictoryPosition/VictoryCapturable 只有 ControllerName**；VictoryCapturable 没有 RadiusCapture（与普通 Capturable #34816 不同）；WorldIndex=9 是 TUniteDescriptor 唯一值。
12. **战略 Team/Alliance 是 TModularUnitDescriptor**（无 ClassNameForDebug）；不要照 TUniteDescriptor 的“Descriptor_+ClassName”惯例补名字/字段。克隆需新 16 B DescriptorId + 唯一 _ShortDatabaseName。
13. **经典 vs 战略槽名相同但落点不同**：TeamCurrencyManagerModule #114248 vs #114271；TeamDescription #114253 vs #114272；AllianceDescription #114255 vs #114274。
14. **WorldIndex 不是唯一键**：Team=4、Alliance=3（与经典 Alliance 同值）、VictoryPoint=9。
15. **EXE 静态地址为只读反汇编，未运行**；0xAFCED0 参数、0xBA1280/0xA98100 的 16 B 结构未完全解码。
16. **DEEP_ERRATA E-001/E-004**：本类 6 字段是 0xBBBBBBBB ObjectReference，不适用 import 误读；闭包内 #114235.DisplayDescriptor 要按 IMPR 解析。
17. **11 个历史层全同构**：不要指望补丁替你改好这组模板。

## 9. 未解问题（open_questions）

1. **+0x28 的消费者**：全 .text 的 [0x204B40C] 10 处引用没有 `[reg+0x28]`，也没找到实例指针的拷贝。它是否经 EXPR `$/GFX/Everything/WargameVictoryPointUnitDescriptor`、场景/存档/编辑器访问，或只是旧版遗留？
2. **0xBA1110 的触发场景**：命令预览？敌方最后已知位置 ghost？建筑放置 ghost？flag 0x10 的官方类型字段是什么（从二选一关系看像 building，但未证）？0xBA1280 返回的 16 B 结构、0x400/0x4000/0x800→0x2A/0x0E/0x0B 的含义？
3. **0xBB36D0 的 FakeTargetInGeoDB 创建路径**由谁触发？FakeTargetInGeoDB 与 FakeTargetForShowRoom 的差异是否只在 Position？实际只在 Army General 用吗？
4. **0xAFCED0 的 (1,0) 参数语义**；两个战略 Team 读点 0xD7D385 / 0xD7D7FC 各是哪条流程（初始设置 / 读档 / UI）？
5. **按名查找与常量字段是否并存**：5 个模板有 EXPR 名、#114260 没有；如果克隆模板，按名查到的是原版还是克隆？改了常量字段后，按名查找仍会命中旧对象吗？
6. **克隆接受度**：字段改指 clone（保持 classId）是否被引擎接受？新 16 B DescriptorId / 唯一 _ShortDatabaseName 是否校验？
7. **字段 classId 是否参与运行时分派**：把 TUniteDescriptor 字段指向 TModularUnitDescriptor 或反向，会加载报错、运行崩溃还是静默错用？
8. **间接消费者**：classinfo 0x204DEEC、反射/vtable/脚本绑定/存档是否还有本类读取者？本轮只扫了 [0x204B40C] 直接引用。
9. **运行时效果全未实测**（tests 全 not_run）：ghost、假目标、胜利点、初始 Team/Alliance 资源都需要 lead 的统一测试通道确认。

## 10. 来源

- `docs/modules/DEEP_PLAN.md` §2、§3；`docs/NDF_DATA_GRAMMAR.md`；`docs/modules/DEEP_ERRATA.md` E-001/E-004。
- [schema_reference.json](../../../data/reports/schema_reference.json) → `TModernWarfareUniteDescriptorConstantes`（objects=1，6 props，used=1/total=1/fill=1.0）。
- [class_schema_all.json](../../../data/schema/unit_schema/class_schema_all.json) → `TModernWarfareUniteDescriptorConstantes`（objects=1，property_count=6）。
- [UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L582（1 实例 / 6 属性）。
- `data/ndf/everything.ndfbin`（SHA-256 见页首）；`data/orig/WarGame3.exe.orig`（SHA-256 见页首）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L8765–8766（本类 + TSingleton）、L7878–7879（经典对照）。
- [TModularUnitDescriptor.json](../../../data/modules/deep/TModularUnitDescriptor.json) / `.md`（#114262/#114263、5/1 模块、共享 #114254、WorldIndex、DescriptorId）。
- [TUniteDescriptor.json](../../../data/modules/deep/TUniteDescriptor.json) / `.md`（OTHER 9：#114233/#114236/#114260/#114261 的字段/模块/入边）。
- [TTeamCurrencyManagerModuleDescriptor.json](../../../data/modules/deep/TTeamCurrencyManagerModuleDescriptor.json) / `.md`；[TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.json](../../../data/modules/deep/TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.json) / `.md`；[TAllianceDescriptionModuleDescriptor.json](../../../data/modules/deep/TAllianceDescriptionModuleDescriptor.json) / `.md`；[TGroupModuleDescriptor.json](../../../data/modules/deep/TGroupModuleDescriptor.json) / `.md`（经典 #114243 对照、TSingleton）。
- [TFlagsModuleDescriptor.json](../../../data/modules/deep/TFlagsModuleDescriptor.json) / `.md`；[TGfxDescriptorPorteur.json](../../../data/modules/deep/TGfxDescriptorPorteur.json) / `.md`；[TVisibilityModuleDescriptor.json](../../../data/modules/deep/TVisibilityModuleDescriptor.json) / `.md`；[TScannerConfigurationDescriptor.json](../../../data/modules/deep/TScannerConfigurationDescriptor.json) / `.md`；[TCapturableModuleDescriptor.json](../../../data/modules/deep/TCapturableModuleDescriptor.json) / `.md`；[TWargameLabelModuleDescriptor.json](../../../data/modules/deep/TWargameLabelModuleDescriptor.json) / `.md`；[TPositionModuleDescriptor.json](../../../data/modules/deep/TPositionModuleDescriptor.json) / `.md`。
- `archive/research/rd_mod-src/fpv.md` L379–385；`archive/research/rd_mod-src/development/tools/runtime/smoke_self/runtime.cpp` L255（TUniteGhost 预览现场）。
- web_search：`TModernWarfareUniteDescriptorConstantes`、`ModernWarfareStrategicTeamDescriptor Wargame`、`WargameVictoryPointUnitDescriptor`、`Wargame Red Dragon UnitGhostDescriptor`、`Wargame Red Dragon BatimentGhost`、`Wargame Red Dragon Army General modding strategic team NDF`、`Wargame Red Dragon NDF UniteDescriptorConstantes mod`、`Wargame Red Dragon ghost placement unit preview descriptor` → **无直接社区文档**；只有通用 NDF 编辑器资源（[moddingSuite](https://github.com/is-consulting/moddingSuite)、[Modding guide](https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic)）。
- 旧 `docs/modules/05-identity-logic.md` 未收录本类；`archive/shelved/bigmek_data/schema/component_audit.json` 等旧数据仅有计数（见 §1）。
