# TMimeticWorldDescriptor · 拟态世界描述符（Mimetic World 全局单例）

> 状态：**needs_test**　·　置信度：**确定**（结构/计数/IMPR/RTTI 全部只读复算；运行期语义未实测）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；375 类 / 1,996 属性 / 126,019 对象 / 30,258 top-level），2026-12-22 只读重算；跨文件 `pc\ndf\nonpatchable\system3d\scene.ndfbin`（21,943 B，76 类 / 1,061 对象）。
> 配套 JSON：[`data/modules/deep/TMimeticWorldDescriptor.json`](../../../data/modules/deep/TMimeticWorldDescriptor.json)（完整证据、来源、8 条 not_run 实验规格）。
> 作者：deep-mimeticworld　·　tree `tree-e9f89db125b1e7f9` / task `deep-375`。

## 一句话

**它是全库唯一实例 #113619 的 TSingleton 描述符，回答「拟态世界用哪个 World、调试相机代理是谁、4 个全局 Happening 键查什么」这三件事。** 它没有 ObjectReference 入边、不在任何单位链上；`Happenings` 是全局 `impact` / `impactWithoutSound` / `Bushmaster` / `Mitrailleuse` 四条树的唯一根 —— #113619 的闭包共 **201** 个对象。

## 0. 先校正：两个 “TRAN[…]” 都是 import（E-001）

| 旧读法（schema_reference / 旧深档） | E-001 重解（本轮按 IMPR ReferenceTree） |
|---|---|
| `World = TRAN[0] '$'` | raw u32 **0** → **IMPR[0] = `$/M3D/Scene/DefaultWorld`** → scene.ndfbin EXPR **#142 TWorld3D** |
| `CameraMoverProxyForDebug = TRAN[205] UITextureDrawer_ColorMultiply` | raw u32 **205** → **IMPR[205] = `$/M3D/Scene/IngameCameraMoverHelperProxy`** → scene.ndfbin EXPR **#882 TCameraMoverHelperProxy** |
| `Happenings = Map[4]` | 正确：MapList，4 项；key 是 1 元素 `List<TableString>` |

* `n.trans[0]` 恰是 `'$'`（IMPR 路径根 token）、`n.trans[205]` 恰是 `UITextureDrawer_ColorMultiply` —— 旧 `core/ndf.py` 把 import slot 当 TRAN 下标查，显示上「看上去合理」纯属下标巧合。**不能按它写回**：import 要保留 raw u32 slot 并维护 IMPR/EXPR 树。
* 受影响旧档：`TContinuousSoundImpactHappening`、`TImpactHappening`、`TSelectHappening`、`TSequencingActionHappening`、`TFiringHappening`、`TGfxProperties` 里的相关句子；本档 JSON 的 `corrections_to_prior_dossiers` 记了改法（本轮没改别人的文件）。

---

## 1. 数据速览

| 项 | 实测值 |
|---|---|
| 类 / class_id | `TMimeticWorldDescriptor`，class_id **262**（`n.classes.index(...)`）；相邻 263 `TContinuousSoundImpactHappening`、264 `TImpactHappening`、265 `TSelectHappening` |
| 实例 | **1**：#113619（schema_reference `objects=1` 一致）；`top=True`；无 `ClassNameForDebug` / `_ShortDatabaseName` |
| 声明属性 | **3**：PROP 1507 `World`、1508 `Happenings`、1509 `CameraMoverProxyForDebug`（对象内顺序即此；schema_reference 按字母序列出）；3/3 全写，fill=1.0 |
| 对象记录 | OBJE 偏移 **0x107BD09**（17,284,361），至下一对象 #113620 的偏移 17,284,541 → **180 B** |
| 出边 | **2 条 import**（World raw 0、CameraMoverProxyForDebug raw 205）＋ **4 条 ObjectReference**（Happenings 的 4 个值） |
| 入边 | **0 条 ObjectReference 入边**；TOPO 原始列表 0 基第 **11,068** 位（共 30,258）；EXPR 无导出路径；RTTI 有 `TSingleton<TMimeticWorldDescriptor>` |
| 闭包 | **201** 对象 / 15 类（含自身；闭合 map 的 4 条 value 链，剔除 0xFFFFFFFF 空槽）；其中 top=True 59 个 |
| 4 条 value | `['Bushmaster']`→#113620、`['Mitrailleuse']`→#113621（TContinuousSoundImpactHappening）；`['impact']`→#113622（TCompositeHappening）；`['impactWithoutSound']`→#113623（TImpactHappening） |
| 闭包关键共享 | #113623 同时是 `impact` 的 [0] 与 `impactWithoutSound` 的值（入度 2）；#113651（TSoundStream）是 #113621 与 #113629 两条子树的唯一交集；21 个 TActionCall 共用 5 个 TPinnableValue #113703–#113707 |
| 单位可达性 | **0 个 TUniteAuSolDescriptor** 沿 OREF 可达；T-34/85M #19914 的 295 对象闭包 0 个 #113619/#113620/#113621；`/unit` 的 `data/editor/project.json` 0 命中 |
| 引擎侧 | RTTI `Eugen::TMimeticWorldDescriptor` + `TSingleton<...>::Meta`；EXE 只有 2 处读该单例：`TUIWargame2InGameHUDSelection3DViewer` ctor、`TDepictionBatchSystem` ctor（见 §4） |
| 运行期 | **未进游戏，未实测**；`tests` 全 `not_run` |

