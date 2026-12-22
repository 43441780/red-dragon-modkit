# TDepictionTemplate · 外观模板表

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-depictiontemplate` · 状态 **needs_test** · 置信度 **确定**（结构/计数/取值；引擎语义见 §10）
>
> 机器可读版：`data/modules/deep/TDepictionTemplate.json`。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读全量重算）+ `data/reports/schema_reference.json`。本次未启动游戏；10 条实验全部 `not_run`（§11）。

## 0. 一句话

**一个可见对象的「整套外观程序」**：`Selector` 按距离或物理状态选 LOD/显示档，`DepictionAlternatives` 给每个 SelectorId 一条 `TDepictionDescriptor → Mesh`；`Operators` 驱动骨骼/炮塔/履带/移动音效等「外观算子」，`Actions` 用固定字符串键（`weapon_effet_tag*` / `weapon,N` / `Stress_n` / `Fx_Cadavre_*` / `fx_deplacement` 等）派发 Happening；另可挂 `SubDepictions`、`SubDepictionGenerators`、`Constants`。

**5,175 实例 / 7 个声明属性 / 59 个 Selector 对象**。被 4 个类直接引用（2,968 + 1,824 + 382 + 22 = 5,196 条边，**5,175 个全部被引用，0 孤立**）。字段填充：DepictionAlternatives 5,175、Selector 5,175、Actions 3,017、Operators 2,606、SubDepictions 737、SubDepictionGenerators 389、Constants 41。

## 1. 在对象图里的位置

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└ Modules["ApparenceModel"] → TApparenceModelModuleDescriptor #28611
    └ Depiction → TTimelyReceiverFactoryCarrier #41578
        └ DepictionTemplate → TDepictionTemplate #53658
            ├ DepictionAlternatives[6] → TDepictionDescriptor #70657..#70662
            │    └ MeshDescriptor → TResourceMultiMaterialMesh #87908..#87910
            ├ Selector → TWreckageAndLodSelector #58999（1,832 个模板共用）
            ├ Operators[8] → 8 个 Cosmetic operator（§4）
            └ Actions[11] → Happening 入口（§4）
            (无 SubDepictions / SubDepictionGenerators / Constants)

另三种直接入口（§2.2）：
  TMissileCarriageSubDepictionMissileInfo.Depiction（1,824）→ 每枚弹体一张 template
  TSubDepiction.Depiction（382；乘员 / 固定翼起落架）→ template
  TDepictionPylonSet.Pylons（22；挂架）→ template
```

**直接入边（全库 385,763 条 ObjectReference 扫描，只有这 4 个类/字段）：**

| 引用类.字段 | 引用次数 | 去重模板数 |
|---|---:|---:|
| `TTimelyReceiverFactoryCarrier.DepictionTemplate` | 2,968 | 2,964（4 个模板各被 2 个 carrier 用） |
| `TMissileCarriageSubDepictionMissileInfo.Depiction` | 1,824 | 1,824 |
| `TSubDepiction.Depiction` | 382 | 365（279 起落架 + 86 乘员模板；17 条重复） |
| `TDepictionPylonSet.Pylons` | 22 | 22 |
| **合计** | **5,196** | **5,175** |

- 入度分布：1 次 5,158 个、2 次 14 个、3 次 2 个、4 次 1 个（#81902，4 个 TSubDepiction 共享）。**没有任何模板被两类以上引用**（四类互斥）。
- 入口上游：2,968 个 `TTimelyReceiverFactoryCarrier` 本身被 `TApparenceModelModuleDescriptor` 2,216、`TWeaponModelHolder` 1,114（GfxWeaponModel 372 / GroupDepiction 372 / GfxSecondaryWeaponModel 370）、`THaloModuleDescriptor` 5、`TBaseUniteConstantes` 1 引用（3 个 carrier 无入引用）。**carrier 的共享 ≠ 本类模板的共享**：本类 5,175 个只有 4 类直接入边。

## 2. 全库数据画像

### 2.1 声明属性与填充

| 属性（PROP id） | 类型 | 填充 /5,175 | 取值要点 |
|---|---|---:|---|
| `DepictionAlternatives` (325) | List<→TDepictionDescriptor> | 5,175 | 18,939 条；15,909 个不同对象；长度 6:1,831 / 4:828 / 2:2,125 / 1:391 |
| `Selector` (326) | ObjectReference → 5 类之一 | 5,175 | 59 个不同对象：1832/828/390/2103/22（按类见 §5） |
| `Actions` (327) | MapList<List<TableString>→Happening> | 3,017 | 25,775 对；146 个不同键元组；881 个不同目标；1/2/3 段键 10,520/9,973/5,282 |
| `Operators` (761) | List<→OperatorDesc> | 2,606 | 14,168 项；196 个不同对象；16 类（§3.4） |
| `Constants` (818) | MapList<TableString→Int32> | 41 | 全为 `missile_lod` → 1 |
| `SubDepictionGenerators` (819) | List<→TMissileCarriageSubDepictionGenerator> | 389 | 全部恰好 1 项；382 个不同 generator |
| `SubDepictions` (885) | List<→TSubDepiction> | 737 | 1,209 条；378 个不同 TSubDepiction；长度 1:334/2:334/3:69 |

字段组合 13 种（覆盖全部 5,175）：仅 `DepictionAlternatives+Selector` 2,125；`+Actions+Operators` 1,775；`+Actions` 444；`+Actions+Operators+SubDepictions` 401；`+Actions+Operators+SubDepictions+SubDepictionGenerators` 309；`+Actions+Operators+SubDepictionGenerators` 47；`+Operators` 31；`+Actions+Operators+SubDepictions+SubDepictionGenerators+Constants` 20；`+Actions+Operators+SubDepictionGenerators+Constants` 13；`+Actions+Operators+SubDepictions+Constants` 5；`+Actions+Operators+Constants` 3；`+Operators+SubDepictions` 2。

### 2.2 Selector 族 × 字段（全量交叉表）

| Selector 类 | 不同对象 | 模板数 | DepictionAlternatives 形状 | Actions | Operators | SubDep | Gen | Const |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| `TWreckageAndLodSelector` | 1（#58999） | 1,832 | 6 条（1,831）+ 1 条（#114918） | 1,832 | 1,830 | 678 | 389 | 41 |
| `TLodSelector` | 1（#94256） | 828 | 4 条 high/mid/low/none | 801 | 767（全为 1 项） | 59 | 0 | 0 |
| `TDepictionMissileSelector` | 55 | 2,103 | 2 条 high/none | 0 | 0 | 0 | 0 | 0 |
| `TDebugDepictionSelector` | 1（#18562） | 390 | 1 条 high | 384 | 9 | 0 | 0 | 0 |
| `TDepictionPylonSelector` | 1（#102871） | 22 | 2 条 high/none | 0 | 0 | 0 | 0 | 0 |

