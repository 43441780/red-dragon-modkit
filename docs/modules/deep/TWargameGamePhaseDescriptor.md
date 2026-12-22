# TWargameGamePhaseDescriptor — 经典 Wargame 指挥阶段描述符（WargameCommandPhase）

> 状态：**needs_test**（数据/引用/EXE 静态 = 确定；运行期行为未实机验证）· 置信度：**推测**  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544；375 类 / 1,996 属性 / 126,019 对象 / 30,258 TOPO / 15,872 EXPR 导出），本轮全量重算。  
> EXE 基准：`data/orig/WarGame3.exe.orig`（30,103,040 B，imagebase 0x400000，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`），只读静态。  
> 机器可读版：[TWargameGamePhaseDescriptor.json](../../../data/modules/deep/TWargameGamePhaseDescriptor.json) · 作者 deep-wargamegamephase · 2026-12-22

## 0. 一句话

**`TWargameGamePhaseDescriptor` 全库只有 1 个实例 `#18572`：经典 Wargame 战斗阶段机里的「指挥 / 战斗阶段」描述符。它只有 2 个字段——`GamePhaseType=2`（WargameCommandPhase）和 `ZoneManagerDescriptor→#18574 TCommandementZoneManagerDescriptor`（20 字段）——却接起了整条指挥阶段链：`TGamePhaseManagerDescriptor #18571` 按类型查到它 → 共享工厂 `0xC01380` 造出 `TCommandGamePhase` → 后者用 `#18574` 的 `CreateManager 0xBC5D00` 建出指挥区管理器。** 本类没有时长、NextPhase、宽限或暂停字段。

```text
TGamePhaseManagerDescriptor #18571        (top, 0 入边, EXPR $/GFX/Everything/gamePhaseManagerDescriptor, InitPhaseType=2)
 ├─ GamePhaseDescriptorList[0] ─────────────→ TWargameGamePhaseDescriptor #18572   (top, 入边 1, 无 EXPR 名)
 │                                               ├─ GamePhaseType = 2  (Int32, +0x14)  → 0xAB3FF0 按类型命中
 │                                               └─ ZoneManagerDescriptor = #18574 (OREF, +0x10)
 │                                                     └─ TCommandementZoneManagerDescriptor #18574 (class 65, 20 字段)
 │                                                           └─ CreateManager (vtable+0x28 = 0xBC5D00) → TCommandementZoneManager
 └─ GamePhaseDescriptorList[1] ─────────────→ TDeploiementGamePhaseDescriptor #18573 (GamePhaseType=1, 4 字段)
                                                   └─ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575 (19 字段)

命中时的调用（只读 EXE 静态）：
  0xAB3FF0: 遍历 list，cmp [desc+0x14] == requested type，first-match → #18572
  0xAA3310: 读 [manager+0xC] pending type → 0xAB3FF0 → call [desc.vtable+0x28] = 0xC01380 CreatePhase
  0xC01380: [desc+0x14]==2 → new(0x18) + 0xBC18B0(TCommandGamePhase, vtable 0x19BAC04)
  0xBC18B0 → 0xAA0240(2, desc): [phase+4]=2, [phase+8]=desc; [desc+0x10]!=0 → call [desc.vtable+0x28] → [phase+0x10]
  0xAA0240 用的 #18574 vtable 槽 10 = 0xBC5D00 → TCommandementZoneManager（指挥区）
```

## 1. 数据速览

| 项 | 值 |
|---|---:|
| class_id | **63** |
| 对象数 | **1**（`#18572`） |
| OBJE 偏移 | `1256440` |
| `top` | `True`（TOPO 30,258 个之一，只出现 1 次） |
| 声明属性数 | **2**（prop_id 346 / 347；全库只此对象使用） |
| 填充 | 2 / 2 |
| 入边 / 出边 | 1 / 1（唯一入边来源 `#18571.GamePhaseDescriptorList[0]`；唯一出边到 `#18574`） |
| 前向闭包（含自身） | **50** 个对象 / 20 个类（其中 24 个 top） |
| 反向闭包（含自身） | **2**：`#18572, #18571` |
| 与 T-34 `#19914` 闭包（295）交集 | **0** |
| 与 `TWorldInterface #115030` 闭包（18,364）交集 | **35** |
| EXPR 导出名 | **无**（`#18571` 的导出名是 `$/GFX/Everything/gamePhaseManagerDescriptor`） |
| `ClassNameForDebug` / `_ShortDatabaseName` | 无 |
| 在 `/unit` / `data/editor/project.json` / `CLONE_CLASSES` | 不在 / 无 / 无 |

对象在 OBJE 里连续成块，像一批追加的经典战斗阶段族：

```text
#18571 TGamePhaseManagerDescriptor      GamePhaseDescriptorList=[#18572,#18573], InitPhaseType=2
#18572 TWargameGamePhaseDescriptor       ZoneManagerDescriptor=#18574, GamePhaseType=2
#18573 TDeploiementGamePhaseDescriptor   ZoneManagerDescriptor=#18575, GamePhaseType=1, GracePeriodForTimer=20, StepList=[#18576..#18579]
#18574 TCommandementZoneManagerDescriptor
#18575 TDeploiementZoneManagerDescriptor
#18576–#18579 TGracePeriodStepForDeploiementTimer
```

## 2. 声明的两个属性（全覆盖）

| 属性 | prop_id | wire 类型 | C++ offset | 填充 | 本对象的值 |
|---|---:|---|---:|---:|---|
| `ZoneManagerDescriptor` | 346 | ObjectReference（0xBBBBBBBB，8 B） | **+0x10** | 1/1 | `(18574, class_id 65)` → `TCommandementZoneManagerDescriptor` |
| `GamePhaseType` | 347 | Int32（4 B） | **+0x14** | 1/1 | `2` |

