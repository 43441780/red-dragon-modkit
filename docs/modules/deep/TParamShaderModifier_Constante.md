# TParamShaderModifier_Constante · 参数着色器修正器·常量（全局外观状态 → 动画描述符绑定表）

> 机器可读版：[TParamShaderModifier_Constante.json](../../../data/modules/deep/TParamShaderModifier_Constante.json)。
> 数据源：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`）+ `data/orig/WarGame3.exe.orig`（SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`）+ `pc/ndf/nonpatchable/system3d/scene.ndfbin`（本机 VFS 内）。
> 2026-12-22 · `deep-paramshaderconst` · status `needs_test` · confidence **推测**（结构/计数/关系全量重算确定；运行期语义未测）。本轮只读：未改任何 NDF、未启动游戏。

## 0. 一句话

`TParamShaderModifier_Constante` 是全局视觉常量的**状态 → 参数着色器动画**绑定表：唯一实例 `#18517`（class_id 40，top=True，0 条 ObjectReference 入边，RTTI `TSingleton<TParamShaderModifier_Constante>`）自己**没有数值**；12 个字段里的 11 个 ObjectReference 分别指向 11 个 `TParamShaderModifierAnimatedDescriptor`（`#18518–#18528`，槽名 `UberstressOn … DeactivateAllMode`），真正的 4 通道起止色/时长/缓动/优先级在目标描述符里。第 12 个字段 `DeactivateAllMultiRenderTypeMaterialPack` 是 **import slot 45 → `$/M3D/Scene/ShootVideoModeDisabled` → scene.ndfbin #1040 `TEugBMutableFloat`（Value=1.0）**——不是材质包、不是 `TRAN[45]`。

## 1. 读表前先看：第 12 个字段是 import，不是 TRAN

```
#18517.DeactivateAllMultiRenderTypeMaterialPack   (prop 222; 解码体最后一个字段)
raw bytes: 09 00 00 00  AA AA AA AA  2D 00 00 00
           ^0x09        ^0xAAAAAAAA ^slot=45 (0x2D)

旧读法:  n.trans[45] = "MultiRenderTypeMaterialPack_Forest_Stealth"   ← 恰好与字段名同字，纯属诱饵
真值:    IMPR[45]    = "$/M3D/Scene/ShootVideoModeDisabled"
                      → scene.ndfbin #1040  TEugBMutableFloat  Value=1.0
```

- 依据 [DEEP_ERRATA.md](../DEEP_ERRATA.md) E-001 + WRG-Patcher 源码：`archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99 明确 `0x09` 后跟 `0xaaaaaaaa` 是 `ReferenceKind::IMPORT`（4 字节 slot），`ReferenceTree.h` L88–117 是节点遍历（`u32 token, u32 slot, u32 childCount, childCount × u32 相对 node+12 的偏移`）。
- 本文件 328 个 IMPR slot 全部被使用（13,043 条 import 引用，含 List/Map 内部）；`IMPR[45]` 的路径 token 是 `$ / M3D / Scene / ShootVideoModeDisabled`（节点在 IMPR 偏移 220，tok=47）。
- scene.ndfbin 的 EXPORT 树 `slot 1040 → $/M3D/Scene/ShootVideoModeDisabled`：对象 #1040，class `TEugBMutableFloat`，top=True，唯一字段 `Value = 1.0`。
- **最阴的点**：`n.trans[45]` 的名字就是 `MultiRenderTypeMaterialPack_Forest_Stealth`（与字段名逐字相同），所以旧档/schema_reference/表编辑器的显示看起来完全自洽；实际根本不是它。`core/table_store.value_json()` 仍会返回 `{"$tran":"MultiRenderTypeMaterialPack_Forest_Stealth"}`，编辑框文本 `tran:MultiRenderTypeMaterialPack_Forest_Stealth` —— 只能看，不能按它写。

## 2. 数据速览

| 项 | 值 |
|---|---|
| class / class_id | `TParamShaderModifier_Constante` / **40** |
| 对象数 | **1**：`#18517`（全部 375 类里有 144 个单实例类，本类并列） |
| top / 入边 | **top=True**；全库 **0** 条 ObjectReference 入边 |
| EXPR 导出名 | `$/GFX/Everything/ParamShaderModifier_Constante` → #18517 |
| 声明属性 | **12** 个，prop_id **211–222**，12/12 都有值（每个 used 1 / total 1，fill 1.0） |
| 值类型 | 11 × ObjectReference（0xBBBBBBBB）+ 1 × import（0x09+0xAAAAAAAA） |
| 出边 | 11 条 OREF → TParamShaderModifierAnimatedDescriptor #18518–#18528；1 条 import → scene #1040 |
| 记录 | 解码体 offset **1,251,083**，244 B（下一对象 #18518 在 1,251,327），class 40，首字段 0xD3=211，末字段 0xDE=222 |
| 在 T-34 链？ | **否**：Unit_T34_85M #19914 的 OREF 闭包 295 对象/107 类 不含 #18517/#18518–#18528；`/unit` 看不到；`data/editor/project.json` 搜 18517/18518/ParamShader = 0 |
| 编辑器 | 通用表编辑器 `others` 里按类可看 1 行；仅 overlay 草稿，不写 NDF。`core/deep_clone.CLONE_CLASSES` 不含本类 |
| EXE/RTTI | 类名 0x15A3D08；11 个状态字段名 0x15A3D28–0x15A3DAC；TSingleton RTTI 0x1AA7BF8；`re_rtti.txt:6762–6763` |

