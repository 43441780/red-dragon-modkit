# TLabelManager · 标签管理器（深度档案）

> 状态 **needs_test** ｜ 置信度 **确定**（结构/数量/全部取值/入边共享 + EXE 的 RTTI、类工厂、构造器、字段注册、vtable、标签注册/清理/排序/逐标签 update 调用链都已只读复算；各排序模式的实际视觉表现、相机向量语义、克隆管理器的初始化未实机）
> 作者 `deep-labelmanager` ｜ 更新 2026-12-22
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level / 30,362 字符串 / 16,219 TRAN）＋ `data/reports/schema_reference.json` ＋ `data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`；imagebase `0x400000`）只读静态分析。
> 机器可读版：[`data/modules/deep/TLabelManager.json`](../../../data/modules/deep/TLabelManager.json)
> **未启动游戏、未改 NDF、未改 EXE。** 复算脚本为 `%TEMP%\tlm_*.py`；只写了本档案与同名 JSON。

---

## 0. 一句话 + 速览

**TLabelManager 是旧 TText3D 地图标签系统（城市名 ×2 套风格 + 山名 ×1）共用的全局单例管理器**：全库只有 `#113595` 一个实例，只有 3 个属性——`SceneForCallbacks=TRAN[1] M3D`、`Camera=TRAN[3] DefaultWorld`、`SortLabelsMode=1`。它实现 `IExecutor`，持有所有 `TDeprecatedLabelInstance` 的数组；每回调先清掉不活跃标签，再按 `SortLabelsMode` 计算排序键并**降序**排序，最后逐个调用标签的 `update`。它不画字、不管字体、不管淡出阈值，也没有任何 ObjectReference 子对象。

| 问题 | 结论 |
|---|---|
| 它是什么 | 3D 地图标签（2 套城市 + 山）共用的**全局标签管理器**：维护标签列表、清理、排序、逐标签 update |
| 实例 / 声明属性 | **1**（#113595） / **3**（prop id 1472–1474） |
| 填充 | **3/3 = 100%**（每字段 1/1） |
| 名字 / 顶层 | `ClassNameForDebug` 缺省、`_ShortDatabaseName` 缺省；`top=True` |
| 谁引用它 | **3 条 ObjectReference 入边**：#113594、#113600（`TCityLabelDescriptor`）、#113604（`TMountainLabelDescriptor`） |
| 它引用谁 | **0 个 ObjectReference**；只消费 2 个 TRAN 值（1= `M3D`、3= `DefaultWorld`）+ 1 个 Int32 |
| 全对象闭包 | 只有自身：**1 对象 / 0 条 OR 边** |
| 共享 | 被 3 个描述符共享；TRAN token 也共享：`M3D` 全库 11 次使用、`DefaultWorld` 全库 114 次使用 |
| 单位可达 | **不在** `Unit_T34_85M #19914` 的 295 对象前向闭包（420 条 OR 边）里，交集 0 |
| 引擎怎么用它 | label 构造时注册进管理器数组；管理器副 vtable[0] `0xe630c0` = 清理(`0xe65fc0`) → 算分/排序(`0xe60a40`) → 逐标签 `call vtable[3]`（`TCityLabelInstance` = `0xdee630` update） |
| 最大坑 | 三套标签共用一个管理器；`SortLabelsMode` 不是 bool（0=不排序，1=相机向量点积，2=XY 平方距离，3=XYZ 平方距离）；`TLabelManager.Camera` 只用于排序，淡出阈值用的是各描述符自己的 `Camera` |

---

## 1. 它做什么 / 不是什么

### 1.1 在 3D 标签系统中的位置

`TLabelManager` 属于旧的 `TText3DDescriptorAbstract` / `TDeprecatedLabelInstance` 那条 3D 地图标签线（类名里的 `Deprecated` 是引擎自带的）。

| 角色 | 数据对象 | 说明 |
|---|---|---|
| 风格描述符 | `TCityLabelDescriptor` #113594、#113600；`TMountainLabelDescriptor` #113604 | 9 / 9 / 13 个字段；都有 `LabelManager → #113595` |
| **标签管理器** | **`TLabelManager` #113595（本类，唯一）** | 3 个字段；维护标签数组、排序、驱动 update |
| 绘制器 | `TLabelDrawer` #113596（唯一） | 2 字段；`RenderLayersManager → #113599` |
| 渲染层管理器 | `TLabelRenderLayersManager` #113599（唯一） | 2 字段：`RenderLayerArray=TRAN[201]`、`Camera=TRAN[3]` |
| 标签实例（运行时） | `TCityLabelInstance`（vtable `0x19d2fc8`，2 个城市描述符各造一个）；`TMountainLabelInstance`（vtable `0x19dfbbc`）；`TArmyLabelInstance`（vtable `0x19d14bc`，数据中无对应描述符） | 都继承 `TText3DInstanceAbstract → TDeprecatedLabelInstance`；构造时把 manager 存到 label+0x14 并注册进 manager 的数组 |

数据上的引用图：

```text
TCityLabelDescriptor #113594 (top=True, 0 入边)        TCityLabelDescriptor #113600 (top=True, 0 入边)
 ├─ LabelManager    → TLabelManager #113595 ───────────────────────────── 共用（3 入边，含山 #113604）
 ├─ LabelDrawer     → TLabelDrawer #113596 ────────────────────────────── 共用（3 入边，含山 #113604）
 ├─ LabelReferentiel→ TLabelTransformationComposition #113590 …            （见 TCityLabelDescriptor 档案）
 └─ …（TextStyle / ParagraphStyle / TextTypeface / Camera / FadeTime / MaxDistance）

TMountainLabelDescriptor #113604 (top=True, 0 入边)
 └─ LabelManager    → TLabelManager #113595

TLabelManager #113595 (top=True, 唯一)
 ├─ SceneForCallbacks = TRAN[1] M3D                 （场景执行器注册句柄）
 ├─ Camera            = TRAN[3] DefaultWorld        （排序用相机）
 └─ SortLabelsMode    = 1                            （排序模式 Int32）
      （0 个 ObjectReference 子对象 —— 叶子）
```

运行时（EXE 静态）：谁连到谁