> 注意顺序：`schema_reference.json` 的展示把 `GamePhaseType` 排在前面，但 prop_id / EXE offset 是 `ZoneManagerDescriptor` 在先（346 / +0x10）、`GamePhaseType` 在后（347 / +0x14）。  
> C++ 基类 `TGamePhaseDescriptor` 的字段注册 `0xAA7EC0` 还登记了一个 **`MenuDescriptor` @ +0xC**（见 §4.6），但此 build 的 NDF **1,996 个属性名里没有任何 `MenuDescriptor`**；NDF 载入的 `#18572` 只有上表 2 个属性。

### 2.1 `GamePhaseType` — Int32，2 = WargameCommandPhase

- **是什么**：`TGamePhase::Type` 枚举值（EXE 名表 VA `0x1D95668` 的 `(name, value)` 对）：
  `5 ModernWarfareCampDynInitPhase`、`4 ModernWarfareCampDynRealisationPhase`、`3 ModernWarfareCampDynEnvoiOrdrePhase`、**`2 WargameCommandPhase`**、`1 WargameDeploiementPhase`、`0 NotInitialized`。
- **谁读它**：
  1. `TGamePhaseManager` 的 `0xAB3FF0`：在 `GamePhaseDescriptorList` 中逐项 `cmp [desc+0x14], 请求type`，first-match；`#18571.InitPhaseType=2`（默认起点）命中本对象。
  2. 本对象 vtable 槽 10（+0x28）的 `0xC01380 CreatePhase`：`[desc+0x14]==1` → `new(0xC0)+0xBCF710`（`TDeploiementGamePhase`）；`==2` → `new(0x18)+0xBC18B0`（`TCommandGamePhase`，vtable `0x19BAC04`）；其它 → `nullptr`。
- **全库值**：`GamePhaseType` 只出现在 5 个对象上：`1=#18573`、`2=#18572`、`3=#18630`、`4=#18631`、`5=#18629`。`#18571.InitPhaseType=2` 也指向本对象。
- **改法/坑**：`NdfEditor.set_scalar(...,'GamePhaseType',v)` 能改 Int32，但**正常不要改唯一实例**。改成 1 会与 `#18573` 重复，且 `#18572` 在 `#18571` 列表 `[0]` 会先命中 → `type 1` 被解析成本对象、`0xC01380` 按 1 建 `TDeploiementGamePhase`（却用 `#18574` 指挥区管理器）；同时 `type 2` 缺失：部署计时结束写 `pending 2` 后 `0xAA3310` 查不到（此路径有判空），Init 默认路径 `0xAA6970` 没判空（推测空指针崩溃）。改成 3–5 或更大：若仍被调用，`0xC01380` 走 `nullptr`。要试另一条流程：clone 阶段描述符 + 重建 `#18571.GamePhaseDescriptorList`，并同步 `InitPhaseType`。

### 2.2 `ZoneManagerDescriptor` — ObjectReference → #18574（20 字段）

- **是什么**：指挥阶段的 zone manager 描述符句柄，也是本对象**唯一出边**。8 B = `(target id 18574, target class id 65)`。
- **运行期怎么被读到**：`0xAA0240`（phase 基类 ctor）在保存 desc 后检查 `[desc+0x10]`：非空就 `mov eax,[ecx]; call [eax+0x28]`（CreateManager）→ `mov [phase+0x10],eax`。对 `#18572`，`#18574` 的 vtable `0x19BA75C` 槽 10 = `0xBC5D00`，new 0x1C 的 `TCommandementZoneManager`；其内部按 `TCommandementZoneManagerDescriptor` 的 command 布局读字段。
- **下游 20 字段（属于 #18574，不属于本类）**：#18574 的 11 个 OREF 直接子对象是 `AreaDefaultEffect #18580`、`AreaBlockedZoneEffect #18581`、`CommandPointFeedbackDescriptor #18582`、`ReinforcementLocationFeedbackDescriptor #18583`、4 个走廊 path `#18584–#18587`、3 个增援文本 wrapper `#18588–#18590`；另 1 个 import `AreaManagerProxy` raw 55 → `$/M3D/Scene/CommandZoneManagerProxy`，8 个 Float32（Size 25000/25000/25000/35000/35000，Offset 5000×3）。这些在 `TCommandementZoneManagerDescriptor` 深档里有逐项说明。
- **典型值/对照**：`#18572 → #18574`（class 65，20 字段）；兄弟 `#18573 → #18575`（class 66，19 字段）。全库 `ZoneManagerDescriptor` 属性只有这两条。
- **改法**：OREF 不能 `set_scalar`，要用 `core/ndf_build.py` 或自写 8 B 等长 patch（target id + target class id 都要写对）。想只改指挥阶段：`clone #18574→g_zm`，把 `#18572.ZoneManagerDescriptor→@g_zm`；`#18574` 自己的 8 个 Float32 与 `#18581/#18582/#18588–#18590` 是私有的（入边 1），其余直接子对象共享：`#18580` 3 入边、`#18583` 3 入边、`#18584–#18587` 各 2 入边、标签 `#18595/#18601–#18603` 各 3 入边。**不要**指到 `#18575` 或 `#115036`（不同描述符类、布局不同）。

### 2.3 `MenuDescriptor` — EXE 有注册，NDF 无此属性（幽灵字段）

基类字段注册 `0xAA7EC0` 登记的三个 offset 是：

| offset | 名字 | NDF 是否声明 | 说明 |
|---:|---|---|---|
| +0xC | `MenuDescriptor` | **否**（全库 0 个属性名） | `0xAA0240` 在 `[desc+0xC]!=0` 时会 new 一组菜单相关对象（0xC / 0x3C / 0x14 B）；但 NDF ctor `0xAA0BF0` 把 +0xC 清零 → NDF 载入的 `#18572` 为 0，此分支不走。 |
| +0x10 | `ZoneManagerDescriptor` | **是**（prop 346） | 值 → `#18574` |
| +0x14 | `GamePhaseType` | **是**（prop 347） | 值 2 |

