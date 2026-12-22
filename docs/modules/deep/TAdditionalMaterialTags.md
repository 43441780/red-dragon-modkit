# TAdditionalMaterialTags · 附加材质标签（材质/着色标签列表）

> 深度档案（DEEP_PLAN §2）· 2026-12-22 · 作者 `deep-additionalmattags` · 状态 **needs_test** · 置信度 **确定**（结构/计数；标签语义 = 推断，未实测）
>
> 机器可读版：`data/modules/deep/TAdditionalMaterialTags.json`。数据源：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，只读全量解析）+ `data/reports/schema_reference.json`；本机 `WarGame3.exe` 仅做静态只读扫描/反汇编。**未启动游戏**。

## 0. 一句话

**`TDepictionDescriptor` 的叶子材质标签对象**：只声明 `Tags: List<TableString>`，引擎用它给当前 LOD 的材质加开关。全库只有 **4 个实例**——空 `#18565`、`UseTriplanarMappingForDamage` `#89545`、`HasReflection` `#89821`、`dualquaternion` `#103126`——被 **13,767 条 `TDepictionDescriptor.AdditionalMaterialTags`** 引用（15,909 条描述符的 86.5%）；4 个全部全局共享，无其它引用者、无出引用。

## 1. 在对象图里的位置

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #28611
   └ Depiction → TTimelyReceiverFactoryCarrier #41578
      └ DepictionTemplate → TDepictionTemplate #53658
         └ DepictionAlternatives[6] → TDepictionDescriptor #70657..#70662
              └ AdditionalMaterialTags → TAdditionalMaterialTags #18565   Tags 缺省（空）
```

```text
Unit_2eme_REP #18648
└ Modules['GroupeCombat'] → TModuleSelector #20999 → TGroupeCombatModuleDescriptor #34545
   └ GfxWeaponModels → TWeaponModelHolder #47438 → GfxWeaponModel
      └ TTimelyReceiverFactoryCarrier #59217 → TDepictionTemplate #81338
         └ DepictionAlternatives[0] (SelectorId high) → TDepictionDescriptor #94251
            └ AdditionalMaterialTags → TAdditionalMaterialTags #103126   Tags=['dualquaternion']
               （mid #94252 / low #94253 都指向 #18565；none #94254 无该字段）
```

- **它只是值对象**：没有 `ControllerName`，不进 `Units.Modules`，不是模块；`TDepictionTemplate` 不直接引用它。
- **它是叶子**：`Tags` 是 `List<TableString>`，不是对象引用；本类 **出边 0**。完整扫描 126,019 个对象的全部 `ObjectReference`，指向本类的只有 `(TDepictionDescriptor, AdditionalMaterialTags)` **13,767 条**，没有第二个类/字段。
- **一个描述符只指一个标签对象**（ObjectReference 单值）。一个实例可含多个字符串，但原版 4 个实例里每个 `Tags` 都只有 1 个元素（#18565 没有该属性）。
- 4 个实例 **没有 `ClassNameForDebug`**、没有人类可读名，只能靠 id 与 `Tags` 识别；只有 #89821 在 `n.top_objects`（原因未知）。

## 2. 全库数据画像

### 2.1 声明属性与填充

| 属性 | 类型 | 填充（/4） | 取值 | 一句话 |
|---|---|---:|---|---|
| `Tags` | List（元素为 TableString） | 3 | 3 个单元素 List，互不相同 | 附加材质标签字符串列表 |

- `schema_reference.json`：objects=4、1 个 prop `Tags`、used=3 / total=4、fill=0.75、samples=`['List[1]']`；`docs/UNIT_SCHEMA.md` L442：`| TAdditionalMaterialTags | 4 | 1 | Tags |`。全库重算一致。
- 属性 id 1257（`Tags`）；class_id=59。
- 重复性检查：**0** 个空 List、**0** 个长度 ≥2、**0** 个重复值、**0** 个大小写变体、**0** 个非本类 target。

### 2.2 4 个实例全值

| 对象 | `Tags` | 引用数 | 模板 | 单位 | 主要分布 |
|---|---|---:|---:|---:|---|
| `#18565` | **无属性**（0 props，不是 `Tags=[]`） | 12,014 | 3,010 | 2,611 | high 1,936 / mid 2,349 / low 2,349 / wreckedhigh 1,796 / wreckedmid 1,792 / wreckedlow 1,792 |
| `#103126` | `['dualquaternion']` | 803 | 803 | 372 | 全部是 TLodSelector 的 **high** |
| `#89821` | `['HasReflection']` | 764 | 252 | 252 | high 252 / mid 250 / low 250 / wrecked 各 4（另 2 条 TDebug high） |
| `#89545` | `['UseTriplanarMappingForDamage']` | 186 | 31 | 31 | TWreckage 六档各 31 |

