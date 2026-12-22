# TSelectHappening · 选择动作事件（Criteria 索引的 happening 分发器）

> 状态：**needs_test**　·　置信度：**确定**（16 实例 / 2 属性 / 引用拓扑全量只读重算；运行期语义未实测）
> 数据：`data/ndf/everything.ndfbin`（126,019 对象 / 375 类，SHA-256 `6b829a65c485346a03117f9074b1772198acc3fc28195abe923513b8799dc2c8`），2026-12-21 只读重算。
> 配套 JSON：[`data/modules/deep/TSelectHappening.json`](../../../data/modules/deep/TSelectHappening.json)（完整证据、来源、实验规格）。

## 一句话

**TSelectHappening 是一个带条件的分发 happening**：`Criteria` 只存一个运行期参数名（原版只有 `parPower` / `parTerrain`），`SubHappenings` 是 3–5 个候选 happening 的索引表；触发时按参数值选中一个子 happening 执行（“按值索引”是数据推断，见 §2）。16 个实例全部只出现在 **TImpactHappening.Happenings** 的命中矩阵里（14 个被用、2 个孤儿），并只挂在全库唯一 **TMimeticWorldDescriptor #113619** 的 `impact` 子树，**不进入任何单位 / TDepictionTemplate 链**。

### 先校正三个前提

| 派工 / 旧档里的说法 | 复核结果 |
|---|---|
| “Criteria 全 parPower” | ❌ 只对进 TSoundHappening 的边成立。全部 16 个：**parPower 12 + parTerrain 4** |
| “SubHappenings 60 条” | 60 条只是 `parPower` select → TSoundHappening；全类共 **72 条** = 60 → `TSoundHappening` + **12 → `TSequencingActionHappening`**（parTerrain） |
| 它是 TCompositeHappening 的直接子项 / T-34 可用 | ❌ 只被 `TImpactHappening.Happenings` 引用（101 条、2 个 owner）；0 个 `TDepictionTemplate`、0 个 `TUniteAuSolDescriptor` 可达；T-34 闭包 295 对象里 0 个本类 |

---

## 1. 数据速览

| 项 | 实测值 |
|---|---|
| 类 / class_id | `TSelectHappening`，class_id **265** |
| 实例 | **16**（schema_reference 一致）；obj id：113634, 113636, 113641, 113643, 113652–113661（10 个连续）, 113816, 113821 |
| 声明属性 | **2 个**：PROP 1516 `Criteria`（TableString）、1517 `SubHappenings`（List）；16/16 两个都填满；无第三属性 |
| 其它字段 | 无 `ClassNameForDebug`、`_ShortDatabaseName`、开关/延迟/权重；**16/16 top=True** |
| Criteria | **parPower ×12**（STRG 25357）→ 槽全是 TSoundHappening；**parTerrain ×4**（STRG 25368）→ 槽全是 TSequencingActionHappening；无第三值 |
| SubHappenings 长度 | parPower → **5**（×12）；parTerrain → **3**（×4）；无空表、null、悬空、自引用 |
| 直接出边 | **72** 条 → **30** 个不同目标（23 TSoundHappening + 7 TSequencingActionHappening） |
| 直接入边 | **101 条 / 2 个 owner / 14 个不同 select**：`TImpactHappening.Happenings`（#113623 19 + #113629 82）；**2 个 0 入边孤儿**（#113816、#113821） |
| 祖先闭包 | **20** 个对象：TMimeticWorldDescriptor 1 + TCompositeHappening 1 + TImpactHappening 2 + TSelectHappening 16；**0 单位 / 0 模板** |
| 唯一根 | `TMimeticWorldDescriptor #113619`（top、0 入边单例）→ `Happenings['impact']` → `TCompositeHappening #113622` = `[#113623, #113629]`；#113623 同时是 `impactWithoutSound` 的值 |
| 下游闭包 | 16 个 select 合计 **169 对象 / 10 类**（parPower 子集 143；parTerrain 子集 26） |
| 运行期证据 | 只有 RTTI 的 `TSelectHappening@Eugen`（L15565），**无 `TSelectHappeningInstance`**；未进游戏 |

---

## 2. 它做什么（数据证据 + 引擎线索）