---

## 2. 它做什么（数据证据 + 引擎线索）

### 2.1 对象骨架与原始值

```text
TMimeticWorldDescriptor #113619   (class_id 262, top=True, 0 OREF in, closure 201)
  [1507] World                    = import slot 0    → $/M3D/Scene/DefaultWorld             → scene #142 TWorld3D
  [1508] Happenings               = MapList[4]
            ['Bushmaster']         → #113620 TContinuousSoundImpactHappening
            ['Mitrailleuse']       → #113621 TContinuousSoundImpactHappening
            ['impact']             → #113622 TCompositeHappening = [#113623, #113629]
            ['impactWithoutSound'] → #113623 TImpactHappening
  [1509] CameraMoverProxyForDebug = import slot 205  → $/M3D/Scene/IngameCameraMoverHelperProxy → scene #882 TCameraMoverHelperProxy
```

对象记录 180 B（解压 OBJE 偏移 `0x107BD09`）原始字节：

```text
06 01 00 00 e3 05 00 00 09 00 00 00 aa aa aa aa 00 00 00 00
e4 05 00 00 12 00 00 00 04 00 00 00
  11 00 00 00 01 00 00 00 07 00 00 00 1d 4f 00 00 09 00 00 00 bb bb bb bb d4 bb 01 00 07 01 00 00
  11 00 00 00 01 00 00 00 07 00 00 00 07 4f 00 00 09 00 00 00 bb bb bb bb d5 bb 01 00 07 01 00 00
  11 00 00 00 01 00 00 00 07 00 00 00 f0 72 00 00 09 00 00 00 bb bb bb bb d6 bb 01 00 a5 00 00 00
  11 00 00 00 01 00 00 00 07 00 00 00 f1 72 00 00 09 00 00 00 bb bb bb bb d7 bb 01 00 08 01 00 00
e5 05 00 00 09 00 00 00 aa aa aa aa cd 00 00 00 ab ab ab ab
```

* 字段原值：`World` u32 **0**（值位于 `0x107BD19`）；`Happenings` MapList count 4（`0x107BDA9`）；`CameraMoverProxyForDebug` u32 **205**（`0x107BDB5`）。
* 4 个 key 的 TableString 是 STRG **20253 / 20231 / 29424 / 29425**（Bushmaster / Mitrailleuse / impact / impactWithoutSound），每个 key 都是 `List` length=1；value 的 OREF 对 (id, class_id)：113620/263、113621/263、113622/165、113623/264。
* 全库 **没有** `ClassNameForDebug` / `_ShortDatabaseName`；全 VFS 12,093 个 `.ndfbin` 仅 `pc\ndf\patchable\gfx\everything.ndfbin` 有本类，且只有 1 个实例。

### 2.2 `World` 与 `CameraMoverProxyForDebug` 的落点（scene.ndfbin）

用 `core/game_data.py` 只读打出的 `pc\ndf\nonpatchable\system3d\scene.ndfbin`（21,943 B；76 类 / 1,061 对象 / 473 top / 397 EXPR / 112 IMPR）：

| everything 的 import | scene 的 EXPR（= 对象 id） | 类 | 属性 |
|---|---|---|---|
| IMPR[0] = `$/M3D/Scene/DefaultWorld` | #142 | `TWorld3D`，top=True | 只有 `LightingEnvironment`→#24 `TLightingEnvironment` |
| IMPR[205] = `$/M3D/Scene/IngameCameraMoverHelperProxy` | #882 | `TCameraMoverHelperProxy`，top=True | **0 属性** |

