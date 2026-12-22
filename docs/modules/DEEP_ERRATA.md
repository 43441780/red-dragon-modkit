# DEEP_ERRATA — 深度档案全局勘误（2026-12-22）

> 本文件记录跨类的口径错误与更正。阅读任何深档时，如结论依赖本文件所指的旧读法，以本文件为准。
> 出问题的是**工具命名/显示层**，不是 NDF 数据；`data/ndf/everything.ndfbin` 的哈希与结构计数不受影响。

## E-001：`0x09 + 0xAAAAAAAA` 是 **import 引用（IMPR slot）**，不是 TRAN 字符串表下标

### 现象

`core/ndf.py` 把 `T_TRANSTABLE = 0xAAAAAAAA` 当作“TransTableReference”，并在 `Model.render` / `ndf_explore.py` / `schema_reference.json` / `table_store` 里用该数字直接查 `n.trans[i]`，输出 `TRAN[n] 名字`。**这一读法对 0x09+0xAAAAAAAA 的字段是错误的**。

正确的读法（WRG-Patcher 源码与数据复核）：

- `archive/research/WRG-Patcher-src/src/ndf/composition/wire/NativeValueLayout.h` L94–99：`0x09` 后跟 `0xaaaaaaaa` 判为 **ReferenceKind::IMPORT**（4 字节 slot）。
- `DocumentReader.h` L35–36：用 `'IMPR'` 段（ReferenceTree）读导入路径、`'EXPR'` 读导出路径；`ReferenceTree.h` L88–117 是遍历实现。
- `everything.ndfbin` 的 `IMPR` 段共 **328 个 slot**，全部被使用，共 **13,043 条 import 引用**。
- 解析法（与原深档 `TInterfaceInGameResources.reproduction` 相同）：`off,size = n.section('IMPR')`；节点 `token,slot,childCount` 三个 u32；`slot != 0xFFFFFFFF` 时 `imp[slot] = '/'.join(path)`；子偏移相对 node+12。子节点 token 查 `n.trans[token]` 只用于**拼路径**，不是值本身。
- **IMPR 路径可以跨文件**：`$/UI/...` → components/manager 等 UI 层 ndfbin；`$/M3D/Shader/...` → shaders.ndfbin；不能只在 everything 里找。

### 已复核的实例（足以证明）

| 类 / 字段 | raw 值（旧显示） | IMPR 正确解析 |
|---|---|---|
| `TInterfaceInGameResources #115141.UIWargame2InGameManagerHandler` | raw 296 → 旧显示 `TRAN[296] MaterialBezierLine_BichromeNoShadow…` | **`$/UI/Managers/InGameManagerHandler`** → managers.ndfbin `TUIWargame2InGameManagerHandler #0` |
| 同上 `.UIWargame2InGameHUDResource` | raw 297 → 旧显示 `UILayer_2DInterface_InGame` | **`$/UI/Components/Wargame2InGameHUDResource`** → components.ndfbin `TUIWargame2InGameHUDResource #2226`（33 字段） |
| 同上 `.UIWargame2InGameAlertMessagesResource` | raw 298 → 旧显示 `MouseCursorAnimationDefault`（旧档误称“同名干扰”） | **`$/UI/Components/UIWargame2InGameAlertMessagesResource`** → components.ndfbin `TUIWargame2InGameAlertMessagesResource #2183`（MessageList 17 条 + Alignement） |
| `TBase_Apparence_Constante #18515` 的材质包字段 | 例：Forest raw 42 → 旧显示 `TRAN[42] Ghost_Damage`（旧档据此说“名实错位，跨 5 构建稳定，不能按名改”） | raw 42 → **`$/M3D/Shader/MultiRenderTypeMaterialPack_Forest`**（Forest 字段吻合）；**但并非全部字段名吻合**：batch41 复核 raw45 → `$/M3D/Scene/ShootVideoModeDisabled` → scene #1040 `TEugBMutableFloat`（不是材质包）；GhostUnit→Ghost_Damage、Stealth→Ghost、InBuilding→Forest 等仍需逐字段按 IMPR 核对。**结论：旧 TRAN 名作废，但“错位”是不是真有要逐字段判，不能一概说“都吻合/都错位”** |
| `TUniteAuSolDescriptor.TextureMotherCountryForInterface` | T-34 raw 80 → 旧显示 `n.trans[80]`，旧档以为是“TRAN raw+8 特例” | raw 80 → **`$/UI/Components/CommonTexture_MotherCountryFlag_RDA`**，与 T-34 的 MotherCountry='RDA' 一致，23 国全吻合；没有 +8 偏移 |
| `TLabelDrawer #113596.ShaderDescriptorTextureColorOverlay`、`TLabelRenderLayersManager #113599.RenderLayerArray/Camera`、`TGfxDescriptorTexte #115038` 的 Calque / MeshMaterial / FreeTypeGenerator | 旧档显示为不匹配的 `TRAN[…]` 名（如 Calque=`Fx_APShellOnWaterUnit`、FreeTypeGenerator=`IntrinsicOperatorAnd`） | **这些是 import，必须按 IMPR 解析后再下语义结论**；旧档里“名字对不上→可能失效数据”的判断**作废/待改** |