## 3. 12 个声明属性全表

### 3.1 11 个状态槽（ObjectReference，全部 class 41）

| # | prop_id | 字段 | → 目标 id | Priority | ColorStart → ColorEnd（4×float32） | DureeIn / DureeOut | Lissage / LoopCount |
|---:|---:|---|---:|---:|---|---|---|
| 1 | 211 | `UberstressOn` | 18518 | 3 | (0.05,0.05,0.05,1) → (−0.05,−0.05,−0.05,1) | 0.2 / 0.2 | True / — |
| 2 | 212 | `UberstressOff` | 18519 | 3 | (0.5,0.5,0.5,1) → (0,0,0,1) | 0.1 / — | True / 1 |
| 3 | 213 | `Forest` | 18520 | — | (0,0,0,0.6) → (0,0,0,0.6) | 0.5 / 0.5 | True / — |
| 4 | 214 | `Stealth` | 18521 | 1 | (0,0,0,0.1) → (1,1,1,0.6) | 0.5 / 0.5 | True / — |
| 5 | 215 | `ForceRevealed` | 18522 | 1 | (0,0,0,1) → (1,1,1,1) | 0.5 / 0.5 | True / — |
| 6 | 216 | `NoMoreAmmoOn` | 18523 | 2 | (0.2,0.2,0.2,1) → (0,0,0,1) | 0.5 / 0.5 | True / — |
| 7 | 217 | `NoMoreAmmoOff` | 18524 | 2 | (1,1,1,1) → (0,0,0,1) | 0.1 / — | True / 1 |
| 8 | 218 | `InBuilding` | 18525 | — | (0,0,0,0.6) → (0,0,0,0.6) | 0.5 / 0.5 | True / — |
| 9 | 219 | `NotRevealed` | 18526 | 10 | (−1,−1,−1,1) → (−1,−1,−1,1) | 0.5 / 0.5 | — / — |
| 10 | 220 | `Cowering` | 18527 | −1 | (0,0,0,1) → (0.1,0.1,0.1,1) | 0.3 / 0.3 | True / — |
| 11 | 221 | `DeactivateAllMode` | 18528 | 10 | — → —（无颜色） | 0.5 / 0.5 | — / — |

（`—` = 该字段在目标对象里**未写**，不是 0/False；11 个目标都没有 `DureeStay1`。目标全部为 `TParamShaderModifierAnimatedDescriptor`，每个恰有 **1 条入边**且就是本对象对应字段。数值细节、缺省与 `DureeStay2` 等见 [TParamShaderModifierAnimatedDescriptor](TParamShaderModifierAnimatedDescriptor.md)。）

要点：
- **槽名只是状态键**：数值全在目标描述符里；没有参数名字段。改 `#18517.Forest` 的指向 = 换该状态用的动画。
- `#18520 Forest` 与 `#18525 InBuilding` 五个数值全同，但是**两个独立对象**（各 1 条入边），改一个不影响另一个。
- `NotRevealed` 的负颜色与缺 `Lissage`、`DeactivateAllMode` 的无颜色是该组里最特殊的两条，别按常规颜色/缺省假设。
- 两个 Off 槽（`#18519`、`#18524`）都是 `DureeIn=0.1、LoopCount=1、无 DureeOut`，两个 On 槽是 `0.5/0.5、无 LoopCount`——可能对应“持续/单次”的约定，未证。

### 3.2 第 12 个字段：`DeactivateAllMultiRenderTypeMaterialPack`（prop 222，import）