### 2.1 “按参数名取值、按值选表项”的解释

- 本类只有 2 个字段，**没有阈值 / 比较 / 权重 / 概率 / 延迟 / 开关**。要“按条件选一个”，只能由引擎按 `Criteria` 指名的参数值去索引 `SubHappenings`。
- `Criteria` 的两个值 **parPower / parTerrain 正是同一 `TImpactHappening` 下 21 个直接 `TActionCall` 的 NamedParams 键**；这些调用共用 5 个 `TPinnableValue`（`#113703`–`#113707`）：parPosition、parPower、parDirection、parRadius、parTerrain。
- 全库只有三处出现这两个词：`TActionCall.NamedParams`（parPower 230 / parTerrain 214）、`TPinnableValue._ShortDatabaseName`（6 / 3）、`TSelectHappening.Criteria`（12 / 4）。没有第三种含义来源。
- 槽位与族严格对应：**parPower → 全部 TSoundHappening（长度 5）**；**parTerrain → 全部 TSequencingActionHappening（长度 3）**，0 交叉。
- 排序证据（支持“按数值递增档位”）：
  - `#113654`（parPower）的 0..4 槽 = `Ground_CanonAP_1` → `_3_01` → `_3_02` → `_4` → `_5`；
  - `#113655` 0..4 = `Vehicule_CanonAP_1` / `_1` / `_3` / `_3` / `_5`；
  - `#113657` 0..4 = `Water` / `Water` / `Water_2` / `Water_3` / `Water_3`。
- **结论可信度**：结构、计数、引用 = 确定；**“运行期按 Criteria 名字取当前参数值，再以 0 基下标选 SubHappenings” = 推测**（无源码 / 无实测）。具体公式（`int(value)−1`？`int(value)`？四舍五入？clamp？）未知。

### 2.2 它在哪里被用：TMimeticWorld 的 impact 矩阵

```text
TMimeticWorldDescriptor #113619 (top, 唯一实例, 0 入边)
  └ Happenings['impact'] → TCompositeHappening #113622
      ├ SubHappenings[0] → TImpactHappening #113623  (也被 Happenings['impactWithoutSound'] 直接指)
      │   └ Happenings = MapList<外层 projectile 键, MapList<内层 surface 键, TAbstractHappening>>
      │       120 格（35 空）：66 条 → TSequencingActionHappening；19 条 → TSelectHappening（4 个 select：parTerrain）
      └ SubHappenings[1] → TImpactHappening #113629
          └ Happenings = 90 格（8 空）：82 条 → TSelectHappening（10 个 select：parPower）
```

- 全库只有 **2 个 TImpactHappening**（#113623、#113629），也只有它们引用本类。
- `TImpactHappening.Happenings` 的 RTTI 类型是 `emap<TImpactProjectile, emap<TImpactSurface, refptr<const TAbstractHappening>>>`（`re_rtti.txt` L6127–6136、L6200）；NDF 里是 `MapList<MapList<…>>`。两个维度的整数键是这个枚举值，**不是 List 下标**。
- 两个矩阵都有缺口：#113623 外层 0–11、内层 0–9（行 8/9 全空）；#113629 外层 0,1,2,3,5,6,7,8,9,10（缺 4）、内层 0–7,9（缺 8）；空槽 = `4294967295`。
- 同树的 21 个 TActionCall（21 个不同 Action）里，**13 个**是 `Typeface3D_*`、`Zoom*`、`Scene_3D_Principale`、`LayerArray_Labels`、`MaterialText_*`、`MaterialInterface2D_*`、`IngameCameraMoverHelperProxy` 等界面 / 镜头 / 材质动作，**8 个**是 `Fx_BulletOnAirUnit`、`Fx_BulletOnGroundUnit`、`Fx_APShellOnAirUnit`、`New_Water_Impact_Binder`、`WorldImpact_CanonAP_*`、`WorldImpact_CanonHE_FarGround`、`WorldImpact_HE_Artillery_*`、`WorldImpact_ClusterBomb_OnGround` 等命中相关动作。TActionCall 深档把这一组 21 个整体描述为“主菜单/展示场景调用”。因此这套树**很可能服务展示 / 主菜单场景，是否也服务实战命中未测**；但 `TFiringHappening.WorldImpact` 的 84 条 `'Bushmaster'` + 20 条 `'Mitrailleuse'` 恰好和同一 map 的另两个键同名，说明该 descriptor 不只是摆设。
- `TMimeticWorldDescriptor #113619` 是 top=True、**0 条对象引用入边**的“单例式”对象；它的 3 个属性：`World`=TRAN[0] `$`、`Happenings` 4 键、`CameraMoverProxyForDebug`=TRAN[205] `UITextureDrawer_ColorMultiply`。

