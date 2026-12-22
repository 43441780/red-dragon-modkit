# TAreaColor · 区域颜色（深度档案）

> 状态：**needs_test** ｜ 置信度：**推测**（结构/计数确定，用途与消费方未实测）
> 作者：`deep-areacolor` ｜ 更新：2026-12-21 ｜ 未启动游戏、未改 NDF
> 数据口径：`data/ndf/everything.ndfbin`（1,578,004 B，sha256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，与 VFS 的 `pc\ndf\patchable\gfx\everything.ndfbin` 字节相同）；另全 VFS 扫描 12,093 个 `.ndfbin` 复核。

---

## 0. 一句话

**TAreaColor 是只装一个 Color32 的“区域颜色”值对象**：everything.ndfbin 5 个实例（`#113581–#113585`，全部 top、全部只有 `Color`），全 VFS 也只有这 5 个；**没有任何 ObjectReference 入边或出边**，所以引擎若使用只能按类/顺序枚举——合理推测它是 `TAreaManager` 一类区域叠层的 5 槽调色板，但未实测。

---

## 1. 它做什么

### 1.1 数据事实一览

| 项 | 值 | 来源 |
|---|---|---|
| 类 | `TAreaColor`（中文名“区域颜色”；schema 的字段含义只有“颜色”） | `schema_reference.json`、`deep_state.json` |
| class_id（everything） | 251 | `core/ndf.py` 只读解析 |
| 声明属性 | **仅 1 个**：`Color`（prop_id 1458，Color32，4 B） | 同上 |
| 实例 | **5 个**：`#113581–#113585` | 同上 |
| 每个实例的属性数 | 1（`Color`；无 `_ShortDatabaseName`、无 `ClassNameForDebug`、无空对象） | 同上 |
| top 标记 | **5/5 True**（全部是顶层对象） | `ndf.top_objects` |
| ObjectReference 出边 | **0**（Color 是值类型） | 属性递归扫描 |
| ObjectReference 入边 | **0**（全 everything 126,019 个对象；含 List / MapList / Map 递归） | 属性递归扫描 |
| 原始数据中的 id 出现次数 | 每个 id **2 次**：OBJE 记录 + TOPO 顶层表；EXPR/IMPR/CHNK/STRG/TRAN 中 0 次 | 解压字节扫描 |
| 全 VFS 同名类实例 | **5**（1 个文件 / 12,093 个 ndfbin） | `core/game_data.py` 扫描 |
| 颜色值 | 5 个互不相同：4 个 alpha=128 的彩色 + 1 个 alpha=0 的透明项 | 见 §2.2 |

### 1.2 它长在哪里：GfxDescriptors 区块

对象表里 5 个实例是连续的（偏移 `17281730 / 17281750 / 17281770 / 17281790 / 17281810`，每条 20 B）：

```text
#113511 TNewObjectiveManager
#113512…#113580 一长串 TGfxBuilder → TGfxDescriptor → TGfxDescriptorInfoPanelEtiquette3D（目标/提示标签）
#113580 TGfxDescriptorInfoPanelEtiquette3D   ← 前邻（TextColor=(0,0,255,255)）
#113581 TAreaColor  Color=(0, 0, 255, 128)
#113582 TAreaColor  Color=(255, 0, 0, 128)
#113583 TAreaColor  Color=(255, 128, 0, 128)
#113584 TAreaColor  Color=(0, 128, 255, 128)
#113585 TAreaColor  Color=(255, 0, 0, 0)
#113586 TGfxDescriptorPorteur               ← 后邻
#113587…#113619 TGfxDescriptorPorteur / TLabel* / TCityLabelDescriptor / TFeedbackLabelDescriptor / TMimeticWorldDescriptor
```

- 它们位于 **GFX 描述符区**，前面是 UI 标签/目标面板的描述符，后面是搬运/标签描述符。这只是编译顺序的邻接，**不构成引用关系**。
- 5 个对象**没有 `_ShortDatabaseName`**，也没有 `ClassNameForDebug`：在对象图里只能显示“`TAreaColor #id`”，无法按名字检索，也不能靠名字猜它们各自的槽位。

### 1.3 为什么推测是“区域叠层调色板”

NDF 之外只有几条**间接**线索：

1. **RTTI 相邻**：`archive/shelved/reverse_engineering/re_rtti.txt` 里
   `.?AVTAreaColor@Eugen@@` @`01F07824`，紧挨 `.?AVTAreaManager@Eugen@@` @`01F07800`。但**没有** `TPropertyTraits<VTAreaColor>`、`evector<VTAreaColor>` 之类的成员类型 RTTI。