- **Selector 的类几乎决定用途**（数据推断，不是官方文档）：TWreckage → 车辆/飞机主外观（6 档含残骸）；TLod → 步兵/乘员（4 档，无残骸）；Missile → 导弹弹体与固定翼起落架（high/none 显隐）；Debug → 单 high 的弹药/烟雾/火焰实体、少数直升机、光环；Pylon → 挂架（high/none）。
- **入口 owner**：TWreckage 的 1,829 个由 `TApparenceModelModuleDescriptor` 的 carrier 进入，另 3 个走无主 carrier（死链，见 §9）；TLod 的 742 个由 `TWeaponModelHolder` 的 carrier（步兵 GfxWeaponModel / GfxSecondaryWeaponModel）进入，86 个由 `TSubDepiction`；Debug 383 由 `TApparenceModelModuleDescriptor`、5 由 `THaloModuleDescriptor`、1 由 `TBaseUniteConstantes`、1 由 `TWeaponModelHolder` 的空模板 `#81340`；Missile 1,824 由 `TMissileCarriageSubDepictionMissileInfo` + 279 由 `TSubDepiction`；Pylon 22 由 `TDepictionPylonSet`。
- **TDebug 家族是什么**：`#18562`（无字段）被 390 个模板共用，绝大多数对应 `TUniteDescriptor` 里的 `Missile_*` / `Smoke_Fumi*` / `Fire_*` 特效实体（如 Missile_AIM9M_Sidewinder、Smoke_Fumi152mm、Fire_Napalm），另有 2 架使用它的直升机（Unit_AH1_Cobra_Sidewinder #20305、Unit_MI24_Hind #20417）；5 个 Halo 模板、1 个 `GfxPorteur_DistrictPointDeTir`、1 个共享空 GroupDepiction `#81340`。

### 2.3 全库特征数字

- `DepictionAlternatives` 合计 18,939 条 → **15,909 个不同 `TDepictionDescriptor`**；即全库 15,909 个 descriptor 逐个被用上。按对象数：1 个父模板 15,883、2 个 18、4 个 4、25 个 1（#94633）、26 个 1（#81200）、850 个 1（#94254）、2,103 个 1（#100742）。
- 模板 `SelectorId` **按引用次数**：high 5,175 / none 2,953 / mid 2,659 / low 2,659 / wreckedhigh 1,831 / wreckedmid 1,831 / wreckedlow 1,831。**按 descriptor 对象自身**：high 5,143 / mid 2,648 / low 2,631 / wreckedhigh 1,831 / wreckedmid 1,827 / wreckedlow 1,827 / none 2（差额来自被大量复用的 none/low 哨兵，#100742/#94254/#94633）。旧浅档的 `none 2` 是后一种口径。
- 有 Key 字段的 2,660 个模板（TWreckage 1,832 + TLod 828）：SelectorId 集合与 Selector 的 `*Key` 完全一致 **2,659/2,660**；唯一例外 **#114918**（TWreckage selector 有 6 个 key，alternatives 只有 high；其 carrier #114917 全库无入引用，死链）。
- 有 Operators 的 = TWreckage 1,830 + TLod 767 + Debug 9 = 2,606；其余 2,569 个没有（Missile 2,103 + Pylon 22 + TWreckage 2 + TLod 61 + Debug 381 = 2,569）。

## 3. 七个声明属性逐条

### 3.1 `DepictionAlternatives`（List<ObjectReference → TDepictionDescriptor>，5,175/5,175）

**含义**：LOD/状态备选。每项一条 `TDepictionDescriptor`：`SelectorId` 对应 Selector 发出的状态键，`MeshDescriptor→TResourceMultiMaterialMesh`，`DisabledOperators`（该档压掉的算子名）、`AdditionalMaterialTags`、`RequireOthersSkeleton` 都在这一层。
**全量**：18,939 条 → 15,909 个不同 descriptor；长度 6:1,831 / 4:828 / 2:2,125 / 1:391。组合共 4 种（§2.2）；无模板重复 SelectorId。
**改法**：加/删状态改这个 List，并让 `SelectorId` 与 Selector 的 `*Key` 一致；列表顺序是否有意义未验证（按 SelectorId 匹配）。先 clone descriptor 再改 MeshDescriptor；4 个共享哨兵（#100742 none×2,103、#94254 none×850、#81200 high×26、#94633 low×25）不可原地改。T-34 的 6 个 descriptor 引用数都是 1（独享）。
**与邻类分工**：阈值/Key 在 Selector；网格资源 path/mask 在 TResourceMultiMaterialMesh；`DisabledOperators`/`RequireOthersSkeleton` 在 descriptor。只改 template 本身不换模型。

### 3.2 `Selector`（ObjectReference，5,175/5,175）

**含义**：选择哪一条 alternative。五类的字段不同（详见 §5）：

- `TWreckageAndLodSelector`（1 个，#58999）：HighMidLimit 20000 / MidLowLimit 45000 / WreckedHighMidLimit 10000 / WreckedMidLowLimit 25000，HighKey=high / MidKey=mid / LowKey=low / WreckedHighKey=wreckedhigh / WreckedMidKey=wreckedmid / WreckedLowKey=wreckedlow，另含 Camera、CameraMoverManagerModernWarfare、OptionalLimit、CommandNameWhenOptionChanges=「DepictionDistanceToCameraBasedSelector::OnOptionChange」。**1,832 个模板共用**。
- `TLodSelector`（#94256，828 个模板）：HighMidLimit 20000 / MidLowLimit 125000 / LowNoneLimit 250000；HighKey=high / MidKey=mid / LowKey=low / NoneKey=none。无残骸档。
- `TDepictionMissileSelector`（55 个，2,103 个模板）：HighLimit / HighLimitFar / PhysicalProperty / Camera / CameraMoverManagerModernWarfare。54 个的 HighLimit/HighLimitFar=20000/60000；#100743 是 1000000/1000001 且 PhysicalProperty=`InShowRoom`（279 个起落架子外观用）。其余 54 个 PhysicalProperty = `tourelle{n}_missile_{m}`（逐枚导弹，1,824 条 MissileInfo）。
- `TDebugDepictionSelector`（#18562，390 个模板）：**无字段**；对应模板全部只有 high 一条。
- `TDepictionPylonSelector`（#102871，22 个模板）：HighLimit 20000 / HighLimitFar 60000，无 PhysicalProperty；对应 high/none。

**改法**：改阈值或键名一定要 clone（#58999 被 1,832 模板共用；#94256 828；#18562 390；55 个 missile selector 全部被用）。不要跨族换 Selector：换族要同时换 alternatives 的 SelectorId 集合并确认用途（6/4/2/1 键）。`PhysicalProperty` 需要模型侧同名物理状态（`tourelleN_missile_M` 只在 55 个选择器上出现；`InShowRoom` 被起落架使用）。阈值单位未实测。

### 3.3 `Actions`（MapList：List<TableString> → TSequencingActionHappening | TCompositeHappening | TSoundHappening，3,017/5,175）

**全量**：25,775 对；146 个不同键元组；881 个不同目标对象；同模板重复键 0；键段数 1:10,520 / 2:9,973 / 3:5,282；值类 TSequencingActionHappening 18,131 / TCompositeHappening 5,959 / TSoundHappening 1,685。

