# TCosmeticSetToPoseOperatorDesc — 外观·设置姿态操作符描述（0 属性 · 姿态复位）

> **状态**：`needs_test`（2026-12-22 深度分析；7 条 tests 全 `not_run`） · **置信度**：确定（静态数据层）/ 强推断（运行时语义，未实机） · **1 实例**（#58991，0 声明属性）
> 作者：deep-setpose · 数据源：`data/ndf/everything.ndfbin` 只读全量重算 + `data/reports/schema_reference.json` + `data/schema/unit_schema/class_schema_all.json` + 原版 `data/orig/WarGame3.exe.orig` 只读反汇编

## 0. 一句话

全库只有一个 `#58991`：**0 个字段**的 `TCosmeticSetToPoseOperatorDesc`，被 **1,832 个 `TDepictionTemplate` 的 `Operators[0]`** 引用。数据层**没有 PoseName / Bone / 角度 / 动画键可填**；原版 EXE 的运行时类 `TCosmeticSetToPoseOperator` 只在虚槽 3 重写了一个调用——把传入姿态缓冲的 3×4 矩阵**重置为单位阵**（helper `0x6A5C40`）。强推测它是算子序列最前面的「**姿态复位**」占位算子，不是可配置的骨骼姿态工具。

| 口径 | 数值 |
|---|---:|
| 对象 | **1**（#58991；`top=True`，`props=[]`） |
| 声明属性 / 填充 | **0**（所以 `key_fields=[]`） |
| 直接入边 | **1,832**，100% 来自 `TDepictionTemplate.Operators`，100% 路径 `Operators[0]` |
| 模板 | **1,832** = 1,831 在用 + 1 孤儿 `#114918`；5,175 总模板的 35.4%；2,606 有 Operators 模板的 70.3% |
| 上层对象 | carrier 1,832（模板↔carrier 1:1）；ApparenceModel 模块 1,831；own 单位 1,831 |
| 单位 | own **1,831**；去运输 BFS **1,832**；全边 BFS **2,194 / 2,204**；完全不可达 10 |
| 覆盖 | Operators 项 1,832/14,168=12.9%；operator 对象 1/196=0.5% |
| 出边 | **0**（无 ObjectReference / TRAN / 标量 / 字符串） |
| T-34 链 | `Unit_T34_85M #19914 → ApparenceModel #28611 → carrier #41578 → template #53658 → Operators[0] #58991` |

## 1. 先纠正：它不是「指定某骨骼摆某姿势」的可配表

任务描述里的「PoseName / Bone 等，以 schema 为准」在本类**不成立**：

- `data/schema/unit_schema/class_schema_all.json:2162`：`TCosmeticSetToPoseOperatorDesc` → `objects: 1, property_count: 0, properties: {}`。
- `data/ndf/everything.ndfbin` 中唯一对象 `#58991`：`props=[]`、`top=True`；类在 `CLAS` 表 class_id=157，`PROP` 表里该 class_id 的声明数 = 0。
- 全库 **1,996 个声明属性名**里，没有任何含 `Pose` 的名字；含 `Bone` 的只有 4 个字段（`OperatedBone`、`BladesBoneName`、`RotorBoneName`、`GameplayBBoxBoneName`），都属于别的类（Hinge/TorsoTwister、旋翼、BBox）。
- 所以 **`key_fields = []` 是对 0/0 声明属性的完整覆盖**，不是漏写。没有 `name/type/meaning/typical/edit_tip` 可列。

可复核：

```powershell
python core\ndf_explore.py class-objs TCosmeticSetToPoseOperatorDesc --limit 5
# TCosmeticSetToPoseOperatorDesc: 1 objects  →  #58991
python core\ndf_explore.py props TCosmeticSetToPoseOperatorDesc
# TCosmeticSetToPoseOperatorDesc  (0 declared properties)
python core\ndf_explore.py object 58991 --depth 2
# TCosmeticSetToPoseOperatorDesc #58991  (0 properties set)
```

**为什么 schema_reference.json / UNIT_SCHEMA.md 里搜不到？** `data/reports/schema_reference.json` 是 365 键的 dict，缺的正好是 10 个 0 属性类（含本类、TBaseClass、FxEvent_OnAddToWorld 等）；`core/schema_reference.py` 的 `collect()` 只遍历 `props_by_class`（有属性声明的类），0 属性类自然不入。`docs/UNIT_SCHEMA.md` 也只列有属性的 operator 行（`TCosmeticTurretOperatorDesc` 9 属性、`TCosmeticSkeletalAnimationOperatorDesc` 5 属性、`TCosmeticHingeOperatorDesc` 3 属性……）。**类确实存在**：`data/reports/schema_classes.json:53` 的 375 类名单含它。不要把它和同族有字段的 `TCosmetic*` operator 类（Turret / SkeletalAnimation / Hinge / TorsoTwister / ChassisPorting …）混为一谈。

## 2. 它做什么：原版 EXE 的运行时证据

> 证据等级：**数据层确定**（下面 §3–§6 全部可重算）；**运行时语义是强推断**。反汇编来自 `data/orig/WarGame3.exe.orig`（只读，未改、未运行游戏）。

### 2.1 RTTI 与继承

