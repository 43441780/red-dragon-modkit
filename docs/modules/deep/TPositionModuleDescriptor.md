# TPositionModuleDescriptor · 位置模块表（深度档案）

> 状态 **needs_test**（结构 / 计数 / 引用已闭合；字段运行时语义多为推测） · 置信度 **确定**（结构），语义见 §6、§10  
> 数据基准：`data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象），全部计数为本次回库重算；标本 `Unit_T34_85M #19914`。  
> 机器可读版：[TPositionModuleDescriptor.json](../../../data/modules/deep/TPositionModuleDescriptor.json) · 作者 deep-position · 2026-12-21  
> 关联深档：[TModuleSelector](TModuleSelector.md)（P11 与 selector 机制）· [TMouvementHandlerAirplaneDescriptor](TMouvementHandlerAirplaneDescriptor.md)（高度对照）· [TCompanyUnitModuleDescriptor](TCompanyUnitModuleDescriptor.md)（指挥单位集合）

## 0. 速查卡

| 项 | 值 |
|---|---|
| 实例数 / 声明属性 | **61 / 15**；`0` 个 List/子模块，只有 2 个 ObjectReference 字段 |
| 谁引用它（447 条入边） | `TUniteDescriptor.Modules["Position"]` **411** · `TModuleSelector.Default` **24** · `TModuleSelectorFilter.Descriptor` **11**（被 24 个 selector 共用） · `TUniteDescriptorBarycentre.Modules["Position"]` **1** |
| 它引用谁（85 条出边） | `GfxDescriptorPorteur` **58 条 → 4 个目标** · `CameraFollower` **27 条 → 8 个目标**；无其它 |
| 60 / 61 被引用 | 未用者只有 `#125789`（top-level、`_ShortDatabaseName="PositionModuleDescriptor"`、4 属性、0 入边，旧模板） |
| 61 = | 24 个 selector Default + 11 个 P11=1 覆盖件 + 25 个直挂件（给 412 个实体） + 1 未用模板；四组互不相交 |
| selector 覆盖 | 24 个 selector **全为 PositionController**，每个 `Selection` 只有 1 个 `ParamId=11/ParamValue=1` filter + 1 个 `Default`；合计服务 **2,204 个 TUniteAuSolDescriptor（全部）** |
| 直挂覆盖 | 328 普通导弹（`#102866`）+ 32 反舰导弹（`#103418`）+ 23 FOB（`#34306`）+ 10 火 + 15 烟 + 2 假目标 + 1 VictoryPoint + 1 UnitBarycentre = **412** 个实体 |
| 最常见改法 | `Radius`（520/7 raw = 1 m）、`LowAltitudeFlyingAltitude` / `NearGroundFlyingAltitude`（主要给飞机 / 直升机）、`CameraFollower`、`InGeoDb` / `AddToHexagonMap` |
| 最大共享 | `#34664` → 228 家；`#47498` → 384 家；filter `#34635` → 4 个 selector / 384 家；24 个 selector 合计 2,204 家 |

## 1. 它是什么

`TPositionModuleDescriptor` 是单位 `Modules["Position"]` 槽的“位置模块描述符”。它在引擎里同时承担七类职责，不能只当“半径”：

1. **占位 / 覆盖半径** —— `Radius`。普通单位像“身体占地半径”，火 / 烟单位则是效果覆盖半径（25/25 等于 `TFireModuleDescriptor` / `TSmokeModuleDescriptor.Radius`）。
2. **扫描点** —— `RelativeScanningPosition`：x=y=0，地面/飞机/导弹一律 z=520（7 m），舰船 z=1560（21 m）；同名同值字段也出现在 `TLinkToDistrictModuleDescriptor #59208`（372 个步兵公司的 District 链接）。
3. **空间登记** —— `InGeoDb`（GeoDB / 目标候选空间索引）与 `AddToHexagonMap`（六边形占用图）。
4. **指挥占区** —— `MustUpdateZoneIndice`：只出现在 6 个 Position（服务 163 个指挥变体单位），与 163 个 `IsCommandementUnit=True` 的指挥公司 100% 名称对应。
5. **表现 / 相机** —— `GfxDescriptorPorteur`（地面载体 / 贴地标记）+ `PorteurMustBeVisible`，以及 `CameraFollower`（跟拍相机；目标类另有 `MinAltitudeWhileMovingTowardTarget`）。
6. **飞行高度** —— `LowAltitudeFlyingAltitude`（固定翼与直升机的默认/低空高度；固定翼 278/279 等于 handler 的 `FlyingAltitude`）与 `NearGroundFlyingAltitude`（直升机下降后的高度）。
7. **分派 / 特例** —— `ControllerName`（4 种控制器）、`HasNearlyNullBBox`（仅 2 个假目标）、`_ShortDatabaseName`（仅旧模板 `#125789`）。

