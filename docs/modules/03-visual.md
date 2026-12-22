# 03 · 外观 / 表现 / 动作层（visual）

> **数据口径**：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，2026-12-21 只读解析）与 `data/reports/schema_reference.json` 交叉核对。`实例数`=该类对象数；"引用 N"=对象图里 `ObjectReference` 的出现次数（可共享、可重复），不等于去重对象数。**未进游戏实测**，带"应/预期"的都是待验证项；置信度依据字段结构、引用拓扑、取值分布和社区英文教程 [visuals.md](../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md)（材质槽/LOD 行）、[effects.md](../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md)（`parPower`/`parShotCount` 等开火特效覆盖）给出，两文只佐证参数名，不覆盖类名/引用链。
## 总览
| 类名 | 中文名 | 实例数 | 一句话 | 置信度 |
|---|---|---:|---|---|
| `TApparenceModelModuleDescriptor` | 外观模型模块描述符 | 2,263 | 单位外观总入口：ControllerName + Depiction | 确定 |
| `THeliApparenceModuleDescriptor` | 直升机外观模块描述符 | 1 | 262 架直升机共用的单字段标记模块 | 推测 |
| `TTimelyReceiverFactoryCarrier` | 外观载体（单字段中转） | 2,968 | 只装一个 `DepictionTemplate` 引用 | 确定 |
| `TDepictionTemplate` | 外观模板 | 5,175 | LOD 列表 + Selector + Operators + Actions 的外观总表 | 确定 |
| `TDepictionDescriptor` | LOD/状态外观描述符 | 15,909 | SelectorId → 一个网格资源 | 确定 |
| `TResourceMultiMaterialMesh` | 多材质网格资源 | 10,871 | FileName（`.ase2ndfbin`）+ UsefulnessMask | 确定 |
| `TUIResourceTexture` | UI 贴图资源 | 5,063 | 单位卡图/武器图标等 2D 贴图路径 | 确定 |
| `THaloModuleDescriptor` | 光环模块描述符 | 5 | 选中/高亮/补给光环；实际靠 TCosmeticHaloDesc 绘制 | 确定 |
| `TCompositeHappening` | 复合动作 | 742 | 1–2 个子 happening 的包（多为 效果+声音） | 确定 |
| `TSequencingActionHappening` | 顺序动作壳 | 365 | 只包 1 个 ActionDescriptor | 确定 |
| `TActionCall` | 动作调用 | 329 | Action TRAN + NamedParams 的一次调用 | 确定 |
| `TActionDescriptorLaunchEffetOnSousMobile` | 挂点触发效果描述符 | 477 | 在 SousMobile 挂点启动 EffetToLaunch | 确定（结构）/推测（挂点语义） |
| `TPinnableValue` | 可绑定值 / 局部变量声明 | 114 | 名字+类型+初值，被引用 5,624 次 | 确定 |
| `TConstantFloat` | 浮点常量 | 115 | 包一个 Float32 的常量对象 | 确定 |
| `TSoundHappening` | 声音动作 | 225 | SoundDesc/SoundDescLR(List) 声音事件 | 确定 |
## T-34 实测链（拼装底稿）
```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└ Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #28611 {ControllerName MainApparenceController, PickableObject True, GameplayBBoxBoneName Chassis}
  └ Depiction → TTimelyReceiverFactoryCarrier #41578
    └ DepictionTemplate → TDepictionTemplate #53658
      ├ Selector → TWreckageAndLodSelector #58999（全库共享单例；HighMidLimit 20000, MidLowLimit 45000；损坏 10000/25000）
      ├ DepictionAlternatives[6] → TDepictionDescriptor #70657..#70662
      │    high #70657 → mesh #87908 (…/RDA/T-34/T-34.Ase2NdfBin)       DisabledOperators 0
      │    mid  #70658 → mesh #87909 (…/T-34_MID/T-34_MID.Ase2NdfBin)   DisabledOperators 11
      │    low  #70659 → mesh #87910 (…/LODS/T-34_LOW.Ase2NdfBin)       DisabledOperators 14
      │    wreckedhigh/mid/low #70660/#70661/#70662 复用 #87908/#87909/#87910；各禁 14 个算子
      ├ Operators[8]（TCosmeticSetToPose/Turret×2/StateDBWriter/ChassisPorting/CaterpillarTrack/MovementFX/MovementSound）
      └ Actions[11]（键是 1–3 段字符串 List）
          [weapon_effet_tag1, tir, 1] → TCompositeHappening #59858
            ├ TSequencingActionHappening #81182 → TActionDescriptorLaunchEffetOnSousMobile #94119
            │    SousMobile "Fx_tourelle1_tir_01"，MaxDuration 3.0，LocalVariables 9 个 TPinnableValue
            │    └ EffetToLaunch → TActionCall #102835（Action TRAN FX_Dest01_Batiment_Base_33_100_Call，NamedParams 13）
            └ TSoundHappening #81412 → SoundDesc #94350 / SoundDescLR #94351
          [weapon_effet_tag2, tir, 1] → TCompositeHappening #59859（同构：LaunchEffet… #94674 → TActionCall #103352）
          [weapon_effet_tag3, tir_c, 1] → TCompositeHappening #59002 → TFiringHappening #81184 + TSoundHappening #81185
          其余 8 键：Fx_Cadavre_OnCrash/Fire/Sticker、Stress_1|2 × fumee_bateau|noire、fx_deplacement → 均 TSequencingActionHappening
└ Modules["Halo"] → TModuleSelector #20871 → .Default THaloModuleDescriptor #34422 → Carrier #47332 → Template #59025
     （空网格 Rien.Ase2NdfBin #94137 + 3 个 TCosmeticHaloDesc：haloSelect 780 / haloHighlight 780 / haloSupply 52000）
```
**挂载 ↔ Actions 键（全库复核）**：T-34 的 `TMountedWeaponDescriptor #70663/#70664/#70665` 的 `EffectTag` 依次为 `weapon_effet_tag1/2/3`；#70665 的 `TirContinu=True`，对应 `tir_c` 键。全库 1,636 个同时有 ApparenceModel+WeaponManager 的单位、3,660 个挂载中，`EffectTag` 第一段在模板 Actions 里 **3,660/3,660 命中**；3,657/3,660 符合"`TirContinu=True` → `tir_c`，未设 → `tir`"（仅 3 例外：ProtoBatal_PACT ×2、ProtoBatal_OTAN ×1）。Actions 键长度 1 段 10,520 次 / 2 段 9,973 次 / 3 段 5,282 次。
## TApparenceModelModuleDescriptor
**一句话 / 置信度**：单位外观总入口——`ControllerName` 选控制器，`Depiction` 指出去整套模型/LOD/动作链。**确定**（2,263 实例；2,216 个有 Depiction，全部 2,263 个有入引用）。