- 唯一值：raw u32 **45**（`0x2D`），解码体偏移 **1,251,319**（`n.header_size=40` → NdfEditor body 偏移 **1,251,279**）。
- `IMPR[45]` = `$/M3D/Scene/ShootVideoModeDisabled` → `pc/ndf/nonpatchable/system3d/scene.ndfbin` 的 **#1040 `TEugBMutableFloat`**（top=True，唯一字段 `Value=1.0`）。
- **同一 slot 45 全库 3 个消费者**：
  1. `TParamShaderModifier_Constante #18517.DeactivateAllMultiRenderTypeMaterialPack`（本字段）
  2. `TBase_Apparence_Constante #18515.DeactivateAllMultiRenderTypeMaterialPack`
  3. `TTacticalMapScreenShotGenerationHelper #113869.InterfaceValuesToHide[0]`（List 元素，同样 `09 00 00 00 aa aa aa aa 2d 00 00 00`）
- 字段名里的 “MaterialPack” 与实际目标（scene 浮点变量 `ShootVideoModeDisabled`）不一致；“DeactivateAll”到底停用什么、`Value=1.0` 表示开还是关，全部未知。**不能**按字面把它当材质包，也不能按 `n.trans[45]` 当 `MultiRenderTypeMaterialPack_Forest_Stealth`。
- 同文件还有 5 个 `TEugBMutableFloat`（#227 `ShadowRange`、#1043 `TramageFactorForPostProcess`、#1044 `ToneMappingTerrainToHQTransitionIntensity`、#1045 `BlurForModalWindowFactor`、#1047 `HazeTerrainToHQTransitionIntensity`），可见它是 scene 的全局可变浮点变量族。

## 4. 它做什么（what_it_does）

1. 它是**全局视觉常量的查表对象**，不是单位模块：class 40 只有 #18517 一个对象，`top=True`、没有 ControllerName/短名/字符串。`EXPR` 名 `$/GFX/Everything/ParamShaderModifier_Constante`。
2. 11 个 ObjectReference 把 11 个外观状态（`UberstressOn/UberstressOff/Forest/Stealth/ForceRevealed/NoMoreAmmoOn/NoMoreAmmoOff/InBuilding/NotRevealed/Cowering/DeactivateAllMode`）1:1 绑到 11 个 `TParamShaderModifierAnimatedDescriptor`。后者是纯数据（ColorStart/ColorEnd、DureeIn/DureeOut/DureeStay1、Lissage、LoopCount、Priority），无 ObjectReference 出边。**推断**：单位状态改变时，引擎用状态名在这张表找到描述符，按它驱动一个 4 通道着色器参数动画。
3. **为什么没有入边**：`top=True`、全库 0 条 ObjectReference 入边、0 条 import 指向它；RTTI 有 `TSingleton<TParamShaderModifier_Constante>`。这与 `TBase_Apparence_Constante #18515`（class 39）和 `TBaseUniteConstantes #18529`（class 42）完全同型——**按类加载的全局常量单例**。别把 #18517 当孤儿删掉，别在对象图里硬找父。
4. 与外观常量 `TBase_Apparence_Constante #18515` 的关系：两者都是 TSingleton，状态词（Forest/Stealth/ForceRevealed/InBuilding/Cowering/DeactivateAll…）高度重叠；#18515 管 9 个材质包 import + `Cowering_Show` / `Cowering_SeuilActivation`，本类管 11 个动画参数描述符。**两者没有 ObjectReference**；是否由同一状态机同时驱动未证。注意 #18515 的第 12 个字段（同名 `DeactivateAllMultiRenderTypeMaterialPack`）也指向同一个 import slot 45（同一个 scene 浮点），但那是另一个对象里独立的 u32，改本类不会改它。
5. 它不在 T-34 对象图上：`Unit_T34_85M #19914` 的 OREF 闭包 295 对象 / 107 类不含它；T-34 的 25 条 Modules 没有本类。若引擎按 TSingleton 在渲染/状态切换时读取它，T-34 等所有单位的这些外观状态可能间接受影响（数据无引用、运行时未测）。

## 5. 引用关系与共享

```
TParamShaderModifier_Constante #18517 (class 40, top=True, 0 inbound OREF)
├─[OREF] UberstressOn   → TParamShaderModifierAnimatedDescriptor #18518   (in=1)
├─[OREF] UberstressOff  → #18519 (in=1)
├─[OREF] Forest         → #18520 (in=1)
├─[OREF] Stealth        → #18521 (in=1)
├─[OREF] ForceRevealed  → #18522 (in=1)
├─[OREF] NoMoreAmmoOn   → #18523 (in=1)
├─[OREF] NoMoreAmmoOff  → #18524 (in=1)
├─[OREF] InBuilding     → #18525 (in=1)
├─[OREF] NotRevealed    → #18526 (in=1)
├─[OREF] Cowering       → #18527 (in=1)
├─[OREF] DeactivateAllMode → #18528 (in=1)
└─[IMPORT slot 45] $/M3D/Scene/ShootVideoModeDisabled → scene.ndfbin #1040 TEugBMutableFloat(Value=1.0)
                                              ↑ 同 slot 还见 #18515 同名字段、#113869.InterfaceValuesToHide[0]
```