* #24 `TLightingEnvironment`：SunLight #37、BackLight1 #38、BackLight2 #39（TDirectionalLight）、Ambient (0.2,0.2,0.2)、Haze #40 THaze、EnvMapAmplifier 0.3、Fog #41 TFog、CreateKeyboardShortcuts True。
* #142 在 scene 里还被 **7 个 `TScene3D.WorldToObserve`** 指（#42/#45/#46/#147/#231/#635/#820）；#882 在 scene 里 0 个 OREF 引用。
* **共享面**（在 everything 里）：`IMPR[0]` 这个路径/slot 共 **13 个字段 / 7 个类**使用：`TMetaCircleDrawer.World`×7（#4/#6/#8/#10/#12/#14/#16）、`TVisionCircle3Renderer.World` #18552、`THelperVisibility.World` #18559、`TUnitLevelBuildViewDescriptor.World` #94082、`TGfxProperties.World` #113589、`TMimeticWorldDescriptor.World` #113619、`TWorldInterface.World3D` #115030（= TGfxProperties 旧档说的 6 类 12 次 World + World3D 1 次）。`IMPR[205]` 全库只有 #113619 这一处。
* C++ 属性类型（EXE 字段注册 vtable → COL → TypeDescriptor 反解）：
  * `World` → `TPropertyFastAndDumbReadWriteField<PAVTMobileWorld@Eugen@@>`（`TMobileWorld*`）
  * `CameraMoverProxyForDebug` → `TPropertyFastAndDumbReadWriteField<PBVTCameraMoverHelperProxy@Eugen@@>`（`const TCameraMoverHelperProxy*`）
* **类型不是错位**：`World` 的 C++ 类型是 `TMobileWorld*`，而 import 目标 #142 的 NDF 类是 `TWorld3D`。EXE 的 RTTI BaseClassArray 显示 `TWorld3D → TWorldWithActions → TWorldWithVisibility → TMobileWorld → …`，所以能赋给 `TMobileWorld*`。

### 2.3 `Happenings`：4 键的全局查表

C++ 类型（RTTI）：`TPropertyFastAndDumbReadWriteField<TVectorMap<TMaxSizedArray<TFastToken<11>,3>, refptr<TAbstractHappening>, less<...>, allocator<...>>>` —— key 是一个最多 3 个 FastToken 的定长数组，value 是 `TAbstractHappening` 的 refptr。NDF 侧 4 个 key 都只写 **1 个 token**（`List<TableString>` 长度 1）。

| 存储序 | key（STRG 下标） | → 值 | 值类 | 后续 / 谁在用 |
|---|---|---|---|---|
| 0 | `['Bushmaster']`（20253） | #113620 | `TContinuousSoundImpactHappening` | 4 个 TSoundDescriptor（Low/LowLR/High/HighLR）+ `WaitBetweenShotLimit=0.12`；`TFiringHappening.WorldImpact=['Bushmaster']` 84 条（字符串软键） |
| 1 | `['Mitrailleuse']`（20231） | #113621 | `TContinuousSoundImpactHappening` | 4 个声道都 #113628→#113651（Bullet/SFX_Impact_Ground_Bullet_1_01.wav）+ `WaitBetweenShotLimit=0.12`；`WorldImpact=['Mitrailleuse']` 20 条 |
| 2 | `['impact']`（29424） | #113622 | `TCompositeHappening` | `SubHappenings=[#113623, #113629]` ＝「画面层 + 声音层」；#113622 闭包 190 |
| 3 | `['impactWithoutSound']`（29425） | #113623 | `TImpactHappening` | 与 `impact` 的 [0] **同一对象**（入度 2）；闭包 55，120 格命中矩阵、0 个 TSoundHappening |