### 2.3 RTTI

- `re_rtti.txt` L15565：`.?AVTSelectHappening@Eugen@@`；**仅描述符名，无 `TSelectHappeningInstance`**。
- 同家族有 Instance 的：`TCompositeHappeningInstance`（L15535，+对象池 L15536–15537）、`TSequencingActionHappeningInstance`（L6173）、`TSoundHappeningInstance`（L15569，+池）、`TFiringHappeningInstance`（L6172，+池）、`TContinuousSoundImpactHappeningInstance`（L6159，+池）；`TImpactHappening`（L6158）也没有 Instance。
- 读法（**推测**）：选择器只是求值 / 解析节点，不为每次触发生成持久实例；不能据此判断触发顺序 / 并发 / 是否每帧。

---

## 3. 声明属性（全部 2 个）

| 属性 | 类型 | 填充 | 典型 / 含义 |
|---|---|---|---|
| `Criteria` | `TableString`（属性 1516） | **16/16** | 2 个值：`parPower` ×12、`parTerrain` ×4（NDF 内是 STRG 25357 / 25368；schema_reference 的 samples 也是 `"25368","25357"` 下标）。它是**参数名**，不是阈值 / 表达式 / 枚举；同名字符串也出现在 TActionCall.NamedParams 与 TPinnableValue 名。 |
| `SubHappenings` | `List<ObjectReference → TAbstractHappening>`（属性 1517） | **16/16** | 按序号排列的候选表：parPower×12 都是 5 槽 → TSoundHappening；parTerrain×4 都是 3 槽 → TSequencingActionHappening。72 条槽边 → 30 distinct。 |

**没有别的字段**：没有 `_ShortDatabaseName` / `ClassNameForDebug` / `Enabled` / `Weight` / `Delay` / `Probability` / `Threshold`，也**没有**任何把参数值映射到槽位的对照表——槽位本身就是表。

**怎么改（概念级）**

1. **只改一格**：clone 该 select → 改 clone 的两个字段 → 把 `TImpactHappening.Happenings` 那个格子的值改指 clone。原对象的 `Criteria` / `SubHappenings` 不要动（共享见 §4）。
2. **改 Criteria**：只建议用现有两个字符串原样（`parPower` / `parTerrain`）；大小写 / 未知名的失败形态未知。
3. **改候选表**：按 5 / 3 个槽整体替换；保留顺序与重复槽；同族替换（parPower→TSoundHappening；parTerrain→TSequencingActionHappening）。要改更深的对象按 §6 逐层 clone。
4. **加新选择器**：从同族克隆，接回矩阵格子；原版没有把它放进 TCompositeHappening / TDepictionTemplate 的样本。

---

## 4. 引用面

### 4.1 入边：只是 TImpactHappening.Happenings 的格子值

| Owner | 边数 | → select（边数） |
|---|---:|---|
| `TImpactHappening #113623`（画面层，也是 impactWithoutSound 的值） | **19** | #113634 5；#113636 8；#113641 4；#113643 2 |
| `TImpactHappening #113629`（声音层） | **82** | #113652 30；#113653 4；#113654 23；#113655 7；#113656 3；#113657 1；#113658 3；#113659 3；#113660 7；#113661 1 |
| **合计** | **101** | **14 个不同 select** |

- 入度（按格引用条数）：`0:2`（#113816、#113821）、`1:2`（#113657、#113661）、`2:1`（#113643）、`3:3`（#113656、#113658、#113659）、`4:2`（#113641、#113653）、`5:1`（#113634）、`7:2`（#113655、#113660）、`8:1`（#113636）、`23:1`（#113654）、`30:1`（#113652）。
- **其它入边 = 0**：`TDepictionTemplate.Actions` 0、`TCompositeHappening.SubHappenings` 直接 0、自引用 0。
- 14 个被引用的 select 的唯一根 = **#113619**；2 个孤儿 #113816、#113821 各自是 top 根。