> 不要因为 EXE 注册了 `MenuDescriptor` 就往 NDF JSON 里加这个属性：NDF 是 strict schema（375 类 / 1,996 属性里没有它）。**也不要**把它当已知可编辑功能。它是什么、旧版本是否用过，见 open questions。

## 3. 分布、引用图与共享

### 3.1 唯一实例

```text
#18572 TWargameGamePhaseDescriptor {top=True, offset=1256440, class_id=63}
  ZoneManagerDescriptor  ObjectReference -> TCommandementZoneManagerDescriptor #18574
  GamePhaseType          Int32           2
```

- class 63 在 126,019 个对象里**只有 1 个**；prop 346、347 全库各只出现 1 次。
- 没有 `ClassNameForDebug`、`_ShortDatabaseName`，没有任何 List / Map。
- **入边**：`TGamePhaseManagerDescriptor #18571.GamePhaseDescriptorList[0] → #18572`（in_degree 1）。反向 BFS 只有 `{#18572, #18571}`。
- **出边**：只有 `ZoneManagerDescriptor → #18574`（out_degree 1）。
- **top 是序列化标记**：`#18572` 的 `top=True`，但它被 `#18571` 引用；不要把 top 当“根/没引用”。

### 3.2 EXPR / TOPO

- 自写 EXPR 树解析（15,872 条导出路径，15,877 个节点）：`#18571` → `$/GFX/Everything/gamePhaseManagerDescriptor`；`#18572`、`#18573`、`#18574`、`#18575` **都没有导出名**；`#18628` → `$/GFX/Everything/campDynGamePhaseManagerDescriptor`；`#18630/#18631` 有 campDyn 名字。
- 所以 `#18572` 只能按 id、按类枚举或从 `#18571` 的 list 进入；`ndf_explore.py object <名字>` 找不到。
- `#18572` 在 TOPO 中（30,258 个 id 里 1 次）。TOPO 与 EXPR 是两套不同的树，无 EXPR 名不影响 top 标记。

### 3.3 前向闭包（50）与共享

`#18572` 前向闭包 50 = 自身 + `#18574`（20 字段）+ 它的 49 对象闭包。类直方图：

```text
TWargameGamePhaseDescriptor 1, TCommandementZoneManagerDescriptor 1,
TAreaEffect 2, TGfxDescriptorRuseChrono 4, TGfxDescriptorPath 5,
TRuseChronoLabelDescriptor 4, TTextStyle 5, TTFSCommand_UISymbol 5,
TUIResourceTexture 5, TViewVariantDescriptor 5, TLabelTransformationComposition 2,
TParagraphStyle 2, TTFSCommand_StyleChange 2, TTextFormatScript 1,
TLabelTransformVerticalQuantizedOrientation 1, TLabelTransformPostTranslateForArea 1,
TGFxInstanceDirectRenderHandler 1, TResourceTexture 1,
TPathAndArrowSizeMultiplierHelper 1, THelperVisibility 1
```

- 与 `TWorldInterface #115030` 的 18,364 对象闭包交 **35** 个（`#18548,#18550,#18551,#18559,#18580,#18583,#18595,#18596,#18601–#18627` 若干）；与部署支 `#18573` 闭包 53 交 **43**；与 Army General 战略支（`#18628/#18629–#18631`）交 **0**；与 T-34 `#19914` 闭包 295 交 **0**。
- 与 `#18574` 自身闭包 49 只差本对象。`#18572` 的 50 对象闭包完全包含在 `#18571` 的 61 对象闭包内（差 11 个）。
- 下游共享（只读清单）：`#18580`（TAreaEffect）被 `#18574/#18575/#115036` 3 个管理器共享；`#18583`（TGfxDescriptorPath）3 入边；`#18584–#18587` 各 2 入边；4 个 label `#18595/#18601–#18603` 各 3 入边；`TTextStyle #18606/#18607/#18611`、`TParagraphStyle #18605/#18610`、`TLabelTransformationComposition #18604/#18609`、`TLabelTransform… #18612/#18613` 等更深层由部署/脚本区共用。详见 `TCommandementZoneManagerDescriptor` 深档。
- `data/editor/project.json`（88,661 B）无 `18572`、无类名；`core/deep_clone.CLONE_CLASSES` 不含；不在 `/unit`。

### 3.4 全库分布（上下文）

| GamePhaseType 值 | 对象 / 类 |
|---:|---|
| 1 | `#18573 TDeploiementGamePhaseDescriptor` |
| **2** | **`#18572 TWargameGamePhaseDescriptor`** |
| 3 | `#18630 TWargameStrategicGamePhaseDescriptor` |
| 4 | `#18631 TWargameStrategicGamePhaseDescriptor` |
| 5 | `#18629 TWargameStrategicGamePhaseDescriptor` |

- 全库 `ZoneManagerDescriptor` 只有 2 条：`#18572→#18574`（class 65）、`#18573→#18575`（class 66）。
- `#18571.InitPhaseType=2` 命中 `#18572`；`#18628.InitPhaseType=5` 命中 `#18629`（另一支）。

## 4. 运行时机制（EXE 只读反汇编）

### 4.1 类本体：RTTI / 大小 / vtable / 构造

