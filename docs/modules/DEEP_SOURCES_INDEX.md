# 375 类深档 · 全库来源索引

> 自动生成：`core/audit_sources.py` · 2026-12-22 18:02:38。**请勿手改本索引**；修改请改各 `data/modules/deep/<类>.json` 的 `sources` 后重新运行脚本。

深档逐类正文见 [deep/](<deep/>)；机器可读完整来源（逐条原文、URL、类别、红旗）见 [`data/reports/compliance_sources.json`](../../data/reports/compliance_sources.json)。

## 总览

| 指标 | 数值 |
|---|---:|
| 深档类数（JSON / MD） | 375 / 375 |
| `sources` 条目总数 | 7277 |
| 去重后的来源文本 | 7025 |
| 含 http(s) URL 的条目 / 唯一 URL | 615 / 223 |
| 带外部 URL 的类 | 224 / 375 |
| 仅内部依据（无 URL）的类 | 151 |
| 空来源类 | 0 |
| 缺少明确 `data/` 依据类 | 0 |
| MD 缺少来源/证据类标题 | 0 |
| MD 未出现 JSON 中全部 URL 的类 | 0 |

**口径**：`sources` 是各深档 JSON 中的原样列表；一条来源字符串可能同时命中多个类别（data/docs/archive/code/external_url/other）。`external_url` 只表示该条含 http(s) 链接，**不表示我们已核实该链接的许可或版权状态**。链接/来源的许可审计是后续步骤（见 `docs/COMPLIANCE_AUDIT.md`）。

### 类别命中（按来源条目，可重叠）

| 类别 | 条目数 |
|---|---:|
| docs | 4209 |
| code | 2504 |
| archive | 1920 |
| data | 1309 |
| external_url | 526 |
| other | 203 |

### 外部域名（按出现类数 / 唯一 URL 数）

| 域名 | 出现类数 | 唯一 URL 数 |
|---|---:|---:|
| `github.com` | 89 | 24 |
| `steamcommunity.com` | 87 | 55 |
| `github-wiki-see.page` | 67 | 5 |
| `wargame.fandom.com` | 33 | 18 |
| `raw.githubusercontent.com` | 24 | 7 |
| `www.wargame-rd.com` | 27 | 4 |
| `eugensystems.com` | 20 | 1 |
| `docs.google.com` | 18 | 5 |
| `blacktearemos.github.io` | 11 | 8 |
| `steamsolo.com` | 14 | 7 |
| `bbs.3dmgame.com` | 12 | 7 |
| `forum.quartertothree.com` | 12 | 10 |
| `intrepidtoad.com` | 10 | 4 |
| `readonly.wiki` | 10 | 1 |
| `c.tieba.baidu.com` | 9 | 4 |
| `en.wikipedia.org` | 9 | 1 |
| `www.pcgamingwiki.com` | 6 | 2 |
| `www.cr173.com` | 5 | 1 |
| `wikiwiki.jp` | 5 | 3 |
| `jump2.bdimg.com` | 5 | 1 |
| `www.moddb.com` | 4 | 3 |
| `en.namu.wiki` | 4 | 3 |
| `blog.csdn.net` | 3 | 2 |
| `www.reddit.com` | 3 | 2 |
| `cdn.focus-home.com` | 3 | 2 |
| `download.csdn.net` | 3 | 1 |
| `wgrd-cons-tools.readthedocs.io` | 2 | 1 |
| `www.cheatbook.de` | 2 | 1 |
| `www.nexusmods.com` | 2 | 2 |
| `actofwar.fandom.com` | 2 | 1 |
| `forums.somethingawful.com` | 2 | 2 |
| `gl.ali213.net` | 2 | 2 |
| `www.scribd.com` | 2 | 1 |
| `toramarugames.com` | 1 | 2 |
| `www.cnblogs.com` | 2 | 1 |
| `steamdb.info` | 1 | 2 |
| `w.atwiki.jp` | 1 | 1 |
| `tiebac.baidu.com` | 1 | 1 |
| `ja.namu.wiki` | 1 | 1 |
| `zhuanlan.zhihu.com` | 1 | 1 |

（其余 23 个域名见 `data/reports/compliance_sources.json` 的 `domains`。）

## 来源缺口 / 待办

### no_external_url（151 类）

`FxEvent_OnAddToWorld`、`FxEvent_OnRemoveFromWorld`、`TActionCall`、`TAdditionalMaterialTags`、`TAlias`、`TAllianceDescriptionModuleDescriptor`、`TAreaColor`、`TAreaEffect`、`TBase_Apparence_Constante`、`TBatimentPaths`、`TBombHappening`、`TCityLabelDescriptor`、`TCompanyUnitModuleDescriptor`、`TConstantFloat`、`TConstantInteger`、`TConstantWideString`、`TContinuousSoundImpactHappening`、`TCosmeticDegatFXOperatorDesc`、`TCosmeticHingeOperatorDesc`、`TCosmeticLaunchActionDesc`、`TCosmeticMovementFXOperatorDesc`、`TCosmeticMovementSoundOperatorDesc`、`TCosmeticRotorPortingDesc`、`TCosmeticSetToPoseOperatorDesc`、`TCosmeticSkeletalAnimationOperatorDesc`、`TCosmeticStateDBWriterOperatorDesc`、`TCosmeticTorsoTwisterOperatorDesc`、`TCosmeticTurretOperatorDesc`、`TCosmeticWheelsOperatorDesc`、`TCurrentProductionFeedbackManager`、`TCurrentSelectionFeedbackManager`、`TDebugDepictionSelector`、`TDebugLabelDescriptor`、`TDepictionAnimationTreeNode`、`TDepictionPylonSelector`、`TDynamicPathDrawerDescriptor`、`TEnumAlertMessageType`、`TEnumUnitTypeForPool`、`TEugBDicoPBaseClass`、`TEugBListPBaseClass`、`TEugBWideString`、`TEvaluationMenaceConstantesDescriptor`、`TFeedbackLabelDescriptor`、`TFeedbackTextManager`、`TFiringHappening`、`TFunctionDeclaration`、`TFxHandler`、`TGFxInstanceDirectRenderHandler`、`TGdcFastAccessKey`、`TGetFromContext_Bool`、`TGetFromContext_Float`、`TGetFromContext_I32`、`TGetFromContext_String`、`TGetFromContext_U32`、`TGfxBuilder`、`TGfxDescriptor`、`TGfxDescriptorAnimation`、`TGfxDescriptorChassis`、`TGfxDescriptorChassis_Operator`、`TGfxDescriptorDebugLabel`、`TGfxDescriptorInfoPanelEtiquette3D`、`TGfxDescriptorPath`、`TGfxDescriptorPorteurGroupHelper`、`TGfxDescriptorRotor`、`TGfxDescriptorRotorPack`、`TGfxDescriptorUnderCursor`、`TGfxLevelBuildStateGeoDatabaseModification`、`TGfxProperties`、`THelperVisibility`、`THierarchicalASEModelSkeletonMask`、`THudSoundDescriptor`、`TIASkirmishDescriptor`、`TIASkirmishList`、`TImpactHappening`、`TInfoAxeRotation`、`TInterfaceInGameResources`、`TIntrinsicCall_2Param`、`TIntrinsicCall_3Param`、`TIntrinsicCall_NParam`、`TLabelDrawer`、`TLabelManager`、`TLabelRenderLayersManager`、`TLabelTransformFaceCam`、`TLabelTransformFakePerspective`、`TLabelTransformPixelConstant`、`TLabelTransformPostTranslate`、`TLabelTransformPreTranslate`、`TLabelTransformScaleAsInterface`、`TLabelTransformVerticalFollowView`、`TLabelTransformVerticalQuantizedOrientation`、`TLabelTransformationComposition`、`TLevelBuildFXEntryRemapper`、`TLodSelector`、`TMacroActionDescriptor_Deploy`、`TMimeticWorldDescriptor`、`TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor`、`TModernWarfareLabelTransformation`、`TModernWarfareStrategicTeamInviteModeModuleDescriptor`、`TModernWarfareUnitDescriptorResource`、`TModernWarfareUnitRatioDescriptor`、`TModernWarfareVisibilityRollRuleDescriptor`、`TModuleSelectorCondition_OR`、`TMountainLabelDescriptor`、`TMouseCursorAnimationSoftware`、`TMouvementHandler_BarycentreModuleDescriptor`、`TNdfVectorList`、`TNewObjectiveManager`、`TParagraphStyle`、`TParamShaderModifier_Constante`、`TPathAndArrowSizeMultiplierHelper`、`TPathDrawingManager`、`TPathGroupManager`、`TPathStateDescriptorStraight`、`TPiggyBankDescriptor`、`TPointCloudProviderOperatorDesc`、`TPoolModel`、`TResourceAnimationMapHolder`、`TResourceDescriptorTextureAnimation`、`TResourceMultiMaterialMesh`、`TResourceTexture`、`TSelectHappening`、`TSelectionDisplayOrderWargame`、`TShowRoomDeckRuleManager`、`TShowRoomNdfDeck`、`TShowRoomNdfDeckPack`、`TSimultaneousAction`、`TSmokeModuleDescriptor`、`TSoundDescriptorList`、`TSoundHappening`、`TSoundManager`、`TSoundSettings`、`TStateEngineModuleDescriptor`、`TStrategicAllianceDescriptionModuleDescriptor`、`TStrategicMapAutoResolveCalculatorDescriptor`、`TTeamCurrencyManagerModuleDescriptor`、`TTeamStrategicActionModuleDescriptor`、`TTypeListForPlane`、`TUICadreDrawer`、`TUIWargame2TacticalShootingFeedbacksResource`、`TUnitLevelBuildViewDescriptor`、`TUnitListCompanyModuleDescriptor`、`TUniteDescriptorBarycentre`、`TUnite_Gdc_AnimationFastAccessor`、`TVisibilityRangeContainer`、`TVisionCircle3Renderer`、`TWargameDeckEndOfMissionRules`、`TWargameEventInfoManagerDescriptor`、`TWargameIALogicAccesser`、`TWargameTeamProductionModuleDescriptor`、`TWorldConstantes`、`TWreckageAndLodSelector`

> `no_external_url` 只是说明该类只有内部来源（`data/`/`docs/`/`archive/`/`core/`）；不代表没有来源。真缺口是 `empty_sources` / `missing_data_source` / 缺失 MD。

## 375 类来源索引（逐类）