2. **EXE 类型名表**（`WarGame3.exe` 只读字符串）：`TAreaManager` @`0x15D05E8` → `TAreaColor` @`0x15D083C` → `TAreaManagerProxy` @`0x15D0848`。`TAreaManager` 与 `TAreaColor` 之间有 17 个像字段名的串（推测是 `TAreaManager` 的绑定属性）：
   `StreamedMeshKdTreeFileName`、`ViewVariantDescriptorBorder`、`ViewVariantDescriptorInternal`、`SceneForVirtualDrawerRegistration`、`AlphaBorder`、`AlphaFill`、`BorderMeshMaterial`、`BorderRatioIn`、`BorderRatioOut`、`TimeAnimation`、`ThickBorderRatio`、`CoeffientColorMultiplier`、`ActivableState`、`ZonePadScalarAccept`、`TimeAnimationFade`、`LabelTransformPostTranslateForArea`、`MaxZForCameraHeight`。
   这名字像**带填充/边框 alpha、边框材质、动画的区域叠层绘制器**（`CoeffientColorMultiplier` 还是原版拼写）。若它给区域着色，5 个 `Color32` 正好是一套调色板。
3. **没有 `_gfx.TAreaColor`**：Lua 暴露的是 `_gfx.TAreaManagerClient` @`0x159F3D4`、`_gfx.TAreaEffect` @`0x159F3EC`、`_gfx.TAreaManagerProxy` @`0x159F400`（`WarGame3.exe` 字符串）；`TAreaColor` 只出现 2 次（类型名表 + RTTI），不是 Lua 类型。

**未证之处**：以上只是命名/RTTI/字符串的邻接；NDF 对象图、整数、字符串里没有任何一个“消费者”引用这 5 个对象。它们也可能完全是未用数据。**必须实测**（§9）。

### 1.4 它不是什么（容易混淆的邻居）

| 名字 | 是什么 | 与本类的关系 |
|---|---|---|
| `TAreaEffect` | 区域**材质**叶子，唯一属性 `MeshMaterial`（TransTableReference） | 名字同族，**无引用**；它不是颜色，别把它当本类 |
| `TUIStrategicZoneColorDescription`（ui/components.ndfbin #2471–#2479） | UI 的**战略区配色**：`Default_FillingColor` / `Default_BorderColor` / `NotAvailable_*` / `Available_*`（Color32）+ `AreaEffect`→TAreaEffect #2492–#2500 | 自成一套；**未引用 TAreaColor**，颜色值也完全不同 |
| ZoneManager 的 `AreaDefaultEffect` / `AreaBlockedZoneEffect` | ObjectReference → **TAreaEffect** | 与 TAreaColor 无关 |
| `AreaManagerProxy` | 若干 ZoneManagerDescriptor 的 **TransTableReference** 字段（值如 `WorldFloorForIAProxy`、`Zoom234`） | 名字像，但不是 TAreaColor 的引用 |
| `TAreaManager` / `TAreaManagerProxy` | **C++/gfx 侧类型**（RTTI、EXE 类型名表、`_gfx.*` 绑定） | 不是 NDF 对象；没有 NDF 边指向 TAreaColor |
| `ColorBGRA` / `ColorRGBA` | 引擎的两种 4 字节颜色类型（RTTI） | 字节序旁证（§2.3） |
| `TAreaEffect` 深档里的“ZoneColorResources” | `TUIStrategicZoneColorResources` → 9 个 `TUIStrategicZoneColorDescription` | 同一套 UI 配色，不是本类 |

---

## 2. 声明属性（全部 1 个）

### 2.1 `Color`

| 属性 | prop_id | 类型 | 填充 | 5 实例值（ndf.py `<4B` 元组） |
|---|---:|---|---|---|
| `Color` | 1458 | `Color32`（0x0D，4 B） | **5/5**，每个对象恰 1 个 | `(0,0,255,128)`、`(255,0,0,128)`、`(255,128,0,128)`、`(0,128,255,128)`、`(255,0,0,0)` |

