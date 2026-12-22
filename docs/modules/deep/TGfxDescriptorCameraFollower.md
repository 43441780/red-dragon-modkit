# TGfxDescriptorCameraFollower · 图形描述符摄像机跟随（跟拍相机参数）

> 深度档案（DEEP_PLAN §2）· 2026-12-21 · 作者 `deep-camerafollower` · 状态 **needs_test** · 置信度 **推测**
> （类结构、12 个实例、2 个声明属性、27 条入边 → 8 个目标、4 个孤立件、2,565 个可达实体为本轮从 `data/ndf/everything.ndfbin` 只读重算 = 确定；运行时语义按 ResidentMario 手册 + 类名 + EXE 静态线索推断 = 推测，见 §8）
> 机器可读版：[`data/modules/deep/TGfxDescriptorCameraFollower.json`](../../../data/modules/deep/TGfxDescriptorCameraFollower.json)
> Timeline：`tree=tree-e9f89db125b1e7f9` · `task=deep-375`
> 数据：`data/ndf/everything.ndfbin`（1,578,004 B，SHA-256 `6B829A65C485346A03117F9074B1772198ACC3FC28195ABE923513B8799DC2C8`；375 类 / 126,019 对象 / 1,996 属性）+ `data/reports/schema_reference.json` + `data/orig/WarGame3.exe.orig`（只读 RTTI/字符串/xref）。未启动游戏、未改 NDF。

## 0. 一句话 / 速查

**`TGfxDescriptorCameraFollower` 是 `TPositionModuleDescriptor.CameraFollower` 指向的『跟拍相机参数』对象：12 个实例、只声明 2 个字段（`_ShortDatabaseName` + `MinAltitudeWhileMovingTowardTarget`），8 个被 27 个 Position 引用，覆盖 2,565 个实体（2,204 地面单位 + 360 导弹 + 1 个 ShowRoom 假目标），4 个孤立；它自己不引用任何对象。**

| 问题 | 本轮结论 |
|---|---|
| 它是什么 | `TPositionModuleDescriptor.CameraFollower` 指向的 Gfx 跟拍相机参数对象。ResidentMario 手册：跟拍 plane / land unit / ship / helicopter 的 camera variables。**不是**模型、动画、武器或单位飞行高度。 |
| 声明字段 | **2 个**：`_ShortDatabaseName`（TableString，12/12）、`MinAltitudeWhileMovingTowardTarget`（Float32，9/12，3225–8600 raw）。 |
| 12 实例怎么分 | **8 个被引用**（27 条入边）→ 47326×6、47377×5、47430×2、47514×3、55617×3、56836×5、108482×2、114646×1；**4 个 0 入边** → 114643 MediumTank、114644 LightVehicle、114645 MediumVehicle、114647 DeprecatedToRemoveASAP。全部 top-level。 |
| 谁引用它 | 唯一入边来源 `TPositionModuleDescriptor.CameraFollower`（PROP 586）：27 条 = 24 个 selector 的 `Default` + 2 个导弹 Position + 1 个 ShowRoom 假目标 Position。 |
| 它引用谁 | **没有**。12 个对象的所有属性值里 ObjectReference 出边 = 0（不指向模型/动画/粒子/相机实体）。 |
| 谁能到它 | 2,204 个 `TUniteAuSolDescriptor`（该类全量）+ 360 个导弹 `TUniteDescriptor` + 1 个 ShowRoom 假目标 = **2,565**。旧 `UNIT_PROPERTY_SCHEMA.md:227` 的 2565 列是『使用单位数』，本轮复核一致（不是边数）。 |
| 共享 | 8 个被引相机里 7 个被多单位共享（最大 `#47326` 6 Position / 629 家、`#47377` 5 / 422、`#47430` 2 / 372；T-34 的 `#47514` 3 / 240）；只有 `#114646` 是 1 个 ShowRoom 假目标独占。 |
| T-34 | `#19914 → Modules["Position"] → selector #21125 → Default #34664 → CameraFollower #47514 = GfxDescriptorCameraFollower_HeavyTank (4300.0)`；P11=1 覆盖 `#47498` 没有相机。 |
| 最大坑 | 共享件别原地改；克隆要连 selector/filter/Default/覆盖一起；P11=1 覆盖件缺 CameraFollower；`MinAltitude` 是 EXE-only 写不进 NDF；不要当飞行高度；4 个孤立件别当可用模板。 |