* **「无声」= 直接指画面层 #113623**：`impact` 的 [0] 也是它；所以改 #113623 的任一子树会同时动「有声 impact」和「无声 impact」两路（数据上必然）。
* `impact` 的 [1] #113629 是声音层（90 格、82 非空全为 parPower 的 TSelectHappening→TSoundHappening，闭包 134）。`impact` 与 `impactWithoutSound` 两条树共享 #113623（且 #113623 闭包 ∩ #113629 闭包 = 0）。
* **和单位链路的唯一接口是字符串**：`TFiringHappening.WorldImpact` 是 `List<TableString>`（104/161 有：84 个 `['Bushmaster']`、20 个 `['Mitrailleuse']`，57 无，长度恒 1），与上表 2 个 key 逐字相同；`'Bushmaster'` 全库 85 次（84 + map 键 1）、`'Mitrailleuse'` 21 次（20 + 1）、`'impactWithoutSound'` 只出现 1 次（就是 map 键）。这是强数据关联，不是 ObjectReference 边。
* **EXE 里的键查表线索**：push `'impact'`（VA 0x19A4CC0）全 .text 2 处（0xA6E0B1、0xCFF660）；push `'impactWithoutSound'`（0x19C9764）仅 1 处（0xCFF68C）。函数 **0xCFF190** 先建 `impact` 键（[ebp-0x10C]）再建 `impactWithoutSound` 键（[ebp-0x120]）；0xCFF6A4 `test byte ptr [esi+0x64],4` + `cmove` → bit4=1 用 `impact`、bit4=0 用 `impactWithoutSound`；此前 0xCFF492 有 `test [esi+0x64],6`、为 0 时跳过整段。这与 4 键 map 的 2 个键逐字对上，但没反编译出它读的 map 属于哪个对象（3 个 caller：0xC75A45、0xC86148、0xCE2824）。
* 4 键的字符串在 everything 的 STRG 里各只有 1 个索引，在 TRAN 表中都是 0 命中（**不是本地化 key**）。

### 2.4 引擎侧：单例、字段注册、两个直接消费者

* **RTTI**：`re_rtti.txt` L15555 `.?AVTMimeticWorldDescriptor@Eugen@@`（TypeDescriptor 0x1FDA1E8，名称 0x1FDA1F0）；L15556 `.?AV?$TSingleton@VTMimeticWorldDescriptor@Eugen@@$0A@@Meta@Eugen@@`（0x1FDA220）。BaseClassArray：`TMimeticWorldDescriptor` → `TBaseClass@RTTI` → `TAbstractBaseClass@RTTI` → `TWeakAndRefCountableWithVirtualDestructor` → `TWeakAndRefCountable` → `TSafeCountable` → `TClassWithVirtualDestructor` → `TSingleton<TMimeticWorldDescriptor>::Meta` → `TSingletonBase`。
* **EXE 注册**：类名串 0x1A32A04；类注册调用 **0x148FE43**（size 0x38、ctor **0x1494EC0**）；ctor 分配 0x38 B 并把 [0x205DD70] 指向 Meta（descriptor 在 Meta+0xC）。
* **字段注册 0x1497F70**（reflected class [0x2188900]）：`World` 名 0x193E77C/偏移 0x30 → `0x1481DA0`；`Happenings` 0x1995A80/偏移 **0x1C** → `0x1481EA0`；`CameraMoverProxyForDebug` 0x1A32A1C/偏移 0x34 → `0x1481E20`。所以 C++ 布局：Happenings `this+0x1C`、World `+0x30`、CameraMoverProxyForDebug `+0x34`（对象 0x38 B）。
* **消费者**（全 .text 中立即数 0x205DD70 只有 7 处；读 2 处）：
  1. **0x11E52AC**，`TUIWargame2InGameHUDSelection3DViewer` 构造器（vtable 0x1A0F4E4）：`mov eax,[0x205DD70]; mov [this+0x100],eax`。→ 游戏内 HUD 的「选中单位 3D 预览」视图。其 UI resource `TUIWargame2InGameHUDSelection3DViewerResource`（components.ndfbin #2231）的 imports 指出 `$/M3D/Scene/SelectionViewerStudio`、`$/M3D/Scene/CameraPrincipale`、RenderType_DepthShadow，说明它确实是「Studio 里展示单位」的 3D 预览器。
  2. **0x1488710**，`TDepictionBatchSystem` 构造器（函数 0x1488550，vtable 0x1A32648）：`mov [esi+0xC],eax`。→ depiction 批处理系统。
  其余 0x148B30C / 0x148B32D / 0x148BEF4 / 0x148BF15 是 Meta 析构/单例清理，0x1494F30 是 ctor 写。
* **推测（未证）**：`TMimeticWorldDescriptor` 是给 HUD 3D 选择预览这类「小世界」提供 World（DefaultWorld 的灯光环境）、调试相机代理和命中 Happening 的全局描述符。证据链是「名字 mimetic（拟态） + 唯一消费者是 HUD 选择 3D 预览的构造器 + depiction batch 系统 + 其 impact 子树混有 Typeface3D/Zoom/Scene_3D_Principale/LayerArray_Labels 等界面动作」。**没有**代码证明运行时命中确实去查它。

---

## 3. 声明属性逐项（3/3）

> 全是本类**全部**声明属性。JSON 的 `key_fields` 有同内容的长版本。