| 类（链接到 MD） | sources | 唯一 URL | 类别 | flags |
|---|---:|---:|---|---|
| [FxEvent_OnAddToWorld](deep/FxEvent_OnAddToWorld.md) | 18 | 0 | data,docs,archive,code,other | no_external_url |
| [FxEvent_OnRemoveFromWorld](deep/FxEvent_OnRemoveFromWorld.md) | 11 | 0 | data,docs,archive,code,other | no_external_url |
| [TAcknowHQIntelContainerDescriptor](deep/TAcknowHQIntelContainerDescriptor.md) | 14 | 2 | data,docs,archive,code,external_url,other | — |
| [TAcknowHQIntelDescriptor](deep/TAcknowHQIntelDescriptor.md) | 14 | 2 | data,docs,archive,code,external_url,other | — |
| [TAcknowManagerDescriptor](deep/TAcknowManagerDescriptor.md) | 20 | 2 | data,docs,archive,code,external_url | — |
| [TAcknowUnitContainerDescriptor](deep/TAcknowUnitContainerDescriptor.md) | 13 | 2 | data,docs,archive,code,external_url | — |
| [TAcknowUnitDescriptor](deep/TAcknowUnitDescriptor.md) | 13 | 3 | data,docs,archive,code,external_url | — |
| [TActionCall](deep/TActionCall.md) | 16 | 0 | data,docs,archive,code,other | no_external_url |
| [TActionDescriptorLaunchEffetOnSousMobile](deep/TActionDescriptorLaunchEffetOnSousMobile.md) | 13 | 3 | data,docs,archive,code,external_url | — |
| [TAdditionalMaterialTags](deep/TAdditionalMaterialTags.md) | 21 | 0 | data,docs,archive,code,other | no_external_url |
| [TAirplaneConstantesModernWarfareDescriptor](deep/TAirplaneConstantesModernWarfareDescriptor.md) | 28 | 7 | data,docs,archive,code,external_url,other | — |
| [TAirplaneModuleDescriptor](deep/TAirplaneModuleDescriptor.md) | 16 | 1 | data,docs,archive,code,external_url | — |
| [TAirplanePhysicsConfiguration](deep/TAirplanePhysicsConfiguration.md) | 25 | 6 | data,docs,archive,code,external_url,other | — |
| [TAlias](deep/TAlias.md) | 18 | 0 | data,docs,archive,code,other | no_external_url |
| [TAllUnits](deep/TAllUnits.md) | 15 | 1 | data,docs,archive,code,external_url,other | — |
| [TAllianceDescriptionModuleDescriptor](deep/TAllianceDescriptionModuleDescriptor.md) | 14 | 0 | data,docs,archive,code | no_external_url |
| [TAmmunition](deep/TAmmunition.md) | 19 | 3 | data,docs,archive,code,external_url | — |
| [TApparenceModelModuleDescriptor](deep/TApparenceModelModuleDescriptor.md) | 16 | 3 | data,docs,archive,code,external_url | — |
| [TAreaColor](deep/TAreaColor.md) | 16 | 0 | data,docs,archive,code,other | no_external_url |
| [TAreaEffect](deep/TAreaEffect.md) | 11 | 0 | data,docs,archive,code,other | no_external_url |
| [TArmorDescriptor](deep/TArmorDescriptor.md) | 20 | 3 | data,docs,archive,code,external_url | — |
| [TAttacheAeroportModuleDescriptor](deep/TAttacheAeroportModuleDescriptor.md) | 29 | 5 | data,docs,archive,code,external_url | — |
| [TBaseClass](deep/TBaseClass.md) | 18 | 1 | data,docs,archive,code,external_url | — |
| [TBaseUniteConstantes](deep/TBaseUniteConstantes.md) | 25 | 2 | data,docs,archive,code,external_url | — |
| [TBase_Apparence_Constante](deep/TBase_Apparence_Constante.md) | 22 | 0 | data,docs,archive,code,other | no_external_url |
| [TBatimentPaths](deep/TBatimentPaths.md) | 8 | 0 | data,docs,archive,code | no_external_url |
| [TBlindageProperties](deep/TBlindageProperties.md) | 22 | 4 | data,docs,archive,code,external_url | — |
| [TBombHappening](deep/TBombHappening.md) | 21 | 0 | data,docs,archive,code | no_external_url |
| [TBuildingModuleDescriptor](deep/TBuildingModuleDescriptor.md) | 18 | 3 | data,docs,archive,code,external_url | — |
| [TCapturableModuleDescriptor](deep/TCapturableModuleDescriptor.md) | 25 | 3 | data,docs,archive,code,external_url,other | — |
| [TCityLabelDescriptor](deep/TCityLabelDescriptor.md) | 18 | 0 | data,docs,archive,code | no_external_url |
| [TCommandManagerModuleDescriptor](deep/TCommandManagerModuleDescriptor.md) | 21 | 3 | data,docs,archive,code,external_url | — |
| [TCommandementZoneManagerDescriptor](deep/TCommandementZoneManagerDescriptor.md) | 20 | 2 | data,docs,archive,code,external_url | — |
| [TCompanyUnitModuleDescriptor](deep/TCompanyUnitModuleDescriptor.md) | 23 | 0 | data,docs,archive,code | no_external_url |
| [TCompositeHappening](deep/TCompositeHappening.md) | 19 | 2 | data,docs,archive,code,external_url | — |
| [TConstantBool](deep/TConstantBool.md) | 22 | 2 | data,docs,archive,code,external_url | — |
| [TConstantFloat](deep/TConstantFloat.md) | 21 | 0 | data,docs,archive,code,other | no_external_url |
| [TConstantInteger](deep/TConstantInteger.md) | 23 | 0 | data,docs,archive,code,other | no_external_url |
| [TConstantLocalisationToken](deep/TConstantLocalisationToken.md) | 23 | 1 | data,docs,archive,code,external_url,other | — |
| [TConstantWideString](deep/TConstantWideString.md) | 24 | 0 | data,docs,archive,code,other | no_external_url |
| [TContinuousSoundImpactHappening](deep/TContinuousSoundImpactHappening.md) | 13 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticCaterpillarTrackOperatorDesc](deep/TCosmeticCaterpillarTrackOperatorDesc.md) | 23 | 1 | data,docs,archive,code,external_url | — |
| [TCosmeticChassisPortingDesc](deep/TCosmeticChassisPortingDesc.md) | 19 | 1 | data,docs,archive,code,external_url,other | — |
| [TCosmeticDegatFXOperatorDesc](deep/TCosmeticDegatFXOperatorDesc.md) | 18 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticHaloDesc](deep/TCosmeticHaloDesc.md) | 28 | 1 | data,docs,archive,code,external_url,other | — |
| [TCosmeticHingeOperatorDesc](deep/TCosmeticHingeOperatorDesc.md) | 23 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticLaunchActionDesc](deep/TCosmeticLaunchActionDesc.md) | 27 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticMovementFXOperatorDesc](deep/TCosmeticMovementFXOperatorDesc.md) | 22 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticMovementSoundOperatorDesc](deep/TCosmeticMovementSoundOperatorDesc.md) | 17 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticMvtCarouselOperatorDesc](deep/TCosmeticMvtCarouselOperatorDesc.md) | 12 | 1 | data,docs,archive,code,external_url | — |
| [TCosmeticRotorPortingDesc](deep/TCosmeticRotorPortingDesc.md) | 21 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticSetToPoseOperatorDesc](deep/TCosmeticSetToPoseOperatorDesc.md) | 27 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticSkeletalAnimationOperatorDesc](deep/TCosmeticSkeletalAnimationOperatorDesc.md) | 29 | 0 | data,docs,archive,code | no_external_url |
| [TCosmeticStateDBWriterOperatorDesc](deep/TCosmeticStateDBWriterOperatorDesc.md) | 24 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticTorsoTwisterOperatorDesc](deep/TCosmeticTorsoTwisterOperatorDesc.md) | 22 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticTurretOperatorDesc](deep/TCosmeticTurretOperatorDesc.md) | 21 | 0 | data,docs,archive,code,other | no_external_url |
| [TCosmeticWheelsOperatorDesc](deep/TCosmeticWheelsOperatorDesc.md) | 23 | 0 | data,docs,archive,code,other | no_external_url |
| [TCriticalEffectModuleDescriptor](deep/TCriticalEffectModuleDescriptor.md) | 15 | 3 | data,docs,archive,code,external_url | — |
| [TCriticalEffect_AddDamages](deep/TCriticalEffect_AddDamages.md) | 17 | 4 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_DieDieDie](deep/TCriticalEffect_DieDieDie.md) | 25 | 5 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_DisableShoot](deep/TCriticalEffect_DisableShoot.md) | 21 | 5 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_DisableShootInMotion](deep/TCriticalEffect_DisableShootInMotion.md) | 29 | 10 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_Disrupt](deep/TCriticalEffect_Disrupt.md) | 24 | 4 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_EvacuateAirplane](deep/TCriticalEffect_EvacuateAirplane.md) | 21 | 4 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_IncreaseFuelConsumption](deep/TCriticalEffect_IncreaseFuelConsumption.md) | 21 | 6 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_LimitPrecision](deep/TCriticalEffect_LimitPrecision.md) | 17 | 3 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_LimitVision](deep/TCriticalEffect_LimitVision.md) | 21 | 5 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_LoseFuel](deep/TCriticalEffect_LoseFuel.md) | 23 | 5 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_ReduceHelicoManiability](deep/TCriticalEffect_ReduceHelicoManiability.md) | 22 | 4 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_ReduceIdentification](deep/TCriticalEffect_ReduceIdentification.md) | 24 | 5 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_ReduceRotation](deep/TCriticalEffect_ReduceRotation.md) | 19 | 3 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_ReduceSpeed](deep/TCriticalEffect_ReduceSpeed.md) | 20 | 5 | data,docs,archive,code,external_url,other | — |
| [TCriticalEffect_RemoveAmmo](deep/TCriticalEffect_RemoveAmmo.md) | 20 | 5 | data,docs,archive,code,external_url,other | — |
| [TCurrentProductionFeedbackManager](deep/TCurrentProductionFeedbackManager.md) | 21 | 0 | data,docs,archive,code,other | no_external_url |
| [TCurrentSavingVersion](deep/TCurrentSavingVersion.md) | 14 | 1 | data,docs,archive,code,external_url | — |
| [TCurrentSelectionFeedbackManager](deep/TCurrentSelectionFeedbackManager.md) | 25 | 0 | data,docs,archive,code,other | no_external_url |
| [TDebugDepictionSelector](deep/TDebugDepictionSelector.md) | 20 | 0 | data,docs,archive,code,other | no_external_url |
| [TDebugLabelDescriptor](deep/TDebugLabelDescriptor.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TDebugModuleDescriptor](deep/TDebugModuleDescriptor.md) | 20 | 2 | data,docs,archive,code,external_url | — |
| [TDeckAttributes](deep/TDeckAttributes.md) | 24 | 1 | data,docs,archive,code,external_url,other | — |
| [TDeckConstraints](deep/TDeckConstraints.md) | 23 | 1 | data,docs,archive,code,external_url | — |
| [TDeckRulesModifier](deep/TDeckRulesModifier.md) | 12 | 2 | data,docs,archive,code,external_url | — |
| [TDepictionAnimationTreeNode](deep/TDepictionAnimationTreeNode.md) | 17 | 0 | data,docs,archive,code,other | no_external_url |
| [TDepictionDescriptor](deep/TDepictionDescriptor.md) | 16 | 2 | data,docs,archive,code,external_url | — |
| [TDepictionMissileSelector](deep/TDepictionMissileSelector.md) | 21 | 1 | data,docs,archive,code,external_url,other | — |
| [TDepictionPylonSelector](deep/TDepictionPylonSelector.md) | 20 | 0 | data,docs,archive,code,other | no_external_url |
| [TDepictionPylonSet](deep/TDepictionPylonSet.md) | 23 | 1 | data,docs,archive,code,external_url,other | — |
| [TDepictionTemplate](deep/TDepictionTemplate.md) | 20 | 2 | data,docs,archive,code,external_url,other | — |
| [TDeploiementGamePhaseDescriptor](deep/TDeploiementGamePhaseDescriptor.md) | 15 | 2 | data,docs,archive,code,external_url | — |
| [TDeploiementZoneManagerDescriptor](deep/TDeploiementZoneManagerDescriptor.md) | 22 | 3 | data,docs,archive,code,external_url | — |
| [TDynamicCampaignEventDescriptor](deep/TDynamicCampaignEventDescriptor.md) | 19 | 2 | data,docs,archive,code,external_url | — |
| [TDynamicPathDrawerDescriptor](deep/TDynamicPathDrawerDescriptor.md) | 19 | 0 | data,docs,archive,code | no_external_url |
| [TEnumAlertMessageType](deep/TEnumAlertMessageType.md) | 18 | 0 | data,docs,archive,code,other | no_external_url |
| [TEnumResourceList](deep/TEnumResourceList.md) | 20 | 1 | data,docs,archive,code,external_url,other | — |
| [TEnumUnitTypeForPool](deep/TEnumUnitTypeForPool.md) | 12 | 0 | data,docs,archive,code | no_external_url |
| [TEugBBoolean](deep/TEugBBoolean.md) | 12 | 3 | data,docs,archive,code,external_url,other | — |
| [TEugBDicoPBaseClass](deep/TEugBDicoPBaseClass.md) | 14 | 0 | data,docs,archive,code | no_external_url |
| [TEugBFloat](deep/TEugBFloat.md) | 10 | 2 | data,docs,archive,code,external_url | — |
| [TEugBInteger](deep/TEugBInteger.md) | 17 | 2 | data,docs,archive,code,external_url | — |
| [TEugBListPBaseClass](deep/TEugBListPBaseClass.md) | 15 | 0 | data,docs,archive,code | no_external_url |
| [TEugBWideString](deep/TEugBWideString.md) | 13 | 0 | data,docs,archive,code,other | no_external_url |
| [TEvaluationMenaceConstantesDescriptor](deep/TEvaluationMenaceConstantesDescriptor.md) | 20 | 0 | data,docs,archive,code | no_external_url |
| [TFeedbackLabelDescriptor](deep/TFeedbackLabelDescriptor.md) | 11 | 0 | data,docs,archive,code | no_external_url |
| [TFeedbackTextManager](deep/TFeedbackTextManager.md) | 19 | 0 | data,docs,archive,code | no_external_url |
| [TFireModuleDescriptor](deep/TFireModuleDescriptor.md) | 22 | 2 | data,docs,archive,code,external_url | — |
| [TFiringHappening](deep/TFiringHappening.md) | 20 | 0 | data,docs,archive,code,other | no_external_url |
| [TFlagsModuleDescriptor](deep/TFlagsModuleDescriptor.md) | 18 | 2 | data,docs,archive,code,external_url | — |
| [TFlareModuleDescriptor_MW](deep/TFlareModuleDescriptor_MW.md) | 23 | 4 | data,docs,archive,code,external_url | — |
| [TFloatArmeArmureContainer](deep/TFloatArmeArmureContainer.md) | 20 | 3 | data,docs,archive,code,external_url,other | — |
| [TFormationConstantes](deep/TFormationConstantes.md) | 17 | 1 | data,docs,archive,code,external_url,other | — |
| [TFuelModuleDescriptor](deep/TFuelModuleDescriptor.md) | 16 | 12 | data,docs,archive,code,external_url | — |
| [TFunctionCall](deep/TFunctionCall.md) | 18 | 3 | data,docs,archive,code,external_url | — |
| [TFunctionDeclaration](deep/TFunctionDeclaration.md) | 18 | 0 | data,docs,archive,code,other | no_external_url |
| [TFxHandler](deep/TFxHandler.md) | 12 | 0 | data,docs,archive,code | no_external_url |
| [TGFxInstanceDirectRenderHandler](deep/TGFxInstanceDirectRenderHandler.md) | 17 | 0 | data,docs,archive,code,other | no_external_url |
| [TGamePhaseManagerDescriptor](deep/TGamePhaseManagerDescriptor.md) | 18 | 2 | data,docs,archive,code,external_url | — |
| [TGameplayArmeArmureContainer](deep/TGameplayArmeArmureContainer.md) | 28 | 4 | data,docs,archive,code,external_url,other | — |
| [TGameplayTerrain](deep/TGameplayTerrain.md) | 26 | 5 | data,docs,archive,code,external_url,other | — |
| [TGdcFastAccessKey](deep/TGdcFastAccessKey.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TGetFromContext_Bool](deep/TGetFromContext_Bool.md) | 28 | 0 | data,docs,archive,code | no_external_url |
| [TGetFromContext_Float](deep/TGetFromContext_Float.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TGetFromContext_I32](deep/TGetFromContext_I32.md) | 21 | 0 | data,docs,archive,code,other | no_external_url |
| [TGetFromContext_String](deep/TGetFromContext_String.md) | 22 | 0 | data,docs,archive,code,other | no_external_url |
| [TGetFromContext_U32](deep/TGetFromContext_U32.md) | 21 | 0 | data,docs,archive,code | no_external_url |
| [TGfxBuilder](deep/TGfxBuilder.md) | 18 | 0 | data,docs,archive,code | no_external_url |
| [TGfxDescriptor](deep/TGfxDescriptor.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TGfxDescriptorAnimation](deep/TGfxDescriptorAnimation.md) | 19 | 0 | data,docs,archive,code | no_external_url |
| [TGfxDescriptorCameraFollower](deep/TGfxDescriptorCameraFollower.md) | 19 | 1 | data,docs,archive,code,external_url | — |
| [TGfxDescriptorChassis](deep/TGfxDescriptorChassis.md) | 24 | 0 | data,docs,archive,code | no_external_url |
| [TGfxDescriptorChassis_Operator](deep/TGfxDescriptorChassis_Operator.md) | 21 | 0 | data,docs,archive,code | no_external_url |
| [TGfxDescriptorDebugLabel](deep/TGfxDescriptorDebugLabel.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TGfxDescriptorInfoPanelEtiquette3D](deep/TGfxDescriptorInfoPanelEtiquette3D.md) | 18 | 0 | data,docs,archive,code | no_external_url |
| [TGfxDescriptorModifyLevelBuild](deep/TGfxDescriptorModifyLevelBuild.md) | 22 | 1 | data,docs,archive,code,external_url | — |
| [TGfxDescriptorPath](deep/TGfxDescriptorPath.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TGfxDescriptorPathZonePortee](deep/TGfxDescriptorPathZonePortee.md) | 17 | 1 | data,docs,archive,code,external_url,other | — |
| [TGfxDescriptorPorteur](deep/TGfxDescriptorPorteur.md) | 24 | 1 | data,docs,archive,code,external_url | — |
| [TGfxDescriptorPorteurGroupHelper](deep/TGfxDescriptorPorteurGroupHelper.md) | 22 | 0 | data,docs,archive,code | no_external_url |
| [TGfxDescriptorRotor](deep/TGfxDescriptorRotor.md) | 21 | 0 | data,docs,archive,code,other | no_external_url |
| [TGfxDescriptorRotorPack](deep/TGfxDescriptorRotorPack.md) | 23 | 0 | data,docs,archive,code,other | no_external_url |
| [TGfxDescriptorRuseChrono](deep/TGfxDescriptorRuseChrono.md) | 20 | 3 | data,docs,archive,code,external_url | — |
| [TGfxDescriptorTexte](deep/TGfxDescriptorTexte.md) | 21 | 1 | data,docs,archive,code,external_url | — |
| [TGfxDescriptorUnderCursor](deep/TGfxDescriptorUnderCursor.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TGfxLevelBuildGeoDatabaseModification](deep/TGfxLevelBuildGeoDatabaseModification.md) | 16 | 1 | data,docs,archive,code,external_url | — |
| [TGfxLevelBuildStateGeoDatabaseModification](deep/TGfxLevelBuildStateGeoDatabaseModification.md) | 22 | 0 | data,docs,archive,code,other | no_external_url |
| [TGfxProperties](deep/TGfxProperties.md) | 21 | 0 | data,docs,archive,code,other | no_external_url |
| [TGhostManagerDescriptor](deep/TGhostManagerDescriptor.md) | 26 | 5 | data,docs,archive,code,external_url | — |
| [TGracePeriodStepForDeploiementTimer](deep/TGracePeriodStepForDeploiementTimer.md) | 12 | 2 | data,docs,archive,code,external_url | — |
| [TGroupModuleDescriptor](deep/TGroupModuleDescriptor.md) | 22 | 1 | data,docs,archive,code,external_url | — |
| [TGroupableUnitModuleDescriptor](deep/TGroupableUnitModuleDescriptor.md) | 25 | 3 | data,docs,archive,code,external_url | — |
| [TGroupeCombatModuleDescriptor](deep/TGroupeCombatModuleDescriptor.md) | 25 | 4 | data,docs,archive,code,external_url | — |
| [THaloModuleDescriptor](deep/THaloModuleDescriptor.md) | 29 | 2 | data,docs,archive,code,external_url | — |
| [THeliApparenceModuleDescriptor](deep/THeliApparenceModuleDescriptor.md) | 18 | 1 | data,docs,archive,code,external_url,other | — |
| [THelperVisibility](deep/THelperVisibility.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [THierarchicalASEModelSkeletonMask](deep/THierarchicalASEModelSkeletonMask.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [THudSoundDescriptor](deep/THudSoundDescriptor.md) | 15 | 0 | data,docs,archive,code | no_external_url |
| [TIAGeneralStrategy](deep/TIAGeneralStrategy.md) | 19 | 1 | data,docs,archive,code,external_url | — |
| [TIAGeneralStrategyTransition](deep/TIAGeneralStrategyTransition.md) | 18 | 2 | data,docs,archive,code,external_url | — |
| [TIASkirmishDescriptor](deep/TIASkirmishDescriptor.md) | 13 | 0 | data,docs,archive,code | no_external_url |
| [TIASkirmishList](deep/TIASkirmishList.md) | 18 | 0 | data,docs,archive,code | no_external_url |
| [TIAStratModuleDescriptor](deep/TIAStratModuleDescriptor.md) | 23 | 4 | data,docs,archive,code,external_url,other | — |
| [TImpactHappening](deep/TImpactHappening.md) | 18 | 0 | data,docs,archive,code,other | no_external_url |
| [TInflammableModuleDescriptor](deep/TInflammableModuleDescriptor.md) | 23 | 6 | data,docs,archive,code,external_url,other | — |
| [TInfoAxeRotation](deep/TInfoAxeRotation.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TInterfaceInGameResources](deep/TInterfaceInGameResources.md) | 15 | 0 | data,docs,archive,code,other | no_external_url |
| [TIntrinsicCall_1Param](deep/TIntrinsicCall_1Param.md) | 13 | 1 | data,docs,archive,code,external_url | — |
| [TIntrinsicCall_2Param](deep/TIntrinsicCall_2Param.md) | 13 | 0 | data,docs,archive,code | no_external_url |
| [TIntrinsicCall_3Param](deep/TIntrinsicCall_3Param.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TIntrinsicCall_NParam](deep/TIntrinsicCall_NParam.md) | 20 | 0 | data,docs,archive,code,other | no_external_url |
| [TLabelDrawer](deep/TLabelDrawer.md) | 19 | 0 | data,docs,archive,code | no_external_url |
| [TLabelManager](deep/TLabelManager.md) | 16 | 0 | data,docs,archive,code,other | no_external_url |
| [TLabelRenderLayersManager](deep/TLabelRenderLayersManager.md) | 16 | 0 | data,docs,archive,code,other | no_external_url |
| [TLabelTransformFaceCam](deep/TLabelTransformFaceCam.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TLabelTransformFakePerspective](deep/TLabelTransformFakePerspective.md) | 18 | 0 | data,docs,archive,code,other | no_external_url |
| [TLabelTransformPixelConstant](deep/TLabelTransformPixelConstant.md) | 18 | 0 | data,docs,archive,code | no_external_url |
| [TLabelTransformPostTranslate](deep/TLabelTransformPostTranslate.md) | 12 | 0 | data,docs,archive,code | no_external_url |
| [TLabelTransformPostTranslateForArea](deep/TLabelTransformPostTranslateForArea.md) | 16 | 1 | data,docs,archive,code,external_url | — |
| [TLabelTransformPreTranslate](deep/TLabelTransformPreTranslate.md) | 17 | 0 | data,docs,archive,code,other | no_external_url |
| [TLabelTransformScaleAsInterface](deep/TLabelTransformScaleAsInterface.md) | 25 | 0 | data,docs,archive,code,other | no_external_url |
| [TLabelTransformVerticalFollowView](deep/TLabelTransformVerticalFollowView.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TLabelTransformVerticalQuantizedOrientation](deep/TLabelTransformVerticalQuantizedOrientation.md) | 22 | 0 | data,docs,archive,code,other | no_external_url |
| [TLabelTransformationComposition](deep/TLabelTransformationComposition.md) | 14 | 0 | data,docs,archive,code | no_external_url |
| [TLevelBuildFXEntryRemapper](deep/TLevelBuildFXEntryRemapper.md) | 19 | 0 | data,docs,archive,code | no_external_url |
| [TLimitationPerUnit](deep/TLimitationPerUnit.md) | 24 | 1 | data,docs,archive,code,external_url,other | — |
| [TLinkAllianceModuleDescriptor](deep/TLinkAllianceModuleDescriptor.md) | 17 | 1 | data,docs,archive,code,external_url | — |
| [TLinkTeamModuleDescriptor](deep/TLinkTeamModuleDescriptor.md) | 24 | 3 | data,docs,archive,code,external_url | — |
| [TLinkToDistrictModuleDescriptor](deep/TLinkToDistrictModuleDescriptor.md) | 23 | 5 | data,docs,archive,code,external_url | — |
| [TLocalisationDicoResource](deep/TLocalisationDicoResource.md) | 24 | 2 | data,docs,archive,code,external_url,other | — |
| [TLodSelector](deep/TLodSelector.md) | 26 | 0 | data,docs,archive,code,other | no_external_url |
| [TMacroActionDescriptor_AirStrike](deep/TMacroActionDescriptor_AirStrike.md) | 21 | 3 | data,docs,archive,code,external_url | — |
| [TMacroActionDescriptor_Attack](deep/TMacroActionDescriptor_Attack.md) | 19 | 3 | data,docs,archive,code,external_url | — |
| [TMacroActionDescriptor_Capture](deep/TMacroActionDescriptor_Capture.md) | 18 | 2 | data,docs,archive,code,external_url | — |
| [TMacroActionDescriptor_Defense](deep/TMacroActionDescriptor_Defense.md) | 18 | 2 | data,docs,archive,code,external_url,other | — |
| [TMacroActionDescriptor_Deploy](deep/TMacroActionDescriptor_Deploy.md) | 24 | 0 | data,docs,archive,code,other | no_external_url |
| [TMacroActionDescriptor_Harass](deep/TMacroActionDescriptor_Harass.md) | 19 | 3 | data,docs,archive,code,external_url | — |
| [TMacroActionDescriptor_Reco](deep/TMacroActionDescriptor_Reco.md) | 19 | 2 | data,docs,archive,code,external_url | — |
| [TMacroActionDescriptor_Supply](deep/TMacroActionDescriptor_Supply.md) | 25 | 1 | data,docs,archive,code,external_url,other | — |
| [TMacroActionDescriptor_Test](deep/TMacroActionDescriptor_Test.md) | 20 | 1 | data,docs,archive,code,external_url | — |
| [TMacroActionDescriptor_Wait](deep/TMacroActionDescriptor_Wait.md) | 19 | 2 | data,docs,archive,code,external_url | — |
| [TMetaCircleDrawer](deep/TMetaCircleDrawer.md) | 17 | 1 | data,docs,archive,code,external_url,other | — |
| [TMimeticWorldDescriptor](deep/TMimeticWorldDescriptor.md) | 21 | 0 | data,docs,archive,code | no_external_url |
| [TMissileCarriageConnoisseur](deep/TMissileCarriageConnoisseur.md) | 21 | 2 | data,docs,archive,code,external_url | — |
| [TMissileCarriageConnoisseurHandler](deep/TMissileCarriageConnoisseurHandler.md) | 22 | 2 | data,docs,archive,code,external_url,other | — |
| [TMissileCarriageModuleDescriptor](deep/TMissileCarriageModuleDescriptor.md) | 20 | 2 | data,docs,archive,code,external_url | — |
| [TMissileCarriageSubDepictionGenerator](deep/TMissileCarriageSubDepictionGenerator.md) | 22 | 1 | data,docs,archive,code,external_url,other | — |
| [TMissileCarriageSubDepictionMissileInfo](deep/TMissileCarriageSubDepictionMissileInfo.md) | 21 | 1 | data,docs,archive,code,external_url,other | — |
| [TMissileCarriageWeaponInfo](deep/TMissileCarriageWeaponInfo.md) | 18 | 2 | data,docs,archive,code,external_url | — |
| [TModernWarfareArrivalFormationConstantes](deep/TModernWarfareArrivalFormationConstantes.md) | 20 | 3 | data,docs,archive,code,external_url,other | — |
| [TModernWarfareCadavreModuleDescriptor](deep/TModernWarfareCadavreModuleDescriptor.md) | 26 | 2 | data,docs,archive,code,external_url | — |
| [TModernWarfareCommonDamageDescriptor](deep/TModernWarfareCommonDamageDescriptor.md) | 21 | 6 | data,docs,archive,code,external_url | — |
| [TModernWarfareDamageModuleDescriptor](deep/TModernWarfareDamageModuleDescriptor.md) | 19 | 6 | data,docs,archive,code,external_url | — |
| [TModernWarfareDistanceMultiplierRollRuleDescriptor](deep/TModernWarfareDistanceMultiplierRollRuleDescriptor.md) | 18 | 3 | data,docs,archive,code,external_url | — |
| [TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor](deep/TModernWarfareDynamicCampaignTeamDescriptionModuleDescriptor.md) | 14 | 0 | data,docs,archive,code | no_external_url |
| [TModernWarfareExperienceLevelDescriptor](deep/TModernWarfareExperienceLevelDescriptor.md) | 20 | 3 | data,docs,archive,code,external_url | — |
| [TModernWarfareExperienceModuleDescriptor](deep/TModernWarfareExperienceModuleDescriptor.md) | 16 | 2 | data,docs,archive,code,external_url | — |
| [TModernWarfareHitRollRule](deep/TModernWarfareHitRollRule.md) | 22 | 10 | data,docs,archive,code,external_url | — |
| [TModernWarfareLabelTransformation](deep/TModernWarfareLabelTransformation.md) | 14 | 0 | data,docs,archive,code,other | no_external_url |
| [TModernWarfareOrderableModuleDescriptor](deep/TModernWarfareOrderableModuleDescriptor.md) | 31 | 1 | data,docs,archive,code,external_url,other | — |
| [TModernWarfarePlayerXPCalculatorDescriptor](deep/TModernWarfarePlayerXPCalculatorDescriptor.md) | 17 | 2 | data,docs,archive,code,external_url | — |
| [TModernWarfareResourcesAccesser](deep/TModernWarfareResourcesAccesser.md) | 14 | 2 | data,docs,archive,code,external_url | — |
| [TModernWarfareScannerModuleDescriptor](deep/TModernWarfareScannerModuleDescriptor.md) | 20 | 4 | data,docs,archive,code,external_url | — |
| [TModernWarfareStrategicTeamInviteModeModuleDescriptor](deep/TModernWarfareStrategicTeamInviteModeModuleDescriptor.md) | 21 | 0 | data,docs,archive,code | no_external_url |
| [TModernWarfareSupplyDescriptor](deep/TModernWarfareSupplyDescriptor.md) | 21 | 4 | data,docs,archive,code,external_url | — |
| [TModernWarfareTacticalGameRulesHelper](deep/TModernWarfareTacticalGameRulesHelper.md) | 21 | 4 | data,docs,archive,code,external_url,other | — |
| [TModernWarfareTeamAirportModuleDescriptor](deep/TModernWarfareTeamAirportModuleDescriptor.md) | 25 | 5 | data,docs,archive,code,external_url | — |
| [TModernWarfareTechnologieManagerDescriptor](deep/TModernWarfareTechnologieManagerDescriptor.md) | 18 | 4 | data,docs,archive,code,external_url | — |
| [TModernWarfareTestMoralRollRule](deep/TModernWarfareTestMoralRollRule.md) | 23 | 4 | data,docs,archive,code,external_url,other | — |
| [TModernWarfareUnitDescriptorResource](deep/TModernWarfareUnitDescriptorResource.md) | 26 | 0 | data,docs,archive,code,other | no_external_url |
| [TModernWarfareUnitRatioDescriptor](deep/TModernWarfareUnitRatioDescriptor.md) | 14 | 0 | data,docs,archive,code | no_external_url |
| [TModernWarfareUniteDescriptorConstantes](deep/TModernWarfareUniteDescriptorConstantes.md) | 25 | 2 | data,docs,archive,code,external_url | — |
| [TModernWarfareVisibilityRollRule](deep/TModernWarfareVisibilityRollRule.md) | 15 | 3 | data,docs,archive,code,external_url | — |
| [TModernWarfareVisibilityRollRuleDescriptor](deep/TModernWarfareVisibilityRollRuleDescriptor.md) | 17 | 0 | data,docs,archive,code,other | no_external_url |
| [TModularUnitDescriptor](deep/TModularUnitDescriptor.md) | 22 | 1 | data,docs,archive,code,external_url | — |
| [TModuleFxLauncherDescriptor](deep/TModuleFxLauncherDescriptor.md) | 14 | 3 | data,docs,archive,code,external_url | — |
| [TModuleGuidedMissileDescriptor](deep/TModuleGuidedMissileDescriptor.md) | 25 | 1 | data,docs,archive,code,external_url,other | — |
| [TModuleModernWarfareSupplyDescriptor](deep/TModuleModernWarfareSupplyDescriptor.md) | 22 | 4 | data,docs,archive,code,external_url | — |
| [TModuleSelector](deep/TModuleSelector.md) | 18 | 3 | data,docs,archive,code,external_url | — |
| [TModuleSelectorCondition_AND](deep/TModuleSelectorCondition_AND.md) | 24 | 1 | data,docs,archive,code,external_url | — |
| [TModuleSelectorCondition_OR](deep/TModuleSelectorCondition_OR.md) | 21 | 0 | data,docs,archive,code,other | no_external_url |
| [TModuleSelectorCondition_ParamEquals_Boolean](deep/TModuleSelectorCondition_ParamEquals_Boolean.md) | 27 | 1 | data,docs,archive,code,external_url,other | — |
| [TModuleSelectorCondition_ParamEquals_Integer](deep/TModuleSelectorCondition_ParamEquals_Integer.md) | 25 | 1 | data,docs,archive,code,external_url,other | — |
| [TModuleSelectorFilter](deep/TModuleSelectorFilter.md) | 24 | 3 | data,docs,archive,code,external_url,other | — |
| [TMountainLabelDescriptor](deep/TMountainLabelDescriptor.md) | 25 | 0 | data,docs,archive,code | no_external_url |
| [TMountedWeaponDescriptor](deep/TMountedWeaponDescriptor.md) | 13 | 5 | data,docs,archive,code,external_url | — |
| [TMouseCursorAnimation](deep/TMouseCursorAnimation.md) | 14 | 3 | data,docs,archive,code,external_url,other | — |
| [TMouseCursorAnimationSoftware](deep/TMouseCursorAnimationSoftware.md) | 18 | 0 | data,docs,archive,code,other | no_external_url |
| [TMouvementHandlerAirplaneDescriptor](deep/TMouvementHandlerAirplaneDescriptor.md) | 22 | 3 | data,docs,archive,code,external_url,other | — |
| [TMouvementHandlerHelicopterDescriptor](deep/TMouvementHandlerHelicopterDescriptor.md) | 26 | 8 | data,docs,archive,code,external_url,other | — |
| [TMouvementHandlerLandVehicleDescriptor](deep/TMouvementHandlerLandVehicleDescriptor.md) | 14 | 2 | data,docs,archive,code,external_url | — |
| [TMouvementHandler_BarycentreModuleDescriptor](deep/TMouvementHandler_BarycentreModuleDescriptor.md) | 23 | 0 | data,docs,archive,code,other | no_external_url |
| [TMouvementHandler_GuidedMissileDescriptor](deep/TMouvementHandler_GuidedMissileDescriptor.md) | 24 | 4 | data,docs,archive,code,external_url,other | — |
| [TMultiPylonSet](deep/TMultiPylonSet.md) | 24 | 2 | data,docs,archive,code,external_url,other | — |
| [TMultipleResourceAnimationMapHolder](deep/TMultipleResourceAnimationMapHolder.md) | 19 | 1 | data,docs,archive,code,external_url | — |
| [TNdfVectorList](deep/TNdfVectorList.md) | 13 | 0 | data,docs,archive,code | no_external_url |
| [TNewObjectiveManager](deep/TNewObjectiveManager.md) | 16 | 0 | data,docs,archive,code | no_external_url |
| [TOrderDescriptorManager](deep/TOrderDescriptorManager.md) | 18 | 1 | data,docs,archive,code,external_url | — |
| [TParagraphStyle](deep/TParagraphStyle.md) | 17 | 0 | data,docs,archive,code,other | no_external_url |
| [TParamShaderModifierAnimatedDescriptor](deep/TParamShaderModifierAnimatedDescriptor.md) | 20 | 2 | data,docs,archive,code,external_url | — |
| [TParamShaderModifier_Constante](deep/TParamShaderModifier_Constante.md) | 18 | 0 | data,docs,archive,code,other | no_external_url |
| [TPathAndArrowSizeMultiplierHelper](deep/TPathAndArrowSizeMultiplierHelper.md) | 22 | 0 | data,docs,archive,code | no_external_url |
| [TPathDrawingManager](deep/TPathDrawingManager.md) | 21 | 0 | data,docs,archive,code,other | no_external_url |
| [TPathGroupManager](deep/TPathGroupManager.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TPathStateDescriptorStraight](deep/TPathStateDescriptorStraight.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TPhysicalDamagesEffects](deep/TPhysicalDamagesEffects.md) | 19 | 3 | data,docs,archive,code,external_url,other | — |
| [TPiggyBankDescriptor](deep/TPiggyBankDescriptor.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TPinnableValue](deep/TPinnableValue.md) | 15 | 1 | data,docs,archive,code,external_url,other | — |
| [TPointCloudProviderOperatorDesc](deep/TPointCloudProviderOperatorDesc.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TPoolElement](deep/TPoolElement.md) | 15 | 3 | data,docs,archive,code,external_url,other | — |
| [TPoolModel](deep/TPoolModel.md) | 15 | 0 | data,docs,archive,code,other | no_external_url |
| [TPositionModuleDescriptor](deep/TPositionModuleDescriptor.md) | 26 | 2 | data,docs,archive,code,external_url | — |
| [TResourceAnimationMapHolder](deep/TResourceAnimationMapHolder.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TResourceDescriptorTextureAnimation](deep/TResourceDescriptorTextureAnimation.md) | 21 | 0 | data,docs,archive,code | no_external_url |
| [TResourceMultiMaterialMesh](deep/TResourceMultiMaterialMesh.md) | 15 | 0 | data,docs,archive,code | no_external_url |
| [TResourceTexture](deep/TResourceTexture.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TRuseChronoLabelDescriptor](deep/TRuseChronoLabelDescriptor.md) | 18 | 1 | data,docs,archive,code,external_url | — |
| [TScannerConfigurationDescriptor](deep/TScannerConfigurationDescriptor.md) | 26 | 11 | data,docs,archive,code,external_url | — |
| [TScriptZoneManagerDescriptor](deep/TScriptZoneManagerDescriptor.md) | 11 | 3 | data,docs,archive,code,external_url | — |
| [TSelectHappening](deep/TSelectHappening.md) | 15 | 0 | data,docs,archive,code | no_external_url |
| [TSelectionDisplayOrderWargame](deep/TSelectionDisplayOrderWargame.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TSelectionModuleDescriptor](deep/TSelectionModuleDescriptor.md) | 20 | 1 | data,docs,archive,code,external_url | — |
| [TSequenceCondition_And](deep/TSequenceCondition_And.md) | 16 | 2 | data,docs,archive,code,external_url | — |
| [TSequenceCondition_CmdInDeck](deep/TSequenceCondition_CmdInDeck.md) | 15 | 3 | data,docs,archive,code,external_url,other | — |
| [TSequenceCondition_Compare](deep/TSequenceCondition_Compare.md) | 14 | 1 | data,docs,archive,code,external_url,other | — |
| [TSequenceCondition_Not](deep/TSequenceCondition_Not.md) | 21 | 4 | data,docs,archive,code,external_url | — |
| [TSequenceCondition_Or](deep/TSequenceCondition_Or.md) | 24 | 4 | data,docs,archive,code,external_url,other | — |
| [TSequenceCondition_Phase](deep/TSequenceCondition_Phase.md) | 16 | 2 | data,docs,archive,code,external_url,other | — |
| [TSequenceCondition_Wait](deep/TSequenceCondition_Wait.md) | 19 | 4 | data,docs,archive,code,external_url | — |
| [TSequenceGeneratorDescriptor_Wargame](deep/TSequenceGeneratorDescriptor_Wargame.md) | 20 | 3 | data,docs,archive,code,external_url | — |
| [TSequencingActionHappening](deep/TSequencingActionHappening.md) | 14 | 1 | data,docs,archive,code,external_url | — |
| [TShowRoomDeckRuleManager](deep/TShowRoomDeckRuleManager.md) | 11 | 0 | data,docs,archive,code | no_external_url |
| [TShowRoomDeckSerializer](deep/TShowRoomDeckSerializer.md) | 11 | 5 | data,docs,archive,code,external_url | — |
| [TShowRoomNdfDeck](deep/TShowRoomNdfDeck.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TShowRoomNdfDeckManager](deep/TShowRoomNdfDeckManager.md) | 21 | 3 | data,docs,archive,code,external_url,other | — |
| [TShowRoomNdfDeckPack](deep/TShowRoomNdfDeckPack.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TSimultaneousAction](deep/TSimultaneousAction.md) | 17 | 0 | data,docs,archive,code,other | no_external_url |
| [TSmokeModuleDescriptor](deep/TSmokeModuleDescriptor.md) | 16 | 0 | data,docs,archive,code | no_external_url |
| [TSoundAndMusicSwitchDescriptor](deep/TSoundAndMusicSwitchDescriptor.md) | 22 | 3 | data,docs,archive,code,external_url,other | — |
| [TSoundDescriptor](deep/TSoundDescriptor.md) | 17 | 2 | data,docs,archive,code,external_url | — |
| [TSoundDescriptorList](deep/TSoundDescriptorList.md) | 15 | 0 | data,docs,archive,code | no_external_url |
| [TSoundHappening](deep/TSoundHappening.md) | 16 | 0 | data,docs,archive,code,other | no_external_url |
| [TSoundManager](deep/TSoundManager.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TSoundSettings](deep/TSoundSettings.md) | 16 | 0 | data,docs,archive,code,other | no_external_url |
| [TSoundStream](deep/TSoundStream.md) | 22 | 3 | data,docs,archive,code,external_url | — |
| [TStateEngineModuleDescriptor](deep/TStateEngineModuleDescriptor.md) | 17 | 0 | data,docs,archive,code,other | no_external_url |
| [TStrategicActionConstantsDescriptor](deep/TStrategicActionConstantsDescriptor.md) | 11 | 2 | data,docs,archive,code,external_url,other | — |
| [TStrategicAllianceDescriptionModuleDescriptor](deep/TStrategicAllianceDescriptionModuleDescriptor.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TStrategicMapAutoResolveCalculatorDescriptor](deep/TStrategicMapAutoResolveCalculatorDescriptor.md) | 21 | 0 | data,docs,archive,code | no_external_url |
| [TStrategicMapEventPopupDescriptor](deep/TStrategicMapEventPopupDescriptor.md) | 21 | 1 | data,docs,archive,code,external_url | — |
| [TStrategicMapZoneManagerDescriptor_MW](deep/TStrategicMapZoneManagerDescriptor_MW.md) | 11 | 1 | data,docs,archive,code,external_url | — |
| [TSubDepiction](deep/TSubDepiction.md) | 28 | 1 | data,docs,archive,code,external_url,other | — |
| [TSuppressDamagesEffects](deep/TSuppressDamagesEffects.md) | 21 | 6 | data,docs,archive,code,external_url,other | — |
| [TTFSCommand_StyleChange](deep/TTFSCommand_StyleChange.md) | 20 | 2 | data,docs,archive,code,external_url | — |
| [TTFSCommand_UISymbol](deep/TTFSCommand_UISymbol.md) | 13 | 3 | data,docs,archive,code,external_url | — |
| [TTacticalMapScreenShotGenerationHelper](deep/TTacticalMapScreenShotGenerationHelper.md) | 22 | 2 | data,docs,archive,code,external_url,other | — |
| [TTargetCoordinatorModuleDescriptor](deep/TTargetCoordinatorModuleDescriptor.md) | 18 | 1 | data,docs,archive,code,external_url,other | — |
| [TTargetManagerModuleDescriptor](deep/TTargetManagerModuleDescriptor.md) | 23 | 2 | data,docs,archive,code,external_url,other | — |
| [TTeamCurrencyManagerModuleDescriptor](deep/TTeamCurrencyManagerModuleDescriptor.md) | 19 | 0 | data,docs,archive,code | no_external_url |
| [TTeamDeckModuleDescriptor](deep/TTeamDeckModuleDescriptor.md) | 18 | 1 | data,docs,archive,code,external_url | — |
| [TTeamStrategicActionModuleDescriptor](deep/TTeamStrategicActionModuleDescriptor.md) | 19 | 0 | data,docs,archive,code,other | no_external_url |
| [TTextFormatScript](deep/TTextFormatScript.md) | 14 | 2 | data,docs,archive,code,external_url | — |
| [TTextStyle](deep/TTextStyle.md) | 19 | 2 | data,docs,archive,code,external_url | — |
| [TTimelyReceiverFactoryCarrier](deep/TTimelyReceiverFactoryCarrier.md) | 23 | 3 | data,docs,archive,code,external_url,other | — |
| [TTransportableModuleDescriptor](deep/TTransportableModuleDescriptor.md) | 22 | 3 | data,docs,archive,code,external_url | — |
| [TTransporterCompanyModuleDescriptor](deep/TTransporterCompanyModuleDescriptor.md) | 27 | 1 | data,docs,archive,code,external_url | — |
| [TTransporterModuleDescriptor](deep/TTransporterModuleDescriptor.md) | 21 | 3 | data,docs,archive,code,external_url,other | — |
| [TTurretBombardierDescriptor](deep/TTurretBombardierDescriptor.md) | 34 | 4 | data,docs,archive,code,external_url | — |
| [TTurretInfanterieDescriptor](deep/TTurretInfanterieDescriptor.md) | 21 | 4 | data,docs,archive,code,external_url | — |
| [TTurretSkeletonModuleDescriptor](deep/TTurretSkeletonModuleDescriptor.md) | 17 | 1 | data,docs,archive,code,external_url | — |
| [TTurretTwoAxisDescriptor](deep/TTurretTwoAxisDescriptor.md) | 18 | 3 | data,docs,archive,code,external_url | — |
| [TTurretUnitDescriptor](deep/TTurretUnitDescriptor.md) | 27 | 3 | data,docs,archive,code,external_url | — |
| [TTypeListForPlane](deep/TTypeListForPlane.md) | 20 | 0 | data,docs,archive,code | no_external_url |
| [TTypeUnitModuleDescriptor](deep/TTypeUnitModuleDescriptor.md) | 20 | 3 | data,docs,archive,code,external_url | — |
| [TTypeUnitTag](deep/TTypeUnitTag.md) | 15 | 1 | data,docs,archive,code,external_url,other | — |
| [TUICadreDrawer](deep/TUICadreDrawer.md) | 20 | 0 | data,docs,archive,code,other | no_external_url |
| [TUICursorDefinition](deep/TUICursorDefinition.md) | 22 | 2 | data,docs,archive,code,external_url | — |
| [TUIResourceTexture](deep/TUIResourceTexture.md) | 26 | 5 | data,docs,archive,external_url,other | — |
| [TUITacticalShootingCursorResource](deep/TUITacticalShootingCursorResource.md) | 16 | 1 | data,docs,archive,code,external_url | — |
| [TUITacticalShootingLoSResource](deep/TUITacticalShootingLoSResource.md) | 16 | 4 | data,docs,archive,code,external_url,other | — |
| [TUIWargame2TacticalShootingFeedbacksResource](deep/TUIWargame2TacticalShootingFeedbacksResource.md) | 14 | 0 | data,docs,archive,code,other | no_external_url |
| [TUIWargameDeckConstraintManager](deep/TUIWargameDeckConstraintManager.md) | 9 | 2 | data,docs,archive,code,external_url,other | — |
| [TUIWeaponCursorDefinition](deep/TUIWeaponCursorDefinition.md) | 10 | 4 | data,docs,archive,code,external_url | — |
| [TUnitIdleManagerArtillerieAutoMoteurDescriptor](deep/TUnitIdleManagerArtillerieAutoMoteurDescriptor.md) | 14 | 1 | data,docs,archive,code,external_url | — |
| [TUnitIdleManagerDCADescriptor](deep/TUnitIdleManagerDCADescriptor.md) | 14 | 1 | data,docs,archive,code,external_url | — |
| [TUnitIdleManagerWatchForwardDescriptor](deep/TUnitIdleManagerWatchForwardDescriptor.md) | 13 | 1 | data,docs,archive,code,external_url | — |
| [TUnitLevelBuildViewDescriptor](deep/TUnitLevelBuildViewDescriptor.md) | 29 | 0 | data,docs,archive,code | no_external_url |
| [TUnitListCompanyModuleDescriptor](deep/TUnitListCompanyModuleDescriptor.md) | 25 | 0 | data,docs,archive,code | no_external_url |
| [TUnitSpawnInfos](deep/TUnitSpawnInfos.md) | 19 | 1 | data,docs,archive,code,external_url | — |
| [TUniteAuSolDescriptor](deep/TUniteAuSolDescriptor.md) | 34 | 4 | data,docs,archive,code,external_url | — |
| [TUniteBehaviourDescriptor](deep/TUniteBehaviourDescriptor.md) | 21 | 4 | data,docs,archive,code,external_url | — |
| [TUniteDescriptor](deep/TUniteDescriptor.md) | 38 | 5 | data,docs,archive,code,external_url | — |
| [TUniteDescriptorBarycentre](deep/TUniteDescriptorBarycentre.md) | 24 | 0 | data,docs,archive,code,other | no_external_url |
| [TUniteDescriptorConstantes](deep/TUniteDescriptorConstantes.md) | 29 | 4 | data,docs,archive,code,external_url | — |
| [TUnite_Gdc_AnimationFastAccessor](deep/TUnite_Gdc_AnimationFastAccessor.md) | 10 | 0 | data,docs,archive,code,other | no_external_url |
| [TViewVariantDescriptor](deep/TViewVariantDescriptor.md) | 18 | 2 | data,docs,archive,code,external_url,other | — |
| [TVisibilityModuleDescriptor](deep/TVisibilityModuleDescriptor.md) | 17 | 6 | data,docs,archive,code,external_url | — |
| [TVisibilityRangeContainer](deep/TVisibilityRangeContainer.md) | 16 | 0 | data,docs,archive,code,other | no_external_url |
| [TVisionCircle3Renderer](deep/TVisionCircle3Renderer.md) | 23 | 0 | data,docs,archive,code,other | no_external_url |
| [TWargameDeckEndOfMissionRules](deep/TWargameDeckEndOfMissionRules.md) | 17 | 0 | data,docs,archive,code,other | no_external_url |
| [TWargameDecks](deep/TWargameDecks.md) | 13 | 4 | data,docs,archive,code,external_url,other | — |
| [TWargameEventInfoManagerDescriptor](deep/TWargameEventInfoManagerDescriptor.md) | 19 | 0 | data,docs,archive,code | no_external_url |
| [TWargameGamePhaseDescriptor](deep/TWargameGamePhaseDescriptor.md) | 19 | 3 | data,docs,archive,code,external_url | — |
| [TWargameIALogicAccesser](deep/TWargameIALogicAccesser.md) | 15 | 0 | data,docs,archive,other | no_external_url |
| [TWargameInGameLogicIATo3D](deep/TWargameInGameLogicIATo3D.md) | 18 | 2 | data,docs,archive,code,external_url | — |
| [TWargameLabelModuleDescriptor](deep/TWargameLabelModuleDescriptor.md) | 23 | 1 | data,docs,archive,code,external_url | — |
| [TWargameNationDeck](deep/TWargameNationDeck.md) | 18 | 4 | data,docs,archive,code,external_url | — |
| [TWargameResourcesAccesser](deep/TWargameResourcesAccesser.md) | 16 | 3 | data,docs,archive,code,external_url | — |
| [TWargameShowRoomLogicIATo3D](deep/TWargameShowRoomLogicIATo3D.md) | 20 | 2 | data,docs,archive,code,external_url | — |
| [TWargameStrategicGamePhaseDescriptor](deep/TWargameStrategicGamePhaseDescriptor.md) | 15 | 3 | data,docs,archive,code,external_url | — |
| [TWargameStrategicLogicIATo3D](deep/TWargameStrategicLogicIATo3D.md) | 20 | 4 | data,docs,archive,code,external_url | — |
| [TWargameTacticalBattleTeamDescriptionModuleDescriptor](deep/TWargameTacticalBattleTeamDescriptionModuleDescriptor.md) | 21 | 1 | data,docs,archive,code,external_url | — |
| [TWargameTeamProductionModuleDescriptor](deep/TWargameTeamProductionModuleDescriptor.md) | 17 | 0 | data,docs,archive,code | no_external_url |
| [TWeaponManagerModuleDescriptor](deep/TWeaponManagerModuleDescriptor.md) | 20 | 3 | data,docs,archive,code,external_url | — |
| [TWeaponModelHolder](deep/TWeaponModelHolder.md) | 24 | 1 | data,docs,archive,code,external_url,other | — |
| [TWorldConstantes](deep/TWorldConstantes.md) | 18 | 0 | data,docs,archive,code | no_external_url |
| [TWorldInterface](deep/TWorldInterface.md) | 14 | 2 | data,docs,archive,code,external_url | — |
| [TWreckageAndLodSelector](deep/TWreckageAndLodSelector.md) | 28 | 0 | data,docs,archive,code,other | no_external_url |

## 外部 URL 索引（全量）

每个唯一 URL 后列出引用它的类数及前 12 个类（完整逐类映射见 JSON `url_index`）。URL 中的特殊字符按 Markdown 链接转义可能影响点击，可复制；这些链接的许可/版权状态**尚未逐条核实**。

- <https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets> — 61 类: TAirplanePhysicsConfiguration, TApparenceModelModuleDescriptor, TArmorDescriptor, TAttacheAeroportModuleDescriptor, TCompositeHappening, TConstantBool, TConstantLocalisationToken, TCriticalEffect_LoseFuel, TDebugModuleDescriptor, TDeckAttributes, TDeckRulesModifier, TDepictionTemplate …
- <https://eugensystems.com/wp-content/uploads/2017/05/Modding_Manual_SteelDivisionNormandy44.pdf> — 20 类: TIAGeneralStrategy, TMacroActionDescriptor_AirStrike, TMacroActionDescriptor_Attack, TMacroActionDescriptor_Capture, TMacroActionDescriptor_Defense, TMacroActionDescriptor_Harass, TMacroActionDescriptor_Reco, TMacroActionDescriptor_Supply, TMacroActionDescriptor_Test, TMacroActionDescriptor_Wait, TSequenceCondition_And, TSequenceCondition_CmdInDeck …
- <https://github.com/ResidentMario/wargame-data> — 18 类: TFuelModuleDescriptor, TInflammableModuleDescriptor, TModernWarfareCommonDamageDescriptor, TModernWarfareDamageModuleDescriptor, TModernWarfareHitRollRule, TModuleModernWarfareSupplyDescriptor, TMountedWeaponDescriptor, TMouvementHandlerAirplaneDescriptor, TMouvementHandlerHelicopterDescriptor, TMouvementHandler_GuidedMissileDescriptor, TSuppressDamagesEffects, TTransportableModuleDescriptor …
- <https://github.com/dreamfarer/WARNO-DATA/wiki/Data-Dictionary> — 15 类: TAirplaneConstantesModernWarfareDescriptor, TAirplanePhysicsConfiguration, TFuelModuleDescriptor, TInflammableModuleDescriptor, TModernWarfareScannerModuleDescriptor, TMouvementHandlerAirplaneDescriptor, TMouvementHandlerHelicopterDescriptor, TScannerConfigurationDescriptor, TTurretBombardierDescriptor, TTurretTwoAxisDescriptor, TTurretUnitDescriptor, TUnitIdleManagerArtillerieAutoMoteurDescriptor …
- <https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex> — 15 类: TAmmunition, TCriticalEffect_DisableShootInMotion, TCriticalEffect_LimitVision, TFlagsModuleDescriptor, TGfxDescriptorCameraFollower, TGfxDescriptorPorteur, TLinkToDistrictModuleDescriptor, TMacroActionDescriptor_Attack, TModernWarfareCommonDamageDescriptor, TModernWarfareExperienceLevelDescriptor, TModernWarfareHitRollRule, TModernWarfareVisibilityRollRule …
- <https://github.com/ev1313/wgrd-cons-tools> — 14 类: TAcknowHQIntelContainerDescriptor, TAcknowHQIntelDescriptor, TAcknowManagerDescriptor, TAcknowUnitContainerDescriptor, TAcknowUnitDescriptor, TEugBFloat, TEugBInteger, TMacroActionDescriptor_AirStrike, TModuleFxLauncherDescriptor, TSoundAndMusicSwitchDescriptor, TSoundDescriptor, TUICursorDefinition …
- <https://github.com/is-consulting/moddingSuite> — 14 类: TAcknowHQIntelContainerDescriptor, TAcknowHQIntelDescriptor, TAcknowUnitContainerDescriptor, TBaseUniteConstantes, TFunctionCall, TLabelTransformPostTranslateForArea, TModernWarfareUniteDescriptorConstantes, TModuleFxLauncherDescriptor, TParamShaderModifierAnimatedDescriptor, TSoundDescriptor, TTacticalMapScreenShotGenerationHelper, TUniteDescriptorConstantes …
- <https://steamcommunity.com/sharedfiles/filedetails/?id=247884292> — 13 类: TAttacheAeroportModuleDescriptor, TCapturableModuleDescriptor, TCriticalEffect_DisableShootInMotion, TCriticalEffect_IncreaseFuelConsumption, TGameplayTerrain, TLinkToDistrictModuleDescriptor, TModernWarfareCommonDamageDescriptor, TModernWarfareHitRollRule, TModernWarfareTestMoralRollRule, TScannerConfigurationDescriptor, TSuppressDamagesEffects, TUIWargameDeckConstraintManager …
- <https://wargame.fandom.com/wiki/Damage> — 13 类: TCriticalEffectModuleDescriptor, TCriticalEffect_AddDamages, TCriticalEffect_DieDieDie, TCriticalEffect_DisableShoot, TCriticalEffect_DisableShootInMotion, TCriticalEffect_Disrupt, TCriticalEffect_IncreaseFuelConsumption, TCriticalEffect_LimitPrecision, TCriticalEffect_ReduceHelicoManiability, TCriticalEffect_ReduceSpeed, TCriticalEffect_RemoveAmmo, TFloatArmeArmureContainer …
- <https://steamcommunity.com/app/251060/discussions/0/558752450924292432/> — 12 类: TDepictionMissileSelector, TDepictionPylonSet, TMissileCarriageConnoisseur, TMissileCarriageConnoisseurHandler, TMissileCarriageModuleDescriptor, TMissileCarriageSubDepictionGenerator, TMissileCarriageSubDepictionMissileInfo, TMissileCarriageWeaponInfo, TMultiPylonSet, TSubDepiction, TTurretBombardierDescriptor, TTurretSkeletonModuleDescriptor
- <https://www.wargame-rd.com/en/rd-gameplay-damage.html> — 12 类: TCriticalEffectModuleDescriptor, TCriticalEffect_AddDamages, TCriticalEffect_DisableShoot, TCriticalEffect_DisableShootInMotion, TCriticalEffect_EvacuateAirplane, TCriticalEffect_IncreaseFuelConsumption, TCriticalEffect_LimitVision, TCriticalEffect_LoseFuel, TCriticalEffect_ReduceRotation, TCriticalEffect_ReduceSpeed, TCriticalEffect_RemoveAmmo, TModernWarfareCommonDamageDescriptor
- <https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets> — 11 类: TDynamicCampaignEventDescriptor, TIntrinsicCall_1Param, TLinkAllianceModuleDescriptor, TMissileCarriageWeaponInfo, TModernWarfareTechnologieManagerDescriptor, TModuleSelectorCondition_AND, TModuleSelectorFilter, TMouvementHandler_GuidedMissileDescriptor, TTypeUnitTag, TWargameLabelModuleDescriptor, TWargameTacticalBattleTeamDescriptionModuleDescriptor
- <http://www.wargame-rd.com/en/rd-gameplay-damage.html> — 10 类: TBlindageProperties, TCriticalEffect_DieDieDie, TCriticalEffect_Disrupt, TCriticalEffect_LimitPrecision, TCriticalEffect_ReduceHelicoManiability, TCriticalEffect_ReduceIdentification, TGameplayArmeArmureContainer, TModernWarfareDamageModuleDescriptor, TModernWarfareHitRollRule, TPhysicalDamagesEffects
- <https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic> — 10 类: TArmorDescriptor, TBlindageProperties, TCosmeticMvtCarouselOperatorDesc, TGroupeCombatModuleDescriptor, TModernWarfareDamageModuleDescriptor, TModernWarfareHitRollRule, TModernWarfareUniteDescriptorConstantes, TTimelyReceiverFactoryCarrier, TTurretInfanterieDescriptor, TUniteBehaviourDescriptor
- <https://readonly.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84%20%EC%8B%9C%EB%A6%AC%EC%A6%88> — 10 类: TCriticalEffect_AddDamages, TCriticalEffect_DisableShoot, TCriticalEffect_DisableShootInMotion, TCriticalEffect_LimitPrecision, TCriticalEffect_LimitVision, TCriticalEffect_LoseFuel, TCriticalEffect_ReduceIdentification, TCriticalEffect_ReduceRotation, TCriticalEffect_ReduceSpeed, TCriticalEffect_RemoveAmmo
- <https://en.wikipedia.org/wiki/Wargame:_Red_Dragon> — 9 类: TDeploiementZoneManagerDescriptor, TGamePhaseManagerDescriptor, TGfxDescriptorRuseChrono, TModernWarfareTestMoralRollRule, TScriptZoneManagerDescriptor, TStrategicMapZoneManagerDescriptor_MW, TWargameGamePhaseDescriptor, TWargameResourcesAccesser, TWargameStrategicLogicIATo3D
- <https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.pdf> — 9 类: TCriticalEffectModuleDescriptor, TCriticalEffect_AddDamages, TCriticalEffect_DieDieDie, TCriticalEffect_DisableShoot, TCriticalEffect_Disrupt, TCriticalEffect_LoseFuel, TCriticalEffect_ReduceHelicoManiability, TCriticalEffect_ReduceRotation, TCriticalEffect_ReduceSpeed
- <https://steamcommunity.com/app/251060/discussions/0/4379130600473271996/> — 9 类: TIAGeneralStrategyTransition, TIAStratModuleDescriptor, TMacroActionDescriptor_Capture, TPoolElement, TSequenceCondition_And, TSequenceCondition_Not, TSequenceCondition_Phase, TSequenceCondition_Wait, TSequenceGeneratorDescriptor_Wargame
- <https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex> — 7 类: TDeckConstraints, TFloatArmeArmureContainer, TGameplayArmeArmureContainer, TGameplayTerrain, TInflammableModuleDescriptor, TModernWarfareDamageModuleDescriptor, TPhysicalDamagesEffects
- <https://intrepidtoad.com/pijove/articles/Logistics.html> — 6 类: TCosmeticHaloDesc, TFuelModuleDescriptor, THaloModuleDescriptor, TModernWarfareSupplyDescriptor, TModernWarfareTeamAirportModuleDescriptor, TModuleModernWarfareSupplyDescriptor
- <https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Values_Manual.tex> — 6 类: TCriticalEffect_DisableShootInMotion, TModernWarfareCommonDamageDescriptor, TModernWarfareExperienceLevelDescriptor, TModernWarfareExperienceModuleDescriptor, TModernWarfareHitRollRule, TModernWarfareTestMoralRollRule
- <https://steamcommunity.com/app/251060/discussions/0/558752450924292432> — 6 类: TApparenceModelModuleDescriptor, TDepictionDescriptor, TDepictionTemplate, TParamShaderModifierAnimatedDescriptor, TTimelyReceiverFactoryCarrier, TViewVariantDescriptor
- <https://steamcommunity.com/sharedfiles/filedetails/?id=355698402> — 6 类: TGfxDescriptorRuseChrono, TRuseChronoLabelDescriptor, TTFSCommand_StyleChange, TTFSCommand_UISymbol, TTextFormatScript, TTextStyle
- <http://c.tieba.baidu.com/p/5304514963> — 5 类: TFuelModuleDescriptor, TGfxDescriptorPathZonePortee, TModernWarfareDamageModuleDescriptor, TModernWarfareSupplyDescriptor, TModuleModernWarfareSupplyDescriptor
- <https://github-wiki-see.page/m/dreamfarer/WARNO-DATA/wiki/Data-Dictionary> — 5 类: TAirplaneConstantesModernWarfareDescriptor, TGroupeCombatModuleDescriptor, TModernWarfareVisibilityRollRule, TTurretUnitDescriptor, TWeaponManagerModuleDescriptor
- <https://github.com/ozkriff/zoc/issues/233#issuecomment-244720655> — 5 类: TCriticalEffect_DieDieDie, TCriticalEffect_Disrupt, TCriticalEffect_IncreaseFuelConsumption, TCriticalEffect_ReduceHelicoManiability, TCriticalEffect_RemoveAmmo
- <https://jump2.bdimg.com/p/7218891474?pn=2> — 5 类: TModuleSelector, TModuleSelectorFilter, TTurretBombardierDescriptor, TTurretTwoAxisDescriptor, TTurretUnitDescriptor
- <https://raw.githubusercontent.com/ResidentMario/wargame-data/master/README.md> — 5 类: TAmmunition, TModernWarfareDistanceMultiplierRollRuleDescriptor, TModernWarfareExperienceLevelDescriptor, TScannerConfigurationDescriptor, TTransporterModuleDescriptor
- <https://steamcommunity.com/app/919640/discussions/0/3338785229798860570/> — 5 类: TGameplayTerrain, TGhostManagerDescriptor, TModernWarfareCadavreModuleDescriptor, TModuleSelector, TModuleSelectorFilter
- <https://wargame.fandom.com/wiki/Zones> — 5 类: TAttacheAeroportModuleDescriptor, TCommandManagerModuleDescriptor, TCommandementZoneManagerDescriptor, TDeploiementZoneManagerDescriptor, TScriptZoneManagerDescriptor
- <https://www.cr173.com/soft/83311.html> — 5 类: TAirplaneConstantesModernWarfareDescriptor, TFormationConstantes, TFunctionCall, TMetaCircleDrawer, TViewVariantDescriptor
- <https://bbs.3dmgame.com/thread-4176597-12-1.html> — 4 类: TAttacheAeroportModuleDescriptor, TTargetCoordinatorModuleDescriptor, TTargetManagerModuleDescriptor, TUniteAuSolDescriptor
- <https://github.com/ResidentMario/wargame> — 4 类: TFireModuleDescriptor, TModernWarfareArrivalFormationConstantes, TModernWarfareExperienceModuleDescriptor, TMouvementHandler_GuidedMissileDescriptor
- <https://steamsolo.com/guide/text-format-script-how-i-learned-to-stop-wargaming-and-love-the-tag-everything-you-need-flags-colours-symbols-and-more-wargame-red-dragon/> — 4 类: TTFSCommand_StyleChange, TTFSCommand_UISymbol, TTextFormatScript, TTextStyle
- <https://www.pcgamingwiki.com/wiki/Wargame:_Red_Dragon> — 4 类: TModuleFxLauncherDescriptor, TMouseCursorAnimation, TUICursorDefinition, TUIWeaponCursorDefinition
- <https://www.wargame-rd.com/en/rd-gameplay-command.html> — 4 类: TCommandementZoneManagerDescriptor, TDeploiementZoneManagerDescriptor, TGfxDescriptorRuseChrono, TScriptZoneManagerDescriptor
- <https://bbs.3dmgame.com/thread-4176597-2-1.html> — 3 类: TDebugModuleDescriptor, TLinkTeamModuleDescriptor, TMouvementHandlerHelicopterDescriptor
- <https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/effects/> — 3 类: TActionDescriptorLaunchEffetOnSousMobile, TConstantBool, TPinnableValue
- <https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/visuals/> — 3 类: TActionDescriptorLaunchEffetOnSousMobile, TCosmeticCaterpillarTrackOperatorDesc, TGfxDescriptorTexte
- <https://docs.google.com/document/u/0/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM/mobilebasic> — 3 类: TCosmeticChassisPortingDesc, TDepictionDescriptor, TWargameNationDeck
- <https://download.csdn.net/download/weixin_35747785/86353713> — 3 类: TModuleGuidedMissileDescriptor, TTargetManagerModuleDescriptor, TUniteDescriptor
- <https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/313> — 3 类: TModernWarfareDistanceMultiplierRollRuleDescriptor, TModernWarfareScannerModuleDescriptor, TScannerConfigurationDescriptor
- <https://github.com/dreamfarer/WARNO-DATA/wiki/In-Depth-Guide> — 3 类: TBlindageProperties, TFuelModuleDescriptor, TModernWarfareCommonDamageDescriptor
- <https://raw.githubusercontent.com/wiki/dreamfarer/WARNO-DATA/Data-Dictionary.md> — 3 类: TAirplaneModuleDescriptor, TModernWarfareDistanceMultiplierRollRuleDescriptor, TModernWarfareScannerModuleDescriptor
- <https://steamcommunity.com/sharedfiles/filedetails/?id=589975255> — 3 类: TCriticalEffect_EvacuateAirplane, TLinkToDistrictModuleDescriptor, TScannerConfigurationDescriptor
- <https://steamsolo.com/guide/wargame-red-dragon-wargame-red-dragon/> — 3 类: TAirplanePhysicsConfiguration, TFuelModuleDescriptor, TMouvementHandlerLandVehicleDescriptor
- <https://wargame.fandom.com/wiki/Damage?oldid=34247> — 3 类: TCriticalEffect_LimitVision, TCriticalEffect_LoseFuel, TCriticalEffect_ReduceIdentification
- <http://c.tieba.baidu.com/p/5304514963?pid=119749880992&see_lz=1> — 2 类: TAirplanePhysicsConfiguration, TScannerConfigurationDescriptor
- <http://cdn.focus-home.com/Manual/WALB/WALB_Manual_English.pdf> — 2 类: TDeploiementGamePhaseDescriptor, TGracePeriodStepForDeploiementTimer
- <https://actofwar.fandom.com/wiki/Archives/High_Treason_Modding_Wiki/The_ParNDF_language_reference_manual> — 2 类: TEugBBoolean, TEugBInteger
- <https://bbs.3dmgame.com/archiver/tid-6595302.html> — 2 类: TGameplayTerrain, TInflammableModuleDescriptor
- <https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/units/> — 2 类: TPhysicalDamagesEffects, TSuppressDamagesEffects
- <https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/weapons/> — 2 类: TAmmunition, TMountedWeaponDescriptor
- <https://blog.csdn.net/fengmao31/article/details/109278075> — 2 类: TAllUnits, TUIResourceTexture
- <https://docs.google.com/document/d/1cUyJFaJAiMl4WnQMEmGw_D955oEgDUjGwFMnxboZewQ/> — 2 类: TCriticalEffect_LimitVision, TCriticalEffect_ReduceIdentification
- <https://docs.google.com/document/d/1rRjeQjR8mwfssOEpy56_waRjL2MT1GtsP-Mh1uhnhqI/edit> — 2 类: TSequenceCondition_Not, TSequenceCondition_Wait
- <https://en.namu.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84:%20%EB%A0%88%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4/%EC%BA%A0%ED%8E%98%EC%9D%B8> — 2 类: TCapturableModuleDescriptor, TWargameStrategicGamePhaseDescriptor
- <https://github.com/BlackTeaRemos/WGRD-Mod-Toolkit> — 2 类: TAirplanePhysicsConfiguration, TMouvementHandlerHelicopterDescriptor
- <https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki> — 2 类: TGroupeCombatModuleDescriptor, TTurretInfanterieDescriptor
- <https://github.com/dninemfive/ndf-parse-csharp> — 2 类: TEnumResourceList, TGfxDescriptorModifyLevelBuild
- <https://github.com/mathieujaumain/IrisZoomDataAPI> — 2 类: TGroupableUnitModuleDescriptor, TUniteDescriptor
- <https://github.com/ozkriff/zoc/issues/233> — 2 类: TCriticalEffect_DisableShoot, TCriticalEffect_DisableShootInMotion
- <https://intrepidtoad.com/pijove/articles/Ground-Recon.html> — 2 类: TModernWarfareScannerModuleDescriptor, TVisibilityModuleDescriptor
- <https://intrepidtoad.com/pijove/articles/SEAD.html> — 2 类: TModernWarfareVisibilityRollRule, TScannerConfigurationDescriptor
- <https://steamcommunity.com/app/1611600/discussions/1/3415432483395492555/> — 2 类: TCompositeHappening, TTurretTwoAxisDescriptor
- <https://steamcommunity.com/app/1611600/discussions/1/3812910027107183908/> — 2 类: TModernWarfareSupplyDescriptor, TModernWarfareTeamAirportModuleDescriptor
- <https://steamcommunity.com/app/1611600/discussions/1/4361243264666828529> — 2 类: TBaseClass, TLocalisationDicoResource
- <https://steamcommunity.com/app/251060/discussions/0/1698293255133608347> — 2 类: TFloatArmeArmureContainer, TGameplayArmeArmureContainer
- <https://steamcommunity.com/app/251060/discussions/0/2592234299549147691> — 2 类: TModernWarfareTacticalGameRulesHelper, TSequenceCondition_Or
- <https://steamcommunity.com/app/251060/discussions/0/364043054112521282/> — 2 类: TCriticalEffect_IncreaseFuelConsumption, TFuelModuleDescriptor
- <https://steamcommunity.com/app/251060/discussions/0/4516523369474627409> — 2 类: TBaseUniteConstantes, TWorldInterface
- <https://steamcommunity.com/app/251060/discussions/0/558751813235251132> — 2 类: TModernWarfarePlayerXPCalculatorDescriptor, TModernWarfareTechnologieManagerDescriptor
- <https://steamcommunity.com/sharedfiles/filedetails/?id=801941489> — 2 类: TAirplanePhysicsConfiguration, TModernWarfareHitRollRule
- <https://steamcommunity.com/workshop/filedetails/discussion/3045754605/4343229540500480648/> — 2 类: TMacroActionDescriptor_AirStrike, TMacroActionDescriptor_Attack
- <https://steamsolo.com/guide/2024-meta-and-beyond-an-updated-guide-to-unspec-deckbuilding-wargame-red-dragon/> — 2 类: TCommandManagerModuleDescriptor, TSequenceCondition_CmdInDeck
- <https://steamsolo.com/guide/the-ai-cheats-details-wargame-red-dragon/> — 2 类: TIAStratModuleDescriptor, TPoolElement
- <https://wargame.fandom.com/wiki/Gameplay> — 2 类: TModernWarfareTacticalGameRulesHelper, TSequenceCondition_Or
- <https://wargame.fandom.com/wiki/Red_Dragon_v.130278_patch_notes> — 2 类: TDeckRulesModifier, TMouvementHandlerHelicopterDescriptor
- <https://wgrd-cons-tools.readthedocs.io/en/latest/soundmodding/> — 2 类: TAcknowManagerDescriptor, TSoundAndMusicSwitchDescriptor
- <https://wikiwiki.jp/wargame-rd/%E3%82%B3%E3%83%A9%E3%83%A0> — 2 类: TFireModuleDescriptor, TInflammableModuleDescriptor
- <https://wikiwiki.jp/wargame-rd/%E3%83%A6%E3%83%8B%E3%83%83%E3%83%88%E8%A7%A3%E8%AA%AC> — 2 类: TCapturableModuleDescriptor, TCommandManagerModuleDescriptor
- <https://www.cheatbook.de/files/wargamereddragon.htm> — 2 类: TDeploiementGamePhaseDescriptor, TGracePeriodStepForDeploiementTimer
- <https://www.cnblogs.com/fengmao31/p/13908291.html> — 2 类: TTypeUnitModuleDescriptor, TUniteAuSolDescriptor
- <https://www.moddb.com/mods/soubi4> — 2 类: TBuildingModuleDescriptor, TUniteDescriptor
- <https://www.pcgamingwiki.com/wiki/Wargame%3A_Red_Dragon> — 2 类: TCurrentSavingVersion, TWargameStrategicLogicIATo3D
- <https://www.reddit.com/r/wargamebootcamp/comments/4xiyik/boot_camp_guide_21_basic_combat_mechanics/> — 2 类: TCriticalEffect_IncreaseFuelConsumption, TCriticalEffect_RemoveAmmo
- <https://www.scribd.com/document/707171377/WARGAME-RED-DRAGON-manuel-INT-digital> — 2 类: TGhostManagerDescriptor, TWargameGamePhaseDescriptor
- <http://aluigi.zenhax.com/viewtopic.php@t=988&start=40.html> — 1 类: TSoundAndMusicSwitchDescriptor
- <http://c.tieba.baidu.com/p/5304514963?pid=119749880992&see_lz=1#119749880992#1> — 1 类: TVisibilityModuleDescriptor
- <http://www.wargame-rd.com/en/rd-gameplay-morale.html> — 1 类: TSuppressDamagesEffects
- <https://bbs.3dmgame.com/archiver/tid-6559930.html?page=5> — 1 类: TInflammableModuleDescriptor
- <https://bbs.3dmgame.com/forum.php?mod=viewthread&tid=4922096> — 1 类: TUniteDescriptorConstantes
- <https://bbs.3dmgame.com/forum.php?mod=viewthread&tid=5589472#1> — 1 类: TModularUnitDescriptor
- <https://bbs.3dmgame.com/thread-6559930-5-1.html> — 1 类: TVisibilityModuleDescriptor
- <https://blacktearemos.github.io/WGRD-Mod-Toolkit/> — 1 类: TActionDescriptorLaunchEffetOnSousMobile
- <https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/decks/> — 1 类: TTypeUnitModuleDescriptor
- <https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/missiles/> — 1 类: TMouvementHandler_GuidedMissileDescriptor
- <https://blacktearemos.github.io/WGRD-Mod-Toolkit/parameters/mounts-loadouts/> — 1 类: TMountedWeaponDescriptor
- <https://blog.csdn.net/dear_Wally/article/details/127155816> — 1 类: TArmorDescriptor
- <https://c.tieba.baidu.com/p/5304514963> — 1 类: TPositionModuleDescriptor
- <https://cdn.akamai.steamstatic.com/steam/apps/58610/manuals/WARGAME-EE_MANUEL-ONLINE_DE.pdf> — 1 类: TWargameResourcesAccesser
- <https://cdn.focus-home.com/Manual/WALB/WALB_Manual_Spanish.pdf> — 1 类: TStrategicActionConstantsDescriptor
- <https://docs.google.com/document/d/1l2vut_I3q-TI-VGy777rl_Fw9RP6Ook9hjOF8qIyZXM> — 1 类: TTransportableModuleDescriptor
- <https://docs.sixlabors.com/api/ImageSharp/SixLabors.ImageSharp.Formats.Ani.AniFrameMetadata.html> — 1 类: TMouseCursorAnimation
- <https://emploi.afjv.com/emploi-jeux-video/EINF198-27243> — 1 类: TGfxLevelBuildGeoDatabaseModification
- <https://en.namu.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84:%20%EB%A0%88%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4/%EB%82%A8%ED%95%9C> — 1 类: TFuelModuleDescriptor
- <https://en.namu.wiki/w/…> — 1 类: TStrategicActionConstantsDescriptor
- <https://forum.quartertothree.com/t/airland-battle-lets-the-lions-out/122481/13> — 1 类: TGhostManagerDescriptor
- <https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089> — 1 类: TShowRoomNdfDeckManager
- <https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/147> — 1 类: TGroupableUnitModuleDescriptor
- <https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/311> — 1 类: TVisibilityModuleDescriptor
- <https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/374> — 1 类: TCriticalEffect_DisableShootInMotion
- <https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/517#1> — 1 类: TUITacticalShootingLoSResource
- <https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/612> — 1 类: TLinkToDistrictModuleDescriptor
- <https://forum.quartertothree.com/t/wargame-red-dragon-fighting-a-land-war-in-asia/74089/629> — 1 类: TWargameShowRoomLogicIATo3D
- <https://forum.quartertothree.com/t/warno-the-rts-formerly-known-as-wargame-4/154403/90> — 1 类: TWargameStrategicGamePhaseDescriptor
- <https://forums.somethingawful.com/showthread.php?threadid=3626494&userid=0&perpage=40&pagenumber=158> — 1 类: TWargameNationDeck
- <https://forums.somethingawful.com/showthread.php?threadid=3626494&userid=0&perpage=40&pagenumber=67> — 1 类: TFlareModuleDescriptor_MW
- <https://fr.wikipedia.org/wiki/Wargame_:_European_Escalation> — 1 类: TWargameDecks
- <https://github-wiki-see.page/dreamfarer/WARNO-DATA/wiki/Data-Dictionary> — 1 类: TMountedWeaponDescriptor
- <https://github-wiki-see.page/m/Dreamfarer/WARNO-DATA/wiki/Data-Dictionary> — 1 类: TUniteBehaviourDescriptor
- <https://github-wiki-see.page/m/dreamfarer/WARNO-DATA/wiki/In-Depth-Guide> — 1 类: TSuppressDamagesEffects
- <https://github.com/NORTHTOWERiota/Wargame-RedDragon-Chinese-Localisation> — 1 类: TLocalisationDicoResource
- <https://github.com/RemiGC/moddingSuite> — 1 类: TLinkTeamModuleDescriptor
- <https://github.com/ResidentMario/wargame-data/blob/master/notebooks/01%20basic-data-exploration.ipynb> — 1 类: TFuelModuleDescriptor
- <https://github.com/ResidentMario/wargame-data/blob/master/notebooks/02%20clean-it-up.ipynb> — 1 类: TMouvementHandlerLandVehicleDescriptor
- <https://github.com/ResidentMario/wargame/blob/master/Wargame_Values_Manual.tex> — 1 类: TSuppressDamagesEffects
- <https://github.com/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600%27s-cheat-sheets> — 1 类: TMultiPylonSet
- <https://github.com/Ulibos/tree-sitter-ndf> — 1 类: TFunctionCall
- <https://github.com/ev1313/wgrd-cons-parsers> — 1 类: TEugBFloat
- <https://github.com/residentmario/wargame-data> — 1 类: TModernWarfareArrivalFormationConstantes
- <https://gl.ali213.net/html/2014-4/41264.html> — 1 类: TGamePhaseManagerDescriptor
- <https://gl.ali213.net/html/2014-6/42801.html> — 1 类: TWargameStrategicGamePhaseDescriptor
- <https://grep.app> — 1 类: TIAStratModuleDescriptor
- <https://intrepidtoad.com/pijove/projects/wgrd-collection.html> — 1 类: TScannerConfigurationDescriptor
- <https://ja.namu.wiki/w/%EC%9B%8C%EA%B2%8C%EC%9E%84:%20%EB%A0%88%EB%93%9C%20%EB%93%9C%EB%9E%98%EA%B3%A4/%EC%A0%84%ED%88%AC%EB%8B%A8%20%EA%B5%AC%EC%84%B1#4> — 1 类: TBuildingModuleDescriptor
- <https://manualzilla.com/doc/6859108/dazzler-user-guide?page=105> — 1 类: TMouseCursorAnimation
- <https://media.st.dl.bscstorage.net/steam/apps/251060/manuals/WARGAME_RED-DRAGON_manuel_INT-digital.pdf> — 1 类: TModernWarfarePlayerXPCalculatorDescriptor
- <https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Values_Manual.pdf> — 1 类: TVisibilityModuleDescriptor
- <https://raw.githubusercontent.com/wiki/TK3600/Wargame-Red-Dragon-modding-wiki/TK3600%27s-cheat-sheets.md> — 1 类: TBlindageProperties
- <https://raw.githubusercontent.com/wiki/TK3600/Wargame-Red-Dragon-modding-wiki/TK3600's-cheat-sheets.md> — 1 类: TTransportableModuleDescriptor
- <https://redlib.catsarch.com/r/wargamebootcamp/comments/4xiyik/boot_camp_guide_21_basic_combat_mechanics/> — 1 类: TCriticalEffect_ReduceIdentification
- <https://search.brave.com/search?q=wargame%3A%20red%20dragon%20aircraft&source=relatedQueries> — 1 类: TScannerConfigurationDescriptor
- <https://sgo48.vn/donghae-1664297873> — 1 类: TModernWarfareDamageModuleDescriptor
- <https://slickdeals.net/e/7891701-in-depth-military-tactical-rts-wargame-red-dragon-9-99-from-39-99-steam-for-2-days-only> — 1 类: TLinkToDistrictModuleDescriptor
- <https://steamcommunity.com/app/1611600/discussions/1/3278069673181326098/> — 1 类: TUniteBehaviourDescriptor
- <https://steamcommunity.com/app/1611600/discussions/1/3278069673183576465/> — 1 类: TFuelModuleDescriptor
- <https://steamcommunity.com/app/1611600/discussions/1/4132682727131979949/> — 1 类: TModernWarfareTeamAirportModuleDescriptor
- <https://steamcommunity.com/app/1611600/discussions/1/564799145566665437/> — 1 类: TUIResourceTexture
- <https://steamcommunity.com/app/251060/discussions/0/1291817837630000324> — 1 类: TAttacheAeroportModuleDescriptor
- <https://steamcommunity.com/app/251060/discussions/0/135512291865232137> — 1 类: TModernWarfareTechnologieManagerDescriptor
- <https://steamcommunity.com/app/251060/discussions/0/154641879461999348> — 1 类: TModernWarfareTeamAirportModuleDescriptor
- <https://steamcommunity.com/app/251060/discussions/0/1727575977520333749/> — 1 类: TUITacticalShootingLoSResource
- <https://steamcommunity.com/app/251060/discussions/0/2534848209927014345> — 1 类: TModernWarfareHitRollRule
- <https://steamcommunity.com/app/251060/discussions/0/2534848209927014345/> — 1 类: TFlareModuleDescriptor_MW
- <https://steamcommunity.com/app/251060/discussions/0/3211505894139538447/?l=indonesian&ctp=2#1> — 1 类: TUITacticalShootingLoSResource
- <https://steamcommunity.com/app/251060/discussions/0/35222218945401841> — 1 类: TMacroActionDescriptor_Reco
- <https://steamcommunity.com/app/251060/discussions/0/35222218945401841/> — 1 类: TMacroActionDescriptor_Harass
- <https://steamcommunity.com/app/251060/discussions/0/412446292753407645> — 1 类: TShowRoomDeckSerializer
- <https://steamcommunity.com/app/251060/discussions/0/43099721431141669/> — 1 类: TCriticalEffect_DisableShootInMotion
- <https://steamcommunity.com/app/251060/discussions/0/530645446320643926/> — 1 类: TWargameShowRoomLogicIATo3D
- <https://steamcommunity.com/app/251060/discussions/0/541907867778114846> — 1 类: TModernWarfareHitRollRule
- <https://steamcommunity.com/app/251060/discussions/0/558752450595562608> — 1 类: TModernWarfareTacticalGameRulesHelper
- <https://steamcommunity.com/app/251060/discussions/0/558752450617624173> — 1 类: TUITacticalShootingCursorResource
- <https://steamcommunity.com/app/251060/discussions/0/596265478613156718> — 1 类: TModernWarfareCadavreModuleDescriptor
- <https://steamcommunity.com/app/251060/discussions/0/616189106735443857/> — 1 类: TFlareModuleDescriptor_MW
- <https://steamcommunity.com/app/251060/discussions/0/617329505862295184/> — 1 类: TMacroActionDescriptor_Harass
- <https://steamcommunity.com/app/251060/discussions/0/618456760278932897> — 1 类: TAcknowUnitDescriptor
- <https://steamcommunity.com/app/251060/discussions/0/620695877293175647> — 1 类: TModernWarfareHitRollRule
- <https://steamcommunity.com/app/251060/discussions/0/7252559325158242070/> — 1 类: TModernWarfareResourcesAccesser
- <https://steamcommunity.com/app/251060/discussions/0/7336985412177814909> — 1 类: TShowRoomNdfDeckManager
- <https://steamcommunity.com/app/572410/discussions/0/3163190952017298717/> — 1 类: TSoundStream
- <https://steamcommunity.com/app/919640/discussions/0/3338785229798860570/?l=english&ctp=18> — 1 类: TModuleModernWarfareSupplyDescriptor
- <https://steamcommunity.com/app/919640/discussions/0/4158467629229075725/> — 1 类: TTFSCommand_UISymbol
- <https://steamcommunity.com/games/251060/announcements/detail/1495501080092032900> — 1 类: TAirplaneConstantesModernWarfareDescriptor
- <https://steamcommunity.com/sharedfiles/filedetails/?id=2984093849> — 1 类: TSequenceCondition_CmdInDeck
- <https://steamcommunity.com/sharedfiles/filedetails/?id=3354349933> — 1 类: THeliApparenceModuleDescriptor
- <https://steamcommunity.com/sharedfiles/filedetails/?id=758149660> — 1 类: TCriticalEffect_EvacuateAirplane
- <https://steamcommunity.com/sharedfiles/filedetails/comments/2548816166?l=polish> — 1 类: TUIResourceTexture
- <https://steamcommunity.com/sharedfiles/filedetails?id=247884292> — 1 类: TShowRoomDeckSerializer
- <https://steamcommunity.com/sharedfiles/filedetails?id=247884292&l=dutch#6> — 1 类: TUITacticalShootingLoSResource
- <https://steamcommunity.com/sharedfiles/filedetails?id=589975255> — 1 类: TAirplaneConstantesModernWarfareDescriptor
- <https://steamcommunity.com/workshop/filedetails/discussion/3045754605/4343229540500480648> — 1 类: TMacroActionDescriptor_Defense
- <https://steamdb.info/depot/58662/history/?changeid=2221203> — 1 类: TWargameDecks
- <https://steamdb.info/depot/58662/manifests/> — 1 类: TWargameDecks
- <https://steamsolo.com/guide/botswana-defence-force-deck-wargame-red-dragon/> — 1 类: TShowRoomDeckSerializer
- <https://steamsolo.com/guide/ver1-0-wargame-red-dragon/> — 1 类: TGroupableUnitModuleDescriptor
- <https://steamsolo.com/guide/wargame-red-dragon/> — 1 类: TEugBBoolean
- <https://store.steampowered.com/news/posts?appids=222750%2c58610%2c251060&enddate=1397838178&feed=steam_community_announcements> — 1 类: TMouvementHandlerHelicopterDescriptor
- <https://tieba.baidu.com/p/5304514963> — 1 类: TUniteDescriptorConstantes
- <https://tiebac.baidu.com/p/7205857306> — 1 类: TApparenceModelModuleDescriptor
- <https://toramarugames.com/games/wgrd/wgrd-deck/5523> — 1 类: TShowRoomDeckSerializer
- <https://toramarugames.com/games/wgrd/wgrd-deck/5540> — 1 类: TShowRoomDeckSerializer
- <https://ulibos.github.io/ndf-parse/v0.1.2/pages/docs.html> — 1 类: TUIWeaponCursorDefinition
- <https://w.atwiki.jp/gcmatome/pages/5862.html> — 1 类: TAcknowUnitDescriptor
- <https://wargame.fandom.com/wiki/AH-64A_Apache> — 1 类: TFuelModuleDescriptor
- <https://wargame.fandom.com/wiki/Armor> — 1 类: TCriticalEffect_DieDieDie
- <https://wargame.fandom.com/wiki/Coalitions> — 1 类: TUIWargameDeckConstraintManager
- <https://wargame.fandom.com/wiki/Damage?oldid=34247#1> — 1 类: TCriticalEffect_EvacuateAirplane
- <https://wargame.fandom.com/wiki/Electronic_countermeasure> — 1 类: TFlareModuleDescriptor_MW
- <https://wargame.fandom.com/wiki/F-14_Tomcat> — 1 类: TScannerConfigurationDescriptor
- <https://wargame.fandom.com/wiki/K242> — 1 类: TFuelModuleDescriptor
- <https://wargame.fandom.com/wiki/Morale_and_Veterancy> — 1 类: TModernWarfareTestMoralRollRule
- <https://wargame.fandom.com/wiki/OH-1_Ninja> — 1 类: TMouvementHandlerHelicopterDescriptor
- <https://wargame.fandom.com/wiki/Stabilizer> — 1 类: TCriticalEffect_DisableShootInMotion
- <https://wargame.fandom.com/wiki/TACOM> — 1 类: TMouvementHandlerHelicopterDescriptor
- <https://wargame.fandom.com/wiki/Time_Over_Target> — 1 类: TAirplaneConstantesModernWarfareDescriptor
- <https://wargame.fandom.com/wiki/User_talk:Trineroks?oldid=20552#1> — 1 类: TTacticalMapScreenShotGenerationHelper
- <https://wikiwiki.jp/wargame-rd/WG%EF%BC%9ARD%E6%96%B0%E6%A9%9F%E8%83%BD%E3%81%BE%E3%81%A8%E3%82%81> — 1 类: TAirplaneConstantesModernWarfareDescriptor
- <https://www.aluigi.zenhax.com/viewtopic.php@t=988&start=20.html> — 1 类: TSoundStream
- <https://www.codeprj.com/zh/blog/d439431.html> — 1 类: TUniteDescriptor
- <https://www.dajingyu.com.cn/gonglue/238745.html> — 1 类: TModernWarfareResourcesAccesser
- <https://www.gamekult.com/jeux/wargame-red-dragon-3050174437/preview-128513.html> — 1 类: TGhostManagerDescriptor
- <https://www.jb51.net/gonglue/159036.html> — 1 类: TUIResourceTexture
- <https://www.jeuxvideo.com/forums/42-26418-65678871-1-0-1-0-wargame-european-escalation-yt.htm> — 1 类: TWargameDecks
- <https://www.matchstickeyes.com/2014/08/24/the-beginners-guide-to-wargame/> — 1 类: TModernWarfareTacticalGameRulesHelper
- <https://www.moddb.com/mods/airland-dragon/images/image-3> — 1 类: TShowRoomNdfDeckManager
- <https://www.moddb.com/mods/vanillacampaignsplus/page/4> — 1 类: TLimitationPerUnit
- <https://www.nexusmods.com/wargamereddragon/mods/1?tab=posts> — 1 类: TWargameNationDeck
- <https://www.nexusmods.com/wargamereddragon/mods/1?tab=posts#1> — 1 类: TDynamicCampaignEventDescriptor
- <https://www.playground.ru/wargame_red_dragon/cheat/wargame_red_dragon_tablitsa_dlya_cheat_engine_21_02_23_recifense-823049> — 1 类: TWargameResourcesAccesser
- <https://www.reddit.com/r/wargamebootcamp/comments/4xiyik/> — 1 类: TCriticalEffect_ReduceSpeed
- <https://zhuanlan.zhihu.com/p/23514800677> — 1 类: TBuildingModuleDescriptor

*自动生成；如需报告问题请改对应深档 JSON 的 `sources`，再运行 `python core\audit_sources.py`。*
