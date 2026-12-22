# TCosmeticDegatFXOperatorDesc — 外观损伤特效算子表（舰船受损冒烟）

> **状态**：`needs_test`（深度静态分析 2026-12-22；全部 tests `not_run`） · **置信度**：确定（数据/结构/静态读码） · **3 实例**（#73863 / #73894 / #73917）
> 作者：deep-degatfxop · 数据源：`data/ndf/everything.ndfbin` 只读全量重算 + `data/reports/schema_reference.json` + `WarGame3.exe` 只读静态分析

## 0. 一句话

`TDepictionTemplate.Operators` 末尾的纯外观「受损冒烟」算子：**只覆盖 32 艘可移动水面舰艇**（全库 `UnitMovingType=9` 的 32/32）每舰 1 个。3 个共享对象 = `{FXBoxCount, Scale}` 三档：2/1.0、5/5.0、10/10.0；它没有 ObjectReference、没有 OperatorId，靠 `FXKey1Name='Stress_'` + `FXKey2Name='fumee_bateau'` 去对模板 `Actions` 的 `[Stress_i, fumee_bateau]` 键；**32/32 模板的 FXBoxCount 恰等于 Actions 中最高 Stress 编号**。

- 3 个对象 → 32 条入边 → 32 个 `TDepictionTemplate` → 32 个单位（1:1，无孤儿）。
- 入边 100% 来自 `TDepictionTemplate.Operators`，且 **32/32 是 Operators 最后一项**（32/32 的 `Operators[0]` 是 `TCosmeticSetToPoseOperatorDesc #58991`）；0 个 ObjectReference 出边。
- 共享：`#73863` 9 模板、`#73894` 9、`#73917` 14（3/3 都不是独享）。
- 全库 5,175 个模板中 32 个（0.62%）；14,168 个 Operators 项中 32 个（0.23%）；196 个 operator 对象中 3 个（1.53%）。
- 车辆/飞机没有：T-34 的受损烟走 Actions 的 `[Stress_1|2, fumee_bateau|noire]` → SousMobile 骨骼 `Fx_Stress_01/02`（#59006..#59009），不是本类。

## 1. 它做什么 / 引擎何时用它

链路（Unit_Donghae）：

```text
TUniteAuSolDescriptor #20263 Unit_Donghae (ROK, 1982, UnitMovingType=9, Factory=12)
 └─ Modules['ApparenceModel'] → TApparenceModelModuleDescriptor #30510
     └─ Depiction → TTimelyReceiverFactoryCarrier #43415
         └─ DepictionTemplate → TDepictionTemplate #55317
             ├─ Selector → TWreckageAndLodSelector #58999
             ├─ DepictionAlternatives[6] → TDepictionDescriptor (high/mid/low/wreckedhigh/mid/low)
             ├─ Operators[8] → TCosmeticDegatFXOperatorDesc #73917 (FXBoxCount 10, Scale 10.0)
             └─ Actions (29 键) → [Stress_1..10, fumee_bateau] 与 [Stress_1..10, fumee_noire] 各 10 条
```

1. `TDepictionTemplate` 实例化 `Operators` 列表中的对象；本类运行时是 `TCosmeticDegatFXOperator`。
2. Descriptor 构造 runtime（EXE 静态）：循环 FXBoxCount 次，用 `FXKey1Name + i`（i=1..N，格式串 `"%1%2"`）拼出 `Stress_1`…`Stress_N`，再配 `FXKey2Name`，为每个 box 存一对键 `[Stress_i, fumee_bateau]`。
3. runtime 的 update（vtable[5]）：以 clamp 过的 float 乘 FXBoxCount 得目标激活数，随机选 box 加入/移出激活集合，并以 `Scale` 作为 float 参数启动效果；同函数里出现 `parScale` 字面量。→ **N 个烟点槽位，按受损档位随机点亮**（静态读码，未实测）。
4. 模板 `Actions` 落点：`[Stress_n, fumee_bateau]` → `TSequencingActionHappening` → `TActionDescriptorLaunchEffetOnSousMobile`（`SousMobile='Fx_Stress_0n'`）→ `TSimultaneousAction #94126` → `TActionCall #102847 FX_Batiment_Base_Dest_leger_Call`；`fumee_noire` 走 `#94127` → `#102848 FX_Batiment_Base_Dest_Medium_Call`。两条都带 `parScale→#94124 (=1)`。
5. 它不存伤害、血量、阈值、模型、声音；没有 ObjectReference。伤害/压制在别的模块，本类只是在舰体上摆 N 个受损烟点并触发烟链的**外观终端**。