**精确格子（#113623 画面 parTerrain）**

| Select | 格子 `{外层}{内层}` | 条数 |
|---|---|---:|
| #113634 | `{1}{1,2,3,4,8}` | 5 |
| #113636 | `{2}{0,1,2}` + `{3}{0,1,2}` + `{7}{1,2}` | 8 |
| #113641 | `{5}{0,1,2,3}` | 4 |
| #113643 | `{6}{1,2}` | 2 |

**精确格子（#113629 声音 parPower）**

| Select | 格子 | 条数 | 5 槽 |
|---|---|---:|---|
| #113652 | `{0}{0,1,2,5,9}` `{1}{5,9}` `{2}{5}` `{3}{5,9}` `{5}{5,9}` `{6}{9}` `{7}{9}` `{8}{0..7,9}` `{9}{0..5,7}` | 30 | 5×#77638（空 TSH） |
| #113653 | `{0}{3,4,6,7}` | 4 | 5×#113683（Ground Bullet SDL） |
| #113654 | `{1}{0}` `{2}{0..4}` `{3}{0..4,6,7}` `{5}{0..4,6,7}` `{10}{4,5,7}` | 23 | #113684–#113688 |
| #113655 | `{1}{1,2,3,4,7}` `{6}{1,2}` | 7 | #113689,#113689,#113690,#113690,#113691 |
| #113656 | `{1}{6}` `{2}{6,7}` | 3 | #113692–#113696 |
| #113657 | `{2}{9}` | 1 | #113697,#113697,#113698,#113699,#113699 |
| #113658 | `{6}{0,6}` `{7}{0}` | 3 | #113687×3,#113688×2 |
| #113659 | `{6}{3,4,7}` | 3 | #113700×3,#113701×2 |
| #113660 | `{6}{5}` `{7}{1,2,3,4,5,7}` | 7 | 5×#113702 |
| #113661 | `{7}{6}` | 1 | #113695×3,#113696×2 |

（`{a}{b..c}` 表示外层键 a 的内层键 b 到 c；#113629 的 `{8}{…}` 内层键为 0–7,9，无 8。）

### 4.2 祖先 / 根

- 全 16 个 select 的反向 BFS 只有 **20 个对象 / 4 类**：`TMimeticWorldDescriptor` 1、`TCompositeHappening` 1、`TImpactHappening` 2、`TSelectHappening` 16。
- **0 个 TUniteAuSolDescriptor、0 个 TDepictionTemplate、0 个 TApparenceModelModuleDescriptor / TTimelyReceiverFactoryCarrier**。
- T-34 的 295 对象闭包里 **0 个本类**（详见 §7）。

### 4.3 出边 / 槽位共享

- `parPower` 12 个 select：60 槽 → **23 个 TSoundHappening**（全库 225 的 10.2%）。
- `parTerrain` 4 个 select：12 槽 → **7 个 TSequencingActionHappening**（全库 365 的 1.9%）；7 个 seq 的入边**全部**来自本类 select。
- 槽位共享：
  - `#113687`（4 条槽边）/ `#113688`（3）→ 同时被 `#113654` 与 `#113658` 使用；
  - `#113695`（4）/ `#113696`（3）→ 同时被 `#113656` 与 `#113661` 使用；
  - `#113670` → 同时被 `#113636` 与 `#113643` 使用；
  - `#113653` 5×`#113683`、`#113652` 5×`#77638`、`#113660` 5×`#113702`。
- **30 个直接目标中只有 `#77638`（空 TSoundHappening）有本类之外的入边**：总 42 = 本类 5（#113652×5）+ TDepictionTemplate.Actions 16 + TCompositeHappening.SubHappenings 21（TSoundHappening 深档数字）。其余 29 个目标只被本类引用。
- 间接下游（全部 16 个 select 的 BFS，**169 对象 / 10 类**）：

