# 留给用户的模块名单（NEEDS_USER）

> 2026-12-21 · 84 个模块类全部过了一遍后的**最终遗留名单：17 个类**。
> 这些是"静态分析定不了 + 当前只能做同尺寸标量补丁/兵工廠静态截图，无法判读动态行为"的模块。
> 其他 67 个：**66 个 `static_ok`**（静态已解）、**1 个 `tested`**（`TMissileCarriageWeaponInfo`，见下）。
>
> **怎么用这个名单**：每条有 已知事实 / 卡在哪 / 为什么没测出来 / 建议你怎么看。你挑感兴趣的按"建议"在游戏里看即可；
> 不想看的可以跳过——它们大多不是拼装单位的必需品（很多只是占位、标记或离线规则表）。
> 编号对应 `docs/modules/02-defense.md`…`06-misc.md` 里的类名。

## 一览表（17）

| # | 模块类 | 中文 | 已知它是干什么的 | 卡在哪（未决问题） | 建议 |
|---:|---|---|---|---|---|
| 1 | `TCriticalEffect_DisableShootInMotion` | 致命伤·行进间停火 | 稳定器故障类暴击，带 TimeOut/Roll；T-34 正面有一个 | 是**完全不能开火**还是**只降移动命中**？ | 正面暴击后对比停车开火 vs 行进开火 |
| 2 | `TCriticalEffect_ReduceRotation` | 致命伤·旋转减速 | 3 例都在履带/侧面，Multiplier 0.5、60s | 减的是**车体转向**还是**炮塔转速**？ | 侧面暴击后分别量炮塔转速/车体转向 |
| 3 | `TCriticalEffect_Disrupt` | 致命伤·中断（未定） | 仅直升机尾桨，Token "Tail rotor damage"，10s，无数字字段 | 10 秒内**发生什么**：失控？不能开火？下坠？ | 后方打到暴击后录 10 秒 |
| 4 | `TInflammableModuleDescriptor` | 易燃模块 | 只有 ControllerName 的共享对象，2204 单位全挂 | 是"可着火"开关？还是纯占位？ | 克隆 T-34 删槽，用燃烧弹对比 |
| 5 | `THeliApparenceModuleDescriptor` | 直升机外观模块 | 单实例标记，262 直升机共用，只有 ControllerName | **实际效果是什么**（旋翼/起落架/专属表现？） | 克隆直升机删/改名该槽进兵工廠看模型 |
| 6 | `TActionDescriptorLaunchEffetOnSousMobile` | 挂点触发效果 | 结构已明：SousMobile 挂点→EffetToLaunch、MaxDuration | `SousMobile` 是否**字面即模型挂点名** | 改 SousMobile 或 MaxDuration 看开火特效 |
| 7 | `TModernWarfareVisibilityRollRuleDescriptor` | 识别修正量 | 全局唯一、12 个 float 修正量（距离/时间/移动/重试） | 每个字段的**确切公式/含义** | 克隆 rule+descriptor 改 ShortDistanceModifier 后实战比识别耗时 |
| 8 | `TModernWarfareDistanceMultiplierRollRuleDescriptor` | 距离→概率倍率 | 全局唯一、6 参数（近4×远1×、指数3） | 确切公式 | 改 MultiplierAtMinRange/ProbabilityExponent 后实战 |
| 9 | `TFlagsModuleDescriptor` | Flags 模板 | 20 套整数 flag 模板；T-34 #20917 同套 626 单位 | 每个 **flag 数字的含义**（57/55/109…） | 克隆删/加 flag 看反舰拦截资格等 |
| 10 | `TLinkTeamModuleDescriptor` | 编队链接占位 | 3 实例（LinkTeam/FireLinkTeam/SmokeLinkTeam），仅 ControllerName | 编组/齐射**行为**是什么 | 改 ControllerName 或删槽 |
| 11 | `TTargetCoordinatorModuleDescriptor` | 目标协调 | 全库唯一，仅 ControllerName；2204 地面 + 23 FOB **全都有** | 到底协调什么 | 克隆 T-34 删槽进战斗看是否失效 |
| 12 | `TSelectionModuleDescriptor` | 选择器 | 唯一 #34432：IsSelectable=True、IsHighlightable=True | 两个 bool 是否控制点选/悬停高亮 | 克隆后置 False 看悬停框/能否点选 |
| 13 | `TDebugModuleDescriptor` | 调试模块 | 唯一 #20881，Modules 是 4 个槽名清单 | 是否只影响调试显示 | 改 Modules 或删槽进战斗看调试信息 |
| 14 | `TIAStratModuleDescriptor` | AI 战略参数 | 78 实例 1:1，T-34 #34723（InitStage2、行为/兵种池枚举、Fuite −26） | 各枚举值与阈值对应的 **AI 行为** | 改 ComportementIAStrat / Fuite 后实战看 AI |
| 15 | `TGhostManagerDescriptor` | Ghost 管理器（未定） | 唯一 #47334，只有 ControllerName；仅被 条件 ParamId11==2 选中 | **它是干什么的**（幽灵/未侦察占位/军械库预览？） | 克隆 filter 改 2→1 与 Cadavre 同时命中，看表现 |
| 16 | `TCapturableModuleDescriptor` | 可占领 | #34816 RadiusCapture=52000≈700m；覆盖 92 单位=全部补给车+FOB | 占领的**实际语义与半径** | 半径改 13000≈175m 派步兵靠近，看提示距离 |
| 17 | `TTurretSkeletonModuleDescriptor` | 炮塔骨架 | 130 实例直挂 130 单位，结构极短，mesh 与主模型同名 | 驱动什么（转动/抬升/动画？） | 克隆 2K12 Kub 删槽或换 MeshDescriptor 看错位 |