**关键属性**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `ControllerName` | TableString | 选外观控制器 | `MainApparenceController` 2,239 / `SmokeApparenceController` 15 / `FireApparenceController` 9（后两组 24 个均 `DefaultVisibility=True`） |
| `Depiction` | ObjectReference | → `TTimelyReceiverFactoryCarrier` | 2,216/2,263（97.9%）；T-34 → #41578 |
| `DefaultMultiRenderTypeMaterialPack` | TransTableReference | 多渲染类型材质包 | 2,216 个全为同一 TRAN `CommonTexture_MotherCountryFlag_CHI`（语义待验） |
| `PickableObject` | Bool | 可被鼠标点选 | 1,878/2,263，全部 `True` |
| `GameplayBBoxBoneName` | TableString | 玩法 BBox 骨骼名 | 1,553/2,263，全部 `Chassis` |
| `GfxDescriptor` | ObjectReference | 另一条图形描述符路径（这些模块都没有 Depiction） | 47：46×`TGfxDescriptorModifyLevelBuild` + 1×`TGfxDescriptor` |
**调用关系**：→ `TTimelyReceiverFactoryCarrier` 2,216、`TGfxDescriptor*` 47。← `TUniteAuSolDescriptor.Modules` 1,832、`TUniteDescriptor.Modules` 384、`TModuleSelector.Default` 23、`TModuleSelectorFilter.Descriptor` 23、`TUniteDescriptorBarycentre.Modules` 1。T-34：`Modules["ApparenceModel"]` **直挂** #28611（无 selector 包壳）。

**拼装提示**：以 `TApparenceModelModuleDescriptor #28611` 克隆；只改 `Depiction` 前先给 carrier/template/descriptors/meshes 各克隆一层。`ControllerName` 默认 `MainApparenceController`，同 controller 重复只告警不拦。47 个无 Depiction 的 Main 模块靠 `GfxDescriptor`，别拿来做单位外观。共享的 `DefaultMultiRenderTypeMaterialPack` 不要就地改。

**待验证**：① 克隆 #28611 并整体换 `Depiction` 到新 carrier→新 template → 预期 6 个 LOD 全从新模板解析；② 仅改 `DefaultMultiRenderTypeMaterialPack` 为另一 TRAN → 预期材质包/贴图变化（2,216 个全同值，疑为占位）。
## THeliApparenceModuleDescriptor
**一句话 / 置信度**：直升机专用外观模块的**单实例标记**（只写 `ControllerName`）；262 个直升机单位在 `Modules["HeliApparence"]` 共用 #30805。**推测**（仅 1 个字段、无任何出引用；这些单位同时也都有普通 `ApparenceModel`，具体效果未实测）。

**关键属性（仅 1 个声明属性）**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名 | `HeliApparenceController`（1/1，唯一实例 #30805） |
**调用关系**：无出引用。← `TUniteAuSolDescriptor.Modules` 262（键 `HeliApparence`，全是直升机，如 `Unit_A109_CM_ITOW_ITA` 还另有 `ApparenceModel #30797`）。T-34 无此模块。

**拼装提示**：新建直升机若带它，克隆 #30805，controller 用 `HeliApparenceController`，没有引用要接。单实例 262 家共用，**不要就地改**；非直升机加它可能只是无效标记。

**待验证**：① 克隆一架直升机并去掉/改名该模块 → 看旋翼/起落架/直升机专属表现是否丢失；② 给坦克克隆加上它 → 是否被接受、是否报错。
## TTimelyReceiverFactoryCarrier
**一句话 / 置信度**：单字段"载体"——只把 `DepictionTemplate` 指出去，让模块/武器/光环都能接到同一套模板。**确定**（2,968 实例；字段 100% 填充）。

**关键属性（仅 1 个声明属性）**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `DepictionTemplate` | ObjectReference | → `TDepictionTemplate` | 2,968/2,968；2,964 个不同模板，4 个模板各被 2 个载体共用 |
**调用关系**：→ `TDepictionTemplate` 2,968。← `TApparenceModelModuleDescriptor.Depiction` 2,216、`TWeaponModelHolder.GfxWeaponModel` 372 / `.GroupDepiction` 372 / `.GfxSecondaryWeaponModel` 370、`THaloModuleDescriptor.Depiction` 5、`TBaseUniteConstantes.GfxFumigene` 1。T-34：#41578 → #53658。