| 属性（PROP id） | NDF 原值 | C++ 类型 / 偏移 | 含义 / 典型 / 改法 |
|---|---|---|---|
| **World**（1507） | `0x09+0xAAAAAAAA` + u32 **0** | `TPropertyFastAndDumbReadWriteField<PAVTMobileWorld>`，`+0x30` | 拟态世界的世界对象（`TMobileWorld*`）。raw 0 → **IMPR[0]** → `$/M3D/Scene/DefaultWorld` → scene #142 `TWorld3D`（唯一属性 `LightingEnvironment`→#24 `TLightingEnvironment`）。全库唯一写法；slot 0 被 13 字段/7 类共用。**不要**按旧显示写 `TRAN[0] '$'`；改 #142 的灯光或换 import 都会波及共享者。 |
| **Happenings**（1508） | MapList[4]，4 × (key=`List<TableString>`(1 项), value=OREF) | `TPropertyFastAndDumbReadWriteField<TVectorMap<TMaxSizedArray<TFastToken<11>,3>, refptr<TAbstractHappening>>>`，`+0x1C` | 全局 Happening 查表（见 §2.3）。[Bushmaster]→#113620；[Mitrailleuse]→#113621；[impact]→#113622；[impactWithoutSound]→#113623。整表写回；key 不是标量、不是 OREF；#113623 两路共享。 |
| **CameraMoverProxyForDebug**（1509） | `0x09+0xAAAAAAAA` + u32 **205** | `TPropertyFastAndDumbReadWriteField<PBVTCameraMoverHelperProxy>`，`+0x34` | 调试用相机移动器代理（`const TCameraMoverHelperProxy*`）。raw 205 → **IMPR[205]** → `$/M3D/Scene/IngameCameraMoverHelperProxy` → scene #882 `TCameraMoverHelperProxy`（0 属性）。slot 205 全库只有这一处；普通 mod 可不动。**不要**当 `TRAN[205] UITextureDrawer_ColorMultiply`。 |

---

## 4. 引用关系

### 4.1 出边（references）

| 类型 | 边 | 对象 |
|---|---|---:|
| import | World → `$/M3D/Scene/DefaultWorld` | scene #142 TWorld3D（→ #24 TLightingEnvironment） |
| import | CameraMoverProxyForDebug → `$/M3D/Scene/IngameCameraMoverHelperProxy` | scene #882 TCameraMoverHelperProxy |
| OREF | `Happenings['Bushmaster']` | #113620 TContinuousSoundImpactHappening |
| OREF | `Happenings['Mitrailleuse']` | #113621 TContinuousSoundImpactHappening |
| OREF | `Happenings['impact']` | #113622 TCompositeHappening |
| OREF | `Happenings['impactWithoutSound']` | #113623 TImpactHappening |

下游闭包 **201 对象 / 15 类**（BFS，含自身）：TSoundDescriptor **61**、TSoundStream **23**、TActionCall **21**、TSequencingActionHappening **21**、TSoundHappening **21**、TSoundDescriptorList **19**、TSelectHappening **14**、TSoundSettings **7**、TPinnableValue **5**、TConstantInteger **2**、TContinuousSoundImpactHappening **2**、TImpactHappening **2**、TIntrinsicCall_NParam **1**、TMimeticWorldDescriptor **1**、TCompositeHappening **1**。
拆层：#113620=8、#113621=3、#113622=190、#113623=55、#113629=134；8+3+190−1（#113651 交集）+自身=201。top=True 59 个（TSoundHappening 21、TSequencingActionHappening 14、TSelectHappening 14、TSoundSettings 7、TImpactHappening 2、本类 1）。

### 4.2 入边 / 谁引用它（referenced_by）

* **ObjectReference 入边 = 0**；反向祖先闭包 = 自己。全库 385,812 条 OREF 边（含 Map/MapList 键与值）里没有任何 owner 指 #113619。它靠 **TSingleton** 被引擎取（`[0x205DD70]` 的 Meta 指针；descriptor 在 +0xC）。
* 直接消费者（静态）：`TUIWargame2InGameHUDSelection3DViewer` ctor 存 `this+0x100`；`TDepictionBatchSystem` ctor 存 `this+0xC`（见 §2.4）。**没有** TDepictionTemplate / TUniteAuSolDescriptor / 单位模块 / TActionCall / TSelectHappening 直接指它。
* 软键入口：
  * `TFiringHappening.WorldImpact`：104/161 = 84 `['Bushmaster']` + 20 `['Mitrailleuse']`；这些 firing 全部在 `TCompositeHappening.SubHappenings[0]`、全部 3 段 `tir_c` 键，经 241 个 composite → 1,513 条 Actions → 1,159 模板 / 1,159 单位。
  * EXE 0xCFF190 用字符串 `impact` / `impactWithoutSound` 选键（§2.3），与本 map 的两个键逐字相同。
