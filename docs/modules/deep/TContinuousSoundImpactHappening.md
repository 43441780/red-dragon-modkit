# TContinuousSoundImpactHappening · 持续命中声动作事件（连发命中声）

> 状态：**needs_test**　·　置信度：**确定**（2 实例、5 属性、值、入边、闭包、共享、WorldImpact 关联全部只读复算；运行期语义未实测）
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`；126,019 对象 / 375 类 / 1,996 属性），2026-12-22 只读重算；`archive/builds/pre-restore/everything_live.ndfbin` 交叉核对同 2 实例、同值。
> 配套 JSON：[`data/modules/deep/TContinuousSoundImpactHappening.json`](../../../data/modules/deep/TContinuousSoundImpactHappening.json)（完整证据、来源、9 条 not_run 实验规格）。
> 作者：deep-contsoundimpact-b　·　tree `tree-e9f89db125b1e7f9`。

## 一句话

**它是全局 `TMimeticWorldDescriptor #113619.Happenings` 表里的两条「连续命中声」分支：`['Bushmaster']`→#113620、`['Mitrailleuse']`→#113621。** 每个对象只有 4 个 `TSoundDescriptor` 引用〔低节奏 / 高节奏 × 普通 / 远程(Long-range)〕加 1 个 `WaitBetweenShotLimit`（两例都 = 0.12）；没有音量、延迟、次数、条件字段。全库**只有 2 个实例**；对象引用上只被 #113619 的 MapList 引用，**不进入任何单位/T-34 的 ObjectReference 闭包**；真正的选择入口是 `TFiringHappening.WorldImpact` 的 1 元素字符串列表（104/161 条带：`Bushmaster` 84、`Mitrailleuse` 20）。

### 先校正 schema（容易混的三点）

| 说法 | 复核 |
|---|---|
| “4 个声音字段” | ❗共 **5 个声明属性**：4 个 `SoundDesc*` + **`WaitBetweenShotLimit`（Float32，两者都 0.12）**。schema_reference 按字母序列出（High、HighLR、Low、LowLR、Wait）；类/对象存储顺序是 `SoundDescLowCadence`、`SoundDescLowCadenceLR`、`SoundDescHighCadence`、`SoundDescHighCadenceLR`、`WaitBetweenShotLimit`（prop 1510–1514）。 |
| “TContinuousSoundImpactHappening 是单位模块 / 可以被 DepictionTemplate.Actions 直接挂” | ❗全库 0 个 `TDepictionTemplate.Actions` 直挂、0 个 `TCompositeHappening.SubHappenings` 直接入边、0 个 `TImpactHappening`/`TSelectHappening` 入边。对象引用入边只有 #113619.Happenings 的 2 条。 |
| “上面还有 4 个水面/Water 声道” | ❗**exe 里有 4 个 NDF 未声明的字段名**（`SoundDescWaterLowCadence`、`SoundDescWaterLowCadenceLR`、`SoundDescWaterHighCadence`、`SoundDescWaterHighCadenceLR`，见 §7），且 exe 的字段注册函数给 9 个 4 字节槽分了偏移（0xc…0x2c）；但**当前 NDF class 263 只声明 5 个属性**，全库 0 个 Water* 值、按严格 schema 也不能直接写未声明属性。水面行为未测（CSIH-T7）。 |

---

## 1. 数据速览

| 项 | 实测值 |
|---|---|
| 类 / class_id | `TContinuousSoundImpactHappening`，class_id **263**（`n.classes.index(...)`）；375 类里与 `TMimeticWorldDescriptor`(262)、`TImpactHappening`(264) 相邻 |
| 实例 | **2**：#113620、#113621（`schema_reference.objects=2` 一致）；两者 `top=False`、无 `ClassNameForDebug` / `_ShortDatabaseName` |
| 声明属性 | **5**：prop **1510–1514**（顺序见上）；每实例 5/5 全写、fill=2/2=1.0，无未声明属性 |
| 值类型 | 4 × `ObjectReference`（NDF 弱类型指针）；`WaitBetweenShotLimit` = Float32 `0.11999999731779099`（0.12f，bits `0x3DF5C28F`） |
| 入边（对象图） | **2 条 / 2 个 owner 都是同一对象**：#113619.Happenings `['Bushmaster']`→#113620、`['Mitrailleuse']`→#113621；#113619 自身 top=True、**0 条入边**（全库唯一实例，exe 有 `TSingleton<TMimeticWorldDescriptor>`） |
| 出边 | **8 条对象引用** → 5 个 `TSoundDescriptor`（#113624–#113628）；各 1 个 `TheSoundStream` → 4 个 `TSoundStream`（#113648–#113651） |
| 闭包 | #113620 **8** 对象（自己 + 4 descriptor + 3 stream）；#113621 **3**（自己 + #113628 + #113651）；#113619 **201**（= #113622 的 190 + 自己 + 8 + 3 − 共享 #113651 1） |
| 共享关键 | #113628 被 #113621 四字段共用；#113650 被 #113626/#113627 共用；**#113651 还被 #113750 用**（#113629 的 impact 声音层）→ 闭包交集 `{#113651}` |
| 软入口 | `TFiringHappening.WorldImpact`：**104/161** 个 firing 有（`['Bushmaster']` 84 / `['Mitrailleuse']` 20；57 无）；列表恒 1 元素、全部在 `TCompositeHappening.SubHappenings[0]`；经 241 个 composite、1,513 条 `tir_c` Actions → 1,159 模板 / 1,159 个 `TUniteAuSolDescriptor`（全部 161 个 firing 是 1,167 模板/单位） |
| 运行期证据 | RTTI 有 `TContinuousSoundImpactHappeningInstance` → `THappeningInstance` + `TPoolAllocation` + `TSingleton`（re_rtti L6157–6162）；没有可读实现。**未进游戏**，tests 全 `not_run` |

---

## 2. 它做什么（数据证据 + 引擎线索）

### 2.1 位置：`TMimeticWorldDescriptor #113619.Happenings` 的 4 键 map

`TMimeticWorldDescriptor` 全库只有 **1** 个实例 **#113619**：`top=True`、0 条 ObjectReference 入边、3 个属性：