- `archive/shelved/reverse_engineering/re_rtti.txt:15546–15547` 有 `.?AVTCosmeticSetToPoseOperator@Eugen@@` 和 `.?AVTCosmeticSetToPoseOperatorDesc@Eugen@@`（exe 内 RTTI 名 VA `0x1FDA028` / `0x1FDA058`）。
- 运行时类：`TCosmeticSetToPoseOperator → TAbstractCosmeticMvtOperator`（直接基类；RTTI 类层次结构解出）。
- 描述符类：`TCosmeticSetToPoseOperatorDesc → TAbstractCosmeticMvtOperatorDesc → TBaseClass@RTTI → TAbstractBaseClass → TWeakAndRefCountableWithVirtualDestructor → TWeakAndRefCountable → TSafeCountable / TClassWithVirtualDestructor`。
- 同族运行时类还有 `TCosmeticHingeOperator`、`TCosmeticTurretOperator`、`TCosmeticSkeletalAnimationOperator`、`TCosmeticRotorPorting`、`TCosmeticChassisPorting` 等；但 **本类没有 `OperatorId` 属性**（也没有任何属性），不像 Turret/Hinge 那样可按字符串绑定。

### 2.2 vtable：6 槽，只有槽 3 不是基类默认

`TCosmeticSetToPoseOperator` 的 vftable 在 VA `0x01A324DC`（前一 dword `0x01A324D8` 是指向 COL `0x01C64A44` 的指针）：

| 槽 | VA | 反汇编 | 解释 |
|---:|---|---|---|
| 0 | `0x009A7DD0` | `test byte [esp+4],1 … mov [esi],0x019956F0 …` | scalar deleting destructor（写回基类表；flag 时释放 8 字节） |
| 1 | `0x004D7EA0` | `ret 4` | 空 |
| 2 | `0x004D7EA0` | `ret 4` | 空 |
| 3 | `0x0148D480` | `mov ecx,[esp+4]; test ecx,ecx; je +5; call 0x006A5C40; ret 0xC` | **唯一非默认**：只看第 1 个参数 |
| 4 | `0x005C6100` | `ret 0xC` | 空 |
| 5 | `0x0059DAB0` | `ret 0x10` | 空 |

- 基类 `TAbstractCosmeticMvtOperator` 的 vftable `0x019956F0` 六槽依次是 `[0x9A7DD0, 0x4D7EA0, 0x4D7EA0, 0x5C6100, 0x5C6100, 0x59DAB0]`；**本类只把槽 3 换成 `0x148D480`**。
- 对照：同族真实算子的槽 1/3/5 多有实打实的代码——`TCosmeticHingeOperator` 槽 1=`0x1495420`、槽 3=`0x148C7B0`；`TCosmeticTurretOperator` 槽 1=`0x1495540`、槽 3=`0x148D490`；`TCosmeticSkeletalAnimationOperator` 槽 1=`0xE14430`、槽 3=`0xE11FD0`。
- 工厂 `0x014903D0` 只 `operator new(8)`（8 字节对象）：`[eax]=0x01A324DC`、`[eax+4]=[ctx+0xC]`、返回。**没有姿态/骨骼数据成员**。

### 2.3 槽 3 → `0x6A5C40`：把 3×4 矩阵重置为单位阵

```
0x0148D480:  mov ecx, [esp+4]
             test ecx, ecx
             je 0x0148D48D
             call 0x006A5C40          ; this = 参数 1
0x0148D48D:  ret 0xC
```

`0x006A5C40` 的行为（按 `this`=传入的姿态对象）：

1. 以 magic `0xAF286BCB` 从 `[obj+0x10]` 算出条目数（等价 `n / 152`）。
2. 若 `n>0` 且 `[obj+0x14]!=0`，先后调用 `0x6A2490` 处理两段旧缓冲（看起来像释放/解绑旧引用）。
3. 从 `[obj+0x18]` 起，对每个 **0x30（48）字节**条目写入三行 16 字节：从常量 VA `0x0194B2D0` / `0x0194B2E0` / `0x0194B2F0` 读取的 `(1,0,0,0)`、`(0,1,0,0)`、`(0,0,1,0)`——即 **3×4 单位矩阵**。
4. 把 `[obj+0x1c]`、`[obj+0x20]`、`[obj+0x24]` 清 0，最后 `jmp 0x006A52F0`。

`0x6A5C40` 只有两个调用点：本类槽 3 的 `0x148D488`，以及 `0x96F1CA`（另一个大更新函数里的条件复位）。这强烈表明它是一个通用的「**把姿态/变换缓冲清回默认**」例程。加上类名 **SetToPose**、0 字段、以及 1,832/1,832 都排 `Operators[0]`，强推断：

> **推测**：`TCosmeticSetToPoseOperator` 是算子应用序列开头的「姿态复位」步骤：它先把姿态缓冲里每根骨骼的 3×4 变换重置为单位阵，后续 `TCosmeticHingeOperator` / `TCosmeticTurretOperator` / `TCosmeticChassisPorting` / `TCosmeticCaterpillarTrackOperator` / `TCosmeticRotorPorting` 等再把各自骨骼写成所需姿态。它**没有** `PoseName` 之类的参数，只做无参复位。

### 2.4 边界

- 未实机：不知道槽 3 是每帧、实例化、切 LOD、切残骸还是别的时机被调用；不知道它的三个参数各是什么（只用了参数 1）。
- `0x6A5C40` 的操作数 `[obj+0x10]/152`、`[obj+0x18]` 的 48 字节条目是否就是「骨骼局部变换」，**是从常量与循环形状推断**的（152 字节/条目的对象类未用 RTTI 定名）。
- 本类在文档/社区中无先例：WGRD Mod Toolkit `visuals.md` 只讲 `FileName` 动画绑定、未提 Operators；rd_mod `DATA_MODEL.md` 列了 6 类动画 operator，**没有 SetToPose**；网络检索也 0 相关。详见 §11。

