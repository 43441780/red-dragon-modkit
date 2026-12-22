# TWargameEventInfoManagerDescriptor — 战争游戏事件信息管理器描述符（经典队伍 EventInfoManager 模块）

> **口径（2026-12-22）**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 STRG / 30,258 top-level）全量只读复算；`schema_reference.json` / `data/schema/unit_schema/class_schema_all.json`；全 VFS 12,093 个 `.ndfbin` 只读扫描（0 异常）；`world.ndfbin` 从 VFS 内存只读解析；`data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `FE70E785…B50482ECDE`）只读字符串 / RTTI / xref / capstone 检查。**本轮未启动游戏、未写 NDF/EXE；`tests` 全部 `not_run`。**
>
> 作者：`deep-eventinfomanager`；tree=`tree-e9f89db125b1e7f9` / tasks=`deep-375`。对应 JSON：[TWargameEventInfoManagerDescriptor.json](../../../data/modules/deep/TWargameEventInfoManagerDescriptor.json)。

## 0. 一句话

**经典 Wargame 队伍模板上的 `EventInfoManager` 模块只有 4 个字段：控制器名、一份与 `TWorldInterface` 共享的 HUD 警报音表指针（#18436）、以及单位应答闸门的 Priority=1 / Duration=5。全库唯一实例 `#114252`，直挂在 `TModularUnitDescriptor #114244.Modules[5]`。**

它本身不是逻辑，也没有 9 条 HUD 警报的 key 或行数据；那些在 `TSoundManager #18436 → THudSoundDescriptor #18437–#18445` 下面。EXE 静态链显示：运行时 `TEventInfoManagerModule / TWargameEventInfoManager` 在 `[this+0x20]` 保存本描述符，`0xA99180` 用 `+0x18 HudSoundManager` 查 HUD 警报，`0xA99240 / 0xA99370` 读 `+0x1C / +0x20` 两个标量写入同一个优先级/截止时钟闸门。

## 1. 定位与分布

| 项 | 结果 |
|---|---|
| 类 | `TWargameEventInfoManagerDescriptor`，class_index **284**（0 基），NDF 375 类之一 |
| 实例 | **1 个：#114252**（全 VFS 也只有这一份类/实例） |
| top-level | `false`（不在 30,258 个 top 对象中）；无 `ClassNameForDebug` / `_ShortDatabaseName` |
| 声明属性 | 4 个：ControllerName(1602)、HudSoundManager(1603)、SoundAcknowUnitPriority(1604)、SoundAcknowUnitDuration(1605)；4/4 使用，1/1 填充 |
| 入边 | **1 条**：`TModularUnitDescriptor #114244.Modules[5]` 的 `{EventInfoManager → (114252,284)}` |
| 出边 | **1 条**：`HudSoundManager → (18436,36) TSoundManager #18436` |
| 本类闭包 | 21 对象 / 5 类；深度 0..4 = 1 / 1 / 9 / 5 / 5 |
| T-34 可达性 | 不可达：T-34-85M #19914 的闭包 295 对象 / 107 类，不含本对象或 #18436 |
| 槽键 / 控制器 | 槽键 `'EventInfoManager'`（STRG 29579）；`ControllerName='EventInfoManagerController'`（STRG 29594） |

全库扫描：126,019 对象 / 375 类 / 1,996 属性；逐值递归（List / Map / MapList 的键和值）共 **385,812** 条 ObjectReference 边。指向 `#114252` 的只有 1 条；class_id 为 284 的 OREF 也只有这一条。

### 1.1 引用树

```text
TUniteDescriptorConstantes #114243 (top=true, 0 入边)
  └─ TeamUnitDescriptor ─→ TModularUnitDescriptor #114244  (_ShortDatabaseName="WargameTeamUnitDescriptor", WorldIndex=2)
       └─ Modules[5] {"EventInfoManager"} ─→ TWargameEventInfoManagerDescriptor #114252 (top=false)
            ├─ ControllerName = "EventInfoManagerController"
            ├─ HudSoundManager ─→ TSoundManager #18436 ◀── TWorldInterface #115030.HudSoundManager（第 2 个 owner，同一对象）
            │     └─ SoundDescriptors MapList[9] → THudSoundDescriptor #18437–#18445
            │            → TSoundDescriptor #18446–#18450 → TSoundStream #18451–#18455
            ├─ SoundAcknowUnitPriority = 1
            └─ SoundAcknowUnitDuration = 5
```

