# TAreaEffect · 区域效果（战略层区域材质）（深度档案）

> 状态：`needs_test`（静态数据 + 文档 + 引擎字符串研究完成，**未进游戏**） · 置信度：**推测**（结构/计数 100% 确定；运行时语义与材质解析为高置信推断）
> 作者：`deep-areaeffect` · 2026-12-21
> 主数据：`data/ndf/everything.ndfbin`（26 个实例，本档案的 26 口径）＋ `data/reports/schema_reference.json`。
> 跨文件旁证：`pc/ndf/patchable/ui/components.ndfbin`（9 个）、271 个 `scenario/.../mapia.ndfbin` 各 1 个、`pc/ndf/nonpatchable/system3d/shaders.ndfbin`。
> **没有启动游戏；tests 全部是待执行实验规格（`not_run`）。**

---

## 0. 一句话

`TAreaEffect` 是战略层（动态战役 / 战略地图）的**区域覆盖材质叶子**：唯一声明属性 `MeshMaterial` 是 TRAN 名称引用（4 字节下标，不是对象指针）；它**没有半径、持续、伤害、压制**，不是战斗层的 AoE。26 个实例全部只有这一列，26 个值互不相同，被 5 个战略层对象以 27 条入边引用，只有 `#113868` 无入边。全 VFS 同 schema 的类共 306 个实例 / 273 个 NDF 文件（26 + 9 UI + 271 scenario）。

**先纠正名字带来的误解：**
- `schema_reference.json` 只有 `MeshMaterial` 一个字段，类型 `TransTableReference`，26/26 填充（fill 1.0）。
- 真正的武器溅射在 `TAmmunition.RadiusSplashPhysicalDamages / RadiusSplashSuppressDamages / PhysicalDamages / SuppressDamages`；烟雾在 `TSmokeModuleDescriptor.Radius / TimeToLive`。**这些字段都不在 TAreaEffect 上。**
- 26 个实例的 27 条入边**全部来自战略层对象**：
  - `TStrategicActionConstantsDescriptor` #23 的 11 种战略行动 × 2 阵营 `*_Effect_Otan/Pacte`（22 条）；
  - `TCommandementZoneManagerDescriptor`（`AreaDefaultEffect`、`AreaBlockedZoneEffect`）、`TDeploiementZoneManagerDescriptor`、`TScriptZoneManagerDescriptor`、`TStrategicMapZoneManagerDescriptor_MW`（5 条）。
- 没有 `TUniteAuSolDescriptor` / `TTypeUnitModuleDescriptor` / `TTurret*` / `TAmmunition` / 模块描述符引用它。`Unit_T34_85M #19914` 的对象图不可达。

---

## 1. 它做什么：战略层区域覆盖的材质配置

### 1.1 数据给出的图景

```text
TGamePhaseManagerDescriptor #18571
  ├─ GamePhaseDescriptorList[0] → TWargameGamePhaseDescriptor #18572
  │     └─ ZoneManagerDescriptor → TCommandementZoneManagerDescriptor #18574
  │            ├─ AreaDefaultEffect  → TAreaEffect #18580  (Everything)
  │            └─ AreaBlockedZoneEffect → TAreaEffect #18581 (FX_Fumigene)
  ├─ GamePhaseDescriptorList[1] → TDeploiementGamePhaseDescriptor #18573
  │     └─ ZoneManagerDescriptor → TDeploiementZoneManagerDescriptor #18575
  │            └─ AreaDefaultEffect  → TAreaEffect #18580  (共用)
  └─ (GamePhaseManagerDescriptor 本身 0 入边，类单例)

TWorldInterface #115030
  └─ ScriptZoneManagerDescriptor → TScriptZoneManagerDescriptor #115036
        └─ AreaDefaultEffect → TAreaEffect #18580  (共用)

TStrategicActionConstantsDescriptor #23 (0 入边，top 单例)
  ├─ ReconnaissanceAerienne_Effect_Otan → #24 … MouilleursDeMine_Effect_Otan → #34  (11 条)
  └─ ReconnaissanceAerienne_Effect_Pacte → #35 … MouilleursDeMine_Effect_Pacte → #45 (11 条)

TStrategicMapZoneManagerDescriptor_MW #115089 (0 入边，top 单例)
  └─ AreaDefaultEffect → TAreaEffect #115090 (GlobalFreeTypeGenerator)

[另一个 NDF 文件] TUIWargameStrategicResources #2434
  └─ ZoneColorResources → TUIStrategicZoneColorResources #2442
        ├─ ColorByRoad / ZoneInConflit / ZoneInConflitHighlighted / ZoneHighlighted
        └─ TUIStrategicZoneColorDescription #2471–#2479
              └─ AreaEffect → TAreaEffect #2492–#2500  (ui/components.ndfbin)

[scenario 文件] TWorldDistrictModernWarfare.DefaultEffect
  └─ TAreaEffect (1 个/文件，DistrictZoneManagerProxy)  ← 271 个 mapia.ndfbin
```

### 1.2 它不是战斗 AoE：字段对照

| 你可能想找的“区域效果” | 实际在哪 | 证据（schema_reference 计数） |
|---|---|---|
| 物理溅射半径 | `TAmmunition.RadiusSplashPhysicalDamages` (Float32) | 2052 / 2092 填 |
| 压制溅射半径 | `TAmmunition.RadiusSplashSuppressDamages` (Float32) | 2055 / 2092 填 |
| 物理伤害 / 压制伤害 | `TAmmunition.PhysicalDamages` / `SuppressDamages` | 1996 / 2092、1964 / 2092 填 |
| 烟雾半径 / 时长 | `TSmokeModuleDescriptor.Radius` / `TimeToLive` | 12 / 12 填 |
| **区域叠层用什么材质画** | **`TAreaEffect.MeshMaterial`** | **26 / 26 填** |

`TAreaEffect` 一列也没有：“Radius / Duration / TimeToLive / Damage / Suppress / Area / Effect” 这些字段都不存在——类表只声明 1 个属性。

### 1.3 为什么说它“是战略层区域材质”