## 3. 全库分布（只读重算）

### 3.1 唯一实例与引用位置

| 项 | 值 |
|---|---:|
| 对象 | 1 个：`#58991`（`top=True`，0 属性） |
| 直接入边 | **1,832** 条 / 1,832 个不同模板 / 每个模板 1 条 |
| 来源类·属性 | `TDepictionTemplate.Operators`：1,832（**没有**第二个类/属性入边） |
| 路径 | `Operators[0]`：**1,832**（100%）；无 `[1+]` 出现 |
| 模板内重复 | 0 个模板同时引用它两次 |
| 该模板 Operators 项数 | 3:98、4:95、5:39、6:138、7:602、8:431、9:307、10:102、11:13、12:3、13:2、15:1、19:1（合计 **1,832 模板 / 13,381 项**） |
| operator 对象 | 196 个对象 / 16 类 / 14,168 项；本类 1 对象、占 1,832 项（12.9%） |

- `14,168 - 13,381 = 787` 条 Operators 项属于 774 个**不带** SetToPose 的模板。
- 全库 TDepictionTemplate 5,175 个：**2,569** 个没有 Operators 字段；**2,606** 个有；其中 1,832 含本类（70.3%）、774 不含。

**不带 SetToPose 的 774 个模板（有 Operators）**：

| 组成 | 模板数 |
|---|---:|
| 仅 1 个 `TCosmeticSkeletalAnimationOperatorDesc` | **767** |
| Halo 组合（4 个 `[Halo,Halo,Halo]` + 1 个 `[Halo,Halo]`，共 14 项） | **5** |
| AH-1 Sidewinder `#55675`：3 Hinge + MovementSound + RotorPorting | **1** |
| 仅 1 个 `TCosmeticMovementSoundOperatorDesc`（`#94264`） | **1** |
| 合计 | **774** |

### 3.2 含 SetToPose 的 1,832 模板里的共现（按模板数 / 项数）

| 同类算子 | 含该类的模板数 | 该类 Operators 项数 |
|---|---:|---:|
| `TCosmeticSetToPoseOperatorDesc` | 1,832 | 1,832 |
| `TCosmeticTurretOperatorDesc` | 1,267 | 1,876 |
| `TCosmeticMovementSoundOperatorDesc` | 1,831 | 1,831 |
| `TCosmeticMovementFXOperatorDesc` | 1,291 | 1,696 |
| `TCosmeticHingeOperatorDesc` | 279 | 1,436 |
| `TCosmeticChassisPortingDesc` | 1,260 | 1,260 |
| `TCosmeticStateDBWriterOperatorDesc` | 1,259 | 1,259 |
| `TCosmeticCaterpillarTrackOperatorDesc` | 776 | 776 |
| `TCosmeticWheelsOperatorDesc` | 487 | 487 |
| `TPointCloudProviderOperatorDesc` | 433 | 433 |
| `TCosmeticRotorPortingDesc` | 262 | 262 |
| `TCosmeticLaunchActionDesc` | 97 | 163 |
| `TCosmeticMvtCarouselOperatorDesc` | 38 | 38 |
| `TCosmeticDegatFXOperatorDesc` | 32 | 32 |

- 1,832 模板里有 **43 种**不同运算符组合。前几名（模板数）：302 = `SetToPose + MovementSound + MovementFX + Turret×2 + ChassisPorting + StateDBWriter + CaterpillarTrack`（8 项）；235 = `SetToPose + Hinge×5 + MovementSound`（7 项）；210 = `SetToPose + MovementSound + MovementFX + Turret + ChassisPorting + StateDBWriter + Wheels`（7 项）。
- 只有 SetToPose 自身是 100%；**没有任何其它类必配**（Turret 只有 69.2% 的这类模板有，Hinge 15.2%…）。
- 所有模板共现 Top：SetToPose 1,832、MovementSound 1,833、MovementFX 1,696、Turret 1,876、Hinge 1,439、Chassis 1,260、StateDB 1,259、Caterpillar 776、Skeletal 767、Wheels 487、PointCloud 433、Rotor 263、LaunchAction 163、MvtCarousel 38、DegatFX 32、Halo 14（项数，全库）。
- 引用数最高的算子对象：**#58991 1,832 第 1**；其后 `#58997` 1,263、`#59042` 776、`#59316` 545、`#59083` 500、`#58996` 487、`#59082` 479、`#59084` 433、`#59085` 433、`#58993` 409、`#59334` 384、`#94255` 372。

### 3.3 模板选择器 / 长度备注

- 1,832 个含本类模板中：**1,830** 用 `TWreckageAndLodSelector #58999`，**2** 用 `TDebugDepictionSelector #18562`（模板 `#56177`、`#113414` = HEMTT E3）。
- Operators 最长的是 `#55407`（19 项）；T-34 `#53658` 是 8 项；最短的含本类模板也有 3 项（98 个）。
- 唯一没有 MovementSound 的含本类模板是 `#53586`（`Unit_Strop_2 #19900`）；它也是 1,832 个里少数 7 项模板。

## 4. 引用链与单位覆盖