## 2. 全量实例图景

### 2.1 三个对象的全值

| 对象 | FXKey1Name | FXKey2Name | FXBoxCount | Scale | 被多少模板引用 | 档 |
|---:|---|---|---:|---:|---:|---|
| #73863 | `Stress_` | `fumee_bateau` | 5 | 5.0 | 9 | 中 |
| #73894 | `Stress_` | `fumee_bateau` | 2 | 1.0 | 9 | 小 |
| #73917 | `Stress_` | `fumee_bateau` | 10 | 10.0 | 14 | 大 |

声明属性 4 个、3/3 全填：`FXKey1Name`(TableString) / `FXKey2Name`(TableString) / `FXBoxCount`(UInt32) / `Scale`(Float32)；无缺省、无额外属性、无 ObjectReference 出边。字符串 3/3 相同；FXBoxCount / Scale 三档各不相同。

### 2.2 档位 ↔ 舰（32 艘）

**#73894 2 箱 / Scale 1.0（9 艘）**：Unit_Combat_Boat、Unit_Howitzer、Unit_Komar、Unit_LCM_8、Unit_Osa、Unit_Pegasus、Unit_Type_068_Yuqing、Unit_Type_62_Shangai、Unit_Zippo
**#73863 5 箱 / Scale 5.0（9 艘）**：Unit_Chamsuri、Unit_Fremantle、Unit_LCU1610、Unit_Nanuchka_III、Unit_PC_Chong_ju、Unit_Paek_Ku_52、Unit_Shantou、Unit_Shmel、Unit_Tarantul_III
**#73917 10 箱 / Scale 10.0（14 艘）**：Unit_Donghae、Unit_Hatsuyuki、Unit_Kongo、Unit_Lafayette、Unit_Muna、Unit_Najin、Unit_Oliver_Hazard_Perry、Unit_Pohang、Unit_Sovremenny、Unit_Type_037_II、Unit_Type_051_Luda、Unit_Type_053HT_Jianghu_III、Unit_Type_21_Frigate、Unit_Udaloy_II

大小档与船体高模 bbox X 长度同向（中位 5,432 / 8,864 / 25,423，单位 bbox），但 5 与 10 两组有重叠（11,132–12,778），不是严格阈值。

### 2.3 模板 / 单位 / 共享

| 口径 | 数值 |
|---|---:|
| 引用总数（入边） | **32**，全部来自 `TDepictionTemplate.Operators`；无其它类/字段 |
| 不同模板 | **32**（全部 TWreckageAndLodSelector #58999，6 条 LOD；Actions 11–39 键） |
| 不同单位 | **32**；== UnitMovingType=9 的全部；== Factory=12 的 65 个中的 32 个 |
| 模板:单位 | 1:1（无孤儿模板） |
| 对象被引用次数 | #73863→9、#73894→9、#73917→14；3/3 共享 |
| 模板的 Operators 长度 | 5:2、7:2、8:5、9:3、10:7、11:6、12:3、13:2、15:1、19:1 |
| 本类在 Operators 的位置 | **32/32 = 最后一项**；0 基下标 4:2、6:2、7:5、8:3、9:7、10:6、11:3、12:2、14:1、18:1 |
| 同模板其它算子 | Turret 162、SetToPose 32、MovementSound 32、MovementFX 32、PointCloudProvider 32、ChassisPorting 1（仅 #55579 Unit_Type_62_Shangai） |
| 未覆盖 | Factory=12 余 33 个：23 飞机/直升机（MovingType 6）、6 固定导弹艇（3）、2 驳船（7）、2 驳船（8） |

## 3. 字段速查（`key_fields` 完整版见 JSON）

