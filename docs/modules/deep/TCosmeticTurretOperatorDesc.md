# TCosmeticTurretOperatorDesc — 外观炮塔操作符表（cosmetic turret operator）

> **状态**：`needs_test`（深度静态分析 2026-12-21；全部 tests `not_run`） · **置信度**：确定（数据层） · **106 实例**（id 58992–77397）
> 作者：deep-cosmetic-turret · 数据源：`data/ndf/everything.ndfbin` 只读全量重算 + `data/reports/schema_reference.json`

## 0. 一句话

`TDepictionTemplate.Operators` 里的**纯外观双轴炮塔算子**：它把一座炮塔的**方位骨骼**（`ZAxisNode`，yaw）和**俯仰骨骼**（`YAxisNode`，pitch）绑到模型上，并给出外观限位（`MinY/MaxYAngle`、可选的 `MinZ/MaxZAngle`）。它**不是玩法炮塔**：没有挂载、伤害、转速、待机扫视、武器管理器入口，只有 9 个标量属性、**0 个 ObjectReference**；玩法侧 `TTurretTwoAxisDescriptor.Tag` 用**字符串**（== `OperatorId`）找到它。

- 106 个对象，**1,876 次引用** → **1,267 个 TDepictionTemplate** → **1,266 个单位**（+1 个无主模板 `#114918`）。
- 1,267 / 5,175 个模板（24.5%）；1,876 / 14,168 个 Operators 项（13.2%）；106 / 196 个 operator 对象（54.1%）。
- 与 1,874 座 `TTurretTwoAxisDescriptor`：**1,873 座**按 `Tag == OperatorId` 对到本类；**1 座**（`#55676`，AH-1 Cobra Sidewinder）对到 `TCosmeticHingeOperatorDesc #74641`。
- 外观限位与玩法数值**全库逐条相等**（0 反例）：MaxY 1873/1873；MinY 1698 对相等 + 175 对同时缺省；受限弧 Z 364/364。
- **共享极重**：`#59082` 被 479 个模板、`#58993` 被 409 个模板引用。改前必须克隆。

## 1. 它做什么 / 引擎何时用它

1. 单位 → `Modules['ApparenceModel']` → `TApparenceModelModuleDescriptor.Depiction` → `TTimelyReceiverFactoryCarrier.DepictionTemplate` → `TDepictionTemplate.Operators[i]` → 本类对象。
2. `TDepictionTemplate.Selector` 选中某一档 LOD/状态；`Operators` 里的对象由引擎实例化。对炮塔这一类，`ZAxisNode` 是水平旋转骨骼，`YAxisNode` 是俯仰骨骼；`MinZAngle/MaxZAngle` 是**水平每侧半弧**，`MinYAngle/MaxYAngle` 是俯仰上下限。
3. 玩法侧 `TWeaponManagerModuleDescriptor.TurretDescriptorList[i]` 的 `TTurretTwoAxisDescriptor.Tag` 与本对象 `OperatorId` **字符串比对**（不是指针）。全库 1,873/1,874 座双轴炮塔如此；`TTurretTwoAxisDescriptor` 同时存 `AngleRotationMax / AngleRotationMinPitch / AngleRotationMaxPitch / VitesseRotation / NbFX / MountedWeaponDescriptorList / UnitIdleManagerDescriptor`——本类一个都没有。
4. `TDepictionDescriptor.DisabledOperators` 可以用 `tourelleN` / `tourelleNaxe` 这对名字（= 本对象的 `ZAxisPhysicalPropertyName` / `YAxisPhysicalPropertyName`）在低 LOD 禁用炮塔算子：130 个模板、268 个描述符、580 条，总是成对。
5. 它不引用任何 NDF 对象；`ZAxisNode/YAxisNode` 指向**模型骨架中的节点名字符串**（骨架在 spk 资源，NDF 里查不到），`Z/YAxisPhysicalPropertyName` 是**物理属性名字符串**（NDF 里没有消费者指针）。

## 2. 全量实例图景

### 2.1 填充与取值