> 注：`TInterfaceInGameResources` 只有 3 个 import 字段，不是“17 字段的总表”。17 字段的 UI 聚合是 UI 层的 `TUIWargame2InGameResources #2204`（components.ndfbin，`$/UI/Components/InGameResourceWargame2`），经 manager handler #0 的 `InGameResource` import 0 再走一层。

### 影响范围 / 怎么读旧档

1. **凡“raw 数字”被写为 `TRAN[n]` 名字的字段**（NDF 类型显示为 `TransTableReference`，原始字节 `09 00 00 00 AA AA AA AA …`）——都是本次误读的候选，语义结论**不能只信旧名字**。要用 IMPR 解析后的路径重核。
2. **不受影响**：ObjectReference（`0xBBBBBBBB`）计数与图关系、EXE 静态地址/字段偏移、对象/实例数、label 的 `_ShortDatabaseName` 字符串（那是 TableString，非 import）、struct 计数、`IMPR/EXPR` 本身。
3. **受影响最明显的已验收类**（建议优先复核）：
   - `TBase_Apparence_Constante` — 材质包字段的旧 TRAN 名全部作废，需按 IMPR 逐字段重解；**Forest=42 确实→MultiRenderTypeMaterialPack_Forest，但说“名字全吻合/错位撤销”过于笼统**（raw45 → $/M3D/Scene/ShootVideoModeDisabled；GhostUnit→Ghost_Damage、Stealth→Ghost、InBuilding→Forest 等仍不按名对应）。`ViewVariantDescriptor→#18516 Calque_Opaque` 是 OREF 不受影响。
   - `TParamShaderModifier_Constante #18517` 的 `DeactivateAllMultiRenderTypeMaterialPack` raw45 → **IMPR[45] = `$/M3D/Scene/ShootVideoModeDisabled` → scene #1040 TEugBMutableFloat（Value=1.0）**，旧 `TRAN[45] MultiRenderTypeMaterialPack_Forest_Stealth`（甚至被 schema 当作同名）是诱饵；需要按 IMPR 重读（batch41）。
   - `TBaseUniteConstantes.VisibilityRangeInfanterie` raw47 → **IMPR[47] = `$/GFX/Visibility/AllRanges/Zoom34_Infanterie_Low` → GFX 可见范围**，旧 `TRAN[47] ShootVideoModeDisabled` 也是误读（batch41）。
   - `TEnumAlertMessageType` — `UIWargame2InGameAlertMessagesResource` 字段是 import 298 指向同名 UI 对象 #2183，**不是“同名干扰”**；其 17 个枚举值与 #2183.MessageList 同序的结论仍成立。
   - `TGfxDescriptorTexte` — Calque/MeshMaterial/FreeTypeGenerator 等 import 需重解；FILENAME `_ShortDatabaseName` 不受影响；`GFxInstanceDirectRenderHandler→#18548` 的 OREF 不受影响。
   - `TLabelDrawer`、`TLabelRenderLayersManager`、`TLabelManager`（Camera/SceneForCallbacks）、`THelperVisibility`（World/Camera/RangeList）、`TCityLabelDescriptor`（Camera）等带 `TRAN[…]` 的字段。
   - `TUniteAuSolDescriptor` 的“国旗 raw+8”→IMPR[80] 解释；旧档的其它 OREF 关系不变。
   - 其它凡有 `TRAN[n]` 字样的旧深档：一律按“import slot n，需 IMPR 解析”重读。