## 1. 对象图里的位置

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└─ Modules["Position"] (0-based [4] / 第 5 条) → TModuleSelector #21125 (PositionController)
     ├─ Default → TPositionModuleDescriptor #34664
     │    └─ CameraFollower → TGfxDescriptorCameraFollower #47514
     │         {_ShortDatabaseName="GfxDescriptorCameraFollower_HeavyTank",
     │          MinAltitudeWhileMovingTowardTarget=4300.0}
     └─ Selection[0] → TModuleSelectorFilter #34635
          ├─ Condition → #47302  ParamEquals_Integer(ParamId=11, ParamValue=1)
          └─ Descriptor → TPositionModuleDescriptor #47498   ← 没有 CameraFollower
```

```text
TUniteDescriptor #94153 (Missile_SAM_9M336_salvex3)
└─ Modules["Position"] → TPositionModuleDescriptor #102866   （直挂，无 selector）
     └─ CameraFollower → #108482 GfxDescriptorCameraFollower_Missile (8600.0)
          （#102866 被 328 个导弹 TUniteDescriptor 共享）
```

```text
TUniteDescriptor #115169 (FakeTargetForShowRoom)
└─ Modules["Position"] → TPositionModuleDescriptor #115170   （直挂）
     └─ CameraFollower → #114646 GfxDescriptorCameraFollower_ForShowRoom（未填 MinAltitude）