- **入边 0**：对 everything.ndfbin 126,019 对象、385,812 个 ObjectReference 槽位（含 List/MapList/Map 的 key 与 value）递归扫描，无一条指向 #18517。
- **无 import 指向它**：328 个 IMPR 路径无一含 ParamShader；全 VFS 12,093 个 .ndfbin 的 TRAN 表也没有 `TParamShaderModifier_Constante`。唯一“名字登记”是 EXPR 导出 `$/GFX/Everything/ParamShaderModifier_Constante`（不是引用）。
- **出边 11 条 OREF** 全是 class 41；**1 条 import**。没有 List/Map/标量/字符串字段。
- **共享**：#18517 是全局单例；11 个目标描述符各只有它这 1 条入边（不是被多个父共享的对象）；slot 45 → scene #1040 被 3 处消费；`n.trans[45]` 的字符串是被通用名字池共用的。`#18520 Forest` 与 `#18525 InBuilding` 数值全同但不共享。
- **VFS 唯一性**：遍历 12,093 个 .ndfbin（0 解析失败）：`TParamShaderModifier_Constante` 只在 `pc/ndf/patchable/gfx/everything.ndfbin`；`ShootVideoModeDisabled` 只在 `pc/ndf/nonpatchable/system3d/scene.ndfbin` 的 TRAN（另在 everything 的 TRAN 47 出现过同名串，但无引用）。
- **跨构建**（见 §8）：5 个构建都是 class 40、单实例、12 props、slot 45 → 同一路径；对象 id 变（16438→17377→17578→18517）。

## 6. 怎么用 / 怎么改

1. **定位**：按类名/id 18517/EXPR。`python core\ndf_explore.py class-objs TParamShaderModifier_Constante` → `#18517`；`object 18517`；表编辑器（others）按类只有 1 行。`data/editor/project.json`、`/unit`、`core/deep_clone.CLONE_CLASSES` 都不含本类；`/unit` 的 T-34 页点不到。
2. **读**：11 个 ObjectReference 用 `@id` 看目标；目标描述的 8 个数值字段见 animated 深档。`n.objects[18517].props` 的顺序就是 prop 211–222。
3. **改状态外观**：优先改目标描述符（#18518…#18528）的数值字段；它们各只有本对象 1 条入边，改一个 = 全局该状态改。**没有 per-unit 入口**（TSingleton）。要保留原版对照：克隆目标描述符（同 class 41 新 id）→ 把 #18517 对应字段的 object id 改指克隆件（表编辑器草稿写 `@新id`，或直接 patch 8 字节 OREF 的 id）。
4. **改槽的绑定**：把 #18517 某字段的 ObjectReference 改指另一个 class 41 对象即可换该状态用的动画（例如 `Forest→#18521`）；也可把字段清空（未测）。别把 ObjectReference 写成 TRAN 名。
5. **改第 12 个 import 字段**（不推荐盲改）：不能 `tran:`，`NdfEditor.set_scalar` 对 `0xAAAAAAAA` 会抛 TypeError。只能 patch 解码体偏移 **1,251,319** 的 4 字节 u32（NdfEditor 的 body 偏移 1,251,279；`n.header_size=40`）换成另一个已有 IMPR slot（328 个里选；`$/M3D/Scene` 共 52 条路径，只有 45 是这个名字，别乱配类型），再重建容器。或者不动它，改 scene.ndfbin #1040.Value（会影响同路径 3 个消费者）。
6. **写回工具限制**：表编辑器只写 `data/editor/table_edits.json` overlay，不写 NDF；`ndf_edit.NdfEditor` 只支持标量，不完整支持 OREF/import 补丁要自己 `struct.pack_into` 重建。实验请用**完整 NDF 副本**并交给 lead 的统一测试通道。
7. **跨构建**：对象 id 不是稳定键（16438 / 17377 / 17578 / 18517）；prop id 211–222 与 import slot 45 在 5 个构建稳定，按类名+prop id 定位。

## 7. EXE / RTTI 静态佐证