**键族（完整列见 §6）**：

| 键 | 段 | 次数 | 含义/配对 |
|---|---:|---:|---|
| `[weapon_effet_tag1..14, tir\|tir_c, 1..24]` | 3 | 5,282 | 车辆/飞机开火；与 `TMountedWeaponDescriptor.EffectTag` 同名 + `TirContinu` 选 tir/tir_c + 槽号 1..NbFX（3,660/3,660；3,657/3,660） |
| `[weapon, 1..5]` | 2 | 2,363 | 步兵（全在 TLod 族）；N=EffectTag 数字后缀；社区：1 主步枪 / 2 AT / 3 CQC 主武器 / 4 MG；5 仅 Unit_Senke |
| `[Stress_n, fumee_bateau\|fumee_noire]` | 2 | 7,610 | 压力/损伤烟；Stress_1/2 各 1,833；3–5 23；6–10 14（每个 N × 两种烟成对） |
| `[Fx_Cadavre_OnCrash]` / `[Fx_Cadavre_Fire]` / `[Fx_Cadavre_Sticker]` | 1 | 各 1,833 | 残骸事件 |
| `[fx_deplacement]` | 1 | 1,259 | 移动烟尘；与 Operator `fx_deplacement` 同名 |
| `[fx_deplacement_Amphibious]` / `[fx_Amphibious_Splash]` / `[fx_fire]` / `[fx_propulsion_on]` / `[fx_propulsion_off]` / `[fx_flare]` / `[leftVortex]` / `[rightVortex]` / `[reactor]` / `[FX_Helice_1]` / `[FX_Helice_2]` / `[chaleur1..3]` 等 | 1 | 436/404/369/360/360/307/281/281/281/262/262/82,54,… | 其余表现事件（直升机、两栖、着陆、热烟等）；见 §6 |

**按 Selector 族**：TWreckage 22,261 对（含所有 Stress/Cadavre 与车辆三键）；TLod 2,363（全是 `weapon,N`）；Debug 1,151（mostly other 1,117、weapon_effet 13、Stress 12、Cadavre 9）；Missile/Pylon 0。
**改法**：键是 `TableString` 的 List（不是字符串标量）；新增武器效果就在目标模板 Actions 追加/克隆 `[EffectTag,'tir'|'tir_c',槽号]` 与目标 happening 链；改挂载 EffectTag 必须同步首段。共享值先克隆（#59003–#59009 各 1,833；#59045 1,383；#59046 776；#59858 73；#59859 70；#59002 220）。**不要给 Missile 模板硬加 Actions**（2,103 个原版一条都没有）。步兵不是三键，是 `[weapon,N]`。`TirContinu=True→tir_c`；3 个 ProtoBatal 例外见 TMountedWeaponDescriptor 深档。

### 3.4 `Operators`（List<ObjectReference → OperatorDesc>，2,606/5,175）

**含义**：骨骼/车体表现算子的列表；每个对象是一种 operator（有 `OperatorId` 的按名，没有的按类）。控制炮塔轴、履带/车轮、悬挂、乘员骨架动画、旋翼、移动烟尘/声音、损伤烟、光环等。部分 `OperatorId` 与 `TDepictionDescriptor.DisabledOperators` 同名。

**全量**：14,168 项；196 个不同对象；16 类 → `TCosmeticTurretOperatorDesc` 1,876（106 对象）/ `MovementSound` 1,833（16 对象，15 被引）/ `SetToPose` 1,832（**仅 1 个对象 #58991，1,832 模板共用**）/ `MovementFX` 1,696 / `Hinge` 1,439 / `ChassisPorting` 1,260 / `StateDBWriter` 1,259 / `CaterpillarTrack` 776 / `SkeletalAnimation` 767 / `Wheels` 487 / `PointCloudProvider` 433 / `RotorPorting` 263 / `LaunchAction` 163 / `MvtCarousel` 38 / `DegatFX` 32 / `Halo` 14。长度 1:768（其中 767 个 TLod 模板都是 1 个骨骼动画）、3:102、7:602、8:431、9:307、10:102… 最大 19。

**改法**：改炮塔/轴线：clone 对应 `TCosmeticTurretOperatorDesc`，改 `ZAxisNode`/`YAxisNode`/`MinYAngle`/`MaxYAngle`（弧度）等；`OperatorId` 要与 `TTurretTwoAxisDescriptor.Tag` 一致（1,874/1,874）。加/删 operator 是 List 操作；要禁某档的算子改该 descriptor 的 `DisabledOperators`（不是删 Operators）。共享极重（#58991 1,832、#58997 1,263、#59042 776、#59083 500、#59082 479、#58993 409、#59334 384、#59203 51）→ 改前 clone。

### 3.5 `SubDepictions`（List<ObjectReference → TSubDepiction>，737/5,175）

**含义**：附加子外观（乘员/武器手/飞行员绑定、固定翼起落架）。每个 `TSubDepiction` 有 `Anchor`（骨骼名，可选）/ `IdName`（可选）→ `Depiction` 指向另一个 TDepictionTemplate（自己的 Selector/alternatives 等）。
**全量**：1,209 条；378 个不同 TSubDepiction（全库 382 个，4 个未被模板引用）；长度 1:334 / 2:334 / 3:69；只出现在 TWreckage（678）与 TLod（59）。
- **279 个固定翼起落架**：`IdName='Landing Gear'`、Anchor 空、Depiction→`TDepictionMissileSelector`（`PhysicalProperty=InShowRoom`）模板——军械库显示、实战飞行隐藏（rd_mod 记录）。
- **103 个有 Anchor**：Arme_1 60、Driver 17、Driver_2 7、Tireur_1 7、Tireur_Debout 7、Tireur_2 2、Pilot 1、Pilot2 1、Arme_2 1 → 全部走 TLodSelector 模板。
- 共享：#74519(Pilot) 被 392 个模板项用、#74520(Pilot2) 163、#59980(Driver) 58、#60086 31、#61112 26。
**改法**：追加一个 TSubDepiction（可复用原版；要改就 clone，并 clone 它指向的 template）。Anchor 必须匹配模型骨骼；起落架照抄 `IdName='Landing Gear'` + InShowRoom 模板，不要删掉 Anchor 为空的约定。T-34 没有 SubDepictions。

### 3.6 `SubDepictionGenerators`（List<ObjectReference → TMissileCarriageSubDepictionGenerator>，389/5,175）

**含义**：导弹载具的程序化子外观生成器：`Pylons→TMultiPylonSet`、`Missiles[]→TMissileCarriageSubDepictionMissileInfo`（WeaponIndex/MissileIndex/Depiction→弹体 template）、`MissileCarriageConnoisseur→`与 `TMissileCarriageModuleDescriptor.Connoisseur` 同一对象；由它生成挂架与逐枚弹体显隐。
**全量**：389 个模板恰好各 1 项 → 382 个 generator（#63625 被 8 个 HAWK 家族模板共用，其余 381 各 1）；只 TWreckage 族；389 个宿主全有 TMissileCarriageModuleDescriptor（382/382 generator 的 conn 对上 module）；`Pylons == conn.PylonSet` 389/389；346/382 的 `Missiles` 非空（36 空）；1,824 个 MissileInfo → 1,824 个互不相同的弹体模板。全库 489 个 MissileCarriage 单位里仅 389 个宿主有 generator。
**改法**：加/换导弹载具外观必须同步 `SubDepictionGenerators[0]` 与 MissileCarriage 模块的 Connoisseur/PylonSet（clone module→conn→WeaponInfos→generator→MissileInfo→弹体模板整链）。不是所有 MissileCarriage 单位都有。T-34 没有。

