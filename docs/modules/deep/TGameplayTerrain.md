# TGameplayTerrain · 玩法地形（战场地形参数）

> 状态 **needs_test** · 置信度 **推测**（结构、31 实例、30 属性、填率、引用、地图扫描、EXE 都是全库重算的确定事实；部分字段语义/公式未实测）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485…c2c8`，375 类 / 126,019 对象）全库只读重算，2026-12-21。
> 配套 JSON：`data/modules/deep/TGameplayTerrain.json`（`key_fields` 覆盖全部 30 个声明属性、13 条 not_run 实验、19 条 open questions、31 实例数值矩阵）。
> 相关深档：`TCriticalEffectModuleDescriptor`、`TCriticalEffect_ReduceSpeed`、`TCriticalEffect_IncreaseFuelConsumption`、`TInflammableModuleDescriptor`、`TVisibilityModuleDescriptor`。

## 一句话

`TGameplayTerrain` 是全部玩法地形的**全局参数表**（31 个对象）：给不同移动类型速度倍率、给步兵伤害减免、给隐蔽/反隐蔽修正、阻挡/视线/可燃/地形暴击概率等。NDF 里只有 **3 个烟幕地形**被 12 个 `TSmokeModuleDescriptor.Terrain` 直接引用；其余 **28 个 0 入边**，由地图/引擎消费（机制未证）。

## 1. 数据速览

| 项 | 值 |
|---|---|
| 类 | `TGameplayTerrain`（375 类之一，类索引 217） |
| 实例 | **31** 个；id 94138–115241（不连续）；Name 有 30 个不同值（TerrainBlocageLittoral 重名两份） |
| 声明属性 | **30** 个：id 1308–1329（22 个）+ 1796–1803（8 个）；**全部是标量**，无 ObjectReference / List / Map |
| 出边 | **0** |
| 直接入边 | **12 条** = `TSmokeModuleDescriptor.Terrain` → #94138 LightSmoke ×4、#108514 MediumSmoke ×3、#108467 HeavySmoke ×5 |
| 无入边的地形 | **28/31**（全部非烟幕，包括 ForetDense、Batiment×5、DefaultTerrain、Bocage*、水、边界/路障） |
| 地图 NDF | 解析 2,539 个 map/scenario 侧 ndfbin：0 个 TGameplayTerrain 类、0 个地形 Name 字符串；mapterrain.ndfbin 是视觉地形 TTerrainLoader/TTerrainManager/TTerrainBorder |
| T-34 | 无直接引用。功能关联 = CriticModule → CE #34437 的 EffectsFromTerrain（#47359/#47360/#47361，TerrainCriticalEffectTimer 5.0）+ 地形 SpeedModifierTrack |
| 编辑器 | `data/editor/project.json` 中 0 次 TGameplayTerrain；当前 `/unit`、`unit_editor.py` 不能改本类 |
| 关键范围 | StealthBonus 1.0–4.25；SpeedModifier 0.3–1.0；CriticalEffectProbability 仅 5/31（0.01–0.02）；InflammabilityProbability 16/31（0.05–0.8）；Height 18/31（2.5–26）；SDBMask 31 个互异（2–148）；WorldLayerActiveMask ∈ {255, 3, 4} |
| 其它计数 | LocalizationToken 25 个不同文案；DebugColor 19 种；OneMeterInGameUnits 全 215.0；DissimulationSliceSizeInGameUnits 全 1.0 |

**按角色分组（31 个全覆盖）**

- **烟幕 3**：`LightSmoke` #94138、`MediumSmoke` #108514、`HeavySmoke` #108467（唯一有 ObjectReference 入边的 3 个）。
- **建筑 5**：`Batiment` #115214、`Batiment2` #115215、`Batiment3` #115216、`Batiment4` #115217、`Batiment5` #115218。
- **林/树篱 5**：`ForetDense` #115233、`ForetLegere` #115234、`BocageLeger` #115224、`BocageMoyen` #115226、`BocageLourd` #115225；另有 `RocherForet` #115240（林+岩）。
- **田/开阔地 4**：`ChampCereales` #115228、`ChampCultures` #115229、`ChampFriche` #115230（UI 文案 Swamp）、`DefaultTerrain` #115231。
- **水/海岸 3**：`Eau` #115232、`HauteMer` #115235、`Littoral` #115236。
- **岩/桥下 2**：`Rocher` #115239、`SousLesPonts` #115241。
- **边界/路障/机关 8**：`TerrainBlocageLittoral` #115219、#115221（同名两份）、`TerrainBlocageHauteMer` #115220、`Bloqueur0` #115222、`Bloqueur1` #115223、`Bordure` #115227、`Passant1` #115237、`Portail` #115238。

## 2. 31 个实例一览

### 2.1 身份、隐蔽、危险参数

| # | Name | 显示文案 (US) | Stealth | Dissim 地/空 | Crit | Flam | Height | SDB | WL | IV1 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 94138 | `LightSmoke` | Light Smoke | 3.75 | 20 / 20 | — | — | 25 | 132 | 255 | Y |
| 108467 | `HeavySmoke` | Heavy Smoke | 4.25 | 30 / 30 | — | — | 25 | 148 | 255 | Y |
| 108514 | `MediumSmoke` | Medium Smoke | 4 | 25 / 25 | — | — | 25 | 140 | 255 | Y |
| 115214 | `Batiment` | Building / Heavy cover | 3.75 | 7.5 / 10.5 | — | 0.2 | 8 | 46 | 255 | — |
| 115215 | `Batiment2` | Building / Heavy cover | 3.75 | 7.5 / 10.5 | — | 0.2 | 10 | 62 | 255 | — |
| 115216 | `Batiment3` | Building / Heavy cover | 3.75 | 7.5 / 10.5 | — | 0.2 | 12 | 66 | 255 | — |
| 115217 | `Batiment4` | Building / Heavy cover | 3.75 | 7.5 / 10.5 | — | 0.2 | 14 | 70 | 255 | — |
| 115218 | `Batiment5` | Building / Heavy cover | 3.75 | 7.5 / 10.5 | — | 0.2 | 26 | 74 | 255 | — |
| 115219 | `TerrainBlocageLittoral` | Border | 1 | — | — | — | 8 | 110 | 3 | — |
| 115220 | `TerrainBlocageHauteMer` | Border | 1 | — | — | — | 8 | 50 | 3 | — |
| 115221 | `TerrainBlocageLittoral` | Border | 1 | — | — | — | 8 | 106 | 3 | — |
| 115222 | `Bloqueur0` | Blocking terrain (stage 0)  | 1 | — | — | — | — | 90 | 3 | Y |
| 115223 | `Bloqueur1` | Blocking terrain (stage 1)  | 1 | — | — | — | — | 94 | 4 | Y |
| 115224 | `BocageLeger` | Light hedged farmland | 1 | — | — | 0.3 | 2.5 | 6 | 255 | — |
| 115225 | `BocageLourd` | Dense hedged farmland | 2.75 | 6 / 8 | 0.02 | 0.7 | 15 | 14 | 255 | — |
| 115226 | `BocageMoyen` | Medium hedged farmland | 1.75 | 4.5 / 6.5 | 0.01 | 0.5 | 5 | 10 | 255 | — |
| 115227 | `Bordure` | Border terrain | 1 | — | — | — | — | 98 | 3 | Y |
| 115228 | `ChampCereales` | Cereal field | 1 | — | — | 0.1 | — | 26 | 255 | — |
| 115229 | `ChampCultures` | Cultivation field | 1 | — | — | 0.1 | — | 18 | 255 | — |
| 115230 | `ChampFriche` | Swamp | 1.25 | 2.5 / 3.5 | 0.01 | 0.05 | 8 | 30 | 255 | — |
| 115231 | `DefaultTerrain` | Default terrain | 1 | — | — | — | — | 2 | 255 | — |
| 115232 | `Eau` | Water | 1 | — | — | — | — | 54 | 3 | — |
| 115233 | `ForetDense` | Dense forest | 2.75 | 10 / 12 | 0.02 | 0.8 | 20 | 42 | 255 | — |
| 115234 | `ForetLegere` | Light forest | 1 | — | 0.02 | 0.4 | 20 | 102 | 255 | — |
| 115235 | `HauteMer` | Open Sea | 1 | — | — | — | — | 34 | 3 | — |
| 115236 | `Littoral` | Coast | 1 | — | — | — | — | 22 | 3 | — |
| 115237 | `Passant1` | Authorized terrain (stage 1) | 1 | — | — | — | — | 86 | 255 | Y |
| 115238 | `Portail` | Portal terrain  | 1 | — | — | — | — | 82 | 255 | — |
| 115239 | `Rocher` | Rock | 1 | — | — | 0.1 | — | 58 | 3 | — |
| 115240 | `RocherForet` | Rock and Forest / Heavy cover | 2.75 | 10 / 12 | — | 0.6 | 20 | 78 | 3 | — |
| 115241 | `SousLesPonts` | Under bridges | 1 | — | — | 0.1 | — | 38 | 3 | — |

- `Dissim 地/空` = `DissimulationModifierGroundGround` / `DissimulationModifierGroundAir`；`Crit` = `CriticalEffectProbability`；`Flam` = `InflammabilityProbability`；`SDB` = `SDBMask`（十进制）；`WL` = `WorldLayerActiveMask`；`IV1` = `ImpactVision1`。
- **`—` 表示该属性在该对象上没有写**（不是 0）。各字段的缺省名单见 §3 与 §9。
- `Height` 与 `OneMeterInGameUnits`（全 215.0）、`DissimulationSliceSizeInGameUnits`（全 1.0）不在本表；它们全表同值或在 §2.1 外单独列。

### 2.2 移动倍率、伤害与阻挡

| # | Name | Inf | Wheel | ATWheel | HalfTrack | Track | Boats | HE步 / 子弹步 | 阻挡 |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| 94138 | `LightSmoke` | 1 | 1 | 1 | 1 | 1 | — | 1 / 1 | Bte |
| 108467 | `HeavySmoke` | 1 | 1 | 1 | 1 | 1 | — | 1 / 1 | Bte |
| 108514 | `MediumSmoke` | 1 | 1 | 1 | 1 | 1 | — | 1 / 1 | Bte |
| 115214 | `Batiment` | 1 | — | — | — | — | — | 0.3 / 0.3 | Bte,Amp,Att,Vis,Inf,Veh |
| 115215 | `Batiment2` | 1 | — | — | — | — | — | 0.3 / 0.3 | Amp,Att,Vis,Inf,Veh |
| 115216 | `Batiment3` | 1 | — | — | — | — | — | 0.3 / 0.3 | Amp,Att,Vis,Inf,Veh |
| 115217 | `Batiment4` | 1 | — | — | — | — | — | 0.3 / 0.3 | Amp,Att,Vis,Inf,Veh |
| 115218 | `Batiment5` | 1 | — | — | — | — | — | 0.3 / 0.3 | Bte,Amp,Att,Vis,Inf,Veh |
| 115219 | `TerrainBlocageLittoral` | 1 | 1 | 1 | 1 | 1 | 1 | 1 / 1 | Bte |
| 115220 | `TerrainBlocageHauteMer` | 1 | 1 | 1 | 1 | 1 | 1 | 1 / 1 | Bte |
| 115221 | `TerrainBlocageLittoral` | 1 | 1 | 1 | 1 | 1 | 1 | 1 / 1 | Bte |
| 115222 | `Bloqueur0` | 1 | 1 | 1 | 1 | 1 | 0.3 | 1 / 1 | Bte,Amp,Att,Inf,Veh |
| 115223 | `Bloqueur1` | 1 | 1 | 1 | 1 | 1 | 0.3 | 1 / 1 | Amp,Att,Inf,Veh |
| 115224 | `BocageLeger` | 1 | 1 | 1 | 1 | 1 | — | 1 / 1 | — |
| 115225 | `BocageLourd` | 0.7 | 0.3 | 0.4 | 0.4 | 0.36 | — | 0.6 / 0.5 | Att |
| 115226 | `BocageMoyen` | 1 | 0.4 | 0.5 | 0.5 | 0.5 | — | 1 / 0.75 | Att |
| 115227 | `Bordure` | 1 | 1 | 1 | 1 | 1 | — | 1 / 1 | Bte |
| 115228 | `ChampCereales` | 1 | 0.7 | 0.8 | 0.8 | 0.9 | — | 1 / 1 | — |
| 115229 | `ChampCultures` | 1 | 1 | 1 | 1 | 1 | — | 1 / 1 | — |
| 115230 | `ChampFriche` | 1 | 0.7 | 0.8 | 0.8 | 0.9 | — | 1 / 1 | — |
| 115231 | `DefaultTerrain` | 1 | 1 | 1 | 1 | 1 | — | 1 / 1 | — |
| 115232 | `Eau` | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.3 | 1 / 1 | Att,Inf,Veh |
| 115233 | `ForetDense` | 0.8 | 0.3 | 0.5 | 0.4 | 0.6 | — | 0.6 / 0.5 | Att |
| 115234 | `ForetLegere` | 1 | 1 | 1 | 1 | 1 | — | 1 / 1 | Att |
| 115235 | `HauteMer` | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.3 | 1 / 1 | Att,Inf,Veh |
| 115236 | `Littoral` | 0.5 | 0.5 | 0.5 | 0.5 | 0.5 | 0.3 | 1 / 1 | Att,Inf,Veh |
| 115237 | `Passant1` | 1 | 1 | 1 | 1 | 1 | 0.3 | 1 / 1 | — |
| 115238 | `Portail` | 1 | 1 | 1 | 1 | 1 | 0.3 | 1 / 1 | — |
| 115239 | `Rocher` | 1 | — | — | — | — | — | 1 / 1 | Amp,Att,Veh |
| 115240 | `RocherForet` | 1 | — | — | — | — | — | 1 / 0.5 | Amp,Att,Veh |
| 115241 | `SousLesPonts` | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 0.3 | 1 / 1 | Bte,Att,Inf,Veh |

- `Inf/Wheel/ATWheel/HalfTrack/Track/Boats` = 六个 `SpeedModifier*`；`HE步 / 子弹步` = `DamageModifierHEInfantry` / `DamageModifierBulletInfantry`；`HEVehicle` / `APVehicle` 31/31 全为 1.0（未列）。
- 阻挡缩写：`Bte`=BloqueBateau、`Amp`=BloqueAmphibie、`Att`=BloqueAtterrissage、`Vis`=BloqueVision、`Inf`=BloqueInfanterie、`Veh`=BloqueVehicule；`—`=该地形没有任何 *Bloque* 字段。

**读表要点**

- **地形暴击只 5 个**：`BocageLourd` 0.02、`ForetDense` 0.02、`ForetLegere` 0.02、`BocageMoyen` 0.01、`ChampFriche` 0.01；其余 26 个连字段都没有。`ForetLegere` 的速度/隐蔽全 1.0，却也有 0.02——地形暴击概率与「减速/隐蔽」不是一套数值。
- **可燃 16 个**：0.8 ForetDense / 0.7 BocageLourd / 0.6 RocherForet / 0.5 BocageMoyen / 0.4 ForetLegere / 0.3 BocageLeger / 0.2 Batiment×5 / 0.1 ChampCereales、ChampCultures、Rocher、SousLesPonts / 0.05 ChampFriche。
- **隐蔽只有 10 个非 1.0**：LightSmoke 3.75、MediumSmoke 4.0、HeavySmoke 4.25、Batiment×5 3.75、BocageLourd/ForetDense/RocherForet 2.75、BocageMoyen 1.75、ChampFriche 1.25；其余 18 个 StealthBonus=1.0。
- **`WorldLayerActiveMask` 只有三段**：255×19（烟、建筑、林、Bocage、田、DefaultTerrain、Passant1、Portail）、3×11（水/海岸、边界、路障、岩石、SousLesPonts、Bordure）、4×1（Bloqueur1）。
- **`SDBMask` 31 个值全互异**（2–148）——更像引擎的分类键而不是随便的整数；看 §3.7。
- **Name / UI 不一致**：`ChampFriche` 的 LocalizationToken 解出 **"Swamp"**；`TerrainBlocageLittoral` ×2 与 `TerrainBlocageHauteMer` 解出 **"Border"**；`Bloqueur0/1` 是 "Blocking terrain (stage 0/1) "、`Passant1` 是 "Authorized terrain (stage 1)"、`Portail` 是 "Portal terrain "（尾空格）；`Batiment` 文案含换行（"Building\nHeavy cover"）。原版如此，不是解析错误。
- **重名**：`TerrainBlocageLittoral` 两份：#115219（SDBMask 110）与 #115221（SDBMask 106）；其余字段相同（含 Height 8、WL 3、Bte、Speed Boats 1.0）。

## 3. 全部 30 个声明属性

> 逐项同 JSON `key_fields`（order 按语义分组，不是 NDF 声明顺序）。所有类型读自 NDF：Float32 / Bool / Int32 / UInt32 / TableString / LocalisationHash / Color32。

### 3.1 身份、文案与换算

| 字段 | 类型 | 填充 | 含义 / 典型值 / 改法 |
|---|---|---:|---|
| `Name` | TableString | 31/31 | 内部名、不是 UI 名；30 个不同值（`TerrainBlocageLittoral` 重名）。例：`ForetDense`、`BocageLourd`、`DefaultTerrain`、`LightSmoke`、`Passant1`。改 Name 不改数值（推测）但可能断按名查找；新副本用唯一名。 |
| `LocalizationToken` | LocalisationHash | 31/31 | UI 显示名 hash；US 字典解出 25 种文案。例：`ForetDense→Dense forest`、`Batiment→Building / Heavy cover`、`ChampFriche→Swamp`、`Bloqueur1→Blocking terrain (stage 1) `、`Portail→Portal terrain `。只影响 UI；改它要同时补本地化条目。 |
| `DebugColor` | Color32 | 31/31 | 调试/编辑器着色，19 种。例：Batiment×5=(0,61,192,255)；9 个=(0,0,0,255)；ForetDense=(2,106,2,255)；烟幕灰阶 187/156/128。不改玩法。 |
| `OneMeterInGameUnits` | Float32 | 31/31 | 1 米 = **215.0** 游戏单位（31/31 同值）。疑供 Height / DissimulationSlice 换算；**不是**武器射程的 74.2857 raw/米。全局常量，勿为平衡改。 |
| `DissimulationSliceSizeInGameUnits` | Float32 | 31/31 | 「隐蔽计算切片」尺寸 = **1.0**（31/31）。与 DissimulationModifier* 同族，疑为隐蔽/视野栅格步长；作用未证。全局常量，别动。 |

### 3.2 移动速度倍率（6 个）

所有都是 Float32 原始倍率（1.0=基线、0.5=半速，不是百分比）；「乘在 Maxspeed 上」是推断（见 §5、TT-02）。

| 字段 | 填充 | 语义 | 典型值 |
|---|---:|---|---|
| `SpeedModifierInfantry` | 31/31 | 步兵（UnitMovingType=1） | 1.0×25；0.8 ForetDense；0.7 BocageLourd；0.5×3 Eau/HauteMer/Littoral；0.3 SousLesPonts |
| `SpeedModifierWheel` | 24/31 | 轮式（UnitMovingType 2/3，推测） | 1.0×15；0.3×3 BocageLourd/ForetDense/SousLesPonts；0.5×3 水；0.7×2 ChampCereales/ChampFriche；0.4 BocageMoyen；缺省 7 |
| `SpeedModifierAllTerrainWheel` | 24/31 | 全地形/两栖轮（UnitMovingType=7，推测） | 1.0×15；0.5×5（BocageMoyen、水×3、ForetDense）；0.8×2 ChampCereales/ChampFriche；0.4 BocageLourd；0.3 SousLesPonts；缺省 7 |
| `SpeedModifierHalfTrack` | 24/31 | 半履带；WGRD 没有 UnitMovingType=4 的单位，疑原版遗留 | 1.0×15；0.5×4（BocageMoyen、水×3）；0.4×2 BocageLourd/ForetDense；0.8×2 田；0.3 SousLesPonts；缺省 7 |
| `SpeedModifierTrack` | 24/31 | 履带（UnitMovingType=5） | 1.0×15；0.5×4（BocageMoyen、水×3）；0.3 SousLesPonts；0.36 BocageLourd；0.6 ForetDense；0.9×2 田；缺省 7 |
| `SpeedModifierBoats` | 11/31 | 舰船（UnitMovingType=9） | 0.3×8（Eau、HauteMer、Littoral、Bloqueur0/1、Passant1、Portail、SousLesPonts）；1.0×3（TerrainBlocageLittoral×2、TerrainBlocageHauteMer）；缺省 20 |

- 4 个速度字段（Wheel/AllTerrainWheel/HalfTrack/Track）**缺省的 7 个完全相同**：`Batiment`×5、`Rocher`、`RocherForet`——都是 `BloqueVehicule=True` 的建筑/岩石地形（其它 BloqueVehicule=True 的 Bloqueur0/1、SousLesPonts、水反而写了 1.0）。烟幕也写了 1.0（除 Boats 缺省）。缺省=0 还是「不适用」？TT-03 未跑。
- 移动类型来自 `docs/modules/04-move-sense.md`：1 步兵、2/3 轮式、5 履带、6 飞行（无地形倍率）、7 两栖轮、8 两栖履带、9 海军；`VehicleSubType` 4=舰船。`HalfTrack` 无对应。
- 公路还有 `SpeedBonusOnRoad`（移动处理器，road=base×(1+x)）；地形倍率与公路加成的先后未测。

### 3.3 伤害减免（4 个）

| 字段 | 填充 | 典型值 / 含义 |
|---|---:|---|
| `DamageModifierHEInfantry` | 31/31 | 0.3×5（Batiment×5）、0.6×2（BocageLourd、ForetDense）、1.0×24；步兵受到的 HE 伤害倍率（0.3=只吃 30%）。 |
| `DamageModifierBulletInfantry` | 31/31 | 0.3×5（Batiment×5）、0.5×3（BocageLourd、ForetDense、RocherForet）、0.75×1（BocageMoyen）、1.0×22；步兵受到的子弹伤害倍率。 |
| `DamageModifierHEVehicle` | 31/31 | **全 1.0**；无地形给载具 HE 减伤。 |
| `DamageModifierAPVehicle` | 31/31 | **全 1.0**；无地形给载具 AP 减伤。 |

- 只有步兵的 HE/Bullet 有非 1.0；建筑 0.3 是最重档，密林/重树篱 0.5–0.6，中树篱只减子弹 0.75；轻林/田/水/路全 1.0。
- 应用条件未证：只要站在该格就生效，还是需静止/进入掩体状态？TT-07/TT-13 不直接覆盖，见 open_questions。

### 3.4 隐蔽 / 反隐蔽（3 + Height）

| 地形组 | `StealthBonus` | `DissimulationModifierGroundGround` / `GroundAir` |
|---|---:|---:|
| LightSmoke / MediumSmoke / HeavySmoke | 3.75 / 4.0 / 4.25 | 20/20、25/25、30/30 |
| Batiment×5 | 3.75 | 7.5 / 10.5 |
| ForetDense、RocherForet | 2.75 | 10 / 12 |
| BocageLourd | 2.75 | 6 / 8 |
| BocageMoyen | 1.75 | 4.5 / 6.5 |
| ChampFriche | 1.25 | 2.5 / 3.5 |
| 其余 18 个（含 ForetLegere、BocageLeger、DefaultTerrain、田野、水、路） | 1.0 | 不写（18/18 两个都缺） |

- `StealthBonus`：地形给单位的光学隐蔽加成，疑为乘到 visibility/发现距离的倍率；**不是百分比、不是识别概率**（识别概率在 `TModernWarfareVisibilityRollRule` 那层）。
- 两个 `DissimulationModifier*`：13/31 有值，且 **13/13 两个同时有、18/18 同时无**。`GroundGround` 疑为对地面观察者、`GroundAir` 对空中观察者；同引擎 WARNO 字段注释为「对地隐蔽修正」。数值 2.5–30 的**单位与公式都未证**（可能是距离/光学修正，不是已确认的百分比）。
- 与单位侧 `TVisibilityModuleDescriptor.UnitStealthBonus`（倍率；0 当 1）是两套字段；乘/加/取大未测（TVisibility 的 TV4）。
- **反例**：ForetLegere 的 StealthBonus=1.0 且无 Dissimulation，但 Crit=0.02、Flam=0.4、Height=20——「轻林」不提供隐蔽数值，却仍能触发地形暴击。
- `Height`：18/31。BocageLeger 2.5；BocageMoyen 5；8×5（Batiment、TerrainBlocageLittoral×2、TerrainBlocageHauteMer、ChampFriche）；Batiment2/3/4 = 10/12/14；BocageLourd 15；20×3（ForetDense、ForetLegere、RocherForet）；25×3 烟幕；Batiment5 26。单位/用途未证（疑与 OneMeterInGameUnits 配套，参与遮挡）。

### 3.5 阻挡与视线（7 个 Bool）

| 字段 | True 数 | True 的地形 |
|---|---:|---|
| `BloqueBateau` | 11 | LightSmoke、MediumSmoke、HeavySmoke、Batiment、Batiment5、TerrainBlocageLittoral×2、TerrainBlocageHauteMer、Bloqueur0、Bordure、SousLesPonts |
| `BloqueInfanterie` | 11 | Batiment×5、Bloqueur0、Bloqueur1、Eau、HauteMer、Littoral、SousLesPonts |
| `BloqueVehicule` | 13 | Batiment×5、Bloqueur0、Bloqueur1、Eau、HauteMer、Littoral、Rocher、RocherForet、SousLesPonts |
| `BloqueAmphibie` | 9 | Batiment×5、Bloqueur0、Bloqueur1、Rocher、RocherForet |
| `BloqueAtterrissage` | 17 | Batiment×5、Bloqueur0、Bloqueur1、BocageLourd、BocageMoyen、Eau、ForetDense、ForetLegere、HauteMer、Littoral、Rocher、RocherForet、SousLesPonts |
| `BloqueVision` | 5 | 只有 Batiment×5 |
| `ImpactVision1` | 7 | LightSmoke、MediumSmoke、HeavySmoke、Bloqueur0、Bloqueur1、Bordure、Passant1 |

- 前 5 个 `Bloque*` 按字面是「该地形阻挡这一类单位」（WARNO 同名字段注释：`BloqueVehicule`=车辆单位阻挡、`BloqueVision`=视野阻挡）。SD2 讨论区有「把 ForetDense 的 BloqueVehicule=true 改 false 就能让坦克进林」的旁证（WARNO/SD2 的 ForetDense 有该字段；**WGRD 的 ForetDense 没有**）。
- `BloqueVision` 与 `ImpactVision1` **不是同义词**：前者只有建筑，后者只在烟幕+部分路障/边界/机关。`ImpactVision1` 准确作用未证（TT-07）。
- `BloqueAtterrissage`（字面=阻挡着陆）含义未证：水/林/建筑/岩石/桥下为 True，烟幕/田野/轻树篱/ChampFriche 缺省。TT-10。
- 注意 `Batiment2/3/4` 不写 `BloqueBateau`（`Batiment` 与 `Batiment5` 写）；`Bloqueur1` 也没有 `BloqueBateau`。是漏写还是有意，未知。
- 缺省一律按 False 处理只是推断，NDF 没有显式默认值。

### 3.6 地形危险参数（2 个 Float32）

| 字段 | 填充 | 分布 / 含义 |
|---|---:|---|
| `InflammabilityProbability` | 16/31 | 0.8 ForetDense；0.7 BocageLourd；0.6 RocherForet；0.5 BocageMoyen；0.4 ForetLegere；0.3 BocageLeger；0.2×5 Batiment；0.1×4（ChampCereales、ChampCultures、Rocher、SousLesPonts）；0.05 ChampFriche；15 个缺省。地形可燃性/延烧概率（同引擎 WARNO 注释「可燃性概率」）。 |
| `CriticalEffectProbability` | 5/31 | 0.02 BocageLourd、ForetDense、ForetLegere；0.01 BocageMoyen、ChampFriche；26 个缺省。车辆行驶时触发 `TCriticalEffectModuleDescriptor.EffectsFromTerrain` 的概率；**不是**武器暴击 `MinimalCritProbability`。 |

**地形暴击的下游（不是本类的字段）**：`TCriticalEffectModuleDescriptor`（每车型一份，9 个）里的 `EffectsFromTerrain` 列表 + `Bounds {1:10}` + `TerrainCriticalEffectTimer`。

```text
T-34 走地形 → 按 TGameplayTerrain.CriticalEffectProbability 触发（节奏疑与 CE.TerrainCriticalEffectTimer=5.0s 有关，未测）
  → T-34 的 CE #34437 CriticalEffectModule_Chenilles
       Bounds {1:10}；TerrainCriticalEffectTimer 5.0
       EffectsFromTerrain[0] #47359 IncreaseFuelConsumption  Roll {1:5}  TimeOut 30  Multiplier 2.0
       EffectsFromTerrain[1] #47360 ReduceSpeed             Roll {8:9}  TimeOut 15  Multiplier 0.5
       EffectsFromTerrain[2] #47361 ReduceSpeed             Roll {10:10} TimeOut 60