- `WarGame3.exe.orig` 0x15A3D08 起类名 `TParamShaderModifier_Constante`，紧接 11 个状态字段名：`UberstressOn` 0x15A3D28、`UberstressOff` 0x15A3D38、`Forest` 0x15A3D48、`Stealth` 0x15A3D50、`ForceRevealed` 0x15A3D58、`NoMoreAmmoOn` 0x15A3D68、`NoMoreAmmoOff` 0x15A3D78、`InBuilding` 0x15A3D88、`NotRevealed` 0x15A3D94、`Cowering` 0x15A3DA0、`DeactivateAllMode` 0x15A3DAC。
- `DeactivateAllMultiRenderTypeMaterialPack` 全 EXE 只在 **0x15A3CB8** 出现 1 次——在前一类 `TBase_Apparence_Constante` 的字段块（0x15A3A98 起）里，是共用字符串；所以类名后只连续列 11 个名字并不代表第 12 个缺失。
- 类型名 0x1AA7BC0 `. ?AVTParamShaderModifier_Constante@Eugen@@`；0x1AA7BF8 `.?AV?$TSingleton@VTParamShaderModifier_Constante@Eugen@@$0A@@Meta@Eugen@@`；`archive/shelved/reverse_engineering/re_rtti.txt` L6762–6763。同段 L6760–6761 是 `TBase_Apparence_Constante` 及其 TSingleton。
- EXE 全文件搜 `ShootVideoModeDisabled` = **0**（它只是 NDF 路径/TRAN token）；`ParamShaderModifier_Constante` 3 次（字段块 1 + RTTI 2）；`DeactivateAllMultiRenderTypeMaterialPack` 1 次。
- NDF 的 12 个属性与 EXE 字段块一致（11 个状态名 + 复用的第 12 个名字）；EXE 里没有本类额外的可写属性。

## 8. 跨构建稳定性

方法：`core/edat.py` 读 `data/orig/_ndfL_{48574,58710,116084,130278,131544}.orig` 的 `pc/ndf/patchable/gfx/everything.ndfbin`，`core/ndf.py` + IMPR 同法解析。

| 构建 | TRAN 数 | class_id | 实例 id | props | 与当前一致？ |
|---|---:|---:|---:|---:|---|
| 48574 | 15098 | 40 | 16438 | 12 | 是（目标 16439–16449；slot45 同路径） |
| 58710 | 15653 | 40 | 17377 | 12 | 是（17378–17388；slot45 同路径） |
| 116084 | 15653 | 40 | 17578 | 12 | 是（17579–17589；slot45 同路径） |
| 130278 | 16219 | 40 | 18517 | 12 | 是 |
| 131544 | 16219 | 40 | 18517 | 12 | 是（当前） |

结论：本类 5 个构建均为 class 40、单实例、top=True、prop id 211–222、11 OREF 1:1 + 第 12 个 import slot 45 → `$/M3D/Scene/ShootVideoModeDisabled`；`n.trans[42..47]` 的名字在这 5 个构建也完全相同（…Forest、…Forest_Stealth、…Ghost、ShootVideoModeDisabled）。**对象 id 变化是唯一不稳定项**。

## 9. 它纠正了什么（旧档 / E-001 的补充）

1. **TParamShaderModifierAnimatedDescriptor 深档**（JSON `relations.global_constant.fields`、pitfalls 第 12 条；MD §2/§7）：它写第 12 字段 = `TRAN[45] MultiRenderTypeMaterialPack_Forest_Stealth`。**更正**：raw 45 是 import slot；IMPR[45] = `$/M3D/Scene/ShootVideoModeDisabled` → scene.ndfbin #1040 TEugBMutableFloat(Value=1.0)。该档其余关于 #18517 的 11 槽/入边/TSingleton 结论不变。
2. **TBase_Apparence_Constante 深档**（JSON 中 `DeactivateAllMultiRenderTypeMaterialPack` 的 meaning/`TRAN 全局使用` 等；MD L45/L130/L166/L175）：同名字段 `#18515.DeactivateAllMultiRenderTypeMaterialPack` 的 `TRAN[45] = MultiRenderTypeMaterialPack_Forest_Stealth`、与 #18517 “同值/同 token” 应改为：“两者都写 import slot 45，IMPR[45] = $/M3D/Scene/ShootVideoModeDisabled（scene #1040 TEugBMutableFloat Value=1.0）”；不是材质包，不是 TRAN。
3. **E-001 补充**里 “TBase_Apparence_Constante 的材质包字段 … 字段名与路径名吻合，不是错位” 需按字段重核：按 IMPR，
   - `MultiRenderTypeMaterialPack_Forest` raw 42 → `$/M3D/Shader/MultiRenderTypeMaterialPack_Forest` ✔
   - `…ForestStealth` raw 43 → `…/MultiRenderTypeMaterialPack_Forest_Stealth` ✔
   - `…OnWater` raw 46 → `…/MultiRenderTypeMaterialPack_OnWater_Damage`（大致对应）
   - `…GhostUnit` raw 40 → `…/MultiRenderTypeMaterialPack_Ghost_Damage` ✘
   - `…GhostBuilding` raw 41 → `…/MultiRenderTypeMaterialPack_Ghost_Damage_CampWithInvDistAttenuation` ✘
   - `…Stealth` raw 44 → `…/MultiRenderTypeMaterialPack_Ghost` ✘
   - `…InBuilding` raw 42 → `…/MultiRenderTypeMaterialPack_Forest` ✘
   - `…InBuildingStealth` raw 43 → `…/MultiRenderTypeMaterialPack_Forest_Stealth` ✘
   - `DeactivateAllMultiRenderTypeMaterialPack` raw 45 → `$/M3D/Scene/ShootVideoModeDisabled` ✘（不是材质包）
   所以“旧错位结论全部撤销”过头了：只有部分字段对齐，至少 `DeactivateAll…` 的第 45 槽不是材质包。建议由 lead 另立条目逐项修订。