### 3.7 `Constants`（MapList<TableString → Int32>，41/5,175）

**全量**：41 模板（全 TWreckage），各 1 对；键全为 `missile_lod`，值全为 Int32 1。41 个宿主 40 个有 MissileCarriage（2K12 Kub/Buk/Hawk/Patriot/Chaparral/Neva/Shenav 等 SAM/导弹车；唯一无的是 Unit_M752_Lance_NL）；33 个同时有 SubDepictionGenerators。
**含义**：可能是导弹子外观的 LOD 开关，**语义/消费者未明**。无第二取值或别的键先例；不要乱加。验证见 DPT-T6。

## 4. T-34 #53658 全量清单

入口：`Unit_T34_85M #19914` → `Modules["ApparenceModel"]` → `TApparenceModelModuleDescriptor #28611`（ControllerName MainApparenceController, PickableObject True, GameplayBBoxBoneName Chassis）→ `Depiction #41578` → `TTimelyReceiverFactoryCarrier.DepictionTemplate #53658`。**入边只有 #41578 一条**。
`#53658` 只设 4/7 个字段（正常；无 SubDepictions/SubDepictionGenerators/Constants）。

**DepictionAlternatives[6]**

| # | SelectorId | descriptor | mesh | mesh FileName | DisabledOperators |
|---:|---|---:|---:|---|---:|
| 0 | `high` | #70657 | #87908 | `GameData:/Assets/3D/Units/RDA/T-34/T-34.Ase2NdfBin` | 0（无字段） |
| 1 | `mid` | #70658 | #87909 | `…/T-34_MID/T-34_MID.Ase2NdfBin` | 11 |
| 2 | `low` | #70659 | #87910 | `…/RDA/LODS/T-34_LOW.Ase2NdfBin` | 14 |
| 3 | `wreckedhigh` | #70660 | #87908（共用） | 同 high | 14 |
| 4 | `wreckedmid` | #70661 | #87909（共用） | 同 mid | 14 |
| 5 | `wreckedlow` | #70662 | #87910（共用） | 同 low | 14 |

- 3 个 mesh 的 `UsefulnessMask` 都=262146；6 条 descriptor 的 `AdditionalMaterialTags` 都=#18565（空标签）；T-34 的 6 个 descriptor 各自引用数 1（独享）。
- `mid` 的 11 个禁用名 = `physic_impact_effect`、`weapon_effet_tag1..4_physic_fire_effect`、`Chassis`、`Tracks`、`Wheels`、`chaleur1`、`chaleur2`、`chaleur3`；`low` 与 3 个 wrecked 在其上再加 `radar`、`fx_deplacement`、`fx_deplacement_Amphibious`。

**Selector #58999（TWreckageAndLodSelector）**

`HighMidLimit 20000.0`、`MidLowLimit 45000.0`、`WreckedHighMidLimit 10000.0`、`WreckedMidLowLimit 25000.0`；`HighKey "high"`、`MidKey "mid"`、`LowKey "low"`、`WreckedHighKey "wreckedhigh"`、`WreckedMidKey "wreckedmid"`、`WreckedLowKey "wreckedlow"`；另有 Camera / CameraMoverManagerModernWarfare / OptionalLimit（TRAN）与 `CommandNameWhenOptionChanges "DepictionDistanceToCameraBasedSelector::OnOptionChange"`。该 selector 被 1,832 个模板共用。

**Operators[8]**

| # | 对象 | 类 | 关键值 |
|---:|---:|---|---|
| 0 | #58991 | TCosmeticSetToPoseOperatorDesc | **0 个字段**；1,832 模板共用 |
| 1 | #59082 | TCosmeticTurretOperatorDesc | OperatorId `tourelle1`；ZAxisNode `Tourelle_01`·YAxisNode `Axe_Canon_01`；ZAxisPhysicalPropertyName `tourelle1`·YAxisPhysicalPropertyName `tourelle1axe`；MinY -0.1745329 rad (-10°)·MaxY 0.4363323 (25°) |
| 2 | #58993 | TCosmeticTurretOperatorDesc | `tourelle2`；`Tourelle_02` / `Axe_Canon_02`；`tourelle2` / `tourelle2axe`；-10° .. 45° (0.7853982) |
| 3 | #59334 | TCosmeticStateDBWriterOperatorDesc | Radius 780.0、Value 32、Mask 32、LevelBuildStateGeoDatabaseProxy TRAN[92] |
| 4 | #59083 | TCosmeticChassisPortingDesc | OperatorId `Chassis`；ChassisDescriptor → #81244 TGfxDescriptorChassis |
| 5 | #59042 | TCosmeticCaterpillarTrackOperatorDesc | OperatorId `Tracks`（只有 1 个字段） |
| 6 | #58997 | TCosmeticMovementFXOperatorDesc | OperatorId `fx_deplacement`；FXName `fx_deplacement` |
| 7 | #59203 | TCosmeticMovementSoundOperatorDesc | RunSound #18460、IdleAndStopSound #18462、RunInFadeVelocity 2.0、RunOutFadeVelocity 4.0、RunOutPitchToGo 0.8、RunOutPitchVelocity 0.4、IdleAndStopOutFadeVelocity 2.0、IdleAndStopTime 1.0 |

T-34 的 8 个 operator 全被别的模板共享（引用数：#58991 1832、#59082 479、#58993 409、#59334 384、#59083 500、#59042 776、#58997 1263、#59203 51）。

**Actions[11]**

| 键 | 目标 | 目标类型 | 被多少模板引用 |
|---|---|---:|---:|
| `[weapon_effet_tag1, tir, 1]` | #59858 | TCompositeHappening | 73 |
| `[weapon_effet_tag2, tir, 1]` | #59859 | TCompositeHappening | 70 |
| `[weapon_effet_tag3, tir_c, 1]` | #59002 | TCompositeHappening | 220 |
| `[Fx_Cadavre_OnCrash]` | #59003 | TSequencingActionHappening | 1,833 |
| `[Fx_Cadavre_Fire]` | #59004 | TSequencingActionHappening | 1,833 |
| `[Fx_Cadavre_Sticker]` | #59005 | TSequencingActionHappening | 1,833 |
| `[Stress_1, fumee_bateau]` | #59006 | TSequencingActionHappening | 1,833 |
| `[Stress_1, fumee_noire]` | #59007 | TSequencingActionHappening | 1,833 |
| `[Stress_2, fumee_bateau]` | #59008 | TSequencingActionHappening | 1,833 |
| `[Stress_2, fumee_noire]` | #59009 | TSequencingActionHappening | 1,833 |
| `[fx_deplacement]` | #59046 | TSequencingActionHappening | 776 |