| 属性 | 类型 | 对象填充 | 说明 |
|---|---|---:|---|
| `OperatorId` | TableString | 106/106 | 14 值 `tourelle1..tourelle14`；模板内无重复 |
| `ZAxisNode` | TableString | 106/106 | `Tourelle_01..Tourelle_14`（2 位补零） |
| `YAxisNode` | TableString | 106/106 | `Axe_Canon_01..Axe_Canon_14` |
| `ZAxisPhysicalPropertyName` | TableString | 106/106 | == `OperatorId`（`tourelleN`） |
| `YAxisPhysicalPropertyName` | TableString | 106/106 | == `OperatorId+"axe"`（`tourelleNaxe`，无下划线） |
| `MaxYAngle` | Float32 | 106/106 | 弧度；== `AngleRotationMaxPitch` |
| `MinYAngle` | Float32 | 98/106 | 负弧度；8 个对象（175 次引用）缺省 = 0 |
| `MaxZAngle` | Float32 | 84/106 | 正半弧（rad）；== `AngleRotationMax/2` |
| `MinZAngle` | Float32 | 84/106 | 负半弧；== `−AngleRotationMax/2`；与 MaxZ 成对 |

属性集合恰好是声明的 9 个（无额外/未用属性）。**度数换算**：`rad = deg × π/180`；`25° = 0.4363323`、`45° = 0.7853982`、`75° = 1.308997`、`90° = 1.570796`、`−10° = −0.1745329`。Z 字段是**半弧**不是总弧：180° 总弧 → ±90°=±1.5707963，315° → ±157.5°=±2.748894；360° → Z 字段**不写**。

### 2.2 分布

**OperatorId**（对象数 / 按 1,876 次引用加权）：
`tourelle1 29/1258`、`tourelle2 22/485`、`tourelle3 15/59`、`tourelle4 11/23`、`tourelle5 9/19`、`tourelle6 6/13`、`tourelle7 3/7`、`tourelle8 3/4`、`tourelle9 2/2`、`tourelle10 2/2`、`tourelle11..14` 各 `1/1`。

**MaxYAngle**（对象数 / 引用数；全部为正）：
45° `20/735`、75° `56/541`、25° `4/504`、10° `3/62`、90° `19/29`、30° `1/2`、80° `1/1`、85° `1/1`、89° `1/1`。

**MinYAngle**（对象数 / 引用数）：
−10° `88/1598`、−75° `3/63`、−30° `2/30`、−45° `3/6`、−20° `1/3`、−5° `1/1`、缺省 `8/175`。

**MaxZAngle（= −MinZAngle）**（对象数 / 引用数）：
157.5° `20/69`、90° `17/86`、45° `7/20`、60° `7/9`、7.5° `5/54`、22.5° `5/8`、100° `4/4`、110° `3/63`、40° `3/34`、170° `3/3`、2.5° `2/3`、30° `2/6`、120° `2/2`、135° `2/2`、15° `1/1`、172.5° `1/1`；缺省 `22/1511`。

- 106 个对象的完整签名（5 个字符串 + 4 个角度）**互不相同**；仅角度组合有 44 种。
- 最常见角度档：`(−10°, 75°, ±157.5°)` 12 个对象；`(−10°, 75°, ±90°)` 9；`(−10°, 75°, 无)` 6；`(−10°, 90°, ±157.5°)` 6；`(−10°, 75°, ±60°)` 5。
- 22 个无 Z 限位的对象 = **全周 360°**（1511 引用 = 1509 座 360° 双轴 + 2 个驳船引用）。

### 2.3 模板 / 单位 / 共享