```text
TCityLabelDescriptor.LabelManager (&desc+0x0c)
        │  vtable[10] 0xdedcc0 → TCityLabelInstance ctor 0xdecba0
        ▼
0xdecbcd  call 0xe5e7e0(manager 指针)  → label+0x14 = manager
0xdecce1  push 1; call 0xe660e0        → manager+0x20[manager+0x24++] = label（SetActive）
        ▼
TLabelManager（IExecutor，this+0xc）
  主 vtable[7] 0xe62c20 → 场景([this+0x28])+0x38 容器 ← 0x584ed0(this+0xc)
  副 vtable[0] 0xe630c0 → 0xe65fc0 清理 → 0xe60a40 排序 → 逐 label call vtable[3]
        ▼
TCityLabelInstance vtable[3] = 0xdee630（update）；vtable[1]=0x671b00（读 active 位 label+0x18）
```

### 1.2 不是什么（容易混淆的邻居）

| 对象/类 | 关系 |
|---|---|
| **单位模块 / `TUnite*` / `Modules`** | 完全无关。`Unit_T34_85M #19914` 的 295 对象闭包 ∩ `#113595` = 0；全库没有 unit/module/depiction 引用它。 |
| **`TWargameLabelModuleDescriptor`** | **不是**本类。2,196 个实例、15 个字段（ControllerName / DisplayDescriptor / CompanyName / HintToken / RTSTexture 等），是单位 UI 标签/牌组的模块，用途无关。 |
| **`TLabelDrawer` #113596 / `TLabelRenderLayersManager` #113599** | 同族的绘制/渲染层管理器，各只有 1 个 top 实例；和 `TLabelManager` 一样是描述符上的**同级字段**，彼此没有引用关系。本类不画字。 |
| **`TFeedbackLabelDescriptor`（5）/ `TDebugLabelDescriptor`（4）/ `TRuseChronoLabelDescriptor`（4）** | 另 3D 标签族：**都没有 `LabelManager` 字段**，不走本管理器（反馈/调试用 `TModernWarfareLabelTransformation` 等）。 |
| **`TLabelTransformationComposition` / `TLabelTransform*`** | 标签参照系/变换管线，挂在描述符的 `LabelReferentiel` 上；与本类无直接引用。 |
| **`TLabelInstance`（vtable 0x19dd960）** | 另一个 UI 标签类（`TUIComponent` 系）；与 `TDeprecatedLabelInstance`（本管理器持有的旧 3D 标签实例）不是同一个。 |
| **文本/字体/透明度** | 全部在 `TTextStyle` / `TTypeface`(TRAN) / `TParagraphStyle` / 描述符字段里；本类 3 个字段没有任何字符串、颜色、坐标。 |

---

## 2. 数据画像

### 2.1 类声明

- 类索引 **256**（0-based；`TCityLabelDescriptor`=255，`TMountainLabelDescriptor`=259）。**1 个实例**、0 个 `ClassNameForDebug`、0 个 `_ShortDatabaseName`、**1/1 top-level**。
- **3 个声明属性**（按 NDF 声明顺序；schema_reference 是按字母序排的）：

| # | prop id | 属性 | NDF 类型 | 填充 | 全部值 |
|---:|---:|---|---|---|---|
| 1 | 1472 | `SceneForCallbacks` | TransTableReference | 1/1 | `TRAN[1] M3D` |
| 2 | 1473 | `Camera` | TransTableReference | 1/1 | `TRAN[3] DefaultWorld` |
| 3 | 1474 | `SortLabelsMode` | Int32 | 1/1 | `1` |

- 唯一对象 **恰好 3 个属性**、无缺省、无越界属性 → 合计 **3/3 次使用**；与 `schema_reference.json` 的 `objects=1`、每属性 `used=1,total=1,fill=1.0` 完全一致（samples：`TRAN DefaultWorld`、`TRAN M3D`、`1`）。
- `docs/UNIT_SCHEMA.md` L560 的浅层行 `| TLabelManager | 1 | 3 | Camera, SceneForCallbacks, SortLabelsMode |` 只是 key 字段缩写；声明是这 3 个（顺序不同）。

### 2.2 唯一实例全值（#113595）

| 字段 | 值 | 备注 |
|---|---|---|
| class / top / props | TLabelManager / **top=True** / 3 | `ClassNameForDebug`、`_ShortDatabaseName` 缺省 |
| SceneForCallbacks | **TRAN[1] M3D** | 全库 9 个 SceneForCallbacks 值都相同 |
| Camera | **TRAN[3] DefaultWorld** | 全库 114 个 Camera 字段都相同 |
| SortLabelsMode | **1** | 全库仅此 1 个 SortLabelsMode 字段 |

对象 id 处于标签数据簇：top 顺序里相邻的是 `113590, 113594, 113595, 113596, 113599, 113600`（top 顺序索引 23991 / 30258）。对象没有名字 → 对象页标题只能显示类名 + id。

### 2.3 入边 / 出边 / 闭包

**入边恰 3 条**（对 126,019 个对象的所有属性值递归扫 `ObjectReference` / `List` / `MapList` / `Map`）：

| 来源 | 类 | 属性 | prop id | 入边位置 |
|---:|---|---|---:|---|
| #113594 | TCityLabelDescriptor | LabelManager | 1463 | 直接字段 |
| #113600 | TCityLabelDescriptor | LabelManager | 1463 | 直接字段 |
| #113604 | TMountainLabelDescriptor | LabelManager | 1480 | 直接字段 |

> `LabelManager` 这个属性名只在 `TCityLabelDescriptor`（1463）与 `TMountainLabelDescriptor`（1480）声明；二者所有实例都指向 #113595。没有 List/Map 容器持有 #113595。

**出边：0 个 ObjectReference。** 3 个字段全是值（2 个 TRAN 下标、1 个 Int32）；ObjectReference 闭包只有自身（1 对象 / 0 边）。也就是说对象页上本类**没有可点进去的子对象**。

- **不在 T-34**：`Unit_T34_85M #19914` 前向闭包 = **295 对象 / 420 条 OR 边**；与 #113595 交集 0。

### 2.4 共享与 TRAN token