| 项 | 值 |
|---|---|
| RTTI 名 | `.?AVTWargameGamePhaseDescriptor@IA@Eugen@@` @ `0x1ED821C`（`re_rtti.txt:8105`） |
| TypeDescriptor / COL | `0x1ED8214` / `0x1BBBCF0` |
| vtable | `0x19BCDA4`，11 槽（槽 10 = `0xC01380`） |
| 对象大小 | **0x18 B**（工厂 `0xC01960` 的 `push 0x18`；ctor 分配 0x18；删除析构释放 0x18） |
| 类注册/工厂 | `0xC01960`：`push 0x18`、name `0x19BCE00`（ASCII `TWargameGamePhaseDescriptor`）、ctor `0xC02B20`、`call 0x54F140`；结果存 `[0x204C694]` |
| ctor | `0xC02B20`：`mov ecx,[0x204C694]; push 0x18; call 0x556F90` → `call 0xAA0BF0`（基类 ctor，vtable `0x19A9084`，清 +0xC/+0x10/+0x14）→ vtable `0x19BCDA4` |
| 析构 | `0xC00560`：写 vtable → `call 0xAA17C0`（基类析构，释放 +0x10/+0xC 的 refptr）→ flag&4 时 `push 0x18; push esi; call 0x4DC620` |
| 继承链（CHD `0x1BB8E0C`，8 项） | TWargameGamePhaseDescriptor → TGamePhaseDescriptor → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor |

vtable 槽 0..10（`0x19BCDA4`）：

```text
C00560 5690B0 C08580 557690 55AB50 55AC80 530B30 55D190 55D5D0 563B90 C01380
 0      1      2      3      4      5      6      7      8      9      10 = CreatePhase
```

### 4.2 被管理器选中：0xAB3FF0 / 0xAA6970 / 0xAA3310

- **`0xAB3FF0` 查表**：`eax=[ecx+0x14]`（begin）、`ecx=[ecx+0x18]`（count），4 B 步进；`edx=[eax]; cmp [edx+0x14],esi` → 命中返回 `edx`，扫完返回 0。first-match；`[desc+0x14]` 就是本类 `GamePhaseType`。`#18571` 的 list = `[#18572, #18573]`，所以 type 2 一定命中 `#18572`。
- **Init `0xAA6970`**：调用参数为 0 时 `esi=[ecx+0x1C]`（`InitPhaseType`），再调 `0xAB3FF0` → 命中后 `call [desc.vtable+0x28]` CreatePhase → 存 `[manager+8]`。`#18571.InitPhaseType=2` → `#18572`。调用点 `0xAB06C0` 还有显式类型分支（`[0x202cfac]` 非 0 时从 `[0x202cfa8]+0x3c` 的 `+0xC` 取 type）。
- **切换 `0xAA3310`**：`eax=[manager+0xC]`（pending type）；若当前 phase 的 `[phase+4]==eax` 则返回；否则 `0xAB3FF0` → CreatePhase → 设置 `[manager+8]`。lookup 返回 0 时 `0xAA3340/0xAA3387` 有 `test ecx,ecx; jne`（不立刻解引用 0；具体后果见 open questions）。
- **`0xAA6970` 的调用点 `0xAB06C0`** 有显式类型入口：`[0x202cfac]!=0` 时取 `[0x202cfa8]+0x3c` 对象的 `+0xC` 作 type；否则 type=0 → `InitPhaseType`。`#18571.InitPhaseType=2` 是“默认起点”，不是强制起点。

### 4.3 CreatePhase `0xC01380` → TCommandGamePhase（本档补上的关键缺口）

`TWargameGamePhaseDescriptor` 的 vtable 槽 10 与 `TDeploiementGamePhaseDescriptor` 的 vtable `0x19BB478` 槽 10 **是同一个函数 `0xC01380`**。它按 `[desc+0x14]` 的数值分派：

```text
0xC01380:
  mov eax,[esi+0x14]        ; GamePhaseType
  sub eax,1
  je  -> new(0xC0) + call 0xBCF710   ; TDeploiementGamePhase (vtable 0x19BB3A0)
  sub eax,1
  jne -> return 0
  -> new(0x18) + call 0xBC18B0       ; TCommandGamePhase (vtable 0x19BAC04)
```

`#18572` 的 `GamePhaseType=2` → **`TCommandGamePhase`**（0x18 B，vtable `0x19BAC04`，33 槽；RTTI 名 VA `0x1ED5C78`，TD `0x1ED5C70`，COL `0x1BB8044`）。  
`0xBC18B0`：`push esi(desc); push 2; call 0xAA0240` → `mov [edi+0x14],esi`；`mov [edi],0x19BAC04`。即 `[phase+4]=2`、`[phase+8]=desc`、`[phase+0x10]=zone manager`、`[phase+0x14]=desc`（第二份）。

> 这回答了 `TGamePhaseManagerDescriptor` 深档的 open question：**`#18572` 的 CreatePhase 不是另一个未知函数；它和部署类共享 `0xC01380`，type 2 建出 `TCommandGamePhase`，与用 `#18573` 走 type 2 分支得到的运行期类相同。**

### 4.4 TCommandGamePhase → 指挥区管理器（`#18574` 的实际消费点）

`0xAA0240`（phase 基类 ctor）实测流程：

1. `[esi+4]=type`（`0xBC18B0` 传 2）、`[esi+8]=desc`；`[esi+0xC]=0`、`[esi+0x10]=0`。
2. `cmp [desc+0xC],0`：非零才走 `0xAA0294` 起的 Menu 构造。NDF 的 `#18572` 该格为 0（无此属性；见 §2.3）。
3. 读 `[desc+0x10]`（`ZoneManagerDescriptor`）：非零则 `mov eax,[ecx]; call [eax+0x28]` → 结果存 `[esi+0x10]`。
4. `#18572` 的 `[desc+0x10]` = `#18574` → `#18574` vtable `0x19BA75C` 槽 10 = **`0xBC5D00`**（`CreateManager`）→ `TCommandementZoneManager`（0x1C B，其 `+0x18` 存 `#18574` 描述符指针）。