## 5. 五类 Selector 对照与「族」的划分

| 类 | 全库对象 | 被模板引用（对象） | 关键字段 | 模板 alt | 谁用 |
|---|---:|---|---|---|---|
| `TWreckageAndLodSelector` | 1 | 1,832（#58999） | HighMid/MidLow 20000/45000；Wrecked 10000/25000；6 Key | 6 | 单位/飞机主外观（ApparenceModel） |
| `TLodSelector` | 1 | 828（#94256） | HighMid/MidLow/LowNone 20000/125000/250000；4 Key | 4 | 步兵武器模型（TWeaponModelHolder，742）+ 乘员（TSubDepiction，86） |
| `TDepictionMissileSelector` | 55 | 2,103（全用） | HighLimit/HighLimitFar 20000/60000 ×54、1000000/1000001（InShowRoom）；PhysicalProperty | 2 | 导弹弹体（1,824 MissileInfo）+ 起落架（279 TSubDepiction） |
| `TDebugDepictionSelector` | 1 | 390（#18562） | 0 字段 | 1 | 特效实体（Missile_/Smoke_/Fire_）、2 架直升机、Halo、GfxPorteur、空 GroupDepiction |
| `TDepictionPylonSelector` | 1 | 22（#102871） | HighLimit 20000 / HighLimitFar 60000 | 2 | 挂架（TDepictionPylonSet） |

- `#100743`（PhysicalProperty=`InShowRoom`）**不是未使用**：它是 55 个 missile selector 中唯一被 279 个起落架 `TSubDepiction` 引用的那个（所有 55 个都被用）。其余 54 个被 1,824 条 MissileInfo 引用。
- `TDepictionMissileSelector` 55 个的 PhysicalProperty 各不相同：1 个 InShowRoom（279 模板）+ 54 个 `tourelle{WeaponIndex}_missile_{MissileIndex}`（1,824 模板）；后者字符串只出现在这些 selector 上。
- `TDepictionPylonSelector` 只有 1 个对象 #102871、22 个模板；`TDepictionPylonSet.Pylons` 引用 22 个模板——正是这 22 个。
- `TDebugDepictionSelector` 是**零字段**对象 #18562，390 个模板共用；它对应的模板全部只有 high 一条（无其他状态）；引擎怎么选只能猜（估计恒选 high）。

## 6. Actions 键词表与跨类匹配

### 6.1 三键（车辆/飞机开火）——5,282 对

`[EffectTag, "tir"|"tir_c", 槽号]`。EffectTag 前缀 `weapon_effet_tag1..14`，第二段只有 tir 3,587 / tir_c 1,695，第三段 1..24（1 有 3,669 次、2 852、3 244、4 236…）。全在 5,282 个三键中。

- 匹配规则（由 TMountedWeaponDescriptor / TTurretTwoAxisDescriptor 深档全量核对）：挂载 `EffectTag` 第一段 3,660/3,660 在单位模板 Actions 命中；`TirContinu=True → tir_c`、未写 → `tir` 符合 3,657/3,660；槽号最大值 == 炮塔 NbFX（1,198 个纯双轴单位）。
- 3 个例外（ProtoBatal_PACT #20282 两条、ProtoBatal_OTAN #20281 一条）是 tir/tir_c 不匹配但仍命中首段，原档认为可能回退或沿用旧模板。
- 三个 T-34 键：#59858/#59859/#59002（§4）；其中 #59002 是 `tir_c`，对应 #70665 的 `TirContinu=True`。
- 改：`weapon_effet_tagN` 不是任意字符串——改挂载 EffectTag 就要在 Actions 中出现同首段，否则开火特效/声音消失（未实测）；要新效果就克隆 template 并加键/克隆目标链。

### 6.2 两键——[weapon,N] 2,363 对 + [Stress_n, fumees] 7,610 对

- `[weapon, 1..5]`：全部在 TLodSelector 模板（步兵），不在 TWreckage 车辆上；1:696、2:485、3:733、4:447、5:2。社区速查表把 1–4 解释为 primary rifle / AT / CQC primary / MG；数据与 TTurretInfanterieDescriptor 深档的 EffectTag 数字后缀核对：230 单位完全相等、142 单位子集、0 反例；N=5 仅 Unit_Senke。
- `[Stress_1..10, fumee_bateau|fumee_noire]`：Stress_1/2 各 1,833（两种烟成对），3–5 各 23，6–10 各 14（共 7,610）。`fumee_bateau` 字面“船烟”，实际车辆也用；未验证哪种是白/黑烟。

### 6.3 单键（主要）

`Fx_Cadavre_OnCrash` / `Fx_Cadavre_Fire` / `Fx_Cadavre_Sticker` 各 1,833；`fx_deplacement` 1,259；`fx_deplacement_Amphibious` 436；`fx_Amphibious_Splash` 404；`fx_fire` 369；`fx_propulsion_on`/`fx_propulsion_off` 各 360；`fx_flare` 307；`leftVortex`/`rightVortex`/`reactor` 各 281；`FX_Helice_1`/`FX_Helice_2` 各 262；`chaleur1` 82、`chaleur2` 54、`chaleur3` 1 等。
与 OperatorId 关系（只读旁证）：全库 32 个 OperatorId 中只有 4 个同时是 Actions 首段 token——`fx_deplacement` 1,263、`fx_deplacement_Amphibious` 433、`chaleur1` 97、`chaleur2` 65。其余如 `Chassis`/`Tracks`/`Wheels`/`tourelle1`/`biped`/`Rotors` 等只在 Operators 里。

### 6.4 跨类硬约束（汇总）

| 约束 | 覆盖 | 依据 |
|---|---:|---|
| `TMountedWeaponDescriptor.EffectTag` 第一段 ∈ 本单位模板 Actions 首段 | 3,660/3,660（1,636 单位） | TMountedWeaponDescriptor 深档 §5 |
| `TirContinu` → tir_c / 未写 → tir | 3,657/3,660 | 同上（3 个 ProtoBatal 例外） |
| `[weapon_effet_tag*,tir|c,槽]` 槽号 ≤ 炮塔 `NbFX`，max == NbFX | 807/807（TTU 炮座）、1,198 个纯双轴 | TTurretTwoAxisDescriptor / TTurretUnitDescriptor 深档 |
| 步兵 `EffectTag` 后缀 N ↔ `[weapon,N]` 第二段 | 230 完全相等、142 子集、0 反例 | TTurretInfanterieDescriptor 深档 §2.1C |
| `TTurretTwoAxisDescriptor.Tag` ↔ 同模板 `Operators[].OperatorId` | 1,874/1,874（1,873 Turret + 1 Hinge） | TTurretTwoAxisDescriptor 深档 |
| `TDepictionDescriptor.SelectorId` ↔ Selector Key | 2,659/2,660（唯一 #114918） | 本档全量 |