| 对象/值 | 全库使用 | 说明 |
|---|---|---|
| `#113595` 本身 | **3 条入边** | #113594、#113600、#113604 共用。改它 = 同时改 2 套城市标签 + 山标签 |
| `TRAN[1] M3D` | **11 次** | 9× `SceneForCallbacks`（`TMetaCircleDrawer`×7、`TNewObjectiveManager #113511`、`TLabelManager #113595`）＋ 2× `TGFxInstanceDirectRenderHandler.Scene`（#18548、#115099） |
| `TRAN[3] DefaultWorld` | **114 次** | 全是 `Camera` 属性（24 个类）：`TDepictionMissileSelector` 55、`TCosmeticSkeletalAnimationOperatorDesc` 27、`TMetaCircleDrawer` 7、`TModernWarfareLabelTransformation` 4、`TCityLabelDescriptor` 2、`TLabelManager` 1 …；**没有任何第二种 Camera token 样本** |
| `SortLabelsMode` | 1 次 | 全库唯一 |

**改前先 clone 的提醒**：本类自身是共享对象；想只让一套标签变，先把 `#113595` clone 成新对象，再把目标描述符的 `LabelManager` 重指新对象（能否生效见 T-LABELMGR-03 / 第 7 节）。

### 2.5 近亲对比（只列与本类相关的）

| 类 | 实例 | 字段数 | 有 LabelManager? | 备注 |
|---|---:|---:|---|---|
| **TLabelManager** | 1 | 3 | —（本类） | SceneForCallbacks / Camera / SortLabelsMode |
| TLabelDrawer | 1 | 2 | 否（被描述符同时引用） | RenderLayersManager→#113599；ShaderDescriptorTextureColorOverlay=TRAN[200] |
| TLabelRenderLayersManager | 1 | 2 | 否 | RenderLayerArray=TRAN[201]；Camera=TRAN[3] |
| TCityLabelDescriptor | 2 | 9 | 是 | #113594/#113600 → #113595 |
| TMountainLabelDescriptor | 1 | 13 | 是 | #113604 → #113595 |
| TFeedbackLabelDescriptor | 5 | 11 | 否 | 现代变换走 TModernWarfareLabelTransformation #113607 |
| TDebugLabelDescriptor | 4 | 10 | 否 | top=False；Typeface 等 |
| TRuseChronoLabelDescriptor | 4 | 12 | 否 | 计时标签；FadeDuration |
| TWargameLabelModuleDescriptor | 2,196 | 15 | 否 | 单位 UI 标签模块，完全无关 |

---

## 3. 声明字段逐项（全部 3 个）

> 类型以 NDF/schema 为准；native 偏移来自 EXE 字段注册 `0xe656a0`。“典型值”只列本类唯一实例。

### 3.1 `SceneForCallbacks`（TransTableReference；pid 1472；1/1；native +0x28）

- **含义**：回调场景（schema_reference 中文释义“回调场景”是 auto-exact；字段名 + 代码都指向“场景执行器注册句柄”）。
- **运行时读取/写入**：
  - `0xe62c20`（主 vtable[7] 的覆写，先 `call 0x55d190` 基类）：`mov ecx,[esi+0x28]` → `add ecx,0x38` → `lea eax,[esi+0xc]`（IExecutor 子对象）→ `push` → `call 0x584ed0`（把执行器塞进场景 +0x38 的容器）→ `mov byte [esi+0x30],1`（隐藏“已注册”位）。
  - 析构 `0xe5eb90`：`cmp byte [esi+0x30],0`，非 0 时 `mov ecx,[esi+0x28]; add ecx,0x38; push (esi+0xc); call 0x586790`（注销）。
- **典型值**：1/1 → **TRAN[1] M3D**。全库 9 个 `SceneForCallbacks` 全是它（`TMetaCircleDrawer`×7、`TNewObjectiveManager #113511`、本对象）；`TRAN[1]` 共 11 次使用（另 2 次是 `TGFxInstanceDirectRenderHandler.Scene`）。
- **改法/坑**：**不要当普通场景名去改**。它是把管理器的 IExecutor 注册进某场景回调容器的句柄；写成错误 token 可能导致注册失败（标签永不更新）、或加载崩溃。数据里没有第二种 `SceneForCallbacks` 值可对照。要隔离请 clone 管理器再重指目标描述符的 `LabelManager`。**写 TRAN 下标（`TRAN[1]`），不要写 `#1`。**

### 3.2 `Camera`（TransTableReference；pid 1473；1/1；native +0x2c）

- **含义**：**排序用相机**（schema_reference 释义“摄像机引用”）。只在 `0xe60a40` 的排序函数里被读：模式 2/3 读 `[cam+0x188]/[+0x18c]/[+0x190]` 当相机位置；模式 1 另读 `[cam+0x194]/[+0x198]/[+0x19c]` 的 3 个 float 组成向量做点积。
- **重要区分**：`TCityLabelDescriptor.Camera`（native +0x24）是决定 `MaxDistance` 淡出的相机；`TLabelManager.Camera`（native +0x2c）只是排序取景。两者数据里恰好都是 `TRAN[3] DefaultWorld`，但用途不同、改一个不影响另一个。
- **典型值**：1/1 → **TRAN[3] DefaultWorld**。全库 114 个 `Camera` 属性（24 个类）**全部**是 `TRAN[3] DefaultWorld`；没有第二种值。
- **改法/坑**：全库没有可对照的第二个 Camera token；改它不会改变淡出阈值，只会改变排序时取的相机位置/朝向。无已验证替代值前保持 `TRAN[3]`。**写 TRAN 下标，不要写对象 id。**

### 3.3 `SortLabelsMode`（Int32；pid 1474；1/1；native +0x34）

- **含义**：标签排序模式。`0xe60a40` 开头 `mov eax,[ecx+0x34]` 后按值分派（不是 bool，也没有枚举名）：