- 上游链只有 3 个节点：`#114243 → #114244 → #114252`。`#114244` 的唯一入边是 `#114243.TeamUnitDescriptor`（prop 1588）；`#114243` 是 top=true、0 入边、3 字段。
- `#114244` 的 8 个槽（0 基）：`[0]TeamAirportModule→#114247`、`[1]TeamCurrencyManagerModule→#114248`、`[2]TeamDeckModule→#114249`、`[3]TeamProductionModule→#114250`、`[4]ModernWarfareTechnologieManager→#114251`、**`[5]EventInfoManager→#114252`**、`[6]TeamDescription→#114253`、`[7]LinkAlliance→#114254`。
- 另外 3 个 `TModularUnitDescriptor` **没有** EventInfoManager 槽：`#114245`（WargameAllianceUnitDescriptor，1 槽）、`#114262`（WargameStrategicTeamUnitDescriptor，5 槽）、`#114263`（WargameStrategicAllianceUnitDescriptor，1 槽）。
- 没有 `TModuleSelector` 指向本类（全库 10,918 个 selector，递归扫描命中 0）。本类也不是单位模块：T-34-85M 不可达。
- 同名/近名对象（`TAcknowManagerDescriptor #926`、`TAcknowUnitContainerDescriptor #927`、`TAcknowUnitDescriptor #928–#7507`、`TAcknowHQIntelDescriptor` 等）与本类 **0 引用边**。

### 1.2 共享

- **`#114252` 本身不共享**：只有 1 条入边。
- **`#18436` 被两处共享**：`TWorldInterface #115030.HudSoundManager`（prop 1653）和本类 `#114252.HudSoundManager`（prop 1603）都指它（payload 均为 `(18436,36)`）。它的闭包 20 对象 / 4 类。
- `#18436` 下游还有 key 间共享：`TSoundDescriptor #18446` 被 3 条 key 用（#18437/#18438/#18442），`#18448` 被 2 条（#18440/#18441），`#18450` 被 2 条（#18444/#18445）。
- 改 `#18436` / 其子对象会同时改两个 owner 与多个 key。要只影响本模块，先克隆（连下游）再改本字段（见 §5 / 坑）。

## 2. 声明属性（全部 4 个）

| # | 属性（prop id） | 类型 | #114252 的原值 | 含义 | 改法 / 坑 |
|---:|---|---|---|---|---|
| 1 | `ControllerName` (1602) | TableString | STRG[29594] = `"EventInfoManagerController"` | controller 分派名；world.ndfbin 中 WorldIndex=2 的第 8 个（index 7）世界控制器 #71 同名 | 一般不改。写完整字符串，不是 29594，不是 `EventInfoManagerControllerName`。未注册名未测 |
| 2 | `HudSoundManager` (1603) | ObjectReference | `(18436, 36)` → `TSoundManager #18436` | 队伍事件管理器的 HUD 警报音表入口；运行时基类偏移 +0x18 | 要改具体警报音通常改 THudSoundDescriptor；要隔离先克隆 #18436 及下游，再只改本字段 |
| 3 | `SoundAcknowUnitPriority` (1604) | UInt32 | `1` | 应答闸门优先级；运行时基类偏移 +0x1C；0xA99240 写入 `[this+0x38]`，0xA99370 拿来比较 | UInt32；直接改会影响经典队伍相关事件（若运行时读）；1→4 可做抢占实验；不是 THudSoundDescriptor.Priority |
| 4 | `SoundAcknowUnitDuration` (1605) | UInt32 | `5` | 应答闸门占用时长；运行时基类偏移 +0x20；×5.0、floor 后加到当前时钟写入 `[this+0x3C]` | UInt32；5→20 可试；5 不是已证的“5 秒”；不是 ack 音频长度 |

### 2.1 `HudSoundManager` 深读

- 目标 `#18436` 全库唯一 `TSoundManager`（top=true、只声明 1 属性 `SoundDescriptors`，MapList[9]）；9 条 key → THudSoundDescriptor：