* **没有 EXPR 导出路径**（15,874 条路径里没有 #113619，也无含 `Mimetic` 的路径）；不是按路径名寻址，而是类/单例。TOPO 原始列表位次 11,068/30,258（1 基 11,069）。

### 4.3 T-34 对照

不进 T-34/85M #19914 的 295 对象 OREF 闭包（#113619/#113620/#113621 均 0）。唯一关联是语义上的字符串软链：

```text
Unit_T34_85M #19914 → Modules['ApparenceModel'] #28611 → Depiction #41578 → DepictionTemplate #53658
  → Actions['weapon_effet_tag3','tir_c','1'] → TCompositeHappening #59002
      → [0] TFiringHappening #81184（WorldImpact=['Mitrailleuse']，WaitBetweenShot 0.2）
          → #113619.Happenings['Mitrailleuse'] → TContinuousSoundImpactHappening #113621
            → TSoundDescriptor #113628 → TSoundStream #113651 → Bullet/SFX_Impact_Ground_Bullet_1_01.wav
```

`WorldImpact` 是 `List<TableString>` 软键，不是 ObjectReference：改 `#113620/#113621` 的对象不会让新单位自动用它；要改键或者改 `WorldImpact` 字符串。

---

## 5. 怎么用 / 怎么改

1. **定位**：直接按 `#113619`（class_id 262）或类名；不是模块表对象，`/unit` / `data/editor/project.json` 都到不了。它是 `top=True` 的单例根，没有父，不是孤儿。
2. **改某条命中表现**：从 map 的 value 走。#113622（impact）= [#113623 画面层, #113629 声音层]；#113623 也直接是 `impactWithoutSound` 的值。
   - 单格/单分支：先 **clone 目标 happening 子树**（TSelectHappening → 子 happening → TSequencingActionHappening / TSoundHappening → TActionCall / TSoundDescriptor → TSoundStream …；必要时 TActionCall 的 5 个共享 PV #113703–#113707 + 2 常量 #184=5、#160）。
   - 再改 `#113619.Happenings` 对应 value（或 #113622.SubHappenings 的指针）指向 clone。**不要原地改共享对象**：21 个 TActionCall 共用 5 个 PV（每个 42 条入边）；#113652 被 30 格引用、#113654 23 格等。
3. **改「连发命中声」的键路由**：`TFiringHappening.WorldImpact`（1 元素 List<TableString>）→ `#113619.Happenings['Bushmaster' | 'Mitrailleuse']`。clone 那条 firing（以及上游模板 Actions）后改 WorldImpact；或在 map 处换 value。两条路都是字符串键，不要发明键名。
4. **改 World / CameraMoverProxyForDebug**：两个都是 **import**（E-001），不是 TRAN 下标。
   - `World` 的 raw 0 → IMPR[0] 的 `$/M3D/Scene/DefaultWorld` **全库 13 字段 / 7 类共用**；scene #142 另有 7 个 TScene3D.WorldToObserve。只改 #142.LightingEnvironment 也会波及这些引用者。想只给 mimetic 换世界：另建/另找导出世界路径并改 IMPR slot（写回工具当前把 0xAA 显示为 `tran:`，不可直接用于 import）。
   - `CameraMoverProxyForDebug` 的 slot 205 只此 1 处；它是 ForDebug，普通 mod 不用动。目标 #882 是 0 属性类标记。
5. **测试前备份 everything.ndfbin**。单例 0 入边 → clone 整个 #113619 没有入边可接（是否会被 TSingleton 认作实例未知）。MapList 要整表写回（key 是 List<TableString>、value 是 OREF），别只写一个键。
6. **写回口径**：`core/ndf_explore.py` 的 `TRAN[n]` 渲染、`table_store` 的 `{'$tran': ...}`、schema_reference 的 `TransTableReference` 对这两个字段都不可靠（E-001）；改 import 需保持 raw u32 slot 语义并维护 IMPR/EXPR 树。

---

## 6. 坑（照 JSON `pitfalls` 摘要）