| 值 | `0xe60a40` 分派 | 每 label 存到 `[label+0x60]` 的分数 | 说明 |
|---:|---|---|---|
| **0** | `0xe60a8b test eax,eax; je 0xe60d4c` | 不算分、**不排序**，直接返回 | 列表按 label 注册/构造顺序 |
| **1**（数据值） | `0xe60bb6` | **dot(labelPos − camPos, cam[0x194..0x19c])** | 相机向量上的投影（推测为沿视线深度）；对同一相机是常数项也不影响次序 |
| **2** | `0xe60b30` | `dx² + dy²`（`shufps 0x4` 清零 z） | 只看 XY 平面距离 |
| **3** | `0xe60ab1` | `dx² + dy² + dz²`（相机位置第 4 分量为 1.0） | XYZ 欧氏平方 |
| ≥4 / 负 | `0xe60c58` | 跳过算分，**仍排序** | 用 `[label+0x60]` 的旧值/初值（新建 label 时 0）→ 行为未定义 |

- **排序方向**：比较器 `0xe60a20` = `comiss [a+0x60],[b+0x60]; seta al` → `a.score > b.score`；`0xe5d920`（≤0x20 个，插入排序）在比较为真时把当前元素向前搬 → 最终 **分数大者在前（降序）**。若模式 1 的点积是前向深度（值大=远），就是“远→近”先画、近的后画。>0x20 个走 `0xe5e220`（同一比较器，临时缓冲）。
- **典型值**：**1/1 → 1**。全库仅此 1 个字段；0/2/3 只在代码分支里出现，无数据样本。
- **改法/坑**：先备份再改。`1→0` 看重叠标签覆盖次序/闪烁是否变；`1→2/3` 比较山名（z 高）与城名在斜视角下的先后；**不要写 4+/负数**（仍会排序，键是旧/初值）。本字段同样被 2 城市 + 山共享，改了会一起变。

---

## 4. 运行时证据（`WarGame3.exe.orig` 只读静态）

> 本节地址均为 **VA**（imagebase `0x400000`）；由 pefile + capstone 只读反汇编，未运行、未 patch。

### 4.1 RTTI / 类工厂 / 构造器 / 字段注册

- **类名字符串** `TLabelManager` @ `0x19ddd84`（`0xe61153 push 0x19ddd84`）。
- **类工厂 `0xe610f0`**：`push 0xac / push 1 / call 0x529250` 分配 0xac 字节的类描述对象 → `push 0`、`push 0x38`（**对象大小 56 B**）、`push 0x19ddd84`（类名）、`push 0xe638d0`（构造器）、`push [0x2011cd4]`（TBaseClass 类描述符）、`call 0x54f140` → 结果存 **[0x2053e60]**。`0x2053e60` 的 8 处代码 xref：getter `0xdd2841`、删除 thunk `0xe5edf7`、析构 `0xe5f987`、工厂 `0xe61122/0xe6116b/0xe61181`、构造器 `0xe638f7`、字段注册 `0xe656a3`。
- **构造器 `0xe638d0`**：`call 0x556f90` 分配 0x38 → `call 0x54ec90`（基类构造）→ `lea ecx,[edi+0xc]; call 0x5821e0`（IExecutor 子对象构造）→ `[edi]=0x19dd9c0`（主 vtable）、`[edi+0xc]=0x19dd9ec`（副 vtable）→ 清零 `+0x18/+0x20/+0x24/+0x28/+0x2c`、byte `+0x30`、`+0x34`。**+0x30 是隐藏的“已注册”bool，不在 NDF**。
- **字段注册 `0xe656a0`**（`esi = [0x2053e60]`）：
  - `push 0x28; push 0; push 0x196d01c("SceneForCallbacks"); call 0x722af0; push eax; call 0x5658a0`
  - `push 0x2c; push 0; push 0x193b5cc("Camera"); call 0x6e7ec0; push eax; call 0x5658a0`
  - `push 0x34; push 0; push 0x19ddd94("SortLabelsMode"); call 0x544760; push eax; call 0x5658a0`
  - 偏移 0x28 / 0x2c / 0x34 与 NDF 三字段一一对应（0x544760 与 TParagraphStyle 的 int 字段同一 helper）；**没有第 4 个注册字段**。
- **RTTI**：TD `0x1f23dbc`；主 COL `0x1be9388`、副 COL `0x1be93ec`（offset 0xc）；CHD `0x1be939c`；**基类 8 项**：`TLabelManager → TBaseClass → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable → TClassWithVirtualDestructor → IExecutor`（IExecutor mdisp **0xc**）。
- **主 vtable `0x19dd9c0`（10 项）**：`[0]0xe5f950 [1]0x5690b0 [2]0xdd2840 [3]0x557690 [4]0x55ab50 [5]0x55ac80 [6]0x530b30 [7]0xe62c20 [8]0x55d5d0 [9]0x563b90`。`[2]` 是类描述符 getter（`mov eax,[0x2053e60]; ret`）；`[7]` 是 `0xe62c20` 覆写（见下）。vtable 之后紧跟副 vtable 的 COL，**不能把后面的数据当方法**。
- **副 vtable `0x19dd9ec`（IExecutor 子对象，2 项）**：`[0]0xe630c0`（执行入口）、`[1]0xe5f3ef`（`sub ecx,0xc; jmp 0xe5f950` 析构 thunk）。

### 4.2 native 偏移 ↔ 3 个字段 ↔ 读取点

| native | 字段 | pid | 注册 helper | 名字串 VA | 运行时读取点 |
|---|---:|---:|---|---|---|
| 0x28 | SceneForCallbacks | 1472 | 0x722af0 | 0x196d01c | `0xe62c2c` 取 `[esi+0x28]+0x38` → `0x584ed0` 注册；`0xe5ebcd` 取同址 → `0x586790` 注销 |
| 0x2c | Camera | 1473 | 0x6e7ec0 | 0x193b5cc | `0xe60ab1/0xe60b30/0xe60bb6` 取 `[eax+0x188..0x190]`、`[eax+0x194..0x19c]` |
| 0x34 | SortLabelsMode | 1474 | 0x544760 | 0x19ddd94 | `0xe60a8b mov eax,[ecx+0x34]` → 0/1/2/3/其它分派 |

隐藏字段（**非 NDF，只在本轮反汇编里看到**）：`+0x30` byte 已注册标记；`+0x20` 标签数组数据指针；`+0x24` 计数；`+0x18` 容量（`0xe660e0` 里 `count == [manager+0x18]` 时 `lea ecx,[manager+0x14]` → `call 0x7aa100` 扩容）；`+0x14` 容器对象起点。