| 类 | 对象数 | 备注 |
|---|---:|---|
| TSoundDescriptor | 60 | 56 在 #113629 子树 + 4 在孤儿子树 |
| TSoundHappening | 23 | |
| TSoundStream | 22 | |
| TSoundDescriptorList | 19 | 全库 65 个中的 19 |
| TSoundSettings | 7 | 全库 25 个中的 7 |
| TSequencingActionHappening | 7 | |
| TActionCall | 7 | #113708–#113714 |
| TPinnableValue | 5 | #113703–#113707 |
| TConstantInteger | 2 | #184=5、#160 空 |
| TIntrinsicCall_NParam | 1 | #106161 |

- parPower 子集 143 对象；parTerrain 子集 26 对象（含 4 个 select）。#113623 闭包 55、#113629 闭包 134、#113622 闭包 190、#113619 闭包 201——与旧深档一致。

**parTerrain 的下游（7 个 seq → 7 个 TActionCall）**

| seq | TActionCall | Action（TRAN） |
|---|---|---|
| #113666 | #113708 | `Fx_BulletOnAirUnit`（220） |
| #113667 | #113709 | `New_Water_Impact_Binder`（221） |
| #113669 | #113710 | `WorldImpact_CanonAP_MissUnit_MissCollider_NearGround`（222） |
| #113670 | #113711 | `Fx_APShellOnAirUnit`（223） |
| #113675 | #113712 | `WorldImpact_CanonHE_FarGround`（224） |
| #113676 | #113713 | `WorldImpact_HE_Artillery_NearGround_MissCollider`（225） |
| #113678 | #113714 | `WorldImpact_ClusterBomb_OnGround`（226） |

这 7 个 TActionCall 的 `LocalVariables` 和 `NamedParams` 都指同一组 5 个 PV：`#113703` parPower（ExpectedType float，InitialValue #184 TConstantInteger=5）、`#113704` parPosition（无初值）、`#113705` parDirection（无初值）、`#113706` parRadius（float3；InitialValue #106161 `TIntrinsicCall_NParam`：Intrinsic=TRAN[182] `FX_Binder_Deplacement_Roues`，Params=[#160,#160,#160]）、`#113707` parTerrain（float，无初值）。这 5 个 PV 各 42 条边 = 21 TActionCall ×（LocalVariables + NamedParams）。

---

## 5. 典型样本（槽位 ↔ 对象 ↔ 声音 / 动作）

### 5.1 parPower 5 档（#113654，声音层 #113629 的 `{1}{0}` 等 23 格）

| 槽 | TSoundHappening | 声音（normal / LR） |
|---:|---|---|
| 0 | #113684 | SoundDescList #113716：`SFX_Impact_Ground_CanonAP_1_01/02.wav`（LR 列表 #113717 同） |
| 1 | #113685 | SD #113718 / LR #113719：`SFX_Impact_Ground_CanonAP_3_01.wav` |
| 2 | #113686 | SD #113720 / LR #113721：`SFX_Impact_Ground_CanonAP_3_02.wav` |
| 3 | #113687 | SoundDescList #113722：`SFX_Impact_Ground_CanonAP_4_01/02.wav`（LR #113723） |
| 4 | #113688 | SoundDescList #113724：`SFX_Impact_Ground_CanonAP_5_01/02.wav`（LR #113725） |

其它档位样本（挑）：
- `#113655` = `[113689,113689,113690,113690,113691]` → Vehicule_CanonAP_1 / 1 / 3 / 3 / 5。
- `#113656` = `[113692,113693,113694,113695,113696]`（与 #113654 同款地面档）。
- `#113657` = `[113697,113697,113698,113699,113699]` → Water / Water / Water_2 / Water_3 / Water_3。
- `#113658` = `[113687,113687,113687,113688,113688]`。
- `#113659` = `[113700,113700,113700,113701,113701]` → Vehicule_CanonAP_5 + LR Ground_CanonAP_4 / 5。
- `#113660` = 5×`#113702` → SD #113730 `SFX_Impact_Vehicule_CanonAP_5_01.wav`（无 LR）。
- `#113652` = 5×`#77638`（**空 TSoundHappening**，42 条总入边；常作为“静音档 / 占位”）。
- `#113653` = 5×`#113683` → SoundDescList #113715：`SFX_Impact_Ground_Bullet_1..4_01.wav`。
- 孤儿 `#113816` = 5×`#113817` → `SFX_Impact_Ground_Smoke.wav`（normal + LR 同文件）；`#113821` = 5×`#113822` → `SFX_Impact_Water_Smoke.wav`。