| 口径 | 数值 |
|---|---|
| 引用总数（入边） | **1,876**，全部来自 `TDepictionTemplate.Operators`；无其它类/字段 |
| 不同模板 | **1,267**；1,266 个是单位主外观模板（1 单位 1 模板），1 个无主 `#114918` |
| 不同单位 | **1,266**（2,204 中的 57.4%）；Category 2:405 / 3:404 / 1:276 / 5:159 / 6:22；Factory 8:368 / 13:323 / 9:231 / 10:131 / 11:95 / 3:75 / 12:40 / 7:3 |
| 模板的炮塔算子数 | 1:787、2:425、3:32、4:4、5:6、6:6、7:3、8:2、10:1、14:1；最多 **Unit_Najin #55407=14**、Unit_Sovremenny #55506=10、Type_053HT_Jianghu_III #55551=8、Type_051_Luda #55539=8 |
| 对象被引用次数 | 1 次:48 个；2:19、3:11、4:6、5:2、6:3、8:2、11/12/16/19/22(×2)/27/34/44/57/80/221/236/409/479 各 1；**58/106 共享** |
| 引用位置 | Operators[1] 1,237、[2] 480、[3] 57、[4] 28、[5] 23、[6] 19、[7] 13、[8] 7、[9] 4、[10] 2、[11] 2、[12]–[15] 各 1；**1,267/1,267 个模板的 Operators[0] 都是 TCosmeticSetToPoseOperatorDesc**（按 `OperatorId` 找，不按下标） |

**共享 Top**：`#59082` 479（tourelle1，T-34 主炮 −10°..25°）、`#58993` 409（tourelle2，T-34 副炮 −10°..45°）、`#59040` 236（tourelle1，2K12/OSA 系 −10°..45°）、`#59059` 221（Tunguska/Strela −10°..75°）、`#58992` 80（SPH 系，缺 MinY、MaxY75）、`#74559` 57（AH-1/Cobra 系，−75°..10°、±110°）、`#59755` 44、`#59114` 34、`#74606` 27、`#59959`/`#73860` 22、`#60294` 19、`#59856` 16。

**其中 2 个例外单位**：`Unit_Barge_OTAN #20259`（tpl `#55253`）与 `Unit_Barge_PACT #20260`（tpl `#55257`）也引用 `#59082`，但整个单位**没有 WeaponManager**（不是正常炮塔）。**1 个孤立模板** `#114918`（carrier `#114917` 无入边；`TWreckageAndLodSelector` 却只有 high `#114919`），引用 `#74559`。另外 1,266 个含本类模板中 `Unit_MI24_Hind #20417` 是唯一 `TDebugDepictionSelector #18562` 主模板（`#56177`，仅 high）。

## 3. 字段速查（`key_fields` 完整版见 JSON）

| 字段 | 含义 / 典型 | 改法 / 坑 |
|---|---|---|
| `OperatorId` | 字符串 ID；必须 == `TTurretTwoAxisDescriptor.Tag`。14 值 `tourelle1..14` | 改它要同步 Tag / TagIndex / Z/YAxisNode / 两 Phys 名；只改外观限位时别动 |
| `ZAxisNode` | 方位（yaw）骨骼；`Tourelle_01..14` | 写模型骨架真实节点名；写错预期不转；不要填 `OperatorId` 或 `Canon_01` |
| `YAxisNode` | 俯仰（pitch）骨骼；`Axe_Canon_01..14` | 通常为 Z 子节点：`Tourelle_01→Axe_Canon_01→Canon_01`；枢轴在炮耳 |
| `ZAxisPhysicalPropertyName` | == `OperatorId`（`tourelleN`） | 参与 `DisabledOperators`（低 LOD 禁用）名字对；改 OperatorId 时同步 |
| `YAxisPhysicalPropertyName` | == `OperatorId+"axe"`（`tourelleNaxe`） | 总与 Z 名成对；没有下划线；改 OperatorId 时同步 |
| `MaxYAngle` | 仰角上限（rad）；== `AngleRotationMaxPitch` 1873/1873；对象数 45°20/75°56/90°19/25°4/10°3/… | `角度×π/180`；与玩法 `AngleRotationMaxPitch` 同步，不能小于 MinY；全库无 0 值 |
| `MinYAngle` | 俯角（负 rad）；== `AngleRotationMinPitch`；缺省=0（8 对象/175 引用缺省） | 要“无俯角”就**省略**属性；−10°=−0.1745329；同步玩法 |
| `MaxZAngle` | 水平正半弧（rad）；== `AngleRotationMax/2`（364/364）；360° 时缺省（22 对象/1511 引用） | 不写总弧；180°→±90°；360°→两字段都不写；无 base 字段 |
| `MinZAngle` | 水平负半弧（rad）；== `−AngleRotationMax/2`；总与 MaxZ 成对 | 一负一正、绝对值相等；不要 0、不要只写一边 |