### 4.3 标签如何进列表、如何被清掉

- **构造注册**：`TCityLabelInstance` ctor `0xdecba0` 在 `0xdecbcd` 把 `&desc.LabelManager`（desc+0x0c 的槽）交给基类 `0xe5e7e0`；基类把真实 manager 指针写到 **label+0x14**（`0xe5e7f5 mov eax,[eax]; mov [ecx+0x14],eax`）。ctor 末尾 `0xdecce1 push 1; call 0xe660e0`。
- **`0xe660e0`（TDeprecatedLabelInstance::SetActive(bool)，推断名）**：若 `[label+0x18]`（active 位）变化，写入；若变为 true 且 `[label+0x19]==0`（未注册），则取 `[label+0x14]` 的 manager → 必要时扩容 → `[manager+0x20][[manager+0x24]] = label` → count+1 → `[label+0x19]=1`。同样被 `TMountainLabelInstance` 的 ctor（`0xe7cbb0`，基类调用 `0xe7cbdd`）等使用。
- **基类**：`0xe5e7e0` 还被 `TArmyLabelInstance` ctor（`0xdd3d20` → `0xdd3d4d`，vtable `0x19d14bc`）调用；但本 NDF **没有 TArmyLabelDescriptor / TArmy* 类对象**，属"代码在、数据未用"。
- **清理**：`0xe630c0` 先 call `0xe65fc0`（`0xe630e9`）；后者遍历 `[edi+0x20]`/`[edi+0x24]`，对每个 label 调 `vtable[1]`——`TCityLabelInstance` 的 vtable[1] = `0x671b00`（`mov al,[ecx+0x18]; ret`）→ 为 0 就 `[label+0x18]=0, [label+0x19]=0`，与末尾交换并减计数、减引用计数。
- **析构** `0xe5eb90`：重设主/副 vtable；`[this+0x30]!=0` → `0x586790` 注销；循环弹出标签数组并清零 label 的标志；释放 `+0x2c` 引用；`0xe5e9b0` 清理 label 侧的 manager 引用；`0x582840` 清理 IExecutor；`0x550380` 基类析构；deleting dtor `0xe5f950` 用 `push 0x38; call 0x4dc620` 释放。

### 4.4 副 vtable[0] `0xe630c0`：清理 → 排序 → 逐标签 update

1. `call 0xe65fc0` — 清掉 active 位为 0 的标签（见上）。
2. `call 0xe60a40` — 排序（见 4.5）。
3. 重新取 `[edi+0x20]/[edi+0x24]` 遍历：`ecx=[esi]; eax=[ecx]; call [eax+0xc]` → 调每个 label 的 **vtable[3]**。`TCityLabelInstance` 的 vtable[3] = `0xdee630`（update，见 TCityLabelDescriptor 档案 §4.4）。

→ 这解释了 `TLabelManager` 的真身：**标签列表的“更新/排序驱动者”**；字体、淡出等还是各 label 自己的 update 里用 descriptor 字段做的。

### 4.5 排序 `0xe60a40`（SortLabelsMode 的精确语义）

入口：`0xe60a40 push ...; mov ecx,this`；`0xe60a8b mov eax,[ecx+0x34]` 后：

```text
mode == 0                 → 0xe60d4c 早退（不算分、不排序）
mode == 1                 → 0xe60bb6
mode == 2                 → 0xe60b30
mode == 3                 → 0xe60ab1
mode >= 4（或负）         → 0xe60c58（跳过算分，仍排序）
```

- **标签位置**：每次取 `vtable[2]`（对 `TCityLabelInstance` = `0xddadd0`：`movups xmm0,[ecx+0x50]; movups [eax],xmm0` 拷贝 16 字节）→ 前 3 个 float 当 labelPos。
- **相机位置**：`[cam+0x188]` / `[+0x18c]` / `[+0x190]`（与 `TCityLabelDescriptor.update` 的相机位置完全同一读法）。
- **模式 1**：`movsd xmm2,[eax+0x194]` + `movss xmm1,[eax+0x19c]` 组成 `[0x194,0x198,0x19c,...]` 向量；`(pos − camPos)` 与它点积 → `movss [label+0x60]`（`0xe60c49`）。第 4 分量的常数项对同一相机不影响排序。**相机 +0x194..+0x19c 的语义未符号名**；`TModernWarfareLabelTransformation.apply 0xe6725d–0xe672c0` 同样把 `(stateTrans−camPos)` 与该向量点积、再 `maxss [cam+0x2dc]`，支持它是朝向/前向类向量。
- **模式 2**：相机位置向量 `[x,y,z,1.0]`（1.0 来自 `[0x19407b8]`）与 labelPos 相减，再 `xorps` + `shufps 0x4` → `[dx,dy,0,0]`，平方和 `dx²+dy²` 写 `[label+0x60]`（`0xe60ba8`）。
- **模式 3**：同上但保留 z：平方和 `dx²+dy²+dz²` 写 `[label+0x60]`（`0xe60b22`）。
- **排序**：
  - `count = [ecx+0x24]`、`array = [ecx+0x20]`。
  - `count > 0x20` → 用栈上 `0x400` 的临时缓冲（不够再 `call 0x5290b0` 堆分配）→ `call 0xe5e220`（大数组排序）。
  - `count <= 1` → 不排。
  - `2..0x20` → `call 0xe5d920`（插入排序，`0xe60c83`）。
  - 比较器 `0xe60a20`：`eax=arg1; ecx=[eax]; eax=arg2; ... movss xmm0,[ecx+0x60]; mov eax,[eax]; comiss xmm0,[eax+0x60]; seta al` → 当 `a.score > b.score` 时为 1。`0xe5d920` 在比较为真时回移插入 → **降序（大分数在前）**。
- **初始化值**：label 基类构造 `0xe5e7e0` 在 `0xe5e831` 置 `[ecx+0x60]=0`。
- **未证**：各模式的实际画面效果、序是否如“远→近”等；见 open questions / T-LABELMGR-01..04。

### 4.6 主 vtable[7] `0xe62c20` 与副 vtable[0] 的“未知调用时机”

