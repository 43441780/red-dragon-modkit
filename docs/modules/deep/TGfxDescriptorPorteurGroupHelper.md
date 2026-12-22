# TGfxDescriptorPorteurGroupHelper · 图形描述符载体组辅助

> **数据口径**：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN / 30,258 top）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（30,103,040 B；SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`；imagebase `0x400000`；只读静态分析）+ `archive/shelved/reverse_engineering/re_rtti.txt` / `re_xrefs.pkl`。**未启动游戏、未改 NDF；`tests` 全部 `not_run`。**

| 项 | 值 |
|---|---|
| NDF 类索引 / class_id | 44 |
| 实例数 | **1**：#18538（`top=True`，无 `ClassNameForDebug`） |
| 声明属性 / 已填 | **1 / 1**（`_ShortDatabaseName`，TableString） |
| 对象短名 | `GfxPorteurGroupHelperInfanterie`（STRG[5897]） |
| NDF 出边 | **0**（无 ObjectReference / List / Map） |
| NDF 入边 | **1**：`TBaseUniteConstantes #18529.GfxPorteur_GroupHelperInfanterie`（pid 238，EXE 偏移 `0x3c`） |
| 正向 / 反向闭包 | 1 对象（自己）/ 2 对象（自己 + #18529） |
| T-34 #19914 闭包 | 295 对象 / 420 边 / 深度 11，**不含它** |
| C++ 基类 | `TGfxDescriptor`（**不是** `TGfxDescriptorPorteur`） |
| 状态 | `needs_test` · 置信 `确定`（结构/引用/静态消费者确定；游戏内表现未测） |

---

## 0. 先纠三个最容易踩的错

1. **实例是 #18538，不是 #18547。** 本轮从 `everything.ndfbin`、`schema_reference` 和 id 邻接逐条核实：`#18547` 是 `TGfxDescriptorPorteur`（`GfxPorteur_DistrictPointDeTir`）；`#18538` 夹在 `#18537 GfxPorteur_UniteVolante` 与 `#18539 GfxCercleZoneVision` 之间，才是 `TGfxDescriptorPorteurGroupHelper`。
2. **`schema_reference` 里的 samples `"5897"` 是 TableString 的原始字符串表索引，不是名字。** 解析：`n.strings[5897] == "GfxPorteurGroupHelperInfanterie"`。自动 meaning 里的“（Descriptor_ 前缀）”是通用模板，**这个值实际没有 `Descriptor_` 前缀**。
3. **它不是 `TGfxDescriptorPorteur` 的子类，没有 `PlaqueSurLeSol` / `AligneSurLeSol` / `CreeSoundSlot` / `AlwaysTeleportASAP` 这四个 Bool。** C++ RTTI 的直接基类是 `TGfxDescriptor`，与 `TGfxDescriptorPorteur → WithMobile → WithEffets → TGfxDescriptor` 是两条并列的继承链。

---

## 1. 它是什么（以 schema 为准）

NDF 的完整声明只有一个属性；唯一实例的完整数据也只有这一行：

```text
TGfxDescriptorPorteurGroupHelper #18538   (class_id 44, top=True, no ClassNameForDebug)
    _ShortDatabaseName : TableString = 5897   →  "GfxPorteurGroupHelperInfanterie"
```

- **不是模型 / 不是材质 / 不是贴图 / 不是数值表**：没有任何 ObjectReference、List、Map、Vector、数值或颜色。
- **不是模块**：没有 `ControllerName` / `InitStage`，不在任何单位的 `Modules` 表里；不能挂到单位上。
- **它是一个“有独立类名、却没有任何自己字段”的 GFx 描述符叶子。** 按命名与运行时消费者可读作「步兵班的载体组辅助描述符」：`GfxPorteur` = GFx 载体，`GroupHelper` = 组辅助，`Infanterie` = 步兵。数据自己不能进一步说明它画什么（没有可调字段），实际用途见 §3.2 的 EXE 证据。

### 1.1 唯一声明属性

| 属性 | 类型 | 实测 | 含义 / 改法 |
|---|---|---|---|
| `_ShortDatabaseName` | TableString | 1/1 填；`5897 → GfxPorteurGroupHelperInfanterie` | 内部短名 / 人读标签。**不是 `ClassNameForDebug`**（本对象没有后者）。只是 STRG 下标；全库仅此对象使用该串一次，EXE 里该短名出现 **0** 次。改它不会改变任何视觉或运行期行为。 |