## 4. 关系与对账

### 4.1 引用图

- **出边：0**（无 ObjectReference）。字符串目标 = 模型骨架节点 / 物理属性名，不在 NDF 引用图中。
- **入边：唯一类 `TDepictionTemplate.Operators`，1,876 条 / 1,267 模板 / 1,266 单位**。无其它类、无其它字段。
- 共享分布：见 §2.3；`#59082`（479）、`#58993`（409）是 T-34 用的两件，不能原地改。

### 4.2 与 `TTurretTwoAxisDescriptor`（1,874 双轴）——字符串绑定 + 完全同值

- **1,873/1,874** 座双轴的 `Tag == OperatorId`；**1 例外** `#55676`（Unit_AH1_Cobra_Sidewinder `#20305`，Tag=`tourelle1`）→ `TCosmeticHingeOperatorDesc #74641`（`OperatedBone=Tourelle_01`）。
  - 更正：`TTurretTwoAxisDescriptor` 深档把这条写成 `#74643` 是笔误；`#74643`（tourelle3）对的是同机 `TTurretUnitDescriptor #55677`。同模板的 `#74642`（tourelle1axe）也是铰链。
- **角度核对（1873 个本类配对，0 失配）**
  - `MaxYAngle == AngleRotationMaxPitch`：**1873/1873**。
  - `MinYAngle == AngleRotationMinPitch`：**1698 对相等 + 175 对同时缺省**（=1873）。
  - 水平：**364 个受限双轴炮塔**的 `MinZAngle/MaxZAngle == ∓/±AngleRotationMax/2`（364/364；对称 364/364；0 反例）；**1,509 个 360°** 炮塔的本类对象**无 Z 字段**。1 座铰链例外（220°）无角度字段。
- **余额**：1,876 次本类引用 = **1,873 双轴匹配 + 2 个驳船 + 1 个孤立模板**。
- 单位构成（2,204 中，与本类有关）：`1200`=本类+双轴；`64`=本类+双轴+固定；`2`=只有本类（驳船）。另有 `356` 个单位只有固定炮塔、无本类；`1` 个（AH-1 Cobra Sidewinder `#20305`）双轴+固定、无本类（全铰链）。
- 1,267 个模板里：1,266 TWreckageAndLodSelector（其中 1,265 个单位主模板 + 1 孤立 `#114918`）+ 1 个 TDebugDepictionSelector（`Unit_MI24_Hind #20417` → `#56177`，仅 high）。

### 4.3 与 130 个 `TTurretSkeletonModuleDescriptor` 单位 / 250 个炮塔描述符

- **130 TS 单位**：129 个模板含本类，**244 次引用 = 244 个 TTurretTwoAxisDescriptor**（0 剩余），**63 个不同本类对象**。
- 唯一例外：`Unit_BOV_Raketas #18777`（TurretSkeleton + 2×TTurretUnitDescriptor，**无本类**）。
- 这 130 单位的 **250 个炮塔描述符 = 244 TTurretTwoAxisDescriptor + 6 TTurretUnitDescriptor**（固定炮座分布在 5 个单位）。**6 个固定炮座不由本类驱动**。
- 全库 `TTurretUnitDescriptor` 807 个（421 单位）：**806/807** 的 `Tag` 在单位主外观模板找不到同名 `OperatorId`；仅 `#55677`→铰链 `#74643`。64 个“双轴+固定”单位的本类只对应它们的双轴炮塔。
- `TTurretSkeletonModuleDescriptor` 与本类**没有引用边**，只是同单位共现（例：2K12 Kub `#18634` 有 TS `#20899` + 本类 `#59040`）。