4. **附带（不在本类范围）**：`TBaseUniteConstantes #18529.VisibilityRangeInfanterie` 旧写 `TRAN[47] ShootVideoModeDisabled`；按 E-001 的 IMPR 应为 slot 47 → `$/GFX/Visibility/AllRanges/Zoom34_Infanterie_Low`（字段中文名“步兵可见范围”反而对上了）。旧显示只是 `n.trans[47]` 的巧合。

## 10. 坑（pitfalls）

1. **别用 `n.trans[45]` 读第 12 字段**。它恰好与字段名同字，是最容易“自洽地读错”的字段；真值必须走 IMPR。
2. **表编辑器显示/写回**：`table_store.value_json` 返回 `{"$tran":...}`、编辑框 `tran:MultiRenderTypeMaterialPack_Forest_Stealth`。原样写回碰巧仍是 raw 45（因为 n.trans 下标也=45），但写任何别的 `tran:NAME` 就把 raw 改成 n.trans 下标（如 `…Ghost` → 46 → IMPR[46] = `$/M3D/Shader/MultiRenderTypeMaterialPack_OnWater_Damage`）。display-only。
3. `NdfEditor.set_scalar` 对 `0xAAAAAAAA` 抛 TypeError；要改 import 只能 patch 4 字节 u32（偏移 1,251,319 / body 1,251,279）并重建容器。
4. #18517 是 `top=True`、0 入边、TSingleton 的全局单例（EXPR 名）。**不是孤儿**；别删/别乱接；不在任何单位 Modules；`/unit` 不可达。
5. **全局**：改 #18517 任一字段、或改任一目标描述符，全游戏生效；没有 per-unit 版本。实验只在完整副本上做。
6. 11 个 OREF 是 `(对象 id, class id=41)` 的 8 字节值，不是 TRAN/数字。别把 class 41 当 id。写回用 `@id`（表编辑）或 8 字节 id。
7. 每个目标描述符只被 #18517 的对应字段引用 1 次；`Forest` #18520 与 `InBuilding` #18525 五值全同却是两个对象。
8. 槽名与玩法混淆：`Stealth` ≠ `UnitStealthBonus`/`TGameplayTerrain.StealthBonus`；`UberstressOn/Off` 与 intel `UberStressed`、`NoMoreAmmoOn/Off` 与 `OutOfAmmo` 仅命名呼应；`Cowering` 与 `TBase_Apparence_Constante.Cowering_Show/SeuilActivation` 只是同一外观系统线索。
9. `TBase_Apparence_Constante #18515` 的同名字段也写同一个 import slot45/同一个 scene 浮点，但那是**另一个对象里的另一个 u32**；改 #18517 的字段不改 #18515。两类的字段之间没有引用。#18515 的 9 个材质包字段 ≠ 本类的 11 个状态槽。
10. `DeactivateAllMultiRenderTypeMaterialPack` 的真实目标并不叫 MaterialPack——别按名字去找材质包/改 `MultiRenderTypeMaterialPack_*`；`ShootVideoModeDisabled` 也不在 EXE 字符串里（只在 NDF path）。
11. 全库 375 类里还有 144 个单实例类；同型 TSingleton 还有 #18515、#18529。单实例 ≠ 唯一引用。
12. 12/12 字段全填，没有缺省样本；清空槽/指向异类/空引用会怎样未测（可能崩溃），别随意试。
13. 跨构建 id 不稳定（16438→…→18517）；prop id 211–222 与 slot 45 稳定。
14. EXE 里第 12 个字段名字符串是**借用**前一类字段块的（全 EXE 1 次，0x15A3CB8），类名后只列 11 个状态名，不代表少了本字段。

