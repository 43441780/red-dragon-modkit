# TFeedbackTextManager · 反馈文本管理器（全局 HUD 屏幕反馈浮字的 5 槽位表）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-feedbacktextmgr` · 状态 **needs_test** · 置信度 **确定**（结构 / 计数 / 引用 / EXE 静态已只读复核；运行时未实测）
>
> 机器可读版：[`data/modules/deep/TFeedbackTextManager.json`](../../../data/modules/deep/TFeedbackTextManager.json)。数据源：`data/ndf/everything.ndfbin`（1,578,004 B；SHA-256 `6B829A65…D2C8`；375 类 / 126,019 对象 / 1,996 属性 / 30,258 top）；`data/reports/schema_reference.json`；`data/orig/WarGame3.exe.orig`（30,103,040 B；只读 RTTI/字段注册/反汇编）；既有深档。**本次没有启动游戏、没有改 NDF、没有改游戏文件。**
>
> 同链深档：[TFeedbackLabelDescriptor.md](TFeedbackLabelDescriptor.md)（5 个槽位的 11 个字段逐值）· [TTextStyle.md](TTextStyle.md) · [TParagraphStyle.md](TParagraphStyle.md) · [TModernWarfareLabelTransformation.md](TModernWarfareLabelTransformation.md) · [TDebugLabelDescriptor.md](TDebugLabelDescriptor.md)（易混）
>
> 同批的另两条 Feedback 链：[TCurrentSelectionFeedbackManager.md](TCurrentSelectionFeedbackManager.md)（#115034）· [TCurrentProductionFeedbackManager.md](TCurrentProductionFeedbackManager.md)（#115035）——与本类没有对象引用关系，别混。

## 0. 一句话

**全库唯一的「反馈文本管理器」#115033**（top=True；1 条入边）：只被全局根 `TWorldInterface #115030.FeedbackTextManager` 指向，只声明 **1 个属性** `FeedbackDescriptors`——一个有序 `List[5]`，元素为 `TFeedbackLabelDescriptor`：`#113608 → #113611 → #113613 → #113615 → #113617`。它本身**不存文案、颜色、时长、目标或触发事件**，只是全局屏幕反馈浮字的**槽位索引表**：改外观/动画要下钻到对应 label descriptor。EXE 静态显示 runtime 的 `TFeedbackTextManagerImpl` 构造时复制 descriptor 指针数组（推测为这 5 个），update 时用运行时条目的 `index` 直接取数组元素并调用 descriptor vtable slot10（`0xe3b5e0`，创建 `TFeedbackLabelInstance`）。本类不在任何单位链上（T-34 #19914 前向闭包 295 ∩ 本类 = 0）。

> **先纠正两个常见误解**
> 1. 本类不是「文本/字体设置表」：没有字符串、LocalisationHash、TextStyle 字段；只有一张指向 5 个 descriptor 的列表。
> 2. 本类不是 `TCurrentSelectionFeedbackManager` / `TCurrentProductionFeedbackManager`：后两者管战术准星、LoS 线和生成位置箭头，与本类没有任何共享对象。名字里的 Feedback 只是同族词。

## 1. 在对象图里的位置（唯一实例）

```text
TWorldInterface #115030   (top=True；0 入边；17 属性；class_id 297；全库 1 个)
 └─ FeedbackTextManager   (prop_id 1649；ObjectReference)
      → TFeedbackTextManager #115033   (top=True；入边 1；class_id 300；1 属性)
          └─ FeedbackDescriptors (prop_id 1658)  List[5]
               ├─ [0] → TFeedbackLabelDescriptor #113608  (top=True; 10 props)
               │        ├─ TextStyle       → TTextStyle #113609
               │        ├─ ParagraphStyle  → TParagraphStyle #113610（空对象）
               │        └─ LabelReferentiel → TModernWarfareLabelTransformation #113607  ┐
               ├─ [1] → TFeedbackLabelDescriptor #113611  (9)  → TextStyle #113612 / ParagraphStyle #113598
               ├─ [2] → TFeedbackLabelDescriptor #113613  (8)  → TextStyle #113614 / ParagraphStyle #113598
               ├─ [3] → TFeedbackLabelDescriptor #113615  (9)  → TextStyle #113616 / ParagraphStyle #113598
               ├─ [4] → TFeedbackLabelDescriptor #113617  (8)  → TextStyle #113618 / ParagraphStyle #113598
               │                                              #113607 被 5 条反馈共用（入边 5）
               └ 5 条共同：UI3DLayer=TRAN[61] Zoom12bis；TextTypeface=TRAN[204] Scene_2D_Interface
```