```text
TMimeticWorldDescriptor #113619  (top=True, 0 inbound; exe: TSingleton<TMimeticWorldDescriptor>; closure 201)
  World                    = TRAN[0]   "$"
  CameraMoverProxyForDebug = TRAN[205] UITextureDrawer_ColorMultiply
  Happenings (MapList, 4 keys; key = 1 元素 List<TableString>)
    ├ ['Bushmaster']         → TContinuousSoundImpactHappening #113620   ← 本档
    ├ ['Mitrailleuse']       → TContinuousSoundImpactHappening #113621   ← 本档
    ├ ['impact']             → TCompositeHappening #113622 = [#113623 TImpactHappening, #113629 TImpactHappening]
    └ ['impactWithoutSound'] → TImpactHappening #113623
```

* 4 键 MapList 按存储顺序是 Bushmaster、Mitrailleuse、impact、impactWithoutSound；键全是单元素 List<TableString>（如 `['Bushmaster']`），**不是** ObjectReference 键。
* 同 map 的 `impact` / `impactWithoutSound` 两键通向 TImpactHappening 的「命中物×表面」二维矩阵，**不是本类**。本类两条分支只被 `#113619.Happenings` 对象引用，没有别的对象图入口。
* 全库字符串 `Bushmaster` 共 85 次 = `TFiringHappening.WorldImpact` 84 次 + #113619 的 map 键 1 次；`Mitrailleuse` 共 21 = 20 + 1。没有第三个同名用途。

### 2.2 四条声道逐项

5 个 `TSoundDescriptor` 都只写 3 个属性：`Settings_Identifier`（TableString）、`TheSoundStream`（ObjectReference → TSoundStream）、`UseSpecialLoop=True`；**全部没有 `SoundSettingsForLoading`**（全库 6,117 个 descriptor 里 369 个有）。

| 分支 | 声道（TSIF 属性） | → TSoundDescriptor | Settings_Identifier | → TSoundStream | FileName（logic path） |
|---|---|---|---|---:|---|
| #113620 Bushmaster | `SoundDescLowCadence` | #113624 | `SFX_Impact_Sol` | #113648 | `GameData:/Assets/Sons/SFX_Wargame/Canon/SFX_Impact_Ground_Autocannon_1.wav` |
| #113620 Bushmaster | `SoundDescLowCadenceLR` | #113625 | `SFX_Impact_Sol_LR` | #113649 | `GameData:/Assets/Sons/SFX_Wargame/Canon/SFX_Impact_Ground_Autocannon_2.wav` |
| #113620 Bushmaster | `SoundDescHighCadence` | #113626 | `SFX_Impact_Sol` | #113650 | `GameData:/Assets/Sons/SFX_Wargame/Bushmaster/SFX_Impact_Bushmaster.wav` |
| #113620 Bushmaster | `SoundDescHighCadenceLR` | #113627 | `SFX_Impact_Sol_LR` | #113650（同 #113626） | 同上（Bushmaster.wav） |
| #113621 Mitrailleuse | 四个字段全部 | #113628 | `SFX_Impact_Mitrailleuse` | #113651 | `GameData:/Assets/Sons/SFX_Wargame/Bullet/SFX_Impact_Ground_Bullet_1_01.wav` |

* **UseSpecialLoop=True 5/5**。全库只有 119 个 True：114 个是 `TSoundHappening` 直接引用的开火描述符 + 这 5 个；`TSoundDescriptorList` 的 160 个列表项里 0 个 True。它更像「特殊循环模式」的覆盖开关，不是普通开火声的默认配置。
* 4 个 .ess 在 `data/reports/vfs_index.json` 的 `allplatforms\sound\assets\sons\sfx_wargame\...` 下真实存在（.ess 字节：15,649 / 39,238 / 26,740 / 9,118）。
* 三个 Settings_Identifier 只出现在这 5 个 descriptor 上（分别 2/2/1 次），**不对应任何 TSoundSettings.Identifier**（25 个全为 `SoundSettings_*`）：它们只是标签，不是播放设置对象的键。没有 `SoundSettingsForLoading` ⇒ 无逐条 Volume/Pitch/Fade/Loop 字段可改。

### 2.3 谁来选它：`TFiringHappening.WorldImpact` 的 104 条 1 元素字符串列表

* 全库 `TFiringHappening` **161** 个；`WorldImpact` 有 **104/161**（64.6%）：`['Bushmaster']` **84**、`['Mitrailleuse']` **20**；**57/161 没有**。列表长度恒 1，项为 TableString。
* 104 个 firing 全部位于 `TCompositeHappening.SubHappenings[0]`（**241** 个 composite，index 0 = 241/241）。这些 composite 被 **1,513** 条 `TDepictionTemplate.Actions` 指向，**全部 3 段键 `[weapon_effet_tagN, 'tir_c', slot]`**（中间段 tir_c 1,513/1,513）；落到 **1,159 个模板**、再经 ApparenceModel→Depiction→carrier→DepictionTemplate 直接链到 **1,159 个 TUniteAuSolDescriptor**。
* 按类别分解：

| WorldImpact 值 | firing | composite | Actions 条目 | 模板 | 单位 |
|---|---:|---:|---:|---:|---:|
| `['Bushmaster']` | 84 | 190 | 725 | 502 | 502 |
| `['Mitrailleuse']` | 20 | 51 | 788 | 693 | 693 |
| 交集 | — | 0 | — | 36 | 36 |
| 合计（去重） | 104 | 241 | 1,513 | 1,159 | 1,159 |
| 全部 161 个 firing | 161 | 298 | 1,695 | 1,167 | 1,167 |

* 差别：57 个无 WorldImpact 的 firing 自走 57 个 composite / 109 个模板（101 个模板与上面重叠，**只 8 个模板不在** WorldImpact 子集里）；全部 161 个 firing 的单位数 1,167 因此比 104 子集多 8 个模板/单位。
* **结论级别**：`WorldImpact → #113619.Happenings 的键 → 本类` 是**高可信的数据关联**（仅有的两处字符串值与两个 map 键逐字相等；两处数量 84+20=104 与 WorldImpact 条目数逐条对上；且 WorldImpact 只出现在 tir_c 链）。引擎是否真的拿这个 list 的字符串去查 map（而不是另有用途/需要额外条件）**未实测**（CSIH-T1）。
* `WorldImpact` 只在 3 段 `tir_c` 链出现：全库 0 个主炮 `tir`、0 个步兵 2 段键、0 个 `TDepictionTemplate.Actions` 直挂本类；别往单发主炮/烟雾/残骸上套。