## 11. 实验规格（全部 `not_run`；由 lead 统一测试通道执行，子 Agent 不启动游戏）

| id | 改法（都在完整副本上） | 判读 |
|---|---|---|
| **PSMC-T1** | 只把 #18520.ColorStart 与 ColorEnd 从 (0,0,0,0.6) 改成 (1,0,0,1)；进战斗让地面车辆进出森林，与基线录屏对照 | 有红色变化 → `#18517.Forest→#18520` 被消费；无变化 → Forest 可能只走材质包/槽未启用 |
| **PSMC-T2** | 交换 #18517.Forest 与 #18517.Stealth 的 OREF：(18520,41)↔(18521,41)；分别进入森林/隐蔽状态 | 外观随目标描述符互换 → 槽名只是键；不变 → 引擎另有按字段名逻辑或状态不查此表 |
| **PSMC-T3** | 只把 #18517 第 12 字段的 import slot 45→43（`…MultiRenderTypeMaterialPack_Forest_Stealth`）或 42，重建后加载/进战斗 | 加载失败或行为变化 → 字段确被当 import 读；变材质包外观 → 按材质包消费。类型从 TEugBMutableFloat 变 TMultiRenderTypeMaterialPack，可能报错，只在副本上做 |
| **PSMC-T4** | 改 scene.ndfbin #1040.TEugBMutableFloat.Value 1.0→0.0（另一轮→2.0），everything 不动；进战斗/回放/拍照/部署等可能触发 DeactivateAll/ShootVideoMode 的情形 | 有可见差异 → 最终消费 scene 浮点（且 3 处消费者共享）；无差异 → 触发条件未找到或浮点未被读 |
| **PSMC-T5** | 把 #18517 的 Forest 属性（prop 213）整条删除（NDF 允许稀疏实例），重建后进森林 | 正常只是无 Forest 着色 → 槽可缺省；加载报错/崩溃 → 11 槽必填 |
| **PSMC-T6** | 静态：TableStore 对 #18517 第 12 字段读 `value_json`（`$tran=...Forest_Stealth`）/`edit_text`（`tran:...`）；原样写回应仍 raw 45；改 `tran:MultiRenderTypeMaterialPack_Ghost` 后应 raw 46 → IMPR[46]=`…OnWater_Damage` | raw 46 却显示 OnWater 材质包 → `tran:` 编辑路径与 import 错位，不能写；改走 u32 slot。本轮只读验证了输出、未写 table_edits |

## 12. 不确定 / open questions

- 引擎如何拿到 #18517：TSingleton 静态单例，还是按 EXPR `$/GFX/Everything/ParamShaderModifier_Constante`？无引用/import/代码 xref；未实测。
- 11 个槽各自触发条件/持续时间（UberstressOn/Off、NoMoreAmmoOn/Off、Forest、Stealth、InBuilding、Cowering、ForceRevealed、NotRevealed、DeactivateAllMode）；是否所有单位/地图都走同一张表？11 槽是否全部被消费？
- `DeactivateAllMultiRenderTypeMaterialPack` → scene `TEugBMutableFloat ShootVideoModeDisabled`（Value=1.0）的语义：为什么字段名是 MaterialPack，目标却是 Scene 浮点？“DeactivateAll”到底停用什么？0/1 哪个是关？谁在读/写这个浮点？
- `ShootVideoModeDisabled` 与同文件另 5 个 TEugBMutableFloat（ShadowRange、TramageFactorForPostProcess、ToneMappingTerrainToHQTransitionIntensity、BlurForModalWindowFactor、HazeTerrainToHQTransitionIntensity）同族；游戏何时改它？
- `TBase_Apparence_Constante #18515` 与本类是否由同一状态机同时驱动（一个选材质包、一个选参数动画）？还是其中一个已不生效？两者无 OREF。
- #18515 的 9 个材质包字段按 IMPR 仍有多个字段名与路径不对应（见 §9-3）；是原版刻意复用/错配还是历史遗留？E-001 的概括要逐项重核。
- 清空槽 / 指向异类 / 空引用会怎样？12/12 无缺省样本。
- 槽名 vs 目标：引擎是否只按目标对象，还是也按字段名另有逻辑（PSMC-T2 未跑）。
- `DeactivateAllMode` 无颜色、`NotRevealed` 的 (−1,−1,−1,1) 是否为特殊编码（禁用/重置）？缺省值是什么？
- import slot 45→42/43/46 是否加载安全？（目标类型不同）未测。
- 是否有未发现的 per-unit 覆盖入口或同族其它常量类参与这条链？
- 旧档里还有多少 `n.trans` 误读需要按 IMPR 批量重核（lead 决定）。