```

- 全库 27 条 `CameraFollower` 边 → 8 个相机对象；**12 个实例 − 8 个被引用 = 4 个 0 入边**。
- 入边不做二次引用：`TGfxDescriptorCameraFollower` 没有任何字段再指出去，所以它只可能是叶子（出边 0）。

## 2. 全库数据画像

### 2.1 类声明与 12 个实例

`data/reports/schema_reference.json:12249-12285` → `TGfxDescriptorCameraFollower`：`objects=12`，2 个属性。本轮用 `core/ndf.py` 只读重算 `everything.ndfbin`，逐项一致。

- 类索引 **136**（`n.classes`）；属性 id（PROP）**758** `_ShortDatabaseName`、**759** `MinAltitudeWhileMovingTowardTarget`。本类只声明这 2 个（`n.properties` 里无别条）。
- 12 个实例**全部 top=True**，**没有一个**有 `ClassNameForDebug`；类身份只靠 `_ShortDatabaseName` 和对象 id。
- 属性格 21/24 有值：12/12 + 9/12。`schema_reference` 的 samples 15210 / 15257 / 15283 是 **STRG 下标**，不是字符串：`n.strings[15210]="GfxDescriptorCameraFollower_HeavyVehicle"` 等。

| 属性 | 类型 | 填充 | 不同值 | 取值 |
|---|---|---:|---:|---|
| `_ShortDatabaseName` | TableString (PROP 758) | 12/12 | 12 | `GfxDescriptorCameraFollower_<类别>`（见 2.2） |
| `MinAltitudeWhileMovingTowardTarget` | Float32 (PROP 759) | 9/12 | 5 | 3225.0×4；4300.0×1；5375.0×1；7525.0×1；8600.0×2 |

### 2.2 12 个实例全名单 + 值矩阵

| id | `_ShortDatabaseName` | MinAlt raw | 入边 | 被哪些 Position 用 | 可达单位 |
|---:|---|---:|---:|---|---:|
| 47326 | GfxDescriptorCameraFollower_HeavyVehicle | 5375.0 | 6 | 34414, 34627, 34636, 34910, 34965, 36053（全 selector Default） | 629 |
| 47377 | GfxDescriptorCameraFollower_LightTank | 3225.0 | 5 | 34465, 34673, 34986, 43389, 43423（全 selector Default） | 422 |
| 47430 | GfxDescriptorCameraFollower_Infantry | —（未填） | 2 | 34539, 34553（全 selector Default） | 372 |
| 47514 | GfxDescriptorCameraFollower_HeavyTank | 4300.0 | 3 | 34664, 34715, 35261（全 selector Default） | 240 |
| 55617 | GfxDescriptorCameraFollower_Helicopter | 7525.0 | 3 | 43696, 43765, 43939（全 selector Default） | 262 |
| 56836 | GfxDescriptorCameraFollower_Airplane | 8600.0 | 5 | 45194, 45212, 45224, 45250, 45348（全 selector Default） | 279 |
| 108482 | GfxDescriptorCameraFollower_Missile | 8600.0 | 2 | 102866, 103418（直挂） | 360 |
| 114643 | GfxDescriptorCameraFollower_MediumTank | 3225.0 | **0** | —（孤立） | 0 |
| 114644 | GfxDescriptorCameraFollower_LightVehicle | 3225.0 | **0** | —（孤立） | 0 |
| 114645 | GfxDescriptorCameraFollower_MediumVehicle | 3225.0 | **0** | —（孤立） | 0 |
| 114646 | GfxDescriptorCameraFollower_ForShowRoom | —（未填） | 1 | 115170（直挂） | 1 |
| 114647 | GfxDescriptorCameraFollower_DeprecatedToRemoveASAP | —（未填） | **0** | —（孤立） | 0 |

- 4 个孤立件 id 连号（114643–114647 的块，其中 114646 是唯一被用的）。**114643/44/45 都填 3225（和 LightTank 同值）；114647 不填并自名 DeprecatedToRemoveASAP** —— 疑为同批添加、未接线的分类预留。
- `_ShortDatabaseName` 12 个互不相同；全部 `GfxDescriptorCameraFollower_` 前缀（**不是** schema_reference 自动说明里写的 `Descriptor_` 前缀）。

### 2.3 27 个 Position → 8 个相机（每个 Position 各有 1 条 `CameraFollower` 边；直挂 Position 的入边来自多个单位）

| 相机（类别 / MinAlt） | Position → 可达单位 | 合计 |
|---|---|---:|
| 47326 HeavyVehicle / 5375 | 34414→238、34627→182、34636→96、34910→71、34965→12、36053→30 | 629 |
| 47377 LightTank / 3225 | 34465→79、34673→281、34986→30、43389→21、43423→11 | 422 |
| 47430 Infantry / — | 34539→23、34553→349 | 372 |
| 47514 HeavyTank / 4300 | 34664→228、34715→11、35261→1 | 240 |
| 55617 Helicopter / 7525 | 43696→244、43765→2、43939→16 | 262 |
| 56836 Airplane / 8600 | 45194→63、45212→36、45224→77、45250→95、45348→8 | 279 |
| 108482 Missile / 8600 | 102866→328（直挂）、103418→32（直挂） | 360 |
| 114646 ForShowRoom / — | 115170→1（直挂） | 1 |

- **24 个 selector Default** → 24 个不同的 PositionController selector，合计 2,204 个 `TUniteAuSolDescriptor`（= 全库该类总数）；**3 个直挂** → 2 个导弹 Position（360 个 `TUniteDescriptor`）+ #115170（1 个 `TUniteDescriptor` 假目标 #115169）。`2,204 + 328 + 32 + 1 = 2,565`。
- 27 个 Position 是 61 个 `TPositionModuleDescriptor` 的子集：24 Default + 3 直挂。剩下 34 个（11 个 P11=1 覆盖 + 22 个无相机的直挂 + 1 个未用模板 #125789）都没有 `CameraFollower`（详见 TPosition 深档）。
- 24 个 Position selector **全有** P11=1 filter（公共条件 #47302）和覆盖 Position；**11 个覆盖件全部没有 CameraFollower**。⇒ 正常态（Default）所有地面单位都有跟拍相机参数；P11=1 态没有。P11=1 的上下文（Cadavre / spawned / 军械库）仍未钉死。

补充（只读旁证，`UnitMovingType` 分布，未解释编号含义）：HeavyVehicle 629 = {2:23, 3:202, 5:213, 7:71, 8:120}；LightTank 422 = {2:26, 3:87, 5:81, 7:72, 8:124, 9:32}；Infantry 372 = {1:372}；HeavyTank 240 = {3:4, 5:222, 8:14}；Helicopter 262 = {6:262}；Airplane 279 = {6:279}。**类别名不是严格车辆分类**：LightTank 相机还供 2 个海军 selector 使用（#30484→21 艘、#30520→11 艘），HeavyVehicle 覆盖 5 种 UnitMovingType。

### 2.4 入边 / 出边 / 孤立

- **入边 27 条**，唯一来源类/字段是 `TPositionModuleDescriptor.CameraFollower`（PROP 586）。按目标：47326=6、47377=5、47430=2、47514=3、55617=3、56836=5、108482=2、114646=1。
- **出边 0**：12 个对象所有属性值中 ObjectReference 计数 = 0。本类不引用任何别的东西。
- **孤立 4 个**：114643、114644、114645、114647。它们 top=True、有 `_ShortDatabaseName`，但 0 入边、0 可达单位。
- 旧浅层表：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:227` 的 `12 | 2565 | 2` 复核通过；2565 = 使用单位数（2,204 + 328 + 32 + 1），**不是**入边数。
- 新 `TPositionModuleDescriptor` 深档的 `gfx_camera_targets` 列出了 12 个目标（含 4 个孤立）与 `all_instances[].camera_follower` 的 27 个非空值；本档逐项重算一致。

