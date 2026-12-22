# effect-map DSL 参数表（自动生成）

> 由 `python core\script_dsl.py --md` 生成，勿手改。

> 来源：26 个 `.xyz` 场景脚本的语句重建结果（`core/xyz_dis.py`）。

| 描述符类 | 实例数 | 脚本数 | 参数数 |
|---|---|---|---|
| `LDPosition` | 822 | 14 | 4 |
| `DynamicCampaignDialogLine` | 428 | 10 | 1 |
| `DynamicCampaignPostDialog` | 418 | 10 | 11 |
| `DescriptorSequential` | 408 | 18 | 2 |
| `DescriptorWaitCondition` | 370 | 10 | 1 |
| `DynamicCampaignUnlockPurchasableBattleGroup` | 338 | 10 | 2 |
| `CampDynSector` | 322 | 10 | 4 |
| `ConditionDynamicCampaignIsSectorControlledByAllegiance` | 286 | 10 | 3 |
| `OperatorIntegerCompare` | 144 | 10 | 3 |
| `ConditionDynamicCampaignCurrentTurn` | 120 | 10 | 1 |
| `DescriptorSimultaneous` | 112 | 10 | 2 |
| `DescriptorModifieVariableInteger` | 98 | 8 | 4 |
| `ConditionIsPawnDestroyed` | 84 | 10 | 1 |
| `DescriptorDynamicCampaignSpawn` | 78 | 4 | 3 |
| `ConditionAnd` | 60 | 10 | 1 |
| `DescriptorWaitPlayerEndTurn` | 54 | 10 | 1 |
| `DynamicCampaignLockPurchasableBattleGroup` | 54 | 4 | 2 |
| `ConditionOr` | 52 | 10 | 1 |
| `DynamicCampaignSetVictoryOrDefeatForGivenAllegiance` | 50 | 10 | 2 |
| `ConditionNone` | 48 | 10 | 1 |
| `ConditionIsPawnInSector` | 46 | 8 | 2 |
| `ConditionIsPawnOnMap` | 38 | 6 | 1 |
| `DescriptorIfThenElse` | 36 | 12 | 3 |
| `VariableCamp` | 32 | 22 | 9 |
| `DescriptorStartCameraPath` | 32 | 6 | 11 |
| `VariableInteger` | 30 | 10 | 1 |
| `DescriptorActionLaunchBenchmark` | 28 | 2 | 3 |
| `DynamicCampaignChangeSectorObjectiveLabel` | 28 | 2 | 3 |
| `ConditionVariableInteger` | 26 | 4 | 2 |
| `DescriptorLaunchEffetMap` | 22 | 22 | 14 |
| `DescriptorWaitNbTurn` | 22 | 2 | 1 |
| `DescriptorActionLoadPreset` | 20 | 2 | 3 |
| `DescriptorCompetition` | 20 | 8 | 2 |
| `DescriptorLoadingDone` | 16 | 16 | 0 |
| `DescriptorPrint` | 16 | 6 | 2 |
| `WargameStrategicGameRules` | 10 | 10 | 4 |
| `DescriptorLaunchVideoFXByName` | 10 | 10 | 3 |
| `DescriptorActionBenchmarkCheckResult` | 8 | 2 | 6 |
| `DynamicCampaignAddPoliticalPoints` | 4 | 2 | 2 |
| `WargameTacticalGameRulesDefault` | 2 | 2 | 16 |
| `DescriptorLaunchOutGame` | 2 | 2 | 0 |
| `DescriptorActionEndBenchmark` | 2 | 2 | 2 |
| `DescriptorActionToggleAutoSettingLoadingScreen` | 2 | 2 | 1 |
| `OperatorIntegerEqual` | 2 | 2 | 2 |
| `DescriptorHudElementsVisibility` | 2 | 2 | 15 |
| `DescriptorIncrementeVariableInteger` | 2 | 2 | 2 |
| `DescriptorLaunchBriefing` | 2 | 2 | 9 |
| `DynamicCampaignPostEventPopup_WithLocalizedContent` | 2 | 2 | 12 |
| `DynamicCampaignCardDescriptor` | 2 | 2 | 6 |
| `DynamicCampaignDeckDescriptor` | 2 | 2 | 4 |
| `DescriptorDynamicCampaignManager` | 2 | 2 | 1 |
| `DescriptorWaitDuree` | 2 | 2 | 1 |