---

## 按文档的详细条目

### 02 · 伤害/装甲（4）

**1) `TCriticalEffect_DisableShootInMotion`**
- 已知：3 个实例。`Token` 恒为 `Stabilization malfunctioning`；有 `Roll`、`TimeOut`、`Multiplier?`。T-34 正面表里有它（Roll {6:7}、TimeOut 120）。
- 卡在哪：类名意为"禁行进间射击"，但 Eugen 官方 Damage 页对 Stabilizer hit 的表述是 "firing accuracy reduced in movement"——**两种解释**：① 移动时完全不能开火；② 仍能开火但命中率大降。
- 为什么没测出来：需要实战中**主动制造正面暴击**并控制停车/行进两种状态开火——静态截图判不了，也不是同尺寸标量能一键看出的。
- 建议（D17）：复制 T-34 → 克隆 CE 表 `#34437` 与其 `#47345` → `Roll {6:7}→{1:10}`、`TimeOut 120→20` → 正面被暴击后分别"停车开火/行进开火"，记录是完全不能射还是仅命中下降，20 秒后是否恢复。

**2) `TCriticalEffect_ReduceRotation`**
- 已知：3 个实例全在 `Chenilles` 的 `EffectsOnSides`；`Multiplier` 全 0.5、`TimeOut` 全 60、无 Token。与 `ReduceSpeed` 同区间并列。
- 卡在哪：更像车体转向，但没有直接证据；不确定减的是车体还是炮塔。
- 为什么没测出来：需要侧面暴击后分别测炮塔水平转速与车体转向速度。
- 建议（D19）：克隆 CE `#34437` 与 `#47349`，`Multiplier 0.5→0.05`，侧面暴击后看哪个变慢（若两者都变，记录比例），60 秒后恢复。

**3) `TCriticalEffect_Disrupt`**（置信度：不确定）
- 已知：唯一实例在直升机 `#43694 CriticalEffectModule_Helico` 的 `EffectsOnRear`：`Token=Tail rotor damage`、`Roll {7:9}`、`TimeOut=10`，**没有任何数值字段**；位于"操控下降(3–6)"与"直接击毁 DieDieDie(10)"之间。
- 卡在哪：可能短时失控/失去行动能力/无法开火/下坠——没有任何文档，无法确定。
- 为什么没测出来：纯动态 10 秒行为，静态截图看不出。
- 建议（D25）：复制任一使用 `#43694` 的直升机（如 `Unit_AH1_Cobra`）→ 克隆 CE 与 `#55614` → `Roll {7:9}→{1:10}` → 后方用机炮暴击 → 记录 10 秒内是否失控/无法开火/下坠，或只是减速。