- `key_fields` 覆盖全部声明属性：只有上面 1 项；没有“未声明但可填”的可选项。
- 基类 `TGfxDescriptor` 在 NDF 里另有 `SousElements`（MapList），**但本类 schema 没有声明它**；本对象也没有填。能否在 clone 上手工加见 T-PGH-05，未测。

---

## 2. 唯一实例与全值

`TGfxDescriptorPorteurGroupHelper` 全库 **1 个**对象：

| 字段 | 值 |
|---|---|
| id | **#18538** |
| class_id | 44 |
| `top` | `True` |
| `ClassNameForDebug` | 无（`m.debug.get(18538)` 为空） |
| 属性数 | 1 |
| pid 254 `_ShortDatabaseName` | `TableString` raw=5897 → `GfxPorteurGroupHelperInfanterie` |

- 字符串：`STRG[5897]` 只被 #18538 的 `_ShortDatabaseName` 使用 **1** 次；全库没有别的对象以字符串方式引用它。
- TBase 槽字段：`#18529` 的 pid 238 `GfxPorteur_GroupHelperInfanterie`；pid 230–248 → EXE 偏移 `0x1c–0x64`，所以 238→**`0x3c`**。
- 它就是 TBaseUniteConstantes 的 18 个对象目标之一；其余 8 个 `GfxPorteur_*` 是 `TGfxDescriptorPorteur`，4 个圈是 PathZonePortee、2 条路径、1 个 Fumigene 链、1 个 InfoPanel3D——**本类是其中唯一一个 `TGfxDescriptorPorteurGroupHelper`**，且是唯一一个“只有短名”的。
- `top=True` 只表示顶层对象/可被当作根；它没有 `TSingleton< TGfxDescriptorPorteurGroupHelper >` RTTI，不要照 TBaseUniteConstantes 的单例思路克隆它。

---

## 3. 关系

### 3.1 NDF 图：0 出边，1 入边

```text
TBaseUniteConstantes #18529   (class_id 42, top=True, 0 入边, 19 属性)
  └─ .GfxPorteur_GroupHelperInfanterie  [pid 238, EXE off 0x3c, 静态类型 refptr<TGfxDescriptor>]
       → TGfxDescriptorPorteurGroupHelper #18538   (class_id 44, top=True, 1 属性)
            └─ ._ShortDatabaseName = STRG[5897] "GfxPorteurGroupHelperInfanterie"   (TableString, 非引用)
```

全量统计（对 126,019 个对象的所有属性递归，含 List / MapList / Map 的 key，共 385,812 条 ObjectReference）：

| 关系 | 数量 | 详情 |
|---|---|---|
| 本类 → 其他 | **0** | 唯一字段是 TableString；无任何容器 |
| 其他 → 本类 | **1** | `TBaseUniteConstantes #18529`，字段 `GfxPorteur_GroupHelperInfanterie`（pid 238，目标 class id 44） |
| 其他 → #18529 | 0 | TBaseUniteConstantes 自身 0 入边，top=True，TSingleton 元类 |
| TBase 的正向闭包 | 41 对象 / 62 边 / 深度 5 | 包含 #18538（18 个对象目标 + 下游） |
| T-34 #19914 的正向闭包 | 295 对象 / 420 边 / 深度 11 | **不含** #18538，也不含 #18529 |
| 反向闭包 | 2 对象 | #18538 + #18529（再往上无） |

**结论**：NDF 里没有任何单位、模块、位置描述符字段直接引用它；唯一入口是全局常量桶 #18529 的一个槽。任何“单位级改 GroupHelper”的设想在 NDF 里都没有挂点。

### 3.2 运行时关系（EXE 只读反汇编）

静态证据链（VA，imagebase 0x400000）：