**拼装提示**：克隆 #41578；设 `DepictionTemplate` → 自建模板。武器模型（`TWeaponModelHolder`）和烟雾（`GfxFumigene`）也走这个载体。换整套外观只需改这一根线，但目标模板里的共享对象仍互相影响。

**待验证**：① 克隆 #41578 → 指向一个用 `TLodSelector` 的模板（而非 T-34 的 `TWreckageAndLodSelector`）→ 看是否没有残骸 LOD；② 克隆单位后把该载体指针改回原值/断开 → 应表现为无模型或占位。
## TDepictionTemplate
**一句话 / 置信度**：单位/武器/光环的外观总表：LOD 备选 + 选择器 + 骨骼驱动 Operators + 字符串键 Actions + 附加件。**确定**（5,175 实例，被四类对象以 `DepictionTemplate` 引用）。

**关键属性**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `DepictionAlternatives` | List | → `TDepictionDescriptor`；每个 SelectorId 一条 | 5,175/5,175；总 18,939 次；长度 6:1,831 / 4:828 / 2:2,125 / 1:391 |
| `Selector` | ObjectReference | 选哪条 LOD/状态；多为全局单例 | `TDepictionMissileSelector` 2,103 / `TWreckageAndLodSelector` 1,832 / `TLodSelector` 828 / `TDebugDepictionSelector` 390 / `TDepictionPylonSelector` 22 |
| `Actions` | MapList | 键=字符串 List（1–3 段）→ happening | 3,017/5,175 有；25,775 条：→`TSequencingActionHappening` 18,131 / `TCompositeHappening` 5,959 / `TSoundHappening` 1,685 |
| `Operators` | List | 骨骼动画/炮塔/履带/移动音效/光环等算子 | 2,606/5,175；14,168 次；16 类（`TCosmeticTurretOperatorDesc` 1,876、`TCosmeticMovementSoundOperatorDesc` 1,833、`TCosmeticSetToPoseOperatorDesc` 1,832…） |
| `SubDepictions` | List | → `TSubDepiction`（挂载/乘员等附加件） | 737/5,175；1,209 次（382 个 TSubDepiction） |
| `SubDepictionGenerators` | List | → `TMissileCarriageSubDepictionGenerator` | 389/5,175；全部 389 次 |
| `Constants` | MapList | 常量表 | 41/5,175；全为 `{missile_lod: 1}` |
**调用关系**：→ 18,939×`TDepictionDescriptor`、Selector（单例选择器）、14,168×算子、25,775×happening、1,209×`TSubDepiction`、389×生成器。← `TTimelyReceiverFactoryCarrier` 2,968、`TMissileCarriageSubDepictionMissileInfo.Depiction` 1,824、`TSubDepiction.Depiction` 382、`TDepictionPylonSet.Pylons` 22。T-34：#53658。

**拼装提示**：单位外观用 T-34 的 #53658 克隆最稳（`TWreckageAndLodSelector` 的 6 个 key、阈值、8 个 operator 全在）。**共享坑**：`Selector #58999` 被 1,832 个模板共用，改它会改全库 LOD；`Actions` 的 MapList 键是 `[tag, mode, idx]` 字符串 List，当前 /assemble 只方便追加值，新键要直接编辑草稿；`DepictionAlternatives` 若只换 high，mid/low/wrecked 仍指旧 T-34 网格。

**待验证**：① 克隆 #53658 后把 `Actions` 的 `weapon_effet_tag1/tir/1` 键改名（EffectTag 不改）→ 预期主炮动作 FX 与声音全失，补回同键恢复；② 只留 `high` 一条 descriptor → 预期远近都画 high 或远距消失（验证缺 key 的兜底）。
## TDepictionDescriptor
**一句话 / 置信度**：一个 `SelectorId` 对应的一条 LOD/状态记录，挂 `MeshDescriptor`。**确定**（15,909 实例，被模板引用 18,939 次）。

**关键属性**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `SelectorId` | TableString | 与模板 Selector 的 key 对应 | `high` 5,143 / `mid` 2,648 / `low` 2,631 / `wreckedhigh` 1,831 / `wreckedmid` 1,827 / `wreckedlow` 1,827 / `none` 2 |
| `MeshDescriptor` | ObjectReference | → `TResourceMultiMaterialMesh` | 15,906/15,909；仅 #94254(none)、#94633(low)、#100742(none) 三个空 |
| `AdditionalMaterialTags` | ObjectReference | → `TAdditionalMaterialTags` | 13,767；全库仅 4 个标签对象：空 #18565、`UseTriplanarMappingForDamage` #89545、`HasReflection` #89821、`dualquaternion` #103126 |
| `DisabledOperators` | List | 该 LOD 关闭的 Operator 名 | 9,139；常见 `physic_impact_effect`、`weapon_effet_tag1..4_physic_fire_effect`、`Chassis`、`Tracks`、`Wheels`、`chaleur1..3`（各 9,139）、`radar`/`fx_deplacement` 7,312 |
| `RequireOthersSkeleton` | Bool | 依赖其它骨架 | 2 个 True：#94254(none)、#94633(low) |
**调用关系**：→ `TResourceMultiMaterialMesh` 15,906、`TAdditionalMaterialTags` 13,767。← 仅 `TDepictionTemplate.DepictionAlternatives` 18,939。T-34：#70657 high 无禁用；#70658 mid 禁 11；#70659 low 禁 14（多 `radar`/`fx_deplacement`/`fx_deplacement_Amphibious`）；#70660-62 wrecked* 同禁 14。