1. **消费者字段名**：22 个 `*_Effect_Otan/Pacte`、`AreaDefaultEffect`、`AreaBlockedZoneEffect`、`TUIStrategicZoneColorDescription.AreaEffect`、`TWorldDistrictModernWarfare.DefaultEffect`、`AreaManagerProxy` 都是区域/战略层概念。
2. **值本身**：11 个 `Material_DynamicCampaign_Area_Effect__<行动>`；`FX_Fumigene`（烟幕）、`Material_FeedbackSelection_Highlight`（选中高亮）、`Everything`、`Visibility`、`AllRanges`、`Zoom1234`、`ZoomSelection` 等明显的显示/区域效果 token。
3. **shaders.ndfbin 里成套对应**：`Material_DynamicCampaign_Area_Effect__Otan__<行动>` / `__Pacte__<行动>` 共 27 个 `TMeshMaterial`（11 种行动 × 2 阵营，另 satelite×2、reco_commando×2、conflit）。行动名（reco_aerienne、frappe_aerienne、biohazard、nucleaire、raid_commando、raid_loups、vehicule_camo、raid_mouilleurs…）和 11 个战略行动一一对得上。
4. **引擎旁证**：
   - `archive/shelved/reverse_engineering/re_rtti.txt` 有 `.?AVTAreaEffect@Eugen@@`（01EA2690）、`TPropertyTraits<refptr<VTAreaEffect>>`（01ED0AE0 等）、`TPropertyFastAndDumbReadWriteField<PAVTAreaEffect>`（01EFA2A8）、`TPropertyTraits<refptr<const VTAreaEffect>>`（01F7CFA0）。
   - `WarGame3.exe` 字符串里有 `_gfx.TAreaEffect`（0x159F3EC），紧挨着 `_gfx.TAreaManagerClient`（0x159F3D4）、`_gfx.TAreaManagerProxy`（0x159F400）、`_gfx.TGfxBuilder` 等 —— 它是 Lua 暴露的 **`_gfx.TAreaEffect`**；另出现字段名 `AreaDefaultEffect`（0x15B9450）、`AreaBlockedZoneEffect`（0x15B9D58）。
   - 这些说明引擎确实有“区域管理器 + 区域效果”这一对运行时对象；具体如何把 `MeshMaterial` 解析成渲染材质，未实测。

### 1.4 它也可能是“区域材质/可见性代理名”而不是 TMeshMaterial

**重要疑点**：26 个 `MeshMaterial` 值中，**没有任何一个**等于 `shaders.ndfbin` 里某个 `TMeshMaterial.MaterialType`（那 27 个带 `__Otan__` / `__Pacte__` 前缀），15 个通用 token 也没在任何 `TMeshMaterial.MaterialType` 或 `MaterialName` 中命中（全库非地图 NDF 扫过）。加上 TRAN 是**通用名字池、跨类型复用**（如 `ScriptZoneManagerProxy` 被拿来当 UI 光标名、`CommandZoneManagerProxy` 被拿来当 `VisibilityRange`），`MeshMaterial` 的值可能是：

- (a) 区域渲染专用的一套“材质/显示组”名字（引擎内置或另一套未导出的表）；
- (b) “可见性/渲染 proxy 名”（例如 `DistrictZoneManagerProxy` 和 `AreaManagerProxy = WorldFloorForIAProxy` 同族）；
- (c) 是 `TMeshMaterial.MaterialType` 的“逻辑家族名”，运行时再与 `Otan` / `Pacte` 拼成完整材质名。

目前只能确定**字段作用域**（战略层区域覆盖），不能确定解析机制。写进了 `open_questions`，见 §10。

---

## 2. 声明属性（全部 1 个）

| 属性 | 类型 | 填充 | 一句话 |
|---|---|---:|---|
| `MeshMaterial` | `TransTableReference` | **26 / 26**（全 VFS 306/306） | prop_id 98，class_idx 11；4 字节 TRAN 下标，不是 ObjectReference；选区域覆盖用的网格材质/渲染材质名。 |

`schema_reference.json` 的该条目（原文）：

```text
objects: 26
props: [ { prop: "MeshMaterial", type: "TransTableReference", used: 26, total: 26,
           fill: 1.0, samples: ["TRAN CameraPrincipale", "TRAN GFX", "TRAN Visibility"],
           meaning: "网格材质", meaning_source: "auto-exact", unknown_tokens: [] } ]
```

- 类表里声明属性也只有这一个（`properties` 中 class_id=11 的只有 prop_id=98）。
- 26 个实例**没有任何别的属性**：没有 `_ShortDatabaseName`、没有 `ClassNameForDebug`、没有 ObjectReference 出边、无空对象。因此对象图里只能按 **类名+id** 识别（#24…#115090）。
- 全 VFS 306 个 TAreaEffect 也**全部**只有这 1 个属性（306/306，无例外）。
- `used=26, fill=1.0`：全部填满，无缺省。

### 2.1 `MeshMaterial` 的 26 个值（everything.ndfbin）

| # | 对象 | TRAN 下标 | 值 | 推断/备注 |
|---:|---|---:|---|---|
| 1 | #24 | 7 | `CameraPrincipale` | 主相机名；也可能是显示组名 |
| 2 | #25 | 8 | `GFX` | 图形 |
| 3 | #26 | 9 | `Visibility` | 可见性 |
| 4 | #27 | 10 | `AllRanges` | 全部范围 |
| 5 | #28 | 11 | `Zoom1234` | 缩放 1/2/3/4 |
| 6 | #29 | 12 | `ZoomSelection` | 选中缩放 |
| 7 | #30 | 13 | `Material_FeedbackSelection_Highlight` | 选中高亮材质 |
| 8 | #31 | 14 | `Material_DynamicCampaign_Area_Effect__reco_aerienne` | 空中侦察 |
| 9 | #32 | 15 | `Otan` | 阵营/材质 token |
| 10 | #33 | 16 | `Material_DynamicCampaign_Area_Effect__frappe_aerienne` | 空中打击 |
| 11 | #34 | 17 | `Material_DynamicCampaign_Area_Effect__frappe_naval` | 海上打击 |
| 12 | #35 | 18 | `Material_DynamicCampaign_Area_Effect__biohazard` | 化学武器 |
| 13 | #36 | 19 | `Material_DynamicCampaign_Area_Effect__nucleaire` | 战术核武 |
| 14 | #37 | 20 | `Material_DynamicCampaign_Area_Effect__raid_commando` | 突击队突袭 |
| 15 | #38 | 21 | `Material_DynamicCampaign_Area_Effect__raid_loups` | “狼群”突袭 |
| 16 | #39 | 22 | `Material_DynamicCampaign_Area_Effect__def_aerienne` | 空中掩护/防空 |
| 17 | #40 | 23 | `Material_DynamicCampaign_Area_Effect__def_commando` | 安全部队/突击队防御 |
| 18 | #41 | 24 | `Material_DynamicCampaign_Area_Effect__vehicule_camo` | 车辆伪装 |
| 19 | #42 | 25 | `Material_DynamicCampaign_Area_Effect__raid_mouilleurs` | 布雷艇/矿工 |
| 20 | #43 | 26 | `Pacte` | 阵营/材质 token |
| 21 | #44 | 27 | `Variability` | 变化性/随机 |
| 22 | #45 | 28 | `Fx` | 特效 |
| 23 | #18580 | 56 | `Everything` | zone manager 默认区域（3 个 owner） |
| 24 | #18581 | 57 | `FX_Fumigene` | 烟幕（blocked zone） |
| 25 | #113868 | 227 | `WorldImpact_ClusterBomb_FarGround` | **孤立项，0 入边** |
| 26 | #115090 | 295 | `GlobalFreeTypeGenerator` | MW 战略地图默认区域 |