| key | → THudSoundDescriptor | 之后 SoundDescriptor |
|---|---|---:|
| akcnow_destroyed_unit | #18437 | #18446 |
| akcnow_damaged_unit | #18438 | #18446 |
| akcnow_zone_secured_by_player | #18439 | #18447 |
| akcnow_zone_lost | #18440 | #18448 |
| akcnow_zone_secured_by_enemy | #18441 | #18448 |
| `acknow_supply_captured_by_enemy` | #18442 | #18446 |
| fumigene | #18443 | #18449 |
| `acknow_aerialcorridor_lost` | #18444 | #18450 |
| `acknow_maritimecorridor_lost` | #18445 | #18450 |

（key 是原样拼写：`acknow_supply_captured_by_enemy` / `acknow_aerialcorridor_lost` / `acknow_maritimecorridor_lost`；5 个是 `akcnow_*` 的旧错拼。不要“纠正”。）

- 9 条 `THudSoundDescriptor` 的 `SoundDescriptor` → 上述 5 个 `TSoundDescriptor` → 5 个 `TSoundStream`（`Alerte.wav` / `Objectif_Securise.wav` / `Objectif_NonSecurise.wav` / `Fumigene.wav` / `placeholder_perte_aeroport.wav`，在 `GameData:/Assets/Sons/Acknows/Alarms/`）。
- 单条 HUD 警报的 `Priority` / `Duration` / `Latency` 都在 `THudSoundDescriptor` 上（与 `#114252` 的两个 `SoundAcknowUnit*` 标量**不是同一字段**，来源不同、无引用边）。

### 2.2 两个标量深读（EXE 静态，未实测）

- `SoundAcknowUnitPriority=1`：`0xA99240` 在 `0xA9931A` 附近 `mov ecx,[esi+0x20]; mov eax,[ecx+0x1C]; mov [esi+0x38],eax`；`0xA99370` 在 `0xA993A8` 比较 `[this+0x38]` 与 `[desc+0x1C]`。
- `SoundAcknowUnitDuration=5`：`0xA99240` 读 `[desc+0x20]` → `movd xmm0,eax; cvtdq2pd; cvtpd2ps`（有符号）→ `0xA97E40`：`mulss ×5.0`（常量 `0x194BEA0`）→ `floor`（IAT `0x19219D8` = `api-ms-win-crt-math-l1-1-0!floor`）→ `0x1813DC0` 转 int → 加当前时钟 → `[this+0x3C]`；`0xA99370` 在 `0xA9966E–0xA996C4` 有同构代码。
- 数值上：`TAcknowUnitDescriptor` 全 6,580 行 `Priority=1`、`TimeBeforeLooping=5.0`（本档复核 6,580/6,580），与本对象 1/5 同值；**但两边无 NDF 引用边**。本档的读点只说明这两个标量被用于 `0xA99240/0xA99370` 的闸门，不足以证明它们是那 6,580 行的默认值来源。

## 3. EXE 静态证据（语义链）

### 3.1 类注册 / 工厂 / vtable

- **基类** `TEventInfoManagerModuleDescriptor`（NDF 375 类外）：注册函数 `0xA97B30`；`call 0x54F140(parent=[0x20494C4], factory=0x4DE3B0, name=VA 0x19A80D0, size=0x24)`，类元 `[0x20366E8]`；工厂 `0x4DE3B0` 只是 `xor eax,eax; ret`。
- **本类** `TWargameEventInfoManagerDescriptor`：注册函数 `0xC018B0`（先确保基类注册）；`call 0x54F140(parent=[0x20366E8], factory=0xC02AA0, name=VA 0x19BCBEC, size=0x24, flags=0)`；类元 `[0x204C69C]`。name 的 push xref = `0xC01913`。
- **工厂 `0xC02AA0`**：alloc 0x24 → `call 0xA961F0`（基类描述符 ctor：写 vtable `0x19A8020`、清零 `+0x18/+0x1C/+0x20`）→ 写 `[esi]=0x19BCB3C`（派生 vtable）→ 返回。
- **RTTI**：`TEventInfoManagerModuleDescriptor` type descriptor `0x1EAE744` / COL `0x1B9F34C` / vtable `0x19A8020`；`TEventInfoManagerModule` `0x1EAE780` / COL `0x1B9F3B0` / vtable `0x19A8070`；`TWargameEventInfoManagerDescriptor` `0x1EDEEDC` / COL `0x1BBBB9C` / vtable `0x19BCB3C`；`TWargameEventInfoManager` `0x1EDEF18` / COL `0x1BBBC04` / vtable `0x19BCB8C`。`re_rtti.txt` L6961–6962、L8237–8238。