**拼装提示**：克隆 #70657（high）/#70658（mid）/#70659（low）并改 `MeshDescriptor`；`SelectorId` 必须匹配模板 Selector 的 key，拼错该条就不被选中。wrecked 三件与普通三件**共用同一 mesh**（#87908/#87909/#87910），改 mesh 同时改变残骸外观；`AdditionalMaterialTags` 的 4 个对象全库共享，克隆后别改 #18565；`RequireOthersSkeleton` 只 2 条，别动。

**待验证**：① 把 high 描述符的 `MeshDescriptor` 指向 mid 的 mesh → 近景应显示中模；② 克隆 low 描述符，从 `DisabledOperators` 移除 `radar`/`fx_deplacement` → 预期低 LOD 重新出现这些效果/算子。
## TResourceMultiMaterialMesh
**一句话 / 置信度**：真正的 3D 网格资源指针：`FileName` 指 `.ase2ndfbin`，`UsefulnessMask` 标用途。**确定**（10,871 实例；10,871 个 FileName 全是 `.ase2ndfbin`）。

**关键属性**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `FileName` | TableStringFile | 游戏资源路径 | 10,871/10,871；10,869 在 `GameData:/Assets/3D/Units/...`，2 在 `CommonData:`（含 `.../Editor/FxBatiment.Ase2NdfBin`）；`Units/Ammo` 最多 2,385 |
| `UsefulnessMask` | UInt32 | 用途掩码（LOD/场景；位义未解） | 262145:3,333 / 81920:2,233 / 262146:1,698 / 524289:1,612 / 524290:816 / 2097154:337 / 2097153:325 / 131073:300 / 131074:216 / 65538:1 |
**调用关系**：无出引用。← `TDepictionDescriptor.MeshDescriptor` 15,906、`TMissileCarriageConnoisseur.MeshDescriptor` 489、`TTurretSkeletonModuleDescriptor.MeshDescriptor` 130（合计 16,525 次 / 10,871 对象 → 大量共享）。T-34：#87908 high+wreckedhigh（`…/RDA/T-34/T-34.Ase2NdfBin`，mask 262146）、#87909 mid（`T-34_MID`）、#87910 low（`…/LODS/T-34_LOW…`）。

**拼装提示**：以 #87908（high）/#87909（mid）/#87910（low）克隆，只改 `FileName` 为目标资源路径，`UsefulnessMask` 抄 262146。**编辑器的改值只是草稿，网格本体必须另行放进 `mesh_all.spk`（模型导入线）**；路径写错通常静默无模型。两个 descriptor（high 与 wreckedhigh）指向同一 mesh，改一处两处都变。

**待验证**：① 把 high 的 #87908 克隆并改成 `…/T-34_MID/T-34_MID.Ase2NdfBin` → 近距离应看到中模（确认 3D 路径直通）；② 改一个不存在的路径 → 预期该 LOD 消失/回退（或报错），确认失败兜底。
## TUIResourceTexture
**一句话 / 置信度**：2D UI 贴图资源（卡图、武器图标、阵营/事件图），与 3D 外观链无关。**确定**（5,063 实例；14,620 次引用）。

**关键属性**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `FileName` | TableStringFile | 2D 贴图路径 | 5,063/5,063；5,059 `.png` + 4 `.tga`；`…/Common/UnitsIcons` 2,592、`…/Common/InterfaceWeaponsTexture` 1,924、`…/UseStrategic/Events` 381 |
| `UsefulnessMask` | UInt32 | 用途掩码 | 147456:1,931 / 131073:1,546 / 131074:1,047 / 67125248:381 / 81920:111 / 8404992:32 / 4210688:11 / 540672:4 |
| `AsynchronousTextureSourceCarac` | TransTableReference | 异步贴图来源参数（语义未明） | 4,681/5,063，全部同一 TRAN `Typeface3D_Title_CompensatePostProcess` |
**调用关系**：无出引用。← `TUniteAuSolDescriptor.TextureForInterface` 2,204（+`TextureTransportForInterface` 1,017）、`TWargameLabelModuleDescriptor` 四字段各约 2,195、`TAmmunition.InterfaceWeaponTexture` 1,925、`TStrategicMapEventPopupDescriptor.Texture` 362、`TTransportableModuleDescriptor.TransportedTexture` 290、`TUniteDescriptor.TextureForInterface` 23 等。T-34 卡图：#28613 → `GameData:/Assets/2D/Interface/Common/UnitsIcons/PACT/T34_85M.png`，mask 131074。

**拼装提示**：换卡图克隆 #28613，改 `FileName`（PNG/TGA 路径须真在包内），再让单位的 `TextureForInterface` 指它；**不是**外观模块的 `Depiction`。`TextureTransportForInterface` 是运输载具卡背图（1,017 个用）。很多单位共用同一贴图对象，改前务必克隆。`AsynchronousTextureSourceCarac` 全同值，可原样保留。

**待验证**：① 克隆 #28613，`FileName` 换成另一单位已有 PNG，单位 `TextureForInterface` 指向克隆 → 军械库卡图应替换；② 把 mask 131074 改成 131073 → 观察是否影响图标显示/缓存（不确定性高）。
## THaloModuleDescriptor
**一句话 / 置信度**：控制选中/高亮/补给等光环的参数入口；**可见光环本身由 `TCosmeticHaloDesc` 算子绘制，网格是空文件**。**确定**（5 实例；ControllerName 全 `HaloController`，Depiction 5/5 有值）。