```text
TBaseUniteConstantes 单例实例全局 [0x2035DF0]        ; ctor 0xA6DF90 在 0xA6DFEF 写入
  +0x3c  ← TGfxDescriptorPorteurGroupHelper #18538   ; TBase 字段 GfxPorteur_GroupHelperInfanterie
        │
        │  全 EXE 唯一读 +0x3c：0xC648C8（函数 0xC646C0 = TGroupeCombatModule 构造函数）
        ▼
  mov ecx, [eax+0x3c] → push 4; push 4 → call 0x629440
        0x629440 = "mov eax,[ecx]; jmp [eax+0x28]"   ; vtable 槽 10
        ▼
  0x961E70（与基类 TGfxDescriptor 共用）: 分配 0x34 字节 → call 0x9667D0(本描述符, 4, 4)
        ▼
  返回通用 TGfxInstance（vtable 0x1990D18）→ 存 [TGroupeCombatModule + 0x314]
        │
        ├─ 0xC666F9–0xC66704 / 0xC669D2–0xC669DD：作为参数传给其他描述符的 vtable+0x28
        │     （TGroupeCombatModule 的 0xC66600 函数，两条镜像分支）
        └─ 0xC7783B–0xC7784A（析构）：mov ecx,[ebx+0x314]; call 0x58E1F0 释放；再清零
```

- **一个步兵班模块持有一个由此描述符建的通用 `TGfxInstance`**；描述符本身全游戏只有 #18538 一个 → 372 个 `TGroupeCombatModuleDescriptor`（以及 372 个 `ControllerName='GroupeCombatController'` 的 `TModuleSelector`）共用它，但每班各新建一个运行期实例。
- **没有 `TGfxInstancePorteur`**：该描述符是 `TGfxDescriptor` 直接子类，槽 10 是基类实现 `0x961E70`（0x34 字节 `TGfxInstance`），不是 Porteur 的 `0x972330`（0x130 字节 `TGfxInstancePorteur`）。所以它没有位置/贴地/声音槽语义。
- 之后该 `TGfxInstance` 被当作一个额外参数传给其他描述符的同一工厂（描述符另有自己的字段消费；例如 `TGroupeCombatModule` 的成员/武器外观描述符链）。静态上它是一个 **组上下文 / 父级辅助实例**；它自身没有渲染调用被单独定位（见 §9）。

---

## 4. C++ / RTTI / vtable 深挖

### 4.1 继承链（MSVC RTTI BaseClassArray 解析）

- 本类：TypeDescriptor `0x1E8EEE0`（VA 名 `0x1E8EEE8`，`re_rtti.txt:5777`）、COL `0x1B843D8`、CHD `0x1B843EC`、BaseClassArray `0x1B843FC`。
- BaseClassArray 8 项：

```text
TGfxDescriptorPorteurGroupHelper
  → TGfxDescriptor
    → TBaseClass@RTTI
      → TAbstractBaseClass
        → TWeakAndRefCountableWithVirtualDestructor
          → TWeakAndRefCountable
            → TSafeCountable
              → TClassWithVirtualDestructor
```

- 对照：`TGfxDescriptorPorteur`（TD `0x1E8EAA8`，vtable `0x1991718`）的链是 `TGfxDescriptorPorteur → TGfxDescriptorWithMobile → TGfxDescriptorWithEffets → TGfxDescriptor`。**本类没有经过 WithMobile / WithEffets，也没有 Porteur 字段。**
- RTTI 里**没有** `TSingleton<TGfxDescriptorPorteurGroupHelper>`，没有 `refptr<TGfxDescriptorPorteurGroupHelper>` 的 trait，没有 `TGfxInstanceGroupHelper` / `TGfxInstancePorteurGroupHelper` 之类的运行期类；只有描述符类名本身。

### 4.2 类注册、工厂、对象大小