```
1,832 个 TDepictionTemplate（各 1 次 Operators[0] 引用 #58991）
 ├─ 1,831 个 ← TTimelyReceiverFactoryCarrier.DepictionTemplate（每模板 1 个；carrier 与模板 1:1）
 │     └─ TApparenceModelModuleDescriptor.Depiction（1,831 个模块；每 carrier 1 个）
 │           └─ 1 个单位（每模块 1 个；unit : module : carrier : template = 1:1:1:1）
 └─ 1 个孤儿：TDepictionTemplate #114918 ← carrier #114917（0 入边）
```

| 单位口径 | 单位数 | 说明 |
|---|---:|---|
| 全库 unit | **2,204** | `TUniteAuSolDescriptor` 对象；= csv 2,204 个 `unit` 名 |
| own ApparenceModel 路线 | **1,831**（83.1%） | 1,831 模板 ↔ 1,831 carrier ↔ 1,831 模块 ↔ 1,831 单位；每个 own 单位恰好 1 个模板 |
| 去运输 BFS（排除 `TransportListAvailableForSpawn`） | **1,832**（83.1%） | 多在 `Unit_AH1_Cobra_Sidewinder #20305`：它 `UpgradeRequire` → `Unit_AH1_Cobra #20304` → #30883 → #43782 → #55669；它自己的模板 `#55675` **无** SetToPose |
| 全边 BFS（含运输/升级） | **2,194**（99.5%） | 再多 362 个 ground combat 单位（仅靠运输列表转发；不是它们的 own 外观） |
| 全边仍不可达 | **10**（0.45%） | 均 ground combat；名单见下 |

- 单位分类（总数 / own / 去运输 BFS / 全边）：`vehicles/air` 850 / 849 / 850 / 850；`ground combat` 784 / 412 / 412 / 774；`support/recon` 328 / 328 / 328 / 328；`air defense` 159 / 159 / 159 / 159；`logistics` 83 / 83 / 83 / 83。
- own 1,831 的 Factory：8=398、13=323、7=264、9=232、3=195、10=188、11=166、12=65。
- 全边 BFS 的每单位可达本类模板数：0:10、1:705、2:629、3:418、4:264、5:122、6:56；去运输 BFS：0:372、1:1,046、2:519、3:216、4:47、5:4。**这不是各单位有多个外观**——单位会通过 `UpgradeRequire` / 运输列表串到别的单位；own 口径下 1,831 单位各 1 模板。
- 10 个完全不可达单位：`Unit_2eme_REP_FAMAS #18649`、`Unit_ATGM_Dragon #18717`、`Unit_CAN_85_Pathfinders #18864`、`Unit_Soldat_Allemand_Leger #19861`、`Unit_Soldat_Allemand_Leger_SOLO #19862`、`Unit_Soldat_Allemand_Lourd #19863`、`Unit_Soldat_US_Leger #19865`、`Unit_Soldat_US_Leger_SOLO #19866`、`Unit_Soldat_US_Lourd #19867`、`Unit_UK_85_Green_Jacket #20091`。
- 旧 bigmek 的 `units_using=2194` 与**全边 BFS**相同（老工具用图可达口径），不是 own 1,831；引用旧数时别混。

## 5. 典型样本

| 单位/样本 | unit id | ApparenceModel | carrier | template | Operators 数 | 说明 |
|---|---:|---:|---:|---:|---:|---|
| `Unit_T34_85M` | 19914 | 28611 | 41578 | **53658** | 8 | 主样本；`[0]=#58991` |
| `Unit_F16` | 20623 | 32810 | 45709 | 57325 | 7 | 固定翼：SetToPose + Hinge×5 + MovementSound |
| `Unit_2S15_Norov` | 18637 | 20920 | 34467 | 47379 | 9 | 同单位图还可经 UpgradeRequire 到 Unit #19827 的模板 #53204 |
| `Unit_AH1_Cobra` | 20304 | 30883 | 43782 | 55669 | 4 | SetToPose + Turret + MovementSound + RotorPorting |
| `Unit_2eme_REP` | 18648 | —（GroupeCombat） | 59217 | 81338 | 1 | **反例（无 SetToPose）**：步兵武器模板只有 1 个 SkeletalAnimationOperator #94255；适合 CSP-T4 |
| 孤儿 | — | — | 114917 | **114918** | 4 | `[#58991, #74559 Turret, #74517 MovementSound, #74534 RotorPorting]`；无主 |

T-34 的 8 个 Operators（全库范例）：`[0] TCosmeticSetToPoseOperatorDesc #58991`、`[1] Turret #59082 (tourelle1)`、`[2] Turret #58993 (tourelle2)`、`[3] StateDBWriter #59334`、`[4] ChassisPorting #59083`、`[5] CaterpillarTrack #59042`、`[6] MovementFX #58997`、`[7] MovementSound #59203`。

WSD 文本里它就是一个空体（rd_mod 的 `ztz85iia_axis_probe`，Type_85_IIA_CHI.unit.wsd:295–296）：

```
@object_41 TCosmeticSetToPoseOperatorDesc toplevel (
),
```

这也直观说明：它是**数据层没有内容的空壳**（是否只做运行时复位见 §2）。

## 6. 共享