**关键属性**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `ControllerName` | TableString | 控制器名 | 5/5 = `HaloController` |
| `Depiction` | ObjectReference | → `TTimelyReceiverFactoryCarrier` | 5/5；T-34 → #47332 → 模板 #59025 |
| `IsFlyer` | Bool | 空中单位（直升机/飞机）用 | 2/5 True：#43701(直升机)、#45199(飞机) |
**调用关系**：→ `TTimelyReceiverFactoryCarrier` 5。← 仅 `TModuleSelector.Default` 5（单位不直挂它）。T-34：`Modules["Halo"]`→`TModuleSelector #20871`→`.Default` #34422→载体 #47332→模板 #59025；该模板 1 条 `high`（mesh #94137 `CommonData:/Assets/3D/Misc/Rien.Ase2NdfBin` 空模型）、`TDebugDepictionSelector #18562`、无 Actions、3 个 `TCosmeticHaloDesc`（#81201 `haloSelect` r=780、#81202 `haloHighlight` r=780、#81203 `haloSupply` r=52000）。5 个光环模板全是 `Rien` 空网格 + `TCosmeticHaloDesc`。

**拼装提示**：**克隆整条 selector 分支**（#20871+#34422+#47332+#59025），单位模块仍放 `Halo` 槽；只加 THaloModuleDescriptor 会丢 `Selection` 条件。5 个光环模板共享 `TDebugDepictionSelector #18562`，别改。圈大小/颜色看 `TCosmeticHaloDesc.DefaultRadius`/`CircleDrawer`（`TMetaCircleDrawer`），不是 mesh。`IsFlyer` 只有 #43701/#45199 设了。

**待验证**：① 克隆 #81201，`DefaultRadius` 780→2000 → 选中圈应变大；② 从模板 #59025 移除 `haloHighlight` 算子 → 高亮圈应消失而选中圈仍在（验证 3 个算子分工）。
## TCompositeHappening
**一句话 / 置信度**：把 1–2 个子 happening 打包成一个值（绝大多数 = 效果 + 声音）。**确定**（742 实例；688 个 2 子项、54 个 1 子项；共 1,430 次子引用）。

**关键属性（仅 1 个声明属性）**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `SubHappenings` | List | 子 happening 列表 | 742/742；→ `TSoundHappening` 673、`TSequencingActionHappening` 416、`TFiringHappening` 298、`TBombHappening` 41、`TImpactHappening` 2 |
**调用关系**：← `TDepictionTemplate.Actions` 5,959、`TMimeticWorldDescriptor.Happenings` 1。→ 5 类子 happening。T-34：`weapon_effet_tag1`→#59858=[Sequencing #81182, Sound #81412]；tag2→#59859；tag3→#59002=[TFiringHappening #81184, TSoundHappening #81185]。

**拼装提示**：从 T-34 的 #59858 整树克隆（子项跟 LocalVariables 一起克隆）；`Actions` 的键才是入口。只挂一个 Sound 也能跑，但要新增开火动作须补 `TSoundHappening` 之外的那一半。`SubHappenings` 是 List，顺序是否保证按序执行未实测；列表内还可放 `TSequencingActionHappening`/`TFiringHappening`，不要只认 TActionCall。

**待验证**：① 克隆 #59858 删掉 [0] Sequencing、只留 [1] Sound → 预期只剩音效；② 对调两个子项顺序 → 若结果不变说明无顺序语义。
## TSequencingActionHappening
**一句话 / 置信度**：单动作的"happening 壳"——只包 1 个 `ActionDescriptor`。**确定**（365 实例；ActionDescriptor 365/365：`TActionDescriptorLaunchEffetOnSousMobile` 300、`TActionCall` 57、`TSimultaneousAction` 8）。

**关键属性（仅 1 个声明属性）**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `ActionDescriptor` | ObjectReference | 被包的动作（3 种目标类） | 300 / 57 / 8（同上）；T-34 #81182 → #94119 |
**调用关系**：← `TDepictionTemplate.Actions` 18,131、`TCompositeHappening.SubHappenings` 416、`TImpactHappening.Happenings` 66、`TSelectHappening.SubHappenings` 12。T-34 还有 #59003（Fx_Cadavre_OnCrash → `TActionCall #81186`，Action=`MultiRenderTypeMaterialPack_CampWithDistAttenuation`）、#59046（fx_deplacement → `TSimultaneousAction #81221` 内 2 个 LaunchEffet…）。

**拼装提示**：从 #81182 克隆；同时克隆它指向的 descriptor 与 LocalVariables，否则改一个动全库。目标可为 `TActionCall`（直接调用，如 #81186）或 `TSimultaneousAction`（并行多条），不一定是 LaunchEffet…。

**待验证**：① 把克隆 #81182 的 ActionDescriptor 改指向 `TActionCall #81186` → 若引擎接受，说明壳对 3 种描述符统一；② 把 #59046 的 SimultaneousAction 拆成单条 → 预期两处烟雾同时/顺序差异。
## TActionCall
**一句话 / 置信度**：一次动作调用：`Action`(TRAN 特效库) + `NamedParams`（可引用 LocalVariables 中的 TPinnableValue）+ 可选 `LocalVariables`/`MaxDuration`。**确定**（329 实例；84 个不同 Action）。