### 3.2 属性偏移（`0xA99C60`）

| 属性 | 偏移 | 注册 helper |
|---|---:|---|
| HudSoundManager | +0x18 | 0xA95020 |
| SoundAcknowUnitPriority | +0x1C | 0x5447E0 |
| SoundAcknowUnitDuration | +0x20 | 0x5447E0 |

基类对象大小 0x24；`0xA961F0` 把三个字段清零。这正是 `0xA99180` 用 `[this+0x20]+0x18` 的原因。

### 3.3 运行时对象 +0x20 是描述符

- `TEventInfoManagerModule` 的创建/初始化函数 `0xA978F0`（ecx=描述符参数）：alloc 0x40 → `0xB05F60` → vtable `0x19A8070` → 清 +0x10/+0x18/+0x1C → **`[esi+0x20]=edi`（描述符参数）** → `lea ecx,[esi+0x24]; call 0xAEF620` → **`[esi+0x38]=0; [esi+0x3C]=0`**。
- `TWargameEventInfoManager` 的创建路径（`0xC012A2` 起）：alloc 0x40 → `call 0xA96160`（同构：vtable 0x19A8070、+0x20=描述符参数、+0x38/+0x3C=0）→ 随后 vtable `0x19BCB8C`。
- 这两段构造/初始化代码的证据把旧档“`0xA99180` 的 `[this+0x20]` 可能属于该家族”的猜测升级为“`[this+0x20]` 明确指向描述符”。

### 3.4 `0xA99180`：HUD 警报闸门

```text
ecx = this
desc = this[0x20]
mgr  = desc[0x18]                 ; TSoundManager* (HudSoundManager)
snd  = lookup(mgr, key)           ; call 0xAD8610（全库唯一调用者）
p    = snd[0x18]                  ; THudSoundDescriptor.Priority
if this[0x38] < p or now >= this[0x3C]:
    ... play HUD alarm ...
    this[0x3C] = now + floor(snd[0x1C] * 5.0)   ; Duration
    this[0x38] = p
```

- 8 个调用点与显式 key：`0xA98F0D='akcnow_damaged_unit'`、`0xA990B9='akcnow_destroyed_unit'`、`0xC02E43='akcnow_zone_secured_by_player'`、`0xC03057='acknow_aerialcorridor_lost'`、`0xC030BE='acknow_maritimecorridor_lost'`、`0xC030DF='akcnow_zone_lost'`、`0xC03115='akcnow_zone_secured_by_enemy'`；第 8 个 `0xC008D4` 传动态构造的 key（候选 `acknow_supply_captured_by_enemy`，其字面量 EXE 0 命中，未证）。`fumigene` 另有 xref，不走这 8 个明文。
- `0xAD8610`：全库只有 `0xA99198` 一个调用者（`0xA99180` 内）。返回 null 时 `0xA991A7` 直接读 `[eax+0x18]`，**无 null 检查**（TSoundManager 深档已指出；本档复核）。
- 旧 TSoundManager 档对 `this` 的猜测：本档补证 `+0x20` 是描述符、`+0x18` 是 `HudSoundManager`。

### 3.5 `0xA99240` / `0xA99370`：应答闸门