| 字段 | 含义 / 典型 | 改法 / 坑 |
|---|---|---|
| `FXKey1Name` | 受损烟键第一段/前缀；3/3 `Stress_`。引擎按 `FXKey1Name + i` 拼 `Stress_i` | 不要单改；改前缀要同步全部 Actions 键第一段；尾下划线不能丢 |
| `FXKey2Name` | 键第二段；3/3 `fumee_bateau`。32/32 模板另有 `fumee_noire` | 必须等于已有第二段；改 `fumee_noire` 会接 Medium 链（未测，DFX-T4） |
| `FXBoxCount` | 烟盒/烟点槽位数；== Actions 最大 Stress 级别；3 对象=5/2/10 | 增减 N 必须同档补齐/删 [Stress_n, 两种烟] 键；原版只 2/5/10 |
| `Scale` | 单盒尺度 float；静态读码传给效果启动（同函数 `parScale`）；2→1.0、5→5.0、10→10.0 | 只改它不动键表最安全；与 BoxCount 同向仅 3 样本，不能当公式 |

## 4. 关系与对账

### 4.1 引用图

- **出边 0**（无 ObjectReference）；**入边 32** 全为 `TDepictionTemplate.Operators`（32 模板、32 单位）。
- 与模板的耦合纯靠 **Actions 键字符串**：`FXKey1Name+i` 对第一段、`FXKey2Name` 对第二段。

### 4.2 FXBoxCount ↔ Actions 的 Stress 键（32/32）

| FXBoxCount | 对象 | 模板数 | Actions 里出现的 Stress 档 | 每档键（×2 色） |
|---:|---:|---:|---|---|
| 2 | #73894 | 9 | Stress_1..2 | [Stress_n, fumee_bateau] / [Stress_n, fumee_noire] |
| 5 | #73863 | 9 | Stress_1..5 | 同上 |
| 10 | #73917 | 14 | Stress_1..10 | 同上 |

- 全库模板的 Stress 最高级别分布：0:3,342、2:1,810、5:9、10:14；`max≥3` 的 23 个模板 100% 含本类，`max=10` 的 14 个恰是 #73917 的 14 个模板。
- `FXKey1Name='Stress_'` == 32/32 模板全部 Stress 键第一段前缀；`FXKey2Name='fumee_bateau'` 为第二段之一（另一段 `fumee_noire` 32/32 也有）。
- `FXBoxCount == max n(Stress_n)`：32/32（0 反例）。

### 4.3 Stress 链（32/32 模板共用同一套对象）

| n | fumee_bateau: seq → LaunchEffet → TSA | fumee_noire: seq → LaunchEffet → TSA | SousMobile |
|---|---|---|---|
| 1 | #59006 → #81189 → #94126 | #59007 → #81190 → #94127 | Fx_Stress_01 |
| 2 | #59008 → #81191 → #94126 | #59009 → #81192 → #94127 | Fx_Stress_02 |
| 3 | #73869 → #89555 → #94126 | #73870 → #89556 → #94127 | Fx_Stress_03 |
| 4 | #73871 → #89557 → #94126 | #73872 → #89558 → #94127 | Fx_Stress_04 |
| 5 | #73873 → #89559 → #94126 | #73874 → #89560 → #94127 | Fx_Stress_05 |
| 6 | #73922 → #89582 → #94126 | #73923 → #89583 → #94127 | Fx_Stress_06 |
| 7 | #73924 → #89584 → #94126 | #73925 → #89585 → #94127 | Fx_Stress_07 |
| 8 | #73926 → #89586 → #94126 | #73927 → #89587 → #94127 | Fx_Stress_08 |
| 9 | #73928 → #89588 → #94126 | #73929 → #89589 → #94127 | Fx_Stress_09 |
| 10 | #73930 → #89590 → #94126 | #73931 → #89591 → #94127 | Fx_Stress_10 |

末端：bateau → TSA #94126 → TActionCall #102847 `FX_Batiment_Base_Dest_leger_Call`；noire → #94127 → #102848 `FX_Batiment_Base_Dest_Medium_Call`；二者 `NamedParams.parScale → TPinnableValue #94124`（InitialValue = TConstantInteger #102 = 1）。`Stress_1/2` 四链被 1,833 个模板共用（含所有车辆），Stress_3..5 被 23 个模板共用，6..10 被 14 个模板共用。