- 引用占比：12,014 = **87.27%**；803 = 5.83%；764 = 5.55%；186 = 1.35%。
- `#18565` 的 2,611 个可直达命名对象 = 2,204 个 `TUniteAuSolDescriptor` + 407 个 `TUniteDescriptor`（`Missile_*` / `Smoke_*` 等导弹、烟雾特效实体）；其余 3 个标签的单位全是 `TUniteAuSolDescriptor`。
- #89821 是唯一在 `n.top_objects` 的实例；其它三个不在。原因不明（勿当共享判断依据）。
- 造出新对象的写法：`TAdditionalMaterialTags ( Tags : t11 = [ 'HasReflection' ] )`；空对象写成 `TAdditionalMaterialTags ( )`（社区 WSD 的写法）。

### 2.3 入边：13,767 条，全部来自 `TDepictionDescriptor.AdditionalMaterialTags`

- 对 126,019 个对象建全量反向引用索引：指向本类 4 个 id 的边 **13,767** 条，全部来自 `TDepictionDescriptor.AdditionalMaterialTags`。**无第二个字段、无第二个类**。
- `TDepictionDescriptor` 总数 15,909；有值 **13,767（86.54%）**，**缺省 2,142（13.46%）**。
  - 缺省分布：high 2,121 / mid 18 / low 1 / none 2。
  - 缺省 ≠ 空 List：全库没有任何描述符写空 List 或写错目标。
  - 缺省对象拆解：2,104 个 `TDepictionMissileSelector` 描述符（2,103 high + 1 none）+ 37 个 TLod 独有描述符（25 个驾驶员/飞行员模板的 18 high + 18 mid + 1 low，多为共享）+ 1 个共享 none 哨兵 #94254（TLod 与 Pylon 共用）= 2,142。
- 按父模板 Selector 类型的 **有值引用数**：`TWreckageAndLodSelector` 10,971；`TLodSelector` 2,409；`TDebugDepictionSelector` 365；`TDepictionPylonSelector` 22。

### 2.4 SelectorId × 标签 交叉表（对象数）

| SelectorId | #18565 空 | #103126 dualquaternion | #89821 HasReflection | #89545 triplanar | 有值合计 | 该 SelectorId 缺省 |
|---|---:|---:|---:|---:|---:|---:|
| high | 1,936 | 803 | 252 | 31 | 3,022 | 2,121 |
| mid | 2,349 | 0 | 250 | 31 | 2,630 | 18 |
| low | 2,349 | 0 | 250 | 31 | 2,630 | 1 |
| wreckedhigh | 1,796 | 0 | 4 | 31 | 1,831 | 0 |
| wreckedmid | 1,792 | 0 | 4 | 31 | 1,827 | 0 |
| wreckedlow | 1,792 | 0 | 4 | 31 | 1,827 | 0 |
| none | 0 | 0 | 0 | 0 | 0 | 2 |
| **合计** | **12,014** | **803** | **764** | **186** | **13,767** | **2,142** |

读法：`dualquaternion` 是唯一“只在 high”的标签；`HasReflection` 主要给存活三档（250 个单位），只有 4 个单位六档全带；`UseTriplanarMappingForDamage` 六档全带（31 艘船）；`#18565` 是全状态回退默认。

### 2.5 11 种模板签名（5,175 个 TDepictionTemplate）

| # | Selector 类 | 各槽位的标签 | 模板数 | 例 |
|---:|---|---|---:|---:|
| 1 | TDepictionMissileSelector | high 缺省 / none 缺省 | 2,103 | 91306 |
| 2 | TWreckageAndLodSelector | 六档全 `#18565` | 1,550 | 47328 |
| 3 | TLodSelector | high `#103126` / mid `#18565` / low `#18565` / none 缺省 | 803 | 81338 |
| 4 | TDebugDepictionSelector | high `#18565` | 388 | 18557 |
| 5 | TWreckageAndLodSelector | high/mid/low `#89821` / wrecked 三档 `#18565` | 246 | 55619 |
| 6 | TWreckageAndLodSelector | 六档全 `#89545` | 31 | 55278 |
| 7 | TLodSelector | 四档全缺省 | 25 | 81681 |
| 8 | TDepictionPylonSelector | high `#18565` / none 缺省 | 22 | 94154 |
| 9 | TWreckageAndLodSelector | 六档全 `#89821` | 4 | 55698 |
| 10 | TDebugDepictionSelector | high `#89821` | 2 | 55675 |
| 11 | TWreckageAndLodSelector | 仅 high `#18565`（孤立链） | 1 | 114918 |
| | | **合计** | **5,175** | |