| 步骤 | 证据 |
|---|---|
| 类 lazy getter | `0x96A550`：若 `[0x202CDEC]`（基类 TGfxDescriptor 的类元）为空先调 `0x958140`；分配 0xAC 字节类对象；在 `0x96A5AF`–`0x96A5C5` 调 `0x54F140`，参数 `(base=0x202CDEC, factory=0x96DC40, className=0x1991830, size=0x2c, 0)`；`0x96A5CB` 写入 `[0x202D46C]`（本类类元） |
| 类名字符串 | `0x1991830` = `"TGfxDescriptorPorteurGroupHelper"`；x86 全 EXE 的类名引用仅 `0x96A5B3 push` + RTTI 名一份（共 2 次） |
| 工厂 | `0x96DC40`：分配 **0x2C** 字节（`push 0x2c` @ `0x96DC6A`）→ 调基类 ctor `0x953CC0` → `0x96DC88` 写 vtable `0x19917F8` |
| 基类工厂对比 | `TGfxDescriptor` 的工厂 `0x95DA60` 同样 `push 0x2c`。**实例大小相同 → 没有自己的数据字段** |
| ctor 清零 | `0x953CC0` 设 vtable `0x198FACC` 后把 `+0xc..+0x24` 清零、`byte[0x28]=0`；GroupHelper 没有额外 ctor 逻辑 |
| 类元 / getter | 本类 `[0x202D46C]`；基类 `[0x202CDEC]`；Porteur `[0x202D498]`。槽 2 getter 分别返回这些指针（`0x973120` / `0x94D8F0` / `0x973110`） |

### 4.3 vtable：与基类只差 2 槽

vtable `0x19917F8` 共 11 槽：

| 槽 | 本类 | 基类 `TGfxDescriptor`（vtable `0x198FACC`） | 备注 |
|---|---|---|---|
| 0 | `0x968870` | `0x956700` | 析构包装（本类唯一自有代码） |
| 1 | `0x5690B0` | `0x5690B0` | 共用 |
| 2 | `0x973120` | `0x94D8F0` | 类元 getter：本类→`[0x202D46C]`，基类→`[0x202CDEC]` |
| 3 | `0x557690` | `0x557690` | 共用 |
| 4 | `0x55AB50` | `0x55AB50` | 共用 |
| 5 | `0x55AC80` | `0x55AC80` | 共用 |
| 6 | `0x530B30` | `0x530B30` | 共用 |
| 7 | `0x95A560` | `0x95A560` | 共用 |
| 8 | `0x55D5D0` | `0x55D5D0` | 共用 |
| 9 | `0x563B90` | `0x563B90` | 共用 |
| 10 | `0x961E70` | `0x961E70` | 通用工厂：new 0x34 + `TGfxInstance` ctor `0x9667D0` |
| （Porteur 对照） | — | `0x1991718`：槽 0 `0x9687C0`、槽 2 `0x973110`、槽 7 `0x96C3F0`、槽 10 `0x972330` | Porteur 才覆盖槽 7/10；本类不覆盖 |

**含义**：GroupHelper 在运行时与一个普通 `TGfxDescriptor` 几乎没有区别（除类元 getter 与析构）；它之所以单独成类，更可能是给数据/字段一个具名类型（例如字段名 `GfxPorteur_GroupHelperInfanterie` 的语义），而非执行任何专有逻辑。没有证据说明它在渲染时有独立形状。

### 4.4 TBaseUniteConstantes 字段的静态类型（重要）

- 字段注册函数 `0xA79100` 中：`0xA791CF push 0x3c`（offset）、`0xA791D1 push 0`、`0xA791D3 push 0x19A4B9C`（`"GfxPorteur_GroupHelperInfanterie"`）→ `call 0x94EA00`；返回的属性对象 vtable `0x19905FC` → RTTI **`TPropertyFastAndDumbReadWriteField<refptr<TGfxDescriptor>>`**（基类）。
- 相邻字段各用具体类型：8 个 `GfxPorteur_*` 用 `0xA6D500` → vtable `0x19A52E4` = `<refptr<TGfxDescriptorPorteur>>`；`GfxCercle*` 用 `<refptr<TGfxDescriptorPathZonePortee>>`；`GfxChemin*` 用 `<refptr<TGfxDescriptorPath>>`。
- 因此 RTTI 没有 GroupHelper 专属 trait 是正常的：**该槽的 C++ 静态类型是基类 `TGfxDescriptor`，任何其子类都能通过静态类型**。消费者只调用 vtable+0x28，行为取决于实际目标类的该槽实现。
- 旧 `TBaseUniteConstantes` 档案提到的“0x3c GroupHelper → 0x94de00”经本轮检查：注册调用实际是 `0x94EA00` 且类型是上述基类指针；`0x94DE00` 不是函数入口。请以本轮字段注册证据为准。

---

## 5. 典型样本（全值）