- `0xe62c20` 是 TLabelManager 对基类槽位的覆写：`call 0x55d190`（基类仅 `or byte [ecx+8],1`）后，注册 IExecutor 到场景容器、`[this+0x30]=1`。同槽位在 `TCityLabelDescriptor` 上就是 `jmp 0x55d190`（无额外动作）→ 该槽像“加载完成/标志设置”钩子，**具体调用者未找到**。
- 副 vtable[0] `0xe630c0` 是 IExecutor 的执行入口（第 2 个槽位是析构 thunk）；**场景何时、以何频率调用它（每帧？每场景回调？）未符号化**。它的作用链（清理→排序→update）是静态确定的。

---

## 5. 怎么用 / 怎么改（对象页面式）

### 5.1 入口

- **不是 `/unit` 的模块表项**，不在 T-34 的 295 对象闭包里。按类名 `TLabelManager` 或 id **`#113595`** 在全局对象表/对象页查找。
- 对象页只有 3 个直属字段（全是值，没有可点进去的子对象）；它通常从 `TCityLabelDescriptor #113594/#113600` 或 `TMountainLabelDescriptor #113604` 的 `LabelManager` 链接点进来。
- 无名字 → 页面标题显示类名 + id。

### 5.2 建议改法（低风险 → 高风险）

1. **调全局标签排序行为（本类最直接的功能改法）**
   - 直接改 `#113595.SortLabelsMode`：`1 → 0`（不排序）/ `2`（XY 平方距离）/ `3`（XYZ 平方距离）；先备份。只影响排序，不影响字体/淡出。
2. **只隔离一套标签的排序**
   - clone `#113595` → `g_lm`；改 `g_lm.SortLabelsMode`；把目标描述符（如 `#113594`）的 `LabelManager` 重指 `g_lm`（另 2 个仍指 `#113595`）。
   - **风险**：`g_lm` 必须被引擎调用主 vtable[7] 才会注册到场景、被 label 注册进数组；克隆体是否会被加载器初始化未知（T-LABELMGR-03）。若标签消失/不更新，撤回。
3. **改字体/字号/颜色/淡出/相机阈值**：不是改本类，去改描述符的 `TextStyle`、`TextTypeface`、`FadeTime`、`MaxDistance`、`Camera`（见 [`TCityLabelDescriptor.md`](TCityLabelDescriptor.md)）。
4. **不要改 `SceneForCallbacks`**：它是场景执行器注册句柄；全库只有 `TRAN[1] M3D` 一个有效值样本。要试只在克隆体上试（T-LABELMGR-05）。
5. **不要改 `Camera`**：全库 114 个 Camera 字段全是 `TRAN[3] DefaultWorld`，没有第二个样本；它只影响排序，不影响淡出（T-LABELMGR-06 可探索）。

### 5.3 不应做的事

- **不要**为「只影响城市标签」直接原地改 `#113595` 的任意字段：它是 `#113594/#113600/#113604` 三者共享。
- **不要**把 `SortLabelsMode` 当 bool/写 0/1 以外的“想当然”值：0/1/2/3 有明确代码分支，≥4/负是未定义路径（仍排序）。
- **不要**在 `TLabelManager` 上加 `LabelDrawer`/`LabelReferentiel`/`TextStyle`/`Transformations` 等字段：严格 schema 只允许 3 个；视觉字段在描述符/子对象上。
- **不要**把 `SceneForCallbacks`/`Camera` 写成对象 id（`#1`/`#3`）：它们是 `TransTableReference`，应写 `TRAN[下标]`。
- **不要**为了“远→近/近→远”就断定排序方向：比较器是 `a.score > b.score`，降序；但 score 的符号/坐标约定未实机（T-LABELMGR-01/02）。

### 5.4 写回/字段语法提醒（来自 NDF_DATA_GRAMMAR）

- `TransTableReference`：写 TRAN 下标（`TRAN[1] M3D`、`TRAN[3] DefaultWorld`）；不要写 `@id`。
- `Int32`：写整数（`SortLabelsMode 1`）。
- 严格 schema：类只声明 3 个属性，不能加第 4 个；缺省字段在 native ctor 清零（但唯一实例全填满）。
- 无继承字段：3 个就是全部可写字段。
- 共享：`#113595` 是共享对象（3 入边），改动前 clone + 重指。

---

## 6. 坑（Top pitfalls）

1. **不是单位模块**：T-34 闭包 295 对象/420 边 ∩ 本类=0；全库 1 个实例、只有 3 个值字段、没有 ObjectReference 子对象。在 `/unit` 模块表里找不到它。
2. **三处共享**：`#113594`、`#113600`（TCityLabelDescriptor）与 `#113604`（TMountainLabelDescriptor）的 `LabelManager` 都指向 `#113595`；直接改 `SortLabelsMode`/`Camera`/`SceneForCallbacks` 会同时影响两套城市标签和山标签。
3. **`SortLabelsMode` 不是 bool**：0=跳过排序；1=相机向量点积（深度候选）；2=XY 平方距离；3=XYZ 平方距离；≥4/负 仍排序但用旧/初值键。数据只有 1。
4. **两个 Camera 别混**：`TLabelManager.Camera`（+0x2c）只给排序（模式 2/3 相机位置、模式 1 相机向量）；`TCityLabelDescriptor.Camera`（+0x24）决定 `MaxDistance` 淡出。两者数据里都写成同一个 TRAN[3] DefaultWorld。
5. **`SceneForCallbacks` 是注册句柄**：`0xe62c20 → 0x584ed0`（注册）、析构 `0x586790`（注销）；换错会让管理器注册不上、标签不更新。全库该字段只有 `TRAN[1] M3D`。
6. **TRAN ≠ 对象**：`SceneForCallbacks`/`Camera` 写 `TRAN[下标]`（1、3），不是 `#1`/`#3`；`TRAN[1]` 全库 11 次、`TRAN[3]` 114 次（被别的类大量共用）。
7. **不要给本类加第 4 个字段**：本类只声明 3 个属性（严格 schema）；视觉/文字字段都在描述符/子对象上。
8. **排序是降序**：比较器 `0xe60a20` `seta`，大分数在前；不要把 0x60 分数理解成“越小越靠前”。0=不排序时按 label 注册（构造）顺序。
9. **隐藏 native 字段不显示**：`+0x30` registered bool、`+0x20`/`+0x24` 标签数组/计数、`+0x18` 容量等不在 NDF 中，对象页看不到也改不了。
10. **标签由 label 自己注册**（`0xe660e0`，TCityLabelInstance ctor 末尾 `push 1; call 0xe660e0`）并由 vtable[1] active 位清理；克隆 manager 后可能没有任何 label 往副本注册。
11. **别把 `TWargameLabelModuleDescriptor`（2,196 个）当本类**：名字都带 Label，但那是单位 UI 标签模块（15 字段，单位名/图标/编制），无关。
12. **别和 `TLabelDrawer #113596` / `TLabelRenderLayersManager #113599` 混淆**：它们是绘制器/渲染层管理器；本类只排序 + 驱动 update。