- **#58991 被 1,832 个模板共用**（1,832 条入边，全部 `Operators[0]`）；它是引用数最高的算子对象。第二是 `#58997`（1,263）、第三 `#59042`（776）。
- **整条链并不共享**：1,831 个 in-use 模板 ↔ 1,831 carrier ↔ 1,831 ApparenceModel 模块 ↔ 1,831 单位，逐层 1:1（各 1,831 个不同对象；每单位只引用自己的一个模块）。所以不存在「多个单位共用一个带 SetToPose 的模板」。
- 但模板里的**其它 operator 对象仍大量共享**：`#58997` 1,263 模板、`#59042` 776、`#59316` 545、`#59083` 500、`#59082` 479…要改它们必须克隆。
- **#58991 没有可编辑字段**；共享带来的唯一含义是「不能删对象/不能改其类」。要做实验只能改 `TDepictionTemplate.Operators` 的列表（模板是单位私有的，见上）。
- 旧档/share_optional 标记：`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:213` 记 `1 | 2194 | 0 | share_optional`；`property_classification.json` 也标 visual_audio / share_optional。这里的「共享」是对象级事实，不表示原版工具建议「每次克隆」——克隆空对象没有任何可改内容。

## 7. 怎么用 / 怎么改

**0）入口（/unit 面包屑）**：`单位 → Modules['ApparenceModel'] → TApparenceModelModuleDescriptor → Depiction → TTimelyReceiverFactoryCarrier → DepictionTemplate → TDepictionTemplate.Operators[0] → TCosmeticSetToPoseOperatorDesc #58991`。T-34：`#19914 → #28611 → #41578 → #53658 → [0] #58991`。它**不是** Modules 项。

**1）打开它没有字段可改**：0 声明属性。不要找 PoseName/Bone/角度/动画键；想「让某骨骼摆某姿势」不能用这个类。

**2）改法只有对模板 `Operators` 列表做「增 / 删 / 换位」**：
- 没有必要克隆 #58991（克隆出来仍是空对象，行为预计一样）；复用这个全局 id 即可。
- 1,831 个在用模板的模板↔carrier↔ApparenceModel↔单位是 1:1；删除/插入该模板的 `Operators[0]` **只影响该单位的主外观**，不会像改共享算子那样扩散。模板里其它 operator 仍共享（见 §6），不要顺手改。
- `/unit` 对象页若已有 `remove_ref` / `add_ref` 按钮，可在模板 `Operators` 上操作；但**改列表长度/顺序**需确认当前写回工具支持（本轮只做只读分析，未验证）。
- 保守做法：先在 NDF 副本上做；或者克隆模板+carrier+ApparenceModel 再改引用（注意 1:1 链上还有单位指向，最后要把单位/模块引用换到克隆体）。
- **保持 `[0]` 是原版惯例**（1,832/1,832）。如果槽 3 确实在算子序列中做复位，把它放后面会覆盖前面 Turret/Hinge/Chassis 写好的变换；也**没测过**删掉/换位的实际表现（CSP-T1/T2）。

**3）新模板照抄 `[0]`**：新建载具/舰船/飞机主外观时，从现成模板克隆最稳：`Operators[0] = #58991`，再按需加 Turret/Hinge 等。是否必须放第 0 位不是 schema 约束（0 字段，无验证），但 1,832 个原版全如此。**它不是所有模板的必填项**：767 个 biped 动画模板、AH-1 #55675、5 个 Halo、1 个仅声音模板都没有。

**4）想真正设姿态，用别的类/资源**：
- 静态/绑定姿态：模型骨架/网格（`.Ase2NdfBin`/spk，不在 NDF）；
- 程序化关节：`TCosmeticHingeOperatorDesc`（`Axis→TInfoAxeRotation`）、`TCosmeticTurretOperatorDesc`（`ZAxisNode/YAxisNode` + 弧度限位）、`TCosmeticChassisPortingDesc`、`TCosmeticRotorPortingDesc`、`TCosmeticCaterpillarTrackOperatorDesc`、`TCosmeticWheelsOperatorDesc`；
- 步兵骨架：`TCosmeticSkeletalAnimationOperatorDesc`（`DefaultAnimationKey`/`AnimationFastAccessor`/`Torso`）。

**5）禁用/清理**：**不能**靠 `TDepictionDescriptor.DisabledOperators` —— 本类没有 `OperatorId`，全库 123,045 条禁用名（20 种）里没有它，30,362 条字符串中 `pose` 0 命中。数据层唯一办法是从模板 `Operators` 去掉引用。**不要删除 #58991 对象**（1,832 条引用会断）。如果只是复制/拼装，保留引用最省事。

**6）验证**：改前备份 NDF；按 §9 的 CSP-T1..T7 做单点实验（由 lead 的统一测试通道执行；本档案未启动游戏）。

## 8. 坑