```text
# TBaseUniteConstantes #18529（唯一实例，top=True，0 入边，19 属性）
GfxPorteur_Ghost_OmbreVolant          -> TGfxDescriptorPorteur #18530
...
GfxPorteur_UniteVolante               -> TGfxDescriptorPorteur #18537
GfxPorteur_GroupHelperInfanterie      -> TGfxDescriptorPorteurGroupHelper #18538   ← 本档
GfxCercleZoneVision                   -> TGfxDescriptorPathZonePortee #18539
...

# TGfxDescriptorPorteurGroupHelper #18538（top=True，无 ClassNameForDebug）
_ShortDatabaseName = "GfxPorteurGroupHelperInfanterie"   # TableString index 5897
```

- 全库只此一例，没有第二个值分布、没有缺省，也没有可对照的失败样本。
- 相邻 id：`#18537 TGfxDescriptorPorteur` / `#18538` 本类 / `#18539 TGfxDescriptorPathZonePortee`。
- 旧档的 `zh_labels.json:1586` 把它译成“图形描述符群组”；这只是旧工具的中文标签，不能当作语义证据（本类也不是“群组/group descriptor”意义上的组模块）。

---

## 6. 共享、怎么用、怎么改

### 6.1 共享

- **描述符：全局唯一、全局共享。** `#18538` 只有一个；TBaseUniteConstantes 本身 0 入边 top=True 单例，所以所有步兵班读同一个对象。
- **运行期实例：每班各一个。** `TGroupeCombatModule` 构造函数每执行一次就经槽 10 新建一个 0x34 字节 `TGfxInstance` 存入 `module+0x314`，并在模块析构时释放。修改描述符不会“每班一份地”改变；它影响所有班。
- NDF 没有单位级覆盖字段；`TGroupeCombatModuleDescriptor` 的 Gfx 字段是 `GfxPorteur/GfxPorteurGhost`（Porteur）与 `GfxWeaponModels`（TWeaponModelHolder），**都不是这个类**。

### 6.2 在编辑器里怎么用

- 从 `/unit` 的任何单位页走不到它：它没有单位级 NDF 入边，T-34 闭包 0 命中，TBaseUniteConstantes 也不在单位页的引用链上。
- 要看：`python core\ndf_explore.py object 18538 --depth 2`（只显示 1 个属性）；`python core\ndf_explore.py refs 18538` 会显示 0 条出边。入边只能读全库统计（本档）或自行扫 385,812 条 ObjectReference。
- 它不能挂进 `Modules`；不是 `TModuleSelector`、没有 `ControllerName`。

### 6.3 想改什么 → 该动哪里

| 目的 | 正确入口 | 备注 |
|---|---|---|
| 改步兵的 3D 模型/外观 | `TGroupeCombatModuleDescriptor.GfxWeaponModels` → `TWeaponModelHolder` → `GfxWeaponModel`/`GfxSecondaryWeaponModel`（TGfxDescriptor 链接到 TDepictionTemplate） | 见 `TGroupeCombatModuleDescriptor` 深档 |
| 改步兵的载体/幽灵载体/贴地/声音槽 | `TGroupeCombatModuleDescriptor.GfxPorteur(#47437)/GfxPorteurGhost(#18532)` 或 `TPositionModuleDescriptor.GfxDescriptorPorteur` | 这些是 `TGfxDescriptorPorteur`，有 4 个 Bool 可调（见 `TGfxDescriptorPorteur` 深档） |
| 改全局组辅助的“描述符身份” | clone `#18538`（class_id=44），重新命名短名，改 `#18529.GfxPorteur_GroupHelperInfanterie` 指向 clone | 预期不改外观；用作低风险实验（T-PGH-01） |
| 试让“组辅助”有内容 | 把 `#18529` 该槽指向带 `SousElements` 的 `TGfxDescriptor`（如 TGfxBuilder 子件）或 Porteur clone | 静态类型允许；运行期由目标 vtable 槽 10 决定实例类型；未测（T-PGH-04） |
| 删槽/置空 | **不要** | 消费者无空检查，见 §7 |

### 6.4 修改指针的技术点

- ObjectReference 是 8 字节 `(object id, class id)`；本类目标 class id=**44**。改 `#18529` pid 238 的指针要写对 class id。
- `_ShortDatabaseName` 是 TableString：值 5897 是 STRG 下标，不是文本；clone 若换名要先加 STRG 再写索引。
- 该槽的字段静态类型是 `refptr<TGfxDescriptor>`；NDF 数据里 class id 为 44 只是当前值，不一定是加载器强制的唯一 class。