## 7. 共享对象清单（改前必须克隆）

| 对象 | 类 | 被多少模板引用 | 备注 |
|---|---:|---:|---|
| #58999 | TWreckageAndLodSelector | 1,832 | 全库唯一 |
| #94256 | TLodSelector | 828 | 全库唯一 |
| #18562 | TDebugDepictionSelector | 390 | 全库唯一，0 字段 |
| #100743 | TDepictionMissileSelector | 279 | PhysicalProperty=InShowRoom（起落架） |
| #105065 / #105067 / #103499 / #103501 | TDepictionMissileSelector | 253 / 246 / 195 / 193 | 导弹 |
| #59003–#59009 | TSequencingActionHappening | 各 1,833 | 3 Cadavre + Stress×2 烟 ×2 |
| #59045 | TSoundHappening | 1,383 | |
| #59046 | TSequencingActionHappening | 776 | fx_deplacement |
| #58991 | TCosmeticSetToPoseOperatorDesc | 1,832 | 0 字段，仅 1 个对象 |
| #58997 | TCosmeticMovementFXOperatorDesc | 1,263 | |
| #59042 | TCosmeticCaterpillarTrackOperatorDesc | 776 | Tracks |
| #59083 | TCosmeticChassisPortingDesc | 500 | Chassis |
| #59082 / #58993 | TCosmeticTurretOperatorDesc | 479 / 409 | tourelle1/2 |
| #59334 | TCosmeticStateDBWriterOperatorDesc | 384 | |
| #100742 | TDepictionDescriptor（none） | 2,103 | 共享哨兵 |
| #94254 | TDepictionDescriptor（none） | 850 | 共享哨兵（RequireOthersSkeleton=True） |
| #81200 | TDepictionDescriptor（high） | 26 | |
| #94633 | TDepictionDescriptor（low） | 25 | RequireOthersSkeleton=True |
| #74519 / #74520 | TSubDepiction（Pilot/Pilot2） | 392 / 163 | |
| #63625 | TMissileCarriageSubDepictionGenerator | 8 | HAWK 家族 |
| #59858 / #59859 / #59002 | TCompositeHappening | 73 / 70 / 220 | T-34 的三个开火目标也共享 |
| #59203 | TCosmeticMovementSoundOperatorDesc | 51 | T-34 的移动声音 |

- Descriptor 共享分布：15,909 个对象中 15,883 个只被 1 模板用；18 个 ×2、4 个 ×4、其余 4 个为 25/26/850/2,103。T-34 的 6 个描述符独享，但共享 3 个 mesh 与 #18565。
- Operator 共享：196 个 operator 对象中 89 个只被 1 模板用；Top 见上表。
- Actions 目标：881 个对象中 287 个只被 1 模板用；top 见上表。
- SubDepiction：378 个被引 TSubDepiction。

**克隆清单（T-34 外观→自己一套）**：carrier #41578 → template #53658 → 6×TDepictionDescriptor #70657..#70662 → （若换模型）3×TResourceMultiMaterialMesh #87908/#87909/#87910 → （若改阈值/键）selector #58999（+可能 3 个 TRAN 引用）→ （若改骨骼）8 个 operator → （若改特效/声音）11 条 action 目标（及其子树）→ （若改乘员/挂架）SubDepiction / generator 链。`core/unit_editor.py clone-module` 只深拷自身 props、引用仍指原对象；`core/deep_clone.py` 的 CLONE_CLASSES 不含 carrier/template/descriptor/mesh，不可指望整单位深克隆。

## 8. 怎么用 / 怎么改

1. **只换模型**：克隆 template + 6 个 descriptor；改 descriptor.MeshDescriptor 为新的 TResourceMultiMaterialMesh（FileName=`…/*.Ase2NdfBin`、UsefulnessMask 同原值）。只改 high 会让 mid/low/wrecked 仍画旧模型；改 live 的 mesh 对象会同时改 wrecked（共用）。
2. **改 LOD 阈值**：克隆 selector #58999，改 HighMidLimit/MidLowLimit/WreckedHighMidLimit/WreckedMidLowLimit（#94256 则 HighMidLimit/MidLowLimit/LowNoneLimit）；**不要改共享的 #58999**（1,832 模板）。Key 名不用动（除非改 SelectorId）。
3. **加/改武器开火**：保持 `TMountedWeaponDescriptor.EffectTag` = Actions 三键首段；普通开火 `tir`，`TirContinu=True` 用 `tir_c`；第三段 1..NbFX（TTurretTwoAxisDescriptor.NbFX）连续。没有就克隆 template 并追加/克隆 `[tag, tir|tir_c, 槽]` → TCompositeHappening 链；共享 happening 必须 clone。
4. **改炮塔/移动表现**：克隆对应 operator（Turret 改 ZAxisNode/YAxisNode/角度；ChassisPorting 改 ChassisDescriptor→TGfxDescriptorChassis；MovementSound 改 RunSound/IdleAndStopSound；MovementFX 改 FXName）。OperatorId 要等于 TTurretTwoAxisDescriptor.Tag。
5. **加乘员/起落架**：在模板加 SubDepictions → 一个 TSubDepiction（Anchor=骨骼名；起落架用 IdName='Landing Gear'、Anchor 空、InShowRoom 的 missile selector 模板）。要改其表现就 clone TSubDepiction 与其 Depiction template。
6. **加导弹载具外观**：主模板挂 SubDepictionGenerators（恰好 1）+ 与 MissileCarriageModuleDescriptor.Connoisseur/PylonSet 对齐；按 TMissileCarriage 深档 clone 全链。
7. **Constants**：只有 41 个 SAM/导弹车模板有 `{missile_lod:1}`，没有其它键；克隆时原样保留，除测试外不要加。
8. **不要**：不要用裸字符串写 Actions 键；不要给 Missile 模板加 Actions/Operators；不要把 `[weapon,N]` 的步兵模板套进车辆三键规则；不要把 TDebug 的一档 high 当通用做法；不要原地改共享对象。

## 9. 坑（Pitfalls）