4. **写回工具**：`NdfEditor.set_scalar` / 表编辑器对这类字段展示的 `tran:` 值不可用于 import；写 import 值需保持 raw u32 slot 并避免破坏 IMPR/引用树。现有 `$tran` 表示法需视为 display-only，不应据此改数据。
5. **新的子 Agent 派工提示**：prompt 里要写明 “`0x09+0xAAAAAAAA` 是 IMPR import，不是 TRAN 下标；需要时用 IMPR ReferenceTree 解析路径再下结论；不要直接引用 `n.trans[…]` 名字。”

### 来源 / 证据

- `data/modules/deep/TInterfaceInGameResources.json`（含 `corrections_to_prior_dossiers`、`reproduction`、`evidence`）与同名 MD。
- `data/modules/deep/TEnumAlertMessageType.json`（17 值与 UI #2183 MessageList 同序；该对象本身就由 import 298 指向）。
- WRG-Patcher 源码 `NativeValueLayout.h` / `DocumentReader.h` / `ReferenceTree.h`（archive/research/WRG-Patcher-src）。
- 深档复核：`TBase_Apparence_Constante`、`TUniteAuSolDescriptor`、`TInterfaceInGameResources`。

### E-001 补充（batch38 复核）：旧档里最常见的高频误读

- **`Camera` raw slot 3** → IMPR[3] = **`$/M3D/Scene/CameraPrincipale`** → `scene.ndfbin` 导出 #1 **`TCameraWithMover`**（InitialDataRecord → #2 `TCameraDataRecordRTTI`：Fov=0.785398、FrontClipping=1000、Position z=200000）。旧档 `TRAN[3] DefaultWorld` 是 `n.trans[3]` 巧合；everything 的 114 个 `Camera` 字段（24 类）全是 raw slot 3。
- **`Scene2D` raw slot 192** → IMPR[192] = **`$/M3D/Scene/Scene_2D_Interface`** → scene.ndfbin **`TSceneInterface2D #776`**（`PreserveRatioForViewPort2D=True`）；旧 `TRAN[192] Fx_Deplacement_Boat_Front` 是误读。全库 6 个 Scene2D 字段同此。
- `TLabelTransformPostTranslateForArea` 的 mapia 引用：`TAreaManager.LabelTransformPostTranslateForArea` 的 raw 11 也是 **IMPR[11] → `$/GFX/Everything/LabelTranslateForArea` → #18613**，不是 TRAN[11] `ScriptZoneManagerProxy`。271 个 mapia × 4 个 TAreaManager = 1,084 条 import 引用 + 2 条 OREF（#18604[1] / #18609[0]）。
- 影响：所有旧档中把 Camera/Scene2D/材质包/UI 资源等说成 “TRAN[n] 名字”的句子请按本节重读；相应语义（如“Camera 全是 DefaultWorld”“Scene2D 名字像船特效”）作废。

## E-002：`TLabelTransformScaleAsInterface` 只缩放旋转基（行 0–2），不是“四行同乘”

- `TLabelTransformScaleAsInterface #113494` 的 EXE apply `0xe66b20`：读 `[0x204b150]+0x118` 得 `s`；**null → ret；`s==1.0f` → skip**；否则行 0/1/2 各乘 `s`，**行 3（state+0x30 平移行）乘 1.0 保持不变**。
- 所以旧说法“四行同乘”（在 TLabelTransformationComposition / TLabelTransformPostTranslate / TLabelTransformPreTranslate / TLabelTransformFaceCam / TLabelTransformFakePerspective 等档）有误：**PostTranslate 的 z（1000/18000/100 等）与 PreTranslate 的 (0,−50,0) 不会被本类缩放**。
- 该步只会缩方向基，不缩放锚点；与 Post/Pre 可交换，但与改行 0–2 的 FaceCam/PixelConstant 不可交换（顺序重要）。
- 来源：`data/modules/deep/TLabelTransformScaleAsInterface.json` 与 MD（apply 0xe66b20，vtable 0x19ddd28+0x28）。

## E-003：`TLabelTransformPostTranslate` 的 Translation 广播 lane4 为 0（不是 z）