---

## 7. 坑（checklist）

1. **`#18547` 不是本类**：它是 `TGfxDescriptorPorteur`（`GfxPorteur_DistrictPointDeTir`）。本类 #18538。无 `ClassNameForDebug`，按 id 找。
2. **不要套 Porteur 的 4 个 Bool**：`TGfxDescriptorPorteurGroupHelper` 不是 `TGfxDescriptorPorteur` 的子类；`TGfxDescriptor` 基类链上也没有这些字段。
3. **不要删/置空 `#18529.GfxPorteur_GroupHelperInfanterie`**：`0xC648C8 mov ecx,[eax+0x3c]` → `0x629440 mov eax,[ecx]` 无空检查；任何 `TGroupeCombatModule` 构造都可能空指针崩溃（静态推断，未实测）。要改就换成另一个有效 `TGfxDescriptor`。
4. **改名 ≠ 改外观**：EXE 里 `GfxPorteurGroupHelperInfanterie` 出现 0 次；`_ShortDatabaseName` 只有自己用一次；没有按名查找。
5. **全局共享**：改 `#18538` 或 TBase 槽会影响所有 372 个步兵班；NDF 没有 per-unit 覆盖。
6. **`top=True` 不等于有入边**；本对象唯一入边来自 TBase 单例。不要从 T-34 等单位的可达链找它（找不到）。
7. **字段静态类型是 `refptr<TGfxDescriptor>` 而非 GroupHelper 特化**（属性 vtable `0x19905FC`）。工具/加载器可能允许你换指任意 `TGfxDescriptor`；但运行期槽 10 因类而异（基类/本类 0x34 字节 `TGfxInstance`；Porteur 0x130 字节 `TGfxInstancePorteur`）。不要假设可互换。
8. **不要把它当可选美术入口**：没有 mesh/贴图/颜色/字号/时长，也没有 `SousElements`；想改美术去 §6.3 的入口。
9. **不要混淆 RTTI-only 邻居**：`TGfxDescriptorPorteurWithScaleInformations`（TD 0x1E8EF20）、`TGfxDescriptorWithMobile`、`TGfxDescriptorWithEffets` 是 EXE RTTI 类，但不在 375 个 NDF 类里（0 实例）；`TGfxDescriptor` 基类有 25 个对象，其中 24 个带 `SousElements`。
10. **`schema_reference` 的 sample 是 STRG 下标**，且 `TBaseUniteConstantes` 旧档里 0x3c 类型/0x94de00 的说法应被 §4.4 的证据订正。

---

## 8. 实验规格（全部 `not_run`，由 lead 统一测试通道执行）