### 2.5 T-34 的链（全值）

```text
Unit_T34_85M #19914 (TUniteAuSolDescriptor)
└─ Modules["Position"] (0-based [4], 第 5 条) → TModuleSelector #21125 {ControllerName=PositionController,
   Selection=[#34635], Default=#34664}
     ├─ Default #34664 (TPositionModuleDescriptor, 9 属性)
     │    ControllerName="PositionController"; InGeoDb=True; ClampInWorld=True;
     │    GfxDescriptorPorteur→#18536; Radius=780.0; AddToHexagonMap=True;
     │    PorteurMustBeVisible=True; RelativeScanningPosition=(0,0,520);
     │    CameraFollower→#47514
     └─ Selection[0] #34635 (TModuleSelectorFilter) {Condition→#47302, Descriptor→#47498}
          └─ #47498 (6 属性): ControllerName, ClampInWorld, GfxDescriptorPorteur(#18536), Radius=780.0,
             PorteurMustBeVisible=True, RelativeScanningPosition=(0,0,520)
             —— 缺 InGeoDb / AddToHexagonMap / CameraFollower

#47514 (TGfxDescriptorCameraFollower, 2 属性)
   _ShortDatabaseName   = "GfxDescriptorCameraFollower_HeavyTank"
   MinAltitudeWhileMovingTowardTarget = 4300.0
```

- `#21125` 被 228 个 `TUniteAuSolDescriptor` 引用；filter `#34635` 被 4 个 selector（#21096/#21125/#21470/#22605）共用 = 384 家。
- `#47514` 被 3 个 Position 共享：#34664（228 家，T-34 所在）、#34715（11 家）、#35261（1 家：Unit_BMP1_obr_685）= **240 家**。

## 3. 两个声明属性（含义 / 典型值 / 改法）

### 3.1 `_ShortDatabaseName`（TableString，12/12）