1. **共享选择器**：#58999 被 1,832 个模板共用，改它会改 1,832 个载具的 LOD/残骸切换（#94256 828、#18562 390、#100743 279、#105065 253…）。必须 clone。
2. **共享 descriptor**：#100742（none，2,103 个父）、#94254（none，850）、#81200（high，26）、#94633（low，25）。其中 #94254/#94633 的 MeshDescriptor 缺省、RequireOthersSkeleton=True。先 clone。
3. **live 与 wrecked 共用 mesh**：T-34 的 #70657/#70660 都→#87908，#70658/#70661→#87909，#70659/#70662→#87910。全库 high↔wreckedhigh 1,831、mid↔wreckedmid 1,827、low↔wreckedlow 1,827、high=mid 18 对。改 mesh 时残骸同步变。
4. **共享 operator**：196 个对象被 14,168 次引用；T-34 的 8 个全部共享（#58991 1,832、#58997 1,263、#59042 776、#59083 500、#59082 479、#58993 409、#59334 384、#59203 51）。
5. **共享 happening**：#59003–#59009 各 1,833、#59046 776、#59002 220、#59858 73、#59859 70。T-34 这三个开火目标也共享，改子树波及别的单位。
6. **Actions 键必须是 List<TableString>**：`[EffectTag, tir, 1]` / `[weapon, 2]` / `[Stress_1, fumee_bateau]` / `[Fx_Cadavre_OnCrash]`；不是裸字符串；同模板重复键 0。
7. **`EffectTag` ↔ Actions 硬匹配**：3,660/3,660 命中；`TirContinu=True→tir_c`、未写→`tir` 3,657/3,660；3 个 ProtoBatal 例外。只改挂载不补模板没有新 FX。
8. **步兵 ≠ 车辆**：TLod 族（828 个）的 Actions 是 `[weapon,N]`（2,363 对，全在 TLod），不是 `[weapon_effet_tagN,tir|tir_c,槽]`；N 与 EffectTag 后缀对应（1 主步枪/2 AT/3 CQC/4 MG；5 仅 Unit_Senke）。
9. **TDepictionMissileSelector 不只给导弹**：#100743（PhysicalProperty=InShowRoom）被 279 个固定翼起落架 TSubDepiction 用；其余 54 个才对应 1,824 条 MissileInfo。别把它当未用。
10. **SubDepictions 两种形态**：279 个起落架（Anchor 空 + IdName='Landing Gear' + InShowRoom 模板）vs 103 个乘员（Anchor：Arme_1/Driver/Tireur/Pilot… + TLod 模板）。混用会在错误的位置/不显示。
11. **generator 强绑定**：389 个有 generator 的宿主全部有 MissileCarriage，`Pylons==conn.PylonSet` 389/389；全库 489 个 MissileCarriage 单位仅 389 个有 generator（#63625 被 8 个 HAWK 家族共用）。无 MissileCarriage 的 T-34 没有。
12. **Constants 只有 `missile_lod=1`**：41 个模板全是 SAM/导弹车（40/41 有 MissileCarriage）；无第二取值先例；语义未知，别乱加。
13. **DisabledOperators 不是 Operators 的镜像**：123,257 条里只有 20,558 条（16.7%）能在同模板 OperatorId 找到同名；102,699 条是 `physic_impact_effect` / `weapon_effet_tagN_physic_fire_effect` 等无 Operator 对象的引擎名（各 9,139 次）。别据此反推 Operators；拼错/删掉后果未知。
14. **Selector 与 alternatives 要同族**：TWreckage 6 key、TLod 4 key、Missile/Pylon 2 key、Debug 1 key。2,660 个有 Key 段唯一例外 #114918（TWreckage 6 key 却只有 high；carrier #114917 无入引用、死链）；另 2 个无 Operators 的 TWreckage 模板 #114997/#115008（carrier #114996/#115007，也无入引用）也是隔离边界样本。不要照抄当规范。
15. **别用整单位深克隆**：`core/deep_clone.py` 的 `CLONE_CLASSES` 不含 TTimelyReceiverFactoryCarrier/TDepictionTemplate/TDepictionDescriptor/TResourceMultiMaterialMesh（TApparenceModel 深档有据）。编辑器 clone-module 只深拷自身 props；引用仍指原对象。
16. **#53658 只设 4/7 字段**（无 SubDepictions/Generators/Constants）是正常；加这些字段前先确认用途。TDepictionTemplate 只是入口，阈值在 Selector、网格在 Descriptor→Mesh、事件在 Happening 子树。

## 10. 未决问题（open_questions）

1. **LOD 阈值单位**：HighMidLimit 20000 / MidLowLimit 45000 / Wrecked 10000/25000，TLod 的 20000/125000/250000，Missile/Pylon 的 20000/60000——是米、厘米还是引擎距离？比较是 < 还是 ≤？残骸阈值是否独立套用？未实测。
2. **缺 SelectorId 时怎么回退**：唯一真实样本 #114918（TWreckage 6 key、只有 high）与 390 个 Debug 模板（仅 high）；引擎选不到时取 nearest high、消失还是取其它键未知。
3. **Constants.missile_lod=1 的消费者/语义**：41 个全是 SAM/导弹车（40/41 有 MissileCarriage、33/41 有 generator）；是否控制导弹/发射装置 LOD、0/缺省差异未知。
4. **PhysicalProperty 的读者**：`tourelleN_missile_M` 只在 55 个 missile selector 上出现；是骨架物理属性还是 gameplay 状态？何时赋值、发射后何时隐藏？`InShowRoom` 为何也在此类里，只有起落架配置旁证。
5. **TDebugDepictionSelector 为什么叫 Debug**：零字段 #18562，390 模板共用（383 TApparenceModel：多为 Missile_/Smoke_Fumi_/Fire_ 实体 + 2 架直升机；5 Halo；1 GfxPorteur；1 空 GroupDepiction）。怎么选择、是否真的恒 high、是否遗留，未知。
6. **DisabledOperators 机制**：102,699/123,257 名字没有同模板 Operator 对象；引擎按什么表注册 `physic_impact_effect`、`weapon_effet_tag1..4_physic_fire_effect`？缺省与空 List 等价吗？拼错怎样？
7. **Stress_n 与 fumees**：Stress 1..10 的触发阈值、`fumee_bateau`/`fumee_noire` 两色对应关系、为什么 ship 名用于车辆，均未验证。
8. **单键 Actions 的触发时机**：`fx_propulsion_on/off`、`fx_flare`、`leftVortex`/`rightVortex`、`reactor`、`FX_Helice_1/2`、`chaleur1..3`、`fx_fire`、`fx_Amphibious_Splash` 等；哪些是 Operator 名、哪些是事件名未逐个验证。
9. **8 个无 generator 的 Constants 宿主**（5 个有 SubDep、3 个都没有）为什么仍有 `missile_lod`；是否其它地方也有 `missile_lod` 的默认读取。
10. **carrier 共享**：2,968 个 carrier 的 4,336 条入引用（ApparenceModel 2,216、TWeaponModelHolder 1,114、Halo 5、TBaseUniteConstantes 1；3 个无入引用含 #114917）。carrier 的共享语义与去重规律未展开（不是本类模板共享）。
11. **3 个死模板**（#114918/#114997/#115008）与 3 个无主 carrier 是开发遗留还是引擎按 id 可达？全库对象图扫描无引用，无法证明引擎不直读。
12. **SubDepictions 的 4 个未被模板引用的 TSubDepiction**（378/382）是什么、是否死数据。
13. **起落架 InShowRoom 的实战规则**：军械库正常显示、实战隐藏来自 rd_mod 记录，本轮未实测；103 个 Anchor 乘员模板为何全走 TLodSelector 族未逐个解。

## 11. 实验规格（全部 `not_run`，由 lead 统一通道执行；本次未启动游戏）