- `schema_reference.json`：`objects=5`；`props=[{prop:'Color', type:'Color32', used:5, total:5, fill:1.0, samples:[…(0, 0, 255, 128), (255, 0, 0, 128), (255, 128, 0, 128)], meaning:'颜色', meaning_source:'auto-exact', unknown_tokens:[]}]`。
- **没有**名字/ID/索引字段。你无法从对象自身读出“哪个槽”；只能靠 id、顺序或实测。
- 全 everything 共 **248 个 Color32 属性 / 65 个不同值**；这 5 个值**各只出现 1 次**（只在 TAreaColor），别处没有同色可对照。

### 2.2 5 个实例全表（含两种字节序读法）

| id | 对象偏移 | top | 原始 hex（+12） | ndf.py 元组 | **BGRA 读法（本档采用）** | RGBA 读法（旧口径） |
|---:|---:|:---:|---|---|---|---|
| 113581 | 17281730 | True | `0000ff80` | `(0, 0, 255, 128)` | **红 50%** `#FF0000` A=128 | 蓝 50% `#0000FF` A=128 |
| 113582 | 17281750 | True | `ff000080` | `(255, 0, 0, 128)` | **蓝 50%** `#0000FF` A=128 | 红 50% `#FF0000` A=128 |
| 113583 | 17281770 | True | `ff800080` | `(255, 128, 0, 128)` | **天蓝 50%** `#0080FF` A=128 | 橙 50% `#FF8000` A=128 |
| 113584 | 17281790 | True | `0080ff80` | `(0, 128, 255, 128)` | **橙 50%** `#FF8000` A=128 | 天蓝 50% `#0080FF` A=128 |
| 113585 | 17281810 | True | `ff000000` | `(255, 0, 0, 0)` | **蓝，A=0 完全透明** | 红，A=0 完全透明 |

> 两种读法**颜色集合相同**（红 / 蓝 / 天蓝 / 橙 / 透明），只是 1↔2、3↔4 与透明色互换。**不受字节序影响的事实**：5 个互异、4 个 A=128、1 个 A=0。

### 2.3 Color32 的字节序：BGRA（旁证 + 冲突）

- `core/ndf.py` 的 `decode_scalar` 对 `T_COLOR32` 做 `struct.unpack("<4B", raw)`，返回**文件字节顺序**的 4 元组。
- **BGRA 的证据**（来自 `TMetaCircleDrawer` 深档）：rd_mod 的 WSD 文本里补给金圈的颜色写作 `hffffe800`，对应 ndf.py 的 `(0,232,255,255)`；`hffffe800` 作为小端 uint32 的内存字节是 `00 E8 FF FF`，即 B=0, G=232, R=255, A=255 → 金黄。RTTI 里同时存在 `ColorBGRA` 与 `ColorRGBA`。
- **冲突**：旧档 `TTextStyle`、`TGfxDescriptorInfoPanelEtiquette3D` 曾按 RGBA 解读同一类 `Color32` 值（当时标注未实测）。本档按 BGRA 命名，并给出 RGBA 对照列。
- **本类自身没做过显色实测**（TAC-02 里用 `(0,0,255,255)` 应显示红/蓝来判定）。

### 2.4 在表编辑器里怎么填

- 表编辑器（`core/table_store.py`）把 Color32 序列化成 `{"$color": "(0, 0, 255, 128)"}`（字符串就是 ndf.py 元组的 `str()`）。
- 编辑框（`parse_text`）里的文本是 `json:{"$color":"(0, 0, 255, 128)"}`；写入的是 4 个 0–255 的整数，按上面的**文件字节序**（BGRA）。
- 它是**值**，不是引用：不能写 `@id` / `tran:xxx`，也不需要克隆任何东西。
- 改后要重新加载 NDF / 重启游戏（缓存策略未测）。

---

## 3. 引用关系

### 3.1 出边：0

`Color` 是 `Color32` 值类型，唯一属性没有引用。5 个对象出边 0。

### 3.2 入边：0（everything.ndfbin）

对全部 **126,019 个对象**的每个属性递归扫描 `ObjectReference` / `List` / `MapList` / `Map`：

- 指向 `#113581–#113585` 的边：**0 条**；
- 也没有哪个 ObjectReference 列表/映射包含它们；
- 没有 `0x09 Reference` 类型属性（everything 里 0 个），没有别的指针型字段。

**结论：5 个对象是孤立顶层对象**。从任何单位/模块/GFX 对象出发的对象图 BFS 都到不了它们。

### 3.3 原始字节复核（排除“非属性区”的隐藏引用）

解压后 21,188,634 B 里，5 个 id 各恰好出现 **2 次**：