- 26 个值**互不相同**（26 distinct）；TRAN 下标 = **7–28 连续 22 个 + 56、57、227、295**（正好与对象 id #24–#45 的创建顺序同序）。
- 全库 TRAN 使用扫描：**这 26 个 TRAN 行只被 `TAreaEffect.MeshMaterial` 引用**，别的类 0 次。
- 全 VFS 值分布：`DistrictZoneManagerProxy` 271（scenario），上述 26 个值各 1（everything），`DisplayIconsInLabels` 7 + `IconType` 2（ui/components）。共 **306** 个实例。

### 2.2 为什么 `TransTableReference` 不能当 ObjectReference 用

- 类型码 `0xAAAAAAAA`，值是 **4 字节 TRAN 下标**；`ObjectReference` 是 `0xBBBBBBBB`，值是 8 字节 `(object id, class id)`。
- TRAN 编号**每个 NDF 文件各自独立**：everything 的 `TRAN[7]=CameraPrincipale`、`TRAN[14]=…reco_aerienne`、`TRAN[56]=Everything`、`TRAN[57]=FX_Fumigene`；ui/components 的 `TRAN[146]=DisplayIconsInLabels`、`TRAN[147]=IconType`；scenario/mapia 的 `TRAN[22]=DistrictZoneManagerProxy`。**不能跨文件照抄下标。**
- 新名字必须先有 TRAN 行；不能凭空写字符串。改的是 4 字节整数。

---

## 3. 26 个实例全表（含 top / 入度 / 拥有者）

> 判定：top = NDF TOPO 表的根对象标记；入度 = 全库递归引用（含 List / MapList / Map）命中该 id 的 ObjectReference 条数。

| # | top | TRAN | MeshMaterial | 入度 | 拥有者（字段） |
|---:|:---:|---:|---|---:|---|
| 24 | ✔ | 7 | CameraPrincipale | 1 | TStrategicActionConstantsDescriptor.ReconnaissanceAerienne_Effect_Otan |
| 25 | ✔ | 8 | GFX | 1 | TStrategicActionConstantsDescriptor.BombardementAerien_Effect_Otan |
| 26 | ✔ | 9 | Visibility | 1 | TStrategicActionConstantsDescriptor.BombardementNaval_Effect_Otan |
| 27 | ✔ | 10 | AllRanges | 1 | TStrategicActionConstantsDescriptor.ArmeChimique_Effect_Otan |
| 28 | ✔ | 11 | Zoom1234 | 1 | TStrategicActionConstantsDescriptor.NucleaireTactique_Effect_Otan |
| 29 | ✔ | 12 | ZoomSelection | 1 | TStrategicActionConstantsDescriptor.RaidDeCommando_Effect_Otan |
| 30 | ✔ | 13 | Material_FeedbackSelection_Highlight | 1 | TStrategicActionConstantsDescriptor.Loups_Effect_Otan |
| 31 | ✔ | 14 | Material_DynamicCampaign_Area_Effect__reco_aerienne | 1 | TStrategicActionConstantsDescriptor.CouvertureAerienne_Effect_Otan |
| 32 | ✔ | 15 | Otan | 1 | TStrategicActionConstantsDescriptor.TroupesDeSecurite_Effect_Otan |
| 33 | ✔ | 16 | Material_DynamicCampaign_Area_Effect__frappe_aerienne | 1 | TStrategicActionConstantsDescriptor.Camouflage_Effect_Otan |
| 34 | ✔ | 17 | Material_DynamicCampaign_Area_Effect__frappe_naval | 1 | TStrategicActionConstantsDescriptor.MouilleursDeMine_Effect_Otan |
| 35 | ✔ | 18 | Material_DynamicCampaign_Area_Effect__biohazard | 1 | TStrategicActionConstantsDescriptor.ReconnaissanceAerienne_Effect_Pacte |
| 36 | ✔ | 19 | Material_DynamicCampaign_Area_Effect__nucleaire | 1 | TStrategicActionConstantsDescriptor.BombardementAerien_Effect_Pacte |
| 37 | ✔ | 20 | Material_DynamicCampaign_Area_Effect__raid_commando | 1 | TStrategicActionConstantsDescriptor.BombardementNaval_Effect_Pacte |
| 38 | ✔ | 21 | Material_DynamicCampaign_Area_Effect__raid_loups | 1 | TStrategicActionConstantsDescriptor.ArmeChimique_Effect_Pacte |
| 39 | ✔ | 22 | Material_DynamicCampaign_Area_Effect__def_aerienne | 1 | TStrategicActionConstantsDescriptor.NucleaireTactique_Effect_Pacte |
| 40 | ✔ | 23 | Material_DynamicCampaign_Area_Effect__def_commando | 1 | TStrategicActionConstantsDescriptor.RaidDeCommando_Effect_Pacte |
| 41 | ✔ | 24 | Material_DynamicCampaign_Area_Effect__vehicule_camo | 1 | TStrategicActionConstantsDescriptor.Loups_Effect_Pacte |
| 42 | ✔ | 25 | Material_DynamicCampaign_Area_Effect__raid_mouilleurs | 1 | TStrategicActionConstantsDescriptor.CouvertureAerienne_Effect_Pacte |
| 43 | ✔ | 26 | Pacte | 1 | TStrategicActionConstantsDescriptor.TroupesDeSecurite_Effect_Pacte |
| 44 | ✔ | 27 | Variability | 1 | TStrategicActionConstantsDescriptor.Camouflage_Effect_Pacte |
| 45 | ✔ | 28 | Fx | 1 | TStrategicActionConstantsDescriptor.MouilleursDeMine_Effect_Pacte |
| 18580 | ✔ | 56 | Everything | **3** | TCommandementZoneManagerDescriptor.AreaDefaultEffect；TDeploiementZoneManagerDescriptor.AreaDefaultEffect；TScriptZoneManagerDescriptor.AreaDefaultEffect |
| 18581 | — | 57 | FX_Fumigene | 1 | TCommandementZoneManagerDescriptor.AreaBlockedZoneEffect |
| 113868 | ✔ | 227 | WorldImpact_ClusterBomb_FarGround | **0** | 无（孤立，top=True） |
| 115090 | — | 295 | GlobalFreeTypeGenerator | 1 | TStrategicMapZoneManagerDescriptor_MW.AreaDefaultEffect |