### 4.4 EXE 静态（只读反汇编）

| 项 | 值 |
|---|---|
| Desc RTTI | TD 0x1F14CDC；COL 0x1BDE65C；vtable 0x19D75D8（13 slots） |
| runtime RTTI | TD 0x1F14CAC；COL 0x1BDE610；vtable 0x19D75BC（6 slots） |
| Desc vtable[10] | 0xE0F750：分配 0x104 B 并通过 0xE0D200 构造 runtime，传入 desc+0xC、&+0x10、&+0x14、+0x1C(int)、+0x18(float) |
| runtime 字段 | +8=FXBoxCount、+0xC=Scale、+0x10=当前激活数、+0x14 起 0x14 B×N 的 box 记录（每盒一对字符串） |
| runtime ctor | 0xE0D200：i=1..FXBoxCount，格式串 `%1%2`（0x19CC048）拼 `FXKey1Name + i`，配 `FXKey2Name` |
| runtime vtable[5] | 0xE0EC30：clamp 后的 float × FXBoxCount → 目标激活数；随机增删 box；push runtime+0xC 的 Scale；函数内 `parScale` 字面量 0x19CB460 |
| 反射名块 | 0x19D760C 只列 FXKey1Name / FXKey2Name / FXBoxCount（缺 Scale）；NDF 属性表有 4 项（1111–1114），runtime 也读 +0x18 float → 旧名单不全，不是字段不存在 |

> 以上为静态读码，**未实机**；引擎语义（按受损比例点亮 N 个烟盒、Scale=尺度/parScale）是「强推断」而非实测结论。

### 4.5 `DisabledOperators`

全库 `TDepictionDescriptor.DisabledOperators` 中 0 条含 `Stress` / `fumee` / `degat`；32 个舰模板的 160 个描述符只禁用 `physic_impact_effect`、`weapon_effet_tag1..4_physic_fire_effect`、`Chassis`、`Tracks`、`Wheels`、`chaleur1..3`、`radar`、`fx_deplacement`、`fx_deplacement_Amphibious`。本类没有 OperatorId，**不能按名禁用**。

## 5. 典型样本

### 5.1 Unit_Donghae #20263（10 箱，最大档）

```text
Unit_Donghae #20263 → ApparenceModel #30510 → carrier #43415 → template #55317
  Operators (9 项):
    [0] #58991 TCosmeticSetToPoseOperatorDesc
    [1] #73859 TCosmeticMovementSoundOperatorDesc
    [2] #73860 Turret  [3] #73914 Turret  [4] #73915 Turret  [5] #73916 Turret
    [6] #59084 TCosmeticMovementFXOperatorDesc
    [7] #59085 TPointCloudProviderOperatorDesc
    [8] #73917 TCosmeticDegatFXOperatorDesc (FXBoxCount 10, Scale 10.0; 14 模板共享)
  Actions (29 键): Stress_1..10 × {fumee_bateau, fumee_noire} + 9 个非 Stress 键
```

### 5.2 另两条链

- **Unit_Chamsuri #20261**（ROK, 1975）→ `#30487 → #43392 → #55278`（10 Operators，Actions 20 键）→ `Operators[9] #73863`（FXBoxCount 5, Scale 5.0；9 模板共享）；Stress_1..5 × 2 色。
- **Unit_Combat_Boat #20262**（SWE, 1991）→ `#30498 → #43403 → #55306`（11 Operators，Actions 15 键）→ `Operators[10] #73894`（FXBoxCount 2, Scale 1.0；9 模板共享）；Stress_1..2 × 2 色。
- 最长算子列表：`Unit_Najin #20273 → #55407`（19 Operators，本类 #73917 在 `[18]`）；`Unit_Sovremenny #20285 → #55506`（15 Operators，#73917 在 `[14]`）。

### 5.3 T-34-85M #19914（无本类，对照）

T-34 的 8 个 Operators 是 SetToPose、Turret ×2、StateDBWriter、ChassisPorting、CaterpillarTrack、MovementFX、MovementSound——**没有 DegatFX**。车辆受损烟走 Actions：`[Stress_1, fumee_bateau] → #59006 → #81189 (SousMobile Fx_Stress_01) → #94126 → #102847`；`[Stress_1, fumee_noire] → #59007 → #81190 → #94127 → #102848`；Stress_2 同理（#59008/#59009）。即「骨骼挂点」路线，不是 FXBox。