1. **没有 PoseName/Bone**：0 属性，`key_fields=[]`。不要被中文旧译「装饰设置姿势操作符」或任务描述的猜测带偏；以 class_schema_all 的 property_count=0 与实例 props=[] 为准。也不要给 0 属性类塞新属性（NDF 严格 schema，越界属性不允许）。
2. **不是 Modules 项**：它是 `TDepictionTemplate.Operators` 的列表项。别到单位 Modules 找「姿态模块」。
3. **不要和真会动骨骼的类混淆**：SkeletalAnimationOperator（动画键/accessor/Torso）、HingeOperator（OperatedBone/Axis）、TurretOperator（ZAxisNode/YAxisNode/角度）、TorsoTwisterOperator（OperatedBone）。本类没有字段。
4. **别删 #58991**：它被 1,832 条引用/1,832 个模板共用；删对象、改类会把 1,831 个 own 单位的外观引用打断。它没有字段，「改它」只可能改引用列表。
5. **共享的是对象不是整条链**：1,831 条 in-use 链逐层 1:1；但模板内其它 operator 高度共享（#58997 1,263 模板、#59042 776、#59082 479…）。删/移 #58991 在模板层只影响该单位，别顺手改同列表的共享对象。
6. **1,832 模板含 1 个孤儿**：`#114918 ← #114917`（carrier 0 入边）。它计入 1,832，不要当真实单位样本。
7. **不是所有模板都有它**：774 个有 Operators 的模板不带（767 个单 SkeletalAnimation、5 个 Halo、AH-1 #55675、1 个仅 MovementSound 的 #94264）；2,569 个模板连 Operators 字段都没有。它不是通用必填标记。
8. **「1,832 direct units」不是 1,832 个 own 单位**：own ApparenceModel 路线只有 1,831；第 1,832 是 `Unit_AH1_Cobra_Sidewinder #20305` 经 `UpgradeRequire → #20304` 的图可达（它自己的 #55675 无 SetToPose）。全边 2,194 中另 362 个 ground combat 只靠运输转发可达，并不拥有这些外观（推测）。
9. **旧 `units_using=2194` 是图可达口径**，不是 own 1,831；不要直接当「使用它的单位数」。
10. **没有 OperatorId，也不能用 DisabledOperators 禁**：全库 9,139 条 `DisabledOperators` 属性（123,045 项、20 名）没有它；字符串里无 `pose`。唯一数据层开关是从 Operators 增删引用。
11. **`[0]` 是惯例，不是 schema**：1,832/1,832 在 `[0]`，但把 #58991 放别的位置没有原版样本；是否按顺序执行、槽 3 复位是否会覆盖前序算子尚未实测（CSP-T2）。
12. **它不完全 no-op**：虽然基类默认 6 槽几乎全是 `ret`，本类槽 3 = `0x148D480` 会调 `0x6A5C40` 把姿态缓冲写成单位阵（反汇编）。不要把它当纯空壳随便删；可见效果可能不大，但未实机验证。
13. **与其它算子没有硬绑定**：含本类模板里，除本类外没有 100% 必配的类（Turret 69.2%、Hinge 15.2%、MovementSound 99.9%）；不要假设「有 SetToPose 就一定有某类」。
14. **选择器有两类**：1,830 个 `TWreckageAndLodSelector #58999` + 2 个 `TDebugDepictionSelector #18562`（#56177、#113414）；不要以为都是 6 LOD 同选择器。
15. **schema_reference.json / UNIT_SCHEMA.md 搜不到不等于不存在**：它们是 0 属性类，不入 schema_reference/UNIT_SCHEMA；请看 `class_schema_all.json:2162`（objects 1, property_count 0）。
16. **旧浅层文档的「Operators [8 个：炮塔/姿态等骨骼驱动]」只是 T-34 列表的概称**：本类在 T-34 的 [0]，但它没有字段，不配置姿态。写说明时别把它当可配姿态。

## 9. 测试规格（全部 not_run）

> 由 lead 的统一测试通道执行；本档案未启动游戏、未改 NDF。每个实验只动一个变量，改前备份 NDF。

### CSP-T1 — 删除实验（必要性，P0）
- **状态**：not_run
- **做法**：备份 NDF；把 `Unit_T34_85M #19914` 主模板 `#53658.Operators` 第 0 项 `#58991` 删掉（其余 7 项顺序不动）。#53658 的 `模板↔carrier #41578↔ApparenceModel #28611↔#19914` 是 1:1，无其它外观复用；进游戏看 T-34 静止、移动、瞄准/开火与残骸切换。
- **预期/判读**：若槽 3 是每帧姿态复位，删掉后可能只是不再归零（绑定姿态/首帧初始化兜底 → 看不出差异），也可能出现上一实例残姿、炮塔角残留或 T-pose。若完全无差异 → 它不一定是必需的复位算子，可能是遗留/可选标记。记录 idle 姿态、炮塔/履带/悬挂、残骸切换、日志。

### CSP-T2 — 顺序实验（最关键，P0）
- **状态**：not_run
- **做法**：在 `#53658.Operators` 把 `[0]` 的 `#58991` 移到列表末尾（`[1..7]` 相对顺序不变）。#53658 只属 T-34。
- **预期/判读**：若算子按数组顺序执行且槽 3 先复位，则 Turret `#59082/#58993`、ChassisPorting `#59083`、CaterpillarTrack `#59042` 的变换先写入、随后被 SetToPose 清成单位阵 → T-34 的炮塔/履带/悬挂外观异常（全回中/回原）；若无差异 → 顺序不敏感（引擎可能单独先处理 SetToPose 或作用于另一缓冲）。记录炮塔瞄准/旋转、履带滚动、悬挂起伏。

### CSP-T3 — 加进 AH-1 Sidewinder 模板（P1）
- **状态**：not_run
- **做法**：`Unit_AH1_Cobra_Sidewinder #20305` 的 `#55675.Operators` 现在是 `[3×Hinge #74641–#74643, MovementSound #74517, RotorPorting #74534]`（5 项，#55675 只被 #20305 引用）。克隆模板后在 `[0]` 插 `#58991`（hinge 顺延到 `[1..3]`）。
- **预期/判读**：若 SetToPose 在序列前复位，AH-1 炮塔铰链/旋翼照常；若炮塔不走、旋翼异常或整体姿态崩 → 说明与 hinge/rotor 的顺序或共享状态有约束。记录炮塔 yaw/pitch、旋翼、声音。

