# TBase_Apparence_Constante · 外观全局常量（材质包 / 畏缩阈值 / 不透明层）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-baseapparence` · 状态 **needs_test** · 置信度 **推测**
> （结构、计数、填充、值分布、引用：`data/ndf/everything.ndfbin` 全量重算；类名/字段名：`WarGame3.exe.orig` 字符串与 RTTI；材质包本体：`pc\ndf\nonpatchable\system3d\shaders.ndfbin`；跨 5 个历史构建对照。**未改 NDF、未启动游戏；tests 全部 not_run。**）
>
> 机器可读版：[TBase_Apparence_Constante.json](../../../data/modules/deep/TBase_Apparence_Constante.json)。
> 主数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN）；EXE：`data/orig/WarGame3.exe.orig`（SHA-256 `fe70e785b8961a4f579f49111d3f319863ace0170395471c984591b50482ecde`）。

## 0. 一句话

**它是一整份“外观全局常量”单例**：9 个 `TransTableReference` 按外观状态给出 `MultiRenderTypeMaterialPack` 材质包名，`Cowering_Show` / `Cowering_SeuilActivation` 管“畏缩（cowering）”外观的开关与阈值，`ViewVariantDescriptor → #18516` 指定一个 `TViewVariantDescriptor`（`RenderLayerName=Calque_Opaque`）。`everything.ndfbin` 里只有 **#18515** 一个实例（class_id 39，top=True，**0 条 ObjectReference 入边**），不挂任何单位；RTTI 有 `TSingleton<TBase_Apparence_Constante>`，引擎按类加载它。改一个字段就是在改全游戏外观常量。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 / class_id | `TBase_Apparence_Constante`，everything.ndfbin 里 **class_id 39** |
| 实例 | **1 个**：`#18515`（无 debug 名，top=True） |
| 声明属性 | **12 个**（prop id 199–210），全部 12/12 有值 |
| 类型 | 9 × TransTableReference、1 × ObjectReference、1 × Bool、1 × Float32 |
| 出边 | **1 条 ObjectReference** → `TViewVariantDescriptor #18516`；**9 条 TRAN**（7 个不同 token：40–46） |
| 入边 | **0 条 ObjectReference**（全库 126,019 个对象、所有 List/MapList/Map 的 key 与 value 递归扫描） |
| 对象闭包 | `#18515 → {#18515, #18516}`（2 个对象）；T-34 的 295 对象闭包含不到它俩 |
| 共享 | 它是全局单例，一切经由它；`#18516` 全库仅 1 条入边（来自 #18515）。9 个材质包字段中有 2 对共用 token（42、43），但没有第二个对象共享本类 |
| T-34 | **不可达**（0 入边；25 条 Modules 里没有本类；editor project 里也没有） |
| 旧“使用单位数” | 0（对象图口径）；若引擎按类读取，则理论上作用于全部 2,204 个 `TUniteAuSolDescriptor` / 2,641 个 `TUniteDescriptor` |
| 状态 | `needs_test`：结构与值确定，运行时语义未实测 |

## 2. 它做什么（what_it_does）

### 2.1 全局单例，不是模块

- `everything.ndfbin` 的 `class_id 39` 只有 `#18515` 一个对象，`top=True`，并且**全库没有任何 ObjectReference 指向它**。
- RTTI：`re_rtti.txt:6760` `TBase_Apparence_Constante@Eugen@@`，`:6761` `TSingleton<TBase_Apparence_Constante@Eugen@@>`。这与 `TParamShaderModifier_Constante #18517`、`TBaseUniteConstantes #18529` 完全同型（都是单实例、top=True、0 入边、TSingleton）。**别把它当孤儿删掉，也别在对象图里找它的父。**
- `top=True` 本身不是“在用”证据（全库有 30,258 个 top=True 对象；TViewVariantDescriptor 深档也提醒 top 不可靠）；真正的根据是 TSingleton RTTI + `TBase_Apparence_Constante` 这个类名 + 字段语义 + 5 个构建都稳定存在。

### 2.2 12 个字段分三组

1. **材质包组（9 个 TransTableReference）**：`MultiRenderTypeMaterialPack_GhostUnit` / `_GhostBuilding` / `_Forest` / `_ForestStealth` / `_Stealth` / `_InBuilding` / `_InBuildingStealth` / `DeactivateAllMultiRenderTypeMaterialPack` / `_OnWater`，取值为 TRAN[40…46] 里的 `MultiRenderTypeMaterialPack*` 名字（有两个根本不是材质包名，见 §3/§6）。
2. **畏缩组（2 个）**：`Cowering_Show = True`、`Cowering_SeuilActivation = 450.0`。
3. **渲染层组（1 个 ObjectReference）**：`ViewVariantDescriptor → #18516 TViewVariantDescriptor { RenderLayerName : 'Calque_Opaque' }`。

### 2.3 与 TParamShaderModifier_Constante #18517 的分工（推测）

`TParamShaderModifier_Constante #18517`（class 40，唯一实例，TSingleton，0 入边）的 11 个 ObjectReference 指向 `#18518–#18528`，槽名是 `UberstressOn/UberstressOff/Forest/Stealth/ForceRevealed/NoMoreAmmoOn/NoMoreAmmoOff/InBuilding/NotRevealed/Cowering/DeactivateAllMode`；第 12 个字段 `DeactivateAllMultiRenderTypeMaterialPack` 是 **TRAN[45] `MultiRenderTypeMaterialPack_Forest_Stealth`**，与 #18515 的同名字段**同一个 token**。