**T-34 的 `Position` 链**（0-based `Modules[4]`，1-based 第 5 条）：

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└─ Modules["Position"] → TModuleSelector #21125
   ├─ ControllerName = "PositionController"
   ├─ Selection = [ TModuleSelectorFilter #34635 ]
   │                 ├─ Condition = #47302 (ParamId=11, ParamValue=1)
   │                 └─ Descriptor → TPositionModuleDescriptor #47498   ← P11=1 覆盖件（6 属性）
   └─ Default → TPositionModuleDescriptor #34664                         ← 主件（9 属性）
        InGeoDb=True · ClampInWorld=True · GfxDescriptorPorteur=#18536
        Radius=780.0 (10.5 m) · AddToHexagonMap=True · PorteurMustBeVisible=True
        RelativeScanningPosition=(0,0,520) · CameraFollower=#47514 (HeavyTank, MinAlt 4300)
```

- `#47498`（P11=1）只保留 `ControllerName` / `ClampInWorld` / `GfxDescriptorPorteur` / `Radius` / `PorteurMustBeVisible` / `RelativeScanningPosition`；**缺 `InGeoDb`、`AddToHexagonMap`、`CameraFollower`**。
- 核对：**`#34666` 不是 Position 描述符**——它是 `TTimelyReceiverFactoryCarrier`（`DepictionTemplate=#47516`）；T-34 的 P11=1 覆盖件是 `#47498`。
- `#21125` 被 228 家引用；`#34635` 被 4 个 selector（`#21096/#21125/#21470/#22605`，96+228+30+30=384 家）共用；覆盖 `#47498` 服务这 384 家。

## 2. 全量核对：61 个实例、15 个声明属性

由 `data/ndf/everything.ndfbin` 全库递归重算：

- **61 个 TPositionModuleDescriptor**，15 个声明属性（PROP id：554 `ControllerName`、555 `InGeoDb`、556 `ClampInWorld`、557 `GfxDescriptorPorteur`、558 `Radius`、559 `AddToHexagonMap`、560 `PorteurMustBeVisible`、561 `RelativeScanningPosition`、586 `CameraFollower`、649 `MustUpdateZoneIndice`、679 `LowAltitudeFlyingAltitude`、680 `NearGroundFlyingAltitude`、703 `ClampOutMap`、1618 `HasNearlyNullBBox`、1992 `_ShortDatabaseName`）。
- **入边 447 条**：`TUniteDescriptor.Modules["Position"]` 411（411 个不同实体）+ `TModuleSelector.Default` 24（24 个 selector）+ `TModuleSelectorFilter.Descriptor` 11（11 个 filter 对象；每个 filter 1 条，共被 24 个 selector 引用）+ `TUniteDescriptorBarycentre.Modules["Position"]` 1（`UnitBarycentre #114238` 的 `#114240`）。无其它路径。
- **出边 85 条**：`GfxDescriptorPorteur` 58 条 → 4 个目标；`CameraFollower` 27 条 → 8 个目标。其余 13 个声明属性全是标量。
- **60 / 61 被引用**；唯一未用 `#125789`（`top=true`、0 入边、`_ShortDatabaseName="PositionModuleDescriptor"`、只写了 `ControllerName=PositionController` / `InGeoDb=True` / `PorteurMustBeVisible=True` / `_ShortDatabaseName` 4 个属性）——旧模板/残留，别当 donor。
- 61 = **24** selector Default + **11** P11=1 覆盖 + **25** 直挂 + **1** 未用；四组互不相交（24+11+25=60）。
- 被覆盖的实体合计 **2,616**：2,204 个 `TUniteAuSolDescriptor`（经 selector）+ 412 个直挂实体（411 个 `TUniteDescriptor` + 1 个 `TUniteDescriptorBarycentre`）。
- 所有 Bool 字段只有 **True 或缺失**，**全库没有一个显式 False**。Unset ≠ False（Toolkit `values-and-ownership.md` 明说 fallback 取决于字段）。

### 2.1 逐字段填充（15/15）

| 属性 | 类型 | 填充 | 取值 / 分布 |
|---|---|---:|---|
| `ControllerName` | TableString | 61/61 | PositionController 42、SmokePositionController 10、FirePositionController 8、VictoryPositionController 1 |
| `InGeoDb` | Bool | 29/61 | 29 True / 32 缺省；全为 24 Default + 反舰 #103418 + FOB #34306 + 2 假目标 + 未用 #125789 |
| `ClampInWorld` | Bool | 41/61 | 41 True / 20 缺省；19 非固定翼 Default + 6 非固定翼覆盖 + FOB + 15 火烟 |
| `GfxDescriptorPorteur` | ObjectRef → `TGfxDescriptorPorteur` | 58/61 | #18536×35、#18537×17、#113586×4、#18535×2；缺 #114268/#115190/#125789 |
| `Radius` | Float32 | 58/61 | 16 个数值档（见 §6.1）；缺 #114240/#114268/#125789 |
| `AddToHexagonMap` | Bool | 25/61 | 25 True = 24 Default + FOB #34306；36 缺省 |
| `PorteurMustBeVisible` | Bool | 58/61 | 58 True / 3 缺省（#114268/#115173/#115179） |
| `RelativeScanningPosition` | Vector | 40/61 | 38×(0,0,520)、2×(0,0,1560)（#43389/#43423 舰船）；21 缺省 |
| `CameraFollower` | ObjectRef → `TGfxDescriptorCameraFollower` | 27/61 | 24 Default + #102866 + #103418 + #115170；8 个目标（见 §6.6） |
| `MustUpdateZoneIndice` | Bool | 6/61 | True = #34539/#34910/#34965/#36053/#43423/#43939；55 缺省 |
| `LowAltitudeFlyingAltitude` | Float32 | 15/61 | 7800×5、26000×2、39000×2、52000×2、65000×2、78000×2 |
| `NearGroundFlyingAltitude` | Float32 | 5/61 | 1040×3、650×2 |
| `ClampOutMap` | Bool | 12/61 | 5 固定翼 Default + 5 固定翼覆盖 + 2 导弹；49 缺省 |
| `HasNearlyNullBBox` | Bool | 2/61 | #114265、#115170；59 缺省 |
| `_ShortDatabaseName` | TableString | 1/61 | #125789 = "PositionModuleDescriptor" |

## 3. selector 层：24 条链、24 个 Default、11 个 P11=1 覆盖

24 个 Position selector **全部** `ControllerName="PositionController"`、`Selection` 只有 1 个 `ParamEquals_Integer(ParamId=11, ParamValue=1)` filter（共享 condition `#47302`）、有 `Default`；**没有 Position selector 用 P11=2**。24 个 selector 对应 24 个不同 Default，全部被使用；合计 **2,204 条** `Modules["Position"]` 引用，等于全部 `TUniteAuSolDescriptor`。

| selector | Default | filter → 覆盖 | 单位数 | Radius | Low / Near | Camera | MUZI | 示例（前 2） |
|---:|---:|---|---:|---:|---|---|:---:|---|
| 20862 | 34414 | 34413→47325 | 238 | 520 | — | HeavyVehicle 47326 | | Unit_152mm_SpGH_Dana, Unit_2K12_Kub |
| 20918 | 34465 | 34413→47325 | 79 | 520 | — | LightTank 47377 | | Unit_2S15_Norov, Unit_ASLAV25_FSV_ANZ |
| 20993 | 34539 | 34538→47429 | 23 | 130 | — | Infantry 47430 | ✅ | Unit_2eme_REP, Unit_ANZ_CMD_Squad |
| 21010 | 34553 | 34538→47429 | 349 | 130 | — | Infantry 47430 | | Unit_2eme_REP_FAMAS, Unit_75_Highlanders |
| 21087 | 34627 | 34626→47492 | 182 | 390 | — | HeavyVehicle 47326 | | Unit_AML_60_20_Serval, Unit_AMX_10_RC |
| 21096 | 34636 | 34635→47498 | 96 | 780 | — | HeavyVehicle 47326 | | Unit_AMOS_SWE, Unit_AMX13_FL12_NL |
| **21125** | **34664** | **34635→47498** | **228** | **780** | — | **HeavyTank 47514** | | **Unit_T34_85M 等** |
| 21134 | 34673 | 34626→47492 | 281 | 390 | — | LightTank 47377 | | Unit_AMX13_VTT, Unit_AMX_10_P |
| 21176 | 34715 | 34626→47492 | 11 | 390 | — | HeavyTank 47514 | | Unit_AMX_10_RC_Surblindage |
| 21394 | 34910 | 34626→47492 | 71 | 390 | — | HeavyVehicle 47326 | ✅ | Unit_AR76_CMD_ITA, Unit_Achzarit_Pikud |
| 21449 | 34965 | 34413→47325 | 12 | 520 | — | HeavyVehicle 47326 | ✅ | Unit_ASLAV_C, Unit_AVGP_Grizzly_HQ |
| 21470 | 34986 | 34635→47498 | 30 | 780 | — | LightTank 47377 | | Unit_ASU_85, Unit_ASU_85M |
| 21761 | 35261 | 34413→47325 | 1 | 520 | — | HeavyTank 47514 | | Unit_BMP1_obr_685 |
| 22605 | 36053 | 34635→47498 | 30 | 780 | — | HeavyVehicle 47326 | ✅ | Unit_CMD_AMX30B, Unit_CMD_Centurion_5_2 |
| 30484 | 43389 | 34413→47325 | 21 | 520 | — | LightTank 47377 | | 舰船（scan z=1560） |
| 30520 | 43423 | 34413→47325 | 11 | 520 | — | LightTank 47377 | ✅ | 指挥舰（scan z=1560） |
| 30795 | 43696 | 43695→55616 | 244 | 1560 | 7800 / 1040 | Helicopter 55617 | | 直升机 |
| 30866 | 43765 | 43764→55659 | 2 | 1560 | 7800 / 650 | Helicopter 55617 | | Unit_AB206_ITA, Unit_Hkp_6A |
| 31042 | 43939 | 43695→55616 | 16 | 1560 | 7800 / 1040 | Helicopter 55617 | ✅ | 指挥直升机 |
| 32297 | 45194 | 45193→56835 | 63 | 1560 | 26000 | Airplane 56836 | | Unit_A10_Thunderbolt_II, Unit_A4M_Skyhawk_II |
| 32316 | 45212 | 45211→56848 | 36 | 1560 | 39000 | Airplane 56836 | | Unit_A37B_ROK, Unit_A4_Skyhawk_II |
| 32327 | 45224 | 45223→56858 | 77 | 1560 | 52000 | Airplane 56836 | | Unit_A4K_Kahu_ANZ, Unit_A4K_Skyhawk_ANZ |
| 32352 | 45250 | 45249→56880 | 95 | 1560 | 65000 | Airplane 56836 | | Unit_A4N_Ayit, Unit_Avia_S105 |
| 32449 | 45348 | 45347→56969 | 8 | 1560 | 78000 | Airplane 56836 | | Unit_Avia_28, Unit_F117_Nighthawk |

> 24 行合计 = 2,204。`Low / Near` 列是固定翼与直升机的 `LowAltitudeFlyingAltitude`；`NearGroundFlyingAltitude` 只出现在后 5 行直升机族。第 15–16 行两台舰船的位置有 `ClampInWorld=True`、`RelativeScanningPosition.z=1560`，其余字段与普通 520 档相同。

### 3.1 覆盖件与共享 filter（11 个）

| filter | 覆盖件 | 使用它的 selector | 单位数 | 覆盖件 Radius / Low / Near |
|---:|---:|---|---:|---|
| 34413 | 47325 | 20862, 20918, 21449, 21761, 30484, 30520 | 362 | 520 / — / — |
| 34538 | 47429 | 20993, 21010 | 372 | 130 / — / — |
| 34626 | 47492 | 21087, 21134, 21176, 21394 | 545 | 390 / — / — |
| **34635** | **47498** | 21096, 21125, 21470, 22605 | **384** | 780 / — / — |
| 43695 | 55616 | 30795, 31042 | 260 | 1560 / 7800 / 1040 |
| 43764 | 55659 | 30866 | 2 | 1560 / 7800 / 650 |
| 45193 | 56835 | 32297 | 63 | 1560 / 26000 / — |
| 45211 | 56848 | 32316 | 36 | 1560 / 39000 / — |
| 45223 | 56858 | 32327 | 77 | 1560 / 52000 / — |
| 45249 | 56880 | 32352 | 95 | 1560 / 65000 / — |
| 45347 | 56969 | 32449 | 8 | 1560 / 78000 / — |

**24 条链全都有 Default + 覆盖**。11 个覆盖件（24 条链）共同缺 `InGeoDb`、`AddToHexagonMap`、`CameraFollower`；全部 11 个覆盖件也都无 `MustUpdateZoneIndice`（其中 6 个指挥 selector 的 Default 本来有）。它们都保留 `Radius`、`RelativeScanningPosition`、`GfxDescriptorPorteur`、`PorteurMustBeVisible`、`ClampInWorld`（固定翼除外）和高度字段（有该字段的 7 个链）。P11=1 覆盖件是“完整描述符”，**不是增量**：缺的字段就是没有，不会回落到 Default。

## 4. 直挂层：25 个件、412 个实体

直挂件通过 `TUniteDescriptor.Modules["Position"]`（411 家）和 `TUniteDescriptorBarycentre.Modules["Position"]`（1 家）直接引用。按类别：

| 类别 | Position | 实体数 | 关键值 | 备注 |
|---|---:|---:|---|---|
| 普通导弹 | 102866 | 328 | Radius 130；scan (0,0,520)；ClampOutMap=True；Camera 108482；无 InGeoDb / Add | 328 家共享一个件（最大的单个共享） |
| 反舰导弹 | 103418 | 32 | 同普通导弹 + **InGeoDb=True**；无 AddToHexagonMap | 都有 flag57/109 + Damage（WEAPON_TARGET_SYSTEM.md） |
| FOB | 34306 | 23 | Radius 13000（175 m）；scan 520；InGeoDb=True；AddToHexagonMap=True；ClampInWorld=True；Gfx 18535 | 无 CameraFollower |
| 火（8 个件） | 47337, 103451, 103996, 106741, 113271, 113285, 115173, 115190 | 10 | FirePositionController；Radius 1300–15600（17.5–210 m）；无 scan / InGeoDb / Add / 高度 | 除 115190 外都有 Gfx（18536 或 113586） |
| 烟（10 个件） | 81206, 102851, 102915, 102934, 103192, 103209, 103614, 111782, 113380, 115179 | 15 | SmokePositionController；Radius 260–13000（3.5–175 m）；无 scan / InGeoDb / Add / 高度 | 都有 Gfx；仅 115173/115179 缺 PorteurMustBeVisible |
| 假目标 | 114265, 115170 | 1 + 1 | Radius 1300；scan 520；InGeoDb=True；**HasNearlyNullBBox=True**；Gfx 113586 | 只有 5 个模块、无模型/伤害；115170 多一个 Camera 114646 |
| VictoryPoint | 114268 | 1 | 只有 ControllerName=VictoryPositionController 一个属性 | 无 Radius / Gfx / scan / 任何 Bool |
| UnitBarycentre | 114240 | 1 | 只有 ControllerName / Gfx 18535 / PorteurMustBeVisible 三个属性 | 无 Radius / scan / InGeoDb / 相机 |
| 未用模板 | 125789 | 0 | ControllerName / InGeoDb=True / PorteurMustBeVisible=True / `_ShortDatabaseName` | top-level，0 入边 |

- `FirePositionController` / `SmokePositionController` / `VictoryPositionController` **只在直挂件里出现**；原版没有任何 selector 包装它们。24 个 Position selector 的 controller 全是 `PositionController`。
- 25 个火/烟单位的 `Position.Radius` 与 `TFireModuleDescriptor.Radius` / `TSmokeModuleDescriptor.Radius` **25/25 完全相等**（例：`Smoke_Fumi152mm #94132` 的 Position `#102851` Radius 9100 = SmokeModule `#102852` Radius 9100；`Fire_Napalm #95915` 的 Position `#103996` Radius 13000 = FireModule `#103997` Radius 13000）。

## 5. archetype 速查（按 selector 的 2,204 家）

| 族 | 单位数 | 使用 selector | Radius（raw / m） | LowAltitude | CameraFollower 类型 | MUZI |
|---|---:|---|---:|---|---|:---:|
| 普通步兵 | 349 | 21010 | 130 / 1.75 | — | Infantry 47430 | |
| 指挥步兵 | 23 | 20993 | 130 / 1.75 | — | Infantry 47430 | ✅ |
| 车辆 390 档 | 545 | 21087, 21134, 21176, 21394 | 390 / 5.25 | — | HeavyVehicle / LightTank / HeavyTank | 21394 ✅ |
| 车辆 520 档 | 330 | 20862, 20918, 21449, 21761 | 520 / 7 | — | HeavyVehicle / LightTank / HeavyTank | 21449 ✅ |
| 舰船 520 档 | 32 | 30484, 30520 | 520 / 7（scan z=1560） | — | LightTank 47377 | 30520 ✅ |
| 重装甲 780 档 | 384 | 21096, 21125, 21470, 22605 | 780 / 10.5 | — | HeavyVehicle / LightTank / HeavyTank | 22605 ✅ |
| 直升机 | 262 | 30795(244), 30866(2), 31042(16) | 1560 / 21 | 7800 / 105 m；Near 1040(14 m) 或 650(8.75 m) | Helicopter 55617 | 31042 ✅ |
| 固定翼 | 279 | 32297(63), 32316(36), 32327(77), 32352(95), 32449(8) | 1560 / 21 | 26000/39000/52000/65000/78000 | Airplane 56836 | |

合计 349+23+545+330+32+384+262+279 = **2,204**。`Radius` 用 520/7 raw=1 m 换算（即 ÷74.2857），所有档位都落在整/半米。MUZI 只在 6 个 selector 的默认件上（163 家指挥变体）：23+71+12+30+11+16=163。

## 6. 逐字段语义与证据

### 6.1 `Radius` —— 占位 / 覆盖半径（普通单位语义未实测）

- 58/61 有值；3 个缺省（#114240 质心、#114268 胜利点、#125789）。**16 个数值档**（括号为 520/7 换算的米）：

| raw | m | 实例数 | 典型 |
|---:|---:|---:|---|
| 130 | 1.75 | 5 | 步兵（#34539/#34553/#47429）、两枚导弹 |
| 260 | 3.5 | 1 | Smoke_FumiTest1 #113380 |
| 390 | 5.25 | 5 | 轻车档（#34627/#34673/#34715/#34910 / 覆盖 #47492） |
| 520 | 7 | 7 | 中车 / 舰船（#34414/#34465/#34965/#35261/#43389/#43423 / 覆盖 #47325） |
| 780 | 10.5 | 5 | 重装甲（#34636/#34664/#34986/#36053 / 覆盖 #47498） |
| 1300 | 17.5 | 4 | 火/烟测试、两个假目标 |
| 1560 | 21 | 15 | 全部固定翼 + 直升机（5+5+3+2） |
| 2600 | 35 | 4 | Fire_Incendie、Smoke_Fumi…、火/烟测试 |
| 3900 | 52.5 | 1 | Smoke_Fumi60mm #103192 |
| 5200 | 70 | 2 | Smoke_Fumi… #103614、Fire_FireTest3 #113285 |
| 6500 | 87.5 | 1 | Smoke_Fumi105mm #103209 |
| 7800 | 105 | 2 | Smoke_Fumi120mm #102915、Fire_NapalmBuratino #103451 |
| 9100 | 122.5 | 1 | Smoke_Fumi152mm #102851 |
| 10400 | 140 | 1 | Smoke_FumiNapalmlourd #111782 |
| 13000 | 175 | 3 | FOB #34306、Smoke_Fumi203mm #102934、Fire_Napalm #103996 |
| 15600 | 210 | 1 | Fire_NapalmLourd #106741 |

- **确定的语义**：火 / 烟对象的 `Position.Radius` 等于效果模块 `Radius`（25/25）；`Smoke_Fumi152mm` 9100、`Fire_Napalm` 13000 等经逐一核对。**推测**：普通单位里是真实“占位/碰撞/部署/选中”半径，旧浅档说“占位 / 碰撞 / 部署半径”，但没实测（TP-T2）。
- 换算用 520/7（=74.2857）与 Toolkit `values-and-ownership.md` 的 converted distance 一致；所有值都得到整/半米，是数据层面的强支持。

### 6.2 `RelativeScanningPosition` —— 扫描点，不是高度

- 40/61：24 Default + 11 覆盖 + 2 导弹（#102866/#103418）+ 2 假目标（#114265/#115170）+ FOB #34306；21 缺省。
- 只有 3 种取值：`(0,0,520)` ×38、`(0,0,1560)` ×2（#43389/#43423 舰船 Default）、缺省。
- 同名字段只有另一个类声明：`TLinkToDistrictModuleDescriptor` 唯一实例 `#59208`（372 个步兵公司的 `LinkToDistrict`）也是 `(0,0,520)`——强烈提示它是“扫描/区域查询用的相对高度点”。**不是**飞行高度：固定翼/直升机也一律 520，而它们的飞行高度在 Low/Near 字段。语义（视线？目标扫描？遮挡？）未测（TP-T10）。
- 旧叠加选项：rd_mod 的 `loitering/build_data.py:78` 把克隆件设为 `(0,0,0)`，没解释原因。

### 6.3 `InGeoDb` 与 `AddToHexagonMap` —— 两种“登记”

| | `InGeoDb` | `AddToHexagonMap` |
|---|---|---|
| 填充 | 29 True / 32 缺省 | 25 True / 36 缺省 |
| True 集合 | 24 Default + 反舰 #103418 + FOB #34306 + 假目标 #114265/#115170 + 未用 #125789 | 24 Default + FOB #34306（正好少那 4 个额外件） |
| 覆盖件 | 全部 11 缺省 | 全部 11 缺省 |
| 普通导弹 #102866 | 缺省 | 缺省 |
| 反舰导弹 #103418 | **True** | 缺省 |
| 证据 | WEAPON_TARGET_SYSTEM.md：32 个反舰弹（flag57/109 + Position.InGeoDb=True + Damage）与 328 普通导弹的反差；InGeoDb 开空间索引，自动搜寻要有目标候选 | RTTI 有 `THexagonMapOccupancyController` / `THexagonMapConfig`；rd_mod 关闭 InGeoDb+AddToHexagonMap 后做投射物回归（作者归因）；数据上 = 正常单位 Default + FOB |

- `WEAPON_TARGET_SYSTEM.md:64-69`：**InGeoDb**：反舰弹开启空间索引；普通导弹没有开启。原生自动搜寻不能只靠“逻辑上能打它”的返回值，还要能取得目标候选。仅仅打开 InGeoDb 不是可拦截的充分条件：还要 flag57/109、Damage、装甲等（该文 §“目标方”表）。
- rd_mod `DATALINK.md:48-53` + `logs/2026-12-10-datalink-revision.md:56-59`：投射物不应注册进普通单位持久空间索引，关闭其 Position 的 `InGeoDb`/`AddToHexagonMap` 后不再出现退出清理崩溃（**作者归因**，不是严格因果实验）。
- **猜测**：`InGeoDb` 是“可被空间查询/目标搜索看到”，`AddToHexagonMap` 是“占六边形格/占用图/寻路”。两者在原版 24 个 Default + FOB 上总同时 True，只有反舰导弹是“仅 InGeoDb”的样本。

### 6.4 `MustUpdateZoneIndice` —— 163 个指挥变体的开关（强相关）

- True 的 6 个 Position 与它们的 selector、单位数：

| Position | selector | 指挥族 | 单位数 |
|---:|---:|---|---:|
| 34539 | 20993 | 指挥步兵（MT=1） | 23 |
| 34910 | 21394 | 指挥轮/履带车 | 71 |
| 34965 | 21449 | 指挥轮/履带车 | 12 |
| 36053 | 22605 | 指挥坦克 | 30 |
| 43423 | 30520 | 指挥舰 | 11 |
| 43939 | 31042 | 指挥直升机 | 16 |
| | | **合计** | **163** |

- **集合相等**：这 163 家恰好就是 163 个指挥变体 `TUniteAuSolDescriptor`，且与 163 个 `TWargameLabelModuleDescriptor.IsCommandementUnit=True` 的指挥公司按 `Company_X ↔ Unit_X` 名称 **163/163** 匹配；其余 2,041 个 `TUniteAuSolDescriptor` 全不设。`TCompanyUnitModuleDescriptor.md:278-279` 亦记：IsCommandementUnit 163 ↔ 单位 CommandManager 163。
- 11 个 P11=1 覆盖件全部无此字段（包括 6 个指挥链的覆盖件）。
- **推断**：指挥单位专用“刷新占区/zone index”开关。具体影响占区进度、zone 事件还是寻路/区域索引未测（TP-T5）；只设置该字段不能替代 CommandManager（指挥能力在别处）。

### 6.5 飞行高度：`LowAltitudeFlyingAltitude` / `NearGroundFlyingAltitude`

**固定翼 279 架**（全员：UnitMovingType=6 + handler 是 `TMouvementHandlerAirplaneDescriptor` + AttacheAeroport）共用 5 个 Default + 5 个覆盖：

| LowAltitude raw | Default Pos | 覆盖 Pos | selector | 单位数 | handler.FlyingAltitude 同值? | m（520/7 口径） |
|---:|---:|---:|---:|---:|---|---:|
| 26000 | 45194 | 56835 | 32297 | 63 | 63/63 同值 | 350 |
| 39000 | 45212 | 56848 | 32316 | 36 | 36/36 同值 | 525 |
| 52000 | 45224 | 56858 | 32327 | 77 | 76/77 同值（JH7 例外 65000） | 700 |
| 65000 | 45250 | 56880 | 32352 | 95 | 95/95 同值 | 875 |
| 78000 | 45348 | 56969 | 32449 | 8 | 8/8 同值 | 1050 |

- **278/279 严格相等**：`TMouvementHandlerAirplaneDescriptor.FlyingAltitude == TPositionModuleDescriptor.LowAltitudeFlyingAltitude`；唯一例外 `Unit_JH7_CHI #20693`（handler `#46208` FlyingAltitude=65000，Position `#45224` LowAltitude=52000）。本档案重算与飞机深档 §2/§4.2 一致。
- 5 个固定翼 Default 与 5 个覆盖件都 `Radius=1560`、`RelativeScanningPosition=(0,0,520)`、`ClampOutMap=True`、`ClampInWorld` 缺省、无 `NearGroundFlyingAltitude`。所有覆盖件 LowAltitude 与 Default 同值（改高度要两件都改）。
- **直升机 262 家**（244+2+16）用 3 个 Default（#43696 244、#43765 2、#43939 16 指挥）+ 2 个覆盖（#55616 260、#55659 2）：`LowAltitude=7800`（105 m）全员；`NearGround=1040`（14 m，3 个 Default + 覆盖 55616）或 `650`（8.75 m，仅 #43765/#55659）。650 的两家是 `Unit_AB206_ITA`、`Unit_Hkp_6A`（小侦察直升机）。直升机 handler 没有飞行高度字段，所以高度只在 Position 里。
- **T-34（地面）没有这两个字段**。46/61 没 Low，56/61 没 Near。
- 换算口径：`raw ÷ (520/7) = m`，即 `raw×7/520`。**FPV 实测**：`fpv.md:475` + `tools/runtime/fpv/build_data.py:224-225` 把克隆件的 `LowAltitudeFlyingAltitude` 与 `NearGroundFlyingAltitude` 都设为 `80 × 520/7`（≈5927.3 raw），实测约 80 m AGL——支持 520/7。ResidentMario 旧说 ÷52（26000→500 m 等，数值整除很漂亮）与此冲突；以 Position 的实测为准，不要按 ÷52 互乘改值（飞机深档 §4.2 也保留两说）。
- 中文教程（百度贴吧 5304514963 摘要）：“TPositionModuleDescriptor … id-679 的 7800 和 id-680 的 1040，7800=最高高度，1040=贴地高度”——PROP id 679/680 与当前数据完全对上。ResidentMario 手册（2016）把 Low 描述为“直升机默认高度”、Near 描述为“被命令下降后的高度”。
- `CameraFollower.MinAltitudeWhileMovingTowardTarget` 是**相机类**字段（不是单位高度）；Toolkit 的 flight-height inputs 列表列了同名，但这些值在 8 个 camera 对象的 6 个上（§6.6），不要与 LowAltitude 混一起改。

### 6.6 `GfxDescriptorPorteur`、`PorteurMustBeVisible`、`CameraFollower`

**GfxDescriptorPorteur（58/61，4 个目标）**

| 目标 | _ShortDatabaseName | 字段 | 用到它的 Position 数 |
|---:|---|---|---:|
| 18536 | GfxPorteurUniteTerrestre | AligneSurLeSol=True, CreeSoundSlot=True | 35 |
| 18537 | GfxPorteurUniteVolante | CreeSoundSlot=True | 17（5 固定翼 Default + 5 覆盖 + 3 直升机 Default + 2 覆盖 + 2 导弹） |
| 113586 | GfxPorteurUniteTerrestrePlaqueSurSol | PlaqueSurLeSol=True, AligneSurLeSol=True, CreeSoundSlot=True | 4（假目标 #114265/#115170 + 测试火 #115173/#115179） |
| 18535 | GfxPorteurBatiment | PlaqueSurLeSol=True, CreeSoundSlot=True | 2（FOB #34306、质心 #114240） |

- `TGfxDescriptorPorteur` 全库 14 个、5 个声明字段：`PlaqueSurLeSol`(4)、`AligneSurLeSol`(3)、`CreeSoundSlot`(13)、`AlwaysTeleportASAP`(4)、`_ShortDatabaseName`(14)（四个被引用目标都没设 AlwaysTeleportASAP）。
- ResidentMario 手册：GfxDescriptorPorteur “links to a module containing information of interest to the physics engine, which shouldn't be messed with”。旧交接文档（HANDOVER.md:2508,2539）通过换模型实验排除了它是模型链，认为只是“投影/贴地配置”。**不是**外观模型（模型在 `TApparenceModelModuleDescriptor`）。具体投影/贴地/声音效应未测。
- **PorteurMustBeVisible**：58 True / 3 缺省。与 Gfx 不完全同集合：只有 Gfx 的 #115173、#115179；只有 vis 的 #115190、#125789；两者都是 True 的 56 个。语义推测是“载体可见时才显示/生效”，未测（TP-T9）。

**CameraFollower（27/61，8 个目标）**

| camera | _ShortDatabaseName | `MinAltitudeWhileMovingTowardTarget` | 被 Position 用 | 用到的 Position |
|---:|---|---:|---:|---|
| 47326 | GfxDescriptorCameraFollower_HeavyVehicle | 5375 | 6 | 34414, 34627, 34636, 34910, 34965, 36053 |
| 47377 | _LightTank | 3225 | 5 | 34465, 34673, 34986, 43389, 43423 |
| 47430 | _Infantry | —（未设） | 2 | 34539, 34553 |
| 47514 | _HeavyTank | 4300 | 3 | 34664, 34715, 35261（含 T-34） |
| 55617 | _Helicopter | 7525 | 3 | 43696, 43765, 43939 |
| 56836 | _Airplane | 8600 | 5 | 45194, 45212, 45224, 45250, 45348 |
| 108482 | _Missile | 8600 | 2 | 102866, 103418 |
| 114646 | _ForShowRoom | —（未设） | 1 | 115170 |

- `TGfxDescriptorCameraFollower` 全库 12 个，只声明 `_ShortDatabaseName` + `MinAltitudeWhileMovingTowardTarget`（9/12 有值）；被 Position 用到 8 个。27 个值 = 24 个 selector Default（全部）+ 2 导弹 + Showroom 假目标；11 个覆盖件全部没有相机。
- ResidentMario 手册：CameraFollower “sets variables for the camera, meant for focus-watching a plane, land unit, ship, or helicopter”。
- `MinAltitudeWhileMovingTowardTarget` 按同距离尺度粗算 3225≈43.4 m、4300≈57.9 m、5375≈72.4 m、7525≈101.3 m、8600≈115.8 m；**是相机类字段，不是单位飞行高度**。为什么叫“toward target”未测（TP-T9）。Toolkit movement-sensors.md:27 把同名放进 flight-height inputs，但数据里它只在 camera 对象上。

### 6.7 其余：`ClampInWorld`、`ClampOutMap`、`HasNearlyNullBBox`、`_ShortDatabaseName`

- **ClampInWorld** 41 True：24 个 Default 里除 5 个固定翼外的 19 个 + 6 个非固定翼覆盖 + FOB + 15 个火烟；**ClampOutMap** 12 True：5 固定翼 Default + 5 覆盖 + 2 导弹。两者**互斥出现**（固定翼/导弹只 ClampOutMap，其它单位只 ClampInWorld）。名字上 ClampInWorld=夹在世界边界内，ClampOutMap=允许/保持在地图外（“限制在地图外”也可以读成相反）；2016 手册 ClampOutMap 为 Unknown/always null，现数据改了。语义未测（TP-T8）。
- **HasNearlyNullBBox** 只有 #114265 FakeTargetInGeoDB 与 #115170 FakeTargetForShowRoom 两个假目标。两者都只有 `Flags / Position / Visibility / ScannerConfiguration / Scanner` 五个模块（`FakeTargetForShowRoom` 也有与 `FakeTargetInGeoDB` 相同结构），没有 ApparenceModel / Damage / Selection；`Radius=1300`、`InGeoDb=True`、`RelativeScanningPosition=(0,0,520)`、`Gfx=113586`。推测是给占位假目标用的“近乎零包围盒”（不被碰撞/选中/正常遮挡），未测（TP-T11）。
- **`_ShortDatabaseName`** 只 #125789；top-level、0 入边（见 §2）。
- **旧手册/旧数据差异**：2016 手册把 ClampOutMap / HasNearlyNullBBox / _ShortDatabaseName 记为 always null，字段写作 MustAllowZoneIndice；今天数据里 12/2/1 个 True，正式 PROP 名是 MustUpdateZoneIndice（649）。以当前 NDF 为准。
- 另注：旧浅档（05-identity-logic.md:130）写“入边 447 条 = TUniteDescriptor 411 + TModuleSelector.Default 24 + TModuleSelectorFilter.Descriptor 11 + TUniteDescriptorBarycentre 1”，本档案逐项核对成立。

## 7. 共享、克隆与编辑顺序（最重要）

**先知道谁共享**：24 个 Position selector 合计 2,204 家；#34664 228 家；#47498 384 家；filter #34635 被 4 个 selector 共用；Gfx #18536 35 件、#18537 17 件；Camera #47514 HeavyTank 3 件（#34664/#34715/#35261）、#56836 Airplane 5 件、#55617 Helicopter 3 件、#47326 HeavyVehicle 6 件。原地改任何共享件都会连带一大片。

**T-34 克隆的最小闭环**：

1. 克隆 Default 描述符 `#34664` → 新 D；克隆覆盖描述符 `#47498` → 新 O。
2. 克隆 filter `#34635` → 新 F，把 F.Descriptor 指 O。
3. 克隆 selector `#21125` → 新 S：S.Default 指 D；S.Selection = [F]；保持 ControllerName=`PositionController`。
4. 把克隆单位的 `Modules["Position"]`（T-34 是第 5 条）指 S。
5. 只在需要改 `GfxDescriptorPorteur` / `CameraFollower` 时再克隆 `#18536` / `#47514` 并把 D（和 O，如需要）指向新对象。

**本仓库工具注意**：

- `core/unit_model.py:95-102` 的 `clone_module` 只是 `json.loads(json.dumps(...))` 的浅拷贝：模块自身字段复制，**引用仍共享**。
- `core/deep_clone.py:19-32` 的 `CLONE_CLASSES` 不含 `TPositionModuleDescriptor`、`TModuleSelectorFilter`、`TGfxDescriptorPorteur`、`TGfxDescriptorCameraFollower`，不会替你隔离这条链。
- 所以要做私有 Position 必须按上面 1–5 显式克隆；只 `clone-module` Position 模块本身，仍会指回原来共享的 selector/filter/两描述符。

**两态都要管**：

- P11=1 覆盖件是完整描述符（6 个属性），不是补丁。只改 Default 而不改覆盖，P11=1 时还是旧值。
- 若要让 P11=1 和 Default 一致：把 Default 的 9 个属性完整复制到覆盖件（包括 `CameraFollower` 的克隆引用），而不是只改某一字段。反过来，原版缺 `InGeoDb`/`AddToHexagonMap`/`CameraFollower`（全部 11 个覆盖件还都无 MUZI，其中 6 个指挥链的 Default 有）可能是 context-specific 的有意设计，没有 TP-T1 的结果前别盲目“补全”。
- 改高度（固定翼/直升机）必须 Default + 覆盖都改；固定翼还要同步 handler.FlyingAltitude（改 `TMouvementHandlerAirplaneDescriptor.FlyingAltitude`）。改火/烟 Radius 必须同步 TFireModuleDescriptor / TSmokeModuleDescriptor.Radius。

**选 donor 的口诀**：

- 普通步兵 → 21010（130，Infantry 相机）；指挥步兵 → 20993（130，MUZI）。
- 390 档车 → 21087/21134（非指挥）、21394（指挥）；520 档车 → 20862/20918；780 档 → 21125（重型，T-34）/21096/21470；780 指挥 → 22605。
- 舰船 → 30484（一般）/30520（指挥），都用 520 + scan z=1560，勿拿陆战 520 档的 scan 直接换。
- 直升机 → 30795（244 普通）/31042（16 指挥，MUZI），Near 1040；小型两架用 30866（Near 650）。
- 固定翼 → 32297（26000）/32316（39000）/32327（52000）/32352（65000）/32449（78000），选与目标 `handler.FlyingAltitude` 相同的 donor。
- FOB → #34306（Radius 13000，Gfx 18535）；火/烟 → 对应 Fire/Smoke 直挂件（必须与 TFire/TSmokeModule 的 Radius 同步）。

## 8. 坑清单

1. **共享极大**：24 个 selector 覆盖 2,204 家；#34664 228 家、#47498 384 家、#34635 4 个 selector 384 家。原地改 = 全库连带。
2. **克隆要成套**：selector + filter + Default + P11=1 覆盖（+ 需要的 Gfx/Camera 子对象）。`unit_model.clone_module` 浅拷贝；`deep_clone.py CLONE_CLASSES` 不含 `TPositionModuleDescriptor` / `TModuleSelectorFilter` / `TGfxDescriptorPorteur` / `TGfxDescriptorCameraFollower`。
3. **覆盖件是完整描述符，不是增量**：11 个都缺 InGeoDb/AddToHexagonMap/CameraFollower；全部 11 个覆盖件都没有 MUZI（其中 6 个指挥链的 Default 有）；但保留 Radius、scan、Gfx、PorteurMustBeVisible、ClampInWorld 与高度。要两态一致必须 9 属性全写；只改 Default 只影响非 P11=1 上下文。
4. **两份高度**：15 Low / 5 Near 同时出现在 Default 与覆盖（固定翼 5+5，直升机 3+2）。固定翼 Low 与 handler.FlyingAltitude 278/279 相等（JH7 例外 65000 vs 52000）；只改一处不知道谁生效，必须同步 + TP-T3。
5. **Unset ≠ False**：所有 Bool 只有 True 或缺失，没有一个显式 False；写 False 与删字段（Unset）是否不同未知（Toolkit 明说 fallback 取决于字段）。
6. **别混淆**：Low/Near 才是飞行高度；RelativeScanningPosition 的 z=520/1560 是扫描点；CameraFollower 的 MinAltitudeWhileMovingTowardTarget 是 camera 字段；ClampInWorld / ClampOutMap 方向相反。
7. **不要随手给导弹/投射物开 InGeoDb / AddToHexagonMap**：328 普通导弹两者缺省；32 反舰开 InGeoDb（另需 flag57/109 + Damage + 装甲）。rd_mod 关闭投射物这两个字段的回归记在 DATALINK 日志（作者归因于避免持久空间索引 / 退出清理崩溃）。
8. **火/烟 Radius 必须与 TFire/TSmokeModule.Radius 同步**（25/25 现在相等）；它们是直挂、无 selector、无 scan/InGeo/camera。
9. **MUZI 只给指挥变体**：6 个 Position / 163 家；其余 2,041 家全无，11 个覆盖也全无。别给普通单位补它期待能占区；克隆指挥单位别弄丢它。
10. **假目标/测试件不是模板**：2 个假目标只有 5 个模块、无模型/伤害；#115173/#115179 有 Gfx 没 PorteurMustBeVisible；#115190 有 PorteurMustBeVisible 没 Gfx；#125789 未用模板。别从它们总结“正常单位规律”。
11. **旧资料有版本差**：2016 手册把 ClampOutMap / HasNearlyNullBBox / _ShortDatabaseName 写 always null、把字段写成 MustAllowZoneIndice、LowAltitude 只提 helicopter；现数据 12/2/1 个 True、正式名 MustUpdateZoneIndice、固定翼大量使用 LowAltitude。
12. **不要用 #125789 / 不要给实例写 _ShortDatabaseName**；它是 top-level 模板残片。
13. **不要认错 #34666**：它是 `TTimelyReceiverFactoryCarrier`（DepictionTemplate #47516），不是 Position；P11=1 覆盖是 #47498。

## 9. 实验规格（全部 not_run；由 lead 的统一测试通道执行）

| id | 假设 / 改什么 | 观察什么 | 状态 |
|---|---|---|---|
| TP-T1 | 克隆 T-34 全链；A 把 #47498 补齐 InGeoDb/AddToHexagonMap/CameraFollower，B 原样；军械库 vs 战斗/生成体 | 相机跟随、敌方自动目标候选/几何索引、UI 差异 → 钉死 P11=1 的上下文并判定覆盖缺项是否有意 | not_run |
| TP-T2 | 克隆 T-34 全链，Radius 780→1560（和 →130），另做只改 Default 对照 | 部署间距、框选/点击范围、碰撞/挤开、相机、命中，兵牌/选中圈 | not_run |
| TP-T3 | 原版 JH7（handler 65000 / Position 52000）实测飞行高度；克隆 A-10 只改 Position Low 26000→52000（handler 不变）；再只改 handler | 实际 AGL → 判定固定翼读哪份高度、是否互相覆盖 | not_run |
| TP-T4 | 克隆 AB206（43765/55659，Low 7800 / Near 650）或 A109（43696/55616，1040）；分别只改 Low、只改 Near、都改成 80×520/7 | 默认巡航/悬停高度、下降/贴地命令高度、两组是否各司其职、520/7 换算 | not_run |
| TP-T5 | 克隆指挥单位（CMD_AMX30B #36053 或指挥步兵 #34539）去掉 MUZI（两件）；反例：普通单位 #34664 加 MUZI | 占区进度、指挥点、zone index / 占区事件；MUZI 是否独立于 CommandManager | not_run |
| TP-T6 | 克隆反舰导弹（#103418 之一）把 InGeoDb 去掉；普通 ATGM 克隆加 InGeoDb + flag57/109 + Damage/装甲 | CIWS/舰空自动拦截、自动搜索、原生扫描候选 → 分离 InGeoDb 与 Flags/Damage 的贡献 | not_run |
| TP-T7 | 克隆 T-34 去掉 AddToHexagonMap；普通导弹 #102866 开 AddToHexagonMap / InGeoDb | 六边形占用/寻路/AI 反应/路径查询；无观测点则记无结论 | not_run |
| TP-T8 | A：A-10 去 ClampOutMap、加 ClampInWorld；B：地面单位去 ClampInWorld、加 ClampOutMap；C：两者都不设 | 地图边缘是否被拉回/允许越界/被夹住 → 两字段方向与优先级 | not_run |
| TP-T9 | 改克隆的 #47514 MinAltitudeWhileMovingTowardTarget 或换相机；去 GfxDescriptorPorteur / PorteurMustBeVisible；给覆盖加相机 | 跟拍镜头高度/距离；地面贴片/选中/声音；P11=1 下是否恢复跟拍 | not_run |
| TP-T10 | 克隆 T-34 改 RelativeScanningPosition 为 (0,0,0)/(0,0,1560)/(520,0,520)；舰船 #43389 改 z=520 | 视线/侦察/命中/选中/掩体判定；无观测点则记无结论 | not_run |
| TP-T11 | 假目标 #114265/#115170 去 HasNearlyNullBBox；普通单位克隆加它 | 空间索引/自动目标候选/选中/碰撞 → 假目标的近零包围盒语义 | not_run |

## 10. 未知项（open_questions）

1. **P11=1 / P11=2 的上下文映射仍未钉死**（见 TModuleSelector 深档）；Position 24 条链全只有 P11=1 覆盖、无 P11=2。覆盖件一致丢 InGeoDb/AddToHexagonMap/CameraFollower，且全部 11 个都无 MUZI（其中 6 个指挥 selector 的 Default 有）；若 P11=1 是战斗/生成体上下文，影响很大。先做 TP-T1。
2. `Radius` 在普通单位上的真实消费者：占位/碰撞/部署间距/选中范围/命中体积，还是 HexMap 查询半径？（火烟=效果模块 Radius 已确定。）
3. `RelativeScanningPosition` 的用途，以及为什么 z=520（7 m）对所有地面/坦克/飞机一样、舰船单独 1560（21 m）；是否与视线/扫描/网格查询高度有关。
4. `MustUpdateZoneIndice` 的机制（占区进度、zone 事件、寻路/区域索引？）；只改它是否足以改变占区；能否与 CommandManager 分离。
5. `AddToHexagonMap` 与 `InGeoDb` 的边界：是否 InGeoDb=目标候选空间索引、AddToHexagonMap=六边形占用/寻路图；是否都影响 AI/自动索敌。
6. `ClampInWorld` / `ClampOutMap` 的精确方向与优先级；ClampOutMap 是“允许在地图外”还是“夹到地图外”；旧版恒 null，从哪版开始给固定翼/导弹用。
7. `HasNearlyNullBBox` 是否使假目标的包围盒近零（不被碰撞/选中/作为命中体积）；给普通单位设 True 会怎样。
8. `PorteurMustBeVisible` 与 GfxDescriptorPorteur 的消费者（渲染门控/逻辑门控/声音？）；为什么 #115173/#115179 有 Gfx 不设 vis、#115190/#125789 反之。
9. `CameraFollower.MinAltitudeWhileMovingTowardTarget`（9/12 个 camera，3225–8600 raw）到底是相机最小高度还是单位移动高度输入；按 520/7 约 43–116 m；Toolkit flight-height 列表把同名并列，但数据只在 camera 上。
10. 固定翼权威高度是 handler.FlyingAltitude 还是 Position.LowAltitudeFlyingAltitude（278/279 相等；JH7 65000 vs 52000）；改一处会不会被另一处覆盖；Position 高度是否用于 AI 规划。
11. `NearGroundFlyingAltitude` 的触发条件（哪个命令/状态进入近地）和 650 vs 1040 的选择依据（是否只是轻型机/小型旋翼）；FPV 同时设 80 m 未拆分 Low/Near 的职责。
12. Fire/Smoke/VictoryPositionController 的运行时职责：是否分别依赖 Fire/Smoke 模块的 Radius/Altitude；VictoryPoint 只有 ControllerName 一个属性为何能工作；为什么原版没有 selector 包装它们。
13. Unset 与 False 的 fallback：本类所有 Bool 都没有显式 False 样本，缺失时是 False 还是默认 True？Toolkit 说取决于字段。
14. 顶层模板 #125789 的来源与是否存在隐式用途（序列化默认值等）；仍是 top-level + 0 入边。
15. 原版“覆盖丢字段”到底是设计还是 bug：若 P11=1 是生成体上下文，会不会导致从公司生成/增援的单位没有相机/不参与空间索引？没有 TP-T1 前不定。
16. 两枚导弹的 Position（#102866/#103418）Radius=130、扫描点 520、Camera=Missile（MinAlt 8600）：导弹的相机/扫描是否真的被用；反舰导弹的 InGeoDb 是唯一“仅 InGeoDb True”的样本。

## 11. 来源

仓库内（本档案重算与核对）：

- `data/reports/schema_reference.json` → `TPositionModuleDescriptor`（61 / 15 props）、`TGfxDescriptorPorteur`（14 / 5）、`TGfxDescriptorCameraFollower`（12 / 2）；`data/reports/schema_classes.json`
- `data/ndf/everything.ndfbin`（Build 131544，375 类 / 126,019 对象）；`core/ndf.py` / `core/ndf_explore.py` / `core/table_store.py`
- `docs/modules/DEEP_PLAN.md` §2；`docs/modules/05-identity-logic.md:114-132`；`docs/modules/00-overview.md:29,61`
- `docs/UNIT_AUTHORING_GUIDE.md:201-236,238-260,420-476,542-557`；`docs/NDF_DATA_GRAMMAR.md`；`docs/UNIT_SCHEMA.md:341,384,391`
- `docs/modules/deep/TModuleSelector.md:61-96,121,154,174`（P11、T-34 Position 链、24 条覆盖链）
- `docs/modules/deep/TMouvementHandlerAirplaneDescriptor.md:37-44,84-97,153`（278/279、JH7、5 个共享 Position、高度两说）
- `docs/modules/deep/TMouvementHandlerHelicopterDescriptor.md:44,211`（高度在 Position）
- `docs/modules/deep/TCompanyUnitModuleDescriptor.md:245,278-279,297`（LinkToDistrict #59208 的 scan=(0,0,520)；IsCommandementUnit 163）
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:531-549`（15 属性分类/克隆策略）
- `archive/shelved/docs/archive/handover/HANDOVER.md:2508,2539`（GfxDescriptorPorteur 只是投影/贴地配置）
- `archive/shelved/reverse_engineering/re_rtti.txt:7121-7123,7515-7523,8570`（`TPositionModuleDescriptor@IA`、`TPositionModule@IA`、`IGeoDBCallback<TPositionModule@IA>`、`THexagonMapOccupancyController`）
- `core/unit_model.py:95-102`（clone_module 浅拷贝）；`core/deep_clone.py:19-32,62-63`（CLONE_CLASSES 不含 Position / Filter / Gfx 类）

社区 / 外部：

- WGRD Mod Toolkit：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md:19-29`（flight-height inputs）；`values-and-ownership.md:8-19,32-34`（距离 ÷74.2857、Unset ≠ 0/False）；`units.md`（查过，未见 Position 字段）
- rd_mod：`archive/research/rd_mod-src/development/docs/WEAPON_TARGET_SYSTEM.md:17-18,50-79`（InGeoDb 与反舰弹资格）；`docs/DATALINK.md:48-53` + `logs/2026-12-10-datalink-revision.md:56-59`（关闭 InGeoDb/AddToHexagonMap 的回归）；`fpv.md:475` + `tools/runtime/fpv/build_data.py:224-225`（80×520/7 → 实测约 80 m AGL）；`tools/runtime/loitering/build_data.py:78`（RelativeScanningPosition=(0,0,0)）；`development/docs/DATA_MODEL.md:81`
- ResidentMario, *Wargame: Red Dragon Internal Mechanics Manual*（2016，510049986）：https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex → `\section{TPositionModuleDescriptor}`（CameraFollower 说明、LowAltitude 直升机默认高度、NearGround 下降高度；InGeoDb/ClampInWorld/Radius/AddToHexagonMap/PorteurMustBeVisible/RelativeScanningPosition 记 Unknown；ClampOutMap/HasNearlyNullBBox/_ShortDatabaseName 记 always null；字段名写作 MustAllowZoneIndice）
- 百度贴吧《战争游戏红龙-V16.08.23中文版+修改教程》https://c.tieba.baidu.com/p/5304514963 → 搜索摘要：“TPositionModuleDescriptor … id-679 的 7800 和 id-680 的 1040，7800=最高高度，1040=贴地高度”（直连返回 403，仅用搜索摘要；PROP id 679/680 与当前 NDF 一致）