---

## 7. 未知 / Open questions

1. **`SortLabelsMode` 的官方枚举名/实机视觉语义**：0/1/2/3 的代码分支与公式已锁，但没有符号名、没实机（数据只有 1）。
2. **模式 1 相机 `+0x194/+0x198/+0x19c` 是否确实是 camera forward/view vector**；`+0x188..+0x190` 是否位置（与 TCityLabelDescriptor / TModernWarfareLabelTransformation 读法一致，但相机类无字段符号）。
3. **降序是否等于“远→近”绘制**、引擎是否靠这个次序解决透明文字覆盖；未实机（T-LABELMGR-01/02）。
4. **`0xe630c0` 的调用频率/时机**：作为 IExecutor 入口推测每帧/每场景回调，但调用者与接口方法名未符号化。
5. **主 vtable[7] `0xe62c20` 的调用者/时机**（加载完成？对象构造后？）；克隆 manager 是否也会被调用（决定 T-LABELMGR-03 能否成功）。
6. **`SortLabelsMode ≥4/负`**：静态上跳过算分但仍排序（旧/初值键），实际排序/崩溃未知。
7. **TArmyLabelInstance 为什么存在却无 descriptor/对象**（EXE vtable 0x19d14bc、也调 `0xe5e7e0` 基类 ctor）。
8. **TLabelManager.Camera 与 TCityLabelDescriptor.Camera 分工的最终确认**：两者都恰好 TRAN[3] DefaultWorld，改一个的可见效果可能被另一个掩盖。
9. **为什么 2 城市描述符 + 1 山描述符共用一个 manager**（统一全局排序/避免互相遮盖？）无单类 manager 样本。
10. **隐藏字段 +0x14/+0x18/+0x1c 的精确容器结构**、`0x7aa100` 扩容用的容器类型、是否还有未用隐藏状态。
11. **SceneForCallbacks 除 TRAN[1] M3D 外是否有其它有效 token**（该字段与 Scene 字段全库只用 M3D）。

---

## 8. 实验规格（只写规格；均由 lead 统一测试通道执行，本子 Agent 未跑）

| id | status | 做什么 / 判读 |
|---|---|---|
| **T-LABELMGR-01** | not_run | 备份后只改 `#113595.SortLabelsMode 1→0`；进战略地图让两个城市名/一个山名与城名屏幕重叠，切换视角与缩放，与恢复版截图对比。判读：重叠覆盖次序改变或闪烁 → 1 确在排序；无变化 → 标签很少重叠或另有决定次序因素。 |
| **T-LABELMGR-02** | not_run | 依次改 `1→2`、`1→3`（每次只改一个并恢复），在斜视角下让高度差大的标签（山名 vs 城名）屏幕重叠。判读：同一对标签在三种模式谁盖谁不同 → 分数真有差异；2 与 3 只在高度差大时不同 → 支持「2 忽略高度、3 含高度」。 |
| **T-LABELMGR-03** | not_run | clone `#113595→g_lm`；`#113594.LabelManager=g_lm`，仅 `g_lm.SortLabelsMode=0`（`#113595` 仍=1）。观察 `#113594` 对应的城市名是否失去排序、另两套是否仍排序；并先看三套是否仍出现。判读：只一套顺序变 → 隔离成功且克隆体会被注册；三套一起变/全不变 → 克隆未被采用；标签消失 → clone 的注册未发生。 |
| **T-LABELMGR-04** | not_run | 只改 `#113595.SortLabelsMode=4`（再恢复，试 -1）。判读：次序近似注册顺序/相等不换位 → 印证「跳过算分仍排序（初值 0）」；崩溃 → 有未看到校验。 |
| **T-LABELMGR-05** | not_run | 低优先、破坏性：只在 clone `g_lm` 上把 `SceneForCallbacks` 从 `TRAN[1] M3D` 改成按名字候选 `TRAN[4] JustAfterShadingScene` / `TRAN[2] Scene` / 无效 token，只把 `#113594.LabelManager` 指 `g_lm`。观察这一套城市名是否停止更新/消失；崩溃即恢复。判读：停止更新 → 该字段确是场景执行器注册句柄。 |
| **T-LABELMGR-06** | not_run | 全库没有第二个 Camera 值；可在 clone 上试 `g_lm.Camera TRAN[3] DefaultWorld → TRAN[7] CameraPrincipale`（仅按名字猜）并只把 `#113594.LabelManager` 指 `g_lm`；同时把 `#113594.MaxDistance` 改小，看淡出阈值是否不受 `g_lm.Camera` 影响。判读：淡出不随 g_lm.Camera 变 → 分工成立；排序变/崩溃 → Camera 必须解析到有效相机。 |

（另有 TCityLabelDescriptor 的实验 T-CITYLABEL-01..07 涉及 `#113595` 的共享面，不在本表重复。）

---

## 9. 复核方法与证据索引

### 9.1 本轮只读复算