两者状态词汇重叠（Forest / Stealth / InBuilding / Cowering / ForceRevealed / DeactivateAll），最自然的理解是：**#18515 决定各状态用哪个“多渲染类型材质包”，#18517 决定该状态变化时叠加的 4 通道动画着色器参数怎么随时间变化**。但两者之间**没有 ObjectReference**，配合方式未证；EXE 里 `UberStressed` / `OutOfAmmo` 等 intel 状态词也只是命名呼应。

### 2.4 为什么 T-34 链上没有它

T-34 #19914 的 ObjectReference 闭包共 **295** 个对象，不含 `#18515/#18516`；T-34 的 25 条 `Modules` 也不含本类（它不是模块）。若引擎在渲染时按类读取 #18515，T-34 及所有单位的外观都会间接受这些全局字段影响——这属于运行时推测，数据上没有引用。

## 3. 十二个声明属性（全部）

`everything.ndfbin` 的 PROP 表中 `class_id=39` 的 12 行（199–210）；全部 `used=1 / total=1`（fill=1.0），**没有缺省/未填属性**，也没有声明之外的属性被写入。

| # | 属性（prop id） | 类型 | 实际值（唯一实例 #18515） | 含义 / 典型值 | 改法 / 坑 |
|---:|---|---|---|---|---|
| 1 | `MultiRenderTypeMaterialPack_GhostUnit` (199) | TransTableReference | **TRAN[40] `SoundServiceVolumes`** | 幽灵单位（放置预览）材质包；但值不是 shaders 的 18 个 `MultiRenderTypeMaterialPack_*` 名之一，全库只有本字段用 TRAN40 | 写 `tran:…`；可试真名 `MultiRenderTypeMaterialPack_Ghost`。不要改 TRAN[40] 表项 |
| 2 | `MultiRenderTypeMaterialPack_GhostBuilding` (200) | TransTableReference | **TRAN[41] `soundServicesVolumesDescriptor`** | 幽灵建筑材质包；同样不是 shaders 里的材质包名；全库只有本字段用 TRAN41 | 同上，候选 `MultiRenderTypeMaterialPack_Ghost_Damage` 等 |
| 3 | `MultiRenderTypeMaterialPack_Forest` (201) | TransTableReference | **TRAN[42] `MultiRenderTypeMaterialPack_Ghost_Damage`** | “森林”材质包；与 InBuilding 共用 42 | 别按名字改成 44 `Forest`（未证哪个才对）；可与 43/44/45/46 对照 |
| 4 | `MultiRenderTypeMaterialPack_ForestStealth` (202) | TransTableReference | **TRAN[43] `MultiRenderTypeMaterialPack_Ghost_Damage_CampWithInvDistAttenuation`** | “森林+隐蔽”材质包；与 InBuildingStealth 共用 43 | 同上；一次改一个字段 |
| 5 | `MultiRenderTypeMaterialPack_Stealth` (203) | TransTableReference | **TRAN[44] `MultiRenderTypeMaterialPack_Forest`** | “隐蔽”材质包；值名是 Forest | 别急着“更正”，5 个构建都如此 |
| 6 | `Cowering_Show` (204) | Bool | **True** | 畏缩外观总开关（推测）；游戏里有 `t_accroupi_vise_cowering` 等动画名，`#18517.Cowering→#18527` 是深色遮罩参数 | Bool；全局开关，改 False 影响所有单位，先副本+录屏对照 |
| 7 | `Cowering_SeuilActivation` (205) | Float32 | **450.0** | 畏缩激活阈值（Seuil=阈值）；450 与压制值域相称（SuppressDamages 常见几十~几百、MaxSuppressionDamages 800–4000、Stun 300），但单位未证 | 直接写 Float32；别当秒/米。可试 0 / 50 / 4500 三档 |
| 8 | `MultiRenderTypeMaterialPack_InBuilding` (206) | TransTableReference | **TRAN[42] `MultiRenderTypeMaterialPack_Ghost_Damage`** | “建筑内”材质包；与 Forest 同值但独立字段 | 改这里不动 Forest，反之亦然 |
| 9 | `MultiRenderTypeMaterialPack_InBuildingStealth` (207) | TransTableReference | **TRAN[43] `MultiRenderTypeMaterialPack_Ghost_Damage_CampWithInvDistAttenuation`** | “建筑内+隐蔽”材质包；与 ForestStealth 同值 | 同 ForestStealth |
| 10 | `DeactivateAllMultiRenderTypeMaterialPack` (208) | TransTableReference | **TRAN[45] `MultiRenderTypeMaterialPack_Forest_Stealth`** | “全部停用”材质包；与 `#18517.DeactivateAll…` 同 token；全库 3 条引用 | 只改本字段不改 #18517；**别改 TRAN[45] 本身**（还会连累 #113869） |
| 11 | `MultiRenderTypeMaterialPack_OnWater` (209) | TransTableReference | **TRAN[46] `MultiRenderTypeMaterialPack_Ghost`** | “在水面”材质包；全库仅此字段 | 写 `tran:…`；可用两栖/水面单位对照 |
| 12 | `ViewVariantDescriptor` (210) | ObjectReference | **→ #18516 `TViewVariantDescriptor`**（唯一属性 `RenderLayerName='Calque_Opaque'`，STRG 5888） | 本类唯一对象边；给全外观选“主不透明层”（推测） | 写 `@18516`；可用克隆 #18516 改层名或指向同类已有 VVD；目标层名必须在当前场景存在 |