- `0xA99240` 18 个直接调用点（如 `0xA98894`、`0xA9909D`、`0xC03920`）；`0xA99370` 13 个（如 `0xA98941`、`0xC03940`）。
- `0xA99240` 在 `0xA9931A` 附近：`ecx=[esi+0x20]` → `[ecx+0x1C]` → `[esi+0x38]`；`[ecx+0x20]` → ×5.0 → floor → +now → `[esi+0x3C]`（`0xA97E40` 是 ×5.0/floor helper）。
- `0xA99370` 在 `0xA993A8` 比较 `[this+0x38]` 与 `[desc+0x1C]`；`0xA9966E–0xA996C4` 更新 `[this+0x38]` / `[this+0x3C]`。
- **共享闸门状态**：`0xA99180` 用 `[edi+0x38]/[edi+0x3C]`，`0xA99240` 用 `[esi+0x38]/[esi+0x3C]`；同一 handler（如 `0xA990B0` 一带）先后 `call 0xA99240` 与 `call 0xA99180` 时 `ecx` 都是同一个 `ebx`。所以两套字段不仅同名，而且很可能共享同一个“上次优先级 / 截止时钟”状态；实际交互未测。

### 3.6 未找到

- 没有找到读 `TWorldInterface #115030.HudSoundManager(+0x70)` 的消费点；没有找到把 `SoundAcknowUnitPriority/Duration` 写回 `TAcknowUnitDescriptor` 行或 `THudSoundDescriptor` 的代码。未运行游戏。

## 4. world.ndfbin 名字级注册

`pc/ndf/patchable/gameplay/world.ndfbin`（VFS `131544\NDF_Win.dat`；4,728 B；SHA-256 `22ff6498787c15616b2d59c097bcface7515133de64f8e81921e05cf92ebec7e`；5 类 / 137 对象 / 234 STRG / 13 top）——本轮从 VFS 内存只读解析：

| 对象 | 字段 / 值 |
|---|---|
| `TControllerNamesManager #0` | `EventInfoManagerControllerName = 'EventInfoManagerController'` |
| `TModuleNamesManager #2` | `EventInfoManagerModuleName = 'EventInfoManager'` |
| `TEugGameModuleInstanceWorldControllerDescriptor #71` | `Name='EventInfoManagerController'`、`NeedIndexedModules=True`（未写 NeedUnitIds） |
| `TGameWorldDescriptor #63`（WorldIndex=2） | `Controllers` 12 个（#64–#75）；`#71` 在 0 基 **index 7** |

- 9 个 `TGameWorldDescriptor`（`#3/#60/#63/#76/#79/#86/#93/#97/#131`）中只有 `#63` 含 `#71`。
- world 与 everything **没有 ObjectReference 边**，是纯名字级注册（`ControllerName` 对 controller 名表、槽键对 ModuleName，推测被加载/分派使用）。不要以为改 everything 能改 world 注册表。
- 全 VFS：12,093 个 `.ndfbin` 全部解析（0 异常）；含本类/实例的只有 `pc/ndf/patchable/gfx/everything.ndfbin`；含 `EventInfoManager` 字样的只有它和 world.ndfbin（world 只有 2 个名字串，没有本类实例）。

## 5. 怎么用 / 怎么改

1. **定位**：本类只有 `#114252`，top=false、无调试名，不能按 debug name 搜。路径：`TUniteDescriptorConstantes #114243.TeamUnitDescriptor → TModularUnitDescriptor #114244 → Modules[5]{EventInfoManager} → #114252`。T-34-85M 的闭包不含它。
2. **只调某条 HUD 警报**：不要改 `#114252.HudSoundManager` 的指向，进 `TSoundManager #18436.SoundDescriptors`，按 key 找 `THudSoundDescriptor #18437–#18445`，改它的 `Priority` / `Duration` / `Latency` 或其下游 `TSoundDescriptor / TSoundStream`。注意 `#18436` 同时被 `TWorldInterface #115030` 使用（全局效果）。
3. **只改经典 Wargame 队伍的这个模块**：克隆 `#18436`（连要改的 THudSoundDescriptor 及下游）→ 只把 `#114252.HudSoundManager` 改指克隆。`#18436` 是原版唯一且 top=true 的 TSoundManager；克隆是否被加载未知。克隆时保证 9 个 key 与目标 class 37 正确。
4. **调应答优先级/时长**：直接改 `#114252.SoundAcknowUnitPriority`(1) / `SoundAcknowUnitDuration`(5)。UInt32，写整数（不要 float 5.0）。静态上只在 `0xA99240/0xA99370` 的闸门更新处被读取；不要预期它会改 6,580 行 `TAcknowUnitDescriptor`。
5. **换 ControllerName（实验）**：写完整字符串；原版值 `EventInfoManagerController` 对应 world #63 的 #71。未注册名 / 其它 world 的 controller 未测。不要写 STRG 下标 29594，也不是 `EventInfoManagerControllerName`。
6. **换整个模块 / 加第二份**：克隆 `#114252` 4 字段 → 改新对象 → 把 `#114244.Modules[5]` 的单键 map 的值 OREF 改成 `(新 id, class 284)`；键仍为 `EventInfoManager`（STRG 29579）。只克隆对象不改 Modules 不生效；列表仍是 8 项单键 map。
7. **跨模式**：只有经典 WargameTeam #114244 有该槽；联盟 #114245、战略队 #114262、战略联盟 #114263 都没有；world 中只有 WorldIndex=2 的 #63 注册了该 controller。别的世界加槽未测，预期不生效。
8. **改后校验**：4 个字段仍齐全；`HudSoundManager` 是 class 36 的 OREF（原版 `(18436,36)`）；两个 UInt32 合理；再跑对应 WEIM 实验。