`#18574` 的 20 个字段如何被 `TCommandementZone` / `TCommandementZoneManager` 按 command 布局读取（`AreaBlockedZoneEffect` 在 +0x14 等），见 `TCommandementZoneManagerDescriptor` 深档 §4。一句话：**`#18572` 的 `ZoneManagerDescriptor` 就是 command 区叠层、CommandPoint 计时标签、增援/敌方走廊路径和增援文本的接入字段。**

### 4.5 进入时机：部署倒计时结束写 pending 2

`TDeploiementGamePhase` 的计时推进 `0xBD2870`（对 `#18573`）在 `[phase+0x90]==0` 时：

```text
mov ecx,[0x202cfa8]      ; 全局 game/world 对象
push 2
call 0xAB8510            ; 0xAB8510: mov ecx,[ecx+0x38]; jmp 0x6D1DB0
                         ; 0x6D1DB0: [ecx+0xC] = eax   ; TGamePhaseManager pending phase type
```

之后下一次 `0xAA3310` 读到 `[manager+0xC]=2` → `0xAB3FF0` 查 `#18571` 的 list → `#18572` → `0xC01380` → `TCommandGamePhase`。  
`#18571.InitPhaseType=2` 也以它作为默认起点；普通遭遇战为何看起来从部署开始（显式类型分支）见 open questions。

### 4.6 字段注册与 `MenuDescriptor`

`0xAA7EC0`（`TGamePhaseDescriptor` 基类字段注册，唯一 `.text` 引用点 `0xAA79DE` 的 `push 0xAA7EC0`）登记：

- `0x19A9124 "MenuDescriptor"` @ +0xC
- `0x19A9134 "ZoneManagerDescriptor"` @ +0x10
- `0x19A914C "GamePhaseType"` @ +0x14

并用 `0x5658A0` 推入 `[0x2036974]`。但 NDF **没有** `MenuDescriptor` 声明（全库 1,996 个属性名里没有），所以 NDF-load 的 `#18572` 只有后两个字段，`+0xC` 由 ctor `0xAA0BF0` 清零。`0xAA0240` 的 Menu 分支在当前 NDF 数据上恒不走；不排除旧版/手工改 schema 时能用。

## 5. 典型样本（唯一实例完整展开）

```text
#18572 TWargameGamePhaseDescriptor  (class_id 63, offset 1256440, top=True)
  prop_id 346  ZoneManagerDescriptor  ObjectReference  -> #18574  TCommandementZoneManagerDescriptor (class 65)
  prop_id 347  GamePhaseType          Int32            2       = WargameCommandPhase
```

全链（只算 NDF ObjectReference）：

```text
#18571 TGamePhaseManagerDescriptor  top, 0 入边
  └─ GamePhaseDescriptorList[0] → #18572
       └─ ZoneManagerDescriptor → #18574 TCommandementZoneManagerDescriptor
            ├─ AreaDefaultEffect                     → #18580 TAreaEffect (3 入边; 3 个 manager 共用)
            ├─ AreaManagerProxy                      → IMPR[55] $/M3D/Scene/CommandZoneManagerProxy
            ├─ AreaBlockedZoneEffect                 → #18581 TAreaEffect (1 入边, command 私有)
            ├─ CommandPointFeedbackDescriptor        → #18582 TGfxDescriptorRuseChrono → #18595 TRuseChronoLabelDescriptor
            ├─ ReinforcementLocationFeedbackDescriptor → #18583 TGfxDescriptorPath
            ├─ AerialCorridorLocationFeedbackDescriptor → #18584 → ...
            ├─ EnemyAerialCorridorLocationFeedbackDescriptor → #18585 → ...
            ├─ MaritimeCorridorLocationFeedbackDescriptor → #18586 → ...
            ├─ EnemyMaritimeCorridorLocationFeedbackDescriptor → #18587 → ...
            ├─ ReinforcementTextLandFeedbackDescriptor → #18588 → #18601 TRuseChronoLabelDescriptor
            ├─ ReinforcementTextSeaFeedbackDescriptor  → #18589 → #18602
            ├─ ReinforcementTextAirFeedbackDescriptor  → #18590 → #18603
            └─ 5× Float32 *Size + 3× Float32 *Offset
```

`#18574` 的 20 字段与每个下游的共享关系、视觉/文本子树的改法，见 `TCommandementZoneManagerDescriptor.md`（20 字段全表）和 `TDeploiementGamePhaseDescriptor.md`（兄弟对照）。

## 6. 怎么用 / 怎么改

### 6.1 只读查看

```powershell
python core\ndf_explore.py class-objs TWargameGamePhaseDescriptor   # → 1 objects: #18572
python core\ndf_explore.py object 18572 --depth 2                  # → 2 properties + #18574 subtree
```

- 不在 `/unit`；没有模型页/模块槽/ControllerName/短名/EXPR 名。`object <名字>` 找不到，必须用 id 或 `class-objs`。
- `data/editor/project.json` 无 18572、无类名；`core/deep_clone.CLONE_CLASSES` 不含；T-34 闭包 0 命中。

### 6.2 想改什么 → 动哪里