| id | 要做什么 | 预期/验证 |
|---|---|---|
| DPT-T1 | clone #53658；DepictionAlternatives 只留克隆的 #70657(high)（另组只删 low）；接回 T-34 克隆 carrier | 只剩 high 时缺 key 是回退 high 还是远距消失；用真实 #114918 旁证 |
| DPT-T2 | clone #58999（勿改共享）并改 HighMidLimit 20000→5000 / MidLowLimit 45000→10000（另组 clone #94256 改 LowNoneLimit） | LOD 切换提前/消失；验证阈值单位、比较方向与等号 |
| DPT-T3 | clone #53658，改 Actions 键 `[weapon_effet_tag1,tir,1]` 的名字（或把挂载 #70663.EffectTag 改 weapon_effet_tag9） | 主炮 FX/声音丢失或错槽、伤害/弹道不变；改回恢复 → 硬匹配 |
| DPT-T4 | clone #53658 + 两个炮塔 operator；改 OperatorId/ZAxisNode/YAxisNode 或删 operator | 对应炮塔不转/错位；验证 OperatorId↔Tag、骨骼名约束 |
| DPT-T5 | clone #70659(low)，从 DisabledOperators 删 radar/fx_deplacement/fx_deplacement_Amphibious | 低模上雷达/移动尘重新出现；验证 DisabledOperators 是 LOD 算子开关 |
| DPT-T6 | clone Unit_2K12_Kub #18634（template #47363）：删 Constants / 改值；另把 `{missile_lod:1}` 加到同类/非同类模板 | 是否只影响含导弹子外观的宿主；确认 missile_lod 语义 |
| DPT-T7 | clone 起落架 TSubDepiction #77137 + template（selector #100743, InShowRoom）；改 PhysicalProperty 或 HighLimit | 起落架在实战显示/一直接可见；验证 InShowRoom 与 HighLimit 语义 |
| DPT-T8 | 给 T-34 克隆模板追加 Anchor='Driver' 的 TSubDepiction（clone #59980→TLod 乘员模板，先查骨名） | 指定骨点出现乘员并随 LOD 切换；验证 Anchor 语义 |
| DPT-T9 | clone 一个 MissileCarriage 宿主整链，改 generator.Missiles 少一项或换 Pylons | 少一枚可见弹体/换挂架；验证 generator 与 conn/PylonSet 同步 |
| DPT-T10 | clone 步兵 GfxWeaponModel 模板（TLod 族），删 `[weapon,2]` 但保留挂载 EffectTag | AT 开火特效消失、其它武器不受影响；验证 `[weapon,N]` |

## 12. 证据与来源

**数据重算**（`data/ndf/everything.ndfbin`，126,019 对象 / 375 类，只读；`core/ndf.py` + `core/ndf_explore.Model`；385,763 条 ObjectReference）：

- 5,175 实例；7 个声明属性（PROP id 325/326/327/761/818/819/885）；与 `schema_reference.json` objects=5175 一致。字段填充见 §2.1；13 种字段组合覆盖全部。
- Selector 5 类 59 个对象：TWreckage 1,832 / TLod 828 / Debug 390 / Missile 2,103（55 个全用）/ Pylon 22。共享与入边见 §1、§5、§7。
- Alternatives 18,939 条 → 15,909 个不同 descriptor；长度 6:1,831 / 4:828 / 2:2,125 / 1:391；4 种 SelectorId 组合。
- Actions 25,775 对 / 146 键 / 881 目标；键长 1:10,520 / 2:9,973 / 3:5,282；值类 18,131 / 5,959 / 1,685。
- Operators 14,168 项 / 196 对象 / 16 类；SubDepictions 1,209 / 378；Generators 389 / 382；Constants 41。
- 全部读过的对象 id 与计数的完整清单在 JSON 的 `evidence`（25 条）里。核心交叉核对与 `docs/modules/deep/TDepictionDescriptor.md`（姊妹档）一致：15,909 descriptor、26 个共享对象、DisabledOperators 16.7% 同名率、#100742/#94254 父子数等。

**社区/仓库文档**（完整清单见 JSON `sources` 20 条）：

- `docs/modules/03-visual.md` §TDepictionTemplate / T-34 链（浅层底稿；本档按 5,175 全量重算、区分了 SelectorId「引用次数」与「对象数」两种口径）
- `docs/modules/deep/TApparenceModelModuleDescriptor.md`（T-34 入口链）；`TMissileCarriageModuleDescriptor.md` §3.3–3.4（generator→MissileInfo→导弹模板）；`TTurretInfanterieDescriptor.md` §2.1C（`[weapon,N]`）；`TTurretTwoAxisDescriptor.md`（`tir`/`tir_c`、NbFX、Tag↔OperatorId）；`TMountedWeaponDescriptor.md` §5（EffectTag 3,660/3,660）；`TDepictionDescriptor.md`（descriptor 类全量）
- `docs/UNIT_AUTHORING_GUIDE.md` §3.7、§4.4–4.5；`docs/NDF_DATA_GRAMMAR.md` §3.2、§5.1；`docs/SCRIPTING.md` §2；`docs/UNIT_SCHEMA.md`
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（Models and LODs：Importing on a LOD row replaces that LOD；Animation；无本类字段）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md` §10（结构分层；骨骼名硬约束）；`rd_mod-src/tank_model_creation.md`（Turret operator 的 ZAxisNode/YAxisNode；weapon_effet_tag）；`rd_mod-src/model.md`（同 EffectTag 多挂载触发构建拒绝、weapon_effet_tag4/5 别名）；`rd_mod-src/development/logs/2026-12-08-model-refinement.md`（TDepictionMissileSelector 读物理状态、Anchor=Pilot 的 TSubDepiction）；`rd_mod-src/AGENTS.md`（固定翼起落架子外观，InShowRoom，实战隐藏）
- [TK3600's cheat sheets（GitHub wiki 镜像）](https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets)：步兵 Actions 4 effects = 1 primary rifle, 2 AT, 3 CQC primary, 4 MG；all missile types don't have TCompositeHappening in appearancemodel action；MLRS 外观须匹配 CompositeAction
- [Steam 讨论 help for modding](https://steamcommunity.com/app/251060/discussions/0/558752450924292432)：ApparenceModel > Depiction > DepictionTemplate > SubDepictionGenerators > TMissileCarriageSubDepictionGenerator → MissileInfo.Depiction → DepictionAlternatives[0] → MeshDescriptor；MissileIndex 顺序（本机直连超时，仅搜索摘要；旧档也有引用）
- web_search（2026-12-21）关键词：TDepictionTemplate / DepictionAlternatives / TWreckageAndLodSelector / TLodSelector / TMissileCarriageSubDepictionGenerator / WGRD modding DepictionTemplate Actions Operators —— 只返回 Steam 帖、TK3600 wiki、rd_mod/DATA_MODEL，未找到引擎级字段文档。

**一句话结论**：`TDepictionTemplate` 是外观的调度总表——选哪条 LOD（Selector + DepictionAlternatives）、哪套骨骼算子（Operators）、哪些字符串键事件（Actions）、挂哪些附加件（SubDepictions/Generators）和 41 个 `missile_lod` 常量；改它之前先查共享计数、克隆后再改，并按 Selector 族/SelectorId/EffectTag 三套键对齐。