**T-34/85M 实样（唯一用它的 T-34 武器 = 12.7mm 连发 MG，tag3）：**

```text
Unit_T34_85M #19914（295 对象闭包中 0 个本类；也不含 #113619/#113628/#113651）
└ Modules['ApparenceModel'] #28611 → Depiction #41578 → DepictionTemplate #53658
    └ Actions['weapon_effet_tag3','tir_c','1'] → TCompositeHappening #59002
        ├ [0] TFiringHappening #81184  WorldImpact=['Mitrailleuse']  WaitBetweenShot=0.2
        │      ActionDescriptor #94121；TargetPositionTurret2 / FlyingTimeAndHit2
        └ [1] TSoundHappening #81185（开火声，不是本类）
              ↓ 字符串软查 #113619.Happenings['Mitrailleuse']
              TContinuousSoundImpactHappening #113621 → 四字段都 #113628 → TheSoundStream #113651
              → Bullet/SFX_Impact_Ground_Bullet_1_01.wav
```

**Bushmaster 类样本**：`TFiringHappening #81230`（WaitBetweenShot **0.012**，WorldImpact=['Bushmaster']）被 3 个模板 #47370/#54172/#47374 引用（`Unit_2K22M_Tunguska_M` / `Unit_Tungunska_RDA` / `Unit_2K22_Tunguska`，键都是 `weapon_effet_tag1/tir_c/1`）。可见 **「Bushmaster」只是键名，不等于武器认亲**：原版 84 条 Bushmaster firing 还覆盖 M163 VADS、AH-1 等；Mitrailleuse 也不只 12.7mm。文件名叫 Bushmaster 的更可能是素材库名。

### 2.4 WaitBetweenShotLimit：两例都 0.12，更像阈值而非射速

* 两个实例都存 **0.11999999731779099**（Float32 的 0.12，bits 0x3DF5C28F）；**全库没有第二个取值**。
* 原版 `TFiringHappening.WaitBetweenShot` 的 23 个值（0.005–2.0）里**没有 0.12**。104 条带 WorldImpact 的 firing：Bushmaster 里 `<0.12` 42 条 / `>=0.12` 42 条；Mitrailleuse 里 12 / 8。若它直接和作者写的 `firing.WaitBetweenShot` 比大小，数据并不呈干净分界——**更可能**是运行时拿 `parWaitBetweenShot` 或实测命中间隔来比，但未证。
* exe 线索：字段名序列里 `WaitBetweenShotLimit` 紧接在 4 个（其实是 8 个，含 Water）SoundDesc* 之后，随后就是运行期参数名 `parAdditionalWorld`、`parPosition`、`parWaitBetweenShot`、`parTerrain`（见 §7）。这支持「它和 parWaitBetweenShot 同属一个运行期求值上下文」，但没有反编译出比较。
* 最可能的两读：① 高/低节奏的**门限**（间隔小于 limit → HighCadence，大于 → LowCadence）；② **连续循环的停止时限**（多久没再命中就停）。数值和名字都兼容这两种解释；CSIH-T2/T3 专门验。**不要把它当 gameplay 射速。**

---

## 3. 声明属性（全部 5 个）

| 属性（prop id） | 类型 | fill | 含义 / 本档典型值 |
|---|---|---:|---|
| `SoundDescLowCadence` (1510) | ObjectReference → TSoundDescriptor | 2/2 | 低节奏、普通距离。Bushmaster → #113624 → `Canon/...Autocannon_1.wav`；Mitrailleuse → #113628 → `Bullet/...Ground_Bullet_1_01.wav`。 |
| `SoundDescLowCadenceLR` (1511) | ObjectReference → TSoundDescriptor | 2/2 | 低节奏、Long-range。Bushmaster → #113625 → `Autocannon_2.wav`（和普通低节奏不同文件）；Mitrailleuse → 同一个 #113628（无 LR 差别）。 |
| `SoundDescHighCadence` (1512) | ObjectReference → TSoundDescriptor | 2/2 | 高节奏、普通距离。Bushmaster → #113626 → `Bushmaster/SFX_Impact_Bushmaster.wav`；Mitrailleuse → #113628。 |
| `SoundDescHighCadenceLR` (1513) | ObjectReference → TSoundDescriptor | 2/2 | 高节奏、Long-range。Bushmaster → #113627 → **同 #113626 共用 #113650**（同一个 Bushmaster.wav，不是另一条 LR 录音）；Mitrailleuse → #113628。 |
| `WaitBetweenShotLimit` (1514) | Float32 | 2/2 | 0.12（0.11999999731779099）。疑似高/低节奏阈值或连续声停止时限，见 §2.4。 |

> 逐字段的 meaning / typical / edit_tip 全文在 JSON `key_fields`（含每个字段的克隆/共享注意点）。本类是**单值四声道**，没有 List/随机版本；4 个声音字段都 100% 填。

---

## 4. 引用面 / 共享 / 闭包

### 4.1 入边（对象引用）只有 2 条

| 指向 | 来源 | 条数 |
|---|---|---:|
| #113620 | `TMimeticWorldDescriptor #113619.Happenings['Bushmaster']` | 1 |
| #113621 | `TMimeticWorldDescriptor #113619.Happenings['Mitrailleuse']` | 1 |

* 全库递归 ObjectReference 扫描（含 List/MapList 内联）：**除这 2 条外 0 条**。0 个 TCompositeHappening / TDepictionTemplate / TSelectHappening / TActionCall / TUnite* 的入边。
* #113620/#113621 的反向祖先闭包 = `{#113620, #113621, #113619}`（往上只有 #113619；#113619 无入边）。0 单位/0 模板可经对象引用反达。
* #113619 是唯一 TMimeticWorldDescriptor，top=True、0 入边；**改它的 map = 改全局**，克隆它也没有入边可接（能否被引擎找另说，CSIH-T8）。

### 4.2 出边、闭包、共享