| 目标 | 去处 | 备注 |
|---|---|---|
| 改游戏阶段类型/查表命中 | `#18572.GamePhaseType` | 危险；必须让 `#18571.GamePhaseDescriptorList`、`InitPhaseType`、0xAB3FF0 的 type 自洽。正常别改。 |
| 换指挥阶段的 zone manager | `#18572.ZoneManagerDescriptor` | 8 B OREF；推荐 clone `#18574→g_zm` 后重指，再按需 clone 共享子对象。 |
| 改指挥区叠层/材质 | `#18574.AreaDefaultEffect` / `AreaBlockedZoneEffect` | `#18580` 共享（先 clone）；`#18581` 私有可直接改。 |
| 改 CommandPoint 标签/文本/路径/尺寸 | `#18574` 的对应字段及下游 | 见 `TCommandementZoneManagerDescriptor` 深档；共享对象先 clone。 |
| 改时长/宽限/暂停/NextPhase | **不在本类** | 经典宽限在 `#18573`（GracePeriodForTimer=20、StepList→#18576–#18579）；战略支在 `#18629–#18631`。 |
| 改战斗初始阶段 | `#18571.InitPhaseType`（2）/ 显式调用路径 | 本类只提供 type 2 的目标；是否默认开局从 type 2 起手是 manager 的事。 |
| 加第二套指挥阶段 | clone `#18572`→g_p，替换 `#18571.GamePhaseDescriptorList[0]`（若 type 相同仍 first-match） | 要同时重建 List/TOPO；g_p 无 EXPR 名。 |
| 加菜单 | — | NDF 无 `MenuDescriptor` 属性，不可在对象页编辑；原因/效果未解（见 open questions）。 |

### 6.3 写入示意（只在副本上；未实机验证）

```python
# 伪代码示意：完整读取 raw、回读验证；不要直接对原始 everything.ndfbin 跑
# from core.ndf_edit import NdfEditor
# ed = NdfEditor(raw)
# ed.set_scalar(ed.doc.objects[18572], 'GamePhaseType', 2)   # 唯一合法现状值
# out = ed.to_bytes()
```

改 OREF / List 不能 `set_scalar`：看 `core/ndf_build.py` 的 clone_object / rebuild 或自己写等长 8 B patch；克隆对象后要把新 id 放进 TOPO（无 EXPR 名）；`#18572` 没有 EXPR 名，克隆它不需要给它造 EXPR，但必须改 list 才会被管理器查到。  
**先备份 everything.ndfbin；只做一次变量；回读确认后再交给统一测试通道；不启动游戏。**

## 7. 坑（完整清单）

1. **只有 2 个字段**：没有 `GracePeriodForTimer/StepList`，没有 `GameTimeDurationInFrames/RealTimeDurationInSeconds/NextPhase/IsTimerPaused`。不要从部署/战略类“补字段”；NDF strict schema。
2. **类名不是阶段名**：`TWargameGamePhaseDescriptor` 唯一实例 `GamePhaseType=2` 是 WargameCommandPhase；部署阶段是另一个类 `#18573`、战略阶段是 `#18629–#18631`。
3. **运行期类由字段值决定**：本类与 `TDeploiementGamePhaseDescriptor` 的槽 10 同一个 `0xC01380`；数值 2 → `TCommandGamePhase`，数值 1 → `TDeploiementGamePhase`。
4. **top=True ≠ 根**：`#18572` 被 `#18571.GamePhaseDescriptorList[0]` 引用（in_degree 1）；反向闭包 2。
5. **无 EXPR 名/无调试名**：按名字找不到；用 `class-objs` 或 id 18572。
6. **唯一实例是全局效果**：改 `#18572/#18574` 影响所有经典 Wargame 战斗，不是单个单位/单场部署；不在 `/unit`。
7. **0xAB3FF0 first-match**：列表 `[#18572,#18573]`；复制 type 2 放后面永远轮不到；把 `#18572.GamePhaseType` 改 1 就与 `#18573` 重复并先命中它。
8. **删除/移走 type 2 的后果分路径**：`0xAA3310` 切换路径有 null check（0xAA3340/0xAA3387），可能不切换/清空；`0xAA6970` Init 路径未判空（TGPM 档），可能启动即崩。别用一个调用点断言全局。
9. **`ZoneManagerDescriptor` 是 OREF（8 B，id+class id=65）不是 TRAN**：`set_scalar` 会抛 TypeError；E-001 的 0x09+0xAAAAAAAA 误读不涉及本类（无 import 字段）。
10. **不要指到 `#18575`/`#115036`**：不同描述符类/布局；command 运行期按 `TCommandementZoneManagerDescriptor` 的布局读字段（如 +0x14 `AreaBlockedZoneEffect`），换类会错位（未测）。
11. **共享下游**：`#18580` 3 入边、`#18583` 3 入边、`#18584–#18587` 各 2、labels `#18595/#18601–#18603` 各 3，更深样式/变换也共享；改它们会同时影响部署/脚本区。只改指挥区：先 clone `#18574→g_zm` 重指 `#18572.ZoneManagerDescriptor`，再 clone 要改的共享子对象。
12. **`MenuDescriptor` 是 EXE 幽灵字段**：NDF 全库无此属性，ctor 清零；不要加进 NDF JSON。`0xAA0240` 的 Menu 分支只有非 NDF 设置时才走。
13. **不要把 `GamePhaseType` 与 `TSequenceCondition_Phase.PhaseType`（全库 2）或脚本 `InitialGamePhase` 混**：无证据同一字段/消费者。
14. **EXE 地址是当前 build**：换版本/补丁重新核对；所有运行期结论静态，未启动游戏。
15. **全库引用数细目**：385,812 含 421 条 null OREF `(0xFFFFFFFF,0xFFFFFFFF)`（全在 `ResourceAnimationsList`）；有效边 385,391、有效目标 120,571。闭包/入出度用有效边计算（`#18572` 50、`#18574` 49、`#18571` 61）。前档的 120,572 目标含 null 目标。

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| id | 改动（副本） | 判读 |
|---|---|---|
| `TGWGP-01-baseline-classic` | 不改 NDF；普通遭遇战。部署结束后看是否进入指挥阶段（指挥区叠层、CommandPoint 标签、增援箭头）。能断点则在 `0xAB3FF0` 看 type=2 返回 `#18572`，或 `[manager+8]→[phase+4]==2` / vtable `0x19BAC04`。 | 正常部署→指挥 = 与静态一致；不进入/异常 = 另有约束。 |
| `TGWGP-02-clone-phase-replace-list` | clone `#18572→g_p`（保持 type 2、ZoneManager `#18574`）；把 `#18571.GamePhaseDescriptorList[0]` 换成 g_p（仍 [1]=#18573；8 B 替换，g_p 进 TOPO，无 EXPR）。 | 正常 → 管理器按 list 查找，克隆路线可行；异常/仍用旧对象 → 有硬编码 id 依赖。 |
| `TGWGP-03-zonemanager-clone-blocked-effect` | clone `#18574→g_zm`；`g_zm.AreaBlockedZoneEffect=#18580`（原 `#18581` 留着）；`#18572.ZoneManagerDescriptor→@g_zm`。 | 指挥阶段受阻区变默认区外观、部署/脚本不变 → 确认 `#18572→#18574` 接线和 command 专用字段；无变化 → 该分支未读/重指未生效。 |
| `TGWGP-04-gamphasetype-2-to-9` | 只把 `#18572.GamePhaseType 2→9`。 | 启动即崩 → Init 默认路径 lookup miss；能进部署但计时后卡住/黑屏/异常 → pending 2 切换路径有判空；无影响 → 另有显式类型/非必需。高风险。 |
| `TGWGP-05-field-driven-factory` | clone `#18573→g_d`；`g_d.GamePhaseType=2`、`g_d.ZoneManagerDescriptor=#18574`；用 g_d 替换 `#18571.GamePhaseDescriptorList[0]`。 | 仍正常进入指挥 → 0xAB3FF0/0xC01380 只看字段，不检查描述符动态类；出错 → 有类/布局/其它约束。 |
| `TGWGP-06-null-zone-manager` | `#18572.ZoneManagerDescriptor` 8 B 写成 null OREF `(0xFFFFFFFF,0xFFFFFFFF)`（库中 421 条空占位同表示）。 | 正常加载/指挥但指挥区叠层/反馈/增援箭头消失 → 字段可空（0xAA0240 跳过）；崩溃 → 后续假定非空。 |