### 4.4 不要误认的“同词表”

- **`TTurretBombardierDescriptor`**（94 个，Tag `tourelle2`90/`tourelle3`3/`tourelle1`1）：与所属单位模板的 `OperatorId` **0/94 匹配**（例：`Unit_A37B_ROK #20558` 的 `#56851` Tag=tourelle1，模板 `#56850` 只有机翼铰链 `#77130–#77158`，没有本类）。只是共用 `tourelleN` 命名，不是本类的消费者。
- **`TDepictionMissileSelector.PhysicalProperty`**：54 个值形如 `tourelle1_missile_1..6`、`tourelle2_missile_1..30`、`tourelle3_missile_1..16`；与本类的 `tourelleN`/`tourelleNaxe` 同词根、不同字符串，没有直接引用。
- **`TDepictionDescriptor.DisabledOperators`**：123,045 条中 580 条正好是 6 个本类名字（`tourelle1`/`tourelle1axe` 各 158、`tourelle2`/`tourelle2axe` 各 92、`tourelle3`/`tourelle3axe` 各 40），268 个描述符 / 130 个模板（low 130、wreckedlow 128、mid 5、wreckedmid 5 描述符）；130 模板中 **122 个自身含本类**。这些是**禁用键**，不是对象引用；T-34 的 6 个 LOD 描述符 **0 命中**。

## 5. 典型样本

### 5.1 T-34-85M（`Unit_T34_85M #19914`）完整链

```text
Unit_T34_85M #19914
 ├─ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #28611
 │    → Depiction → TTimelyReceiverFactoryCarrier #41578
 │    → DepictionTemplate → TDepictionTemplate #53658
 │         Operators[0] #58991 SetToPose
 │         Operators[1] #59082 TCosmeticTurretOperatorDesc  tourelle1  (479 个模板共享)
 │         Operators[2] #58993 TCosmeticTurretOperatorDesc  tourelle2  (409 个模板共享)
 │         … #59334 StateDBWriter, #59083 ChassisPorting, #59042 CaterpillarTrack,
 │           #58997 MovementFX, #59203 MovementSound（共 8 个）
 ├─ Modules['WeaponManager'] → selector #28612 → Default #41579
 │    TurretDescriptorList = [#53659, #53660]
 │      #53659 tourelle1/TagIndex 1: 360°, −10°..25°, 30°/s, NbFX1, 2 挂载
 │      #53660 tourelle2/TagIndex 2: 360°, −10°..45°, 150°/s, NbFX1, 1 挂载
 └─ （无 TTurretSkeletonModuleDescriptor；无固定炮塔）
```

| | `#59082` | `#58993` |
|---|---|---|
| OperatorId | `tourelle1` | `tourelle2` |
| ZAxisNode / YAxisNode | `Tourelle_01` / `Axe_Canon_01` | `Tourelle_02` / `Axe_Canon_02` |
| Z / Y PhysicalPropertyName | `tourelle1` / `tourelle1axe` | `tourelle2` / `tourelle2axe` |
| MinYAngle / MaxYAngle | −0.1745329201 (−10°) / 0.4363323152 (25°) | −0.1745329201 (−10°) / 0.7853981853 (45°) |
| Z 字段 | 无（360°） | 无（360°） |
| 对应玩法炮塔 | `#53659`（TagIndex 1，2 挂载） | `#53660`（TagIndex 2，1 挂载） |
| 被多少模板引用 | **479** | **409** |

两对角度逐项相等（MinY=−10°、MaxY、360°）；T-34 的 6 个 LOD 描述符（`#70657–#70662`）都没有禁用 `tourelle*`，低 LOD 照常跑炮塔算子。

### 5.2 其他锚点