### CSP-T4 — 加进 biped 动画模板（P1）
- **状态**：not_run
- **做法**：用 `Unit_2eme_REP #18648 → GroupeCombat #34545 → TWeaponModelHolder #47438 → GfxWeaponModel carrier #59217 → TDepictionTemplate #81338`（只含 1 个 `TCosmeticSkeletalAnimationOperatorDesc #94255`）。克隆模板 #81338 后在 `[0]` 插 `#58991`（SkeletalAnimation 到 `[1]`）。#81338 只被该 holder 引用。
- **预期/判读**：若复位作用于同一姿态缓冲且动画算子随后重写，站立/移动动画照常；若动画停/T-pose → SetToPose 与 biped 动画不兼容（也解释 767 个 biped 模板都不带它）。记录站立、行走、开火。

### CSP-T5 — 空对象身份实验（P2）
- **状态**：not_run
- **做法**：用写回工具克隆 `#58991` 成新对象 `#NEW`（0 属性，top 按原样）；把 T-34 模板 `#53658.Operators[0]` 从 #58991 改指 #NEW（#58991 本身不动）。
- **预期/判读**：若纯值/无状态，外观完全一致；若引擎按对象身份/共享引用缓存（无证据），可能只认原 #58991 或报错。记录 T-34 姿态是否一致、是否报错。

### CSP-T6 — DisabledOperators 名称实验（P2）
- **状态**：not_run
- **做法**：在 T-34 模板 `#53658` 的 high（或全部）`TDepictionDescriptor.DisabledOperators` 追加字符串 `'SetToPose'`；进游戏看 T-34 姿态。
- **预期/判读**：本类无 OperatorId、全库 123,045 条禁用名中 0 个相关；追加应无效果。若姿态复位失效/模型异常 → 说明引擎会按 class 名或其它名字匹配，记录看到的字符串与受影响部分。

### CSP-T7 — 状态残留实验（P2）
- **状态**：not_run
- **做法**：准备两份 NDF——T-34 模板带 #58991 / 删除 #58991。每份中令炮塔/底盘停在非默认角度（如瞄准侧面、履带滚动后），快速重复生成/销毁、切 LOD、进残骸再生成同一单位，观察新实例首帧姿态。
- **预期/判读**：若 SetToPose 每次生成/每帧清零，保留组新实例从默认姿态开始；删除组若复用旧缓冲，会出现上次炮塔角/履带姿态。若两组都一样 → 复位由别处（实例初始化/绑定姿态）负责，本类作用可忽略。

## 10. 未确定 / open questions

1. **槽 3 的调用时机与频率**：只在实例化/生成时一次，还是每帧、切 LOD、切残骸、重播动画时都调？调用方是否就是遍历 `TDepictionTemplate.Operators` 的第 3 个虚槽？尚未定位调用循环（只靠 RTTI/虚表对位+名称推断）。
2. **`0x6A5C40` 的 pose 对象是什么**：`[obj+0x10]/152` 的计数、`[obj+0x18]` 的 48 字节条目是不是骨骼局部变换？全部写单位阵是等价于绑定姿态，还是只清空临时姿态缓存？后续 `jmp 0x6A52F0` 做什么（刷新矩阵/包围盒）？
3. **删除/换位的运行后果（CSP-T1/T2）**：是否真能清掉已写入的炮塔/履带姿态、或产生跨实例残姿？若完全没效果，是否说明它只是遗留空壳？
4. **为什么 767 个 biped 动画模板、AH-1 #55675、5 个 Halo、1 个仅声音模板不带它？** biped 加它会怎样（CSP-T4）？是动画路径自己重置，还是模板作者省略？
5. **为什么所有 1,832 个模板都在 `Operators[0]`？** 是引擎硬契约、生成器惯例，还是巧合？全库没有反例。
6. **唯一对象全库共享**：克隆空对象替换引用是否完全等价（CSP-T5）？运行时对象 +4 的指针（factory 从 ctx+0xC 复制）是什么（descriptor/owner/回调）——0 属性不等于无内部状态。
7. **孤儿模板 #114918**（carrier #114917 无入边）怎么来的？它含 `[SetToPose, Turret #74559, MovementSound #74517, RotorPorting #74534]`，像某直升机删剩的；是否会加载/占资源？
8. **DisabledOperators 能否禁用（CSP-T6）**：本类没有 OperatorId，原版 20 种禁用名没有它；手工写 `'SetToPose'` 会不会按 class 名匹配？
9. **「Set to Pose」到底设哪个 pose**：从名字+identity 重置像清为默认/绑定姿态，但无直接证据；全库字符串 0 个 `pose`。它也可能只是历史命名。
10. **写回层面**：0 属性对象 `top=True`；现有 core 写回工具能否对 `Operators` 列表增删项（本轮只读，未验证）？需要 lead 测试通道确认。
11. **单位覆盖口径**：全边 BFS 2,194、去运输 1,832、own 1,831；旧档 `units_using=2194` 是哪种？本档案认为不能当「实际使用」；跨 UpgradeRequire/运输的图边是否应在全套档案统一剔除，需要定标准。
12. **异常分布**：全边下每单位可达 1–6 个含本类模板（0:10、1:705、2:629、3:418、4:264、5:122、6:56）——都是单位间引用串联的结果；没有看到它直接挂 SubDepiction/PylonSet（本类模板的上层只有 ApparenceModel 1,831 + 孤儿）。