| Owner | → 目标类 | 边数 | distinct | 备注 |
|---|---|---:|---:|---|
| #113620 | TSoundDescriptor | 4 | 4 | #113624/#113625/#113626/#113627 |
| #113621 | TSoundDescriptor | 4 | 1 | 四个字段都 #113628 |
| 合计 | | 8 | 5 | 描述符入边依次 1/1/1/1/4（全部只来自本类） |
| #113624–#113628 | TSoundStream | 5 | 4 | #113648、#113649、#113650（2 次）、#113651 |
| 本类 | TSoundSettings / TSoundDescriptorList | 0 | 0 | 无 |

* 闭包：#113620 = 8（自己 + #113624/#113625/#113626/#113627 + #113648/#113649/#113650）；#113621 = 3（自己 + #113628 + #113651）；#113622 = 190；#113629 = 134；#113619 = 201。
* **#113620 闭包 ∩ #113622 闭包 = ∅；#113621 闭包 ∩ #113622 闭包 = {#113651}**。这是本类与 impact 链唯一的节点共享。
* 共享逐条：
  * #113650 ← #113626、#113627（高节奏普通 / 高节奏 LR 同一 stream）；
  * #113651 ← #113628、**#113750**（后者的链：`TSoundDescriptorList #113715.Items[0]` ← `TSoundHappening #113683.SoundDescList` ← `TSelectHappening #113653`（Criteria='parPower'，5 槽全 #113683）← `TImpactHappening #113629` 的 4 个格 `(0,3)(0,4)(0,6)(0,7)`）；
  * #113628 ← #113621 四字段；#113648/#113649 各只被本类一个 descriptor 用。
* 与全部 161 个 firing 的关系：#113620/#113621 本身不带任何 firing 引用；firing 只通过 `WorldImpact` 与 #113619 的字符串键联系（见 §2.3）。

### 4.3 T-34 与单位覆盖

* **对象引用上不进 T-34**：`Unit_T34_85M #19914` 的 295 对象闭包里本类 0、#113620–#113628 0、#113619 0、#113651 0。
* **语义上 T-34 用它**：12.7mm MG tag3 → #81184.WorldImpact=['Mitrailleuse'] → #113621 → #113628 → #113651（见 §2.3 的实样）。T-34 主炮 tag1/tag2 的 `tir` 链不是 TFiringHappening、没有 WorldImpact；其余 8 个键不经过本类。
* 世界覆盖：104 个带 WorldImpact 的 firing → 241 composite → 1,513 Actions → 1,159 模板 → 1,159 个 `TUniteAuSolDescriptor`（Bushmaster 502 / Mitrailleuse 693 / 交集 36）。全部 161 个 firing 是 1,167 模板/单位，另有 8 个模板只由无 WorldImpact 的 firing 达到。

---

## 5. 怎么用 / 怎么改

**核心事实：这是全局单例表的分支，不是单位模块。** 改前备份 `everything.ndfbin`，优先克隆；所有运行期结论待 CSIH-T1…T9。

1. **定位**：从 `TMimeticWorldDescriptor #113619.Happenings` 的 4 键开始；本类是 `['Bushmaster']`→#113620、`['Mitrailleuse']`→#113621。确认某条开火链有没有用到：看 `TFiringHappening.WorldImpact`（只在 `[weapon_effet_tagN,'tir_c',slot]` 的 composite[0] 里）。
2. **给一条 tir_c 武器加 / 换连续命中声**：克隆模板级开火链（TDepictionTemplate 或其 Actions 表 → TCompositeHappening → TFiringHappening，必要时带 ActionDescriptor），只改克隆 firing 的 `WorldImpact = ['Bushmaster']` 或 `['Mitrailleuse']`。不要改共享 firing（例 #81184 被 3 个 composite、249 个模板用）。
3. **改音频（推荐按声道克隆）**：
   - 克隆 #113620 或 #113621（4 个 SoundDesc 指针 + Wait 的 5 个值一起 clone）；
   - 按需克隆 TSoundDescriptor（#113624–#113628）；再克隆其 TheSoundStream（#113648–#113651），改 `FileName`；
   - 把克隆的 descriptor 接回 owner 的对应字段；若要保留原版，则让 #113619 的 map 值指向克隆的 TContinuousSoundImpactHappening。
   - **坑**：#113651 还被 #113750 用（impact 声音层）；#113650 被 #113626/#113627 共用；#113628 被 #113621 四字段共用。不动这些共享对象就不能只改一个声道。
4. **改「map 级」**：把 #113619.Happenings 的值改指克隆；#113619 top=True、0 入边、唯一 TMimeticWorldDescriptor（exe TSingleton）。想保留原版可追加新键：map 的 key 是 1 元素 `List<TableString>`（例 `['MyImpact']`），值放克隆 TContinuousSoundImpactHappening；再把某 firing.WorldImpact 改成 `['MyImpact']`。新键是否被引擎接受未测（CSIH-T8）；没有键的字符串（或拼错/大小写不对）后果未知。
5. **改 WaitBetweenShotLimit**：两例都 0.12；不要当 gameplay 射速，也不要直接对照 `firing.WaitBetweenShot` 改。实验前先读 §2.4 和 CSIH-T2/T3；先 clone 整个 happening 并经 map 指过去，别直接动全局。
6. **不要做的**：不要塞进 `TDepictionTemplate.Actions` / `TCompositeHappening.SubHappenings` / `TImpactHappening.Happenings`（全库 0 样本）；开火声在兄弟 `TSoundHappening`，普通 impact 在 #113622/#113629。不要往 class 263 写未声明的 Water* 属性（NDF 严格 schema）。不要把 5 个 descriptor 和 TSoundSettings 硬凑：它们没有 SoundSettingsForLoading，Settings_Identifier 的三个名字也不是 settings 标识符。
7. **验证**：离线只能做 schema / 引用解析检查（`unit_editor check` 通过不代表引擎真按 WorldImpact 查 #113619）。实机看 CSIH-T1 起。

---

## 6. 坑（浓缩版）