**关键属性**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `Action` | TransTableReference | 特效/声音库名 | 329/329；84 种；`SFX_Tir_CanonAP_3_Instant_02_LR` 57、`FX_Prod_Batiment_Base_Smoke_100_Call` 40、`FX_Dest01_Batiment_Base_33_100_Call` 30、`FX_Prod_Batiment_Base_Gyro_Call` 28… |
| `NamedParams` | MapList | 参数名 → 常量或 `TPinnableValue` | 319/329；`parPower` 230、`parTerrain` 214、`parShotCount` 201、`parWaitBetweenShot` 201、`parShotOnGround` 193、`parInitialSpeed` 189、`parDestination` 等 6 个各 188 |
| `LocalVariables` | List | → `TPinnableValue`（本调用私有声明） | 90/329；T-34 的 #102835 没有（用 descriptor 的 9 个） |
| `MaxDuration` | Float32 | 最大时长（秒?） | 8/329，全 3.0 |
| `_ShortDatabaseName` | TableString | 内部短名 | 1 个：`FxFumigeneWithParams` |
**调用关系**：→ `NamedParams`：`TPinnableValue` 1,875、`TConstantFloat` 389、`TConstantBool` 376、`TConstantInteger` 117、`TIntrinsicCall_2Param` 9；`LocalVariables`：`TPinnableValue` 482。← `TActionDescriptorLaunchEffetOnSousMobile.EffetToLaunch` 457、`TSequencingActionHappening.ActionDescriptor` 57、`TBombHappening.ActionDescriptor` 34、`TSimultaneousAction.Actions` 2。T-34 #102835：Action=`FX_Dest01_Batiment_Base_33_100_Call`，NamedParams 13 项（parPower=2.0、parTirPhysic=True、parFluidFriction=0.01…）。

**拼装提示**：改枪口效果从 T-34 #102835 / tag2 #103352 克隆，接回各自 descriptor；或整条克隆。**关键坑**：T-34 的 NamedParams 键 `parFlyDuration` 绑的是 `_ShortDatabaseName=parTravelDuration` 的 `TPinnableValue #102819`（键名≠变量名）；`parShotCount`/`parWaitBetweenShot` 共用 `TConstantFloat #180=1.0`，`parTirPhysic`/`parTirTendu`/`parImpactOnGround` 共用 `TConstantBool #103335=True`，必须克隆再改。Action 名尽量选已知存在的 TRAN（84 种之外可能加载失败）。

**待验证**：① 克隆 #102835 把 Action 换成别的已知 FX（如 `FX_Tir_ObusHE`）→ 看开火视觉是否切换；② 克隆后 parPower 2.0→10.0 → 按 effects.md（"Effect-specific visual power"）应看到更强/更大的炮口效果。
## TActionDescriptorLaunchEffetOnSousMobile
**一句话 / 置信度**：把 `EffetToLaunch` 绑定到 `SousMobile`（模型挂点/子对象名）上启动，并给出 `LocalVariables` 和 `MaxDuration`。**确定**（477 实例；477 个被恰好引用一次）。

**关键属性**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `EffetToLaunch` | ObjectReference | 要启动的动作 | 477/477；`TActionCall` 457、`TSimultaneousAction` 20 |
| `SousMobile` | TableString | 挂点名/子移动对象名 | 477/477；83 个不同值；`Fx_tourelle1_tir_01` 120、`Bloc_Moteur_2` 32、`Fx_tourelle1_tir_02` 29、`Bloc_Moteur_1` 28、`Fx_tourelle2_tir_01` 24、`Fx_Tir_02` 20 |
| `LocalVariables` | List | → `TPinnableValue`，给 EffetToLaunch 的 NamedParams 用 | 383/477；长度 9:358、1:21、2:2、6:2 |
| `MaxDuration` | Float32 | 最大持续时间 | 358/477，全部 3.0（T-34 #94119 也有） |
**调用关系**：→ `TActionCall` 457、`TSimultaneousAction` 20、`TPinnableValue` 3,259（同一批变量复用）。← `TSequencingActionHappening.ActionDescriptor` 300、`TFiringHappening.ActionDescriptor` 161、`TSimultaneousAction.Actions` 16。T-34 #94119：`SousMobile="Fx_tourelle1_tir_01"`、`EffetToLaunch` #102835、LocalVariables 9 个、MaxDuration 3.0；tag2 #94674 同挂点。

**拼装提示**：克隆 #94119（连 9 个 LocalVariables + #102835）换挂点或特效；新模型必须存在同名挂点（T-34 用 `Fx_tourelle1_tir_01`，缺失则无效果，待实测）。NamedParams 必须能在 LocalVariables（或自身 LocalVariables）里解析到同名 `_ShortDatabaseName`；`parFlyDuration`↔`parTravelDuration` 的差异要注意。`MaxDuration=3.0` 对长寿命粒子可能截断。

**待验证**：① 克隆 #94119，把 `SousMobile` 改为 T-34 自己也在用的 `FX_Stress_01`（或别的模型挂点名）→ 看开火点是否移动/消失；② `MaxDuration` 3.0→0.2 → 预期特效被提前掐掉。
## TPinnableValue
**一句话 / 置信度**：具名局部变量的声明——`_ShortDatabaseName` 给参数名、`ExpectedType` 给类型、`InitialValue` 给默认值（可无）。**确定**（114 实例却被引用 5,624 次，高度复用）。