## 6. 怎么用 / 怎么改

1. **定位**：`/unit` 或 NDF：`Unit → Modules['ApparenceModel'] → Depiction → carrier → DepictionTemplate → Operators[i] → 本类`。例：#20263 → #30510 → #43415 → #55317 → Operators[8] #73917。
2. **先看键表**：模板 `Actions` 必须有 `[Stress_1..N, fumee_bateau]` 与 `[Stress_1..N, fumee_noire]`，N=FXBoxCount；32/32 原版舰都满足。少一档会找不到烟效（未测）。
3. **只改大小**：克隆被引用的 operator（都是共享：9/9/14 模板），改 `Scale`（Float32），把模板 `Operators[i]` 指过去。原版三档：2→1.0、5→5.0、10→10.0。
4. **改烟点数量**：克隆 operator 改 `FXBoxCount`；N 变大要补 `Stress_n` 键两条（可从 10 箱模板 #55317 引用现成链：n=3..5 用 #73869–#73874/#89555–#89560，n=6..10 用 #73922–#73931/#89582–#89591）；N 变小则多余键闲置。
5. **改键名**：`FXKey1Name` 只能整体换前缀，必须同步模板里全部 `Stress_*` 键的第一段；`FXKey2Name` 必须等于已存在的第二段（`fumee_bateau` / `fumee_noire`）。键是 `List` 两段，不是裸字符串。
6. **新增到别的舰**：克隆现成舰链（Unit → ApparenceModel → carrier → template）+ 它的 Actions 键表 + operator；保留 `Operators[0]` 的 SetToPose（#58991），本类按原版放最后（不是硬要求），再把 Unit 的 `Modules['ApparenceModel']` 指新链。
7. **取消/禁用**：本类无 OperatorId，也没出现在 `DisabledOperators` 词表（0 命中）；只能摘掉该 Operators 项或缺键（未测）。不能像炮塔那样按名禁用。
8. **校验**：`FXBoxCount == max n(Stress_n 键)`；两种 fumee 各 N 条；`FXKey1Name` 前缀 == 键第一段；`FXKey2Name=='fumee_bateau'`；operator 是克隆体且已接入模板；没有误改共享对象或 Stress 链。

## 7. 主要坑

- **共享重**：3/3 对象都被 9–14 个模板共用（#73917 14、#73863 9、#73894 9）→ 先克隆；只改 `Operators` 指针。
- **FXBoxCount 必须与 Actions 的 Stress 档数同档**（32/32 规律）；只改它不补键 → 烟盒找不到键（未测）。
- **字符串不是引用**：`Stress_` 的尾下划线、`fumee_bateau` 全小写+下划线；改前缀要同步所有 Stress 键第一段。
- **只覆盖 32 艘 UnitMovingType=9 舰**：Factory=12 的另 33 个（23 飞机/直升机、6 固定导弹艇、4 驳船）与 T-34 都没有；车辆用骨骼 SousMobile，不是本类。
- **不是玩法**：无伤害/血量/阈值/模型/声音；别在这里改玩法数值。
- **Scale 与 FXBoxCount 同向只是 3 样本绑定**（2→1.0、5→5.0、10→10.0），不是公式。
- **位置**：32/32 都在 Operators 最后一项（0 基 4–18）；`Operators[0]` 恒为 SetToPose #58991。别按 `[0]` 找它。
- **没有 OperatorId / 没有按名禁用的入口**；绑定全靠两个键字符串。
- **Stress 链共享**：#59006–#59009 被 1,833 个模板共用；Stress_3..5 共享 23 个，6..10 共享 14 个；别改链对象来调 Smoke。
- **只点名 fumee_bateau**：32/32 模板每个 Stress_n 都有 fumee_bateau 与 fumee_noire，但 operator 的 FXKey2Name 只有 `fumee_bateau`、ctor 也只建 `[Stress_i, fumee_bateau]` 的 box；noire 谁触发未知。
- **内存布局**：+0x10 FXKey1Name、+0x14 FXKey2Name、+0x18 Scale(float)、+0x1C FXBoxCount（≠ 声明顺序）；改数据用 NDF 属性名，别手改二进制偏移。
- **旧反射名单缺 Scale**：EXE 反射名块只 3 个名字；NDF 属性表有 4 个（1111–1114）、runtime 也读 0x18 float → 别误判 Scale 不存在。
- **SousMobile 仍是 Fx_Stress_NN**：Actions 链仍指向骨骼挂点名；box 与骨骼谁实际冒烟、船有没有这些骨，未确认。