1. **只有 2 个实例**（#113620/#113621），都在 #113619.Happenings；不是单位模块，T-34 对象闭包里 0 个本类。
2. **WorldImpact 是 `List<TableString>` 软键，不是 ObjectReference**；它和 #113619.Happenings 的 1 元素列表键逐字匹配。只改对象引用/只改 map 不配套，就查不到。
3. **#113619 是 top=True、0 入边单例**（exe `TSingleton<TMimeticWorldDescriptor>`）：改 map 值是全局；克隆它没有入边可接（是否被引擎加载未知）。
4. **#113651 被两条链共用**：#113628（本类，Mitrailleuse）与 #113750（TImpactHappening #113629 的 impact 声音层，经 #113653→#113683→#113715→#113750）。改它会同时动普通 impact 的子弹声。是本类闭包与 #113622 闭包唯一交集。
5. **#113650 高节奏普通+LR 共用**；**#113628 被 #113621 四字段全用**；原版这四个字段不一定有四个文件，别按字段名猜文件差异。
6. **没有 SoundSettingsForLoading**（5/5）：无音量/衰减/Pitch/Loop 子字段。`Settings_Identifier` 的 `SFX_Impact_Sol`/`_Sol_LR`/`SFX_Impact_Mitrailleuse` 不是 TSoundSettings.Identifier，全库唯一，仅标签。默认播放参数未知。
7. **UseSpecialLoop=True 5/5**（全库 119 个 True = 114 个 TSoundHappening 描述符 + 这 5 个），作用未测；与 TSoundHappening.InfiniteLoop / TSoundSettings.UseLoopMarker / Looping 是不同字段。
8. **WaitBetweenShotLimit 只是疑似阈值/时限**：两例 0.12；firing.WaitBetweenShot 23 个值里没有 0.12；104 条 WI firing 的分布 Bushmaster 42/42、Mitrailleuse 12/8，不是干净分界。不要写成“=开火间隔”。
9. **WorldImpact 只在 tir_c**：104 条都是 3 段、composite[0]；0 个 tir 主炮、0 个步兵 2 段键、0 个直挂。别往单发主炮/烟雾/残骸硬套。
10. **57/161 无 WorldImpact**；空列表、多元素、第三个字符串键、大小写变体各 0 例，行为未知；缺省不等于错误。
11. **「Bushmaster」只是键名**：包括 Tunguska 30mm（#81230，Wait 0.012，模板 #47370/#54172/#47374）、M163 VADS、AH-1 等；Mitrailleuse 也覆盖多种机枪/机炮。
12. **4 个声道都必填**（2/2）；删字段/置空、TSoundDescriptor 缺引用会怎样的样本 0 例。本类没有 4294967295 空槽之类。
13. **exe 多出 4 个 Water* 字段**（WaterLow/WaterLowLR/WaterHigh/WaterHighLR）但 NDF schema 只有 5 属性、0 个值；不要 set 未声明属性。水面是否走 Water 声道未知（CSIH-T7）。
14. **exe 字段注册**：字段名 xref 集中在约 0x9b09a0–0x9b0a89，依次 push 偏移 0xc…0x2c（9 个槽，步长 4）；WaitBetweenShotLimit 用单独的 float trait（0x544860）；类名登记处另 push 0x30（未确认是对象大小/标志）。这只是字段注册的证据，不是运行期调用语义。
15. **RTTI 有 Instance + 池**（TContinuousSoundImpactHappeningInstance、THappeningInstance、TPoolAllocation、TSingleton），不能说它无状态/不实例化；但实例何时建、生命周期、有无优先级均未测。
16. **没有调试名**（ClassNameForDebug=0、_ShortDatabaseName=0、top=0/2）；按 id/键找。
17. **改前备份**；不要在共享 #113619.Happenings 上做不可逆实验（同时喂 impact/impactWithoutSound 全局矩阵）；#113620/#113621 只靠 map 值活着，不是 top。

---

## 7. 证据（可复核）

### 7.1 schema / 数据

- `data/reports/schema_reference.json`：TContinuousSoundImpactHappening objects=2；5 props 均 used=2/total=2/fill=1.0、unknown_tokens=[]；WaitBetweenShotLimit sample `0.11999999731779099`；SoundDesc* samples→TSoundDescriptor。
- `data/schema/unit_schema/class_schema_all.json`：objects 2、property_count 5（各 occurrences 2）；`docs/UNIT_SCHEMA.md` L486：`TContinuousSoundImpactHappening | 2 | 5 | SoundDescHighCadence, SoundDescHighCadenceLR, SoundDescLowCadence, SoundDescLowCadenceLR, WaitBetweenShotLimit`。
- 全库只读重算（`data/ndf/everything.ndfbin`，SHA-256 `6b829a65…9dc2c8`，1,578,004 B，126,019 对象 / 375 类 / 1,996 属性）：class_id 263；2 实例；5 属性按序 1510–1514；两者 top=False、无 ClassNameForDebug；每实例 5/5 填充；#113620 全低→#113624/#113625、高→#113626/#113627、Wait 0.11999999731779099；#113621 四字段全 #113628、同 0.11999999731779099。
- TSoundDescriptor（5 个）值见 §2.2 表：全部只 3 属性、UseSpecialLoop=True、无 SoundSettingsForLoading；三个 Settings_Identifier 全库分别只出现 2/2/1 次，且与 25 个 TSoundSettings.Identifier（全部 `SoundSettings_*`）无一相等。全库 TSoundDescriptor 6,117；有 settings 369；UseSpecialLoop=True 119。
- TSoundStream #113648/#113649/#113650/#113651 各只有 FileName，见 §2.2；4 个 .ess 在 vfs_index.json 的 `allplatforms\sound\assets\sons\sfx_wargame\...` 下存在。

### 7.2 拓扑