## 9. 未知项（完整见 JSON `open_questions`）

- **开局为何是部署（type 1）而不是 `InitPhaseType=2` 的 `#18572`**：`0xAB06C0` 的显式类型分支何时走、谁把 pending 写 1，未追到；需要动态断点/实验。
- **指挥阶段如何结束/转向**：本类无 duration/NextPhase/IsTimerPaused，也没找到由这些字段驱动的计时器。是终局判定还是别处写 pending 1/0，未知。
- **`MenuDescriptor`（+0xC）**：EXE 基类有注册、`0xAA0240` 有非零分支（会 new 0xC/0x3C/0x14 B 菜单相关对象），但 NDF 全库无此属性；当前无法设置。原始设计/旧版本是否用过未知。
- **ZoneManagerDescriptor 为空/换成别的管理器类**：`0xAA0240` 有 null 跳过分支；后续 command 方法是否假定 manager 存在/类型，未测。
- **是否存在对 `TWargameGamePhaseDescriptor` 动态类的检查**：0xC01380 只读数值；没找到 dynamic_cast/RTTI 检查。TGWGP-05 可试。
- **`[phase+0x14]` 的第二份 desc**：`[phase+8]` 已有，为什么再存一份、哪些 vtable 槽读它，未追。
- **TCommandGamePhase 的 33 槽 vtable** 及对 `#18574` 的字段读取只由 `TCommandementZoneManagerDescriptor` 深档部分覆盖；完整指挥阶段玩法（胜负/计时/UI）未在本档展开。
- **`TSequenceCondition_Phase.PhaseType` 全库=2** 是否与 `GamePhaseType` 同一枚举，未证。
- **只扫 `data/ndf/everything.ndfbin`**（`data/ndf` 唯一 ndfbin）；`data/orig` 打包文件未解包重扫；其它版本/DLC 是否另有实例未知。
- **为什么本类只有 2 字段**（部署 4、战略 5）：可能经典的 command phase 无时长/宽限/NextPhase；设计意图未知。
- **0xAA3310 lookup 失败后的最终状态**（`[manager+8]` 置 0 还是保留旧）静态路径未完全展开。

## 10. 证据与来源

### 10.1 数据证据（只读全量）

- `data/ndf/everything.ndfbin`（Build 131544）全量：375 类 / 1,996 属性 / 126,019 对象 / 30,258 TOPO / 15,872 EXPR 导出；ObjectReference 引用 385,812 条（含 421 条 null 占位，有效边 385,391）。
- class 63 `TWargameGamePhaseDescriptor` 只有 `#18572`（offset 1256440，top=True），2 个属性均 1/1；`ZoneManagerDescriptor=(18574, class 65)`、`GamePhaseType=2`。
- prop 346/347 全库只被 `#18572` 使用；无 ClassNameForDebug/_ShortDatabaseName，无 List/Map。
- 入边 1（`#18571.GamePhaseDescriptorList[0]`）、出边 1（`#18574`）、反闭包 2、前闭包 50（24 top）；与 T-34 闭包 295 交 0；与 TWorldInterface 闭包 18,364 交 35；与 #18573 闭包 53 交 43；与战略支交 0。
- EXPR 15,872 条里无 `#18572/#18573/#18574/#18575`；`#18571` 有 `$/GFX/Everything/gamePhaseManagerDescriptor`。
- 全库 `GamePhaseType` 5 个值 1–5；`ZoneManagerDescriptor` 2 个（`#18572→#18574`、`#18573→#18575`）；`#18571.InitPhaseType=2`。
- `schema_reference.json`、`class_schema_all.json`、`ndf_dictionary.json` 与 `UNIT_SCHEMA.md:515` 均为 1 实例 / 2 属性；无 MenuDescriptor 属性。
- 邻居 `#18571..#18579` 连续成块；`data/editor/project.json` 无 18572/类名；`core/deep_clone.CLONE_CLASSES` 不含。