```

- `CriticalEffectProbability` 是**整张** EffectsFromTerrain 表的共同入口（不是只对某条）。要只停 1 个效果，去改 CE 的 EffectsFromTerrain（克隆链），不是改本字段。
- 26 个缺省的按 0 处理是推断；是否 =「绝无地形暴击」需 TT-08 实测。
- `TerrainCriticalEffectTimer` **不是** TGameplayTerrain 的属性（它在 CE 上，9/9：陆地 5.0、船 1.0）。
- `InflammabilityProbability` 与弹药 `FireTriggeringProbability`、`IgnoreInflammabilityConditions`、`TFireModuleDescriptor` 的传播一起作用；见 `TInflammableModuleDescriptor.md` §4.4 / D27c。

### 3.7 两个掩码与 EXE 多出的字段

| 字段 | 类型 | 填充 | 观察 |
|---|---|---:|---|
| `SDBMask` | Int32 | 31/31 | **31 个值互异**，2–148；由低位 bit1..7 组合（`&` 掩码值 2,4,8,16,32,64,128）。bit1（2）在 28 个非烟幕全置位；bit7（128）只在 3 个烟幕（132/140/148）；bit4（16）在 13 个；bit6（64）在 12 个。疑似引擎地形类别/属性掩码，未证。 |
| `WorldLayerActiveMask` | UInt32 | 31/31 | 255×19、3×11、4×1。疑为「地形在哪些世界层/阶段生效」；具体含义未证；不要与单位的 `WorldIndex`（烟=8、火=7、WGroup=1、VictoryPoint=9）混。 |

- `SDBMask` 一瞥：DefaultTerrain=2；BocageLeger=6；BocageMoyen=10；BocageLourd=14；ChampCultures=18；ChampCereales=26；ChampFriche=30；ForetDense=42；ForetLegere=102；RocherForet=78；Batiment..5=46/62/66/70/74；Light/Medium/HeavySmoke=132/140/148；Eau=54；HauteMer=34；Littoral=22；SousLesPonts=38。
- `WorldLayerActiveMask=3` 的 11 个：TerrainBlocageLittoral×2、TerrainBlocageHauteMer、Bloqueur0、Bordure、Eau、HauteMer、Littoral、Rocher、RocherForet、SousLesPonts；`=4` 只有 Bloqueur1；`=255` 其余 19 个。
- **EXE 的 TGameplayTerrain 属性注册块多出一个 NDF 未声明的 `BloqueFoW`**（@0x15a8cdc，在 BloqueVision 与 BloqueInfanterie 之间）。NDF 30 属性里没有；不要凭空往对象里补。Name/Height/DebugColor 不在该注册块（可能基类/公共字段表）。
- 船 `TMouvementHandlerLandVehicleDescriptor.TerrainsToIgnoreMask`（Int8，26/211，值 16×7 / 24×9 / 26×10，全部 UnitMovingType=9）被 ResidentMario 手册解释为 **16=所有水域、24=coaster、26=bluewater**；与 `SDBMask` 是否同一套位语义未证（TT-11）。

## 4. 引用关系与地图层

### 4.1 全库入边/出边（recount）

- **出边 0**：30 个属性全标量。
- **入边 12 条**：全部是 `TSmokeModuleDescriptor.Terrain`；目标只有 3 个烟幕地形：
  - → `#94138 LightSmoke`：TSmokeModuleDescriptor `#81207`、`#103193`、`#103615`、`#113381`（4 条）
  - → `#108514 MediumSmoke`：`#102916`、`#103210`、`#111291`（3 条）
  - → `#108467 HeavySmoke`：`#102852`、`#102935`、`#111326`、`#111783`、`#115180`（5 条）