| id | OBJE 对象记录 | TOPO 顶层表 |
|---:|---|---|
| 113581 | 0x11CD60E | 0x142259E |
| 113582 | 0x11CD612 | 0x14225AA |
| 113583 | 0x11CD616 | 0x14225B6 |
| 113584 | 0x11CD61A | 0x14225C2 |
| 113585 | 0x11CD61E | 0x14225CE |

`EXPR` / `IMPR` / `CHNK` / `STRG` / `TRAN` 等 section 里 0 次 ⇒ 没有整数、字符串或表达式层面的间接引用。`STRG`（30,362 条）与 `TRAN`（16,219 条）里也没有任何含 `AreaColor`/`AreaManager` 的串。

### 3.4 全 VFS 扫描

`core/game_data.py` 读全部 **12,093 个 `.ndfbin`**，找 `TAreaColor` 类名：

- 命中文件：**只有 1 个** `pc\ndf\patchable\gfx\everything.ndfbin`（= `data/ndf/everything.ndfbin`）；
- 实例：**5 个**（就是上表）；
- scenario/*、ui/components、其它 gfx 文件：**0 个**同类实例。

所以本类的全游戏总数就是 5（不是 schema_reference “everything 口径”的漏算）。

### 3.5 不在 T-34 / 单位链

`Unit_T34_85M #19914` 及其模块/外观/武器链里没有 TAreaColor；0 入边 ⇒ `/unit` 对象页不可达。战略层对象也不引用它。

### 3.6 名称对照表

（见 §1.4 表。）另外：`data/reports/ndf_dictionary.json` 的 `classes[171]` = `{n:"TAreaColor", o:5, p:[["Color","Color32",100,"","颜色",["(0, 0, 255, 128)","(255, 0, 0, 128)"],"auto-exact",…]]}`；`docs/UNIT_SCHEMA.md` 有 `| TAreaColor | 5 | 1 | Color |`；旧浅层 `archive/shelved/bigmek_data/schema/component_audit.json` 同样 5 个 / 1 属性 / `documented=false`。

---

## 4. 典型样本

### 样本 A：`#113581`（第 1 槽）

```text
TAreaColor #113581   top=True   offset=17281730
  Color = Color32, raw 00 00 ff 80  → ndf.py (0, 0, 255, 128)
  BGRA 读：红 50% (#FF0000, A=128)；RGBA 读：蓝 50%
  没有任何入边；出边 0
```

### 样本 B：`#113585`（第 5 槽，透明项）

```text
TAreaColor #113585   top=True   offset=17281810
  Color = Color32, raw ff 00 00 00  → ndf.py (255, 0, 0, 0)
  BGRA 读：蓝，A=0 完全透明；RGBA 读：红，A=0
  可能是“空槽/无主”的哨兵值（推测），也可能是“不可见”状态
```

### 样本 C：整块 5 槽色板（按对象顺序）

```text
#113581  (0, 0, 255, 128)    → 红 50%     (BGRA)
#113582  (255, 0, 0, 128)    → 蓝 50%
#113583  (255, 128, 0, 128)  → 天蓝 50%
#113584  (0, 128, 255, 128)  → 橙 50%
#113585  (255, 0, 0, 0)      → 蓝 A=0（透明）
```

### 样本 D：RTTI / EXE 的间接邻居

```text
01F07800 .?AVTAreaManager@Eugen@@
01F07824 .?AVTAreaColor@Eugen@@
0x15D05E8 "TAreaManager" + 17 个字段名（AlphaBorder/AlphaFill/BorderMeshMaterial/…）
0x15D083C "TAreaColor"
0x15D0848 "TAreaManagerProxy"
0x159F3D4 "_gfx.TAreaManagerClient"   0x159F3EC "_gfx.TAreaEffect"   0x159F400 "_gfx.TAreaManagerProxy"
（没有 "_gfx.TAreaColor"）
```

---

## 5. 共享与隔离

| 项 | 结论 |
|---|---|
| 5 个 Color 值是否重复 | **否**，5 个互异（且在 everything 的 248 个 Color32 值里也唯一） |
| 对象图内是否被多个 owner 共享 | **不适用**：0 个 owner / 0 条入边 |
| 是否有对象引用 TAreaColor | **否**（0 入边；原始字节扫描也没有） |
| 是否可能被引擎全局共享 | **若被消费，几乎必然是全局色板**（按类枚举 5 个 top 对象）。改一个槽会同时影响所有用到该槽的区域（推测） |
| 是否可以 clone 后重接 | **不能**：没有 ObjectReference 可改指；clone 只会在类表里多一个孤立对象（是否有用见 TAC-04） |
| 改色成本 | 极低：1 个 4 B 值，无子对象、无 List；但“改了有没有用”未知 |
| 跨文件共享 | 无：全 VFS 只有这一个文件里的 5 个实例 |

---

## 6. 怎么用 / 怎么改

### 6.1 `/unit` 对象页

**不可达**。T-34-85M 与任何单位链/模块都没有到 TAreaColor 的边。`/unit` 只沿 ObjectReference 走；本类只有 `Color32` 值。

### 6.2 表编辑器路径

1. 备份 `data/ndf/everything.ndfbin`（或 VFS 对应的 `pc\ndf\patchable\gfx\everything.ndfbin`）。
2. 表编辑器按类打开 **`TAreaColor`**（class_id 251，5 行 1 列 `Color`）。
3. 编辑某行的 `Color`：
   - 文本格式：`json:{"$color":"(0, 0, 255, 128)"}`（4 个 0–255 整数，按文件字节序 **B,G,R,A**）。
   - 想要“红 50%”写 `(0, 0, 255, 128)`；“绿 50%”写 `(0, 255, 0, 128)`（BGRA/RGBA 同）；“白不透明”写 `(255, 255, 255, 255)`。
4. 只改 **1 个槽** → 加载游戏观察；再改下一个槽。确认有反应后再做全改/alpha/数量实验。
5. 记录原值（下表），随时恢复。

| id | 原始元组 | 原始 hex |
|---:|---|---|
| 113581 | (0, 0, 255, 128) | 0000ff80 |
| 113582 | (255, 0, 0, 128) | ff000080 |
| 113583 | (255, 128, 0, 128) | ff800080 |
| 113584 | (0, 128, 255, 128) | 0080ff80 |
| 113585 | (255, 0, 0, 0) | ff000000 |

### 6.3 哪些值能填

- `Color32` 任意 4 个 0–255 字节都可以写；是否会被引擎消费/是否要求特定透明度未知。
- 若要沿用原版观感：4 个槽是 50% alpha 的彩色，第 5 个 alpha=0。
- **别把通道写反**：想让某槽显红，按 BGRA 应写 `(0,0,255,255)`；写成 `(255,0,0,255)` 按 BGRA 是蓝。

### 6.4 增 / 删 / 换顺序

- 没有引用可以改指；如果引擎是“按类枚举全部 TAreaColor”，则新增第 6 个对象可能成为第 6 槽，删除可能报错或回退——**都未测**（TAC-04）。
- 在做这类实验前先备份；只改颜色不动数量/顺序是最安全的探查方式。

---

## 7. 坑（Quick Reference）

1. **不是 TAreaEffect**：没有材质（`MeshMaterial`）、半径、时长、伤害；只有 1 个 `Color32`。
2. **0 入边 + 0 出边**：任何对象页/对象图都找不到它。只能按类 `TAreaColor` 在表编辑器打开；别找“父对象”或“接引用”。
3. **Color32 是 BGRA**（本档口径）：ndf.py 的 `(0,0,255,128)` 按 BGRA 是**红 50%**，不是蓝。旧档 TTextStyle / InfoPanel3D 曾按 RGBA 写，遇颜色名字不对先核对这一条。
4. **第 5 个 `#113585` alpha=0**：原始 `(255,0,0,0)` 完全透明，可能是“空槽/无主”的哨兵，不是坏数据；别随手删。
5. **top=True 不等于在用**：5 个全是顶层对象却 0 入边。可能被引擎按类枚举，也可能是死数据。必须实测。
6. **clone 无处可接**：没有 ObjectReference。改色只能原地改；若被全局枚举，改一个槽会同时影响所有用它的区域。
7. **没有同色对照**：5 个值两两不同，在 everything 其它 243 个 Color32 值里也找不到相同值；别靠颜色相等猜引用。
8. **UI 战略区配色是另一套**：`ui/components.ndfbin` 的 `TUIStrategicZoneColorDescription #2471–#2479`（多色 fill/border + `AreaEffect`→TAreaEffect）未引用本类；不要拿它互证或只改 UI 来测本类。
9. **全 VFS 只有这 5 个**（12,093 个 ndfbin 扫过），不是“everything 口径”漏算 scenario/UI 副本。
10. **别把 Color 当引用写**：不能写 `@id` / `tran:`；表编辑器文本须是 `json:{"$color":"(...)"}`。
11. **没有 `_gfx.TAreaColor`**：只有 TAreaManagerClient / TAreaEffect / TAreaManagerProxy；不要照 TAreaEffect 写 Lua。
12. **改后缓存/重载未测**：改 NDF 后是否需要重启、只重启战役还是整游戏，未知。

---

## 8. 未知 / 待测（open questions）

1. 谁在消费这 5 个 TAreaColor？0 入边、0 整数/字符串引用；是引擎按类枚举 top 对象（按 TOPO/对象顺序）、硬编码读，还是完全没用？
2. 5 个颜色分别代表什么？BGRA 下：红 50% / 蓝 50% / 天蓝 50% / 橙 50% / 透明蓝。对应控制区状态（己方/敌方/中立/争夺/无主）、4 个玩家槽 + 空槽，还是别的枚举？
3. 在哪一层生效：战术战斗的部署区/指挥区/指令区 overlay？动态战役战略地图？还是别的界面/回放？
4. 和 TAreaEffect 是什么关系？名字同族、无引用；TAreaEffect 是区域材质，TAreaColor 会不会是同一 TAreaManager 的颜色叠加？还是两个系统？
5. 和 UI 战略区配色 `TUIStrategicZoneColorDescription`（#2471–#2479）是什么关系？UI 层是否也读 everything 的 TAreaColor？
6. `Color32` 在本类上是 BGRA 还是 RGBA？本档按 BGRA（WSD hffffe800 / 金圈 + ColorBGRA RTTI 旁证），部分旧档按 RGBA；需 TAC-02 显色实测。
7. 第 5 项 `#113585` alpha=0 是“空槽”哨兵还是“不可见/无主”颜色？删除或改 alpha 会怎样？
8. 引擎是否允许增/删 TAreaColor（按类枚举）？新加第 6 个是否成为新槽？若不允许，是否固定 5 个？见 TAC-04。
9. TAreaColor 是否就是 C++ gfx 类 VTAreaManager 内部的调色板？RTTI/类型名表相邻、TAreaManager 字段像区域叠层绘制器，但没有 `TPropertyTraits<VTAreaColor>` 之类成员 RTTI，VTAreaColor 也没有反射字段名。
10. 为什么 5 个对象排在 GfxDescriptors 区块（#113511 TNewObjectiveManager 的标签之后、TGfxDescriptorPorteur 之前）？编译顺序还是源文件顺序？
11. 为什么 5 个值全互异且只有一个 alpha=0？原版手工调色板、自动生成占位，还是从别处拷来的固定 5 档？后续补丁/其它 Eugen 作品是否还保留 TAreaColor？

---

## 9. tests（实验规格，全部 not_run）

> 由 lead 的统一测试通道执行；子 Agent 未启动游戏、未改 NDF。详见 `data/modules/deep/TAreaColor.json` 的 `tests[]`。

| id | 状态 | 做什么 | 判读 |
|---|---|---|---|
| **TAC-01-all-recolor** | not_run | 5 个 Color 全改成高对比不透明色（BGRA：红 (0,0,255,255)、蓝 (255,0,0,255)、绿 (0,255,0,255)、品红 (255,0,255,255)、黄 (0,255,255,255)）。依次看：遭遇战部署阶段的部署区/指挥区地贴、战斗中控制区 overlay、动态战役战略地图。 | 任一界面变色 ⇒ TAreaColor 被消费且全库枚举；全无变化 ⇒ 恢复后只改 #113581 再测；仍无 ⇒ 未被读取或只在未覆盖界面使用。 |
| **TAC-02-single-slot-and-channel-order** | not_run | 只把 #113581 改绿 `(0,255,0,255)`；再分别单独把 #113582、#113583 改绿，记录哪些区域从何色变绿；最后把 #113581 改 `(0,0,255,255)`。 | 一类区域变色 ⇒ 槽→类别映射；全部区域同变 ⇒ 槽是状态（己方/敌方/中立/争夺/无主）；改 (0,0,255,255) 变红 ⇒ BGRA，变蓝 ⇒ RGBA。 |
| **TAC-03-alpha-zero** | not_run | #113585 从 `(255,0,0,0)` 改成 `(255,0,0,255)`（只动 alpha），看是否出现第 5 类区域；再让 #113581 的 alpha 128→0/64/192 比较。 | 出现新区域 ⇒ 透明槽是“无主/隐藏”色且 alpha=0 是故意隐藏；alpha 变化影响透明度 ⇒ 末字节是 alpha；全无变化 ⇒ 本类没被读。 |
| **TAC-04-cardinality-order** | not_run | 破坏性（只用副本）：(A) 新增第 6 个 TAreaColor（黄），看是否报错/出现第 6 色；(B) 删 #113585；(C) 交换 #113581/#113582 的 Color，看按对象顺序还是 id 排序。 | 第 6 个生效 ⇒ 按类枚举、可扩展；报错/忽略 ⇒ 固定 5 槽；交换后映射随对象顺序/随 id 可区分排序规则。 |
| **TAC-05-blackout-control** | not_run | 5 个全设 `(0,0,0,0)`（透明黑），看战略地图/战斗的区域叠层是否仍在；另做一份：只改 #113581 与 UI 的 #2471（components.ndfbin），区分 3D 区域叠层与 UI 配色。 | 全透明后叠层仍在 ⇒ TAreaColor 不是该叠层来源；变透明 ⇒ 是来源。避免把 UI 配色变化误归因给本类。 |

---

## 10. 证据、来源与复现

### 10.1 关键计数

| 事实 | 数值 | 来源 |
|---|---:|---|
| `schema_reference.json` TAreaColor | objects 5；1 属性 Color32；fill 1.0 | schema_reference |
| everything 对象/类/属性 | 126,019 / 375 / 1,996 | core/ndf.py |
| 本类 class_id / prop_id | 251 / 1458 | core/ndf.py |
| 实例 | 5：#113581–#113585 | core/ndf.py |
| 每实例属性数 | 1（5/5 都是 Color，无空对象） | core/ndf.py |
| top | 5/5 True | `n.top_objects` |
| ObjectReference 入边 | **0**（126,019 对象全扫） | 属性递归扫描 |
| 原始 id 出现次数 | 每个 2 次（OBJE + TOPO） | 解压字节扫描 |
| 全 everything Color32 | 248 个属性 / 65 个不同值；本类 5 值各 1 次 | core/ndf.py |
| 全 VFS 同类 | 1 文件 / 5 实例 / 12,093 ndfbin | game_data 扫描 |
| 直接 RTTI | VTAreaManager @01F07800、VTAreaColor @01F07824 | re_rtti.txt |
| EXE 类型名 | TAreaManager @15D05E8、TAreaColor @15D083C、TAreaManagerProxy @15D0848 | WarGame3.exe 字符串 |

### 10.2 来源 / 查过的资料

- `data/reports/schema_reference.json` → TAreaColor（见 §2.1 原文）；`data/reports/ndf_dictionary.json` → `classes[171]`；`data/reports/schema_classes.json`；`docs/UNIT_SCHEMA.md`。
- `data/ndf/everything.ndfbin` 只读解析（`core/ndf.py`、`core/ndf_explore.py`、`core/nest_graph.py` 的对象/引用模型）；sha256 `6b829a65…dc2c8`，与 VFS `pc\ndf\patchable\gfx\everything.ndfbin` 字节相同。
- 全 VFS 只读扫描：`core/game_data.py`，12,093 个 `.ndfbin`，唯一命中 `pc\ndf\patchable\gfx\everything.ndfbin`。
- `archive/shelved/reverse_engineering/re_rtti.txt`：`01F07800 VTAreaManager`、`01F07824 VTAreaColor`、`ColorBGRA` / `ColorRGBA`。
- `WarGame3.exe`（`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`）只读字符串：`0x15D083C 'TAreaColor'`、`0x15D05E8 'TAreaManager'` + 17 个字段名、`0x159F3D4/0x159F3EC/0x159F400` 的 `_gfx.*` Area 绑定；无 `_gfx.TAreaColor`。
- `docs/modules/DEEP_PLAN.md §2`；`docs/modules/DEEP_QA.md`；`docs/NDF_DATA_GRAMMAR.md §1.2–1.4`；`docs/NDF_FORMAT.md`（0x0D Color32，4 B）。
- `docs/modules/03-visual.md`、`docs/modules/00-overview.md`：grep `TAreaColor` / `AreaColor` 无命中。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`：读过全文，无 TAreaColor 条目。
- `archive/research/rd_mod-src/development/docs/*`：grep `AreaColor` / `TAreaColor` 无命中。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz85iia_axis_probe/source/units/Type_85_IIA_CHI.unit.wsd:945–1045`：`Color : t0d = hffffe800`（TMetaCircleDrawer 金圈；仅字节序旁证）。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`、`component_audit.json`（旧浅层：5 / 1 / Color，`documented=false`）；`archive/shelved/projects/editor/zh_labels.json`（标签 `TAreaColor`）。
- `pc\ndf\patchable\ui\components.ndfbin`：`TUIStrategicZoneColorDescription #2471–#2479`、`TUIStrategicZoneColorResources #2442`（对照，非本类）。
- `data/modules/deep/TAreaEffect.json`（同族类深档，用于区分）。
- **Web 搜索**（无相关社区资料）：`"TAreaColor" Wargame Red Dragon`、`"TAreaColor" Eugen NDF`、`"TAreaColor" NDF modding`、`"AreaColor" Wargame`、`"AreaManagerProxy" Wargame`、`"AlphaBorder" "AlphaFill" "BorderRatioIn"`、`"WorldFloorForIAProxy"`、`"TAreaManager" Eugen Red Dragon`。只命中同名无关库/游戏页面；WGRD 攻略只泛称控制区按控制方着色（蓝/红、争夺中中立），不能证明本类（例：<https://www.cheatbook.de/files/wargamereddragon.htm>、<https://overclockers.ru/lab/show/61923/Wargame_Red_Dragon_kratkij_obzor_i_testirovanie_proizvoditelnosti>）。

### 10.3 复现（只读；未改 NDF）

```powershell
$env:PYTHONIOENCODING='utf-8'
$py = 'C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
@'
import sys, os
ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, os.path.join(ROOT, "core"))
import ndf
n = ndf.load(os.path.join(ROOT, "data", "ndf", "everything.ndfbin"))
pn = {p.id: p.name for p in n.properties}
cid = n.classes.index("TAreaColor")
print("class_id", cid, "decl", [(p.id, p.name) for p in n.properties if p.class_id == cid])
objs = [o for o in n.objects if o.class_id == cid]
for o in objs:
    for pid, v in o.props:
        print(o.id, "top", o.top, "off", o.offset, pn.get(pid), v.value,
              "raw", n.data[v.off:v.off+4].hex())
print("top:", [o.id for o in objs if o.id in n.top_objects])
'@ | & $py -
```

```python
# 入边扫描（0 条）
ids = {113581, 113582, 113583, 113584, 113585}
def walk(v, hit):
    if v.type == ndf.T_OBJECTREF:
        if v.value[0] in ids: hit.append(v.value[0])
    elif v.type == ndf.T_LIST:
        for it in v.items or []: walk(it, hit)
    elif v.type == ndf.T_MAPLIST:
        for k, val in v.items or []:
            walk(k, hit); walk(val, hit)
    elif v.type == ndf.T_MAP:
        walk(v.items[0], hit); walk(v.items[1], hit)
hits = []
for o in n.objects:
    for pid, v in o.props: walk(v, hits)
print("inbound", len(hits))
```

```python
# 全 VFS 扫描（约 13 秒；12093 个 ndfbin，仅 1 个文件含本类）
import game_data
g = game_data.GameData()
for k in g.files:
    if k.lower().endswith(".ndfbin"):
        m = ndf.Ndf(g.read_path(k), path=k)
        if "TAreaColor" in m.classes:
            c = m.classes.index("TAreaColor")
            print(k, sum(1 for o in m.objects if o.class_id == c))
```

---

## 11. 小结（3 条）

1. **结构确定**：`TAreaColor` = 1 个 `Color32` 的值类，5 个实例，全部 top、全部只有 Color；全 VFS 只有这 5 个；0 入边 / 0 出边 / 原始数据除 OBJE+TOPO 外无任何引用。
2. **语义推测**：RTTI 与类型名表里 `VTAreaColor` 紧邻 `VTAreaManager`（后者有 AlphaFill / AlphaBorder / BorderMeshMaterial / CoeffientColorMultiplier / TimeAnimation 等字段名），像区域叠层的 5 槽调色板（BGRA：红 / 蓝 / 天蓝 / 橙 / 透明蓝，4 个 50% + 1 个 alpha=0）；但没有消费者、没有文档、没有实测。
3. **改法**：`/unit` 不可达；表编辑器 `TAreaColor` → 原地改 `Color`（`json:{"$color":"(…)"}`，BGRA）；无法 clone 后重接。先改 1 个槽做 TAC-01/02，再决定是否全改；不测就保持原值。