**关键属性**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `_ShortDatabaseName` | TableString | 参数名（NamedParams 按此绑定） | 114/114；27 种；`parWaitBetweenShot` 43、`parInitialSpeed` 16、`Radius` 11、`parShotCount` 6、`Density` 6、`parPower` 6、`parTerrain` 3、`Height` 3 |
| `ExpectedType` | TableString | 期望类型 | 112/114：`float` 100、`float3` 5、`bool` 4、`int` 3 |
| `InitialValue` | ObjectReference | 初值常量/内建调用 | 106/114：`TConstantFloat` 86、`TConstantInteger` 14、`TIntrinsicCall_NParam` 3、`TConstantBool` 3 |
**调用关系**：← `TActionDescriptorLaunchEffetOnSousMobile.LocalVariables` 3,259、`TActionCall.NamedParams` 1,875、`TActionCall.LocalVariables` 482、`TIntrinsicCall_2Param.Param0` 6、`TSimultaneousAction.LocalVariables` 2。→ `InitialValue`（4 类对象）。T-34 #94119 的 9 个：`parShotOnGround`(bool,True)、`parDestination`(float3,无初值)、`parTravelDuration`(float,无初值)、`parShotCount`(float,1.0)、`parWaitBetweenShot`(float,1.0)、`parInitialShotDelay`(int,0)、`parImpactOnGround`(bool,True)、`parInitialSpeed`(float,180000.0)、`parTerrain`(int,1)。

**拼装提示**：新增参数克隆 T-34 里同名/同类型的一个（如 #102820 `parShotCount`），改 `_ShortDatabaseName`/`ExpectedType`/`InitialValue`，再让 descriptor 的 LocalVariables 和 TActionCall.NamedParams 同时引用它。无 InitialValue 的值（如 `parDestination`、`parTravelDuration`）是运行时才填的，别硬加常量。变量名与 NamedParams 键对照以数据为准（有 `parTravelDuration`→`parFlyDuration` 的错位）；共享对象多，克隆后再改。

**待验证**：① 克隆 #102820，把 InitialValue 从 1.0 改为 3.0 → 按 effects.md 的 parShotCount 含义，预期每次触发 3 发；② 把 clone 的 `_ShortDatabaseName` 改成不匹配的名字 → 预期对应 NamedParams 解析失败/特效异常。
## TConstantFloat
**一句话 / 置信度**：包一个 `Float32` 的常量对象，供 `TPinnableValue.InitialValue` 或 `TActionCall.NamedParams` 直接引用。**确定**（115 实例；114 个有 Value，且 114 个取值互不相同）。

**关键属性（仅 1 个声明属性）**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `Value` | Float32 | 数值 | 114/115；例：10 / 1000 / 35 / 1 / -1 / 3 / 0.01 / 2 / 0.5 / 55000 / 180000 / 140000 / 43000 / 120000（离散，各 1 个） |
**调用关系**：← `TActionCall.NamedParams` 389、`TPinnableValue.InitialValue` 86、`TIntrinsicCall_2Param.Param0` 7 / `.Param1` 71、`TIntrinsicCall_3Param` 3。无出引用。T-34 用到 `#103460`=2.0（parPower）、`#103336`=0.01（parFluidFriction）、`#180`=1.0（parShotCount 与 parWaitBetweenShot 共用）、`#108466`=180000.0（parInitialSpeed）。

**拼装提示**：克隆 #103460，改 `Value`；`#180` 这种共享常量同时被多个参数/多个 descriptor 用，必须克隆。值是 Float32，编辑器里按浮点输入（别写 int 文本）。有 1 个对象没有 Value（115-114），拼装不要复制它。

**待验证**：① 克隆 #103460，2.0→20.0，看炮口特效强度/尺寸是否随之变化（effects.md 明说 parPower 是 effect-specific visual power）；② 克隆 #180（1.0）改 3.0 并同时替换 descriptor 里 parShotCount 和 parWaitBetweenShot 的指向 → 看连发间隔/次数。
## TSoundHappening
**一句话 / 置信度**：声音事件，`SoundDesc`（主声）与 `SoundDescLR`（远距/LR 回退）或 LR 列表二选一；可重复播放。**确定**（225 实例；字段名+引用结构明确，LR 的语义未实测）。

**关键属性**

| 属性名 | 类型 | 含义/用法 | 典型值/范围 |
|---|---|---|---|
| `SoundDesc` | ObjectRef / TransTableRef | 主声音 | 187/225：181 → `TSoundDescriptor`；6 个是 TRAN（`Camera`、`FX_Tir_Rocket_M752_Lance`、`DynamicCampaignShadingScene`） |
| `SoundDescLR` | ObjectReference | LR（疑远距/低优先级）声音 | 157/225 → `TSoundDescriptor` |
| `SoundDescLRList` / `SoundDescList` | ObjectReference | 声音列表 | 63 / 36 → `TSoundDescriptorList` |
| `RepetitionPeriod` / `InfiniteLoop` / `RepetitionCount` | Float32 / Bool / UInt32 | 重复周期 / 无限循环 / 重复次数 | 26 条（0.167×8、0.2×5、0.1×5、0.6×3、4.0×3、0.4、1.0）/ 18 个 True / 8 个全 5 |
**调用关系**：← `TDepictionTemplate.Actions` 1,685、`TCompositeHappening.SubHappenings` 673、`TSelectHappening.SubHappenings` 60。→ `TSoundDescriptor` 338 次（181+157）、`TSoundDescriptorList` 99 次。T-34：#81412 是 tag1 复合动作的 [1]，`SoundDesc #94350` + `SoundDescLR #94351`，其 `TSoundStream #103182/#103183` 为声音文件。