- **2K12 Kub** `#18634` → 主模板 `#47363` → `Operators[1] #59040`（tourelle1，−10°..45°，无 Z，236 模板共享）；`TTurretTwoAxisDescriptor #47364` Tag=tourelle1/TagIndex=1。同单位 `TTurretSkeletonModuleDescriptor #20899 → mesh #34448`；两者无引用边。
- **共享大户**：`#59040`（2K12/OSA 系 236）、`#59059`（Tunguska/Strela 221）、`#58992`（SPH 80）、`#74559`（AH-1/Cobra 57，−75°..10°、±110°）。
- **多炮塔**：`Unit_Najin #55407` 模板含 14 个本类；`Unit_Sovremenny #55506` 10 个。
- **例外**：`Unit_Barge_OTAN #20259` / `Unit_Barge_PACT #20260`（无 WeaponManager，仅外观）；孤立模板 `#114918`；`Unit_MI24_Hind #20417`（TDebug 主模板）；`Unit_AH1_Cobra_Sidewinder #20305`（全铰链）。

## 6. 怎么用 / 怎么改

1. **入口**：`/unit` 按 `单位 → ApparenceModel → Depiction → carrier → DepictionTemplate → Operators[i]` 下钻；或 `core/ndf_explore.py object TDepictionTemplate` 拿 ID。看 T-34 的 `#53658` 最快。
2. **看配对**：`WeaponManager → TModuleSelector.Default → TurretDescriptorList[i] → TTurretTwoAxisDescriptor`，用 `Tag == OperatorId` 对（不是引用，指针里找不到）。T-34 `#28612→#41579→[#53659,#53660]` ↔ `[#59082,#58993]`。
3. **只改外观限位**：先**克隆**本对象（共享 58/106，Top 479/409），改 `MaxYAngle`/`MinYAngle` 或成对 `MinZAngle/MaxZAngle`，把 `TDepictionTemplate.Operators[i]` 改指克隆体。若同时改玩法限制，克隆并改 `TTurretTwoAxisDescriptor` 的 `AngleRotationMaxPitch` / `AngleRotationMinPitch` / `AngleRotationMax`，保持等值（正常原版状态 0 反例）。
4. **换模型骨骼**：`ZAxisNode/YAxisNode` 必须等于 FBX 骨架节点名。照同结构原版抄：`Tourelle_01 → Axe_Canon_01 → Canon_01`；水平轴心在炮塔环、俯仰轴心在炮耳；检查 FBX 根节点/局部基底（社区 `tank_model_creation.md §4`、`model.md`）。同时改整组：`OperatorId ↔ Tag ↔ TagIndex ↔ ZAxisNode ↔ YAxisNode ↔ Z/YAxisPhysicalPropertyName`；若有 `DisabledOperators` 旧名，成对更新（tourelle1..3 才有）。
5. **新增炮塔**：克隆一对「TTurretTwoAxisDescriptor + 本类」，新 object 新 OperatorId；把炮塔挂进 `TWeaponManagerModuleDescriptor.TurretDescriptorList`，把本类追加进模板 `Operators`（保留 `[0]` SetToPose）。不要只加本类：正常单位有本类就有对应双轴炮塔（原版仅 2 个驳船是无 WeaponManager 的异常）。
6. **校验**：模板内 OperatorId 不重复、Tag 同名；`MaxYAngle==AngleRotationMaxPitch`、`MinYAngle==AngleRotationMinPitch`（含同缺省）、`|Z| == AngleRotationMax/2`（360° 则都缺省）；克隆引用已接到模板；没有误留旧对象。`core/unit_editor.py check` 只覆盖导入模块，外观链对象要在 `/unit` 或 NDF 校验脚本里查。

## 7. 主要坑（完整 15 条见 JSON）