汇总：
- 实例个数 26；全部 1 属性；top 24 / 非 top 2（#18581、#115090）。
- 入边 27 条 / 25 个目标有入边 / 5 个直接拥有者；#18580 入度 3，其余 24 个有入边实例入度 1，#113868 入度 0。
- 26 个 TRAN 值互不相同。

---

## 4. 引用关系

### 4.1 谁引用 TAreaEffect（everything.ndfbin：27 条 / 5 个拥有者）

| 拥有者对象 | 字段 | 目标 | 条数 |
|---|---|---|---:|
| `TStrategicActionConstantsDescriptor` #23 | 11 个 `*_Effect_Otan` + 11 个 `*_Effect_Pacte` | #24–#45 | 22 |
| `TCommandementZoneManagerDescriptor` #18574 | `AreaDefaultEffect` → #18580；`AreaBlockedZoneEffect` → #18581 | #18580、#18581 | 2 |
| `TDeploiementZoneManagerDescriptor` #18575 | `AreaDefaultEffect` → #18580 | #18580 | 1 |
| `TScriptZoneManagerDescriptor` #115036 | `AreaDefaultEffect` → #18580 | #18580 | 1 |
| `TStrategicMapZoneManagerDescriptor_MW` #115089 | `AreaDefaultEffect` → #115090 | #115090 | 1 |
| **合计** | | | **27** |

- `#23` 与 `#115089` **无入边**（top 单例）；#18574 ← `TWargameGamePhaseDescriptor` #18572.ZoneManagerDescriptor ← `TGamePhaseManagerDescriptor` #18571.GamePhaseDescriptorList；#18575 ← `TDeploiementGamePhaseDescriptor` #18573.ZoneManagerDescriptor ← #18571；#115036 ← `TWorldInterface` #115030.ScriptZoneManagerDescriptor。
- 全 VFS 另有 280 条入边：271 条 `TWorldDistrictModernWarfare.DefaultEffect`（scenario）+ 9 条 `TUIStrategicZoneColorDescription.AreaEffect`（ui/components）。合计 307 条入边 / 306 个对象，**每个至少 1 条**（唯一 0 入边仍是 #113868）。
- 入边扫描覆盖 List / MapList / Map 递归；没有任何 List/Map 形式隐藏其它拥有者。

### 4.2 TAreaEffect 引用谁

**无 ObjectReference 出边。** 唯一属性 `MeshMaterial` 是 TransTableReference（名字引用），不是对象指针；对象图里它是叶子。26 个 TRAN 行在 everything 里只被本类用。旁边有同名族的 `shaders.ndfbin` TMeshMaterial（详见 §6.2），但两者之间**没有**对象引用。

### 4.3 不在 T-34 / 单位链

`Unit_T34_85M #19914` 的整个对象图（Unit → Modules → WeaponManager → Turret → MountedWeapon → Ammunition → …）**没有任何一条路径**到 TAreaEffect，也没有任何 TUnite* / 模块 / 弹药 / 炮塔对象引用这 26 个 id。`in_t34` = 不可达。若你要找“这个单位/武器的区域效果”，应去 `TAmmunition` / `TSmokeModuleDescriptor`（§1.2）。

### 4.4 跨文件：同一个类的 271 + 9 个实例

**全 VFS 扫描（12,093 个 ndfbin）**：273 个文件含 `TAreaEffect`，共 **306** 个实例；`306/306` 只有 `MeshMaterial` 1 个属性。分布：

| 文件 | 实例 | MeshMaterial | 主要拥有者 |
|---|---:|---|---|
| `pc/ndf/patchable/gfx/everything.ndfbin` | **26** | §2.1 的 26 个值 | 5 个战略层对象（本档案主体） |
| `pc/ndf/patchable/ui/components.ndfbin` | **9** | 7×`DisplayIconsInLabels`（TRAN[146]，#2492–#2497、#2500）；2×`IconType`（TRAN[147]，#2498、#2499） | `TUIStrategicZoneColorDescription.AreaEffect`（9 个颜色描述 #2471–#2479） |
| `pc/ndf/patchable/scenario/*/scenario/mapia.ndfbin` | **265** × 1 | 全为 `DistrictZoneManagerProxy` | `TWorldDistrictModernWarfare.DefaultEffect` |
| `pc/ndf/patchable/scenario/*/scenarioalternative1/mapia.ndfbin` | **6** × 1 | 全为 `DistrictZoneManagerProxy` | 同上 |
| **合计** | **306** | | |

**ui/components.ndfbin 的链条**：`TUIWargameStrategicResources #2434.ZoneColorResources` → `TUIStrategicZoneColorResources #2442`（`ColorByRoad`、`ZoneInConflit`、`ZoneInConflitHighlighted`、`ZoneHighlighted`）→ `TUIStrategicZoneColorDescription #2471–#2479`（配色：Default/NotAvailable/Available 的 Filling/Border Color）→ `.AreaEffect` → `TAreaEffect #2492–#2500`。说明 UI 的战略区配色也通过本类指定“区域效果”的材质/token。

**scenario 的链条（以 `_2x2_port_wonsan/scenario/mapia.ndfbin` 为例）**：
```text
TWorldDistrictModernWarfare #30
  GameDesignDatabase    → #4 TGameDesignDatabase
  AreaManagerProxy      → TRAN "Shader"
  WorldFloor            → TRAN "$"
  GameDesignPointSubType= 1 (UInt32)
  DefaultEffect         → TAreaEffect #31
                            MeshMaterial → TRAN[22] "DistrictZoneManagerProxy"
```
- 每个 scenario 文件里的 TAreaEffect **只有 1 个**，id 与 TRAN 下标都是该文件局部的（不是 everything 的 #31 / TRAN[14]！）。
- 271 个文件里全为 `DistrictZoneManagerProxy`（值一致，没有按地图变化）。`TWorldDistrictModernWarfare` 还有 `AreaManagerProxy`（同文件 TRAN `Shader`）和 `DefaultEffect`（TAreaEffect）两个类型同为 TransTableReference/ObjectReference 的字段，别填错。
- 可视为“每张现代战争地图的 district 默认区域效果”的配置。