- 入边（递归 ObjectReference，含 List/MapList 内联）：→#113620 1（113619.Happenings）、#113621 1（113619.Happenings）；→#113624 1、#113625 1、#113626 1、#113627 1（各 113620 字段）、#113628 4（113621 四字段）；→#113648 1、#113649 1、#113650 2（113626、113627）、#113651 2（113628、113750）。其余 0。
- 闭包：#113620=8、#113621=3、#113622=190、#113629=134、#113619=201；#113621∩#113622={#113651}，其他交集 ∅。
- #113619：1 实例、top=True、3 属性（World=TRAN[0]、Happenings 4 键、CameraMoverProxyForDebug=TRAN[205]）、入边 0；#113622.SubHappenings=[#113623,#113629]。
- WorldImpact：161 个 TFiringHappening；104 有（Bushmaster 84 / Mitrailleuse 20）、57 无；全部 1 元素；全部在 composite[0]（241 composite）；Actions 1,513 条全为 3 段 `tir_c`；模板 1,159、单位 1,159（Bushmaster 502/502、Mitrailleuse 693/693，交集 36）；全部 161 firing = 1,167 模板/单位；无 WI 子集 57 firing/57 composite/109 模板（101 重叠、8 独有）。
- Wait 分布：104 条中 Bushmaster <0.12 42 / >=0.12 42；Mitrailleuse 12 / 8；无 0.12 精确值；全库 23 个 Wait 值 0.005–2.0 里无 0.12。
- T-34 实链：`#19914 → #28611 → #41578 → #53658 → Actions['weapon_effet_tag3','tir_c','1'] → #59002 → [0] #81184 (WorldImpact ['Mitrailleuse'], Wait 0.2) → #113619.Happenings['Mitrailleuse'] → #113621 → #113628 → #113651 → Bullet/SFX_Impact_Ground_Bullet_1_01.wav`；T-34 295 对象闭包中本类/相关对象 0。
- 备份交叉：`archive/builds/pre-restore/everything_live.ndfbin`（1,578,005 B，126,019 对象）也是 2 个 #113620/#113621、同 5 属性/同值。

### 7.3 RTTI / exe（只读）

- `archive/shelved/reverse_engineering/re_rtti.txt` L6157–6162：`TContinuousSoundImpactHappening`、`TImpactHappening`、`TContinuousSoundImpactHappeningInstance`、`THappeningInstance`、`TPoolAllocation<TContinuousSoundImpactHappeningInstance>`、`TSingleton<TPoolAllocation<...>>`；L6145 `TAbstractHappening`。
- 安装目录 `WarGame3.exe`（30,103,040 B，SHA-256 `FE70E785…ECDE`）只读字符串：偏移 **22,628,776** 的 `TContinuousSoundImpactHappening` 后面依次是 `SoundDescLowCadence`（22,628,808）、`SoundDescLowCadenceLR`（…828）、`SoundDescHighCadence`（…852）、`SoundDescHighCadenceLR`（…876）、**`SoundDescWaterLowCadence`（22,628,900）、`SoundDescWaterLowCadenceLR`（…928）、`SoundDescWaterHighCadence`（…956）、`SoundDescWaterHighCadenceLR`（…984）**、`WaitBetweenShotLimit`（22,629,012）、`parAdditionalWorld`（22,629,036）、`parPosition`（…056）、`parWaitBetweenShot`（…068）、`parTerrain`（…088）。只有最后 4 个 par* 里 `parAdditionalWorld` 不在 NDF 字符串里。
- `re_xrefs.pkl`：类名字符串 xref 0x9aac33（附近另有 push 0x30，未确认含义）；字段名 xref 在 0x9b09ab/0x9b09c4/0x9b09dd/0x9b09f6/0x9b0a0f/0x9b0a28/0x9b0a41/0x9b0a5a/0x9b0a73，对应 push 偏移 0xc/0x10/0x14/0x18/0x1c/0x20/0x24/0x28/0x2c（前 8 个走同一个 trait，Wait 的 float 走 0x544860）。这说明 exe 类有 9 个 4 字节字段槽，其中 4 个 Water* 不在 NDF schema。
- `TSingleton<TMimeticWorldDescriptor>` 符号；`TSingleton<TPoolAllocation<TContinuousSoundImpactHappeningInstance>>` 符号（偏移 29,201,908 附近等）。
- 以上是字符串/结构/字段注册的静态证据，**没有**反编译出 `WaitBetweenShotLimit` 的比较或 `WorldImpact` 的查找代码；本档的运行期说法都按推测标注。

### 7.4 交叉核对与来源