### 3.1 三个非材质包字段

- **`Cowering_Show` / `Cowering_SeuilActivation`**：与 cowering 相关的两条线索都只是旁证，不是直接引用——（a）字符串表有 `t_accroupi_vise_cowering`、`b_accroupi_vise_cowering`、`t_recharge_cowering` 等动画名；（b）`TParamShaderModifier_Constante.Cowering → #18527`：Priority −1、ColorStart (0,0,0,1)、ColorEnd (0.1,0.1,0.1,1)、DureeIn/Out 0.3、Lissage True。
- **`ViewVariantDescriptor`**：按照 [TViewVariantDescriptor.md](TViewVariantDescriptor.md)，#18516 的 `RenderLayerName='Calque_Opaque'` 会在当前场景 `TScene3D.RenderLayers` 中按名解析：主场景 `Scene_3D_Principale #42` 的 78 层里排第 20 位（TRenderLayer #83），`DynamicCampaignShadingScene #46` 第 21 位（#168）；层实体在 `system3d\scene.ndfbin`（200 个 TRenderLayer / 118 个名字；`Calque_Opaque` 在 scene 里有 7 个同名对象）。#18516 全库只有 1 条入边，就是 #18515。

## 4. 唯一实例 #18515 的原始转储

```text
TBase_Apparence_Constante #18515  (12 properties set; top=True)
  MultiRenderTypeMaterialPack_GhostUnit             TRAN[40] SoundServiceVolumes
  MultiRenderTypeMaterialPack_GhostBuilding         TRAN[41] soundServicesVolumesDescriptor
  MultiRenderTypeMaterialPack_Forest                TRAN[42] MultiRenderTypeMaterialPack_Ghost_Damage
  MultiRenderTypeMaterialPack_ForestStealth         TRAN[43] MultiRenderTypeMaterialPack_Ghost_Damage_CampWithInvDistAttenuation
  MultiRenderTypeMaterialPack_Stealth               TRAN[44] MultiRenderTypeMaterialPack_Forest
  Cowering_Show                                     Bool     True
  Cowering_SeuilActivation                          Float32  450.0
  MultiRenderTypeMaterialPack_InBuilding            TRAN[42] MultiRenderTypeMaterialPack_Ghost_Damage
  MultiRenderTypeMaterialPack_InBuildingStealth     TRAN[43] MultiRenderTypeMaterialPack_Ghost_Damage_CampWithInvDistAttenuation
  DeactivateAllMultiRenderTypeMaterialPack          TRAN[45] MultiRenderTypeMaterialPack_Forest_Stealth
  MultiRenderTypeMaterialPack_OnWater               TRAN[46] MultiRenderTypeMaterialPack_Ghost
  ViewVariantDescriptor                             -> TViewVariantDescriptor #18516
```

典型样本链（全库唯一，就是它自己）：

```text
[全局单例，无父] TBase_Apparence_Constante #18515  (class 39, top=True, 0 in)
  ├─ 9 个 TransTableReference → TRAN[40..46]（名称，不是对象）
  └─ ViewVariantDescriptor → TViewVariantDescriptor #18516  (RenderLayerName='Calque_Opaque')
                                └─（按名解析）scene.ndfbin / Scene_3D_Principale #42 第 20 层 TRenderLayer #83
```

## 5. 引用关系与分布

### 5.1 出边

| 出边 | 数量 | 目标 |
|---|---:|---|
| ObjectReference | **1** | `TViewVariantDescriptor #18516` |
| TransTableReference | **9**（去重 7） | TRAN 40, 41, 42, 43, 44, 42, 43, 45, 46（按属性顺序） |
| Bool / Float32 | 2 | True / 450.0 |
| List / MapList / Map | 0 | — |

`TransTableReference` **不是**对象指针：它们指向 TRAN 字符串表项。材质包对象不在 everything 的对象图里（见 §6），因此不能写成 `@id`。

### 5.2 入边

**0 条。** 对 126,019 个对象、1,996 个属性的所有值（含 List / MapList / Map 的 key 与 value）递归扫描，没有 ObjectReference 指向 #18515；全库 `Reference`（0x09）类型的值数量为 0。全库唯一指向 #18516 的边就是 `#18515.ViewVariantDescriptor`。

### 5.3 全局 TRAN 用量（everything 全对象递归）

| TRAN | 名字 | 全库引用数 | 谁在用 |
|---:|---|---:|---|
| 40 | `SoundServiceVolumes` | 1 | #18515.GhostUnit |
| 41 | `soundServicesVolumesDescriptor` | 1 | #18515.GhostBuilding |
| 42 | `MultiRenderTypeMaterialPack_Ghost_Damage` | 2 | #18515.Forest、#18515.InBuilding |
| 43 | `MultiRenderTypeMaterialPack_Ghost_Damage_CampWithInvDistAttenuation` | 2 | #18515.ForestStealth、#18515.InBuildingStealth |
| 44 | `MultiRenderTypeMaterialPack_Forest` | 1 | #18515.Stealth |
| 45 | `MultiRenderTypeMaterialPack_Forest_Stealth` | 3 | #18515.DeactivateAll、**TParamShaderModifier_Constante #18517.DeactivateAll**、TTacticalMapScreenShotGenerationHelper #113869.InterfaceValuesToHide[0] |
| 46 | `MultiRenderTypeMaterialPack_Ghost` | 1 | #18515.OnWater |