**shaders.ndfbin（并列的第二套材质）**：
- 27 个 `TMeshMaterial.MaterialType`：`Material_DynamicCampaign_Area_Effect__Otan__<action>` / `__Pacte__<action>`（11 行动 × 2 + satelite × 2 + reco_commando × 2 + conflit × 1）。
- 另有 14 个不带阵营前缀的 trans 名（satelite、reco_aerienne、reco_commando、frappe_aerienne、frappe_naval、biohazard、nucleaire、raid_commando、def_aerienne、def_commando、vehicule_camo、raid_loups、raid_mouilleurs、conflit）；everything 的 26 个值包含其中 11 个（缺 satelite / reco_commando / conflit）。
- 每个 `TMeshMaterial` 有 `MaterialPasses→TShaderDescriptor #157`、`ParameterDico`（`CampColor0` / `CampColor1` 等 `TEugBFloat4`）、`Textures`（`AreaLogo`）、`AutoSubstitutions`（`GENFS_UseCircularPulse` 等）。这些是实际渲染材质；和 TAreaEffect 的关联是**同族命名**而非引用。

---

## 5. 22 个战略行动 `*_Effect_*` 字段 → 材质映射（疑似整体错位）

> **这是本类最重要的数据陷阱。** 22 个字段按声明顺序**机械**落到 #24→#45（TRAN[7]→TRAN[28]），与字段名暗示的行动语义**完全对不上**。

| 字段（`TStrategicActionConstantsDescriptor`） | 指向 | TRAN | 实际 MeshMaterial | 按名字“应配”的材质（实际在哪个字段） |
|---|---:|---:|---|---|
| `ReconnaissanceAerienne_Effect_Otan` | #24 | 7 | `CameraPrincipale` | reco_aerienne → #31 / CouvertureAerienne_Effect_Otan |
| `BombardementAerien_Effect_Otan` | #25 | 8 | `GFX` | frappe_aerienne → #33 / Camouflage_Effect_Otan |
| `BombardementNaval_Effect_Otan` | #26 | 9 | `Visibility` | frappe_naval → #34 / MouilleursDeMine_Effect_Otan |
| `ArmeChimique_Effect_Otan` | #27 | 10 | `AllRanges` | biohazard → #35 / ReconnaissanceAerienne_Effect_Pacte |
| `NucleaireTactique_Effect_Otan` | #28 | 11 | `Zoom1234` | nucleaire → #36 / BombardementAerien_Effect_Pacte |
| `RaidDeCommando_Effect_Otan` | #29 | 12 | `ZoomSelection` | raid_commando → #37 / BombardementNaval_Effect_Pacte |
| `Loups_Effect_Otan` | #30 | 13 | `Material_FeedbackSelection_Highlight` | raid_loups → #38 / ArmeChimique_Effect_Pacte |
| `CouvertureAerienne_Effect_Otan` | #31 | 14 | `Material_DynamicCampaign_Area_Effect__reco_aerienne` | def_aerienne → #39 / NucleaireTactique_Effect_Pacte |
| `TroupesDeSecurite_Effect_Otan` | #32 | 15 | `Otan` | def_commando → #40 / RaidDeCommando_Effect_Pacte |
| `Camouflage_Effect_Otan` | #33 | 16 | `Material_DynamicCampaign_Area_Effect__frappe_aerienne` | vehicule_camo → #41 / Loups_Effect_Pacte |
| `MouilleursDeMine_Effect_Otan` | #34 | 17 | `Material_DynamicCampaign_Area_Effect__frappe_naval` | raid_mouilleurs → #42 / CouvertureAerienne_Effect_Pacte |
| `ReconnaissanceAerienne_Effect_Pacte` | #35 | 18 | `Material_DynamicCampaign_Area_Effect__biohazard` | — |
| `BombardementAerien_Effect_Pacte` | #36 | 19 | `Material_DynamicCampaign_Area_Effect__nucleaire` | — |
| `BombardementNaval_Effect_Pacte` | #37 | 20 | `Material_DynamicCampaign_Area_Effect__raid_commando` | — |
| `ArmeChimique_Effect_Pacte` | #38 | 21 | `Material_DynamicCampaign_Area_Effect__raid_loups` | — |
| `NucleaireTactique_Effect_Pacte` | #39 | 22 | `Material_DynamicCampaign_Area_Effect__def_aerienne` | — |
| `RaidDeCommando_Effect_Pacte` | #40 | 23 | `Material_DynamicCampaign_Area_Effect__def_commando` | — |
| `Loups_Effect_Pacte` | #41 | 24 | `Material_DynamicCampaign_Area_Effect__vehicule_camo` | — |
| `CouvertureAerienne_Effect_Pacte` | #42 | 25 | `Material_DynamicCampaign_Area_Effect__raid_mouilleurs` | — |
| `TroupesDeSecurite_Effect_Pacte` | #43 | 26 | `Pacte` | — |
| `Camouflage_Effect_Pacte` | #44 | 27 | `Variability` | — |
| `MouilleursDeMine_Effect_Pacte` | #45 | 28 | `Fx` | — |

读法：
- **Otan 的 11 个字段**取到了 TRAN[7]–[17]：前 7 个是通用 token，接着 3 个才是行动材质（reco_aerienne、frappe_aerienne、frappe_naval），最后是 `Otan`。
- **Pacte 的 11 个字段**取到 TRAN[18]–[28]：接着上一行的行动材质序列（biohazard…raid_mouilleurs），末尾是 `Pacte`、`Variability`、`Fx`。
- 光从**顺序**看：22 个字段 × #24→#45 × TRAN[7]→[28] 完全同序，像一张列表被机械填入，而不是按行动语义挑选。按名字“应配”的列只是**语义猜测**（法语字面：reconnaissance aérienne=空中侦察、frappe aérienne=空中打击、frappe navale=海上打击、arme chimique=化学武器、nucléaire tactique=战术核武、raid de commando=突击队突袭、loups=狼群、couverture aérienne=空中掩护、troupes de sécurité=安全部队、camouflage=伪装、mouilleurs de mine=布雷者），**不是事实**。
- 因此：不要按字段名推断当前材质；要改某个行动的显示材质时以这张表的“实际值”为准。是原版数据错位、还是引擎根本不按字段名而是按声明位置取（第 i 个字段对应第 i 个行动），**未实测**（AE-T3）。