- 同批深档：`TFiringHappening`（WorldImpact 84/20、#81184、1,695 Actions/1,167 模板）、`TSoundHappening`（TSoundDescriptor 分桶）、`TSoundDescriptor`（6,117；UseSpecialLoop 119；Settings_Identifier）、`TImpactHappening`（#113622/#113629；#113629 的 4 个 #113653 格）、`TCompositeHappening`、`TSelectHappening`、`TSequencingActionHappening`。
- 旧档：`docs/modules/03-visual.md` L172–193（happening 家族关系）、L22–46（T-34 链）；`docs/modules/00-overview.md` §1/§3.10；`docs/UNIT_AUTHORING_GUIDE.md` §3.7（L355–391，Actions/EffectTag/tir_c）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4（ObjectReference/List/MapList/严格 schema）、§3（声音三层）。
- 社区资料：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/tutorials/weapons/weapon-editor.md` L8–9、L28–45、L45–57（Happening Composite 是开火声/效果；Normal sounds / Long-range sounds 是独立声道，可同音频/不同音频）；`.../parameters/effects.md` L53–61（parWaitBetweenShot 等只是 firing-effect overrides）；`.../parameters/visuals.md` 无相关。`archive/research/rd_mod-src/.../XJU9_ZTZ_99A_CHI.unit.wsd` L546–590 有 `TFiringHappening.WorldImpact : t11 = [ 'Mitrailleuse' ]`、`WaitBetweenShot : t05 = 0.2` 的原生 WSD 例。
- 查过无果：`web_search` 关键词 `TContinuousSoundImpactHappening`、`WaitBetweenShotLimit`、`SoundDescHighCadence`、`SoundDescLowCadence`、`WorldImpact` + `Wargame Red Dragon`、`ContinuousSoundImpactHappening`、GitHub 代码搜索；没有有效社区文档（返回无关结果）；grep.app 429 / GitHub API 401。`archive/research` 全 grep 无本类。

---

## 8. 测试规格（全部 `not_run`；由 lead 统一测试通道执行）

| ID | 规格 | 观察 / 判定 |
|---|---|---|
| **CSIH-T1** | 验证 `WorldImpact` 字符串→#113619.Happenings→本类的路由。用 T-34/85M tag3 的克隆链（#53658/#59002/#81184；或整模板克隆）：A 原版 `['Mitrailleuse']`；B 只改克隆 firing.WorldImpact=`['Bushmaster']`；C 删 WorldImpact；D `[]`。对地面开一梭子录声。 | 预期 B 的连发命中声变 Bushmaster 类（Bushmaster.wav / Autocannon 文件），A 仍 Bullet/Ground_Bullet_1_01；C/D 无声或回落普通 impact。若 B 不变 → 字符串不是这样查表/接线不对。 |
| **CSIH-T2** | 验证 WaitBetweenShotLimit 是否按 firing.WaitBetweenShot 切高低节奏。选 Bushmaster firing 克隆（例 #81230，Wait=0.012，Tunguska 模板 #47370/#54172/#47374），或 T-34 克隆改 WorldImpact=`['Bushmaster']`；每次同时改 firing.WaitBetweenShot 与对应 `ActionDescriptor.LocalVariables.parWaitBetweenShot.InitialValue`（原版两处相等；匹配弹药 TempsEntreDeuxFx 也同步更稳）。A=0.05、B=0.2、C=0.10、D=0.15；同镜头/地表。 | 预期小 Wait 走 HighCadence（Bushmaster.wav）、大 Wait 走 LowCadence（Autocannon_1.wav）；记录实际切点是否在 0.12 附近。若完全不变 → 不是和 firing.WaitBetweenShot 比，可能读运行时 parWaitBetweenShot 或未被消费。 |
| **CSIH-T3** | 阈值方向/比较对象/是否被消费：克隆 #113620（经临时改 #113619.Happenings['Bushmaster'] 值或追加新键），设 `WaitBetweenShotLimit`=0.0 / 0.12 / 1.0 / 100.0；用同一 firing（Wait 0.05 与 0.2 两组）打地面。再做 Wait 精确 0.12（同步 parWaitBetweenShot + 弹药 TempsEntreDeuxFx）与 limit=0.12 的边界组。 | 若字段是阈值：改 limit 会使同一 firing 的高低节奏声翻转；边界可判 < 或 <=。若无影响 → 字段可能没被读，或用于别的（停止循环时限等）。 |
| **CSIH-T4** | LR 是否按距离切换：用 Bushmaster（普通低节奏=Autocannon_1.wav，LR=Autocannon_2.wav，可分辨）。把 T-34 克隆 WorldImpact 改 `['Bushmaster']`，近景/远处对地面连发；再克隆 #113620 把 4 声道换成 4 条可辨识新流重复（排除高节奏普通/LR 共用 Bushmaster.wav 的干扰）。 | 预期远景切到 LR 声道；若远近总是同一文件 → LR 不是按相机距离切，或连续命中路径不用这对 LR 声道。 |
| **CSIH-T5** | 共享流 #113651：备份后只临时改 `TSoundStream #113651.FileName` 为可辨识音频。A T-34 12.7mm MG 连发打地面（#113628 链）；B 普通 impact 子弹打地面（#113629 声音层经 #113653→#113683→#113715→#113750→#113651）；C 只改 #113628.TheSoundStream 指向另一流（不动 #113651）作对照。 | 预期 A、B 都变 → 确认 #113651 两条链共用、不能就地改；C 只变连续命中声，B 不变。若只变一处，复核接线/层。 |
| **CSIH-T6** | 缺 SoundSettingsForLoading 与 UseSpecialLoop：T-34 tag3 的 Mitrailleuse 分支。A 克隆 #113628 且 UseSpecialLoop=False；B 克隆 #113628 + 克隆 stream 改 FileName + 克隆 #113802 作 SoundSettingsForLoading（Identifier 同步，VolumeRef 0.5、FadeOut 40000–50000、UseLoopMarker=True、Looping=1、Pitch=1、RandomPitch=.25）；C 原版。 | 预期 A 若失去连续循环/变化 → UseSpecialLoop 是连续命中关键开关；B 的音量/远距衰减/循环与默认不同或证明默认 ≠ #113802；若无变化 → 字段被忽略或接线不对。 |
| **CSIH-T7** | Water* 字段/水面：T-34 12.7mm MG（WorldImpact ['Mitrailleuse']）与 Bushmaster 类分别对地面/水面连发，听是否同用 #113628/#113620 的文件；若测试通道允许，尝试临时在 class 263 增加 exe 有的 4 个 SoundDescWater* 属性并接可辨识流，比较水面高低/LR。 | NDF 预期不能直接写未声明字段；若水面播放同样的 ground/bullet 流 → Water* 只是残留未用；若水面无声/不同 → 引擎有水面分支但 NDF 未声明，当前不可配置。 |
| **CSIH-T8** | 新增 map 键/未知键：#113619.Happenings 追加 `['TestImpact']`→克隆 #113620（值自带克隆声道）；克隆 T-34 firing 的 WorldImpact=`['TestImpact']`。对照 `['DoesNotExist']`、`['bushmaster']`（小写）。 | 若泛型字符串查表：TestImpact 生效、DoesNotExist 无连续声或回落普通 impact；若只认固定键/加载失败 → 不能新增键，只能改现有两键的值或 WorldImpact。小写可判是否区分大小写。 |
| **CSIH-T9** | 无 WorldImpact / 多元素 / 空列表 fallback：选 57 条无 WorldImpact 的 firing 之一（如 #81232，Wait 0.012），克隆后分别设 `['Bushmaster']`、`[]`、`['Bushmaster','Mitrailleuse']`、`['Mitrailleuse','Bushmaster']`，其余不变，用其单位开火。 | 预期 `[]`/缺省 → 无连续命中声（回到普通 impact）；单值 → 对应类生效；多值 → 取第一个/最后一个/查不到/报错之一，可记录顺序语义。若缺省本来就有连续声 → 还有别的兜底路径。 |

> 这些实验全部需要备份/克隆、不能改原 `everything.ndfbin`；#113619.Happenings 是全局共享。CSIH-T3/T8 还要注意先备份 map，别把 `impact` / `impactWithoutSound` 两键损坏。

---

## 9. 不确定项 / 待测