## `LDPosition`（822 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `GUID1` | 822 | int:822 | -1622201737; 396757634; -2057016196 |
| `GUID2` | 822 | int:822 | -566823601; 2118357312; 1813962309 |
| `GUID3` | 822 | int:822 | -1463244164; -1169749220; -1788329209 |
| `GUID4` | 822 | int:822 | -1007117368; 246098556; -302905296 |

## `DynamicCampaignDialogLine`（428 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Line` | 428 | int:428 | 692076278867060829; 816669212035034098; 940203585230007856 |

## `DynamicCampaignPostDialog`（418 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Action0` | 418 | None:272, ref/enum:146 | IR_23; IR_28; IR_33 |
| `Action1` | 418 | None:418 | None |
| `Allegiance` | 418 | ref/enum:418 | _enum_for_game_play.Allegiance.Otan; _enum_for_game_play.Allegiance.Pacte |
| `Button1Hint` | 418 | int:418 | 1009560722950644924; 379938199369855309; 662440377685012692 |
| `Button1Text` | 418 | int:418 | 88495478146768386; 1098391885273353660; 605392702059945427 |
| `Button2Hint` | 418 | int:418 | 698721329287169453; 207872469265251384; 918447396678242956 |
| `Button2Text` | 418 | int:418 | 382938622952565774; 145751747934919332; 842148834548317489 |
| `DialogLines` | 418 | list:418 | [IR_22]; [IR_27]; [IR_32] |
| `GrandPortrait` | 418 | str:418 | 'SKW_Superieur_bis'; 'SKW_Superieur'; 'SKW_Amiral_FR_bis' |
| `GrandPortraitGauche` | 418 | str:418 | 'SKW_LeninStatue'; 'SKW_Korean_Refugees'; 'SKW_VictoireMajeure' |
| `PetitPortrait` | 418 | str:418 | '' |