### 5.2 parTerrain 3 分支（#113634，画面层 #113623 的 `{1}{1,2,3,4,8}`）

| 槽 | TSequencingActionHappening | TActionCall → Action（TRAN） |
|---:|---|---|
| 0 | #113666 → #113708 | `Fx_BulletOnAirUnit`（220） |
| 1 | #113666 → #113708 | 同上（同对象同动作） |
| 2 | #113667 → #113709 | `New_Water_Impact_Binder`（221） |

其余 3 个 parTerrain select 的 3 槽动作名见 §4.3 表；共同形态是 **0、1 槽同动作，2 槽为不同动作**。

---

## 6. 怎么用 / 怎么改（操作清单）

1. **不要从单位侧找它**。全库没有 TDepictionTemplate.Actions / TCompositeHappening 到本类的路径；入口只从 #113619 起：`Happenings['impact']` → `#113622` → `[#113623,#113629]`；`#113623` 还是 `Happenings['impactWithoutSound']` 的值。
2. **改一个格子**：`#113629.Happenings{外层}{内层}`（声音）/ `#113623.Happenings{...}{...}`（画面）里把 `TSelectHappening` 引用换成克隆的 select。按键改 MapList，**不要按插入位置**；空槽 `4294967295` 原样保留。
3. **改声音档位**：clone select → 改其 5 槽里的 TSoundHappening 引用（#113654 见 §5.1）→ 要换具体声音，再 clone 对应的 TSoundHappening → TSoundDescriptor / TSoundDescriptorList → TSoundStream。注意 `#113686/#113688/#113687/#113695/#113696` 等被多个 select 共享。
4. **改画面分支**：clone select → 改其 3 槽里的 TSequencingActionHappening → 要改 Action / 参数，再 clone TSequencingActionHappening → TActionCall（#113708–#113714）与其 LocalVariables / NamedParams 用的 5 个共享 PV（#113703–#113707）；改 PV 前必须 clone（每个 PV 42 条边）。`#113706` 的 InitialValue `#106161` 是 TIntrinsicCall_NParam，改时要么整个 clone，要么别动。
5. **新增**：从 #113654（parPower）或 #113634（parTerrain）克隆；Criteria 只用现有两个值；5 槽 / 3 槽、长度与顺序照抄；接回矩阵格子。原版没有混合两类 criterion 的样本。
6. **绝对不要原地做实验**：改 #113622 / #113623 / #113629 或其子对象 = 改整张全局 impact 树（可能是主菜单 / 展示 + 实战命中都在用）。必须 clone 树、换指针，再在相同场景观察。
7. **验证**：`unit_editor.py check` 只能离线校验；真正“选到哪一个槽”要按 §9 的 SEL-T1–T5 做。

---

## 7. T-34：不进入

- `Unit_T34_85M #19914` → TApparenceModelModuleDescriptor #28611 → TTimelyReceiverFactoryCarrier #41578 → TDepictionTemplate #53658，闭包 **295** 个对象中 **0 个 TSelectHappening**；它的 16 个动作事件走 `TDepictionTemplate.Actions → TCompositeHappening (#59858/#59859/#59002 等)`。
- 全库 `TUniteAuSolDescriptor` 2,204 个 / `TDepictionTemplate` 5,175 个，**反向可达本类的是 0 / 0**。
- 结论：T-34 并没有“按 parPower 选命中声”的现成机制；把它当 T-34 相关件的理解不成立。

---

## 8. 坑（逐条）