## 6. 坑

- **不是全局设置、不是单位模块**：只挂在经典 WargameTeam #114244，T-34 不可达。不要往单位 `Modules` 里加；不要指望它影响所有 ack 语音。
- **#18436 共享**：`TWorldInterface #115030.HudSoundManager` 与 `#114252.HudSoundManager` 同指 `#18436`。直接改 #18436 或下游是两条 HUD 路径的全局效果；要局部改先克隆（连下游），并注意 clone 的 top 状态未测。
- **两套 Priority/Duration 不同**：HUD 条目的是 `THudSoundDescriptor` 的 +0x18/+0x1C；本类的是 `SoundAcknowUnitPriority/Duration`。虽然无引用边，但静态上二者写入同一 `[this+0x38]/[this+0x3C]`，改动可能互相影响（未测）。
- **别与 TAcknowUnitDescriptor 的 6,580 行混同**：全表 `Priority=1`、`TimeBeforeLooping=5.0` 与 #114252 的 1/5 只是同值；没有引用边。别把 #114252 当那 6,580 行的“默认来源”。
- **别与 TAcknowManagerDescriptor #926 或其容器 #206/#927 混同**：名称都含 Acknow，0 引用边、0 对象重合；HQ/Intel 播报没有本类字段。
- **不是 TRAN/IMPR**：4 个字段为 TableString / ObjectReference / UInt32 / UInt32，没有 `0x09+0xAAAAAAAA`；E-001 的 TRAN 误读不适用。`ControllerName` 是 STRG 索引。
- **top=false 不等于没用**：唯一入边从 #114243→#114244 可达；但克隆对象本身不改宿主 `Modules` 不会生效。
- **world 名字硬绑定**：world #63 才有 EventInfoManagerController #71；其他世界没有。换未注册名、跨 WorldIndex 加槽未测。
- **不要“纠正”key 拼写**：`akcnow_*`、`acknow_*` 是 `TSoundManager #18436.SoundDescriptors` 的查表字面量。删/改 key 后，`0xAD8610` 返回 null，`0xA991A7` 无 null 检查直接 `[eax+0x18]` → 静态上有崩溃面。
- **没有调试名**：不能按 `ClassNameForDebug` / `_ShortDatabaseName` 找；按 class_index 284 或 id #114252。
- **不要以为 `EventInfoManagerControllerName`/`EventInfoManagerModuleName` 是 NDF 字段**：那是 world 注册表的字段名；everything 的字符串只有 `EventInfoManagerController` 与 `EventInfoManager`（各出现 1 次）。

## 7. 与旧档的更正 / 补充