**拼装提示**：克隆 #81412（T-34 主炮声）并保留 `SoundDesc`+`SoundDescLR` 配对（154/225 这样配）；改声音去克隆 `TSoundDescriptor`/`TheSoundStream`，别改共享的 #94350/#94351。`SoundDesc` 可直接用 TRAN 名（6 例），不一定用 TSoundDescriptor。只填一个列表字段也能加载。T-34 顶层 Actions 没有直挂 TSoundHappening（都嵌在 Composite 里）。

**待验证**：① 克隆 #81412，删掉 `SoundDescLR` → 预期远距离没有开火声；② 克隆后设 `InfiniteLoop=True`+`RepetitionPeriod=0.2` → 预期变成循环声（可用于引擎怠速音）。
## 不确定项
- `THeliApparenceModuleDescriptor` 仅名字+controller、无出引用，实际效果未实测；`DefaultMultiRenderTypeMaterialPack` 2,216 个全为 `CommonTexture_MotherCountryFlag_CHI`（T-34 是 RDA），疑为占位/默认值。
- `UsefulnessMask` 各 bit、`AsynchronousTextureSourceCarac`（4,681 全同值）、Selector 阈值单位（20000/45000 等）、`SousMobile` 与骨架挂点的精确关系、缺挂点表现、`MaxDuration` 单位均未验证。
- Actions 键第 2 段与 `TirContinu` 强相关（3,657/3,660）但未实测；第 3 段（1–21）与 key 匹配/兜底规则未知。编辑器 `/assemble` 不能删/解引用、不能导出回 NDF；新 mesh/贴图须另行进包，否则 `FileName` 只是纸面数据。
## 实验候选清单
| 优先级 | 类 / 字段 | 改法 | 预期观察 |
|---|---|---|---|
| P0 | `TMountedWeaponDescriptor.EffectTag` ↔ Actions 键 | 克隆链后仅把 #70663 的 EffectTag 改为 `weapon_effet_tag9`（T-34 模板无此键） | 主炮动作 FX/声音消失，验证"EffectTag = Actions 键第一段"是硬匹配 |
| P0 | `TResourceMultiMaterialMesh.FileName` | 克隆 #87908，`…/T-34/T-34.Ase2NdfBin` → `…/T-34_MID/T-34_MID.Ase2NdfBin`，接回 high 描述符 | 近景应显示中模；证明 3D 外观由该路径直通 |
| P0 | `TDepictionTemplate.Actions` 的 tir/tir_c | 克隆 #53658 后给 #70663 补一条 `[weapon_effet_tag1,tir_c,1]`，或翻转 TirContinu | 验证 TirContinu=True 时是否找 tir_c，缺失时是否回退 tir |
| P1 | `TUIResourceTexture.FileName` | 克隆 #28613，FileName 换另一张已有 PNG，单位 TextureForInterface 指向克隆 | 军械库卡图应换；验证 2D 贴图链 |
| P1 | `THaloModuleDescriptor` → `TCosmeticHaloDesc.DefaultRadius` | 克隆 #81201，780→2000，模板 #59025 的 Operators 换成克隆 | 选中光环半径变大；证明可见 halo 是算子不是 mesh |
| P1 | `TDepictionDescriptor.DisabledOperators` | 克隆 #70659（low）并删 `radar`/`fx_deplacement` | 低 LOD 下雷达/移动尘埃重新出现（验证这些是 LOD 开关） |
| P1 | `TActionCall.NamedParams.parPower` | 克隆 #103460，2.0→20.0，替换 copy 的 parPower | 枪口特效视觉强度/尺寸变化（effects.md） |
| P1 | `TPinnableValue.parShotCount` | 克隆 #102820，InitialValue 1.0→3.0 | 主炮每次触发显示 3 发（或 3 簇）效果 |
| P2 | `TActionCall.Action` | 克隆 #102835，Action TRAN 换 `FX_Tir_ObusHE` | 开火特效库切换；确认 Action 是 FX 入口 |
| P2 | `TActionDescriptorLaunchEffetOnSousMobile.SousMobile` | 克隆 #94119，改为 T-34 已在用的 `FX_Stress_01` | 开火帧效果移到 Stress_01 挂点或消失（按模型挂点） |
| P2 | `TActionDescriptorLaunchEffetOnSousMobile.MaxDuration` | 克隆 #94119，3.0→0.2 | 粒子被提前截断（验证秒与时长作用） |
| P2 | `TDepictionTemplate.Selector` 阈值 | 克隆一个 selector（勿改共享 #58999）把 HighMidLimit 20000→5000 | LOD 切换距离提前（验证阈值单位/距离） |
| P3 | `TSequencingActionHappening.ActionDescriptor` | 克隆 #81182，改指 `TActionCall #81186` | 是否接受 TActionCall 直包（3 种目标类的通用性） |
| P3 | `TCompositeHappening.SubHappenings` | 克隆 #59858，只留 TSoundHappening | 仅剩开火声；验证复合动作可拆分 |
| P3 | `TSoundHappening.SoundDescLR` | 克隆 #81412，去掉 SoundDescLR | 远距离/回退声音缺失 |
| P3 | `THeliApparenceModuleDescriptor` | 克隆直升机单位后改名/移除 HeliApparence | 无变化，或直升机专属表现受影响（判定其作用） |
> 拼装赋值语法沿用 `unit_editor.py`：字符串 `str:weapon_effet_tag9`、引用 `@模块id`、数值直接写。以上均为草稿层实验，未写回 NDF、未进游戏。