1. **只在 TImpactHappening.Happenings 矩阵里**，不是 TCompositeHappening 的直接子项；且 **Criteria 不是全 parPower**：12 parPower + 4 parTerrain，共 72 条 SubHappenings 边（60+12）。
2. **勿混族**：parPower→TSoundHappening、parTerrain→TSequencingActionHappening 是 100% 对应；原版没有交叉。
3. **SubHappenings 是索引表**，不是随机池、不是全触发、不是权重表；重复槽是原版形态（`#113653` 5×`#113683`、`#113652` 5×`#77638`、parTerrain 的 0==1），**不要排序 / 去重**。
4. **索引公式未证实**：文件顺序只支持“越高 power → 越高档位”；`idx=value−1` 还是 `idx=value` 未知；越界是否 clamp / 无声未测（SEL-T3）。
5. **共享极重**：#113652 30 格、#113654 23 格、#113636 8 格；targets 也共享（#113687/688、#113695/696、#113670）；#77638 另有 37 条本类外入边。改原对象会串改。
6. **全局树**：#113619 是无入边单例；#113623 同时做 `impactWithoutSound` 值。改 #113622 起的一切影响全局命中（甚至展示场景）。
7. **矩阵键有空洞**：#113629 外层缺 4、内层缺 8，空槽 4294967295；不能按入位取第 n 格。RTTI 的枚举成员名没找到，不能凭数字命名弹种 / 表面。
8. **16/16 top=True、无名字**；2 个 0 入边孤儿 #113816 / #113821 也 top=True。top 不是有效 / 被引用开关。孤儿是 5×`#113817`（Ground smoke 声）/ 5×`#113822`（Water smoke 声），别当已启用。
9. **没有 TSelectHappeningInstance**；同族 Composite/Sound/Sequencing/Firing/ContinuousSound 都有 Instance+池，TImpactHappening 也没有。别按长驻实例 / 每帧 tick 理解。
10. **失败形态全未知**：空表、短表、未知 / 大小写不同 Criteria、缺字段、悬空 id、跨族替换，原版没有负样本。
11. **`parPower` 量纲未证实**：`#113703` 是 ExpectedType float、初值却是 TConstantInteger=5；与武器开火的 parPower（视觉强度）同名不等于同义；别假设改武器 parPower 就会改这里的分档。
12. **`#113706 parRadius` 的 InitialValue 是 `TIntrinsicCall_NParam #106161`**（Intrinsic=TRAN[182] `FX_Binder_Deplacement_Roues`，Params=#160×3），原版如此，别顺手修成常数。
13. **统计口径**：只含 `data/ndf/everything.ndfbin`；地图 `ndfscripting.ndfbin` 有同名类未重算；`archive/builds/pre-restore/everything_live.ndfbin` 同 16 个同值（已核对）。
14. **不是“随机 / 延迟”开关**：没有 enabled / 概率 / 延迟字段；想做随机或定时切换，这两个字段做不到。

---

## 9. 实验规格（全部 `not_run`，不启动游戏）

| ID | 做什么 | 结果判读 |
|---|---|---|
| **SEL-T1** | 克隆 T-34 外观链与 `[weapon_effet_tag1,tir,1]` 的 #59858；克隆 #113654→sel2，SubHappenings = 5 个可分辨声音（#113683 bullet、#113685 AP3_01、#113686 AP3_02、#113691 Vehicule AP5、#113697 water）；把克隆 composite 的 `SubHappenings[1]` 从 #81412 换成 sel2；主炮开火（#102835 parPower=2.0） | 响 idx1→`idx=value−1`；idx2→`idx=int(value)`；idx0/idx4→其它取整 / 夹取；无声 / 报错→不能当 composite 子项或 Criteria 上下文无效；仍原声→接线未生效 |
| **SEL-T2** | 在 SEL-T1 克隆上改 sel2.Criteria：A→`parTerrain`（列表仍 5 个 sound）；B→`parPowerX`；C→`ParPower`；逐组开炮对照 | A 可读 T-34 的 parTerrain=1 落在哪个下标；B 无声→按名查找且无回退；C 区分大小写；三组全同→Criteria 未参与 / 按位置取 [0] |
| **SEL-T3** | 在 SEL-T1 克隆上把 SubHappenings 设为 1 项 / 2 项 / 空表 / 正常 5 项；主炮 parPower=2.0 开炮 | 越界时仍响（clamp/wrap）/ 无声(no-op)/ 报错 / 崩溃 → 记录；确定长度 / 空表的安全边界 |
| **SEL-T4** | 克隆 #113619 下 impact 树；把 #113629 `{1}{0}`（原 #113654）改指 clone sel4（5 槽不变，只把 idx0 的声换成可辨识 sound）；用能走到该格的弹种 / 口径（低→高）打地面，原版对照 | 仅原最低 parPower 档声变→确认按 parPower 索引且单格可隔离；全变 / 全不变→接线或解释错；全无变化→该格实战不触发（回查展示 vs 实战） |
| **SEL-T5** | A：克隆 #113623，把 `{1}{1}`（原 #113634→3 槽 parTerrain）改指 clone selT，仅换 idx2 的 #113667 为可辨识不同画面；原版对照触发该格。B：克隆 #113629，把 `{1}{0}` 改指孤儿 #113816（parPower，5×#113817 Ground Smoke） | A：只有第 3 分支命中时画面变→支持 3 槽值索引及 idx2 第三分支；B：响 Ground Smoke→孤儿可用只是没接线 |