**4) `TInflammableModuleDescriptor`**
- 已知：唯一属性 `ControllerName=InflammableController`，无任何数值；1 个对象被共享 selector `#20863` 指向；2204/2204 个单位都挂了 `Modules["Inflammable"]`。引燃概率在 `TAmmunition.FireTriggeringProbability` 上。
- 卡在哪：看起来是"可着火"的开关挂点，但无参；是否纯占位或另有联动未知。
- 为什么没测出来：需要删槽 + 燃烧武器实战对比。
- 建议（D27）：复制 `Unit_T34_85M` → 删除其 Inflammable 槽（保留原版作对照）→ 用燃烧弹/火焰武器打两台 → 对比是否仍起火、掉血与残骸。

### 03 · 外观（2）

**5) `THeliApparenceModuleDescriptor`**
- 已知：直升机专用外观模块的**单实例标记**，仅 `ControllerName`（#30805）；262 架直升机在 `Modules["HeliApparence"]` 共用，同时它们也都有普通 `ApparenceModel`。
- 卡在哪：实际效果是什么（旋翼/起落架/直升机专属表现/动画）未测。
- 为什么没测出来：需要克隆直升机 + 删/改名槽 → 进兵工廠看模型/表现。
- 建议：克隆一架直升机并去掉（或改名）该模块，看旋翼/起落架/专属表现是否丢失；或给坦克克隆加上它，看是否被接受/报错。

**6) `TActionDescriptorLaunchEffetOnSousMobile`**
- 已知：结构已完全映射——在 `SousMobile` 挂点启动 `EffetToLaunch`（`MaxDuration`、`NamedParams`、挂点…）；477 个实例；T-34 用的 `#94119` 链在开火动作里。
- 卡在哪：`SousMobile` 的字符串是否**字面上就是模型挂点名**（如 `FX_Stress_01`），还是逻辑别名。
- 为什么没测出来：需要改挂点看开火点位置/特效是否移动——动态特效，静态图不好判断。
- 建议：克隆 `#94119`，把 `SousMobile` 改成 T-34 也在用的 `FX_Stress_01`（或别的挂点名）→ 看开火点是否移动/消失；或 `MaxDuration 3.0→0.2` → 特效是否被提前掐掉。

### 04 · 移动/感知（2）

**7) `TModernWarfareVisibilityRollRuleDescriptor`**
- 已知：全局唯一 `#59026`，12 个 Float32，被 27 条规则全部引用。字段如 `Time1ForAlreadyIdentifyModifier`=10（2=20、3=30）、`IdentifyAgainLessThanTime1Modifier`=0.3（2=0.2、3=0.1）…… 含义来自字段名 + Toolkit 片段。
- 卡在哪：Time 系列与各 modifier 的**确切公式/作用顺序**。
- 为什么没测出来：需实战对比"目标在 1/3 与 2/3 有效距离处被识别的耗时"，属动态观察。
- 建议（P0）：复制 T-34 → 克隆 rule + 本描述符 → `ShortDistanceModifier 1.0→0.0`：近距加成应消失；或 `MovingTargetModifier 0.05→0.5`：行驶车辆应更快被识别。

**8) `TModernWarfareDistanceMultiplierRollRuleDescriptor`**
- 已知：全局唯一 `#59027`，6 个"距离→概率倍率"参数（近端 4×、远端 1×、指数 3；移动时有同值一组）。被 27 条规则共享。
- 卡在哪：Toolkit 只列出 `DistanceMultiplierRule` 引用，没给公式；字段含义按名推断。
- 为什么没测出来：同上，需实战识别耗时。
- 建议：克隆 rule 与描述符 → `MultiplierAtMinRange 4.0→1.0`（近距优势应消失）或 `ProbabilityExponent 3.0→1.0`（曲线由陡变直）→ 在 3 个距离测识别耗时。