---

## 6. 典型样本（全值）

### 样本 A：默认指挥区（共用最多）

```text
TCommandementZoneManagerDescriptor #18574
  AreaDefaultEffect      → TAreaEffect #18580 { MeshMaterial = TRAN[56] "Everything" }  ← 入度 3
  AreaBlockedZoneEffect  → TAreaEffect #18581 { MeshMaterial = TRAN[57] "FX_Fumigene" } ← 入度 1
  AreaManagerProxy       → TRAN[55] "WorldFloorForIAProxy"
  ReinforcementLocationFeedbackDescriptor → #18583 TGfxDescriptorPath
  ReinforcementLocationFeedbackSize      → 25000.0
  …
```
#18580 同时被：
- `TCommandementZoneManagerDescriptor` #18574、`TDeploiementZoneManagerDescriptor` #18575、`TScriptZoneManagerDescriptor` #115036 的 `AreaDefaultEffect` 引用。

### 样本 B：MW 战略地图默认

```text
TStrategicMapZoneManagerDescriptor_MW #115089 (0 入边)
  AreaDefaultEffect          → TAreaEffect #115090 { MeshMaterial = TRAN[295] "GlobalFreeTypeGenerator" }
  AreaManagerProxy           → TRAN "Zoom234"
  ReinforcementArrowManagerProxy → TRAN "MaterialText_Stroke"
  MoveOrderManagerProxy      → TRAN "Fonts"
```
`GlobalFreeTypeGenerator` 是字体/FreeType 相关的名字，不是 `Material_DynamicCampaign_Area_Effect__*` 家族；是该 MW 地图默认区域用的材质 token、占位，还是错配？未解（open question）。

### 样本 C：一个战略行动材质

```text
TStrategicActionConstantsDescriptor #23
  CouvertureAerienne_Effect_Otan → #31 → MeshMaterial = TRAN[14]
        "Material_DynamicCampaign_Area_Effect__reco_aerienne"
  （#31 入度 1，只有这一个字段）
```
对照 `shaders.ndfbin` 的 `TMeshMaterial`（#1491）：`MaterialType = "Material_DynamicCampaign_Area_Effect__Otan__reco_aerienne"`、`ParameterDico[CampColor0,CampColor1]`（TEugBFloat4）、`Textures[AreaLogo]`、`MaterialPasses #157`、`AutoSubstitutions[GENFS_UseCircularPulse…]`。这是实际 renderer 材质；“Otan” 前缀与本字段的 `_Effect_Otan` 后缀语义对应，但**数据上没有直接引用**（只有名字同族）。

### 样本 D：孤立的簇炸弹名

```text
TAreaEffect #113868 (top=True, 入度 0)
  MeshMaterial = TRAN[227] "WorldImpact_ClusterBomb_FarGround"
```
无任何对象/字符串引用它。可能是遗留对象；**不要**当作集束炸弹伤害/特效配置里在用的字段。

### 样本 E：同 schema 的 scenario 实例

见 §4.4：`TWorldDistrictModernWarfare #30.DefaultEffect → TAreaEffect #31 {MeshMaterial=TRAN[22] DistrictZoneManagerProxy}`（`_2x2_port_wonsan/scenario/mapia.ndfbin` 局部 id）。

---

## 7. 共享与隔离

| 项 | 结论 |
|---|---|
| 26 个 MeshMaterial 值是否重复 | **否**，26 distinct |
| TRAN 行被别的类用？ | 否（everything 内，26 个 TRAN 行只被 TAreaEffect.MeshMaterial 用） |
| 哪些 TAreaEffect 实例被多个 owner 共用 | **只有 #18580**（入度 3： #18574、#18575、#115036 的 AreaDefaultEffect） |
| 入度 1 的实例 | #24–#45（22 个）、#18581、#115090；共 24 个 |
| 入度 0 | #113868（孤立，top=True） |
| 跨文件共享 | 不存在跨文件对象引用；scenario/UI 各自的 TAreaEffect 属于各自 NDF 的对象空间 |
| 克隆成本 | 极低：1 个标量属性，无子对象、无 List。改前 clone 即可安全隔离 |

**只改一处的规则**：想只改指挥区默认叠层，不要改 #18580；clone #18580 然后只改 `TCommandementZoneManagerDescriptor.AreaDefaultEffect` 的 ObjectReference。类似地 scenarios 的每文件 1 个（1 入边）可直接改；UI 的 9 个每个 1 入边。

---

## 8. 怎么用 / 怎么改

### 8.1 在 `/unit` 对象页

**不可达**。T-34 与任何单位链上都没有 TAreaEffect。`/unit` 能进的是模块/单位子对象；本类只在战略层表里。

### 8.2 在表编辑器（对象页 / 通用 NDF 编辑）

1. 打开 `everything.ndfbin`。
2. 走到拥有者的字段：
   - `TStrategicActionConstantsDescriptor #23` 的 22 个 `*_Effect_Otan/Pacte`；
   - `TCommandementZoneManagerDescriptor #18574` 的 `AreaDefaultEffect` / `AreaBlockedZoneEffect`；
   - `TDeploiementZoneManagerDescriptor #18575` / `TScriptZoneManagerDescriptor #115036` / `TStrategicMapZoneManagerDescriptor_MW #115089` 的 `AreaDefaultEffect`。
3. 打开 TAreaEffect → 查看/改 `MeshMaterial`（显示为 TRAN 名称）。
4. 若要新效果：clone 当前 TAreaEffect（得到新 id）→ 改克隆的 MeshMaterial → 把拥有者字段的 ObjectReference 指向克隆。要改的值是 **TRAN 下标**（用 `n.trans.index(名字)`）；原值备份。
5. 若改 UI 颜色：`ui/components.ndfbin` → `TUIWargameStrategicResources #2434.ZoneColorResources` → `TUIStrategicZoneColorResources #2442` → `TUIStrategicZoneColorDescription #2471–#2479` → `AreaEffect` → #2492–#2500。
6. 若改某张地图的 district 默认：`scenario/.../mapia.ndfbin` → `TWorldDistrictModernWarfare.DefaultEffect` → 那个文件里的 TAreaEffect（id 31）。
7. 保存后用对应战略层界面/动态战役验证。**改完要重载 NDF/缓存**（缓存策略未测）。

### 8.3 哪些值能填

