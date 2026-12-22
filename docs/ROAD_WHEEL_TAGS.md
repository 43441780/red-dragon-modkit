# 负重轮 / 履带标签到底定义在哪？

> 结论（2026-12-22 复核）：**负重轮没有 NDF“标签”定义，也不是单位表里的每轮字段。**
> 它靠**模型骨架的骨骼名**：`Roue_D1..D17` / `Roue_G1..G17`（自转轮）和
> `Roue_Elev_D1..D9` / `Roue_Elev_G1..G9`（悬挂/仰角枢轴），以及
> `Chenille_Droite_01..02` / `Chenille_Gauche_01..02`（履带）。
> 这些名字的**识别名单硬编码在 `WarGame3.exe`** 里；NDF 只描述“用哪个外观 operator + 悬挂参数”，
> 不逐轮指定 `d1/d2`。

## 1. NDF 里能查到什么

- `TUniteAuSolDescriptor.Modules` → `ApparenceModel` → `TDepictionTemplate` 的 `Operators` 里有外观算子：
  - `TCosmeticChassisPortingDesc` → `TGfxDescriptorChassis`：`SpringX/Y/Z`、`DamperX/Y/Z`、`SpringDamperMaxX/Y/Z`、`Operator_Translate_Vertical / Rotate_Pente / Rotate_Roulis`。这是**车体/悬挂整体**的参数。
  - `TCosmeticCaterpillarTrackOperatorDesc`（`#59042`）：`OperatorId = 'Tracks'`，776 个模板使用；T-34 的 depiction `#53658` 就有它。
  - `TCosmeticWheelsOperatorDesc`（`#58996`）：**整个对象只有一个字段 `OperatorId = 'Wheels'`**，没有骨骼名数组、没有轮径/数量/顺序字段。全库 487 个引用槽；T-34 当前没有它（旧文 `T34_SUSPENSION_ANALYSIS.md` §1 的 `#58996` 是旧列表，已被深档纠正）。
- 对 `data/ndf/everything.ndfbin` 的 STRG 全量扫描：匹配 `roue|chenille` 的字符串只有 6 条：
  `CriticalEffectModule_Chenilles`、`CriticalEffectModule_Roues`、`FX_Fumee_Roue_G1`、`FX_Fumee_Roue_D1`、`FX_Fumee_Chenille_G1`、`FX_Fumee_Chenille_D1` —— **没有 `roue_d1`、`roue_elev_d2` 这类骨名**。
- T-34 单位 NDF（`Unit_T34_85M` / `#19914`）没有逐轮配置；其运动模块只有 `Maxspeed/MaxAcceleration/MaxDeceleration/TempsDemiTour` 等整机参数。

## 2. 引擎里能查到什么（`WarGame3.exe` 静态只读）

旧轮组分析在 EXE 中找到了以下名称/名字表：

| 名称组 | 数量/后缀 | 含义 |
|---|---|---|
| `Roue_Elev_D1 .. D9` / `Roue_Elev_G1 .. G9` | 每侧 1..9 | 悬挂仰角枢轴骨（`elev`） |
| `Roue_D1 .. D17` / `Roue_G1 .. G17` | 每侧 1..17 | 自转的轮子骨 |
| `Chenille_Droite_01..02` / `Chenille_Gauche_01..02` | 左右各 1..2 | 履带 |
| `Tourelle_01..05` | 1..5 | 炮塔（对照） |

本次从 `data/orig/WarGame3.exe.orig` 直接回查也看到字符串出现：`Roue_D1` 11 次、`Roue_G1` 12 次、`Roue_Elev_D1` 1 次、`Roue_Elev_G1` 1 次、`Chenille_Droite` 3 次。`Roue_Elev_D1` 在 VA `0x4EE848`、`Roue_Elev_G1` 在 `0x4EE8B4` 被注册引用。

深档 `TCosmeticWheelsOperatorDesc` 的 EXE 分析（§4）还给出：
- 该类的运行时 builder 会遍历全局名表的 3 组 × 10 个 bone-name token，在 mesh 的骨骼表里查询；
- 每帧 update 按车辆位移计算轮子转角，轮径来自 **mesh bbox 的硬算**，不是 NDF 字段；
- 所以“轮子标签”的真相是：**模型骨架里的 bone name + EXE 的硬编码名单 + 骨架父子/顶点权重**。
  具体哪只轮是固定端轮、哪只是悬挂轮，由骨架父子关系和顶点权重决定。

## 3. 对“绿潭市赛区”的说明

工作区里没有“绿潭市赛区”这个 NDF 名称；按上下文这里按“履带式车体 / 底盘（chassis/suspension）”理解：

- 车体整体有 NDF 可编辑参数：`TGfxDescriptorChassis`（弹簧、阻尼、上下/俯仰/侧倾算子）等；
- 单个负重轮没有独立的 NDF 标签；`chassis` 是骨架里的父骨名，`Roue_Elev_*` / `Roue_*` 是子骨名；
- 要改轮组布局/数量，改的是**模型骨架与权重**，并受 EXE 的 D/G 1..9（elev）、1..17（wheel）名字表上限约束；改 NDF 里的单位字段不会定义新的负重轮。

## 4. 依据与延伸

- [modules/deep/TCosmeticWheelsOperatorDesc.md](modules/deep/TCosmeticWheelsOperatorDesc.md)（§3.2、§4.2、§4.3、§9 第 9/10 条）
- [modules/deep/TCosmeticCaterpillarTrackOperatorDesc.md](modules/deep/TCosmeticCaterpillarTrackOperatorDesc.md)
- [modules/deep/TGfxDescriptorChassis.md](modules/deep/TGfxDescriptorChassis.md)
- [T34_SUSPENSION_ANALYSIS.md](T34_SUSPENSION_ANALYSIS.md)（§2–§4 的骨名/骨架结论；§1 的 Wheels 列表以深档为准）
- [TANK_WHEEL_HIERARCHY_COMPARISON.md](TANK_WHEEL_HIERARCHY_COMPARISON.md)、[MODELING_GUIDE.md](MODELING_GUIDE.md)
- 本次只读复核：`everything.ndfbin` STRG 扫描、EXE 字符串计数、`#58996` 对象属性（只有 `OperatorId`）。

> 这是对游戏数据的社区逆向结论，不代表 Eugen Systems 官方文档；静态读出的名字表/地址仅用于互操作研究。