### 10.2 EXE 静态证据（只读；未实测）

- RTTI：`re_rtti.txt:8105` `TWargameGamePhaseDescriptor`；`0x1ED821C` 名串 / TD `0x1ED8214` / COL `0x1BBBCF0` / vtable `0x19BCDA4`（11 槽）。基类 `TGamePhaseDescriptor`（`0x1EB130C`）、部署类（`0x1ED81E4`）、运行期 `TCommandGamePhase`（`0x1ED5C78`）。
- 工厂 `0xC01960`（size 0x18、ctor 0xC02B20、name 0x19BCE00）；ctor `0xC02B20`；删除析构 `0xC00560`；基类 ctor `0xAA0BF0`；基类析构 `0xAA17C0`；字段注册 `0xAA7EC0`（+0xC MenuDescriptor、+0x10 ZoneManagerDescriptor、+0x14 GamePhaseType）。
- 查表 `0xAB3FF0`；Init `0xAA6970` + 调用点 `0xAB06C0`；切换 `0xAA3310`；CreatePhase `0xC01380`；TCommandGamePhase ctor `0xBC18B0`；基类 phase ctor `0xAA0240`；`#18574` CreateManager `0xBC5D00`（vtable `0x19BA75C` 槽 10）。
- 部署计时 `0xBD2870` → `0xAB8510`（`mov ecx,[ecx+0x38]; jmp 0x6D1DB0`）→ `[manager+0xC]=2`。
- 枚举名表 `0x1D95668`：`WargameCommandPhase=2` 等 6 对；`0xBC18B0` 传 `push 2` 给 `0xAA0240`。
- 完整地址序列/指令见 JSON `exe_evidence`（19 条）。

### 10.3 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md §2`；`docs/NDF_DATA_GRAMMAR.md §1.2–1.3`；`docs/UNIT_SCHEMA.md:515`；`docs/modules/DEEP_ERRATA.md E-001`（本类无 import 字段，不适用）。
- `data/reports/schema_reference.json`、`data/schema/unit_schema/class_schema_all.json`、`data/reports/ndf_dictionary.json`。
- 既有深档：`TGamePhaseManagerDescriptor`（batch31：`#18571` list、`InitPhaseType=2`、`0xAB3FF0`/`0xAA6970`/`0xAA3310`、未解 CreatePhase）；`TDeploiementGamePhaseDescriptor`（batch38：`0xC01380`、`0xAA0240`、`#18573` 4 字段）；`TCommandementZoneManagerDescriptor`（batch32：`#18574` 20 字段、vtable、CreateManager）；`TWargameStrategicGamePhaseDescriptor`（batch28）；`TEugBInteger`、`TGracePeriodStepForDeploiementTimer`、`TGfxDescriptorPath`、`TGfxDescriptorRuseChrono`、`TRuseChronoLabelDescriptor` 等。
- `archive/shelved/reverse_engineering/re_rtti.txt:7044,8069,8104–8105`；`archive/shelved/projects/editor/zh_labels.json:1809`（旧译「战争游戏描述符」）；`archive/shelved/bigmek_data/schema/component_audit.json:16323–16360`。
- `archive/research`：WGRD-Mod-Toolkit-src / rd_mod-src / WGRD-Mod-Manager-src / WRG-Patcher-src grep `GamePhase`/`WargameCommandPhase`/`TWargameGamePhaseDescriptor` 无命中；`docs/UNIT_AUTHORING_GUIDE.md`、`docs/modules/00-overview.md`、`docs/modules/05-identity-logic.md` 无本类专节。
- 社区（仅背景，web_search 摘要；web_fetch 两次超时，未取到全文）：[Wargame: Red Dragon — Wikipedia](https://en.wikipedia.org/wiki/Wargame:_Red_Dragon)；[Steam 指南：200-Page Guide to Wargame: Red Dragon](https://steamcommunity.com/sharedfiles/filedetails/?id=247884292)；[WARGAME RED-DRAGON 手册](https://www.scribd.com/document/707171377/WARGAME-RED-DRAGON-manuel-INT-digital)。这些只说明游戏有 deployment / command zones / 指挥区概念，不含 NDF 字段级信息。
- **查过无果**：web_search `TWargameGamePhaseDescriptor` / `WargameCommandPhase` / `Wargame Red Dragon command phase deployment phase` → 无字段级社区资料；源码仓库 grep 无命中。

### 10.4 与已有深档的修正（摘要）

- `TGamePhaseManagerDescriptor` 深档的“`#18572` CreatePhase 未单独反汇编 / 建出的运行期类未确认”已由本档补齐：vtable 槽 10 = `0xC01380`，type 2 → `TCommandGamePhase`（0x18 B，ctor `0xBC18B0`，vtable `0x19BAC04`）。
- “`0xAB3FF0` 返回 0 → `0xAA6996` 空指针”只适用于 Init 路径；切换 `0xAA3310` 有 null check（`0xAA3340/0xAA3387`），不能等同。
- `TDeploiementGamePhaseDescriptor` 的 `0xC01380` type 2 分支不是无主分支：`#18572` 的 vtable 槽 10 就是它。
- `TCommandementZoneManagerDescriptor` 的 `#18572.ZoneManagerDescriptor → #18574` 已复核（唯一入边）。
- 全库 OREF 385,812 含 421 条 null `(0xFFFFFFFF,0xFFFFFFFF)`（`ResourceAnimationsList`）；有效边 385,391、有效目标 120,571。前档“120,572 目标”含 null 目标；闭包按有效边计算（`#18572` 50、`#18574` 49、`#18571` 61）。