- 一切必须是该文件 TRAN 表里**已有**的名字：`n.trans.index(名字)` 返回下标。everything 中可用的这些已见值见 §2.1；未知是否接受任意 TRAN 名或只接受特定渲染材质（AE-T4）。
- **别把 ObjectReference id 写进 MeshMaterial，也别把 TRAN 下标写进 ObjectReference 字段**（两者类型不同，编辑器未必拦你）。
- 注意不要把 `AreaManagerProxy`（如 `WorldFloorForIAProxy`、`Zoom234`、`Shader`）和 `MeshMaterial` 混用；两者都是 TransTableReference，语义不同。
- 如果目标是“战斗里的武器 AoE”，不要在这里改；见 §1.2。

---

## 9. 坑（Quick Reference）

1. **名字误判**：不是战斗 AoE，没有半径/时长/伤害/压制。真正的在 `TAmmunition` / `TSmokeModuleDescriptor`。
2. **MeshMaterial 是 TRAN 下标**，不是 ObjectReference，也不是字符串；每个 NDF 文件独立编号，不能跨文件抄下标。
3. **字段名与材质整体错位**：22 个 `*_Effect_*` 按声明顺序落到 #24→#45 / TRAN[7]→[28]；ReconnaissanceAerienne_Effect_Otan 现在是 CameraPrincipale，reco_aerienne 在 CouvertureAerienne_Effect_Otan。改前查 §5。
4. **#18580 共享 3 处**（三个 ZoneManager 的 AreaDefaultEffect）；只改一处先 clone。
5. **#113868 孤立**（top=True 但 0 入边，WorldImpact_ClusterBomb_FarGround）——可能是遗留，不是集束炸弹逻辑。
6. **没有 debug 名**：26/26 只有 MeshMaterial，对象图里只显示类名+id（#24…）。
7. **两个 owner 是 0 入边的 top 单例**：#23 TStrategicActionConstantsDescriptor、#115089 TStrategicMapZoneManagerDescriptor_MW。从单位对象图不可达。
8. **跨文件同名类不止 9 个 UI 实例**：271 个 scenario/mapia.ndfbin 各 1 个（DistrictZoneManagerProxy，TWorldDistrictModernWarfare.DefaultEffect）。全 VFS 306 个 / 273 个文件。26 是 everything（schema_reference）口径，不是全游戏总数。
9. **26 个值一个也不等于 shaders.ndfbin 的 TMeshMaterial.MaterialType**（带 Otan/Pacte 前缀那 27 个）；别把两套字符串混用或直接改 shaders。
10. **TRAN 是通用名字池**：`ScriptZoneManagerProxy` 可当 UI 光标名、`CommandZoneManagerProxy` 可当 VisibilityRange、`CampagneDynamiqueZoneManagerProxy` 可当经验等级贴图名。名字像什么不重要，engine 的约定才重要。
11. **`GlobalFreeTypeGenerator`（#115090）是 MW 战略地图默认 AreaDefaultEffect 的值**，像字体名而非区域材质；存疑不要轻信它的语义。
12. **spec / scenario 的 TAreaEffect 值按文件局部编号**：scenario 的 `TRAN[22]` 不是 everything 的 22；UI 的 `TRAN[146]/[147]` 也不是 everything 的下标。改各自文件用各自 n.trans 查。

---

## 10. 未知 / 待测（open questions）

1. **`MeshMaterial` 的命名空间**：15 个通用 token 不在 shaders.ndfbin `TMeshMaterial.MaterialType` / `MaterialName` 里。它是引擎内置材质字典、渲染/可见性 profile 名、还是别的未导出的 mesh material 表？
2. **错位原因**：22 个 `*_Effect_*` 按顺序机械填 #24→#45；是原版数据 bug、位置索引的刻意安排，还是字段名本就不代表行动语义？
3. **两套材质名如何拼合**：everything 的 `Material_DynamicCampaign_Area_Effect__<行动>` 与 shaders 的 `…__Otan__<行动>` / `…__Pacte__<行动>` 之间是否通过 `Otan`/`Pacte` token 组合、或由引擎代码另配？没有对象引用。
4. **#113868 的用途**：孤立、无引用；遗留占位还是按名字动态查表（字符串/资产名）？
5. **#32 `Otan` / #43 `Pacte` 两个 token 的用途**：和 22 个字段的 Otan/Pacte 后缀是否有关？
6. **#115090 GlobalFreeTypeGenerator**：MW 战略地图默认区域为什么是字体生成器名？占位、错配，还是用它渲染文字纹理？
7. **MeshMaterial 可接受值范围**：是否任意 TRAN 名都行？不存在的下标/未用名字是忽略、回退还是崩？（AE-T4）
8. **UI 9 个实例**（DisplayIconsInLabels / IconType）与 everything 的 26 个是否共用同一解析逻辑？是不是只影响叠加显示选项？
9. **scenario 的 271 个 DistrictZoneManagerProxy**：为什么所有地图都同值？它是材质名、proxy/visibility 组名，还是运行时注册的默认材质？和 TStrategicMapZoneManagerDescriptor_MW 的 AreaDefaultEffect 是什么关系？
10. **运行时的缓存/重载**：改后需重载哪些 NDF？是否 `everything.ndfbin` 的修改就够（无需 patch mapia）？

---

## 11. tests（实验规格，全部 not_run）

> 由 lead 的统一测试通道执行；子 Agent 未启动游戏、未改 NDF。