### 05 · 身份/牌组/逻辑（6）

**9) `TFlagsModuleDescriptor`**
- 已知：20 套 `InitialFlagSet` 整数模板；12 套供 2204 个地面单位，7 套供 388 条 `TUniteDescriptor`，1 套 Barycentre。T-34 直挂 `#20917`（同套共 626 单位）。基础 8 个 `[24,43,10,22,41,50,53,57]` 出现在全部 12 套。
- 卡在哪：**每个 flag id 的语义**（只从外部资料确认 57、109 的用途）。
- 为什么没测出来：需要删/加 flag 后看规则行为（反舰弹拦截资格、目标分类等），属战斗动态/规则判定。
- 建议（E1/E2）：克隆 `#20917` → 删 57 → 看 T-34 是否仍被反舰弹拦截资格选中（57 在 `DA2C70` 被要求）；再试删 55（T-34 基础之外的 extra）或给地面单位加 109。

**10) `TLinkTeamModuleDescriptor`**
- 已知：3 个实例各只有 1 个 `ControllerName`：`LinkTeamController`（2204 地面 + 383 个 TUniteDescriptor）、`FireLinkTeamController`（8 个）、`SmokeLinkTeamController`（14 个）。编队/链式编组的无参占位。
- 卡在哪：具体行为（链式齐射？烟雾链？）未验证。
- 为什么没测出来：需删槽/换 controller 后实战看编组行为。
- 建议：克隆 T-34 → 把 LinkTeam 的 `ControllerName` 改为 `FireLinkTeamController`（库内已有 8 个用户）或直接删槽 → 看齐射/编组是否报错或改变。

**11) `TTargetCoordinatorModuleDescriptor`**
- 已知：全库唯一 `#34412`，仅 `ControllerName="TargetCoordinatorController"` 一个属性；2204 个地面单位全部有，再加 23 个 FOB 型 `TUniteDescriptor`，无一缺席。
- 卡在哪：无任何配置字段，"目标协调"到底做什么。
- 为什么没测出来：只能删槽进战斗看目标选择是否失效/崩溃（全勤数据暗示核心）。
- 建议：从克隆 T-34 的模块表删掉该槽 → 进战斗看攻击/目标选择是否出问题；或给 FOB 补上 `#20861` 看有无可见变化（预期没有）。

**12) `TSelectionModuleDescriptor`**
- 已知：唯一 `#34432`：`IsSelectable=True`、`IsHighlightable=True`、`ControllerName="SelectionController"`。选择器 `#20882` 共用给 4454 条模块槽（2204 地面 + 2250 TUniteDescriptor）。
- 卡在哪：两个 bool 是否真的控制"点选"与"悬停高亮"。
- 为什么没测出来：需要克隆后设 False，在战斗里看悬停框/能否点选。
- 建议：克隆 T-34 与 `#20882` + `#34432` → 设 `IsHighlightable=False`，看悬停框/高亮是否消失而点击选中仍可；再设 `IsSelectable=False`。

**13) `TDebugModuleDescriptor`**
- 已知：唯一 `#20881`。除 `ControllerName="DebugController"`、`_ShortDatabaseName` 外，只有 `Modules`：4 个模块槽名字符串 `["Damage","Position","Scanner","Visibility"]`。2204 地面 + 23 FOB 直挂。
- 卡在哪：是否只影响调试信息（推测）。
- 为什么没测出来：需改 `Modules` 清单 / 删槽进战斗看调试行增减。
- 建议：克隆 `#20881` → `Modules` 改 `["Damage"]` 或追加 `"WeaponManager"` → 进战斗看调试信息行；或删 Debug 槽（风险低）。