- 旧档称 `shufps` 后得到 `[x,y,z,z]` 使平移行第 4 分量也 +z；按指令与等价 SSE 实测应为 **`[x,y,z,0]`**（输入 (3,−50,7) → (3,−50,7,0)）。Post 同样不改 lane4。
- 另：Pre 与 Post 都只写 row3，Pre 只读 row0..2 → 二者代数上可交换（旧 T-LTC-02 的“换序会变”应废弃）。
- 来源：`data/modules/deep/TLabelTransformPreTranslate.json` 的 `corrections_to_prior_dossiers`；`TLabelTransformPostTranslate.json/.md` 对应句待 lead/作者复核后改。

## E-004：`GetFromContext_*` 的 `Variability` 与 `IntrinsicCall_*` 的 `Intrinsic` 也是 IMPR import

`TModernWarfarePlayerXPCalculatorDescriptor` 深档（batch39）核出：

- **`Variability` raw 29** → **IMPR[29] = `$/Variability/Fx`**，不是旧档写的 `TRAN[29] 'System'`。凡 `TGetFromContext_*`（Float/I32/U32/String/Bool 等）深档中的 “Variability=System / TRAN[29]” 都是误读；真实 import 路径是 `$/Variability/Fx`（全族取样相同）。
- **`Intrinsic` raw 30–35** → **IMPR[30..35] = `$/System/EvaluableIntrinsics/{ifte, IntrinsicOperatorMul, IntrinsicOperatorGreater, IntrinsicOperatorAdd, IntrinsicOperatorSub, IntrinsicOperatorDiv}`**（玩家 XP 计算器闭包 21 处）；**raw 37（round）与 raw 182（ToVector）等同理是 import slot**，路径在 `$/System/EvaluableIntrinsics/...` 名下。
  - 早先 “Intrinsic 是 EvaluableIntrinsics **枚举内码**，不是 TRAN 下标” 的 errata **方向对、机制错**：正确机制是 **IMPR import slot** 指向 EvaluableIntrinsics 的路径名；旧档里引用的 `n.trans[raw]` 名字当然仍是误读。
  - 语义名（30=ifte, 31=Mul, 32=Greater, 33=Add, 34=Sub, 35=Div, 36=Lesser, 37=round, 38=Equal, 266=And, 267=GreaterEqual, 268=Or）与 IMPORT 路径名一致，可继续使用；但“内码数字本身”不是枚举值，写回时须保留对应 import slot。
- 受影响旧档（已加 `lead_errata_2026_12_22` 的就包含）：`TGetFromContext_Float/I32/U32/String/Bool`、`TIntrinsicCall_1Param/2Param/3Param/NParam`；`TModernWarfarePlayerXPCalculatorDescriptor` 本身是纠正来源，不需改。
- 来源：`data/modules/deep/TModernWarfarePlayerXPCalculatorDescriptor.json/.md`（其 E-001 说明）、`TModernWarfareResourcesAccesser` 深档的 1/2 资源 key 同属 import/常量对齐语境。

## E-001c：ZoneManager 系列的 import 更正（batch42）

`TScriptZoneManagerDescriptor` 深档重新按 IMPR 解析后：

- `TScriptZoneManagerDescriptor #115036.AreaManagerProxy` raw 277 → **`$MG/../ScriptZoneManagerProxy` 实际 IMPR 路径 `$/M3D/Scene/ScriptZoneManagerProxy`**（旧显示 `SFX_Tir_CanonAP_5_Instant_01` 错）。
- `TCommandementZoneManagerDescriptor #18574` 与 `TDeploiementZoneManagerDescriptor #18575` 的 `AreaManagerProxy` raw 55 → **IMPR[55] = `$/M3D/Scene/CommandZoneManagerProxy`**（旧显示 `WorldFloorForIAProxy` 错）；**不是** WorldFloorForIAProxy。
- `#115089` raw 292 → **`$/M3D/Scene/CampagneDynamiqueZoneManagerProxy`**。
- `#18580.MeshMaterial` 应为 **`$/M3D/Shader/Material_AreaFill_Deploiement`**（旧 `Everything` 错）；`#18583` 的 Material/VisibilityRange 为 `MaterialBezierLine_Bichrome` / `Zoom12bis`。
- `THelperVisibility #18559` 的 3 个旧 TRAN 名作废：`World=IMPR[0] $/M3D/Scene/DefaultWorld`、`Camera=IMPR[3] $/M3D/Scene/CameraPrincipale`、`RangeList=IMPR[53] $/GFX/Visibility/AllRanges`（旧 `UILayer_3D_Label` 错）。
- 已把旧档 `TCommandementZoneManagerDescriptor`、`TDeploiementZoneManagerDescriptor`、`THelperVisibility`、`TPathGroupManager` 的 JSON 加 `lead_errata_2026_12_22`（若未加，请以本文件为准）。`deep_state.json.errata.E-001c` 已记。

