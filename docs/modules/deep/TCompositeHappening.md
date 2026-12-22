# TCompositeHappening — 复合 Happening（“效果 + 声音”容器）

> **状态**：`needs_test` · **置信度**：结构确定（数据全量复算）/ 运行期语义未测
> **档案**：[TCompositeHappening.json](../../../data/modules/deep/TCompositeHappening.json) · 2026-12-21 · `deep-compositehappening`
> **口径**：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65…9dc2c8`，126,019 对象 / 375 类）全库只读重算；schema 来自 [schema_reference.json](../../../data/reports/schema_reference.json)。本轮未启动游戏，`tests` 全部 `not_run`。

## 0. 一句话

**TCompositeHappening 是 happening 家族里的“多路分发/打包”节点**：唯一字段 `SubHappenings` 是 1–2 个对象引用的有序 List，自身没有任何时长、延迟、概率或条件；它的存在只是让 `TDepictionTemplate.Actions` 的一条键（值只能是一个引用）能同时带“开火效果 + 声音”等 1–2 个子事件。

| 项目 | 复算结果 |
|---|---:|
| 实例数 | **742**（`schema_reference.objects = 742`，数据 742） |
| 声明属性 | **仅 1 个**：`SubHappenings`（属性 id 1019，List） |
| 长度 | 1 个：54；2 个：688；0 个 / ≥3 个：**0** |
| 子引用 | 1,430 条 → 582 个不同对象 |
| 入边 | `TDepictionTemplate.Actions` 5,959 + `TMimeticWorldDescriptor.Happenings` 1 = **5,960** 条，2,193 个 owner |
| 被引用实例 | 727 个；**15 个 0 入边** |
| T-34 | 三个开火 composite：`#59858`（tag1）、`#59859`（tag2）、`#59002`（tag3） |

## 1. 它在“动作语句”系统里做什么

```text
TMountedWeaponDescriptor #70663 { EffectTag = "weapon_effet_tag1", TirContinu 未设 }
TDepictionTemplate #53658.Actions 的键 ["weapon_effet_tag1", "tir", "1"]
   ↓ 值（单一对象引用）
TCompositeHappening #59858                 ← 本类：只负责“把一条键变成两个子 happening”
   ├─[0] TSequencingActionHappening #81182
   │       → TActionDescriptorLaunchEffetOnSousMobile #94119（SousMobile、LocalVariables、MaxDuration）
   │       → TActionCall #102835（Action TRAN + NamedParams）
   └─[1] TSoundHappening #81412
           → SoundDesc #94350 / SoundDescLR #94351
           → TSoundDescriptor → TSoundStream（.wav）
```