**14) `TIAStratModuleDescriptor`**
- 已知：78 个实例，各被 78 个 selector 的 `Default` 1:1 引用，覆盖 2204 地面单位的 `IAStratModule` 槽。T-34：selector `#21184`（InitStage=2）→ `#34723`：`InitStage 2`、`ComportementIAStrat` / `TypeForPoolSelection` 都是封闭枚举（16 / 61 种）、`Fuite_IAStrat`=−26.0。给单位分配 AI 行为、类型池、逃跑阈值。
- 卡在哪：各枚举值/阈值对应的实际 AI 行为。
- 为什么没测出来：纯 AI 行为，要进遭遇战观察。
- 建议（E1/E2）：克隆 `#21184` + `#34723` → `ComportementIAStrat 3→7`（或 `TypeForPoolSelection 21→16`）进遭遇战看 AI 是否更主动/换兵种池；或 `Fuite_IAStrat −26→0` 看撤退判定。

### 06 · 运输/残骸/杂项（3）

**15) `TGhostManagerDescriptor`**（置信度：不确定）
- 已知：唯一 `#47334`，只有 `ControllerName`、`_ShortDatabaseName` 两个纯标识字段，**没有任何可调数值**；唯一入边来自 1 个条件过滤器（`ParamId 11 == 2`）。
- 卡在哪：名字暗示"幽灵管理器"，但 NDF 里看不出职责：战场未侦察占位？军械库幽灵预览？其它？
- 为什么没测出来：需制造条件冲突或加旁路后看军械库/战场表现。
- 建议（E5/E6）：复制 T-34 → 克隆 filter `#34428` → Condition `ParamValue 2→1`（复制整条 filter 重指）→ 若 11=1 是"实际战场"分支，它会与 Cadavre 同时命中 → 看是否并存/谁生效/异常；或给没有 GhostManager 的单位手加 `Default→#47334` 的条件旁路版。

**16) `TCapturableModuleDescriptor`**
- 已知：`#34816`（`CapturableController`，半径 52000≈700 m）经 selector `#21279` 覆盖 **92 个单位，与 Supply 的 92 个完全同一集合**（69 辆补给 + 23 FOB）；名字+`RadiusCapture` 表明"可被占领/交互"。
- 卡在哪：占领的语义与半径是否真的是 700m；常规补给车外的占领行为。
- 为什么没测出来：需实战派步兵靠近看提示/动作。
- 建议（E20/E21）：复制 `Unit_Alvis_Stalwart` → 克隆 `#34816` → `RadiusCapture 52000→13000`（≈175m）→ 派步兵靠近，看可占领提示/动作是否只在约 175m 内出现；或删 Capturable 表项看是否再也无法被占领。

**17) `TTurretSkeletonModuleDescriptor`**
- 已知：130 个实例**直挂** 130 个 `TUniteAuSolDescriptor.Modules["TurretSkeleton"]`；结构极短（主要是 `MeshDescriptor`，文件名与本单位主模型同名）；覆盖防空/支援/舰艇/侦察等。
- 卡在哪：它到底驱动什么（可动炮塔/发射架/雷达的骨架网格？转动/抬升/动画？）。
- 为什么没测出来：需要删槽/换 mesh 后开火并看发射架是否转动/抬升——动态。
- 建议（E22/E23）：复制 `Unit_2K12_Kub` → 删 `Modules["TurretSkeleton"]`（保留双轴炮塔/导弹链）→ 开火并看发射架是否不再抬升/转动或模型异常；或克隆 `#20899` 把 `MeshDescriptor` 从 `#34448`（Kub）换成 Strela-10 的 `#34608` → 看动画错位/失效。

---

## 为什么没对它们跑自动化实验（如实）

- 本轮可用的写回工具是 **同尺寸标量补丁**（Int32 / UInt32 / Float32 / Bool…），不能克隆对象、改引用、删模块槽、改 List；上面 17 个类的实验绝大多数要 **克隆 + 改引用 / 删槽 / 改列表**，或要 **进战斗触发条件看动态行为**（暴击、AI、占领、识别耗时）。
- 我们验证过的工具链：EXP-01（`ProductionYear 1969→1986` 卡面生效）、EXP-02（`TMissileCarriageWeaponInfo.Count 6→5` 模型导弹少一枚；=2 时游戏崩）。写回/还原流程见 `EXPERIMENT_LOG.md`。
- **留给你**：上面按"建议"做即可；不需要重新做静态分析——六份文档 + `00-overview.md` 已经写好了已知部分。