* **E-001**：`World` / `CameraMoverProxyForDebug` 是 import；`n.trans[0]='$'`、`n.trans[205]='UITextureDrawer_ColorMultiply'` 纯属巧合，不能写回，也不能据此当语义。
* 唯一实例 + top=True + 0 入边 = **TSingleton 根**，不是孤儿；别删，别试图挂到单位。
* 改 #113623 = 同时改 `impact`（#113622[0]）与 `impactWithoutSound`（直接值）。#113620/#113621 各只被 map 的一个键引用。
* 21 个 TActionCall 共享 5 个 TPinnableValue（#113703–#113707，每个 42 条入边）与 2 个常量；#113629 的 10 个 parPower select 共享重（#113652 30 格、#113654 23 格）；先 clone。
* **World 共享面很大**：slot 0 的 13 个字段/7 类、scene #142 的 7 个 TScene3D.WorldToObserve；改 #142 灯光波及全局。
* `World` C++ 类型 `TMobileWorld*` 与目标 NDF 类 `TWorld3D` 不冲突（TWorld3D 继承链含 TMobileWorld）；不要因此去找另一个 TMobileWorld 对象。
* `Happenings` key 是 `List<TableString>` 1 元素，不是 TableString/OREF；C++ key 是 TMaxSizedArray<TFastToken<11>,3>。多 token / 小写 / 未知键的行为未知；value 是 TAbstractHappening 多态指针，别接无关类。
* MapList 整表写回，不按 index 认键、不排序/去重。
* `CameraMoverProxyForDebug` 是调试字段、目标 0 属性；不要当玩法相机。
* RTTI 里另有 IA 命名空间的 `TMimeticWorldCompanion`、`TMouvementHandlerMimeticBattleGroup(Descriptor)` 与 `MimeticType` 等字符串；everything 里 `imetic` 0 命中，未证有关。不要混。
* class_id 262 与 263/264/265 只是相邻，不是继承。

---

## 7. 实验规格（全部 not_run；子 Agent 不启动游戏）

| id | 验证什么 | 做法 / 预期 |
|---|---|---|
| **MIM-T1** | `WorldImpact` 软键 → #113619.Happenings | clone T-34 tag3 连发链（或整模板），只改 clone 的 `WorldImpact`：A `['Mitrailleuse']`、B `['Bushmaster']`，地面连发录音。预期 A→#113621 子弹声、B→#113620 Bushmaster；无差别则说明不是按此 map 查表。 |
| **MIM-T2** | `impact` 两半 vs `impactWithoutSound` | clone impact 子树：把 `impact` 值设 ① 原 #113622 ② 只含 clone #113629（纯声音）③ 只含 clone #113623（纯画面）；再设 `impactWithoutSound` 为无声克隆。分别看实战命中、HUD 3D 选择预览、主菜单。验证 `impact` = 复合、`impactWithoutSound` 是否静音，以及触发场景。 |
| **MIM-T3** | `World` 用途 | 临时改 scene #142 的 LightingEnvironment→#24（如 Ambient=(1,0,0)），或经 IMPR 换 World slot 到另一条世界导出路径；打开 HUD 3D 选择预览与实战地图对比。注意 #142 的共享面。 |
| **MIM-T4** | 单例如何认 #113619 | 复制 #113619 为第二个 top-level（或去 top 标记）；看 TSingleton 取哪个/报错与否；可断点看 HUD viewer ctor 的 `[this+0x100]`。验证不是按 id/路径，而是按类+TOPO。 |
| **MIM-T5** | 新 key 与 key 形态 | 追加 `['TestImpact']`→克隆 TContinuousSoundImpactHappening；克隆 firing.WorldImpact 改 `['TestImpact']`；对照 `['bushmaster']`（小写）、`['Bushmaster','x']`（2 token）、`['DoesNotExist']`、4 token。验证 C++ key 容量、大小写敏感、未知键。 |
| **MIM-T6** | 无 WorldImpact 的回落 | clone firing 的 WorldImpact 删掉或 `[]`，看连发命中声是静音、回落 impact，还是走 #113629 声层。原版 57/161 无 WorldImpact 可对照。 |
| **MIM-T7** | `CameraMoverProxyForDebug` | 如有另一 TCameraMoverHelperProxy 路径/对象，换 slot 或改 #882；在 HUD 3D 预览里拖动/缩放并开 debug 视角，看是否变化。预期无影响。 |
| **MIM-T8** | 0xCFF190 的查表与 flag 语义 | 运行期在 0xCFF6A4 / 0xCFF492 下断，记录 caller/对象与 `[esi+0x64]` 值，确认它读的 map 是否 #113619.Happenings、bit4 代表什么（无声/静音模式？）。静态只有这 1 个函数。 |

详细 `what/result` 见 JSON `tests`。

---

## 8. 不确定 / open questions（详见 JSON）