## 11. 证据 / 来源 / 复核

**关键证据（全部可复算）**

- 126,019 对象 / 375 类 / 1,996 属性 / 5,175 `TDepictionTemplate` / 2,204 `TUniteAuSolDescriptor` / 30,362 字符串（`data/ndf/everything.ndfbin`）。
- 全库所有对象、所有 prop 的 List/MapList/Map 递归：指向 `#58991` 的引用 **1,832 条**，全部 `TDepictionTemplate.Operators`，全部 `[0]`；出边 0。
- 模板：含本类 1,832（1,832/5,175=35.4%；1,832/2,606=70.3%）；含本类模板合计 **13,381** 条 Operators 项（其余 774 模板 787 项）；不带本类的 774 = 767+5+1+1；2,569 个模板无 Operators 字段。
- 链：1,832 模板↔1,832 carrier 1:1；1,831 carrier←ApparenceModel 1:1；1,831 模块←单位 1:1；孤儿 `#114918←#114917`。own 单位 1,831；去运输 BFS 1,832（+Sidewinder UpgradeRequire）；全边 BFS 2,194（+362 运输）；缺 10（名单见 §4）。分类与 factory 见 `instance_stats`。
- 共现：见 §3.2；`TCosmeticTurretOperatorDesc` 1,267 模板（1,876 项）、`MovementSound` 1,831 模板（1,831 项）、`MovementFX` 1,291/1,696、`Hinge` 279/1,436…；组合 43 种。
- 无字符串绑定：`DisabledOperators` 9,139 条属性 / 123,045 项 / 20 名，没有 SetToPose；`n.strings` 30,362 条中 `pose` 0 命中。
- `archive/shelved/reverse_engineering/re_rtti.txt:15546–15547` 有 runtime/desc 两个 RTTI 名；exe RTTI 层次与 vtable 6 槽见 §2（槽 3 `0x148D480` 调 `0x6A5C40` 写单位阵；factory `0x014903D0` 只 new 8 字节；desc 注册 `0x0148F910`）。
- WSD 空体：`Type_85_IIA_CHI.unit.wsd:295–296`；11 个 rd_mod `.unit.wsd` 文件里有相同的空对象写法。
- 旧档：`UNIT_PROPERTY_SCHEMA.md:213`（1 / 2194 / 0 / share_optional）；bigmek `component_audit.json`（zh_class=装饰设置姿势操作符；count 1；prop_count 0；sample #58991）；`property_classification.json`（units_using 2194、visual_audio、share_optional）。
- 社区：WGRD-Mod-Toolkit `parameters/visuals.md`（41 行，只讲材质/纹理/动画 FileName，未提 Operators/本类）；rd_mod `DATA_MODEL.md:258–267,348`（列 Operators[] 与 6 类动画算子，未提 SetToPose）；2026-12-22 网络搜索 0 相关（负结果）。

**来源（详见 JSON `sources`，27 条）**：`docs/modules/DEEP_PLAN.md §2`；`data/reports/schema_reference.json`（无本类）；`data/schema/unit_schema/class_schema_all.json:2162`；`docs/UNIT_SCHEMA.md`；`docs/modules/03-visual.md:34,102`；`docs/modules/00-overview.md`；`docs/UNIT_AUTHORING_GUIDE.md:355–382`；`docs/NDF_DATA_GRAMMAR.md §1.3`；`data/ndf/everything.ndfbin`；`docs/modules/deep/TDepictionTemplate.*`；`TCosmeticSkeletalAnimationOperatorDesc.*`；`TCosmeticHingeOperatorDesc.*`；`TCosmeticTurretOperatorDesc.*`；`TCosmeticMovementSoundOperatorDesc.*`；`TCosmeticRotorPortingDesc.*`；`TCosmeticChassisPortingDesc.*`；`TCosmeticDegatFXOperatorDesc.*`；`archive/research/WGRD-Mod-Toolkit-src/.../parameters/visuals.md`；`archive/research/rd_mod-src/development/docs/DATA_MODEL.md`；`.../Type_85_IIA_CHI.unit.wsd`；`archive/shelved/reverse_engineering/re_rtti.txt`；`data/orig/WarGame3.exe.orig` 反汇编；`archive/shelved/docs/UNIT_PROPERTY_SCHEMA.md:213`；`archive/shelved/bigmek_data/schema/*`。

**复核命令**

```powershell
$env:PYTHONIOENCODING='utf-8'
$PY = 'C:\Users\sv1\.dsh\dsh-runtimes\dsh-primary-runtime\dependencies\python\python.exe'
& $PY core\ndf_explore.py class-objs TCosmeticSetToPoseOperatorDesc --limit 5  # 1 objects
& $PY core\ndf_explore.py props TCosmeticSetToPoseOperatorDesc                 # 0 declared properties
& $PY core\ndf_explore.py object 58991 --depth 1                               # props=[]
```

> 本档案只写 `data/modules/deep/TCosmeticSetToPoseOperatorDesc.json` 与本文；未改 NDF、未启动游戏。tests 为实验规格（全 `not_run`）；`open_questions` 12 条。