1. **WaitBetweenShotLimit 的真正语义**：比较对象是 `TFiringHappening.WaitBetweenShot`、运行时 `parWaitBetweenShot`、实测命中间隔还是弹药 TempsEntreDeuxFx？方向 `<`/`<=`？是高低节奏切换阈值，还是「多久没再命中就停循环」的时限？两例都 0.12、Wait 值里无 0.12，数据无法定论。
2. **运行期进入/生命周期**：何时建 TContinuousSoundImpactHappeningInstance（每次命中？连发开始？每个射手/每目标？）、循环持续多久、停火后如何停、有没有优先级/并发/状态？只有 RTTI + 池符号，没有实现。
3. **WorldImpact 怎么被读**：是直接拿 List<TableString> 当 #113619.Happenings 的键等值查，还是另有过滤？空列表/多元素/未知字符串/大小写会怎样？57 条缺省是回普通 impact（#113622/#113629）还是静音？
4. **为什么只有 Bushmaster/Mitrailleuse 两个类别**，它们按什么分配（口径/音频批次/武器族）？Bushmaster 下包括 Tunguska 30mm、M163 VADS、AH-1，Mitrailleuse 也不只 12.7mm。
5. **exe 的 4 个 Water* 字段**：引擎 C++ 明明有 9 个字段槽（偏移 0xc…0x2c）、NDF class 263 只声明 5 个；是旧版本遗留、未完成定义，还是需要别的 NDF 层？当前水面用普通声道/无声/回退？
6. **四声道为何这么配**：Bushmaster 高低节奏用不同文件集、高节奏普通和 LR 又共用 #113650；Mitrailleuse 四字段全 #113628。是素材所限/刻意统一，还是未完成？
7. **没有 SoundSettingsForLoading 的默认值**：3D、音量、FadeIn/Out、Pitch、Loop 默认是什么？和共用 #113651 的 #113750（有 #113802：VolumeRef 0.5、FadeOut 40000–50000、UseLoopMarker=True、Looping=1、Pitch=1、RandomPitch=.25）比，是否套用别的东西？
8. **UseSpecialLoop 的作用**：5/5 True；为 False 或删掉会怎样？它和 TSoundSettings.UseLoopMarker/Looping、TSoundHappening.InfiniteLoop 的区别与配合未测。
9. **#113651 的共享有没有播放差异**：#113628（无 settings）与 #113750（有 #113802）共用同一个 .wav 但 settings 不同；这是有意复用吗？改 FileName 后普通 impact 的 4 格和 MG 连续命中声会怎样？
10. **同 map 两套键的关系**：`WorldImpact` 之外，引擎会不会用别的名字（'impact'/'impactWithoutSound'/默认键）调用本类？WorldImpact 是设置 projectile 的碰撞世界还是直接触发音频？两键并存时谁优先？
11. **继承关系**：RTTI 有 TAbstractHappening 和 TContinuousSoundImpactHappeningInstance→THappeningInstance，但没直接读到继承文本；是否 TAbstractHappening 直系，需确认。
12. **exe 参数语义**：字段名后的 `parAdditionalWorld`、`parPosition`、`parWaitBetweenShot`、`parTerrain` 从哪来、其余 3 个对音频选择有没有影响？`parAdditionalWorld` 在 NDF 字符串里不存在。
13. **覆盖范围**：只查了 everything.ndfbin 与 pre-restore 备份；其它 .ndfbin / 场景脚本 / 版本是否还有本类/Water 字段/同名字符串未全扫。
14. **版本差**：exe 有 Water* 属性名而 NDF schema 没有；可能是 exe 与 NDF 数据版本不一致。需要核对全套 NDF/VFS 与 build。

---

## 10. 来源 / 查过什么

- `docs/modules/DEEP_PLAN.md` §2（深度标准，key_fields 覆盖全部声明属性）、§3（子 Agent 只读范围）。
- `data/reports/schema_reference.json`（本类条目；objects=2，5 props，Wait sample 0.11999999731779099，unknown_tokens=[]）；`data/reports/schema_classes.json`；`data/schema/unit_schema/class_schema_all.json`；`docs/UNIT_SCHEMA.md` L486。
- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`，1,578,004 B）—— 2026-12-22 用 `core/ndf.py` + `core/ndf_explore.Model` + `%TEMP%` 只读脚本全量重算（属性/入边/闭包/共享/WorldImpact/T-34）。
- `archive/builds/pre-restore/everything_live.ndfbin`（1,578,005 B）交叉同 2 实例同值。
- `docs/modules/03-visual.md` L172–193、L22–46；`docs/modules/00-overview.md` §1/§3.10；`docs/UNIT_AUTHORING_GUIDE.md` §3.7（L355–391）；`docs/NDF_DATA_GRAMMAR.md` §1.2–1.4、§3。
- 同批深档：TFiringHappening、TSoundHappening、TSoundDescriptor、TImpactHappening、TCompositeHappening、TSelectHappening、TSequencingActionHappening 的 JSON/MD。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6145、L6157–6162、L6171–6175；`re_xrefs.pkl`（字段注册 xref、par* xref）；`WarGame3.exe`（30,103,040 B，SHA-256 FE70E785…ECDE）只读字符串（偏移 22,628,776 起字段序列、四个 Water*、22,629,012 WaitBetweenShotLimit、4 个 par* 参数）。
- `data/reports/vfs_index.json`（4 个 .ess 存在）；`archive/shelved/bigmek_data/schema/component_audit.json`（count 2、sample ids、旧中文标签）；`archive/shelved/projects/editor/zh_labels.json` L1490（『连续音效事件』）。
- 社区：WGRD-Mod-Toolkit `tutorials/weapons/weapon-editor.md`（Happening Composite/开火声；Normal/Long-range 独立声道）、`parameters/effects.md` L53–61（parWaitBetweenShot 粗释义，未提本类）、`parameters/visuals.md`（无相关）；rd_mod `XJU9_ZTZ_99A_CHI.unit.wsd` L546–590（WorldImpact/Mitrailleuse/Wait 0.2 实样）；其余 rd_mod docs 无本类。
- 查过无果：web_search（多种关键词，含 GitHub 代码搜索、grep.app 429 / GitHub API 401）；无有效社区资料。
- 本轮未启动游戏、未改 NDF、只读 `%TEMP%` 统计脚本；tests 全部 `not_run`。