- `python core\ndf_explore.py props TLabelManager` → 3 个声明属性（pid 1472–1474）。
- `python core\ndf_explore.py class-objs TLabelManager` → `#113595`；`object 113595 --depth 3` → 全值（见 §2.2）。
- `%TEMP%\tlm_probe1.py`：类索引/属性/对象/哈希；`tlm_data1.py`：全库入边递归扫描（得到 3 条）、LabelManager 属性的类、SceneForCallbacks/Camera/SortLabelsMode 的使用统计、TRAN[1]/TRAN[3] 全量用途。
- `tlm_data2.py` / `tlm_data3.py` / `tlm_data4.py`：三个描述符全值、T-34 闭包交集 0（295 对象/420 边）、top 顺序、label 族字段清单。
- `tlm_rtti_probe.py` / `tlm_str_probe.py` / `tlm_xref_probe.py` / `tlm_rtti2.py` / `tlm_rtti3.py` / `tlm_vt_probe.py` / `tlm_vt_layout.py`：EXE 里 `TLabelManager` 串 ×1、类描述符 `0x2053e60`、主/副 vtable 与 RTTI（TD/COL/CHD/8 基类）。
- `tlm_dis1.py` … `tlm_dis19.py`：工厂 `0xe610f0`、构造器 `0xe638d0`、字段注册 `0xe656a0`、主 vtable 10 项/副 vtable 2 项、`0xe630c0`/`0xe65fc0`/`0xe60a40`/`0xe60a20`/`0xe5d920`/`0xe5e220`、`0xe660e0` 注册、`0xe62c20` 注册场景、`0xe5eb90` 析构、`0xe5e7e0` 基类 ctor、`0xe6725d–0xe672c0` 相机向量用法。
- `tlm_callscan2.py` / `tlm_scanall.py`：`0xe5e7e0` 的 3 个调用点（TCity/TMountain/TArmy 实例 ctor）、`0xe60a40` 唯一调用点（`0xe630f1`）、`0xe65fc0` 唯一调用点（`0xe630e9`）、`0xe62c20`/`0xe630c0` 仅出现在 vtable。
- `tlm_finalcheck.py`：三字段类型/值、属性名出现类与次数最终复核。

### 9.2 证据（摘要）

- **数量**：class 256；1 个实例；3 属性；3/3 填充；1/1 top=True；0 个 debug name / 0 个短名。
- **值**：见 §2.2；schema_reference `objects=1`、每 prop `used=1`、`fill=1.0` 全对。
- **出边**：0 个 OR；闭包 1 对象/0 边；只有 2 个 TRAN 值。
- **入边**：3 条（#113594/#113600/#113604）；T-34 闭包交集 0。
- **共享**：#113595 被 3 个描述符共享；TRAN[1] 11 次、TRAN[3] 114 次；SortLabelsMode 唯一。
- **EXE**：类工厂 `0xe610f0`/对象 0x38/构造器 `0xe638d0`/字段注册 `0xe656a0`/主 vtable `0x19dd9c0`（10 项，[7]=`0xe62c20`）/副 vtable `0x19dd9ec`（2 项，[0]=`0xe630c0`）/RTTI TD `0x1f23dbc`、COL `0x1be9388`、CHD `0x1be939c`、8 基类（含 IExecutor，mdisp 0xc）；标签注册 `0xe660e0`；排序 `0xe60a40`；比较器 `0xe60a20`。
- **文档对照**：TCityLabelDescriptor.md/§2.5/§3.1（LabelManager 字段、3 入边、#113595 值）；TLabelTransformationComposition.md L44；TLabelTransformPostTranslate.md L122/L124；TMetaCircleDrawer.md L69；TGFxInstanceDirectRenderHandler.md L95/L121；TModernWarfareLabelTransformation.md（相机字段）。

### 9.3 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案字段标准）。
- `data/reports/schema_reference.json` → `TLabelManager`（objects=1；3 prop；fill 1.0；meanings）。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…DC2C8`）＋本轮 `%TEMP%\tlm_*.py` 只读复算。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（TransTableReference / ObjectReference / 严格 schema / 稀疏）。
- `docs/UNIT_SCHEMA.md` L560（`TLabelManager` 行；只列 key 字段）。
- `docs/modules/deep/TCityLabelDescriptor.md`、`TCityLabelDescriptor.json`（LabelManager 字段与 3 入边、#113595 全值、TCityLabelInstance 构造链）。
- `docs/modules/deep/TLabelTransformationComposition.md` L44；`TLabelTransformPostTranslate.md` L122/L124；`TMetaCircleDrawer.md` L69；`TGFxInstanceDirectRenderHandler.md` L95/L121；`TModernWarfareLabelTransformation.md`（相机 +0x188..+0x19c / +0x2dc 描述）。
- `docs/modules/03-visual.md`（旧浅层参考；grep LabelManager/SortLabelsMode 无本类条目）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md` / `interface.md` / `text-settings.md` — 已检索：`LabelManager`/`SortLabelsMode`/`TLabel` 0 命中。
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` L90/L285（只列 3D 浮动标签类；无 TLabelManager）；rd_mod 源码 grep `LabelManager`/`SortLabelsMode`/`CityLabel`/`MountainLabel` 0 命中。
- `archive/shelved/bigmek_data/schema/class_schema_all.json`（objects=1、3 属性）；`archive/shelved/projects/editor/zh_labels.json`（TLabelManager → 标签管理器）。
- `web_search` 2026-12-22：`"TLabelManager" "Wargame Red Dragon"` / `"SortLabelsMode" Eugen NDF` / `Wargame Red Dragon NDF LabelManager SortLabelsMode` → 无直接命中。
- `data/orig/WarGame3.exe.orig`（SHA-256 `FE70E785…ECDE`）＋ 只读 pefile+capstone。

---

## 10. 交叉链接

- 城市标签描述符：[TCityLabelDescriptor.md](TCityLabelDescriptor.md)（`LabelManager` 字段 / 3 入边 / TCityLabelInstance update）
- 变换组合：[TLabelTransformationComposition.md](TLabelTransformationComposition.md)
- 后平移：[TLabelTransformPostTranslate.md](TLabelTransformPostTranslate.md)
- 现代变换：[TModernWarfareLabelTransformation.md](TModernWarfareLabelTransformation.md)（Camera 向量同读法）
- 场景回调共享 token：[TMetaCircleDrawer.md](TMetaCircleDrawer.md)、[TGFxInstanceDirectRenderHandler.md](TGFxInstanceDirectRenderHandler.md)
- 同族待交（本次未在库）：`TLabelDrawer`、`TLabelRenderLayersManager`、`TLabelTransformFaceCam`、`TLabelTransformFakePerspective` 等
- 总览：[docs/modules/00-overview.md](../00-overview.md)