## `DescriptorSequential`（408 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `NbExecutions` | 408 | int:408 | 1; 9; -1 |
| `SubActions` | 408 | list:408 | [IR_2, IR_1]; [IR_26, IR_25, IR_24, IR_23, IR_22, I...; [IR_33, IR_32, IR_31, IR_30, IR_29, I... |

## `DescriptorWaitCondition`（370 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Condition` | 370 | ref/enum:370 | IR_9; IR_24; IR_29 |

## `DynamicCampaignUnlockPurchasableBattleGroup`（338 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Allegiance` | 338 | ref/enum:338 | _enum_for_game_play.Allegiance.Otan; _enum_for_game_play.Allegiance.Pacte |
| `BattleGroupName` | 338 | str:338 | 'SKW_USA_Mar4_TR'; 'SKW_USA_Heli1'; 'SKW_USA_Mar3_TR' |

## `CampDynSector`（322 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `GUID1` | 322 | int:322 | -1998602437; -975649012; -1279427867 |
| `GUID2` | 322 | int:322 | -934897335; -1761449394; -745428146 |
| `GUID3` | 322 | int:322 | -1322672521; -2002102262; -2112716678 |
| `GUID4` | 322 | int:322 | 1315896590; 383604663; -443344167 |

## `ConditionDynamicCampaignIsSectorControlledByAllegiance`（286 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Allegiance` | 286 | ref/enum:286 | _enum_for_game_play.Allegiance.Otan; _enum_for_game_play.Allegiance.Pacte |
| `SectorId` | 286 | int:286 | 0 |
| `Sectors` | 286 | list:286 | [GR_78, GR_79, GR_77, GR_80, GR_76, G...; [GR_78, GR_79, GR_77, GR_80, GR_76, G...; [GR_93, GR_120, GR_95] |

## `OperatorIntegerCompare`（144 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `OperatorType` | 144 | int:144 | 4; 0; 2 |
| `Value` | 144 | int:144 | 5; 0; 16 |
| `Variable` | 144 | None:118, ref/enum:26 | None; IR_16; IR_34 |

## `ConditionDynamicCampaignCurrentTurn`（120 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Operator` | 120 | ref/enum:120 | IR_10; IR_15; IR_19 |

## `DescriptorSimultaneous`（112 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `NbExecutions` | 112 | int:112 | 1 |
| `SubActions` | 112 | list:112 | [IR_95, IR_94]; [IR_98, IR_97]; [IR_100] |

## `DescriptorModifieVariableInteger`（98 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `ModificationType` | 98 | int:98 | 2; 1; 0 |
| `Value` | 98 | int:98 | 1; 0 |
| `Variable1` | 98 | ref/enum:98 | IR_15; IR_75; IR_93 |
| `Variable2` | 98 | None:96, ref/enum:2 | None; IR_154 |

## `ConditionIsPawnDestroyed`（84 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Pawn` | 84 | str:84 | 'SKW_USA_CV1'; 'SKW_USA_Avia9'; 'SKW_URSS_CV1' |

## `DescriptorDynamicCampaignSpawn`（78 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Allegiance` | 78 | ref/enum:78 | _enum_for_game_play.Allegiance.Pacte; _enum_for_game_play.Allegiance.Otan |
| `PawnName` | 78 | str:78 | 'SKW_URSS_Avia2'; 'SKW_URSS_Heli3'; 'SKW_URSS_Avia6' |
| `SectorName` | 78 | ref/enum:78 | GR_38; GR_107; GR_0 |

## `ConditionAnd`（60 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `SousConditions` | 60 | list:60 | [IR_86, IR_85, IR_84]; [IR_176, IR_175]; [IR_353, IR_64] |

## `DescriptorWaitPlayerEndTurn`（54 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Allegiance` | 54 | ref/enum:54 | leveldesignsolo_specific.dynamic_camp...; leveldesignsolo_specific.dynamic_camp...; leveldesignsolo_specific.dynamic_camp... |

## `DynamicCampaignLockPurchasableBattleGroup`（54 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Allegiance` | 54 | ref/enum:54 | _enum_for_game_play.Allegiance.Otan |
| `BattleGroupName` | 54 | str:54 | 'SKW_USA_Avia12'; 'SKW_USA_Avia11'; 'SKW_USA_Avia3' |

## `ConditionOr`（52 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `SousConditions` | 52 | list:52 | [IR_93, IR_92, IR_91]; [IR_120, IR_119, IR_118, IR_117]; [IR_130, IR_129, IR_128, IR_127] |

## `DynamicCampaignSetVictoryOrDefeatForGivenAllegiance`（50 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Allegiance` | 50 | ref/enum:50 | _enum_for_game_play.Allegiance.Otan; _enum_for_game_play.Allegiance.Pacte |
| `VictoryType` | 50 | ref/enum:50 | _enum_for_game_play.TModernWarfareVic...; _enum_for_game_play.TModernWarfareVic...; _enum_for_game_play.TModernWarfareVic... |

## `ConditionNone`（48 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `SousConditions` | 48 | list:48 | [IR_75]; [IR_141]; [IR_142] |

## `ConditionIsPawnInSector`（46 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Pawn` | 46 | str:46 | 'SKW_URSS_Mar1_TR'; 'SKW_URSS_Inf3'; 'SKW_ROK_Inf1' |
| `Sectors` | 46 | list:46 | [GR_117]; [GR_40]; [GR_11] |

## `ConditionIsPawnOnMap`（38 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Pawn` | 38 | str:38 | 'SKW_UK_InfHeli1'; 'SKW_USA_CV2'; 'SKW_UK_CV1' |

## `DescriptorIfThenElse`（36 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Condition` | 36 | ref/enum:36 | IR_49; IR_489; IR_42 |
| `EffetIfFalse` | 36 | ref/enum:34, None:2 | IR_55; IR_416; IR_555 |
| `EffetIfTrue` | 36 | ref/enum:32, None:4 | None; IR_554; IR_553 |

## `VariableCamp`（32 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Allegiance` | 32 | ref/enum:32 | _enum_for_game_play.Allegiance.LevelD...; _enum_for_game_play.Allegiance.Otan; _enum_for_game_play.Allegiance.LevelD... |
| `Alliance` | 32 | int:32 | 0; 1 |
| `LocalizedName` | 32 | None:32 | None |
| `Message` | 32 | str:32 | '' |
| `Nationalite` | 32 | ref/enum:32 | _enum_for_game_play.WargameNationalit...; _enum_for_game_play.WargameNationalit...; _enum_for_game_play.WargameNationalit... |
| `NiveauIA` | 32 | ref/enum:32 | _enum_for_game_play.NiveauIA.Player; _enum_for_game_play.NiveauIA.Scripted |
| `PartageCamion` | 32 | bool:32 | True; False |
| `PlayerNameChallenge` | 32 | bool:32 | False |
| `Profil` | 32 | ref/enum:32 | _enum_for_game_play.TProfils.ProfilSt...; _enum_for_game_play.TProfils.ProfilSt...; _enum_for_game_play.TProfils.ProfilSt... |

## `DescriptorStartCameraPath`（32 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `AccelerationActivated` | 32 | bool:32 | False |
| `Action` | 32 | None:32 | None |
| `BlackStrips` | 32 | bool:32 | False |
| `BlackStripsFadeWhenBegin` | 32 | bool:32 | False |
| `BlackStripsFadeWhenEnd` | 32 | bool:32 | False |
| `CameraPathName` | 32 | str:32 | 'start'; 'IntermediateWaterView'; 'CloseWaterView' |
| `DecelerationActivated` | 32 | bool:32 | False |
| `StartFromCurrentCameraPosition` | 32 | bool:32 | False |
| `StopAllUnitOfCampDuJoueur` | 32 | bool:32 | True |
| `SynchronizeEvents` | 32 | bool:32 | True |
| `TimeInSecond` | 32 | int:32 | 0 |

## `VariableInteger`（30 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Value` | 30 | int:30 | 9; 7; 5 |

## `DescriptorActionLaunchBenchmark`（28 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `BenchName` | 28 | str:28 | 'Bench_IntermediateWaterView'; 'Bench_CloseWaterView'; 'Bench_FarView' |
| `DurationOrEndCondition` | 28 | int:28 | 0 |
| `Groups` | 28 | str:28 | 'AutoConfig'; 'WithGeometryInstancing'; 'WithoutHardwareInstancing' |

## `DynamicCampaignChangeSectorObjectiveLabel`（28 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `NewPrimaryObjective` | 28 | str:28 | ''; 'SKW_OBJ_P3'; 'SKW_OBJ_P2' |
| `NewSecondaryObjective` | 28 | str:28 | ''; 'SKW_OBJ_S3'; 'SKW_OBJ_P1' |
| `Sector` | 28 | ref/enum:28 | GR_95; GR_93; GR_120 |

## `ConditionVariableInteger`（26 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Operator` | 26 | ref/enum:26 | IR_16; IR_86; IR_87 |
| `Variable` | 26 | ref/enum:26 | IR_15; IR_154 |

## `DescriptorLaunchEffetMap`（22 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `ActionKlassOverride` | 22 | str:22 | ''; 'DynamicCampaign' |
| `AllianceTokenName1` | 22 | str:22 | '' |
| `AllianceTokenName2` | 22 | str:22 | '' |
| `AllianceTokenName3` | 22 | str:22 | '' |
| `AllianceTokenName4` | 22 | str:22 | '' |
| `CampList` | 22 | list:22 | [IR_1]; [IR_3]; [IR_45] |
| `EffetMap` | 22 | ref/enum:18, None:4 | None; IR_4; IR_64 |
| `GameRules` | 22 | ref/enum:12, None:10 | None; IR_1 |
| `ManualLoadingDone` | 22 | bool:22 | False; True |
| `MapChapterPos` | 22 | None:22 | None |
| `OldTagList` | 22 | list:22 | [] |
| `PostInit` | 22 | list:22 | [IR_1]; [IR_3]; [IR_45, IR_49, IR_15] |
| `RelationsList` | 22 | list:22 | [] |
| `TagList` | 22 | list:22 | []; [GR_0, GR_1, GR_2, GR_3, GR_4, GR_5, ...; [GR_0, GR_1, GR_2, GR_3, GR_4, GR_5, ... |

## `DescriptorWaitNbTurn`（22 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `NbTurn` | 22 | int:22 | 23; 5; 1 |

## `DescriptorActionLoadPreset`（20 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `ActionIfLoadingFail` | 20 | None:18, ref/enum:2 | None; IR_59 |
| `PresetIndex` | 20 | int:20 | 18; 13; 12 |
| `PresetIndexVariable` | 20 | None:16, ref/enum:4 | None; IR_15 |

## `DescriptorCompetition`（20 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `NbExecutions` | 20 | int:20 | 1 |
| `SubActions` | 20 | list:20 | [IR_477, IR_476]; [IR_520, IR_55]; [IR_583, IR_552, IR_551] |

## `DescriptorLoadingDone`（16 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|

## `DescriptorPrint`（16 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Message` | 16 | str:16 | 'Aeroport Last : '; 'Aeroport : '; 'Tour IA : ' |
| `ObjectList` | 16 | list:16 | [IR_144]; [IR_154]; [IR_93] |

## `WargameStrategicGameRules`（10 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `EndGameEnabled_MaxTurn` | 10 | bool:10 | False |
| `EndGameEnabled_NoUnit` | 10 | bool:10 | False |
| `EndGameEnabled_PointLimit` | 10 | bool:10 | False |
| `EndGameEnabled_VictoryEvent` | 10 | bool:10 | True |

## `DescriptorLaunchVideoFXByName`（10 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `CutScene` | 10 | str:10 | '$/CutSceneVideos/video_2KW'; '$/CutSceneVideos/video_cn'; '$/CutSceneVideos/video_cj' |
| `FullScreen` | 10 | bool:10 | True |
| `IsInBriefing` | 10 | bool:10 | False |

## `DescriptorActionBenchmarkCheckResult`（8 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `ActionIfFirstIsBetter` | 8 | ref/enum:6, None:2 | IR_18; IR_20; IR_51 |
| `ActionIfSecondIsBetter` | 8 | ref/enum:8 | IR_17; IR_19; IR_50 |
| `Bias1` | 8 | float:4, int:4 | 0.93; 1; 1.07 |
| `DoGroupAverage` | 8 | bool:8 | True |
| `Name1` | 8 | str:8 | 'WithoutHardwareInstancing'; 'WithHardwareInstancing'; 'AutoConfig' |
| `Name2` | 8 | str:8 | 'WithGeometryInstancing'; 'WithoutHardwareInstancing'; 'MinFrameRate' |

## `DynamicCampaignAddPoliticalPoints`（4 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Allegiance` | 4 | ref/enum:4 | _enum_for_game_play.Allegiance.Otan |
| `NbPoints` | 4 | int:4 | 50; 5 |

## `WargameTacticalGameRulesDefault`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `AllianceMode` | 2 | bool:2 | True |
| `AltitudeCamera` | 2 | int:2 | 1 |
| `AzimutCamera` | 2 | int:2 | 0 |
| `DisableCapture` | 2 | bool:2 | False |
| `DisableCriticFromHit` | 2 | bool:2 | False |
| `DisableCriticFromTerrain` | 2 | bool:2 | False |
| `DisableDeroute` | 2 | bool:2 | False |
| `DureeCamera` | 2 | int:2 | 0 |
| `Fow` | 2 | int:2 | 1 |
| `InitialGamePhase` | 2 | ref/enum:2 | _enum_for_game_play.GamePhase.NotInit...; _enum_for_game_play.GamePhase.NotInit... |
| `InitialMoneyPerAlliance` | 2 | int:2 | 2000 |
| `IsMapMulti` | 2 | bool:2 | False |
| `ModeFixedRandomSeed` | 2 | bool:2 | True |
| `PointToCountType` | 2 | ref/enum:2 | _enum_for_game_play.ModernWarfareEndG...; _enum_for_game_play.ModernWarfareEndG... |
| `SiteCamera` | 2 | int:2 | 0 |
| `TeleportCameraHQ` | 2 | bool:2 | False |

## `DescriptorLaunchOutGame`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|

## `DescriptorActionEndBenchmark`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Rollback` | 2 | bool:2 | False |
| `SaveConfig` | 2 | bool:2 | True |

## `DescriptorActionToggleAutoSettingLoadingScreen`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `EnableAutoSettingLoadingScreen` | 2 | bool:2 | False |

## `OperatorIntegerEqual`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Value` | 2 | int:2 | 9 |
| `Variable` | 2 | None:2 | None |

## `DescriptorHudElementsVisibility`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `AlertMessages` | 2 | bool:2 | False |
| `BluffMenu` | 2 | bool:2 | False |
| `BuildMenu` | 2 | bool:2 | False |
| `Devises` | 2 | bool:2 | False |
| `EtiquettesJoueurs` | 2 | bool:2 | False |
| `FastStrike` | 2 | bool:2 | False |
| `Highlight` | 2 | bool:2 | False |
| `PadInfos` | 2 | bool:2 | False |
| `RuseZones` | 2 | bool:2 | False |
| `Score` | 2 | bool:2 | False |
| `ScoreAdverse` | 2 | bool:2 | False |
| `Selection` | 2 | bool:2 | False |
| `SituationAwareness` | 2 | bool:2 | False |
| `TimeRemaining` | 2 | bool:2 | False |
| `UnitHints` | 2 | bool:2 | False |

## `DescriptorIncrementeVariableInteger`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Value` | 2 | int:2 | 1 |
| `Variable` | 2 | ref/enum:2 | IR_15 |

## `DescriptorLaunchBriefing`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Actions` | 2 | ref/enum:2 | IR_63 |
| `ActionsClean` | 2 | None:2 | None |
| `BlackStrips` | 2 | bool:2 | False |
| `BlackStripsFadeWhenBegin` | 2 | bool:2 | False |
| `BlackStripsFadeWhenEnd` | 2 | bool:2 | False |
| `BlackStripsSoundMode` | 2 | bool:2 | True |
| `HideActive` | 2 | bool:2 | True |
| `StopAllUnitOfCampDuJoueur` | 2 | bool:2 | True |
| `VisibleUnits` | 2 | list:2 | [] |

## `DynamicCampaignPostEventPopup_WithLocalizedContent`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Action0` | 2 | None:2 | None |
| `Action1` | 2 | None:2 | None |
| `Allegiance` | 2 | ref/enum:2 | _enum_for_game_play.Allegiance.Otan |
| `Button1Hint` | 2 | int:2 | 163093785981142107 |
| `Button1Text` | 2 | int:2 | 333411699403203528 |
| `Button2Hint` | 2 | int:2 | 377382977114847659 |
| `Button2Text` | 2 | int:2 | 501383683445076302 |
| `Image` | 2 | str:2 | '' |
| `MainText` | 2 | int:2 | 539262563505794352 |
| `SecondaryText` | 2 | int:2 | 708808104859521159 |
| `Title` | 2 | int:2 | 770070061071715658 |
| `TypeModale` | 2 | ref/enum:2 | _enum_for_game_play.StrategicEventPop...; _enum_for_game_play.StrategicEventPop... |

## `DynamicCampaignCardDescriptor`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Action` | 2 | ref/enum:2 | IR_1 |
| `Active` | 2 | bool:2 | True |
| `CardCount` | 2 | int:2 | 1 |
| `Condition` | 2 | None:2 | None |
| `PickCount` | 2 | int:2 | 1 |
| `Scenarios` | 2 | list:2 | [] |

## `DynamicCampaignDeckDescriptor`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Active` | 2 | bool:2 | True |
| `Cards` | 2 | list:2 | [IR_3] |
| `NBCarteAPiocher` | 2 | int:2 | 1 |
| `NameForWeakReference` | 2 | str:2 | 'deck_debug' |

## `DescriptorDynamicCampaignManager`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Decks` | 2 | list:2 | [IR_4] |

## `DescriptorWaitDuree`（2 个实例）

| 参数 | 出现次数 | 值类型 | 样例 |
|---|---|---|---|
| `Duree` | 2 | float:2 | 0.2 |