| id | 状态 | what / 预期 |
|---|---|---|
| **AE-T1** | not_run | 单行动材质替换：#25（唯一入边 #23.BombardementAerien_Effect_Otan）克隆为 #25c，MeshMaterial TRAN 8→14（reco_aerienne），把 #23 字段指向 #25c（或原地改 #25）。动态战役 Otan 执行一次空袭，观察区域叠层是否由 GFX 变为 reco 图案，同时核对时长 24.0、凝聚力 -2 不变。无变化→该字段未被消费/错位/缓存；黑块或闪退→该名字在此上下文不可用。 |
| **AE-T2** | not_run | 共享影响面：原地把 #18580 的 MeshMaterial 56→57（Everything→FX_Fumigene），看指挥区 #18574 / 部署区 #18575 / 脚本区 #115036 三处默认区域是否同时变；再把 #18574.AreaDefaultEffect 改指克隆 #18580c 并恢复，看是否只有指挥区恢复。 |
| **AE-T3** | not_run | 核实字段名↔材质错位：Otan 触发 ReconnaissanceAerienne（当前 #24 CameraPrincipale）记录效果 → 把克隆的该字段改指 #31（reco_aerienne）再触发；再对 CouvertureAerienne（当前 #31）反向改 #24 对照。判断“按位置取”还是“数据错位”。 |
| **AE-T4** | not_run | 命名空间探针：隔离副本克隆 #25，把 MeshMaterial 设为 (a) TRAN[56] Everything、(b) 未用但合法 TRAN[240] `Material_DynamicCampaign_Area_Effect__conflit`、(c) 不存在的下标 999999，逐一进入触发空袭的战局，观察正常/回退/崩溃。 |
| **AE-T5** | not_run | UI 侧：ui/components.ndfbin 副本把 #2492（TUIStrategicZoneColorDescription #2471.AreaEffect → DisplayIconsInLabels，TRAN[146]）改成 TRAN[147] IconType（或 components 该文件已有 TRAN 的 AllRanges），进动态战役/战略地图看该颜色对应区的填色/边框是否变。注意 components 的 TRAN 是文件局部编号。 |
| **AE-T6** | not_run | scenario 默认区域效果：取 `_2x2_port_wonsan/scenario/mapia.ndfbin` 的 #31（MeshMaterial=TRAN[22] DistrictZoneManagerProxy），克隆后改成该文件里另一个已有 TRAN 名，并让 `TWorldDistrictModernWarfare #30.DefaultEffect` 指过去，进图看 district 默认叠层是否变；验证 scenario 走同一路径与 DistrictZoneManagerProxy 是否有效。 |

详细版本见 `data/modules/deep/TAreaEffect.json` 的 `tests[]`（每条含完整 what / result 规格）。

---

## 12. 证据、来源与复现

### 12.1 关键计数

| 事实 | 数值 | 来源 |
|---|---:|---|
| `schema_reference.json` 的 TAreaEffect | objects 26；1 prop | `data/reports/schema_reference.json` |
| everything 中 TAreaEffect 实例 | 26（#24–#45、#18580、#18581、#113868、#115090） | core/ndf.py 直接解析 |
| 每实例属性数 | 1（全部 26 个；全 VFS 306/306） | 同上 |
| top | 24 true / 2 false（#18581、#115090） | 同上 |
| 入边（everything） | 27 条 / 5 个 owner / 25 个目标有入边；#18580=3；#113868=0 | 递归扫描 List/MapList/Map |
| 26 个 TRAN 下标 | 7–28 + 56、57、227、295；26 distinct；只被本类用 | trans 下标使用扫描 |
| 全 VFS 同名类 | 273 个 NDF / 306 实例 = 26 + 9（ui/components）+ 271（scenario mapia） | 12093 个 ndfbin 全扫 |
| 全 VFS 值 | DistrictZoneManagerProxy 271；DisplayIconsInLabels 7；IconType 2；everything 26 个各 1 | 同上 |
| `shaders.ndfbin` 的 campaign 材质 | 27 个 TMeshMaterial（11 行动×2 + satelite×2 + reco_commando×2 + conflit） | 解析 shaders.ndfbin |

### 12.2 来源 / 查过的资料

- `data/reports/schema_reference.json` → TAreaEffect 条目（见 §2 原文）。
- `docs/NDF_DATA_GRAMMAR.md` §1.2–1.4：TransTableReference = TRAN 下标；无继承；稀疏实例。
- `docs/modules/DEEP_PLAN.md` §2、`docs/modules/DEEP_QA.md`（格式 / key_fields 全覆盖标准）。
- 社区文档 `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md` 与 `…/visuals.md`：读过全文，**没有** TAreaEffect / AreaEffect / MeshMaterial 条目（该 toolkit 只覆盖粒子/武器特效与材质参数）。
- `archive/research/rd_mod-src/development/docs/*`：grep `AreaEffect` / `MeshMaterial` 无本类资料（仅无关脚本命中）。
- `archive/shelved/reverse_engineering/re_rtti.txt`：`?AVTAreaEffect@Eugen@@`（01EA2690）、`TPropertyTraits<refptr<VTAreaEffect>>`、`TPropertyFastAndDumbReadWriteField<PAVTAreaEffect>`、`TPropertyTraits<refptr<const VTAreaEffect>>`。
- `WarGame3.exe` 只读字符串：`_gfx.TAreaEffect`（0x159F3EC，邻近 `_gfx.TAreaManagerClient` 0x159F3D4 / `_gfx.TAreaManagerProxy` 0x159F400 / `_gfx.TGfxBuilder` 0x159F418）、`AreaDefaultEffect`（0x15B9450）、`AreaBlockedZoneEffect`（0x15B9D58）。
- 跨文件：`ui/components.ndfbin`（9 个，TUIStrategicZoneColorDescription.AreaEffect）、271 个 `scenario/.../mapia.ndfbin`（TWorldDistrictModernWarfare.DefaultEffect）、`shaders.ndfbin`（27 个 Material_DynamicCampaign_Area_Effect__{Otan,Pacte}__*）。
- Web 搜索关键字：`"TAreaEffect" Wargame Red Dragon`、`"AreaDefaultEffect"`、`"_gfx.TAreaEffect"`、`"TAreaEffect" "MeshMaterial"` → 无专门资料（仅见修改工具截图类页面列出 TAreaEffect 类，无语义）。
- **没找到**：官方/社区对 `MeshMaterial` 命名的解释；`_gfx.TAreaEffect` 的 Lua 文档/用法；`DistrictZoneManagerProxy` 的定义。

### 12.3 复现命令（只读；未改 NDF）

```powershell
$env:PYTHONIOENCODING='utf-8'
$py = 'C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'

# 26 个实例、属性和值
@'
import sys, os, collections
ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, os.path.join(ROOT, "core"))
import ndf
n = ndf.load(os.path.join(ROOT, "data", "ndf", "everything.ndfbin"))
pn = {p.id: p.name for p in n.properties}
cid = n.classes.index("TAreaEffect")
objs = [o for o in n.objects if o.class_id == cid]
print(len(objs))
for o in objs:
    print(o.id, o.top, [(pn[pid], n.trans[v.value]) for pid, v in o.props])
'@ | & $py -

# 全 VFS 扫描（12093 个 ndfbin，约 7 秒）：用 core.game_data.GameData().read_path(k) + core.ndf.Ndf
# 详细脚本曾写到 %TEMP%\areaeffect_scan_everything.py（临时，非交付）
```

> 参考的内部脚本：`core/ndf.py`（读取）、`core/game_data.py`（VFS 读取）、`core/ndf_explore.py`（对象浏览）。所有统计为只读，未改 `data/ndf/*.ndfbin`。