- **含义**：内部短名 / 识别名。12 个互不相同，全部 `GfxDescriptorCameraFollower_<类别>`。
- **典型值**：`GfxDescriptorCameraFollower_HeavyVehicle`(#47326)、`_LightTank`(#47377)、`_Infantry`(#47430)、`_HeavyTank`(#47514)、`_Helicopter`(#55617)、`_Airplane`(#56836)、`_Missile`(#108482)、`_MediumTank`(#114643)、`_LightVehicle`(#114644)、`_MediumVehicle`(#114645)、`_ForShowRoom`(#114646)、`_DeprecatedToRemoveASAP`(#114647)。
- **改法**：克隆后改成唯一的新短名（沿用 `GfxDescriptorCameraFollower_` 前缀便于识别）。它不决定相机行为，也不是本地化显示名；连接全靠对象 id（不是按字符串找）。schema_reference 自动写的『Descriptor_ 前缀』不适用于本类。

### 3.2 `MinAltitudeWhileMovingTowardTarget`（Float32，9/12）

- **含义（推测）**：跟拍相机在『朝目标移动（toward target）』时的**高度下限**。挂在 `TGfxDescriptorCameraFollower` 上、由 `Position.CameraFollower` 间接消费。**不是单位飞行高度**：单位高度在 `TPositionModuleDescriptor.LowAltitudeFlyingAltitude` / `NearGroundFlyingAltitude` 或 `MovementHandler.FlyingAltitude` / `MinimalAltitude`（26000–78000 量级）。名字里的 target 指『单位的移动目标』还是『相机跟随目标』、是相机世界 Z 还是相对被跟随单位的高度，均未测。
- **典型值**：`3225.0`×4（#47377 轻坦 + #114643/#114644/#114645 三个孤立件）、`4300.0`×1（#47514 重坦）、`5375.0`×1（#47326 重车）、`7525.0`×1（#55617 直升机）、`8600.0`×2（#56836 飞机、#108482 导弹）；未填 3（#47430 步兵、#114646 ShowRoom、#114647 已弃用）。min 3225 / max 8600。
- **换算（都未验证）**：按距离 `÷74.2857` → 43.4 / 57.9 / 72.4 / 101.3 / 115.8 m；按高度 `÷52` → 62.0 / 82.7 / 103.4 / 144.7 / 165.4 m。Toolkit 的 `values-and-ownership.md:6` 已提醒：换算只适用于使用该换算的控件，不是所有同名近名字段。**编辑时只按 raw 档位写，不要乘换算系数。**
- **改法**：先克隆相机对象与 Position 链（直接改 `#47514` 会同时动 3 个 Position / 240 家）。按原版档位改 raw（轻装甲 3225、重坦 4300、重车 5375、直升机 7525、飞机/导弹 8600）。未填 ≠ 0（NDF 稀疏实例，Unset 与 0 不同）；步兵 #47430 的缺省默认值未知，要测就显式补值做 A/B。

## 4. EXE 侧：RTTI、注册函数、EXE-only 字段

全是**只读静态**，未启动游戏、未反编译语义：

- `data/orig/WarGame3.exe.orig`（30,103,040 B，imagebase 0x400000）。
- 类名 `TGfxDescriptorCameraFollower` 字符串 **VA 0x1992104**（file 0x1591504），唯一 xref **0x96a033**（`push 0x1992104`；同分配路径 push 0xac / 0x34 / 0x96d7b0）。
- 属性名 `MinAltitudeWhileMovingTowardTarget` 字符串 **VA 0x1992124**（file 0x1591524），唯一 xref **0x96fa1b**。
- 属性名 `MinAltitude` 字符串 **VA 0x1992148**（file 0x1591548），xref **0x96fa34**（本类）与 **0x9b0cb4**（另一个类也注册同名属性，偏移 0x24）。
- **属性注册函数 0x96fa10**：`push 0x2c; push 0; push 0x1992124`（→ 0x544860，方法 0x5658a0）；`push 0x30; push 0; push 0x1992148`（同）。即本类注册 **2 个类字段**：`MinAltitudeWhileMovingTowardTarget`（偏移 +0x2c）与 `MinAltitude`（偏移 +0x30）。
- **`MinAltitude` 是 EXE-only**：`everything.ndfbin` 的 1,996 条 used-only 属性表中没有名为 `MinAltitude` 的属性（12 个实例也没有）。NDF 严格 schema 不接受，不能按普通 NDF 写入。类型疑似 Float32（与相邻字段同块），默认值/是否仍被消费未知。
- **RTTI**：`re_rtti.txt:5760` `TGfxInstanceCameraFollower` 名字串 0x1E8EA80；按 `re_rtti.py` 的 TD=name−8、COL→vtable 规则得 **vtable 0x199203c（24 个指针）**。`re_rtti.txt:5797` `TGfxDescriptorCameraFollower` 名字串 0x1E8F5A4 → **vtable 0x19920a8（14 个指针）**。相关模板类型见 `re_rtti.txt:7498-7501,7545`。
- 这两个 RTTI 名字说明运行时存在 `TGfxInstanceCameraFollower` 这种 GFx 类；本档不深挖 vtable 方法的语义。

## 5. 引用谁 / 被谁引用（结构图）

```text
[唯一来源] TPositionModuleDescriptor.CameraFollower (PROP 586)
   ├─ 24× TModuleSelector.Default ────────────────► 24 个 Position（覆盖 2,204 单位）
   ├─ 2×  TUniteDescriptor.Modules["Position"] 直挂（102866/103418）─ 360 导弹
   └─ 1×  直挂 #115170（FakeTargetForShowRoom）────────────────── 1 假目标
                    │
                    ▼ 27 条入边
      TGfxDescriptorCameraFollower × 12（8 被引用 + 4 孤立）
                    │
                    └─ 出边 0（无 ObjectReference）
```

## 6. 怎么用 / 怎么改

1. **找到它**：`Unit → Modules["Position"] → TModuleSelector → Default → TPositionModuleDescriptor → CameraFollower → TGfxDescriptorCameraFollower`。直挂对象（导弹、ShowRoom 假目标）没有 selector，直接 `Modules["Position"]` → Position。
2. **改共享 = 改全局**：`#47514` → 3 Position / 240 家；`#47326` → 6 / 629；`#47377` → 5 / 422；`#47430` → 2 / 372；`#55617` → 3 / 262；`#56836` → 5 / 279；`#108482` → 2 / 360；`#114646` → 1 / 1。
3. **只改一个单位**：成套克隆 `TModuleSelector → TModuleSelectorFilter（需要时）→ Default / P11=1 覆盖 → TPosition → TGfxDescriptorCameraFollower`，再把克隆的 selector 挂回该单位的 `Modules["Position"]`。`core/unit_model.py:95` 的 `clone_module` 只浅拷贝（引用仍共享）；`core/deep_clone.py:19-32` 的 `CLONE_CLASSES` 不含 `TPositionModuleDescriptor` / `TModuleSelectorFilter` / `TGfxDescriptorCameraFollower`，不会自动隔离。T-34 的 #21125 被 228 家共用、filter #34635 被 4 个 selector 共用——不克隆就改会波及一大片。
4. **克隆模板**：按类别选最近的原版相机（重坦 #47514 4300、轻坦 #47377 3225、重车 #47326 5375、直升机 #55617 7525、飞机 #56836 8600、导弹 #108482 8600、步兵 #47430 不填、ShowRoom #114646 不填）。改 `MinAltitudeWhileMovingTowardTarget` 的 raw 值，改 `_ShortDatabaseName` 为唯一名，再改 `CameraFollower` 指针。
5. **P11=1 覆盖件**（全部 11 个）没有 `CameraFollower`；要两态一致必须显式加上（见 TPosition 深档 TP-T1，那里还缺 `InGeoDb` / `AddToHexagonMap`）。
6. **别写 EXE-only `MinAltitude`**（NDF strict schema 会拒绝）。也别把这 2 个声明属性以外的名字加进本类。
7. **数值**：按 raw 档位（3225 / 4300 / 5375 / 7525 / 8600）改，不换算成米。需要确认语义就先做 CF-T1/CF-T2。

## 7. 坑（改前必读）

1. **共享件别原地改**：8 个被引相机里有 7 个被多个 Position/单位共用（最大 629 家），只有 `#114646` 是 1 个 ShowRoom 假目标独占；直接改字段是全局改。分别见 §2.2 的『入边 / 可达单位』。
2. **克隆要成套**：只克隆 Position 或只克隆相机都不够；selector 的 filter/condition/Default/P11=1 覆盖都要照顾。`clone_module` 浅拷贝、`deep_clone.CLONE_CLASSES` 不含本类/TPosition。
3. **P11=1 覆盖件没有 CameraFollower**（11/11 缺；Default 24/24 全有）。覆盖件是完整描述符不是增量，不会回落 Default。
4. **不是飞行高度**：`LowAltitudeFlyingAltitude` / `NearGroundFlyingAltitude` / `handler.FlyingAltitude` 才是单位高度；本字段 3225–8600 比它们（26000–78000）小一个量级。Toolkit `movement-sensors.md:27` 把它列在 Flight-height inputs 只是按名字汇总，**不是**语义证据。
5. **NDF 只认 2 个属性**：`MinAltitude` 是 EXE-only，别写进 NDF；全库 602,046 次属性使用 0 越界。
6. **`_ShortDatabaseName` 的自动说明写『Descriptor_ 前缀』是错的**（本类全部 `GfxDescriptorCameraFollower_`）；`schema_reference` 的 samples 是 STRG 下标，不是字符串本身。
7. **不要把 27 当 12**：27 条入边只到 8 个目标；4 个目标 0 入边。旧表 2565 是使用单位数，不是边数。
8. **4 个孤立件**（114643/114644/114645/114647）不是原版运行路径，不要当模板；尤其 `_DeprecatedToRemoveASAP`。
9. **类别名不是严谨车辆分类**：LightTank 相机还供 32 艘船（2 个海军 selector）；HeavyVehicle 覆盖 5 种 UnitMovingType；不要按名字硬套类型或反推相机算法。
10. **未填 ≠ 0**：稀疏 NDF 的缺省值与显式 0 不同（`values-and-ownership.md:32-34`）；步兵 #47430 未填，不代表它的相机最低高度就是 0。
11. 本类值全是整数 Float32（无小数样例）。不要假设米换算，也不要用 74.2857 / 52 去「换算成米」再写回去。

## 8. 不确定项（摘要，完整 10 条见 JSON `open_questions`）

1. **字段语义**：`MinAltitudeWhileMovingTowardTarget` 何时/如何被相机消费？相机世界 Z 的最小值、相对被跟随单位的高度，还是别的量？『toward target』指移动命令目标、武器目标、还是相机跟随点？
2. **单位**：÷74.2857（43–116 m）还是 ÷52（62–165 m）还是相机世界单位？未实测。
3. **未填默认值**：0？回退 EXE-only `MinAltitude`？另有常量？步兵/ShowRoom/已弃用件的行为是否与有值件不同？
4. **EXE-only `MinAltitude`**（+0x30）的类型/默认/是否被消费；是不是通用最小高度，而 NDF 字段只是『移动中』的覆盖。
5. **P11=1 的上下文**（Cadavre / spawned / 军械库？）与 11 个覆盖全丢 CameraFollower 的原因。
6. **4 个孤立件**的来历（id 连续、疑同批添加后未接线；MediumTank / LightVehicle / MediumVehicle / DeprecatedToRemoveASAP）。
7. **舰船共用 LightTank 相机**（#43389 21 艘、#43423 11 艘）的分类依据。
8. 同类别多个 Position 却指同一相机（8 个被引相机只有 5 个不同高度值）；是历史同值拷贝还是对应不同细则？
9. `_ShortDatabaseName` 是否被编辑器/调试按名字查找；改名是否影响显示或重放？
10. ShowRoom 假目标也有相机（#114646）；玩家在 ShowRoom / 军械库能否看到跟拍、入口是什么？

## 9. 实验规格（status 全为 `not_run`；由 lead 统一测试通道执行）

| id | 做什么 | 判读 | status |
|---|---|---|---|
| CF-T1 | 只读基线：遭遇战/军械库对原版 T-34 #19914 与 A-10 #20557 开跟拍相机；静止 / 朝移动目标行进中 / 到达后录屏，记录相机高度、俯仰、与单位相对位置。 | 仅『行进中』按类别分档抬高 → 支持字段是相机高度下限；无差别 → 另有用途或未消费。 | not_run |
| CF-T2 | 克隆 T-34 全链（#21125 / #34635 / #34664 / #47498）与 #47514；只把克隆相机 MinAlt 4300→20000（反向组 →520），原版对照；比较静止 vs 行进中跟拍高度。 | 只在行进中变 → 名字成立；静止也变 → 通用最小相机高度；无变化 → 字段未被消费或没接上。 | not_run |
| CF-T3 | 缺省：克隆 T-34 链，CameraFollower 指向克隆的 #47430（未填）；A 组不填，B 组显式填 3225（或 8600）；比较。 | A/B 不同 → 缺省≠B 的值（0 或另一回退）；A 等于某档 → 反推默认。 | not_run |
| CF-T4 | 先按 TPosition TP-T1 确定 P11=1 上下文；克隆 T-34 链，只在 P11=1 覆盖 #47498 的克隆上补 CameraFollower→克隆 #47514，观察该上下文是否有相机差异。 | 有差异 → 覆盖件缺 CameraFollower 真实生效；无差异 → P11 与相机无关或相机不走该字段。 | not_run |
| CF-T5 | 共享面：直接改 #47514 的 MinAlt→20000（实验版 NDF 备份），对 3 个不同 Position 的重坦单位（Unit_T34_85M #19914 → #34664 / Unit_AMX_10_RC_Surblindage → #34715 / Unit_BMP1_obr_685 → #35261）分别开跟拍。 | 都变 → 共享作用域 = 240 家一起变；只有一组变 → 可达性模型有误。 | not_run |
| CF-T6 | 改名：克隆 #47514，_ShortDatabaseName → `GfxDescriptorCameraFollower_HeavyTank_Test`，接回克隆 T-34；看相机是否照常、日志/编辑器显示什么。 | 预期只影响识别；若相机失效 → 名字被字符串查找。 | not_run |
| CF-T7 | EXE-only `MinAltitude`：仅当 raw 属性表/二进制注入通道可用时，克隆 #47514 注入 MinAltitude（Float32，+0x30）=20000，看相机；常规 NDF strict schema 应拒绝。 | 注入后有独立变化 → EXE-only 字段仍被消费；常规 NDF 到不了这一步。 | not_run |

## 10. 来源与检索记录

**仓库内数据 / 文档**

- `data/reports/schema_reference.json:12249-12285` → 本类条目（objects=12；2 属性；used 12 / 9；samples 是 STRG 下标，已核对）。
- `data/ndf/everything.ndfbin`（SHA-256 `6B829A65…9DC2C8`）+ `core/ndf.py`；本轮只读重算脚本（`%TEMP%`）：`cam_follower_analysis.py`、`cam_facts.py`、`cam_moving3.py`、`cam_rtti2.py`、`cam_disasm.py`、`cam_minxref.py`。
- `docs/UNIT_SCHEMA.md:391`；`docs/modules/05-identity-logic.md:125,130-131`（旧浅层 27/61、T-34 链、共享/克隆提示）。
- `docs/modules/deep/TPositionModuleDescriptor.md:14,30,46,49,59,77,134,256-288,313,319,334-338,373` 与 `.json`（`gfx_camera_targets` 的 12 个目标、`all_instances`、`selector_table`、`override_table`）。本档独立重算其 27 个 Position / 8 个 camera / 2565 单位，全部对上。
- `docs/modules/deep/TModuleSelector.md:61,73,85-104`（P11=1/2 上下文与『带 Descriptor 的 filter 命中后覆盖 Default』未实机）。
- `docs/modules/deep/TMouvementHandlerAirplaneDescriptor.md:97`（飞行高度 ÷52 vs ÷74.2857 两说）。
- `docs/NDF_DATA_GRAMMAR.md:63-69`（严格 schema、稀疏实例、ObjectReference 弱类型指针）。
- `docs/UNIT_AUTHORING_GUIDE.md:311,545,557`（换算只适用对应字段、共享对象先克隆）。
- `core/unit_model.py:95-102`（clone_module 浅拷贝）；`core/deep_clone.py:19-32`（CLONE_CLASSES 不含本类/TPosition）。
- `archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:227,536`（旧浅层：12 / 2565 使用单位 / 2 属性；CameraFollower 27 次）。
- `archive/shelved/reverse_engineering/re_rtti.txt:5760,5797,7498-7501,7545`；`re_xrefs.pkl`；`data/orig/WarGame3.exe.orig`（VA 0x1992104 / 0x1992124 / 0x1992148；xref 0x96a033 / 0x96fa1b / 0x96fa34；注册函数 0x96fa10；vtable 0x19920a8 / 0x199203c）。
- `docs/modules/deep/TViewVariantDescriptor.json`（档案格式参考，非本类语义来源）。

**社区 / 外部**

- ResidentMario, *Wargame: Red Dragon Internal Mechanics Manual*（2016）：<https://raw.githubusercontent.com/ResidentMario/wargame/master/Wargame_Internal_Values_Manual.tex> → `\section{TPositionModuleDescriptor}` 的 `CameraFollower` 条：『Links to a TGfxDescriptorCameraFollower object that sets variables for the camera, meant for focus-watching a plane, land unit, ship, or helicopter.』（本轮下载到 `%TEMP%` 并 grep）。
- `archive/research/WGRD-Mod-Toolkit-src/Mod-SDK-Public/src/content/docs/parameters/movement-sensors.md:27`（Flight-height inputs 列了 `MinAltitudeWhileMovingTowardTarget`——只是名字汇总）；`.../values-and-ownership.md:6,10-19,32-34`（metres=raw/74.2857142857；换算只适用按该口径的控件；Unset≠0）。
- `archive/research/rd_mod-src/development/mod/model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd:130` 附近（文本 NDF：`CameraFollower : t09 = @object_18 GfxDescriptorCameraFollower_HeavyTank: TGfxDescriptorCameraFollower`；`MinAltitudeWhileMovingTowardTarget : t05 = 4300.0`）。
- **web_search 2026-12-21** 关键词：`MinAltitudeWhileMovingTowardTarget`、`TGfxDescriptorCameraFollower`、`GfxDescriptorCameraFollower_Airplane` / `_HeavyTank`、`Wargame Red Dragon CameraFollower modding`、`Wargame Red Dragon camera follow unit key` 等。除上述手册与社区名表外**没有字段级社区/官方说明**。rtsbox《摄像头追踪单位mod》经 fetch 确认是**铁锈战争（Rusted Warfare）** mod，不适用；matrixgames 旧作手册 F 键 Follow 片段 fetch 超时，只作背景、不作证据。