- **共享重**：`#59082` 479、`#58993` 409、`#59040` 236、`#59059` 221——先 clone 再改，只改 `Operators` 指针。
- **是字符串不是引用**：`Tag == OperatorId`；改一边必须同步另一边，且 `TagIndex`、Z/YAxisNode、Z/YPhysName 都与数字 N 对齐。
- **两套角度同改**：1873/1873 与 364/364 的等值是硬规律；只改一边是测试，不是正常拼装。
- **弧度 / 半弧**：Z 不是总弧；360° 时不要写 ±π，直接省略两字段；全库无 Z=0。
- **缺省=0**：MinYAngle 缺省 8 对象/175 引用；要无俯角就省略，别填 0。
- **骨骼名容易错**：`Tourelle_01` / `Axe_Canon_01`（大小写、下划线、两位补零）；不是 `OperatorId`，也不是 `Canon_01`；FBX 基底错误可致竖翻/横摆。
- **物理属性名拼写**：`tourelleN` 与 `tourelleNaxe`；`DisabledOperators` 用它们成对禁用（122 模板）；T-34 没禁，别盲抄别人的 LOD 禁用表。
- **运算符位置**：`Operators[0]` 恒为 SetToPose；按 `OperatorId` 找，不按下标。
- **不要只加本类**：没有 TTurretTwoAxisDescriptor 就是“孤魂”（2 驳船 + 孤立模板 `#114918`）；固定炮座 806/807 不绑本类；Bombardier 94 个 tag 0 匹配。
- **铰链例外**：`#55676` → `TCosmeticHingeOperatorDesc #74641`（不是 `#74643`：后者是固定炮座 `#55677` 的铰链）；找不到本类时先查铰链。
- **特例**：`Unit_MI24_Hind #20417` 是唯一 TDebugDepictionSelector 主模板（`#56177`，仅 high）。
- **不是玩法**：无转速/弧心/待机扫视/挂载/NbFX；不要在这里改射速或备弹。

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| ID | 改法（一次只动一处） | 预期 / 判据 |
|---|---|---|
| **CTO-T1** | 克隆 T-34 `#59082`，`MaxYAngle` 25°→10°，保留 `#53659.AngleRotationMaxPitch`=25°，模板引用换克隆 | 玩法仍允许/开火 25°；炮管外观止于 10° → 证明外观限位可独立于玩法；记录弹道与炮口 FX 是否脱节 |
| **CTO-T2** | 只改 `#53659.AngleRotationMaxPitch` 25°→10°，保留 `#59082` MaxY=25° | 玩法只瞄 10°、视觉也随之 ≤10° → 验证视觉跟随实际瞄准，不能反向放大 |
| **CTO-T3** | 克隆 `#59082` 把 `OperatorId` 改 `tourelleX`（Tag 仍 `tourelle1`）；第二组再把 `#53659.Tag` 也改 `tourelleX` | 第一组炮塔不转但照常开火；第二组恢复 → 验证字符串绑定 |
| **CTO-T4** | 克隆 `#59082` 加 `MinZAngle=-0.5235988` / `MaxZAngle=+0.5235988`（±30°），保留玩法 360° | 视觉只在 ±30° 内转，玩法仍全周 → 验证 per-side bound 与总弧区别 |
| **CTO-T5** | 克隆 `#59082`，Z/Y PhysName 改为 `tourelle1z`/`tourelle1ya`（不匹配任何 DisabledOperators），余不动 | 若照常转 → 名字非旋转必需；若坏 → 引擎按名字取轴值，需同步 |
| **CTO-T6** | 取 `#47725`（low `#59769`、wreckedlow `#59772` 禁 `tourelle1`+`tourelle1axe`），克隆 low 描述符删这两条禁词 | 原版 low 不转；删后 low 恢复转 → 证明 DisabledOperators 按物理属性名禁用；若仍不转则 low 网格无骨骼 |
| **CTO-T7** | 克隆 `#59082`，分别把 ZAxisNode/YAxisNode 改 `Tourelle_99` / `Axe_Canon_99` | 对应轴不跟手（不转/不俯仰）；玩法照常；记录有无模型异常/崩溃 |
| **CTO-T8** | 选 `AngleRotationBase≠0` 且有 Z 限位的受限双轴炮塔，仅改玩法 `AngleRotationBase`（如 0→π/2），operator 对称 Z 不动 | 看视觉可转弧中心是否随 base 偏移；本类无 base 字段 → 待确认 |

## 9. 未确认项（10 条，完整见 JSON `open_questions`）