1. `TAcknowUnitDescriptor` / `TAcknowHQIntelDescriptor` 旧档的“`#114252` 在 NDF 中无可见入边”**不对**（已由 `TAcknowUnitContainerDescriptor` 深档先行更正）：唯一入边是 `TModularUnitDescriptor #114244.Modules[5]{EventInfoManager}→#114252`；`top=false` 仍正确。
2. `TSoundManager` / `THudSoundDescriptor` 深档对 `0xA99180` 的 `this` 只做了“+0x18 偏移吻合”的猜测：本档补证 `TEventInfoManagerModule/TWargameEventInfoManager` 的构造/初始化代码在 `[this+0x20]` 存描述符，`0xA99180` 正读 `[this+0x20]+0x18`。
3. 旧档“`#114252.SoundAcknowUnitPriority/Duration` 与 HUD 的 Priority/Duration 无关”在“字段来源不同、无引用边”的意义上对；但静态反汇编显示 `0xA99240/0xA99370` 更新 `[this+0x38]/[this+0x3C]`，而 `0xA99180` 也读写同一对象的同一对字段（同一 handler 中 `ecx` 相同）→ 不能理解成运行期完全无关。未实测。
4. 旧档把 1/5 与 `TAcknowUnitDescriptor.Priority=1 / TimeBeforeLooping=5.0` 并列：同值属实，但无 NDF 边；本档的 EXE 读点只把它们用于 `0xA99240/0xA99370` 闸门，**不足以**证明它们是那 6,580 行的默认来源。

## 8. 实验（全部 not_run；只在一次性副本、保留原版对照）

| id | 实验 | 预期判读 |
|---|---|---|
| WEIM-T1 | 克隆 #18436 + 下游，只改 #114252.HudSoundManager 指克隆；克隆内把 akcnow_damaged_unit 改指另一音；损伤单位 | 只在本模块听新音 → [this+0x20]+0x18 路径读本字段；仍原音 → 可能走 TWorldInterface owner |
| WEIM-T2 | 只把 TWorldInterface #115030.HudSoundManager 指克隆（改 destroyed 音），#114252 留原 #18436；摧毁单位 | 听到原音 → #114252 路径驱动；听到克隆 → 全局 owner；都变/都不变 → 另有路径/缓存 |
| WEIM-T3 | 只改 SoundAcknowUnitPriority 1→4；触发 Move/Attack ack 与 HUD 警报 | 闸门抢占行为变化 → 字段被读；无变化 → this/路径与静态推断不符 |
| WEIM-T4 | 只改 SoundAcknowUnitDuration 5→20；0.5/2/5/10 s 后重触发同闸门事件 | 窗口变长 → 字段被读；可用实测阻滞时长反推 ×5.0 的时钟单位 |
| WEIM-T5 | 两个标量都设 0；再试 Priority=1 仅 Duration=0 | 立即过期 / 总被抢占；记录崩溃/无声/卡死 |
| WEIM-T6 | 只删 #114244.Modules[5]（克隆宿主，7 槽保留）；经典 Wargame 触发事件 | HUD 警报/ack 消失或报错 → 模块必需；无变化 → 另有兜底/旧路径 |
| WEIM-T7 | ControllerName 改为未注册串，及改为已注册异功能 `TeamDeckController` | 未注册失败 → 按名分派；TeamDeck 成 deck → ControllerName 决定实现；否则看类/槽 |
| WEIM-T8 | 克隆 #18436' 并删 akcnow_damaged_unit key，仅 #114252 指它；损伤单位 | 崩溃 → 同时证明本模块字段被该事件使用 + 缺 key 不安全；无声/回退 → 有额外保护 |
| WEIM-T9 | 只把 SoundAcknowUnitDuration 5→30；先 ack 再 destroyed_unit，反向再试 | 跨类别被挡 → 共享 [this+0x38]/[this+0x3C] 闸门；无交互 → 不同实例/状态或提前返回 |
| WEIM-T10 | 改 #114252 两个标量，录 ack 的响度/循环间隔，检查与 6,580 行字段的关系 | 只有抢占/窗口变、行数据行为不变 → 支持本档；整表随动 → 重新审查 |
| WEIM-T11 | 把 #114252 克隆挂到 #114262（WorldIndex=4）或 #114245（WorldIndex=3），world.ndfbin 不动 | 无效果/报错 → world controller/WorldIndex 绑定是硬条件；生效 → 可按槽名跨世界复用 |

## 9. 开放问题