- 有任意标签的模板 **3,047 / 5,175（58.9%）**；完全无标签 **2,128** = 2,103 个 TDepictionMissileSelector + 25 个 TLod 驾驶员/飞行员子外观。
- 指向非空标签的模板：803 + 252 + 31 = 1,086；非空标签描述的 descriptor 共 803 + 764 + 186 = **1,753** 条（11.0%）；其余 12,014 条都指空 #18565。
- 说明：12,014 是**不同 descriptor** 的入边数；按模板槽位会把 26 个共享描述符重复计，得到 12,055（差 41）。

### 2.6 四种标签各自覆盖谁（必读）

#### `HasReflection`（#89821，764 条）— 几乎只给“现役直升机的存活 LOD”

- 252 个模板 / 252 个 `TUniteAuSolDescriptor` 单位（每个单位恰 1 个模板）；全部是直升机（网格路径 `.../Helicos/...` 或 `.../Chinook_HC_Mk1...`）。
- 250 个 `TWreckageAndLodSelector` 模板：
  - **246 个**只给 `high/mid/low`，`wrecked*` 仍用 `#18565`（例：Unit_A109_CM_ITOW_ITA #20295 → 模板 #55619：high #74511 / mid #74512 / low #74513 → #89821，wrecked #74514–#74516 → #18565）。
  - **4 个**六档全带：Unit_AH1J_ROK #20309→#55698、Unit_AH1T_ROK #20312→#55719、Unit_AH1T_Sea_Cobra_IP #20313→#55725、Unit_AH1W_Super_Cobra #20314→#55732。