除 TRAN[45] 外，这 7 个 token 全库都只被本类使用（42/43 各有两条但同属 #18515）。要“换材质包”请改字段里的 TRAN 下标/名，**不要改 TRAN 表项**。

### 5.4 T-34 与共享

- T-34 #19914 闭包 295 个对象：不含 #18515、#18516。
- #18516 的入边只有 1 条（#18515），但它 **top=True**；它自身只有一个 TableString，没有对象出边。
- `data/editor/project.json`：1 unit（T-34）/ 206 modules / 3 external；搜索 `18515`、`18516`、`Base_Apparence` 均 0 次。`core/deep_clone.py:19–32` 的 `CLONE_CLASSES`（12 个类）不含本类。
- 同型全局单例：`TParamShaderModifier_Constante #18517`（class 40）、`TBaseUniteConstantes #18529`（class 42）。

## 6. 材质包本体：`shaders.ndfbin` 里的 `TMultiRenderTypeMaterialPack`

`TMultiRenderTypeMaterialPack` **不在** everything 的 375 类里。它在另一份 NDF：

- 从 `data/orig/_ndfL_131544.orig` 解出 **`pc\ndf\nonpatchable\system3d\shaders.ndfbin`**（40,243 B；153 类 / 1,532 对象 / 323 属性 / 1,334 字符串 / 511 TRAN）。
- 类声明 2 个属性：`MultiRenderTypeMaterialPackDico`（MapList：`TRenderType → TMaterialPack_Static`）、`FallbackMultiRenderTypeMaterialPack`（ObjectReference → TMultiRenderTypeMaterialPack）。
- **19 个对象**（#1195–#1212、#1472），**11 个 `TRenderType`**：`Normal`、`Picking`、`DepthShadow`、`ScreenSpeed`、`Reflection`、`ImposterWorld`、`ImposterWorld_DepthShadow`、`Normal_DynamicCampaign`、`Reflection_DynamicCampaign`、`ImposterSurfaceWorld`、`ImposterSurfaceWorld_DepthShadow`。每个包用 `MultiRenderTypeMaterialPackDico`（MapList）把若干种 `TRenderType` 映射到 `TMaterialPack_Static`；**不是每个包都映射全部 11 种**（多数只映射 1–3 项，常见只映射 `Normal`；只有 #1195/#1196 各 11 项）。19 个包中 15 个有 `FallbackMultiRenderTypeMaterialPack`（#1195/#1196/#1212/#1472 没有）。
- **19 个 TRAN 名**（文件内 TRAN[463–480] + TRAN[510] `Fake`）：`Default`、`Null`、`Ghost`、`Ghost_Damage`、`Damage`、`CampWithDistAttenuation`、`Damage_CampWithDistAttenuation`、`Ghost_Damage_CampWithInvDistAttenuation`、`Ghost_CampFort`、`Forest`、`Forest_Stealth`、`OnWater_Damage`、`MeshBucketedLevelBuild`、`MeshBucketedLevelBuild_WithoutReflection`、`NonMeshBucketedLevelBuild`、`NonMeshBucketedLevelBuild_WithoutReflection`、`OnlyReflection`、`DepictionViewer_Vehicule`、`Fake`。
- NDF 里**没有**“名字→材质包对象”的注册表：19 个对象只有 dico/fallback，没有名字属性；全库 ObjectReference 扫描也没找到注册表。19 个对象与 19 个 TRAN 名数量相同，疑由引擎按对象顺序/内置表解析。若按顺序对齐（1195…1212,1472 ↔ 463…480,510），则 1195=Default、1196=Null、1197=Ghost、1198=Ghost_Damage、1202=Ghost_Damage_CampWithInvDistAttenuation、1204=Forest、1205=Forest_Stealth、1472=Fake；旁证是 `OnlyReflection`(#1211) 的 Fallback 指 #1196（按序为 Null）、其余大多 Fallback→#1195（Default）。**这条对齐只是推断。**

### 6.1 本类 9 个字段所解析到的名字是否存在

| 字段 | TRAN 名 | shaders 的 18 个 `MultiRenderTypeMaterialPack_*` 里有吗 |
|---|---|---|
| GhostUnit | SoundServiceVolumes | ❌ 不在（该文件字符串/TRAN 里没有 Sound*） |
| GhostBuilding | soundServicesVolumesDescriptor | ❌ 不在 |
| Forest | MultiRenderTypeMaterialPack_Ghost_Damage | ✅ |
| ForestStealth | MultiRenderTypeMaterialPack_Ghost_Damage_CampWithInvDistAttenuation | ✅ |
| Stealth | MultiRenderTypeMaterialPack_Forest | ✅ |
| InBuilding | MultiRenderTypeMaterialPack_Ghost_Damage | ✅ |
| InBuildingStealth | MultiRenderTypeMaterialPack_Ghost_Damage_CampWithInvDistAttenuation | ✅ |
| DeactivateAll | MultiRenderTypeMaterialPack_Forest_Stealth | ✅ |
| OnWater | MultiRenderTypeMaterialPack_Ghost | ✅ |

**名字不按字段名一一对应**：Forest 和 InBuilding 都指向 `Ghost_Damage`；ForestStealth 和 InBuildingStealth 都指向 `Ghost_Damage_CampWithInvDistAttenuation`；Stealth 指向 `Forest`；DeactivateAll 指向 `Forest_Stealth`；OnWater 指向 `Ghost`；GhostUnit/GhostBuilding 甚至不是材质包名。这种关系跨 5 个历史构建完全一致，而且同名的 `TParamShaderModifier_Constante.DeactivateAllMultiRenderTypeMaterialPack` 也取 TRAN[45] —— 更像原版长期约定/遗留，而不是本版笔误。**不要仅因名字不匹配就去“修”。**

### 6.2 同名 / 相似字段的对照

| 类.字段 | 引用数 | 全库值 |
|---|---:|---|
| `TApparenceModelModuleDescriptor.DefaultMultiRenderTypeMaterialPack` | 2,216 | 全 TRAN[90] `CommonTexture_MotherCountryFlag_CHI` |
| `TWeaponModelHolder.DefaultMultiRenderTypeMaterialPack` | 372 | 全 TRAN[91] `CommonTexture_MotherCountryFlag_FIN` |
| `TGfxLevelBuildGeoDatabaseModification.DefaultMultiRenderTypeMaterialPack` | 46 | 全 TRAN[97] `CommonTexture_MotherCountryFlag_JAP` |
| `TParamShaderModifier_Constante.DeactivateAllMultiRenderTypeMaterialPack` | 1 | TRAN[45]（与 #18515 相同） |
| `TUnitLevelBuildViewDescriptor.MultiRenderTypeMaterialPackToFxRemapper` | 1 | MapList 1 对，key TRAN[103] `GraphicOption` |

这些“同名字段全是固定占位 token（CHI/FIN/JAP）”的现象说明：**TRAN 是跨类型复用的通用名字池，字面名不代表语义**（[TAreaEffect.md](TAreaEffect.md) 也记录过）。本类的 40/41 很可能也是这种“名字看起来无关”的 token，是否真能解析到某个材质包属未知。

## 7. 跨 5 个构建稳定

从 `data/orig/_ndfL_{48574,58710,116084,130278,131544}.orig` 解出 `pc\ndf\patchable\gfx\everything.ndfbin` 再解析：

| 构建 | 对象 id | VVD id | class_id | 属性数 | 值/TRAN 名/Cowering/VVD |
|---|---:|---:|---:|---:|---|
| 48574 | #16436 | #16437 | 39 | 12 | 完全相同 |
| 58710 | #17375 | #17376 | 39 | 12 | 完全相同 |
| 116084 | #17576 | #17577 | 39 | 12 | 完全相同 |
| 130278 | #18515 | #18516 | 39 | 12 | 完全相同 |
| 131544 | #18515 | #18516 | 39 | 12 | 完全相同 |

- 5 个构建的 TRAN 40–46 字符串也完全一致（`SoundServiceVolumes`…`MultiRenderTypeMaterialPack_Ghost`）。
- 130278 与 131544 的 everything.ndfbin 字节级相同（SHA-256 同为 `6b829a65…9dc2c8`）。
- 对象 id 会变（16436→18515），**定位请按类名/属性，不要硬编码 id**；class_id 39 与属性 id 199–210 在 5 个构建里稳定。

## 8. EXE / RTTI 证据

- **EXE 字段块**：`WarGame3.exe.orig @0x15A3A98` 起连续 15 个字段名：
  `MultiRenderTypeMaterialPack_GhostUnit`、`_GhostBuilding`、`_Forest`、`_ForestStealth`、`_Stealth`、`_ForceRevealed`、`_StealthBuilding`、`_AppearDisappear`、`_AppearDisappearBuilding`、`Cowering_Show`、`Cowering_SeuilActivation`、`_InBuilding`、`_InBuildingStealth`、`DeactivateAllMultiRenderTypeMaterialPack`、`_OnWater`。
- NDF 只声明 12 个：**比 EXE 少 4 个** `MultiRenderTypeMaterialPack_ForceRevealed` / `_StealthBuilding` / `_AppearDisappear` / `_AppearDisappearBuilding`；**比 EXE 的 15 字段块多** `ViewVariantDescriptor`（不在该块；TMetaCircleDrawer / TGfxDescriptorPath / TGfxDescriptorPathZonePortee / TVisionCircle3Renderer 的 EXE 类块附近也找不到这个字段名，疑为基类字段或字段名共享区——未知）。
- **RTTI**：`re_rtti.txt:2773–2776`（`refptr<TMultiRenderTypeMaterialPack>` traits）、`:2811`（`TMultiRenderTypeMaterialPack@Eugen@@`）、`:2837`（`TPropertyFastAndDumbReadWriteField<refptr<TMultiRenderTypeMaterialPack>>`）、`:6760–6763`（两个常量类 + 各自 TSingleton）、`:10118`（`TSetMultiRenderTypeMaterialPackMessage`）。
- **EXE 其它相关串**：`0x156CE59` 起 `TMaterialPack` / `TMultiRenderTypeMaterialPack` 的字段区（`FallbackMultiRenderTypeMaterialPack`、`MultiRenderTypeMaterialPackDico`、`TMaterialPack_Static`、`SpecialTagToMaterialList`、`MaterialPackTagList`…）；`0x159F4B6` 有 `_gfx.TMultiRenderTypeMaterialPack`（图形层类型）。
- **Cowering 旁证**：动画名串 `t_accroupi_vise_cowering`、`t_recharge_cowering` 等（全库字符串）；`TParamShaderModifier_Constante.Cowering → #18527`（Priority −1、ColorStart (0,0,0,1)、ColorEnd (0.1,0.1,0.1,1)、DureeIn/Out 0.3、Lissage True）；压制数值域：`TModernWarfareCommonDamageDescriptor.MaxSuppressionDamages` 800–4000、`StunDamagesToGetStunned=300`、`TAmmunition.SuppressDamages` 常见几十到几百（最大 4,000,000）。450 与这个量级相称，但只是旁证。

## 9. 怎么用 / 怎么改（how_to_use）

1. **它不进拼装**：不是模块，没有 ControllerName / InitStage，也不是任何对象的子对象；`/unit` 逐层界面看不到它（`data/editor/project.json` 只有 T-34 的 1 unit / 206 modules / 3 external）。
2. **只读查看**：
   ```powershell
   python core\ndf_explore.py class-objs TBase_Apparence_Constante   # -> #18515
   python core\ndf_explore.py object 18515
   python core\ndf_explore.py object 18516                         # RenderLayerName = Calque_Opaque
   ```
3. **要改值**：表编辑器（`docs/TABLE_EDITOR.md`，375 类全库每类一张表）能显示 `TBase_Apparence_Constante` 表（只有 1 行）。写法：TRAN 写 `tran:MultiRenderTypeMaterialPack_…`（导出 JSON 为 `{"$tran":"…"}`），ObjectReference 写 `@18516`（JSON `{"$ref":…}`），Bool/Float 直接。**表编辑器只写 `data/editor/table_edits.json` 草稿，不写回 NDF**；要进游戏验证还得走既有 NDF 写回通道。
4. **没有 per-unit 覆盖**：要只改一个单位的外观，改 `TApparenceModelModuleDescriptor → TTimelyReceiverFactoryCarrier → TDepictionTemplate` 那一层（或其它本地点）；别动这个全局单例。
5. **做全局实验**：整份复制 `everything.ndfbin`，一次只改一个字段并对照原版。改对象引用前先克隆 #18516 再改 `RenderLayerName`（本类与 TViewVariantDescriptor 都不在 `deep_clone.CLONE_CLASSES`，需要手 clone-module 或直接写对象），或临时指向同类已有 VVD（如 #18555 `Calque_Chemins`）。
6. **换材质包候选**：从 shaders.ndfbin 的 18 个 `MultiRenderTypeMaterialPack_*` 名里选（本类现有 42–46 都在其中；40/41 不在）。要新建/改材质包本体必须动 shaders.ndfbin 的 `TMultiRenderTypeMaterialPack`（TRenderType→TMaterialPack_Static 的 MapList），超出 everything.ndfbin 能力。
7. **所有修改前备份** `data/ndf/everything.ndfbin`；本档案的 7 个实验规格全部 `not_run`。

## 10. 坑（pitfalls）

1. **不是模块**：不要加进单位 `Modules`，不要找 ControllerName / InitStage / 父对象。
2. **0 入边 ≠ 没用**：TSingleton 单例按类加载；同理看待 #18517、#18529。别删成“孤儿”。
3. **全局影响**：只有 1 个实例、无 per-unit 覆盖；改任何字段都改全游戏外观常量。先备份副本、保留原版对照。
4. **编辑器不覆盖**：`data/editor/project.json` 搜 `18515/18516/Base_Apparence` 均 0 次；`/unit` 和 `deep_clone` 都不含它。表编辑器显示的是草稿编辑，不写 NDF。
5. **字段名 ↔ 材质包名字大面积错位**：Forest=42 Ghost_Damage（与 InBuilding 共用）、ForestStealth=43 Ghost_Damage_CampWithInvDistAttenuation（与 InBuildingStealth 共用）、Stealth=44 Forest、DeactivateAll=45 Forest_Stealth、OnWater=46 Ghost；GhostUnit=40 SoundServiceVolumes、GhostBuilding=41 soundServicesVolumesDescriptor（shaders 里无此名）。5 个构建一致，别按名字“更正”。
6. **TRAN 不是 ObjectReference**：不能 `@id`。不要为了换材质包去改 TRAN 表项字符串——TRAN[45] 还被 #18517、#113869 共用；改字段里的 TRAN 下标/名。
7. **材质包本体在 shaders.ndfbin**，不在 everything 的 375 类里；everything 的 375 类扫描里没有 `TMultiRenderTypeMaterialPack`。
8. **GhostUnit/GhostBuilding 的怪 token** 不在 shaders 的 18 个材质包名里，可能落 fallback/无效；但别据此断言这两个字段无用（可能另有解析路径，未测）。
9. **EXE 比 NDF 多 4 个材质包字段**（ForceRevealed、StealthBuilding、AppearDisappear、AppearDisappearBuilding），NDF 又多 `ViewVariantDescriptor`；别把 12 个属性当作完整运行时字段集，也别在没验证 schema 写回前硬加 4 个属性。
10. **#18516 是共享单例**（1 条入边来自本类，top=True）：只有 `RenderLayerName='Calque_Opaque'`，层定义在 `system3d\scene.ndfbin`，主场景第 20 位/动态战役第 21 位，同名层有多份。改它牵动全局外观，不是“只改一个单位”。
11. **`Cowering_SeuilActivation=450.0`**：Float32，单位未知，不要说成 450 秒/米；是否受经验、兵种、掩体影响未知。
12. **跨构建 id 会变**（16436/17375/17576/18515）；按类名定位。
13. **全部 tests 为 not_run**：没有启动游戏，任何“效果”都没有实机证据。

## 11. 实验规格（全部 `not_run`，未启动游戏）

| id | 做什么 | 判读 |
|---|---|---|
| **BAC-T1** | 副本 A：只把 `#18515.ViewVariantDescriptor` 从 #18516 改指 #18555（VVD，`Calque_Chemins`）或克隆 #18516 改 `Calque_OpaqueFx`/`Calque_Chemins` 后重接。进兵工厂预览与遭遇战，看单位/建筑主模型是否换层、被地形/路径遮挡或消失，原版对照。 | 主模型换层/被遮挡/消失 → #18516 的 Calque_Opaque 是全局外观层、字段生效；无变化 → 字段未读或只作用于别处。 |
| **BAC-T2** | 副本 B：把 9 个材质包字段全改成 `MultiRenderTypeMaterialPack_Damage`（everything TRAN[108]，shaders 有同名 pack），其余不变。依次看幽灵预览、森林/隐蔽、建筑内、两栖在水面、DeactivateAll、正常状态。 | 任一状态外观变化 → 材质包字段至少部分被运行时读取；全无变化 → 字段可能废弃/只走旧渲染路径/需别的触发。 |
| **BAC-T3** | 副本 C1：`GhostUnit` 的 TRAN[40] → `MultiRenderTypeMaterialPack_Ghost`；C2：`GhostBuilding` 的 TRAN[41] → `MultiRenderTypeMaterialPack_Ghost_Damage`；C3 两者同改。比较单位/建筑放置 ghost 预览。 | 预览材质/透明度/贴图变化 → 字段在用且原值是无效名/回退；无变化 → 另有解析路径或预览不走这里。 |
| **BAC-T4** | 副本 D：`Cowering_Show` True→False（阈值仍 450）。用炮击/机枪持续压制一队步兵，录屏比较被压制时的 `*_cowering` 动画/姿态是否还在。 | 动画消失 → 总开关成立；无变化 → 不是该开关或另有条件/兵种差异。 |
| **BAC-T5** | 副本 E/F/G：`Cowering_SeuilActivation` 450→0、50、4500（Show 保持 True）。对同一队步兵施加相同压制，观察进入 `*_cowering` 姿态的时点/压制值（注意 Suppression_Regeneration）。 | 阈值降低→更早畏缩、升高→更晚/不出现 → 确为该阈值且“达到即触发”；全无变化 → 未被读/方向不同/量纲或兵种不符。 |
| **BAC-T6** | 副本 H：仅改 `#18515.DeactivateAllMultiRenderTypeMaterialPack` 45→44/46；副本 I：同时改 `#18517.DeactivateAllMultiRenderTypeMaterialPack`。尝试触发 DeactivateAll 状态（触发条件未知）并比较外观。 | 触发时外观变化且两处同改才变 → 协同；单改生效 → 各自独立；都无变化 → 状态难触发或别的字段优先。 |
| **BAC-T7** | 副本 J：在 NDF 的 TBase_Apparence_Constante 类声明里补 4 个 EXE-only 属性（ForceRevealed / StealthBuilding / AppearDisappear / AppearDisappearBuilding）并给 #18515 填真材质包名。先看加载是否报错，再看强制揭示/建筑隐身/出现消失外观。风险高、优先级低。 | 加载成功且有外观变化 → 4 个运行时字段可被 NDF 驱动；失败或不变 → 只在 EXE 默认值里。 |

## 12. 未决问题（open questions）

1. **材质包字段名与 TRAN 名的系统性错位**：Forest→Ghost_Damage、ForestStealth→Ghost_Damage_CampWithInvDistAttenuation、Stealth→Forest、InBuilding→Ghost_Damage、InBuildingStealth→Ghost_Damage_CampWithInvDistAttenuation、DeactivateAll→Forest_Stealth、OnWater→Ghost；GhostUnit→SoundServiceVolumes、GhostBuilding→soundServicesVolumesDescriptor。5 个构建稳定、#18517 的 DeactivateAll 也同为 TRAN[45]，像是刻意约定/长期遗留；到底是“值=该状态下借用的另一状态材质包”还是单纯错位？
2. **名字→材质包对象的解析**：shaders.ndfbin 的 19 个 `TMultiRenderTypeMaterialPack` 没有名字属性，NDF 里也无注册表；是对象顺序、引擎内置表还是别的键？为什么 GhostUnit/GhostBuilding 指向的两个 token 在 shaders 里不存在（是否落 fallback `Default`）？
3. **EXE-only 4 字段 vs NDF 多出的 `ViewVariantDescriptor`**：4 个字段是 NDF schema 生成时跳过/版本差，还是有默认值且从不从 NDF 读？`ViewVariantDescriptor` 在 EXE 15 字段块里看不到（4 个有该字段的类在 EXE 邻近块里也没有），是否继承自基类？
4. **Cowering_SeuilActivation=450.0 的量纲与规则**：是 SuppressDamages 绝对值、最大压制值比例还是别的量表？是否随 `TModernWarfareExperienceLevelDescriptor`、兵种、掩体变化？`Cowering_Show=False` 是没动画、没 shader 还是完全没效果？
5. **读取时机/作用域**：#18515 是启动读一次还是状态变化时读？对 2,204 个 TUniteAuSolDescriptor、2,641 个 TUniteDescriptor（含建筑/步兵/飞机等）是否一视同仁？兵工厂预览、动态战役是否生效？
6. **#18516 的 Calque_Opaque 是否真是所有单位/建筑主模型的不透明层？** 改到别的已有层（Calque_Chemins / Calque_OpaqueFx）是遮挡变化还是直接不显示？层名按场景解析（主场景 #42 第 20 位、动态战役 #46 第 21 位、scene 有 7 个同名 Calque_Opaque），不同场景是否各自生效？
7. **与 #18517 的配合**：材质包选择与 4 通道动画参数是否由同一状态机驱动？两者都 TSingleton、状态名重叠、0 引用；是否还有未找到的全局常量/代码把它们连起来？
8. **是否还有其它文件/补丁层实例化或覆盖本类？** 本次只扫了 `_ndfL_131544.orig` 的 2,664 个 ndfbin，命中只在 `gfx/everything.ndfbin`；其它包/未来构建未扫。

## 13. 证据摘要

- everything.ndfbin（1,578,004 B，SHA-256 `6b829a65…9dc2c8`）：126,019 对象 / 375 类 / 1,996 属性 / 30,362 字符串 / 16,219 TRAN。
- 本类：class_id **39**；**1** 个实例 #18515，top=True；12 个声明属性 prop_id **199–210**，12/12 填充；9×TransTableReference + 1×ObjectReference + 1×Bool + 1×Float32。
- 全库递归扫描：0 条 ObjectReference 入边；#18516 的 1 条入边来自 #18515；#18515 的对象闭包 = {#18515, #18516}；T-34 闭包 295 对象不含它；全库 `Reference` 值数 0。
- TRAN 全局用量：40→1、41→1、42→2、43→2、44→1、45→3、46→1（45 另见 #18517、#113869）。
- #18516：TViewVariantDescriptor class 5，`RenderLayerName='Calque_Opaque'`，top=True，1 入边；主场景 #42 RenderLayers(78) 第 20 位 → TRenderLayer #83；动态战役 #46 第 21 位 → #168。
- shaders.ndfbin（153 类/1,532 对象/511 TRAN）：19 个 TMultiRenderTypeMaterialPack（1195–1212,1472）、11 个 TRenderType、18 个 `MultiRenderTypeMaterialPack_*` TRAN（463–480）+ 510 Fake；42–46 解析的 5 个包名都存在，40/41 不存在。
- 跨 5 构建一致：48574(#16436)→58710(#17375)→116084(#17576)→130278(#18515)→131544(#18515)；class 39、12 属性、TRAN 下标/名、Cowering 值、VVD 结构相同；130278 与 131544 文件字节相同。
- EXE：`0x15A3A98` 15 字段块（比 NDF 多 4）；RTTI `re_rtti.txt:6760–6761` 有 TSingleton；:2811 / :2773–2776 / :2837 / :10118 有材质包类与消息。
- 未覆盖：`data/editor/project.json` 0 次命中本类；`deep_clone.CLONE_CLASSES` 不含；`archive/research` 的 toolkit/rd_mod 文档与 `web_search` 均未找到本类/这些字段的社区说明。

## 14. 来源 / 查过的资料

- `docs/modules/DEEP_PLAN.md` §2；`data/reports/schema_reference.json` → TBase_Apparence_Constante；`docs/UNIT_SCHEMA.md:508–510`；`docs/NDF_DATA_GRAMMAR.md`（:32–35、:57–60、:79–80、:590）。
- 深档：[TViewVariantDescriptor.md](TViewVariantDescriptor.md)（#18515→#18516、Calque_Opaque、全局单例先例）、[TParamShaderModifierAnimatedDescriptor.md](TParamShaderModifierAnimatedDescriptor.md)（#18517、状态词汇、EXE 字段块）、[TApparenceModelModuleDescriptor.md](TApparenceModelModuleDescriptor.md)（同名字段 2216 全 TRAN90 CHI）、[TDepictionTemplate.md](TDepictionTemplate.md)、[TResourceMultiMaterialMesh.md](TResourceMultiMaterialMesh.md)、[TAreaEffect.md](TAreaEffect.md)（TRAN 通用名字池）。
- `docs/modules/00-overview.md`、`docs/modules/03-visual.md`；`docs/TABLE_EDITOR.md`（全类表、tran:/@id 语法、只写 table_edits.json）。
- 社区：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（材质/贴图/LOD/动画；无本类字段）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md` 等（grep 无本类字段）。
- 逆向：`archive/shelved/reverse_engineering/re_rtti.txt:2773–2776,2811,2837,6760–6763,10118`；`re_hits.txt`（无命中）；`data/orig/WarGame3.exe.orig` @0x15A3A98 / 0x156CE59 / 0x159F4B6 / 0x15A3C34。
- 跨文件：`data/orig/_ndfL_131544.orig` → `pc\ndf\nonpatchable\system3d\shaders.ndfbin`、`pc\ndf\patchable\gfx\everything.ndfbin`；`data/orig/_ndfL_{48574,58710,116084,130278}.orig` 同名文件（跨构建对照）；全 2,664 个 ndfbin 的字符串扫描。
- 工具与工程：`core/ndf.py`、`core/ndf_explore.py`、`core/nest_graph.py`、`core/edat.py`、`core/deep_clone.py:19–32`、`data/editor/project.json`。
- Web：`web_search` 查 `"TBase_Apparence_Constante"`、`"MultiRenderTypeMaterialPack" Wargame`、`Wargame Red Dragon "Cowering" "SeuilActivation"`、`"MultiRenderTypeMaterialPack_Forest"` —— 无相关权威结果（均为无关页面），没有找到社区字段级说明。