- **类 / 实例**：class_id（= 类索引）**300**；实例恰 **1** 个 `#115033`，`top=True`，无 `ClassNameForDebug`、无 `_ShortDatabaseName`；只有 1 个属性。全库 30,258 个 top 之一。
- **入边**：全库逐 prop 递归扫描（含 List / MapList / Map 内的 ObjectReference）恰 **1** 条，来自 `TWorldInterface #115030.FeedbackTextManager`（field prop_id **1649**）。`#115030` 自身 0 入边、top=True、17 属性，是全局根。
- **出边**：**5** 条 ObjectReference，全部来自 `FeedbackDescriptors[0..4]`，目标 5 个 `TFeedbackLabelDescriptor`；无其它出边。
- **闭包**：`#115033` 前向闭包 **14** 个对象（下表）；`#115030` 前向闭包 **18,364** 个对象包含本类与 5 个 descriptor；`#115033` 反向闭包恰 **{ #115030, #115033 }**。
- **不在任何单位链**：`Unit_T34_85M #19914` 前向闭包 **295** 个对象 ∩ 本类 = **0**。`/unit` 里找不到它；入口只能是 `TWorldInterface → FeedbackTextManager`（或直接按 id 115033 打开）。`data/editor/project.json` 搜 `115033` / `TFeedbackTextManager` 无命中（当前工程未收录）。
- **与另两个 Feedback manager 无关**：`#115034` / `#115035` 的字段（`TacticalFeedbackResource`、`UnitsToken`、`SpawnLocationFeedback`）与本类没有对象引用；本类闭包 14 个对象与它们无交集。

## 2. 全库数据画像

### 2.1 声明属性（正好 1 个，填充 1/1）

| # | 属性 | prop_id | NDF 类型 | EXE 字段偏移 | 填充 | 唯一实例值 |
|---:|---|---:|---|---:|---:|---|
| 1 | `FeedbackDescriptors` | 1658 | `List` | +0x0c | 1 / 1 | `List[5]` → `[TFeedbackLabelDescriptor #113608, #113611, #113613, #113615, #113617]` |

- 本类**只**声明这一个属性；#115033 恰有这 1 个 prop（1/1 填充）。没有 `ClassNameForDebug`、`_ShortDatabaseName`、文本/本地化/颜色/时长字段。
- `data/reports/schema_reference.json` L25023–25035 的条目 `objects=1`、`props=[FeedbackDescriptors, type List, used=1, total=1, fill=1.0, samples ["List[5]"]]` 与本轮直读一致；其 meaning「反馈描述符（直译）」是 auto 直译，不是语义证据。
- EXE 字段注册：`0xa99d00` 在 class 对象 `[0x20366f0]` 上 `push 0xc`（offset）、push 字段名 `0x19a83ac`（"FeedbackDescriptors"）→ `call 0xa950a0`（evector<refptr<TFeedbackLabelDescriptor>> 的 property traits）→ `0x5658a0` 注册。RTTI 对应 `TPropertyFastAndDumbReadWriteField<evector<refptr<TFeedbackLabelDescriptor>>>`（re_rtti.txt L6978）与 `TPropertyTraits<evector<refptr<TFeedbackLabelDescriptor>>>` 等（L6945–6950）。
- 同一 schema 表里 `TWorldInterface.FeedbackTextManager` 在 L24788–24795（ObjectReference, used 1/1, sample `-> TFeedbackTextManager`）。

### 2.2 唯一实例原样 dump

```text
TFeedbackTextManager #115033  (1 properties set; top=True; 无名字)
    FeedbackDescriptors   List   [-> TFeedbackLabelDescriptor #113608, -> #113611, -> #113613, -> #113615, -> #113617]
```

- 元素类型是 **ObjectReference**（各 8 字节 id+序号），不是内联结构；5 项的顺序即 index 0..4。
- 除 `FeedbackDescriptors` 外，`#115033` 没有任何属性；也没有可以被「按名搜索」的 `_ShortDatabaseName`（0 个）或 `ClassNameForDebug`。

### 2.3 `FeedbackDescriptors` 的 5 个槽位（index → descriptor）

| idx | 对象 id | prop 数 | TotalTime | FadeInTime | FadeOutTime | InitialOffset | FinalOffset | UseInputColor | TextStyle | ParagraphStyle |
|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| 0 | **#113608** | 10 | 5.0 | — | 1.5 | 10.0 | 200.0 | True | #113609 | #113610（空） |
| 1 | **#113611** | 9 | 3.0 | — | 1.5 | 10.0 | 50.0 | — | #113612 | #113598 |
| 2 | **#113613** | 8 | 2.5 | — | — | — | 100.0 | True | #113614 | #113598 |
| 3 | **#113615** | 9 | 3.5 | 0.5 | 1.0 | — | 80.0 | — | #113616 | #113598 |
| 4 | **#113617** | 8 | 2.5 | — | — | — | 100.0 | True | #113618 | #113598 |

- `—` = 字段**缺失**（稀疏实例，不是显式写 0）；5 个 `TFeedbackLabelDescriptor` 都 `top=True`，各自**只有 1 条入边**（都来自 #115033 的同一个 List）。
- 5 个 `TextStyle` 互不相同且各独享（入边 1）：`#113609` 14px 灰/Stroke/AllowSmallFont；`#113612` 18px 蓝→青；`#113614` 18px 灰渐变（α128 描边）；`#113616` 18px 白/无 Stroke；`#113618` 16px 灰渐变。逐字段颜色见 `TFeedbackLabelDescriptor` 深档 §1.3 / §2。
- 共同：`UI3DLayer=TRAN[61] Zoom12bis`（5/5；该 token 全库 13 次：本族 5 + TRuseChronoLabelDescriptor 4 + TDebugLabelDescriptor 4）、`TextTypeface=TRAN[204] Scene_2D_Interface`（5/5，仅本族）、`LabelReferentiel→TModernWarfareLabelTransformation #113607`（5/5，入边 5 全来自这 5 条）。
- 这些是 `TFeedbackLabelDescriptor` 的字段，**不是** manager 的字段；改它们请改 descriptor 对象（见 §4 / §6）。

### 2.4 入边 / 出边 / 共享 / 闭包

| 项目 | 结果 |
|---|---|
| 入边总数 | **1**（`TWorldInterface #115030.FeedbackTextManager` → #115033，prop_id 1649） |
| 指向本类的类/字段 | 仅 `TWorldInterface.FeedbackTextManager`；`#115030` 是 top=True、0 入边、17 属性、class_id 297 的全局根 |
| 本类对象被共享？ | 否（唯一实例、恰 1 条入边） |
| 出边 | 5 条 ObjectReference；distinct 目标 5 个（#113608/#113611/#113613/#113615/#113617）；无 List/Map 嵌套 |
| 值层共享 | `FeedbackDescriptors` 指向的 5 个 descriptor 各入边 1（全部来自本 List），不是共享件；5 个 `TTextStyle` 各入边 1（各槽独享） |
| 下游共享件 | `TParagraphStyle #113598` 入边 **7**（4 条反馈 idx1–4 + TCityLabelDescriptor #113594/#113600 + TMountainLabelDescriptor #113604）；`TModernWarfareLabelTransformation #113607` 入边 **5**；`TParagraphStyle #113610` 入边 1；TRAN[61] 全库 13 次；TRAN[204] 全库 5 次 |
| 反向闭包 | 仅 `TWorldInterface #115030`（自身 0 入边）与本身 → `{#115030, #115033}` |
| 正向闭包（#115033） | **14** 个对象：见 2.5 |
| `#115030` 前向闭包 | 18,364 个对象（包含本类、5 个 descriptor 及下游全部） |
| T-34 #19914 可达性 | **不可达**（T-34 前向闭包 295 ∩ 本类 = 0；也不在 T-34 的任何层级） |
| top 标志 | #115033=True（1 条入边）；#115030=True、0 入边；5 个 descriptor 全 top=True；30,258 个 top 之一——**top 不是「无入边根」的同义词** |

### 2.5 闭包按类（从 #115033 起，14 个）

| 类 | 数量 | 成员 |
|---|---:|---|
| `TFeedbackTextManager` | 1 | #115033 |
| `TFeedbackLabelDescriptor` | 5 | #113608, #113611, #113613, #113615, #113617 |
| `TTextStyle` | 5 | #113609, #113612, #113614, #113616, #113618 |
| `TParagraphStyle` | 2 | #113598, #113610 |
| `TModernWarfareLabelTransformation` | 1 | #113607 |
| **合计** | **14** | `[113598, 113607, 113608, 113609, 113610, 113611, 113612, 113613, 113614, 113615, 113616, 113617, 113618, 115033]` |

## 3. 它做什么（运行时证据）

### 3.1 Native 类、vtable 与字段注册

- **类名** `"TFeedbackTextManager"` @VA `0x19a8394`（file `0x15a7794`；xref push `0xa97da3`）。工厂 `0xa97d40` 新建 class 描述符（parent `[0x2011cd4]` = `TBaseClass`；size **0x24**；name `0x19a8394`；ctor `0xa985d0`），存 `[0x20366f0]`。注册 wrapper `0xa99bf0` → call `0xa97d40` → push `0xa99d00` @`0xa99c1d` → call `0x56d3c0`。
- **vtable** `0x19a834c`（COL `0x1b9f3fc` @`0x19a8348`，10 项）：`[0]0xa970b0`(dtor)、`[1]0x5690b0`、`[2]0xa9af70`（returns `[0x20366f0]`）、`[3]0x557690`、`[4]0x55ab50`、`[5]0x55ac80`、`[6]0x530b30`、`[7]0x5a0f10`、`[8]0x55d5d0`、`[9]0x563b90`。vtable 写入点只有 `0xa970d6`（析构）/ `0xa98618`（构造）→ 归属明确。
- **ctor `0xa985d0`**：base ctor `0x54ec90` → 写 vtable `0x19a834c` → 清零 `+0xc/+0x14/+0x18/+0x1c/+0x20`。**dtor `0xa970b0`**：写回 vtable，`0x56d870` 清 `+0x14`，若 `[esi+0xc]` 非 0 调 `0x529190` 释放 `[esi+0x14]` 并清 `[esi+0xc]`，再走 `0x550380`/`0x55dcc0`/`0x4dc620(0x24)` 释放。
- **字段注册 `0xa99d00`**：在 class `[0x20366f0]` 上 `push 0xc`（offset）→ `push 0` → `push 0x19a83ac`（"FeedbackDescriptors"）→ `call 0xa950a0`（evector<refptr<TFeedbackLabelDescriptor>> 的 property traits helper）→ `0x5658a0` 注册（xref @`0xa99d0b`）。与 RTTI L6945–6950、L6978 的 `evector<refptr<TFeedbackLabelDescriptor>>` 类型一致。
- **RTTI**：`re_rtti.txt` L6963 `.?AVTFeedbackTextManager@IA@Eugen@@`、L6973 `.?AVTFeedbackTextManagerImpl@IA@Eugen@@`；manager 的 `refptr` traits 在 L7948–7951 / L7999（`TWorldInterface.FeedbackTextManager` 的属性类型）。

### 3.2 运行时实现 `TFeedbackTextManagerImpl`（不在 NDF 375 类里）

- **RTTI**：COL `0x1b9f74c` @`0x19a8374`；vtable `0x19a8378`，7 项 = `[0]0xa97160 [1]0x51c270 [2]0x58ec30 [3]0x58ec00 [4]0x4dc620 [5]0xa9adc0 [6]0xa9b1d0`。写 vtable 的点：`0xa965f7`（析构路径）与 `0xa9a64b`（构造 0xa9a5d0）。基链为 `TSynchronisationItem3D → TSynchronisationItemImpl → TSynchronisationItem → TClassWithVirtualDestructor`（前档解析）。
- **懒构造 `0xa9a5d0`**（唯一直接 call 点 `0xbbab39`，在 `0xbbaa70` 内；`ecx=[esi+0x5c]`）：若 `[edi+0x1c]==0` → 置 `[edi+0x20]=1` → 分配 **0x7c**（call `0x529250`）→ base 初始化（`0x5891f0` / `0x58e230`）→ 写 vtable `0x19a8378` → 初始化各字段；然后把 **`[edi+0x14]` 起、个数 `[edi+0x18]` 的指针数组**逐个复制进 impl 的 vector（impl+0xc；写入点 `0xa9a708–0xa9a726`）；最后把 impl 指针存回 `[edi+0x1c]`（`0xa9a737`）。
  - 这一步把持有者（edi 极可能即 manager，调用点未完全钉死）的 descriptor 指针列表复制成 runtime 的 `descriptor[]`（impl+0x14 = 数据首址、impl+0x18 = 个数；推测就是这 5 个指针）。也就是说运行时之后看到的是一份指针副本。
- **更新 `0xa9adc0`（vtable slot 5）**：遍历 `[impl+0x24]` 起、个数 `[impl+0x28]` 的 **0x18 字节**条目；对每条：
  - `call 0x58bdd0`（返回值经 `fstp` 存 `[ebp-0x28]`，double；疑似计时查询，未证实）；
  - 读 `[entry+0x10]` 进 `ecx`（**index**）、`[entry+0x14]` 进 `bl`（一个 byte）；
  - `mov eax,[impl+0x14]` → `mov eax,[eax+ecx*4]` → **descriptor = descriptor[index]**；
  - `mov eax,[eax]`（vtable）→ **`call [eax+0x28]`（vtable slot10）** → descriptor 的工厂 `0xe3b5e0`（`0x19dada8 + 0x28 = 0x19dadd0`，创建 `TFeedbackLabelInstance`；前档已证其分配 0xf8 字节并读 TotalTime 等）；
  - 对返回对象 `inc [obj+4]`（引用计数）并 `call 0xe3dc30`，最后清 `[impl+0x24]/[impl+0x28]`。
  - 关键调用点：`0xa9ae51`（取 data）、`0xa9ae5a`（index）、`0xa9ae6b`（descriptor）、`0xa9ae75`（slot10）、`0xa9ae98`（call）。**未见对 index 的 `< count` 边界检查**。
- **清理 `0xa9b1d0`（vtable slot 6）**：锁 `+0x64`（`0x52ae70`/`0x52af10`），清 `+0x34/+0x38`（0x18-byte 条目）、`+0x4c/+0x50`（8-byte 条目）、`+0x24/+0x28` 的向量元素。
- 本轮还看到 `0xa9b300`（call @`0xb598f8`，全局初始化附近）分配 0x38 字节全局对象存 `[0x2036898]`（vtable `0x19a823c→0x19a8244`，经 `0x5179f0`；随后用 `0xa95460` 注册回调样式）——类名未识别，只作为『有配套 native 初始化』的线索，不用于语义结论。

### 3.3 这条静态链说明了什么

```text
运行时条目 entry (0x18 B, impl+0x24 数组)
   entry+0x10 = index ──► [[impl+0x14] + index*4] = descriptor
                                  │
                                  └─ [descriptor.vtable + 0x28] = 0xe3b5e0
                                                               = TFeedbackLabelInstance 工厂
```

1. **列表位置就是槽位索引**：impl 用运行时请求里的 index 直接索引 descriptor 数组，没有任何按名字/类型的查找。
2. **descriptor 数组被复制作运行时副本**：`0xa9a5d0` 把指针数组复制到 impl 的 vector（前提是 edi 即 manager）；这意味着在 manager 加载后修改列表长度/顺序，是否会影响已经构造出来的 impl 是未知的（若 impl 已建于之前的 refresh）。
3. **descriptor 是实际的样式源**：工厂 `0xe3b5e0` 读的就是 descriptor（TotalTime→计时器，+0xc/+0x10 交基类，+0x14/+0x18/+0x1c 交文字设置，+0x20 等；见 `TFeedbackLabelDescriptor` 深档 §4）。manager 本身不参与每一帧的更新。
4. **slot11 的 simple 工厂**（`0xe3b890` → `TSimpleFeedbackLabelInstance`）本轮未在 `0xa9adc0` 里被调用；它在哪用未知。

### 3.4 与另外两条 Feedback 链的区别

| 链 | 入口 | 内容 |
|---|---|---|
| **本类** #115033 | `TWorldInterface #115030.FeedbackTextManager` | 5 个 `TFeedbackLabelDescriptor`：**屏幕反馈浮字**的样式/动画槽位 |
| `TCurrentSelectionFeedbackManager` #115034 | `TWorldInterface.SelectionFeedbackManager` | 选择侧 `TacticalFeedbackResource`（准星资源 + LoS 资源）+ `UnitsToken` + `SpawnLocationFeedback`（飞机任务航线箭头） |
| `TCurrentProductionFeedbackManager` #115035 | `TWorldInterface.ProductionFeedbackManager` | 与选择侧同构；生产/增援侧路径箭头 `GfxReinforcementPath` |

- 三条链的闭包（本类 14；selection/production 各 52）**互不相交**；三个 manager 的入边都只来自 `#115030` 的不同字段。
- 不要被 `FeedbackTextManager` 与 `TUIWargame2TacticalShootingFeedbacksResource`（#115040）撞词误导：它们没有 ObjectReference 链接，也没有共享对象。

## 4. 字段逐项：`FeedbackDescriptors`

| 项目 | 值 |
|---|---|
| 名字 / prop_id | `FeedbackDescriptors` / **1658** |
| NDF 类型 | `List`（schema_reference；元素类型 = ObjectReference） |
| EXE 偏移 / 类型特征 | `+0x0c`；`evector<refptr<TFeedbackLabelDescriptor>>`（RTTI L6945–6950 / L6978；helper `0xa950a0`） |
| 填充 | 1/1（100%） |
| 唯一实例值 | `List[5]`：`[→#113608, →#113611, →#113613, →#113615, →#113617]` |
| 列表 key | 无（List 不是 MapList）；位置即 index |
| 元素约束 | 只能是 `TFeedbackLabelDescriptor`（强类型 trait）；不是任意 `TBaseClass` |
| 稀疏？ | 否——这个属性 1/1 全填；稀疏的是每个 descriptor 自身（缺 FadeIn/FadeOut/Offset/UseInputColor 等） |

**语义**：全局反馈浮字的 5 个槽位，按 0..4 排序。引擎运行时读取由 `TFeedbackTextManagerImpl` 负责（§3），manager 是它们的『配置入口/指针表』。**改一个槽**意味着改 `FeedbackDescriptors[i]` 这格指向的 descriptor；**改一个槽的样式**意味着改 descriptor 的字段。

**怎么改**
- 改颜色/字号/描边 → 改对应 descriptor 的 `TextStyle`（例如 idx0 的 `TTextStyle #113609`）；5 个 TTextStyle 入边都是 1，可以各自直接改（但建议 clone 后再改，便于回滚）。
- 改总时长 / 淡入淡出 / 位移 → 改对应 descriptor 的 `TotalTime` / `FadeInTime` / `FadeOutTime` / `InitialOffset` / `FinalOffset`（缺字段要显式新增 Float32；缺省值在 native 构造器里清 0）。
- 改对齐 → 改 `ParagraphStyle`；idx1–4 共用 `#113598`（入边 7，还供城市/山脉名），**先 clone 再改**，否则城市/山脉标签一起变。
- 改参照系/锚点 → 改 `LabelReferentiel` → `#113607`（5 条反馈共用；想单槽改先 clone）。
- 换一个槽位：clone `TFeedbackLabelDescriptor`（必要时连同其 `TTextStyle`）→ 把 clone id 写回 `#115033.FeedbackDescriptors[i]`。**不要改顺序/长度**（未测，见 §7）。
- 不要往 manager 加字段：严格 schema，只有 `FeedbackDescriptors` 一个声明属性。

## 5. 典型样本

### 5.1 槽位 0（最长、最完整的一支）

```text
TWorldInterface #115030 (top=True; 0 入边)
  FeedbackTextManager → TFeedbackTextManager #115033 (top=True; 1 属性)
    FeedbackDescriptors[0] → TFeedbackLabelDescriptor #113608 (top=True; 10 props)
       ├─ TextStyle       → TTextStyle #113609
       ├─ ParagraphStyle  → TParagraphStyle #113610（空对象，仅此槽用）
       ├─ LabelReferentiel→ TModernWarfareLabelTransformation #113607（_ShortDatabaseName="FeedbackLabelReferentiel"）
       ├─ TotalTime=5.0, FadeOutTime=1.5, InitialOffset=10.0, FinalOffset=200.0, UseInputColor=True
       └─ UI3DLayer=TRAN[61] Zoom12bis, TextTypeface=TRAN[204] Scene_2D_Interface
```

### 5.2 槽位 2（最稀疏的一支，缺 InitialOffset/Fade*）

```text
TFeedbackTextManager #115033.FeedbackDescriptors[2] → TFeedbackLabelDescriptor #113613 (top=True; 8 props)
   TextStyle → #113614（18px 灰渐变）；ParagraphStyle → #113598（共享 7 入边）
   TotalTime=2.5, FinalOffset=100.0, UseInputColor=True
   ［缺 FadeInTime、FadeOutTime、InitialOffset］
```

### 5.3 其余槽位

- idx1 `#113611`：`TotalTime 3.0`、`FadeOut 1.5`、`Initial 10`、`Final 50`；`TextStyle #113612`（18px 蓝→青）；`ParagraphStyle #113598`；`UseInputColor` 缺失（False）。
- idx3 `#113615`：`TotalTime 3.5`、**唯一有 `FadeInTime 0.5`**、`FadeOut 1.0`、`Final 80`；`TextStyle #113616`（18px 白、无 Stroke）；`ParagraphStyle #113598`。
- idx4 `#113617`：`TotalTime 2.5`、`Final 100`、`UseInputColor True`；`TextStyle #113618`（16px 灰渐变）；`ParagraphStyle #113598`。

## 6. 怎么用 / 怎么改（操作顺序）

1. **找到它**：不要在 `/unit` 的模块表里找。走全局 UI 链 `TWorldInterface #115030 → FeedbackTextManager → TFeedbackTextManager #115033 → FeedbackDescriptors[i] → TFeedbackLabelDescriptor…`；或在对象页直接按 id `115033` 打开。它没有名字，不能按 `_ShortDatabaseName` 搜；当前编辑工程也未收录（`data/editor/project.json` 搜 115033 0 命中）。
2. **先决定改哪一层**：
   - 只改某槽视觉/时长 → 直接改该 `TFeedbackLabelDescriptor`（见 §4 与 `TFeedbackLabelDescriptor` 深档）；
   - 换槽位内容 → clone descriptor 并替换 `FeedbackDescriptors[i]`；
   - 想把整套换掉 → clone `#115033`→M2 并改 `#115030.FeedbackTextManager`；**先测 T-FTM-01**（引擎可能读固定实例）。
3. **动手前备份 `data/ndf/everything.ndfbin`**（以及 `.orig`）。全局单例的改动会影响所有对局/所有玩家视角，没有单位级开关。
4. **写入格式**：`FeedbackDescriptors` 是 ObjectReference 的 `List`；元素必须是 `TFeedbackLabelDescriptor` 的对象引用（`evector<refptr<TFeedbackLabelDescriptor>>`）。属性 prop_id 1658；EXE 偏移 `+0x0c`。不要写字符串、不要加 key、不要塞其它类。
5. **改共享件先 clone**：`#113598`（7 入边）、`#113607`（5 入边）、TRAN[61]/TRAN[204]（跨类 token）都是共享面；想单槽改就 clone 对应对象并把该槽的指针重接。
6. **验证用隔离实验**（§8）：先只改一项（例如 idx1 的 TextStyle 颜色），进游戏触发足够多的事件；再逐步做列表项重排/长度实验。

## 7. 坑

1. **不是单位模块**：T-34 #19914 的 295 对象前向闭包 ∩ 本类 = 0；不要在单位 Modules/外观里找。入口只有 `TWorldInterface #115030.FeedbackTextManager`（或 id 115033）。
2. **只有 1 个属性**：本类没有文字/颜色/时长/目标/本地化 hash/触发条件字段；改外观必须下钻 `TFeedbackLabelDescriptor`。别被类名里的「Text」误导。
3. **无名字**：0/1 `ClassNameForDebug`、0/1 `_ShortDatabaseName`；不能按名搜索；当前 `data/editor/project.json` 不收录。只能按 id 或从 `#115030` 逐层钻取。
4. **top=True ≠ 根**：全库 30,258 个 top；#115033 有 1 条入边，真正的根是 0 入边的 `TWorldInterface #115030`。不要用 top 判断父子关系。
5. **顺序就是槽位索引（静态 EXE 证据）**：impl 更新 `0xa9adc0` 用 `[entry+0x10]` 的 index 直接索引 descriptor 数组，取址处**未见越界检查**。别把 `FeedbackDescriptors` 当无序集合重排；删项/加第 6 项/交换项都先备份、做只改一项的实验（T-FTM-02/03、T-FBL-07）。
6. **列表元素强类型**：RTTI 是 `evector<refptr<TFeedbackLabelDescriptor>>`，helper `0xa950a0`；元素必须全是 `TFeedbackLabelDescriptor`。不要塞 `TTextStyle`/`TGfxDescriptor`/数字。List 不是 MapList，没有 key。
7. **共享面在 descriptor 下游**（不是本类自身）：本类入边 1；5 个 descriptor 各入边 1（全来自本 List）；但它们的下游 `#113598`（7 入边）、`#113607`（5 入边）、TRAN[61]（13 次）、TRAN[204]（5 次）是共享的；5 个 `TTextStyle` 才是各槽独享（入边 1）。改共享件前先 clone。
8. **别和同名/近名类混**：`TFeedbackTextManager` #115033（本类，槽位表）≠ `TFeedbackLabelDescriptor`（#113608 等 5 个槽位样式，11 属性）≠ `TCurrentSelectionFeedbackManager` #115034 / `TCurrentProductionFeedbackManager` #115035（准星/视线/路径箭头，3 属性）≠ `TUIWargame2TacticalShootingFeedbacksResource` #115040 ≠ `TFeedbackTextManagerImpl`（仅 EXE，不在 NDF 375 类）≠ `TTacticalShootingFeedbacksResource`（仅 EXE RTTI）。本类与 #115034/#115035 没有对象引用/共享。
9. **`TFeedbackTextManagerImpl` 不是 NDF 类**：它在 EXE RTTI 里（`TFeedbackTextManagerImpl@IA@Eugen`），NDF 375 类没有；不要尝试往 NDF 加这个类或它的字段（`+0x14` 数组、`+0x24` 队列等是运行时状态）。NDF 只写 `FeedbackDescriptors` 一个属性。
10. **不要混 `#115030.FeedbackTextManager` 与 `FeedbackDescriptors`**：前者是 ObjectReference（1 条边），后者是本类的 List[5]（5 条边）；也不要因为 `#115030` 的 17 字段里还有 Selection/ProductionFeedbackManager 就以为它们同源——三条独立链。
11. **clone 单位不会复制本类**：全局 UI 单例 + TWorldInterface 是唯一路径（`core/deep_clone.py` 的 `CLONE_CLASSES` 不含本类）；没有数据面证据支持单位/阵营级浮字覆盖。
12. **数据范围**：本轮只全量扫 `data/ndf/everything.ndfbin`（恰 1 个）；其它 ndfbin（UI/场景/补丁）是否还有实例未扫。
13. **5 是否固定、是否 5 槽都用、index→事件/文案映射都未证**：不要凭「idx0=击杀、idx2=压制」之类猜测改语义；先做 T-FBL-01 / T-FTM-05。
14. **schema_reference 的 meaning「反馈描述符（直译）」是 auto 直译**，不是语义证据；旧浅层 `00-overview.md` / `03-visual.md` 对 Feedback 0 命中，社区参数文档也无本类资料。
15. **屏幕反馈浮字 ≠ 3D 浮动标签**：`TFeedbackLabelDescriptor` 不是 `TGfxDescriptor` 派生，也不在 `TWorldInterface` 的 Gfx… 字段下；`#113607 LabelReferentiel` 与城市/调试标签只是同类型对象的复用，别拿单位/3D 标签的思路改。

## 8. 实验规格（tests，全部 `not_run`；由 lead 统一测试通道执行）

| id | 状态 | 内容 | 判读 |
|---|---|---|---|
| **T-FTM-01** | not_run | 入口指针是否权威/manager 能否克隆：备份。clone #115033→M2（List 先保持原 5 个）；clone #113608→D0' 并 clone TTextStyle #113609→T0'，把 T0' ColorUp/ColorBottom 改成高对比纯色（如 (255,0,255,255)），M2.FeedbackDescriptors[0]→D0'；只改 `#115030.FeedbackTextManager`→M2（#115033 不动）。进游戏触发多种反馈浮字。对照臂：只改 `#115033.FeedbackDescriptors[0]`→D0'（#115030 不动）。 | 只改 #115030 指针也出现品红 idx0 浮字 → 引擎经 TWorldInterface 指针取 manager、克隆可行；必须改 #115033 才生效 → 运行时按固定实例/缓存 #115033，入口改指无效（对照臂应可见，用于排除 D0' 不可见）。 |
| **T-FTM-02** | not_run | 交换 `#115033.FeedbackDescriptors` 的第 0、1 项指针（#113608↔#113611 对调，对象不动）；进游戏触发多种反馈浮字，看 idx0/idx1 的样式/时长是否随 index 改名。 | 若文字仍由原事件触发但外观/时长换成另一槽 → 引擎按下标取（与 EXE 0xa9adc0 的 index 索引一致），顺序敏感；若完全不变 → 运行时按对象 id/缓存绑定。 |
| **T-FTM-03** | not_run | 列表长度/边界（各臂单独备份）：(A) 删除末项 #113617（List[4]）；(B) 删除第 0 项 #113608（后面前移）；(C) clone #113608→D6' 追加为第 6 项。分别进战术战斗并尽量触发各类浮字，观察崩溃/缺失/错位。 | 删项后跑到某事件时才崩溃/丢失、或渲染少一条 → 长度与运行时 index 有关；若完全无影响 → 运行时只取前 5 或另有副本。结合 EXE：0xa9adc0 取址前未见 index<count 检查。 |
| **T-FTM-04** | not_run | 空列表/缺属性：(a) clone #115033→M3 且 M3.FeedbackDescriptors=[]；(b) 删除 M3.FeedbackDescriptors 属性；(c) 把 [0] 换成另一类对象（若编辑器/schema 允许，如 TTextStyle #113609）。每次 `#115030.FeedbackTextManager`→M3，启动并触发浮字。 | 加载即崩/报错 → 强依赖；能进战斗但无浮字 → 有容错；编辑器拒绝 (c) → schema 约束成立；若能进且触发即崩 → 印证运行时按 vtable+0x28 假定 TFeedbackLabelDescriptor。 |
| **T-FTM-05** | not_run | index→事件/文案映射（全 5 色法）：把 5 个 TTextStyle 分别改成 5 种高辨识度颜色（先注意 idx0/2/4 的 UseInputColor=True 可能覆盖 TextStyle 色，必要时改 False 或同时改标记色）；进游戏逐一触发受击/命中/击杀/压制/无法开火/补给等，录像记录每条浮字的颜色与事件。 | 某色固定随某类事件 → 得该 index 的事件；5 色全出现 → 5 槽都启用；不足 → 部分槽位未用或触发未覆盖。与 T-FBL-01 互补。 |

## 9. 未知项（open questions）

- **index→事件/文案映射**：对象里没有文案名/枚举/LocalisationHash；静态 tick 只看到 index 来自运行时条目 `[entry+0x10]`，看不到事件→index 映射（T-FTM-05 / T-FBL-01）。
- **运行时请求条目**（impl `+0x24`，0x18 字节/条；`+0x10` index、`+0x14` byte）由谁写入、哪些事件下写入？`0xa9adc0` 没有直接 xref（纯虚调用），调用者/频率未追。
- **impl 懒构造的调用者**：唯一直接 call 在 `0xbbab39`（`0xbbaa70` 内），`ecx=[esi+0x5c]`；`esi` 所属的运行时类/字段未识别，不能 100% 把 `[esi+0x5c]` 钉到 NDF #115033。引擎是按 `TWorldInterface.FeedbackTextManager` 指针取 manager，还是按固定对象/类缓存？（T-FTM-01）
- **`TFeedbackTextManagerImpl` 的完整职责/生命周期**：它为 `TSynchronisationItem3D` 派生；是否注册进同步队列、何时 update（0xa9adc0）/清理（0xa9b1d0）、`0xa9b300` 创建的 `[0x2036898]` 全局对象是不是事件派发器，均未确认。
- **为什么是 5 个槽位**？idx0 灰 14px/AllowSmallFont；idx1 蓝→青 18px；idx2/4 灰渐变（18/16px、UseInputColor 组合不同）；idx3 白/无 Stroke/FadeIn 0.5——是类别差异、历史遗留还是占位？5 是否固定长度？5 槽是否全被用到？
- **长度/索引边界**：0xa9adc0 取 index 前后未见边界检查；删项、加第 6 项、重排的行为未知（T-FTM-02/03）。
- **slot11 的 simple 工厂**（`0xe3b890` → `TSimpleFeedbackLabelInstance`）调用点未定位；哪些槽/何时走 simple（只读 InitialOffset，一个绘制字节固定 0xFF）？
- **top 与查找**：TFeedbackTextManager 自己 top=True 却有 1 条入边；对象查找按指针/class 首个/缓存 id 未证。
- **impl 的字段/行为**：vtable 7 项只有 `0xa9adc0`/`0xa9b1d0` 被初步解读；它复制了 descriptor 数组（构造时），后续修改 manager 是否会生效未知。
- **文字字符串来源**：本类与 5 个 descriptor 都没有字符串/本地化字段；是运行时消息 token、.dic hash 还是硬编码？`UseInputColor` 的输入颜色由谁传入？
- **与 selection/production feedback 的代码级共用**：数据面 0 引用；是否共享 HUD 渲染器未知。
- **其它 ndfbin** 是否还有实例/第二个 manager？只扫了 everything.ndfbin。
- **编辑器实践**：`data/editor/project.json` 不收录 #115033；clone manager/替换元素时 TOPO/top 标记、对象 id 迭代如何维护，未测。
- **实际可见颜色**：idx0/2/4 的 `UseInputColor=True` 可能覆盖 TextStyle 颜色；T-FBL-04 未跑；5 个槽位是否按样式表显示未完全证。
- **时间/进程**：0xa9adc0 的 `call 0x58bdd0` 取的是什么时间？TotalTime 单位与插值算法前档未穷尽。

## 10. 来源与复核

| 来源 | 用途 |
|---|---|
| `docs/modules/DEEP_PLAN.md` §2 / §3 | 深度档案字段规格、只读规则 |
| `data/reports/schema_reference.json` L25023–25035、L24788–24795、L22763 起 | 本类 objects=1/1 prop、唯一入边、label descriptor 条目 |
| `docs/UNIT_SCHEMA.md` L588、L591 | 类-属性汇总行 |
| `data/schema/unit_schema/class_schema_all.json` | TFeedbackTextManager objects 1 / property_count 1 / FeedbackDescriptors List occurrences 1 |
| `archive/shelved/bigmek_data/schema/component_audit.json` L6962 起 / L47315 起；`class_schema_all.json` L3666 起 | 旧审计（只有 count/sample_id/prop 名，未翻译、无语义） |
| `docs/modules/deep/TFeedbackLabelDescriptor.json` / `.md` | 5 槽 11 字段全值、TextStyle/ParagraphStyle/Referentiel、EXE descriptor vtable |
| `docs/modules/deep/TTextStyle.md` L237–250、L354–366；`TParagraphStyle.md` L145、L274–282；`TModernWarfareLabelTransformation.md` L43–44、L166、L177、L218；`TDebugLabelDescriptor.md` L360 | 下游值/共享/易混说明 |
| `docs/modules/deep/TCurrentSelectionFeedbackManager.*`、`TCurrentProductionFeedbackManager.*` | 同名 Feedback 家族对照（无对象引用） |
| `docs/NDF_DATA_GRAMMAR.md` §1（List/ObjectReference/严格 schema/稀疏实例/TOPO） | NDF 类型与稀疏实例约定 |
| `docs/modules/00-overview.md`、`03-visual.md`、`docs/UNIT_AUTHORING_GUIDE.md` | grep Feedback 0 命中（旧浅层无资料） |
| `archive/shelved/reverse_engineering/re_rtti.txt` L6945–6950、L6963、L6973、L6978、L7948–7951、L7999、L10061–10063 | RTTI 名与 property traits |
| `archive/shelved/reverse_engineering/re_xrefs.pkl` | VA xref（工厂/字段名/impl 构造等） |
| `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`，30,103,040 B） | 只读 pefile/capstone：vtable、字段注册、ctor、impl 构造/update（地址见 JSON `exe_evidence`） |
| `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md`（13 个文件通读） | grep `Feedback` 0 命中 |
| `archive/research/rd_mod-src/development/docs/**` | grep `TFeedbackTextManager` / `FeedbackDescriptors` / `FeedbackText` 均 0 命中 |
| Web（2026-12-22） | `web_search` `"TFeedbackTextManager" "Wargame"`、`"FeedbackDescriptors" "TFeedbackLabelDescriptor"`、`"TFeedbackTextManagerImpl"`：无字段级命中（仅通用 WGRD 页面），未采信 |
| `%TEMP%\ftm_data.py`、`ftm_exe1..6.py` | 本轮只读复核脚本（未入库、未改其它文件；数据重算 + EXE 反汇编） |

**复核数字**：用 `core/ndf.py` 读 `data/ndf/everything.ndfbin`：类 `TFeedbackTextManager` → 1 个对象 `#115033` → 唯一 prop `FeedbackDescriptors`（prop_id 1658）→ List[5] → 逐项取 ObjectReference 目标即 `#113608, #113611, #113613, #113615, #113617`；全库入边扫描（含 List/MapList/Map）只有 `TWorldInterface #115030.FeedbackTextManager`（prop_id 1649）一条。EXE 地址均为 `data/orig/WarGame3.exe.orig` 的 VA，只读、未运行、未改。