1. `ZAxisPhysicalPropertyName` / `YAxisPhysicalPropertyName` 的精确消费者：只知等于 `tourelleN`/`tourelleNaxe`，并在 `DisabledOperators` 成对出现；NDF 无对象引用。`TDepictionMissileSelector` 用的是 `tourelleN_missile_M`（不同字符串）。
2. 轴正方向/符号（+MaxY 是上仰？+MaxZ 是哪边？）与限制是夹紧命令角还是局部角、是否 wrap——未实机。
3. `AngleRotationBase`（偏移弧心）没有外观字段；对称 Z 限位如何对应偏移弧，未知（CTO-T8）。
4. 写错骨骼名、MinY 填 0、只写一边 Z、写 ±π 的引擎行为（静默/报错/崩溃）未知。
5. 自定义非 `tourelleN` 的 OperatorId 能否匹配 Tag、与物理属性名约定是否冲突，未知。
6. 铰链例外 `#55676`→`#74641` 如何实现与玩法一致的旋转；能否用本类替换，未测。
7. 2 个无 WeaponManager 驳船引用 `#59082` / 孤立模板 `#114918` 的用途与是否真会转，未知。
8. `Unit_MI24_Hind #20417` 唯一 TDebugDepictionSelector 主模板（仅 high）的实战表现未知。
9. 94 个 `TTurretBombardierDescriptor` 的 `tourelleN` Tag 不匹配本类，其炮塔外观如何旋转（或固定）未追。
10. 122/1267 个模板低 LOD 禁用本类的真实效果；其余模板低 LOD 是否都有可转骨骼，未实机。

## 10. 来源与复核

- `data/reports/schema_reference.json → TCosmeticTurretOperatorDesc`（objects=106，9 props）与 `data/ndf/everything.ndfbin` 只读重算（core/ndf.py + core/ndf_explore.Model）。全部数字可用临时只读脚本复算：对象 106、入边 1,876、模板 1,267、单位 1,266、共享 48/58、配对 1,873+1 铰链、角度 0 失配、DisabledOperators 580/268/130。
- 旧浅层：`docs/modules/03-visual.md`（Operators 1,876/106 对象）、`docs/modules/00-overview.md`（T-34 外观链、共享常态）。
- 深档：`docs/modules/deep/TDepictionTemplate.{json,md}`、`TDepictionDescriptor.{json,md}`、`TTurretTwoAxisDescriptor.{json,md}`、`TTurretSkeletonModuleDescriptor.{json,md}`、`TTurretUnitDescriptor.{json,md}`、`TApparenceModelModuleDescriptor.md`。
- 手册/语法：`docs/UNIT_AUTHORING_GUIDE.md §3.7, §4.4–4.5`、`docs/NDF_DATA_GRAMMAR.md §1, §5`、`docs/UNIT_SCHEMA.md L331`、`docs/T34_SUSPENSION_ANALYSIS.md L19–20`。
- **社区**：`archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/mounts-loadouts.md §Cosmetic rotation`（**Visual traverse is a per-side bound... ZAxisNode and YAxisNode choose yaw/elevation bones**）；`archive/research/rd_mod-src/tank_model_creation.md §4`（Z/YAxisNode 与 Tourelle/Axe_Canon 层级、轴心、基底坑）；`archive/research/rd_mod-src/model.md L258`（ZAxisNode/YAxisNode、蒙皮与 Canon 子节点）；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md §10`（操作器与骨骼命名硬约束）；`.../XJU9_ZTZ_99A_CHI.unit.wsd L295–315`（两个本类 WSD 实例）；`.../parameters/visuals.md`（查过，无关）。
- `web_search`（2026-12-21，关键词 `"TCosmeticTurretOperatorDesc"`、`Wargame Red Dragon ZAxisNode YAxisNode TurretOperator` 等）无有效公开 schema 命中；社区依据取本仓库 archive 的 Toolkit/rd_mod 文档。
- 实验均为规格（`not_run`）：见 §8 与 JSON `tests`。