## 13. 复现要点

```python
import sys, struct
sys.path.insert(0, 'core'); import ndf
n = ndf.load('data/ndf/everything.ndfbin')
cid = n.classes.index('TParamShaderModifier_Constante')      # 40
objs = [o for o in n.objects if o.class_id == cid]            # [18517]
o = n.objects[18517]; print(o.top, o.offset)                  # True 1251083
print([(pid, n.properties[pid].name, hex(v.type), v.value) for pid, v in o.props])
print(n.data[o.offset:o.offset+244].hex(' '))                 # 末字段 09 00 00 00 aa aa aa aa 2d 00 00 00
# IMPR ReferenceTree
off, size = n.section('IMPR'); blob = n.data[off:off+size]; imp = {}
def walk(o, path, vis):
    if o in vis: return
    vis.add(o); tok, slot, count = struct.unpack_from('<III', blob, o)
    if tok != 0xFFFFFFFF: path = path + [n.trans[tok]]
    if slot != 0xFFFFFFFF: imp[slot] = '/'.join(path)
    for k in range(count): walk(o+12+struct.unpack_from('<I', blob, o+12+4*k)[0], path, vis)
walk(0, [], set()); print(imp[45])     # $/M3D/Scene/ShootVideoModeDisabled
print(n.trans[45])                    # MultiRenderTypeMaterialPack_Forest_Stealth  ← 诱饵
# scene.ndfbin：game_data.GameData() 读 pc/ndf/nonpatchable/system3d/scene.ndfbin
# 对象 #1040 = TEugBMutableFloat，Value=1.0；EXPR[1040] == '$/M3D/Scene/ShootVideoModeDisabled'
# 表编辑器显示 = {'$tran':'MultiRenderTypeMaterialPack_Forest_Stealth'} / 'tran:...'（仅显示）
```

- 写 import 的 u32 位置：解码体 **1,251,319**；NdfEditor body 偏移 **1,251,279**（header 40 B）。
- `data/ndf/everything.ndfbin` 1,578,004 B；解码后 21,188,634 B；class 375 / prop 1,996 / object 126,019 / top 30,258 / IMPR 328 / import 引用 13,043 / OREF 槽 385,812。

## 14. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md` §2；`docs/UNIT_SCHEMA.md:509`；`docs/NDF_DATA_GRAMMAR.md:46–69`。
- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65…c2c8`）；`data/orig/WarGame3.exe.orig`（`fe70e785…ecde`）；`data/orig/NDF_Win_131544.orig` 内的 `scene.ndfbin`（经 `core/game_data` 读）。
- `docs/modules/DEEP_ERRATA.md` E-001（+ 补充）；`archive/research/WRG-Patcher-src/.../NativeValueLayout.h` L94–99、`ReferenceTree.h` L88–117。
- `archive/shelved/reverse_engineering/re_rtti.txt:6760–6763`；`archive/shelved/bigmek_data/schema/class_schema_all.json` › 本类（旧审计 1 object/12 props）。
- 同目录深档：`TParamShaderModifierAnimatedDescriptor`（目标、入边、11 个值）、`TBase_Apparence_Constante`（同型 TSingleton、同名字段、材质包字段）、`TBaseUniteConstantes`（#18529 的 import 交叉验证）、`TVisibilityModuleDescriptor`（Stealth 不是玩法隐蔽）。
- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md` 与 `archive/research/rd_mod-src/development/docs/*.md`：grep 无本类/字段；`docs/modules/03-visual.md`、`00-overview.md` 也无命中（旧浅层视觉篇没覆盖本类）。
- 旧审计 `archive/shelved/bigmek_data/schema/class_schema_all.json`、`archive/shelved/docs/COMPONENT_AUDIT.md` 等只作计数旁证。
- **web_search**（`"TParamShaderModifier_Constante"`、`"ParamShaderModifier" Wargame Red Dragon`、`"ShootVideoModeDisabled" Eugen`、`"DeactivateAllMultiRenderTypeMaterialPack"`、`Wargame Red Dragon NDF "UberstressOn"`）：无相关权威结果（仅无关的 SwiftShader 源码、PCGamingWiki 等）。社区没有该类的字段说明；本档语义全部来自数据与命名推断，未实机验证。