## 8. 实验规格（全部 `not_run`；由 lead 的统一测试通道执行）

| ID | 改法（一次只动一处） | 预期 / 判据 |
|---|---|---|
| **DFX-T1** | 克隆 Donghae 模板 #55317.Operators[8] 的 #73917 → `Scale` 10.0→1.0，除 `Operators[8]` 指针外不动 | 烟团明显变小；烟点数量/位置/玩法不变。若完全不变 → Scale 未参与或非线性 |
| **DFX-T2** | 克隆 #73917 → `FXBoxCount` 10→2，Actions 保留 Stress_1..10 键；接到 Donghae | 最多只激活 2 个烟点，无报错；若仍 10 个满烟 → 用途判断错 |
| **DFX-T3** | 克隆 #73894 → `FXBoxCount` 2→5，接到 Combat_Boat 模板 #55306（Actions 只有 Stress_1..2） | 前 2 盒有烟，3..5 找不到键 → 无烟或少量；记录是否报错/崩溃 |
| **DFX-T4** | 克隆 #73917 → `FXKey2Name` 改 `fumee_noire`（该键 32/32 也有），其余不动，接到 Donghae | 烟变黑/更重（#94127→#102848）；若无烟或颜色不变 → key2 语义判断错 |
| **DFX-T5** | 在 Unit_T34_85M 模板 #53658.Operators 末尾 append 克隆 #73894（N=2, Scale 1.0）；T-34 已有 Stress_1..2 两色键 | T-34 除骨骼烟外再出现 box 烟 → FXBox 不限于船；若无效果 → 引擎有船型门控 |
| **DFX-T6** | 克隆 #73917 → 只把 `FXKey1Name` 改 `StressQ_`，Actions 不动，接到 Donghae | Stress 烟消失（键失配），其它效果照常、无崩溃 → 证明按字符串键查 Actions |
| **DFX-T7** | 不改数据：把 2/5/10 箱代表舰（#20262/#20261/#20263）打到不同 Stress 档位，录屏数烟点、重复 3 次看随机性、记录两色烟出现时点 | 最高档激活数 == FXBoxCount；激活数随 Stress 上升；位置随机；观察 fumee_noire 何时出现 |

## 9. 未确认项（12 条，完整见 JSON `open_questions`）

1. **fumee_noire 的消费者**：32/32 模板每个 Stress_n 都同时有 fumee_bateau 与 fumee_noire（→TSA #94127→Medium #102848），但 FXKey2Name 只点名 fumee_bateau，ctor 也只建 `[Stress_i, fumee_bateau]` 的 box；另一色由谁触发未知。
2. runtime slot5 的输入与公式：只看到 clamp 后 float × FXBoxCount；该 float 是什么（HP 比例/压制/受伤档位）、调用频率、取整细节未验证。
3. Scale 的精确语义：是否就是 TActionCall 的 `parScale`（#94124 默认 1）、是线性大小还是其他量纲，未测。
4. Scale 与 FXBoxCount 的 1/5/10 绑定只是 3 个样本；不能推导公式。
5. FXBox 机制是否只对船生效、是否必须船模板/船模型（DFX-T5 未跑）。
6. SousMobile 仍是 `Fx_Stress_01..10`（骨骼挂点名）：box 与骨骼的关系（共存/取代）未知；尝试读 skeleton 时 mesh 解析对全部条目给同一个 52685 (0xCDCD=无骨架)，没拿到可信的船骨骼清单。
7. FXBoxCount 超过/少于模板 Stress 键数时行为（静默/部分无烟/崩溃）未知（DFX-T3）。
8. 没有原版样本用其他 FXKey1Name/FXKey2Name；自定义前缀或第二段能否工作未测（DFX-T6 只测失配）。
9. 为什么 32/32 都在 Operators 最后一位：习惯还是初始化顺序要求？未测。
10. Scale 不在旧 EXE 反射名表（只列 3 名），NDF 属性表有 4 个、runtime 也读 +0x18 float；是否有版本/布局差异未验证。
11. Factory=12 里没有本类的 4 类（固定导弹艇 6、驳船 4、飞机/直升机 23）是本应没有受损冒烟还是缺数据，未追。
12. EXE 的 `TModernWarfareCadavreModuleDescriptor` 反射块里有 `Stress_%1` 字面量（旁边还有 StealStressGFXManager、FxDestructionStart 等），像是 cadavre 的另一条机制；它是否与本类 box 键共享命名约定未追。