- 运行时实际创建的到底是 `TEventInfoManagerModule` 还是 `TWargameEventInfoManager`，哪个副本读这些字段；本档只证两者同构、`[this+0x20]` 是描述符。
- 闸门精确语义：优先级是否“严格更高才抢占”、相等/更低是否等待 `[this+0x3C]`；时钟单位。
- `SoundAcknowUnitDuration=5` 经 ×5.0 得到的时间单位（毫秒 / tick / 帧）；是否就是“秒×5”的编码。
- 两个 handler 共用 `[this+0x38]/[this+0x3C]` 的实际交互：事件类型检查可能提前返回。
- `TWorldInterface #115030.HudSoundManager(+0x70)` 的消费点；为何同一 `#18436` 有两个 owner；`PlayEventMessageSounds=True` 是哪个路径的总开关。
- 为什么只有 WorldIndex=2 有 EventInfoManagerController；战略队/联盟是否完全不播这 9 条 HUD 警报，还是全走 TWorldInterface。
- 1/5 与 `TAcknowUnitDescriptor` 的 `Priority=1 / TimeBeforeLooping=5.0` 是巧合、旧默认值，还是同名不同层。
- `0xA99240` 的 18 个 / `0xA99370` 的 13 个调用点分别对应哪些事件类型；`SoundAcknowUnit*` 是否真只用于单位 ack。
- ControllerName 的 world 注册是硬白名单还是仅数据注册；未注册名 / 异 controller 的后果。
- `0xA991A7` 对 `0xAD8610` 返回 null 无保护：缺 key 实际会不会崩溃。
- 非 top-level 的克隆 `#18436` / `#114252` 能否被加载生效；top 表是否必须。

## 10. 来源 / 证据

- 数据：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65…9dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,362 STRG / 30,258 top）；统计脚本只读，含 List/Map/MapList 递归的 385,812 条 OREF。
- Schema：`data/reports/schema_reference.json` → `TWargameEventInfoManagerDescriptor`（objects=1；4 props；used/total 1/1；fill 1.0）；`data/schema/unit_schema/class_schema_all.json`；`docs/UNIT_SCHEMA.md` L577。
- 读法：`docs/NDF_DATA_GRAMMAR.md`、`docs/UNIT_AUTHORING_GUIDE.md`、`docs/modules/DEEP_PLAN.md` §2、`docs/modules/DEEP_ERRATA.md` E-001/E-004（本类无 import/TRAN 字段）。
- 旧深档（对照 / 更正）：`TSoundManager`、`THudSoundDescriptor`、`TAcknowManagerDescriptor`、`TModularUnitDescriptor`、`TTeamDeckModuleDescriptor`、`TUniteDescriptorConstantes`、`TAcknowUnitDescriptor`、`TAcknowUnitContainerDescriptor`、`TAcknowHQIntelDescriptor`、`TModernWarfareTechnologieManagerDescriptor`、`TModernWarfareTeamAirportModuleDescriptor` 的 JSON / MD。
- world：`pc/ndf/patchable/gameplay/world.ndfbin`（4,728 B；SHA-256 `22ff6498…ebec7e`；5 类 / 137 对象 / 234 STRG）由 `data/orig/_ndfL_131544.orig` 的 VFS 层（`core/game_data.py`）内存只读解析；`TControllerNamesManager #0` / `TModuleNamesManager #2` / `TEugGameModuleInstanceWorldControllerDescriptor #71` / `TGameWorldDescriptor #63`（WorldIndex=2）。
- EXE：`archive/shelved/reverse_engineering/re_rtti.txt` L6961–6962、L8237–8238；`data/orig/WarGame3.exe.orig` 的类注册、属性注册、构造/初始化、vtable、`0xA99180` / `0xA99240` / `0xA99370`、`0xAD8610`、`0xA97E40`、IAT `floor`。
- 社区：`archive/research`（WGRD-Mod-Toolkit-src、rd_mod-src、WRG-Patcher-src、WGRD-Mod-Manager-src）grep `EventInfoManager` / `SoundAcknowUnit` / `TWargameEventInfoManager` / `TEventInfoManagerModuleDescriptor` → 只有 `re_rtti.txt` 的 RTTI 行；WGRD toolkit 参数文档 / 教程无本类说明。`web_search` 多组查询（类名 / 字段名 / HudSoundManager + Wargame Red Dragon）→ 无 WGRD 权威命中。旧 `docs/modules/05-identity-logic.md` 0 提及。