| id | 实验 | 预期 / 判读 |
|---|---|---|
| T-PGH-01 | clone #18538（class_id 44）+ 唯一新短名，把 #18529.GfxPorteur_GroupHelperInfanterie 指 clone；部署任一步兵班对比基线 | 预期加载成功、外观不变（无字段/无独立渲染）；若变化说明对象身份/加载顺序有作用。可在调试器看 `[0x2035df0+0x3c]` 与 `module+0x314` 对应 `TGfxInstance` 的 descriptor 是否 clone |
| T-PGH-02 | 删除/置空 #18529 的该字段（或指缺失 id），部署步兵班 | 预期在 `TGroupeCombatModule` ctor 0xC648C8→0x629440 空指针崩溃/被拒；若有 fallback 则字段可选，需改写结论 |
| T-PGH-03 | 只改 #18538 的 `_ShortDatabaseName`（或 clone 改名）；部署步兵班 | 预期无变化；若报错/日志异常，说明名字被加载诊断等使用 |
| T-PGH-04 | 把该槽指到 (a) 普通 TGfxDescriptor（如带 SousElements 的 TGfxBuilder 子件）(b) TGfxDescriptorPorteur clone (#18536/#47437) | (a) 若有子元素是否随 `TGfxInstance` ctor 0x9668E0 被实例化；(b) 是否进入 0x972330 的 Porteur 路径并改变外观/崩溃 → 判定该槽是否只是“任意 TGfxDescriptor 根” |
| T-PGH-05 | 在 clone #18538 上手工加 `SousElements`（MapList `info_panel` → 一个 InfoPanelEtiquette3D） | 加载器接受→可借基类 SousElements 扩展；拒绝/忽略→类 schema 限制为唯一短名 |

---

## 9. 未知项

- **`module+0x314` 的通用 `TGfxInstance` 在游戏里具体表现为什么？** 静态只看到它被建造、作为第 3 个参数传给成员/外观描述符工厂、在析构释放；没有找到单独的渲染/查询点。可能只是组上下文/父级实例。需运行时断点或可见测试。
- **换目标类是否可行**：字段静态类型允许任意 `TGfxDescriptor`，但加载器是否有 NDF class/引擎检查未知（T-PGH-04）。
- **为什么要有独立类**：与基类同大小、vtable 只差析构/类元 getter、没有独立实例类；可能只是类型标签或预留扩展。
- **clone 语义**：第二个同类实例（top=True/False）是否被加载器接受、类元缓存是否要求唯一，未知（T-PGH-01）。
- **`_ShortDatabaseName` 是否真写进 C++ 实例**：ctor 0x953CC0 没有明显字符串字段；名字可能只在 NDF 工具层使用。
- **全 VFS 全量字符串**：只对 everything.ndfbin（全量对象图）和 EXE（全字符串）核验；其它 12,000+ `.ndfbin/.dic/本地化` 未逐包扫。
- **C++ 写入类型检查细节**：`TPropertyFastAndDumbReadWriteField<refptr<TGfxDescriptor>>` 是否拒绝非 TGfxDescriptor、是否做类白名单验证，未反编译到具体写入函数。

---

## 10. 来源与复核口径

- 任务标准：`docs/modules/DEEP_PLAN.md §2`；`docs/NDF_DATA_GRAMMAR.md:54,59,75`（TableString=STRG 下标；ObjectReference 8 字节；`ObjectReference` 示例）。
- schema：`data/reports/schema_reference.json`（TGfxDescriptorPorteurGroupHelper：objects 1，props=`_ShortDatabaseName` TableString used 1/total 1 sample `5897`）；`data/schema/unit_schema/class_schema_all.json:5160`（objects 1，property_count 1）；`docs/UNIT_SCHEMA.md:511`（`TGfxDescriptorPorteurGroupHelper | 1 | 1 | _ShortDatabaseName`）；`data/reports/schema_classes.json:138`；`data/reports/missing_props.txt:406`。
- 数据：`data/ndf/everything.ndfbin` 只读全量重算（见页首 hash 与计数）；`core/ndf_explore.py` Model、`ndf.load`；`%TEMP%` 只读脚本（pgh_*.py）。
- 邻居深档：`docs/modules/deep/TBaseUniteConstantes.{json,md}`（#18529 字段表与 TSingleton）、`TGfxDescriptorPorteur.{json,md}`（Porteur 族与 4 Bool）、`TGfxDescriptorInfoPanelEtiquette3D.{json,md}`（同类 base-descriptor 子件/SousElements）、`TGroupeCombatModuleDescriptor.{json,md}`（372 步兵班、GfxPorteur/GfxWeaponModels）。
- 旧浅层：`docs/modules/03-visual.md`、`docs/modules/00-overview.md` 对 `TGfxDescriptorPorteurGroupHelper` / `GfxPorteur*` 无命中；`archive/shelved/projects/editor/zh_labels.json:1586` 旧译名仅参考；`archive/shelved/bigmek_data/schema/class_schema_all.json:5160`、`component_audit.json:13818` 仅名字/计数。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` 0 命中；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:219,285` 只有一般 GfxDescriptor/标签族，不涉及本类；web_search 关键词 0 条相关结果。
- EXE 静态：`data/orig/WarGame3.exe.orig`（只读 pefile+capstone）；`archive/shelved/reverse_engineering/re_rtti.txt:5777`；`re_xrefs.pkl`；类 name/工厂/vtable/字段注册/单例读点地址详见 §4 与 JSON `exe_evidence`。

> 复核脚本均只读、只写 `%TEMP%`；本任务只写 `data/modules/deep/TGfxDescriptorPorteurGroupHelper.json` 与本文件。未修改任何其它仓库文件，未启动游戏。