- 2 个 `TDebugDepictionSelector` 模板只给 high：Unit_AH1_Cobra_Sidewinder #20305→#55675、Unit_MI24_Hind #20417→#56177。
- **没有 HasReflection 的直升机**：261 个 TWreckage 直升机外观模板中 250 带 / 11 不带（10 个真实单位 + 孤立 #114918）：
  `Unit_AB206_ITA`(#55661)、`Unit_CH136`(#55899)、`Unit_CH147`(#55903)、`Unit_CH46`(#55910)、`Unit_CH46_Phrog_US`(#55914)、`Unit_Hkp_6A`(#56037)、`Unit_KV_107_JAP`(#56058)、`Unit_Pvhkp_9A`(#56531)、`Unit_Tzefa_B`(#56650)、`Unit_Tzefa_E`(#56656)。
- 另有 4 个网格带 Helicos 路径的 `TDepictionPylonSelector` 模板用 #18565（那是挂架，不是本类直升机外观模板）；2 个 TDebug 直升机模板已带 #89821。
- 社区实例：`XJU9_FPV_Visual_CHI.unit.wsd` L192–194 的 high 写 `Tags=['HasReflection']`，L215 mid、L239 low 引用同一个 tag 对象；L260–261 的 wreckedhigh 用空 tag 对象（`@object_39`，Tags 省略），L282/L303/L691 复用。即社区按“存活档开反射、残骸档关”的同一模式写。

#### `UseTriplanarMappingForDamage`（#89545，186 条）— 31 艘船，六档全带

- 31 个 `TWreckageAndLodSelector` 模板 × 6 状态（high/mid/low/wrecked*）= 186 条；31 个单位全是 `/Bateaux/` 船只。
- 31 个单位：Chamsuri、Combat_Boat、Donghae、Fremantle、Hatsuyuki、Howitzer、Komar、Kongo、LCM_8、LCU1610、Lafayette、Muna、Najin、Nanuchka_III、Osa、PC_Chong_ju、Paek_Ku_52、Pegasus、Pohang、Shantou、Shmel、Sovremenny、Tarantul_III、Type_037_II、Type_051_Luda、Type_053HT_Jianghu_III、Type_068_Yuqing、Type_21_Frigate、Type_62_Shangai、Udaloy_II、Zippo。
- **例外**：32 个 `/Bateaux/` TWreckage 模板里只有 `Unit_Oliver_Hazard_Perry` #20275 → 模板 #55434 六档仍全空（#18565）。
- 例：Unit_Chamsuri #20261 → ApparenceModel #30487 → carrier #43392 → 模板 #55278 → 六条 descriptor #73853–#73858 全部 → #89545。

#### `dualquaternion`（#103126，803 条）— 803 个步兵武器 TLod 的 high 档

- 恰好 803 个 `TLodSelector` 模板的 **high** 描述符：每个模板 1 条、共 803 个模板 / 803 条 descriptor / 372 个 `TUniteAuSolDescriptor` 单位。
- 来源：742 个由 `TTimelyReceiverFactoryCarrier` 挂在 `TWeaponModelHolder`（`GfxWeaponModel` 372 + `GfxSecondaryWeaponModel` 370），另 61 个由 `TSubDepiction`（Anchor=`Arme_1` 60 个、`Arme_2` 1 个）挂在父模板 `SubDepictions` 下。
- 单位→模板数：1 个模板的 2 个单位（Unit_Soldat_Allemand_Leger_SOLO #19862、Unit_Soldat_US_Leger_SOLO #19866）、2 个的 324 个、3 个的 33 个、4 个的 12 个、6 个的 1 个（Unit_Riflemen）。
- 网格路径：742 个 `.../Infanterie/...` + 61 个 `.../Ammo/Armes/...`。
- **同一模板 high/mid/low 的 FileName 完全相同（803/803）**；mid/low 的 AdditionalMaterialTags 都是 #18565，none 缺省。所以这更像“高档才开 DQS”的质量开关，而不是换网格。
- **TLodSelector 共 828 个模板**：803 个 high 带 dualquaternion；剩 **25 个**（全部是 Driver_*/Pilote 驾驶员/飞行员子外观）整个 AdditionalMaterialTags 字段都不写：
  #81681、#81831、#81845、#81867、#81902、#82249、#82459、#82476、#82641、#83136、#83196、#83251、#83604、#83625、#83736、#84018、#84224、#84566、#84665、#86758、#89021、#89825、#114619、#114625、#114631。
  例 #81681 的 high #94631 与 mid #94632 的 MeshDescriptor 都是 #103330（Driver_ITA.Ase2NdfBin）。

#### `#18565`（空，12,014 条）— 无附加标签的默认值

- 3,010 个模板，2,611 个直接命名对象（2,204 个 `TUniteAuSolDescriptor` + 407 个 `TUniteDescriptor` 导弹/烟雾等实体；另有 1 个 `TBaseUniteConstantes.GfxFumigene` 烟雾模板 #18557）。
- 按模板槽位拆：1,550 个六档全空 TWreckage + 246 个 HasReflection 模板的 3 个 wrecked 档 + 1 个孤立 high-only + 803 个 TLod 的 mid/low + 388 个 TDebug + 22 个 Pylon。
- 4 个没有直接单位的模板：3 条孤立链（#114918→carrier#114917、#114997→#114996、#115008→#115007，carrier 无入引用）以及 GfxFumigene #18557（carrier #18544 ← TBaseUniteConstantes #18529.GfxFumigene）。
- 旧 bigmek 的 units_using=2612 = 2,611 个直接命名对象 + 这 1 个 GfxFumigene。

### 2.7 共享 / 复用

- 4 个都是全库共享的**值对象**（每个模板只需改指针）：#18565 12,014 条、#103126 803 条、#89821 764 条、#89545 186 条引用。没有任何“私有 tag 对象”。
- 非空标签的单位集合两两不交（252 / 31 / 372，共 655 个）；655 个全部都是 #18565 的 2,611 个命名对象之一：**任何用到非空标签的单位都至少另有一处指向 #18565**（通常是另一个 LOD 或 wrecked 状态），是天然的“有特效时配一个空回退”的模式。
- 一个 descriptor 只指一个 tag 对象；4 个对象从未在同一个 descriptor 上同时出现。

## 3. 每个标签大概是什么意思

| 标签 | 字面含义 / 推断 | 数据支持 | 置信度 |
|---|---|---|---|
| `HasReflection` | 打开该 LOD 材质的反射（环境/镜面反射）开关 | 252 个直升机模板、只给存活档；社区 WSD 把 high/mid/low 设为 HasReflection、wrecked 回空 | 推测（无引擎直接证据） |
| `UseTriplanarMappingForDamage` | 伤害/残骸贴图用 triplanar（三平面）映射，避免 UV 接缝 | 31 艘船六档全带，中英文名称直译 | 推测（无引擎直接证据） |
| `dualquaternion` | 用双四元数蒙皮（Dual Quaternion Skinning）变换骨骼 | 只在 803 个步兵武器 TLod high；**本机 exe 唯一 literal 证据**：WarGame3.exe 的 `TUniformShaderParameterSkinningArray` 构造器写 `dualquaternion` | 较强推测（字面量+类名；未实测） |
| 空 `#18565`（无 Tags） | 不开启额外材质开关（默认） | 87.27% 的引用；社区空对象；WRG-Patcher 把 properties.empty() 的 TAdditionalMaterialTags 当 SharedTerminal | 确定（结构） |

**EXE 旁证（只读静态，未启动游戏）**：

- 本机 `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe`（30,103,040 B）ASCII/UTF-16 扫描：`dualquaternion` 仅 1 处，VA **0x19768D8**（文件偏移 0x1575CD8，`.rdata`）；`HasReflection`、`UseTriplanarMappingForDamage` 均 0 命中。`Data` 下 ≤120MB 文件也只在 10 个 exe 里命中 `dualquaternion`。
- VA 0x19768D8 的唯一 xref 是 `0x7A2725 push 0x19768D8`（`archive/shelved/reverse_engineering/re_xrefs.pkl`）。它位于函数 **0x7A26C0**：`new(0x2C)` → 写 vtable **0x1976898** → `[obj+0x28]` 用 0x4E79E0 初始化字符串 `dualquaternion`。
- vtable 0x1976898 → MSVC CompleteObjectLocator 0x1B4CAE8 → TypeDescriptor 0x1E3D750 → **`.?AVTUniformShaderParameterSkinningArray@Eugen@@`**（`re_rtti.txt:3330` 同名）。相邻的 4 个同类构造是 `TUniformShaderParameterRenderDate` / `SortValueFromMesh` / `SubLocalPassIndexAndCount` / `SubLocalPassPointLightColorAndFalloff`。→ 该字符串是 Eugen uniform shader 参数系统里 **SkinningArray 的具名取值**，支持“双四元数蒙皮”的解释。
- `re_rtti.txt`：2271–2272 有 `TAdditionalMaterialTags` 的 RTTI（含 TInstanceIndexedAndCounted 包装），15485–15488 / 15578 有它的 refptr property traits / TPropertyFastAndDumbReadWriteField。说明它是普通可选引用对象、Tags 是普通可读写属性，没有专门的 tag 枚举类型。
- WRG-Patcher 源码（只是数据分类规则，不是引擎行为）：`RenderRules.h` L145–148 只有 `className=="TAdditionalMaterialTags" && properties.empty()` 才被判为 SharedTerminal（原版只有 #18565）；L332–334 PylonObject 同样；L228 只允许 `TDepictionDescriptor.AdditionalMaterialTags → TAdditionalMaterialTags` 这条边；`GraphEquivalence.h` L90 把本类列入 CopySafe。

## 4. 怎么用 / 怎么改

1. **定位**：单位 → `Modules['ApparenceModel']` → `TApparenceModelModuleDescriptor.Depiction` → `TTimelyReceiverFactoryCarrier.DepictionTemplate` → `TDepictionTemplate` → `DepictionAlternatives[i]` → `TDepictionDescriptor.AdditionalMaterialTags` → 本类。T-34 的链：#19914→#28611→#41578→#53658→#70657..#70662→#18565。
2. **它不在 Modules 里**，也不是 `TDepictionDescriptor` / `TResourceMultiMaterialMesh`。想给某个 LOD 加材质开关，改的是 **descriptor 的 AdditionalMaterialTags 指针**（先 clone descriptor，如果它被共享）。
3. **克隆标签再改**：clone 4 个共享对象之一（例：clone #18565，写 `Tags=['HasReflection']`），把目标 descriptor 的 `AdditionalMaterialTags` 指到克隆体。**绝不就地改 4 个原版对象**。
4. **注意状态粒度**：TLod 的 high/mid/low/none 是 4 条 descriptor；TWreckage 6 档同理。想改整套模板，逐条换（或整套 clone 模板/描述符）。
5. **空标签**：保留 `#18565` 即可；也可以 clone 一个空 `TAdditionalMaterialTags ( )`（社区 WSD 就是这样）。`TDepictionDescriptor` 本身也允许整个字段缺省（2,142 条），两者是否等价未实测。
6. **字符串写法**：`HasReflection` / `UseTriplanarMappingForDamage` / `dualquaternion`（全小写）。原版没有多词 List，先单标签用。
7. 网格和 Selector 不动。改完用 `unit_editor check`；克隆描述符后确认 `DepictionAlternatives` 指向的是新描述符。
8. 可复现：`python core\ndf_explore.py class-objs TAdditionalMaterialTags --limit 10` 输出上述 4 个 id；用 `core/ndf_explore.Model`/`ndf` 可复算。

**改动示例（思路）**：要让 T-34 的 high 档带反射 → clone `TDepictionDescriptor #70657` 与 `TAdditionalMaterialTags #18565`；新标签写 `Tags=['HasReflection']`；新描述符的 AdditionalMaterialTags 指新标签；把 clone 的模板 #53658 的 `DepictionAlternatives[0]` 指新描述符。若只改指针而不克隆模板，就只影响 T-34 high 一处（并且要保证不碰共享对象）。

## 5. 坑

1. **4 个实例全是全库共享**：#18565 12,014 条、#103126 803 条、#89821 764 条、#89545 186 条。就地改 Tags 会一次改掉几百到上万条描述符。先 clone。
2. **唯一入边字段**：`TDepictionDescriptor.AdditionalMaterialTags`（全库 13,767 条，只有这一个类/字段）；它不接模板、不接 Selector、不进 Modules，也没有任何出边。
3. **标签按 descriptor（LOD/状态）生效，不按模板**：803 个 TLod 模板只在 high 用 #103126，mid/low 是 #18565；246 个直升机模板只给 high/mid/low #89821、wrecked 回 #18565；31 艘船六档全 #89545。只改 high 不会改到 mid/wrecked。
4. **原版 Tags 列表全是长度 1**：没有空 List、没有多标签、没有重复、没有大小写变体。多标签的语义未知，不要直接拼 `['HasReflection','UseTriplanarMappingForDamage']` 当“既定行为”。
5. **字符串无 enum 校验**：`hasreflection` / `DualQuaternion` / 自造词预期静默无效（未测）；不能按词义猜别的名字。只有 3 个已知值。
6. **“空”的三种写法**：#18565（0 属性）、空 TAdditionalMaterialTags（无 Tags 属性）、`Tags=[]`，以及 descriptor 字段整条缺省（2,142 条）是否完全等价未测；不要给 #18565 加 `Tags:[]`（它现在是共享的 12,014 条默认值）。
7. **覆盖范围被限死**：HasReflection 252 模板（251 带 Helicos 路径 + 1 个 Chinook_HC_Mk1 #55945），UseTriplanar 31/32 艘船，dualquaternion 803/828 TLod（25 个 Driver/Pilote 没有）；不要把标签当通用材质开关。
8. **4 个全带 HasReflection 的 AH-1（#55698/#55719/#55725/#55732）与 2 个 TDebug（#55675/#56177）是特例**；10 个直升机单位无 HasReflection、Oliver_Hazard_Perry 无 triplanar。复制“某个样例模板”时要意识到这些例外。
9. **dualquaternion 的 803 个模板 high/mid/low FileName 完全相同**；不要为了加 DQS 去改 MeshDescriptor，也不要以为换高档就是换网格。
10. **#89821 是四个中唯一在 `n.top_objects` 的**；另外三个不在。原因未知，别用它推断共享状态。
11. **T-34 的 6 条 descriptor 是私有的，但它们的标签对象 #18565 是共享的**；只改一条 descriptor 的指针没问题（克隆后），但如果直接改 #18565 就全库起飞。
12. `schema_reference.json` 的 `Tags` samples 只有 `['List[1]']`、used=3/4；#18565 没有属性是合法样本，不能因此认为它不能用。

## 6. 实验规格（全部 `not_run`；需 lead 的统一测试通道）

| id | 做什么 | 预期 / 判读 |
|---|---|---|
| AMT-T01 | clone T-34 high #70657 + #18565 → `Tags=['HasReflection']`，指向新标签，接回 T-34 克隆链；看近景反射 | 有变化→ HasReflection 对坦克材质也有效；无变化→仅直升机/特定材质有效 |
| AMT-T02 | 克隆 Unit_2eme_REP #18648 的 TLod 链（模板 #81338）：A high #94251 改空；B mid #94252 改 #103126 | 看步兵武器蒙皮变形（手腕/枪身 candy-wrapper）；A 变差、B 变好则支持 DQS |
| AMT-T03 | 克隆 Unit_Chamsuri #20261 的 #55278 六档；A 只 wreckedmid #73857 改空；B 六档全改空；以及给 Oliver_Hazard_Perry 的克隆六档加 #89545 | 看残骸/受击贴图 UV 接缝/错位；支持 triplanar 解释 |
| AMT-T04 | 克隆 T-34 high：a 删字段；b 新建空 TAdditionalMaterialTags；c `Tags=['hasreflection']`；d `Tags=['HasReflection','UseTriplanarMappingForDamage']`；e `Tags=['NoSuchTag']`；与原 T-34 对照 | a/b/e 与原始无差 → 缺省=空、未知忽略；c 无差 → 区分大小写；d 看是否叠加/只认首个 |
| AMT-T05 | 克隆 Unit_AH1J_ROK #20309 → #55698（六档全 #89821），只把 wreckedhigh/mid/low (#74684–#74686) 改空；看残骸是否失去反射 | 支持 HasReflection 按 descriptor 状态生效；与普通 246 模板对照 |
| AMT-T06 | clone #89821 内容相同，把 Unit_A109_CM_ITOW_ITA #55619 high #74511 指向新对象 | 结果不变 → 引擎按 Tags 内容不按对象身份；若消失则对象身份有作用 |
| AMT-T07 | 在 #81338 克隆上交换 high/mid 的标签指针（high 空，mid dualquaternion）；给 Driver 模板 high 加 #103126 | 看是哪一档出现 DQS，验证 per-descriptor；验证乘员外观是否也能被 DQS 影响 |

## 7. 证据（本次复核记录）

- 全库只读重算（`data/ndf/everything.ndfbin`，126,019 对象 / 375 类，`core/ndf_explore.Model`）：`TAdditionalMaterialTags` 4 个实例，class_id=59；声明属性恰 1 个（prop id 1257 Tags，List）；3/4 填写（fill 0.75），#18565 0 属性、其余 3 个各 1 个。与 schema_reference（objects=4, 1 prop, used 3/4, fill 0.75, samples ['List[1]']）及 UNIT_SCHEMA L442（4 / 1 / Tags）一致。
- 4 实例全值：#18565 `{}`；#89545 `Tags=['UseTriplanarMappingForDamage']`；#89821 `Tags=['HasReflection']`；#103126 `Tags=['dualquaternion']`。均无 ClassNameForDebug；仅 #89821 top=True；无长度≠1、无空 List、无重复、无大小写变体。
- 入边：126,019 对象全量反向索引 → 13,767 条，全部来自 TDepictionDescriptor.AdditionalMaterialTags；#18565 12,014 / #103126 803 / #89821 764 / #89545 186。本类 0 出边。
- TDepictionDescriptor 15,909；有值 13,767（86.54%）/缺省 2,142（13.46%）：high 2,121 / mid 18 / low 1 / none 2。无多标签或错目标。
- 2.4 交叉表：high 1,936+803+252+31+2,121=5,143；mid 2,349+250+31+18=2,648；low 2,349+250+31+1=2,631；wreckedhigh 1,796+4+31=1,831；wreckedmid 1,792+4+31=1,827；wreckedlow 同 1,827；none 2。合计 15,909。
- 5,175 个模板的 11 种签名（§2.5）逐项与所有 descriptor 交叉核对，合计 5,175。有标签 3,047；无标签 2,128（2,103 missile + 25 TLod Driver/Pilote）。
- HasReflection：252 模板 / 252 单位 / 764 条：high 252 / mid 250 / low 250 / wrecked 各 4；250 TWreckage = 246 存活三档 + 4 六档全带；2 TDebug。10 个无标签直升机单位与 11 个无标签 TWreckage 模板（含孤立 #114918）名单见 §2.6。
- UseTriplanar：31 个 TWreckage 模板 ×6 = 186，全部 /Bateaux/ 单位；32 个 /Bateaux/ TWreckage 模板中只 Oliver_Hazard_Perry #55434 没有。
- dualquaternion：803 个 TLod high descriptor / 803 模板 / 372 单位；来源 TWeaponModelHolder 742（GfxWeaponModel 372 + GfxSecondaryWeaponModel 370）+ TSubDepiction 61（Arme_1 60、Arme_2 1）；high/mid/low FileName 全同（803/803）；TLod 828 中另 25 个 Driver/Pilote 全缺省。
- #18565：12,014 条 / 3,010 模板 / 2,611 个直接命名对象（2,204 个 `TUniteAuSolDescriptor` + 407 个 `TUniteDescriptor`）；槽位拆解见 §2.6；4 个无单位模板 = 3 条孤立链 + GfxFumigene #18557。
- 旧浅层 03-visual.md 的“4 个标签对象 / 13,767 条 / 全库共享 / 别改 #18565”与 TDepictionDescriptor §2.5 的分布完全复现；旧档没有 §2.4–2.6 的交叉表、签名、单位覆盖与例外名单，这些是本次新增。
- 社区：bigmek field_docs 记 AdditionalMaterialTags『附加材质标签集合』count=13767；class_schema `{Tags: List}`；UNIT_PROPERTY_SCHEMA L202/L513 的 4 对象/2612units/13767/ share_optional；WRG-Patcher 规则见 §3。
- 本机 WarGame3.exe（未启动）静态：dualquaternion 字面量 0x19768D8 / xref 0x7A2725 / 构造函数 0x7A26C0 / vtable 0x1976898 → TUniformShaderParameterSkinningArray；另两个标签字面量 0 命中。`re_rtti.txt` 2271–2272、15485–15488、15578、3330 可对照。

## 8. 未解 / 不确定

- HasReflection / UseTriplanarMappingForDamage 的**精确渲染语义与生效条件**未知（可能是特定 shader/材质槽；exe 里也没有这两个字面量）。
- `Tags` 是集合还是有序列表？多标签顺序/去重/上限/冲突未知（原版无 length>1 样本）。
- 未知词、拼错、大小写变体的行为未知；NDF schema 不校验 Tags 值。
- #18565（0 属性）、新建空对象、`Tags=[]`、descriptor 字段缺省是否完全等价未知。
- 为什么 10 个直升机单位没有 HasReflection、Oliver_Hazard_Perry 没有 triplanar、4 个 AH-1 六档全带、2 个 TDebug 也带？历史遗漏/材质差异/刻意未知。
- 为什么 dualquaternion 只给 803 个 TLod high（来自 TWeaponModelHolder 与 Arme 子外观），25 个 Driver/Pilote 没有、mid/low 也没有？既然三档 FileName 相同，判据是 LOD 质量还是骨架数未知。
- HasReflection / triplanar 的匹配机制（为何 exe 只有 dualquaternion 字面量）、#89821 为何独在 n.top_objects，都未知。
- 编辑器是否允许写 Tags 以外的属性（原版越界 0 次）、Tags 是否可写 NDF 允许但引擎不认识的词，未测。

## 9. 来源

- `docs/modules/DEEP_PLAN.md` §2（深度档案格式与验收标准）
- `data/reports/schema_reference.json` → `TAdditionalMaterialTags`（objects=4, 1 prop Tags used 3/4, fill 0.75, samples ['List[1]']）
- `data/ndf/everything.ndfbin`（126,019 对象 / 375 类；`core/ndf_explore.Model` 全量只读重算）
- `docs/modules/03-visual.md` L111–127（旧浅层；L120 / L125）
- `docs/modules/00-overview.md` §2–§3（外观链）
- `docs/modules/deep/TDepictionDescriptor.md` §2.5（L91–102）；`data/modules/deep/TDepictionDescriptor.json`
- `docs/modules/deep/TDepictionTemplate.md` L87、L166；`docs/modules/deep/TDepictionPylonSet.md` L81、L110、L144；`docs/modules/deep/TWeaponModelHolder.md` L88、L155、L188–189；`data/modules/deep/TDepictionTemplate.json`、`TDepictionPylonSet.json`、`TGfxDescriptorRotor.json`
- `docs/UNIT_SCHEMA.md` L442；`docs/NDF_DATA_GRAMMAR.md` §5.1 L504、§6 L557；`docs/UNIT_AUTHORING_GUIDE.md` §3.7 L365/L380、§4.5 L389
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/visuals.md`（Materials / Models and LODs；无本类字段说明）
- `archive/research/rd_mod-src/development/docs/DATA_MODEL.md`（外观链）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_FPV_Visual_CHI.unit.wsd` L192–194 / L215 / L239（HasReflection 复用于 high/mid/low）、L260–261 / L282 / L303 / L691（wrecked 空对象）
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_J20_CHI.unit.wsd` L179、`XJU9_ZTZ_99A_CHI.unit.wsd` L182 等（空 TAdditionalMaterialTags 写法）
- `archive/research/WRG-Patcher-src/src/ndf/classification/RenderRules.h` L145–148 / L228 / L332–334；`GraphEquivalence.h` L90
- `archive/shelved/bigmek_data/schema/field_docs.json`、`class_schema.json`；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md` L202 / L513
- `archive/shelved/reverse_engineering/re_rtti.txt` L2271–2272 / L15485–15488 / L15578 / L3330；`re_xrefs.pkl`
- 本机 `D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe` 静态只读（未启动）：字符串扫描 + capstone 反汇编 0x7A26C0 / 0x7A2725 + MSVC RTTI（vtable 0x1976898）
- web_search 关键词：`"TAdditionalMaterialTags" Wargame`、`"HasReflection" wargame modding`、`"UseTriplanarMappingForDamage"`、`Wargame Red Dragon "dualquaternion"` —— 无相关公开字段级文档/源码