## E-001d：其他零星 import 更正（batch41/42）

- `TPointCloudProviderOperatorDesc` 深档：`#94193.Action` raw 106 为 **IMPR → `$/GFX/Everything/Fx_Amphibie_Splash` → gamefx.ndfbin `#3263 TSimultaneousActionForActionCallTemplate` → …**，不是 `TRAN[106] PointCloudProviderPrincipal`；raw105/107 旧名 `FX_Vehicule_Dest02_Fire` / `Fx_Deplacement_Amphibie_NoPropulsion` 也要按 IMPR 重解。
- `TShowRoomDeckRuleManager` 深档：`TDeckRulesModifier.Texture` raw 313–321 是 IMPR → `$/UI/Components/OutgameTexture_DeckBonusWeapon{Armored,Mecanized,Motorised,Para,Marine,AirAssault,Navy}` 与 `OutgameTexture_DeckBonusCatB/CatC`；旧 `TDeckRulesModifier.md` 的 TRAN 名作废。
- `TParamShaderModifier_Constante #18517.DeactivateAllMultiRenderTypeMaterialPack` raw45 → **`$/M3D/Scene/ShootVideoModeDisabled` → scene #1040 TEugBMutableFloat**（不是材质包）；`TBaseUniteConstantes.VisibilityRangeInfanterie` raw47 → **`$/GFX/Visibility/AllRanges/Zoom34_Infanterie_Low`**（见 E-001b）。

## E-001e：`TAreaEffect` 旧“材质名错位”应撤销（batch43 `TStrategicMapZoneManagerDescriptor_MW` 深档）

- 旧 `TAreaEffect` 深档的 26 个 `MeshMaterial` 被旧工具显示为毫不相干的 `TRAN` 名，并据此判“机械填充、名实错位”。按 IMPR 重读后，`#24–#45` 与 22 个 `*_Effect_*` 字段语义**一一对应**，旧结论应撤销。
- 例：`#115090`（TStrategicMapZoneManager 私有 TAreaEffect）的 `MeshMaterial` raw295 → `$/M3D/Shader/Material_DynamicCampaign_Area_Fill` → shaders.ndfbin #159 `TMeshMaterial`。
- 同时更正 `TStrategicMapZoneManagerDescriptor_MW #115089` 的 3 个代理：AreaManagerProxy raw292 → `$/M3D/Scene/CampagneDynamiqueZoneManagerProxy` → scenerydatabaseproxies.ndfbin #18 `TAreaManagerProxy`；ReinforcementArrowManagerProxy 293 → #19 `TStrategicMapReinforcementArrowManagerProxy`；MoveOrderManagerProxy 294 → #20 `TStrategicMapMoveOrderManagerProxy`。
- `TAreaEffect` 与 `TStrategicMapZoneManagerDescriptor_MW` 的 JSON 已加 `lead_errata_2026_12_22`。

## E-001f：`TSoundAndMusicSwitchDescriptor #18514.SoundServiceVolumesDescriptor` raw39 是 IMPR

- raw 39 → **`$/SoundServiceVolumes/soundServicesVolumesDescriptor`** → `pc/ndf/nonpatchable/soundservicevolumes.ndfbin` **#24 `TSoundServiceVolumesDescriptor`**（48 对象：24 mode selector + 23 音量预设）。旧 `TRAN IntrinsicOperatorEqual` 是误读。
- 另：`TShowRoomDeckRuleManager` 深档给出 `TDeckRulesModifier.Texture` raw 313–321 的 `OutgameTexture_DeckBonus*`（E-001d）。
- 来源：`data/modules/deep/TSoundAndMusicSwitchDescriptor.json/.md`、`TShowRoomDeckRuleManager.json/.md`。