- **其余 28 个地形 0 条 ObjectReference 入边**（整个 126,019 对象的递归扫描，含 List/Map/MapList 内部）。没有任何单位/弹药/扫描器直接引用 TGameplayTerrain。
- 唯一「谁引用」的类 = `TSmokeModuleDescriptor`；`TSmokeModuleDescriptor` 自身 6 个声明属性（ControllerName、InitStage、Altitude、TimeToLive、Radius、Terrain），12/12 实例都有 Terrain。

### 4.2 烟幕链

`TSmokeModuleDescriptor` 是烟幕 `TUniteDescriptor`（WorldIndex=8）的 `Modules['SmokeModule']` 直挂模块（无 selector）。12 个 TSmokeModuleDescriptor 全被烟幕单位用；对应 15 个烟幕 TUniteDescriptor：

| Terrain | TSmokeModuleDescriptor → 烟幕单位（id + 调试名） |
|---|---|
| `#94138 LightSmoke` | 81207 → Smoke_FumiIncendie #59029；103193 → Smoke_Fumi60mm #94363；103615 → Smoke_Fumi81mm #95156；113381 → Smoke_FumiTest1 #113378 |
| `#108514 MediumSmoke` | 102916 → Smoke_Fumi122mm #94209 + Smoke_Fumi120mm #94220；103210 → Smoke_Fumi105mm #94377 + Smoke_Fumi107mm #96847；111291 → Smoke_FumiNapalmleger #108760 |
| `#108467 HeavySmoke` | 102852 → Smoke_Fumi152mm #94132 + Smoke_Fumi155mm #94451；102935 → Smoke_Fumi203mm #94234；111326 → Smoke_FumiNapalm #108802；111783 → Smoke_FumiNapalmlourd #109801；115180 → WargameSmokeForTestIA #115176 |