1. **触发/消费点**：静态只证 `TUIWargame2InGameHUDSelection3DViewer` 与 `TDepictionBatchSystem` 构造器拿到单例；没证 HUD 3D 选择预览、实战命中、还是两者真的查 `#113619.Happenings`。
2. **「mimetic world」到底是什么**：World 指向 DefaultWorld（TWorld3D）；它是预览世界还是更广的 depiction 世界，如何与场景/相机配合，未知；名字由来无公开解释。
3. **`CameraMoverProxyForDebug`** 的生效条件（Debug 开关？）未知；#882 为 0 属性类标记。
4. **Happenings 的查找协议**：C++ key 是 `TMaxSizedArray<TFastToken<11>,3>`，NDF 实际只 1-token；`WorldImpact` 的 `List<TableString>` 如何转成该 key、大小写/多 token/未知键/回落，未测。
5. **impact 键的选择**：0xCFF190 里 `[esi+0x64]` bit4 二选一、bit2|bit1=0 跳过；`[esi+0x64]` 属谁、该位语义、读的 map 是否本 map，未证。
6. **impact 画面层 21 个 TActionCall** 中 13 个是 Typeface3D / Zoom / Scene_3D_Principale / LayerArray_Labels / Material* / IngameCameraMoverHelperProxy 等界面/镜头/材质动作，8 个是 Fx_/WorldImpact_ 命中动作；究竟在哪个上下文触发、是否与武器动作同一求值器，未知。
7. **两套键共表**：`Bushmaster`/`Mitrailleuse`（TFiringHappening.WorldImpact 软链）与 `impact`/`impactWithoutSound` 是否由同一张 TVectorMap 查，还是不同读取路径；未证。
8. **`TCompositeHappening` 顺序/并发** 与 #113623 两路共享的运行期后果（是否会缓存/另存）未知。
9. **top=True + 0 入边**：TOPO 30,258 个 top 里 TSingleton 如何认领、是否严格只 1 个实例、clone 会怎样，未知。
10. **World 的共享边界**：换到另一条导出路径时是否需要 TMobileWorld 子类、能否接受未导出对象，未知。
11. **IA 同名词**：`TMimeticWorldCompanion@IA@Eugen`、`TMouvementHandlerMimeticBattleGroup(Descriptor)@IA@Eugen`、`MimeticType` 等与本类有无关系？数据 0 命中，纯命名线索。
12. **无 EXPR 路径的 top 对象**如何注册为单例、TSingleton 是否依赖 TOPO top 标记，未知。

---

## 9. 来源

* [docs/modules/DEEP_PLAN.md](../DEEP_PLAN.md) §2 / §3；[docs/modules/DEEP_ERRATA.md](../DEEP_ERRATA.md) **E-001**；[docs/NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §1；[docs/UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L565；[docs/modules/03-visual.md](../03-visual.md) L179–180
* 深档：[TContinuousSoundImpactHappening.json](../../../data/modules/deep/TContinuousSoundImpactHappening.json)（batch29）、TImpactHappening、TCompositeHappening、TSelectHappening、TSequencingActionHappening、TFiringHappening、TActionCall、TIntrinsicCall_NParam、TPinnableValue、TSoundSettings、TSoundDescriptorList
* RTTI/EXE：[archive/shelved/reverse_engineering/re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L15555–15556（类/TSingleton）、L15519–15526 / L15587–15590（字段类型）、L7217 / L8826–8827（IA Mimetic 名）；re_xrefs.pkl；`data/orig/WarGame3.exe.orig`（30,103,040 B，SHA-256 `FE70E785…ECDE`，imagebase 0x400000）只读 PE/capstone（注册 0x148FE43、ctor 0x1494EC0、字段注册 0x1497F70、消费者 0x11E52AC / 0x1488710、键查 0xCFF190…），**未启动游戏**
* 数据：`data/ndf/everything.ndfbin`（SHA-256 `6b829a65…c2c8`）；`core/game_data.py` 只读 VFS 12,093 个 `.ndfbin` 全扫；`pc\ndf\nonpatchable\system3d\scene.ndfbin` EXPR/对象；`data/reports/schema_reference.json`；`data/schema/unit_schema/class_schema_all.json`；`data/editor/project.json`
* 社区/仓库检索：`archive/research/rd_mod-src/development/docs/*.md`、`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/*.md` 对 `Mimetic` / `Happening` / `impactWithoutSound` **0 命中**；web（`TMimeticWorldDescriptor`、`MimeticWorld`、`MimeticWorldCompanion`、`MimeticBattleGroup`）无相关公开资料；grep.app 返回 429。