详细分支见 JSON `tests`。

---

## 10. 未知项（open_questions 摘要）

- Criteria 的求值上下文：从 impact 事件、TActionCall.NamedParams、还是全局 / 场景变量取？引擎如何查找这个名字？
- 值→下标的公式（`int(value)−1` / `int(value)` / round / floor）、越界 / 负值 / 空表 / 短表策略、parPower 1–5 的假设是否成立；parTerrain 值域是否 0–2。
- 为什么 parTerrain 的 0 与 1 槽相同、2 槽不同？（不同地形落同一动作，还是 1 是 fallback / 越界槽？）
- TImpactProjectile / TImpactSurface 枚举的成员名与数值；row0/4/10 夹着的 Typeface3D / Zoom / Scene 动作用途；“impact”到底在实战命中还是主菜单 / 展示触发。
- 2 个孤儿 #113816 / #113821 是待接线还是遗留；能否直接接到矩阵格子用（SEL-T5）。
- 能否把本类接到 TImpactHappening 之外（TCompositeHappening / TDepictionTemplate / 其它 happening 列表）；Criteria 在那里有没有值（SEL-T1）。
- 共享 select 有没有运行期状态；没有 Instance RTTI 是否意味着无状态 / 每次求值解析。
- parPower 同名是否同义（武器开火视觉强度 vs 命中分档）；parTerrain 同名是否同义（T-34 的 int 1 vs 这里的 float 无初值）。
- 各种非法输入（未知 Criteria、空表、缺字段、悬空 id、跨族 target）的失败形态。
- 地图 scenario 的 ndfscripting.ndfbin 是否另有实例；其它补丁 NDF 是否不同。

---

## 11. 来源

- `data/ndf/everything.ndfbin`（SHA-256 `6b829a65…8799dc2c8`）— 2026-12-21 全量只读重算（`core/ndf.py`、`core/ndf_explore.py`、%TEMP% 脚本）；`archive/builds/pre-restore/everything_live.ndfbin` 交叉核对（同 16 个同值）。
- `data/reports/schema_reference.json` — TSelectHappening（16；2 props，fill 1.0）、TImpactHappening。
- `docs/UNIT_SCHEMA.md` L382；`docs/modules/03-visual.md` L172–193、L259–270；`docs/UNIT_AUTHORING_GUIDE.md` §3.7；`docs/NDF_DATA_GRAMMAR.md` §1–3；`docs/SCRIPTING.md` §2。
- 邻类深档：`data/modules/deep/TSoundHappening.json`（L277/L313）、`docs/modules/deep/TSoundHappening.md`（L37/L63/L176）；`data/modules/deep/TSequencingActionHappening.json`（L31）；`data/modules/deep/TCompositeHappening.json`（L27/L68）；`data/modules/deep/TActionCall.json`（L42/L76/L257）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/effects.md` L57（`parPower` = Effect-specific visual power）；`.../tutorials/weapons/weapon-editor.md` L8/L28–59。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/XJU9_ZTZ_99A_CHI.unit.wsd` L370–420（parPower / parTerrain NamedParams）。
- `archive/shelved/reverse_engineering/re_rtti.txt` L6127–6136、L6145–6162、L6171–6175、L6200、L15534–15537、L15563–15575。
- `archive/shelved/bigmek_data/schema/component_audit.json` L44247–44303。
- 已查无果：`archive/research` 全 grep 无 TSelectHappening；rd_mod docs 无 Happening；web_search 无相关命中。