* **谁在用**：`TDepictionTemplate.Actions`（外观模板的字符串键 → happening，**5,959 条 composite 值**）和唯一一个全局 `TMimeticWorldDescriptor #113619.Happenings`（`impact` → `#113622`，1 条）。全库递归扫描没有第三个 owner 类/属性。
* **它不做什么**：没有 delay / duration / probability / condition / enabled / weight 字段。时间在 `TActionCall`/`MaxDuration`/`TSoundSettings` 等更深层；条件由 `TSelectHappening`/`TImpactHappening` 的矩阵或 `TMountedWeaponDescriptor`/`EffectTag` 的匹配负责。
* **名字陷阱**：`TSequencingActionHappening` 虽然叫 Sequencing，但**只包 1 个 `ActionDescriptor`**（365/365），不是多 happening 排序器。原版唯一能把多个 happening 装进一个值的就是 `TCompositeHappening`。
* **引擎侧**：RTTI 里有抽象基类 `TAbstractHappening`、`TCompositeHappening`、运行时类 `TCompositeHappeningInstance` 及其 `TPoolAllocation`（[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L6145、L15534–15537），说明运行期会为触发建实例；**实例是否按 List 顺序/并发执行，RTTI 与公开文档都看不出来**。
* **社区叫法**：WGRD Mod Toolkit 的武器编辑器把左侧面板叫 **Happening Composite**，写明是 “sounds and visual effects triggered when the weapon fires”，可 `+ Add happening → Firing sound / Firing effect`，还可用 `Group` 与卡片顺序整理多个 happening（[weapon-editor.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md) L8/L30/L59）。这佐证“打包”用途，但该仓库只有文档、没有类名 ↔ UI 节点映射；不要把 `Group` 直接等同本类当成已证实。

## 2. 数据核验（742 核实）

### 2.1 属性与长度

* `TCompositeHappening` 在 NDF 类定义里**只有 1 个声明属性** `SubHappenings`，742/742 全部填值；没有 `_ShortDatabaseName`/`ClassNameForDebug`，也没有其它隐藏 prop（遍历 742 个对象的所有 `props` 只有这一项）。
* List 长度：**1 → 54；2 → 688**。无空表、无自引用、无 List 内重复引用。
* 由于 54 个单子项全是 `TFiringHappening`，旧浅层说的“只挂一个 Sound 也能跑”**不是原版数据**（详见 §6）。

### 2.2 子类（直接子项）

| 子类 | 引用条数 | 不同对象 | 被复合直接引用的比例 | 其 `ActionDescriptor` 指向 |
|---|---:|---:|---:|---|
| `TSoundHappening` | 673 | 186 | 186 / 225 | 声音字段（SoundDesc/LR/List） |
| `TSequencingActionHappening` | 416 | 199 | 199 / 365 | `TActionDescriptorLaunchEffetOnSousMobile` 192 / `TActionCall` 7 |
| `TFiringHappening` | 298 | 161 | **161 / 161（全部）** | 全为 `TActionDescriptorLaunchEffetOnSousMobile` |
| `TBombHappening` | 41 | 34 | **34 / 34（全部）** | 全为 `TActionCall` |
| `TImpactHappening` | 2 | 2（#113623、#113629） | 2 / 2 | 走自己的 `Happenings` 矩阵（多 `TSelectHappening`/`TSequencingActionHappening`） |
| **合计** | **1,430** | **582** | 235 个对象被 >1 个复合用 | |

### 2.3 有序组合（7 种，无其它）

| `SubHappenings`（按 index） | 实例数 | 复用条目 | 主要键 / 备注 |
|---|---:|---:|---|
| `[TSequencingActionHappening, TSoundHappening]` | **393** | 3,541 | 3 段 `tir` 1,366 + 2 段 `weapon,N` 2,175 |
| `[TFiringHappening, TSoundHappening]` | **239** | 1,499 | 全部 `tir_c`；T-34 tag3 是此形 |
| `[TFiringHappening]`（单） | **54** | 171 | 全部 `tir_c`、无声音 |
| `[TBombHappening, TSoundHappening]` | **41** | 542 | 全部 3 段 `tir`（tag1–tag4） |
| `[TSequencingActionHappening, TSequencingActionHappening]` | **9** | 181 | 2 段 `weapon,N` 180 + 3 段 `tir` 1；第 2 项是额外视觉，不是声音 |
| `[TFiringHappening, TSequencingActionHappening]` | **5** | 25 | 全部 `tir_c`；第 2 项同上 |
| `[TImpactHappening, TImpactHappening]` | **1** | 0（Actions） | 只有 mimetic world 的 `impact`→`#113622` |

* **673/673 个 `TSoundHappening` 都在 index 1**，没有 Sound 在 index 0；这像“视觉先、声音后”的作者约定，但运行时是否按顺序/是否强制未知。
* 第 2 项不一定是声音：**14 个复合**（5 Firing+Seq、9 Seq+Seq）的第 2 项是 `TSequencingActionHappening`，内包 `TActionCall`，多数 `Action = FX_Vehicule_Dest02_Fire`，1 个是 `FX_Binder_Deplacement_Chenilles`。**按类型判断，别按位置判断。**
* 5 个 Firing+Seq：`#60065`（[81282, 81890]，18 用）、`#61269`（[81822, 81890]，2）、`#72794`（[81821, 81890]，3）、`#74545`（[81463, 89843]，1）、`#78733`（[91513, 92476]，1）。
* 9 个 Seq+Seq：`#72041`、`#94781`、`#95084`、`#95385`、`#95949`、`#96247`、`#96314`、`#96374`、`#108942`。

### 2.4 可达对象（从 742 个复合出发 BFS）

2,706 个对象 / 18 类：`TCompositeHappening 742`、`TSoundDescriptor 354`、`TActionDescriptorLaunchEffetOnSousMobile 353`、`TSequencingActionHappening 220`、`TActionCall 214`、`TSoundHappening 206`、`TSoundStream 190`、`TFiringHappening 161`、`TPinnableValue 71`、`TSoundDescriptorList 62`、`TConstantFloat 58`、`TBombHappening 34`、`TSoundSettings 19`、`TSelectHappening 14`、`TConstantInteger 3`、`TConstantBool 2`、`TImpactHappening 2`、`TIntrinsicCall_NParam 1`。
其中 14 个 `TSelectHappening` **只在 `TImpactHappening` 的矩阵深处**，不是 composite 的直接子项。

## 3. 入边 / 键族 / 谁在引用

### 3.1 只有两个 owner 类

| owner | 属性 | 条数 | 范围 |
|---|---|---:|---|
| `TDepictionTemplate` | `Actions` | **5,959** | 2,192 个模板（5,175 个的 42.4%）；占全部 Actions 25,775 条的 23.1% |
| `TMimeticWorldDescriptor` | `Happenings` | **1** | 唯一实例 `#113619` → `#113622` |

其余 owner 类为 0。727 个 composite 被引用（Actions 里 726 个 + 只在 mimetic 的 `#113622`）；**742 − 727 = 15 个 0 入边**（`#113315`、`113321`、`113327`、`113331`、`113335`、`113339`、`113340`、`113344`、`113345`、`113348`、`113352`、`113356`、`113360`、`113364`、`113368`；全部 Seq+Sound）。

### 3.2 键族（所有 5,959 条 composite 值）

| 键族 | 段 | 条目 | 模板 | 不同 composite | 子项形态 |
|---|---:|---:|---:|---:|---|
| `[weapon_effet_tag*, tir_c, 槽]` | 3 | 1,695 | 1,167 | 298 | Firing+Sound 1,499；Firing-only 171；Firing+Seq 25 |
| `[weapon_effet_tag*, tir, 槽]` | 3 | 1,909 | 805 | 321 | Seq+Sound 1,366；Bomb+Sound 542；Seq+Seq 1 |
| `[weapon, 1..5]` | 2 | 2,355 | 801 | 107 | Seq+Sound 2,175；Seq+Seq 180 |
| 合计 | | **5,959** | **2,192** | **726** | |

* 3 段键共 96 种、2 段键 5 种（`weapon,1..5`：696/485/725/447/2）；**没有 1 段键指向 composite**，也没有模板/ composite 同时跨 2 段与 3 段键（0 例）。
* 按模板 Selector：`TWreckageAndLodSelector` 3,597 条、`TLodSelector` 2,355 条、`TDebugDepictionSelector` 7 条。**`TDepictionMissileSelector` 的 2,103 个模板、`TDepictionPylonSelector` 的 22 个模板 `Actions=0`**（不是“少了 composite”，而是整张 Actions 为空）→ 社区“导弹没有 TCompositeHappening”的说法数据上成立且更严格；别往导弹模板硬加 Actions。
* 键与武器挂载的软绑定：`TMountedWeaponDescriptor.EffectTag` = 3 段键的首段；第 2 段 `tir` / `tir_c` 与 `TirContinu` 相关（全库 3,657/3,660 相符，3 个 ProtoBatal 例外见 `TMountedWeaponDescriptor` 深档）；第 3 段 = 槽号 1..`NbFX`。步兵是 2 段 `['weapon',N]`。详见 [TDepictionTemplate.md](TDepictionTemplate.md) §3.3。

### 3.3 共享

* 被引用的 727 个 composite：入度 1 的 **243** 个，>1 的 **484** 个；最大 **270**（`#94301`、`#94303`），其后 `#59002` 220、`#94281` 200、`#94283` 187、`#75368` 120。T-34 三个：`#59858` 73、`#59859` 70、`#59002` 220。
* 582 个不同子对象中 **235 个被 >1 个复合共用**：`#60087`（TSoundHappening）被 **76** 个复合用、`#59045` 38、`#103131`（Seq）32、`#81699` 29、`#77638` 21。**只克隆顶层 composite 会共享这些子对象**。T-34 子项：`#81412` 被 16 个复合用、`#81182` 13、`#81184` 3、`#81185` 3。
* **同一个 composite 可服务同一模板的多条键**：481 个 `(模板, composite)` 对里有 ≥2 条键指向同一对象（如模板 `#49213`/`#49217`/`#49221`/`#49226` 里 `#62663` 同时作为 tag1、tag2 的 `tir_c` 值）。只改一个槽时也要克隆 composite 本体。

## 4. T-34 的三个开火复合（全链路）

入口：`Unit_T34_85M #19914` → `Modules['ApparenceModel']` → `TApparenceModelModuleDescriptor #28611` → `Depiction #41578`（`TTimelyReceiverFactoryCarrier`）→ `DepictionTemplate #53658`。T-34 的 Actions 共 11 键，其中 **3 个 composite 键**：

```text
[weapon_effet_tag1, tir, 1] → TCompositeHappening #59858
  [0] TSequencingActionHappening #81182
        → TActionDescriptorLaunchEffetOnSousMobile #94119
            SousMobile = "Fx_tourelle1_tir_01"; MaxDuration = 3.0; LocalVariables 9 个
            EffetToLaunch → TActionCall #102835
                Action TRAN = FX_Dest01_Batiment_Base_33_100_Call ; NamedParams 13
  [1] TSoundHappening #81412
        SoundDesc #94350 → TSoundDescriptor → TSoundStream #103182 = .../Canon/SFX_Tir_Canon_85.wav
        SoundDescLR #94351 → TSoundDescriptor → TSoundStream #103183 = .../Canon/SFX_Tir_Canon_85_LR.wav

[weapon_effet_tag2, tir, 1] → TCompositeHappening #59859
  [0] TSequencingActionHappening #81760
        → TActionDescriptorLaunchEffetOnSousMobile #94674
            SousMobile = "Fx_tourelle1_tir_01"; MaxDuration = 3.0; LocalVariables 9 个
            EffetToLaunch → TActionCall #103352
                Action TRAN = FX_Prod_Batiment_Base_Gyro_Call ; NamedParams 13
  [1] TSoundHappening #81412（与 tag1 共用同一个声音复合子项）

[weapon_effet_tag3, tir_c, 1] → TCompositeHappening #59002
  [0] TFiringHappening #81184
        ActionDescriptor → TActionDescriptorLaunchEffetOnSousMobile #94121
            SousMobile = "Fx_tourelle2_tir_01"; MaxDuration = 3.0; LocalVariables 9 个
            EffetToLaunch → TActionCall #102842
                Action TRAN = FX_Dest01_Batiment_Base_66_100_Call ; NamedParams 13
        WorldImpact = ["Mitrailleuse"]
        WaitBetweenShot = 0.2
        TargetPositionPhysicalPropertyName = "TargetPositionTurret2"
        FlyingTimeAndHitPhysicalPropertyName = "FlyingTimeAndHit2"
  [1] TSoundHappening #81185
        SoundDesc #94122 → TSoundDescriptor → TSoundStream #102843 = .../Bullet/SFX_Tir_127_Auto_550.wav
        SoundDescLR #94123 → TSoundDescriptor → TSoundStream #102845 = .../Bullet/SFX_Tir_127_Auto_550_LR.wav
```

**怎么读**：`#59858` 的 tag1 是“炮口大 FX + 85 炮声”，tag2 复用同一个 85 炮声但换 `FX_Prod_Batiment_Base_Gyro_Call`，tag3 是连发（`tir_c`）12.7mm 机枪的 `TFiringHappening` + 12.7 mm 声。**入边**（Actions 条目数）：`#59858` 73、`#59859` 70、`#59002` 220。**子项共享**：`#81182` 13、`#81412` 16、`#81184` 3、`#81185` 3。改任何一层都要整树克隆。

## 5. 唯一的非 Actions 入口：全局 impact 复合

唯一 `TMimeticWorldDescriptor #113619` 的 `Happenings` 是 4 键 map：

| 键 | 值 | 说明 |
|---|---|---|
| `Bushmaster` | `TContinuousSoundImpactHappening #113620` | 连续命中声（不是 composite） |
| `Mitrailleuse` | `TContinuousSoundImpactHappening #113621` | 连续命中声（不是 composite） |
| `impact` | **`TCompositeHappening #113622`** | = `[TImpactHappening #113623, TImpactHappening #113629]` |
| `impactWithoutSound` | `TImpactHappening #113623` | **正是 `#113622` 的 [0]** |

* `#113623` 可达 55 个对象：21 `TActionCall`、21 `TSequencingActionHappening`、4 `TSelectHappening`、5 `TPinnableValue`、2 `TConstantInteger`、1 `TIntrinsicCall_NParam`，**0 `TSoundHappening`**。
* `#113629` 可达 134 个对象：**21 `TSoundHappening`、56 `TSoundDescriptor`、20 `TSoundStream`、19 `TSoundDescriptorList`、10 `TSelectHappening`、7 `TSoundSettings`**。
* 因此数据把 `impact = 无声画面层 #113623 + 声音层 #113629` 直接摆出来了；`impactWithoutSound` 是同一份无声画面层的另一个入口。这是“复合 = 效果 + 声音”的第二个独立样本（未实测，CH-T5）。
* **不要改 `#113622` 或其共享子层**：它是全局 map，不是某个单位的私有链。

## 6. 怎么改 / 怎么用（可操作清单）

1. **找键，不找类**：车辆/飞机走 `单位.Modules → ApparenceModel（或 TModuleSelector）→ TApparenceModelModuleDescriptor.Depiction → TTimelyReceiverFactoryCarrier.DepictionTemplate → TDepictionTemplate.Actions`，键 = `[TMountedWeaponDescriptor.EffectTag, "tir"|"tir_c", 槽号]`；步兵走 `TGroupeCombatModuleDescriptor.GfxWeaponModels → TWeaponModelHolder.GfxWeaponModel` 的 carrier → template，键 = `["weapon", N]`。
2. **按模式选结构**：`tir` 3 段 → Seq+Sound 或 Bomb+Sound；`tir_c` → Firing+Sound 或 Firing-only（或 Firing+Seq）；2 段 `weapon,N` → Seq+Sound 或 Seq+Seq。原版没有 `tir_c`→Seq-only、也没有 `tir`→Firing 的样本。
3. **整树深克隆**：普通炮抄 `#59858` / `#59859`；连发抄 `#59002`；步兵抄任一 `["weapon",N]` 复合。递归包含：两个子 happening、`TSequencingActionHappening.ActionDescriptor → TActionDescriptorLaunchEffetOnSousMobile → EffetToLaunch(TActionCall)` 与 `LocalVariables`/常量、`TFiringHappening` 的 descriptor 和 4 个属性、`TSoundHappening` 的 `TSoundDescriptor`（`SoundDesc`/`SoundDescLR` 或 `SoundDescList`/`SoundDescLRList`）→ `TSoundStream`/`TSoundSettings`。只 clone 顶层会共用子节点（§3.3）。
4. **改视觉**：改 `[0]` 的 `TActionCall.Action`（TRAN 特效名）、`NamedParams`、`SousMobile`（挂点）、`MaxDuration`。**改声音**：克隆 `[1]` 的 `TSoundHappening` → `TSoundDescriptor` → `TheSoundStream.FileName`（T-34 的 `#94350→#103182` 是 `…/Canon/SFX_Tir_Canon_85.wav`，LR `#94351→#103183` 是 `…_LR.wav`）。**改连发**：`TFiringHappening.WaitBetweenShot`、`WorldImpact`、`TargetPosition…`、`FlyingTime…`（与炮塔成对，见 TFiringHappening 深档）。
5. **接回与键约束**：把克隆 composite 填到目标模板 `Actions` 的目标键；有同键就替换值（同模板键必须唯一，原版 25,775 条 0 重复键），没有就新增 `List<TableString>` 形式的键。新武器要命中它：挂载 `EffectTag` 与首段一致、`TirContinu` 与 `tir`/`tir_c` 一致、槽号 ≤ `NbFX`。只改 EffTag 名而不加键不会凭空产生效果（见 TDepictionTemplate 深档）。
6. **加减子项**：要静音只要画面 → 删 `[1]`（原版 54 个单 Firing 就是 `tir_c` 的无声音形态）；要补声 → 末尾加 `TSoundHappening`（index 1）。原版**没有**单 Sound；rd_mod 的 loitering 工作流用 clone 后 `SubHappenings=[#81412]` 的单 Sound composite 用于 `weapon_effet_tag4`（WSD 源，未实测），可作试验参考。>2 项 / 空表 / 嵌套 composite 只当实验（CH-T3）。
7. **别碰全局** `#113622` 和 `#113623`（§5）。
8. **自查**：每个引用能解析；新 composite 确实被某条 Actions 键引用（否则成为第 743 个孤儿）；保持“效果在前、声音在后”的原版顺序；步兵不要套 3 段键；导弹/Pylon 模板不加 Actions。

## 7. 坑（速查）

* **共享**：742 个 composite 只有 582 个不同子对象，235 个子对象被多个复合共用；`#60087`（Sound）被 76 个复合用。改任何子项前深克隆。
* **15 个孤儿**：`#113315`、`113321`、`113327`、`113331`、`113335`、`113339`、`113340`、`113344`、`113345`、`113348`、`113352`、`113356`、`113360`、`113364`、`113368` 都是 0 入边的 Seq+Sound。看起来像未接线的批次，别拿它们当“原版已跑通”的证据。
* **`[1]` 不是声音专用位**：5 个 Firing+Seq + 9 个 Seq+Seq 的第 2 项是 `TSequencingActionHappening → TActionCall` 的额外视觉。
* **原版单子项全是 Firing**：不要把旧浅层的“只挂一个 Sound”当原版形态；要测单 Sound 用 CH-T1 A。
* **没有参数可调**：改 composite 本身不会改时长/强度/延迟；要往更深层的 descriptor / NamedParams / TSoundSettings 去。
* **`TSequencingActionHappening` 不是多 happening 排序器**：只包 1 个 ActionDescriptor。
* **键型 ↔ 子型 100% 相关**：`tir_c` 1,695 条全是 Firing 开头；3 段 `tir` 全是 Seq/Bomb；2 段全是 Seq。别随意混。
* **两套键不混**：3 段只出现于 1,391 模板（TWreckage 1,384 + Debug 7），2 段只出现于 801 个 TLod 模板；没有交叉。
* **导弹/Pylon 模板 Actions 为空**（2,103 + 22 个模板）；社区也提醒不要给导弹硬加，MLRS 外观要与其 composite action 匹配。
* **顺序/上限都未实测**：673/673 Sound 在 `[1]` 是强约定，不是语义证明；RTTI 的 `TVectorWithInSituStorage<refptr<VTAbstractHappening>,4>` 的 4 是内联槽参数，不能当长度上限；rd_mod 工具在 WSD 源里生成过 4 个 Seq 的 composite（KJ-2000），但未在本轮验证加载。
* **没有名字**：742 个对象都没有 `ClassNameForDebug`，只能按 id/路径定位。
* **同一模板复用**：481 个 `(模板, composite)` 对用同一对象服务 ≥2 条键；只改一个槽要克隆本体。

## 8. 未决问题与实验规格（全部 not_run）

| # | 问题 | 实验 |
|---|---|---|
| 1 | 子项是并发、按序、还是只取部分？ | **CH-T2**：克隆 `#59002`，把 `[Firing, Sound]` 对调为 `[Sound, Firing]`，打 12.7mm 连发；都正常 → 顺序不敏感，失效 → 顺序有语义。 |
| 2 | 能否 >2 个？空表呢？ | **CH-T3**：克隆 `#59858`，A 加第三个（不同）声音在 index 2；B 空表；各自开炮。 |
| 3 | 单 Sound 合法吗？ | **CH-T1 A**：克隆 `#59858` 只留 `#81412`；B 只留 `#81182` 链；C 原样。预期 A 只剩声、B 只剩画面；若三组无差 → 接线或引擎行为与假设不同。 |
| 4 | 两半是否独立？ | **CH-T4**：只把 `[1]` 换成 `#81185` 的克隆（或只改 `[0]` 的 Action/SousMobile）；预期只变一半。 |
| 5 | `impact` 复合的两个 Impact 各是什么？ | **CH-T5**：克隆 mimetic map，把 `impact` 改指只含 `#113629` 或只含 `#113623` 的克隆；看画面/声音哪半消失。 |

其它 open questions：嵌套 composite 或直接 `TSelectHappening` 作子项（原版没有）；Toolkit 的 `Group` 是否等于本类（仓库只有文档）；15 个孤儿为什么存在；RTTI `TCompositeHappeningInstance` 内部是否有状态。全部条目见 JSON `open_questions`。

## 9. 关键证据与来源

1. **重算数据**：`TCompositeHappening` 742；1 个声明属性 `SubHappenings`（id 1019）；长度 54/688；1,430 子引用 / 582 不同对象；7 种有序组合（§2.3）；入边 5,959 Actions + 1 mimetic；727 被用、15 孤儿。全部来自 `core/ndf.py`、`core/ndf_explore.py` 与 `%TEMP%` 只读脚本。
2. **T-34 链**：`#59858` 73 用、`#59859` 70 用、`#59002` 220 用；子链 id 全部见 §4（`#94119→#102835`、`#94674→#103352`、`#94121→#102842`、声音 `#94350/#94351`、`#94122/#94123`、stream `#103182/#103183`、`#102843/#102845`、LocalVariables 9、NamedParams 13）。
3. **RTTI**：[re_rtti.txt](../../../archive/shelved/reverse_engineering/re_rtti.txt) L15527/L15534–15537/L15591；L6145–6146。
4. **社区工作流**：[aps.py](../../../archive/research/rd_mod-src/development/tools/runtime/weapon_targets/aps.py#L69) L69–100 把 `[Seq, Sound]` 重构成 `[TFiringHappening, TSoundHappening]`；[verify_data.py](../../../archive/research/rd_mod-src/development/tools/runtime/weapon_targets/verify_data.py#L176) 断言 `parts[1] == {ref: 59045}`；[loitering/build_data.py](../../../archive/research/rd_mod-src/development/tools/runtime/loitering/build_data.py#L96) 生成单 Sound；[configure_kj2000_source.py](../../../archive/research/rd_mod-src/development/tools/model_probe/configure_kj2000_source.py#L39) 在 WSD 源里生成 4 个 Seq；[refine_j20_data.py](../../../archive/research/rd_mod-src/development/tools/model_probe/refine_j20_data.py#L126) 手写 2 个 Seq。
5. **社区文档**：[weapon-editor.md](../../../archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md#L8)（Happening Composite = 开火音效+视觉；`Group`）；[TK3600's cheat sheets](<https://github-wiki-see.page/m/TK3600/Wargame-Red-Dragon-modding-wiki/wiki/TK3600's-cheat-sheets>)（导弹没有 TCompositeHappening；MLRS 外观匹配 CompositeAction；搜索摘要，`web_fetch` 超时）；[WARNO Modding — BMP-1BG coaxial mg](<https://steamcommunity.com/app/1611600/discussions/1/3415432483395492555/>) 的搜索摘要展示 `TCompositeHappening(SubHappenings=[FXWeapon_MMG_PKT_7_62mm, SFXWeapon_MMG_PKT_7_62mm])`（`web_fetch` 超时，未取全文）。
6. **仓库文档**：[03-visual.md](../03-visual.md) L172–184（旧浅层，本档案更正“只挂一个 Sound”）；[TDepictionTemplate.md](TDepictionTemplate.md) §3.3 / L150 起 / L289；[UNIT_AUTHORING_GUIDE.md](../../UNIT_AUTHORING_GUIDE.md) §3.7；[NDF_DATA_GRAMMAR.md](../../NDF_DATA_GRAMMAR.md) §3.2；[SCRIPTING.md](../../SCRIPTING.md) §2（语句图，无 composite 样例）；[UNIT_SCHEMA.md](../../UNIT_SCHEMA.md) L294。
7. **查过但未找到专项资料**：web_search 关键词 `TCompositeHappening`、`SubHappenings`、`Happening Composite`、`WARNO` 组合；`docs/` 与 archive 全量 grep（Toolkit 仓库只有文档，rd_mod 只有 WSD/工具脚本）；Steam / GitHub wiki 镜像直接 fetch 均超时（网络不可达），故社区网页只引搜索摘要并已标记。