## 10. 来源与复核

- **数据**：`data/reports/schema_reference.json → TCosmeticDegatFXOperatorDesc`（objects=3；FXKey1Name/FXKey2Name TableString，FXBoxCount UInt32，Scale Float32，各 3/3）与 `data/ndf/everything.ndfbin` 只读全量重算（core/ndf.py + core/ndf_explore.Model）。关键数字：3 对象、4 属性、32 模板、32 单位、32 入边、9/9/14 共享、FXBoxCount==max Stress 32/32、max≥3 模板 23 个全部含本类。
- **深档**：`docs/modules/deep/TDepictionTemplate.{json,md}`、`TDepictionDescriptor.{json,md}`、`TActionDescriptorLaunchEffetOnSousMobile.{json,md}`、`TSimultaneousAction.{json,md}`、`TUniteAuSolDescriptor.{json,md}`、`TApparenceModelModuleDescriptor.{json,md}`、`TCosmeticTurretOperatorDesc.{json,md}`、`TCosmeticChassisPortingDesc.{json,md}`、`TCosmeticMovementSoundOperatorDesc.{json,md}`、`TCosmeticSkeletalAnimationOperatorDesc.{json,md}`。
- **旧浅层 / 语法**：`docs/modules/03-visual.md`（Operators 16 类含 DegatFX 32）、`docs/modules/00-overview.md`、`docs/NDF_DATA_GRAMMAR.md §1/§5`、`docs/UNIT_SCHEMA.md L458`（3 实例 / 4 属性）、`docs/UNIT_AUTHORING_GUIDE.md`。
- **社区/仓库**：`archive/research/rd_mod-src/development/docs/DATA_MODEL.md §10 L271`（“TCosmeticDegatFXOperatorDesc（3）：损伤冒烟”）；`.../model_sources/ztz99a_chi/source/units/Type_85_IIA_CHI.unit.wsd L660–717` 与 `_effect_bindings.card.wsd`（车辆 Stress 用骨骼 fx_stress_01/02 + TActionCall FX_Binder_Degats_Bateaux/Degats；无 DegatFX operator 实例）；`WGRD-Mod-Toolkit .../parameters/effects.md、visuals.md` 查过，未提 DegatFX/FXBoxCount。
- **EXE 静态**（`D:\Program Files\Epic Games\WargameRedDragon\WarGame3.exe` 只读）：Desc RTTI TD 0x1F14CDC / COL 0x1BDE65C / vtable 0x19D75D8（13 slots）；runtime TD 0x1F14CAC / COL 0x1BDE610 / vtable 0x19D75BC（6 slots）；0xE0F750 → 0xE0D200 ctor → 0xE0EC30 runtime[5]；字面量 0x19CC048=`%1%2`、0x19CB460=`parScale`；反射名块 0x19D760C。
- **web_search 2026-12-22**：关键词 `"TCosmeticDegatFXOperatorDesc"`、`"FXBoxCount"`、`"fumee_bateau" wargame`、`Wargame Red Dragon damage smoke operator` —— 无有效公开 schema / 教程命中；社区依据取本仓库 archive 的 rd_mod/Toolkit 资料。
- **复核脚本**：%TEMP% `dfx1–dfx64`（只读；core/ndf_explore.Model + core/ndf.py；schema/入边/键对账/EXE vtable 检查）。