示例（TSmokeModuleDescriptor #103193 → LightSmoke #94138）：

```text
Smoke_Fumi60mm #94363 (TUniteDescriptor, WorldIndex=8)
  └ Modules['SmokeModule'] → TSmokeModuleDescriptor #103193
        ControllerName "SmokeController" · InitStage 1
        Altitude 13312.0 · TimeToLive 70.0 · Radius 3900.0
        Terrain → TGameplayTerrain #94138 LightSmoke
```

另有 `TFireModuleDescriptor.SmokeDescriptor` 指向烟幕单位（火生烟），不是直接引用 TGameplayTerrain。烟幕的 `Radius` 在模块上：Light 的半径 2600/3900/5200/260；Medium 7800/6500/2600；Heavy 9100/13000/5200/10400/2600（另有 115180 Radius 2600、Altitude 5000、TimeToLive 40 的例外）。

### 4.3 T-34 的关系

T-34-85M `#19914` 与 TGameplayTerrain **没有 ObjectReference 链**。功能上有两条：

1. `Unit_T34_85M #19914` → `Modules['CriticModule']` → `TModuleSelector #20888` → `TCriticalEffectModuleDescriptor #34437` → `EffectsFromTerrain` = [#47359 IncreaseFuelConsumption {1:5}/30s/×2.0, #47360 ReduceSpeed {8:9}/15s/×0.5, #47361 ReduceSpeed {10:10}/60s]；`TerrainCriticalEffectTimer=5.0`、`Bounds {1:10}`。T-34 走 5 个有 CriticalEffectProbability 的地形时可能触发；触发方式见 CE 深档与 IFC-T11。
2. T-34 是履带（UnitMovingType=5）：走 ForetDense ×0.6、BocageLourd ×0.36、水 ×0.5、SousLesPonts ×0.3（推断）。
3. T-34 自身不引用地形；它没有 `TSmokeModuleDescriptor`，所以不在本类唯一入边里。

### 4.4 地图层核对

- 用 `game_data.GameData()` 读全部 `pc\ndf\patchable\map\*` + `pc\ndf\patchable\scenario\*` 的 `.ndfbin`（**2,539 个**）→ `ndf.load` 后检查 class 列表与字符串表：**没有任何文件含 TGameplayTerrain 类，也没有 ForetDense/BocageLourd/DefaultTerrain/LightSmoke 等地形 Name**。所有 `Terrain` 字串命中都是视觉（TMS/LightMap/Terrain.png/Water、ClusterLoad_Terrain 等）。
- 样本 `_2x2_port_wonsan\mapterrain.ndfbin`（5,350 B）：24 类 / 89 对象；例如 `TTerrainManager #86`（Terrains = 6 个 TTerrainLoader、TerrainBorders = 2 个 TTerrainBorder）、`TTerrainLoader #64/#67/#70/#73/#76/#79`、`TTerrainGeometryLoader #60/#61`（TerrainName 是 **Highdef/Lowdef**）、`TTerrainBorder #82/#84`、`TTerrainMultiScaleBuilder_LevelDescriptor`。没有 TGameplayTerrain；`Terrain` 在这里是**视觉地形加载器**，不是玩法地形。
- **结论**：28 个地形的地图绑定不是 NDF ObjectReference。EXE 有 `TGameplayTerrainsManager`（TSingleton）RTTI，推测引擎按地图的地形层/索引把格子映射到 31 个地形之一；具体存储/索引方式未找到（可能在 DataMap 的二进制地形层或 DatasMap 的 MapInfo.IA，未定位）。TT-01 未跑。

## 5. 语义证据与置信度

### 5.1 有直接/旁证支持的部分

- **速度倍率**：字段名 + 值域 0.3–1.0 + 与 UnitMovingType 的对应（04-move-sense 已确定 7 种移动类型）；`Maxspeed × SpeedModifier` 的公式未实测（TT-02）。
- **伤害**：字段名直译；建筑对步兵 HE/Bullet 0.3，密林 0.5–0.6；载具全 1.0。与 WGRD 社区「建筑/森林里的步兵更耐打」定性吻合。应用条件未测。
- **阻挡**：同引擎 WARNO 同名字段中文注释（3DM）：BloqueVehicule=车辆单位阻挡、BloqueVision=视野阻挡；SD2 Steam 讨论把 ForetDense 的 BloqueVehicule 改 false 让坦克进林。**数值不能照抄**：WARNO ForetDense 有 BloqueVehicule/BloqueVision，WGRD 的 ForetDense 没有。
- **隐蔽**：ResidentMario 手册说 UnitStealthBonus 是 visibility 乘数；Toolkit 说正值越高越难发现、0 用 1。地形 StealthBonus 的同类语义合理但未公式化。3DM 把 DissimulationModifierGroundGround 注为「对地隐蔽修正」。
- **可燃性**：同引擎 WARNO 注释「可燃性概率」；`TInflammableModuleDescriptor` 深档列了 16/31 名单并与 WGRD Wiki/指南定性一致。
- **暴击**：字段名 + 5 个地形值 0.01–0.02 与 CE 深档一致；T-34 的 CE EffectsFromTerrain 存在 3 条（IncreaseFuelConsumption + ReduceSpeed×2）是数据事实。

### 5.2 EXE / RTTI 只读扫描（未运行游戏）

- `WarGame3.exe` 30,103,040 B，SHA-256 `FE70E785B8961A4F579F49111D3F319863ACE0170395471C984591B50482ECDE`。
- 字符串：`TGameplayTerrain` @0x15a8ad8；属性注册串 @0x15a8aec–0x15a8d50（27 个 NDF 声明属性 + `BloqueFoW` @0x15a8cdc）；`StealthBonus` @0x15a8c60、`CriticalEffectProbability` @0x15a8c28、`InflammabilityProbability` @0x15a8c44、`SDBMask` @0x15a8d30、`WorldLayerActiveMask` @0x15a8d38、`ImpactVision1` @0x15a8d50。
- RTTI：`.?AVTGameplayTerrain@IA@Eugen@@` @0x1ab1874（`re_rtti.txt:7074`）、`.?AVTGameplayTerrainsManager@IA@Eugen@@` @0x1ab1964（7079）、`TSingleton<TGameplayTerrainsManager>` 模板（7080）。
- **意义**：TGameplayTerrain 是运行期 C++ 类，且存在单例管理器；属性注册块与 NDF 30 属性不完全一致（多 BloqueFoW，缺 Name/Height/DebugColor；顺序不同）。没有函数级反汇编/符号，不能证明任何公式或默认值。

### 5.3 未证（不要当结论）

- `SDBMask` / `WorldLayerActiveMask` / `ImpactVision1` / `BloqueAtterrissage` / `DissimulationModifier*` 的精确语义。
- 任何触发公式（地形暴击的 tick/冷却/移动条件）、Stealth 的合成、伤害修正的应用条件、缺省字段默认值。
- 地图如何按 Names/索引绑定到 31 个地形。
- `TSmokeModuleDescriptor.Terrain` 是否真的把烟内格地形替换成烟幕地形，从而让 3.75–4.25 的 StealthBonus 生效（TT-12）。

## 6. 怎么用 / 怎么改

### 6.1 先认清：这是全局表，不是模块

- 没有 `ControllerName`；没有 `TModuleSelector` 链；`data/editor/project.json` 无此对象（0 次）。当前 `/unit` / `unit_editor.py` 不管理它，只能在 NDF 层改（`ndf_container` / `ndf_edit` 等），并走 lead 的统一实验通道。
- 31 个对象没有 per-map 副本。直接改 `ForetDense` 就是改所有使用该地形的图。
- 28/31 无 ObjectReference 入边：在 NDF 里查不到「谁引用它」不是 bug。`TGameplayTerrain` 也没有任何出边。

### 6.2 改烟幕（唯一有 NDF 引用的入口）

3 个烟幕地形由 12 个 `TSmokeModuleDescriptor.Terrain` 共享（Light×4、Medium×3、Heavy×5；共被 15 个烟幕 TUniteDescriptor 持有）。要只改一档：

1. 克隆 `TGameplayTerrain`（例：`#94138 LightSmoke` → `T′`），改 `StealthBonus` / `DissimulationModifierGroundGround/GroundAir` / `Height` 等。
2. 克隆引用它的 `TSmokeModuleDescriptor`（例：`#103193` → `M′`；字段 `ControllerName='SmokeController'`、`InitStage=1`、`Altitude`、`TimeToLive`、`Radius`、`Terrain`），`M′.Terrain → T′`。
3. 把持有 `M` 的烟幕 `TUniteDescriptor`（例 `Smoke_Fumi60mm #94363`）的 `Modules['SmokeModule']` 从 M 改指 M′（直挂，无 selector）。
4. 检查共享：12 个 TSmokeModuleDescriptor 里有多个被 2 个烟幕单位共用（如 102916 → 94209 + 94220）；15 个烟幕单位是整组。
5. 可以拿 `#94138 LightSmoke` 的 T′ 用 4.5 的 Stealth（比 Heavy 4.25 还高）做 TT-12 的验证。

**别做**：原地改 `#94138/#108514/#108467`（所有烟、所有图一起变）；给 TSmokeModuleDescriptor 直接换 `Terrain` 但忘了克隆引用（会漏其它烟幕单位）。

### 6.3 改普通地形

没有 NDF 引用入口；只能改对象本身（全局）或改地图/引擎层（未解）。建议流程：复制 everything.ndfbin 的改包 → 只改目标字段 → 重开一张有该地形的图 → 用带 CE.EffectsFromTerrain 的单位跑/走/测。改动不会出现在 `/unit` 里。

### 6.4 常用改法速查

| 目标 | 改哪里 | 注意 |
|---|---|---|
| 烟幕更隐蔽 | LightSmoke/MediumSmoke/HeavySmoke 的 `StealthBonus` 3.75/4.0/4.25，或 `DissimulationModifier*` 20/25/30 | 3 个都改会改所有烟；要单档就按 §6.2 克隆。烟幕还带 BloqueBateau=True、ImpactVision1=True，改前知悉。 |
| 密林更藏人 | `ForetDense.StealthBonus` 2.75→3.5；`DissimulationModifierGroundGround/GroundAir` 10/12→12/14 | 与 UnitStealthBonus 的合成未证；改原对象全局生效。 |
| 建筑里的步兵更耐打 | Batiment×5 的 `DamageModifierHEInfantry`/`DamageModifierBulletInfantry` 0.3→0.15 | 5 个都要改；各楼 Height/SDBMask/BloqueBateau 不同，别整组覆盖。 |
| 让车辆进楼/林 | 把目标地形的 `BloqueVehicule` 设 False / 删除；原版 Batiment×5、Rocher、RocherForet=True，ForetDense 无该字段 | 全图生效；注意 `Bloque*` 是否也挡已在地形里的单位未测。 |
| 让地形更容易暴击 | 给该地形加/调 `CriticalEffectProbability`（原版 5 个：ForetDense/ForetLegere/BocageLourd 0.02、BocageMoyen/ChampFriche 0.01） | 触发整张 CE.EffectsFromTerrain；还要看 CE.TerrainCriticalEffectTimer；别与武器暴击混。 |
| 关掉地形暴击 | 把 5 个地形的 `CriticalEffectProbability` 设 0 / 删除 | 若删字段默认=0 未验；设 0 更确定。 |
| 让密林起火 | `ForetDense.InflammabilityProbability` 0.8（其余见上） | 与弹药 FireTriggeringProbability、火焰传播一起看。 |
| 让坦克变慢 | `ForetDense.SpeedModifierTrack` 0.6、`BocageLourd` 0.36 等 | 地面所有同移动类型单位共享。 |
| 让舰船变快 | `Eau`/`HauteMer`/`Littoral` 的 `SpeedModifierBoats` 0.3 | 船速另受移动处理器 Maxspeed、SpeedBonusOnRoad 影响。 |

### 6.5 不要在这里找的

- 武器暴击概率：`TAmmunition → TModernWarfareHitRollRule.MinimalCritProbability`（T-34 两条规则都是 0.01）。
- 单位隐蔽倍率：`TVisibilityModuleDescriptor.UnitStealthBonus`；观瞄：`TScannerConfigurationDescriptor`；识别概率：`TModernWarfareVisibilityRollRule`。
- 地形暴击的计时器：`TCriticalEffectModuleDescriptor.TerrainCriticalEffectTimer`。
- 地形的视觉网格/加载：`TTerrainLoader`/`TTerrainManager`（地图 mapterrain.ndfbin），完全是另一套。

## 7. 坑

1. 全局共享、无 per-map/per-unit 副本；改原对象 = 所有图一起变。唯一可接的克隆入口是烟幕链（`TSmokeModuleDescriptor.Terrain`）。
2. 28/31 无 NDF 入边；2,539 个地图 NDF 也没本类/名字串。别因为反查为空就判「死数据」；也别以为克隆它就会自动被地图用。
3. `/unit` project 无 TGameplayTerrain；需要 NDF 级改包通道。
4. **不要照抄 WARNO/SD2 的数值**：WARNO ForetDense 有 BloqueVehicule/BloqueVision，WGRD 没有；WGRD 还有 SDBMask/ImpactVision1 等 WARNO 资料不涉及的字段。
5. `CriticalEffectProbability` ≠ 武器暴击 `MinimalCritProbability`；≠ `TerrainCriticalEffectTimer`；≠ `TCriticalEffect_*.Roll`；它管整张 EffectsFromTerrain 表（T-34 3 条）。
6. `TerrainCriticalEffectTimer` 不在本类（在 CE，陆 5.0 / 船 1.0）。
7. 缺省字段的默认值未知（26 个无 Crit、18 个无 Dissim、15 个无 Flam、7 个无 Wheel/ATWheel/HalfTrack/Track）；「默认=0」只是推断（TT-03）。
8. StealthBonus=1.0 ≠ 无掩体：ForetLegere 1.0 且无 Dissim，但有 Crit 0.02、Flam 0.4、Height 20；BocageLeger 也全 1.0 速度/隐蔽。判断要看多个字段。
9. Batiment×5 不相同：Height 8/10/12/14/26；SDBMask 46/62/66/70/74；BloqueBateau 只有 Batiment 与 Batiment5；BloqueVision/Infanterie/Vehicule 五个都有。别只改 Batiment。
10. Name ≠ UI 文案：ChampFriche→Swamp；TerrainBlocageLittoral×2/TerrainBlocageHauteMer→Border；Bloqueur0/1/Portail 文案尾部有空格；Batiment 文案含换行。
11. 重名：TerrainBlocageLittoral #115219（SDBMask 110）/#115221（SDBMask 106）；只改一份会漏。
12. 属性声明顺序 ≠ EXE 注册顺序；EXE 注册块多 `BloqueFoW`（NDF 30 属性没有），不要补进对象。Name/Height/DebugColor 也不在该块。
13. SDBMask 31 个全互异（2–148）；WorldLayerActiveMask 只有 255/3/4。当它们是引擎分类键，别随手改。TerrainsToIgnoreMask(16/24/26) 与 SDBMask 的关系是推测。
14. T-34 里找不到地形数值：它们是全局对象；T-34 只有 CE 的 EffectsFromTerrain 作下游。别把地形对象塞进单位 Modules。
15. 改地形不会改单位 UnitStealthBonus / scanner optics；要单兵隐蔽改 `TVisibilityModuleDescriptor`。

## 8. 实验规格（全部 not_run，待 lead 统一测试通道）

> 13 条完整规格在 JSON `tests`（id/status/what/result）；这里列设计要点。**全部未运行**。

| id | 实验设计 | 判读 |
|---|---|---|
| TT-01 map-binding | 只改 ForetDense.SpeedModifierTrack 0.6→0.1（或 Infantry 0.8→0.1），另开图测 T-34/步兵在 DefaultTerrain vs 密林 km/h | 密林明显变慢 → 地图读该对象；无变化 → 另有数据/缓存。 |
| TT-02 speed-per-movingtype | 默认数据实测：T-34（履带）、轮式 Unit_AMX_10_RC #18669 或 BOV_1_POLO #18773、步兵 Unit_2eme_REP 在 DefaultTerrain vs ForetDense 的速度比 | 应≈ Track 0.6 / Wheel 0.3 / Infantry 0.8；不符则考虑公路加成/加速误差。 |
| TT-03 missing-speed-default | 从 ForetDense 删除 SpeedModifierTrack；对照显式 0.0 / 1.0 | 0 → 默认=0；0.6 → 有车型默认；1.0 → 默认=基线。 |
| TT-04 stealth-combine | 接 TV4：UnitStealthBonus 1.0 vs 3.0 的 T-34，在 Default/ForetDense/Batiment/烟幕测发现距离（静止） | 3×森林≈8.25×平原(1.0) → 乘法；否则记实际。 |
| TT-05 dissimulation-ground-vs-air | ForetDense 单独把 GroundGround 10→0（地观）、或 GroundAir 12→0（直升机观）；烟幕 20/20→0/0 | 两轴各自独立生效 → 字段按名字消费；否则重想。 |
| TT-06 blocking-flags | Batiment.BloqueVehicule→False；ForetDense 加 BloqueVehicule=True；Eau 加 BloqueBateau；DefaultTerrain 加 BloqueInfanterie/Amphibie | 对应域由可进入→不可进入/绕路。 |
| TT-07 vision-vs-impactvision | Batiment.BloqueVision→False；ForetDense 加 BloqueVision=True；LightSmoke.ImpactVision1→False | 硬 LOS 遮挡 vs 烟幕软遮挡是否分开。 |
| TT-08 critical-probability | ForetDense.CriticalEffectProbability 0.02→0/0.5；与 ChampFriche 0.01 对照；CE.TerrainCriticalEffectTimer 交叉（CM-T6） | 0→无暴击；0.5→更多；2:1 频率；Timer 变→节奏变。 |
| TT-09 inflammability | ForetDense.Flam 0.8→0/1.0；ChampFriche 0.05；同火源/同弹 | 概率↑→更易点燃/延烧；0 时仅 Ignore 类仍可。 |
| TT-10 bloque-atterrissage | DefaultTerrain 加 BloqueAtterrissage=True（或 ForetDense 删）：试直升机降落、空降/机降、两栖上岸、增援入场 | 判断它到底挡哪种「landing」。 |
| TT-11 mask-tests | Littoral.SDBMask 22→34/54；船 TerrainsToIgnoreMask 16→26；Bloqueur1.WorldLayerActiveMask 4→255 | 寻路/阶段变化 → 掩码消费关系；可能破坏寻路，先备份。 |
| TT-12 smoke-terrain-clone | 克隆 LightSmoke(#94138) + TSmokeModuleDescriptor(#103193) → 改 StealthBonus 4.5；Smoke_Fumi60mm #94363 的 SmokeModule→M′；发烟测发现距离 | T′生效 → Terrain 指针被消费且烟幕地形克隆可用；无变化 → 另有机制。 |
| TT-13 height | ForetDense.Height 20→2/50 或 Batiment.Height 8→30；重复 TT-07 的 LOS/隐蔽测距 | 变化 → Height 参与 LOS；无变化 → 视觉/未用。 |

**建议优先**：TT-01（地图是否读对象）→ TT-04/05（隐蔽合成）→ TT-08（暴击概率）→ TT-12（烟幕链）。TT-01 若失败，所有『改地形』实验都要先解决地图绑定。

## 9. 未知项（open questions，详见 JSON）

1. **地图绑定**：28 个非烟幕地形在 NDF 内 0 入边，地图 NDF 也没有本类/Name。按 Name / LocalizationToken / SDBMask / 对象顺序 / 独立二进制层选中？`TGameplayTerrainsManager` 怎么装载索引？
2. **SDBMask**：31 个互异值（2–148）、低 8 位组合、bit1 在 28 个非烟幕全有、bit7 仅烟幕。是类别位图吗？与船 TerrainsToIgnoreMask（16/24/26 ≈ 所有水域/coaster/bluewater）的关系未证。
3. **WorldLayerActiveMask** 255/3/4 三段是什么（地图层/水陆/stage）？Bloqueur1 的 4 与 stage 1、Bloqueur0 的 3 与 stage 0 是否有关？
4. **ImpactVision1 与 BloqueVision** 的区别是什么（硬 LOS vs 烟幕软遮挡？）；WARNO 的 ForetDense 有 BloqueVision，WGRD 没有。
5. **DissimulationModifierGroundGround/GroundAir** 的单位/公式（距离、光学、百分比、可见度？）；OneMeterInGameUnits=215 / DissimulationSliceSizeInGameUnits=1.0 的作用。
6. **StealthBonus** 是乘发现距离还是发现概率？与 Dissimulation/UnitStealthBonus 的叠加。
7. **缺省字段默认值**：26 个无 Crit、18 个无 Dissim、15 个无 Flam、7 个无各速度字段 → 0 还是别的？
8. **CriticalEffectProbability 的触发模型**：每 5.0s（TerrainCriticalEffectTimer）判一次？每 tick？只对移动中的地面载具？速度加权？与 Bounds/Roll 的结合？
9. **ChampFriche → Swamp** 的文案：本地化误配还是它其实代表沼泽？速度 0.7–0.9、Flam 0.05、Crit 0.01 与沼泽设定不完全一致。
10. **BloqueAtterrissage** 到底挡什么（直升机降落、空降/机降、两栖上岸、增援入场）？
11. **BloqueBateau** 在 Batiment/Batiment5=True，Batiment2/3/4 缺省，Bloqueur1 也缺；是漏写还是有意？烟幕为何 BloqueBateau=True？
12. **同名** TerrainBlocageLittoral #115219/#115221 只差 SDBMask（110/106），引擎如何区分？同文案 Border 还用于 TerrainBlocageHauteMer。
13. **特殊地形** Bloqueur0/1（Blocking stage 0/1）、Passant1（Authorized stage 1）、Portail、TerrainBlocage*、Bordure 的真实用途（地图边界/换层/编辑器机关？）。
14. **烟幕地形如何生效**：TSmokeModuleDescriptor.Terrain 是把烟内格地形替换成烟幕地形（StealthBonus 3.75–4.25 + Dissim 20–30 生效）还是别的？烟幕的 BloqueBateau、ImpactVision1、Height 25 起什么作用？
15. **DamageModifier 的应用条件**：站上去就生效？需静止/掩体？HE/Bullet 分别作用哪类武器？载具全 1.0 是否说明原版地形对载具从不减伤？
16. **Height / OneMeterInGameUnits 换算**：Height 2.5–26（米?）×215 是什么量？为何与射程的 74.2857 raw/米 不同？DissimulationSliceSizeInGameUnits=1.0 是空间步长？
17. **EXE 注册的 BloqueFoW**（NDF 30 属性没有）是什么？已废弃的迷雾阻挡？是否影响结构偏移？
18. **TGameplayTerrainsManager 如何装载/查找 31 对象**、是否按 Name/LocalizationToken/顺序建索引、有无默认地形回退？无函数级反汇编。
19. **当前 /unit project 无本类**；克隆 TGameplayTerrain 能否被地图系统接受（除烟幕链外）未测。

## 10. 来源

**仓内**

- `docs/modules/DEEP_PLAN.md §2`；`data/reports/schema_reference.json` → TGameplayTerrain；`data/reports/schema_classes.json`；`docs/UNIT_SCHEMA.md:355,393,410`；`docs/UNIT_AUTHORING_GUIDE.md:210,351`；`docs/NDF_DATA_GRAMMAR.md:265`。
- `docs/modules/04-move-sense.md:25–44`（UnitMovingType、TerrainsToIgnoreMask、速度）；`docs/modules/02-defense.md:107–110`（CE 的 EffectsFromTerrain/Timer）。
- 深档：`docs/modules/deep/TCriticalEffectModuleDescriptor.md:151–163`（5/31 表）、`TCriticalEffect_IncreaseFuelConsumption.md:97–118,273`、`TInflammableModuleDescriptor.md:119–136`、`TVisibilityModuleDescriptor.md:133,155,162`、`TModernWarfareVisibilityRollRuleDescriptor.md`。
- `archive/shelved/reverse_engineering/re_rtti.txt:7074,7079–7080,8866–8869,8909`。
- `archive/research/WGRD-Mod-Toolkit-src/.../parameters/movement-sensors.md:57`、`units.md:37`；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md:201,306`。

**社区 / 外部**

- ResidentMario · Wargame: Red Dragon Internal Mechanics Manual（`§TerrainsToIgnoreMask`：16=all waters/24=coaster/26=bluewater；`§UnitStealthBonus`）：https://github.com/ResidentMario/wargame/blob/master/Wargame_Internal_Values_Manual.tex
- 3DM 论坛 ·【warno修改分享】修改warno地形对车辆的速度影响系数（同引擎同名字段注释：DissimulationModifierGroundGround 对地隐蔽修正、BloqueVision 视野阻挡、BloqueVehicule 车辆单位阻挡、WorldLayerActiveMask 世界层激活掩码）：https://bbs.3dmgame.com/archiver/tid-6595302.html
- Steam Community · 200-Page Guide to Wargame: Red Dragon（Concealment, Stealth, and Terrain）：https://steamcommunity.com/sharedfiles/filedetails/?id=247884292
- Steam Community · Steel Division 2 Q&A（同引擎 Terrains.ndf：ForetDense.BloqueVehicule=true 坦克不能进林，改 false）：https://steamcommunity.com/app/919640/discussions/0/3338785229798860570/
- TK3600 · Wargame Red Dragon modding wiki · cheat sheets（移动类型 1/3/5/6/7/8/9 列表）：https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets

**查过但没找到**

- `TGameplayTerrain`、`SDBMask`、`WorldLayerActiveMask`、`ImpactVision1`、`BloqueAtterrissage`、`DissimulationModifierGroundGround`、`TerrainsToIgnoreMask` 的官方字段级说明/社区整页文档；`docs/modules/00-overview.md` 与旧浅层文档没有本类独立条目；archive 全量 grep 只有计数/参数扫描。
- 没有找到 TGameplayTerrainsManager 的代码路径/公式；没有运行游戏，所有 `tests` 均为 not_run。
