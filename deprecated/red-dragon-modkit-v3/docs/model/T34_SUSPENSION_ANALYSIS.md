# T-34 悬挂骨骼分析

> 对象：`Unit_T34_85M` / `assets\3d\units\rda\t-34\t-34.ase2ndfbin`
> 数据：NDF 131544、SPK 骨架/权重、WarGame3.exe 字符串。
> 结论日期：2026-12-02。

## 1. 单位 NDF 里有什么

`Unit_T34_85M`（#19914）的模块：

- `MouvementHandler` → `TMouvementHandlerLandVehicleDescriptor`（#36088）
  - Maxspeed 2600
  - MaxAcceleration 1300
  - MaxDeceleration 2600
  - TempsDemiTour 5.0
  - 没有逐轮/逐骨骼配置
- `ApparenceModel`（#28611）→ carrier #41578 → depiction template #53658
  - Operators:
    - `TCosmeticTurretOperatorDesc`：`Tourelle_01` / `Axe_Canon_01`
    - `TCosmeticTurretOperatorDesc`：`Tourelle_02` / `Axe_Canon_02`
    - `TCosmeticChassisPortingDesc` → `TGfxDescriptorChassis`
    - `TCosmeticCaterpillarTrackOperatorDesc`：OperatorId `Tracks`
    - `TCosmeticWheelsOperatorDesc`（#58996）：只有 `OperatorId = 'Wheels'`
  - `TGfxDescriptorChassis`（#81244）：
    - SpringX/Y/Z、DamperX/Y/Z
    - SpringDamperMaxX/Y/Z
    - Operator_Translate_Vertical / Rotate_Pente / Rotate_Roulis
  - NDF 字符串里没有 `roue_elev_d1` / `roue_d1`；
    只有 `FX_Fumee_Roue_D1` 这类特效名。

→ **单位 NDF 没有逐轮定义“d1 固定、d2 悬挂”。**

## 2. 引擎里的硬编码名称

在 `WarGame3.exe` 中可读到：

- `Roue_Elev_D1 .. D9`
- `Roue_Elev_G1 .. G9`
- `Roue_D1 .. D17`
- `Roue_G1 .. G17`
- `Tourelle_01 .. 05`（另有 `Tourelle_0%1`）
- `Chenille_Droite_01/02`
- `Chenille_Gauche_01/02`

所以这是**引擎按骨骼名识别**，而且有明确的名字表和数量上限；
不是单位 NDF 里的逐骨骼配置，也不是无限命名。

## 3. T-34 骨架数据

`rig.json` 中：

| 骨骼 | parent | head X | 权重顶点 | 权重 Z 范围 |
|---|---|---:|---:|---:|
| roue_elev_d1 | chassis | 563.8 | 81 | 89.6 .. 224.0 |
| roue_elev_d7 | chassis | -638.2 | 70 | 72.8 .. 224.2 |
| roue_elev_d2 | -1（root） | 391.9 | 74 | 0.0 .. 210.2 |
| roue_elev_d3 | -1（root） | 180.4 | 47 | 0.0 .. 202.8 |
| roue_elev_d4 | -1（root） | -53.0 | 38 | 0.0 .. 203.2 |
| roue_elev_d5 | -1（root） | -256.5 | 66 | 0.0 .. 203.9 |
| roue_elev_d6 | -1（root） | -462.3 | 76 | 0.1 .. 204.3 |

说明：

- `d1/d7` 挂在 `chassis` 下，且权重顶点不包含履带底部（Z 最小 72–89）；
- `d2..d6` 是 root 骨，权重包含履带底部（Z 最小 0）；
- `roue_d1..d6` 是各自 `roue_elev_*` 的子骨，权重基本只覆盖轮子（Z 9..214），负责轮子自转。

## 4. 结论

1. 不是单位代码定义 `roue_elev_d1` / `roue_d2` 的悬挂差异。
2. 引擎按骨骼名称表识别轮组；
3. 具体“固定还是悬挂”由**骨架父子关系 + 顶点权重**决定：
   - `d1/d7` 挂 chassis、权重不含履带底部 → 端轮/固定轮；
   - `d2..d6` 为 root、权重含履带底部 → 可独立上下运动的悬挂轮。
4. 按坐标，`d1` 在前端（X≈+564），`d7` 在后端（X≈-638）。
   T-34 实车通常是后置主动轮、前置诱导轮，所以 d7 更像主动轮，d1 更像诱导轮；
   两者都固定在车体上，不参与 d2–d6 的悬挂行程。
5. 之前说“命名可无限扩展”需要修正：
   - 数据格式可以写更多骨骼；
   - 但引擎当前硬编码表只覆盖 D/G 1..9（elevation）和 1..17（rotation），
     并只认 Tourelle 01..05、履带 01..02。

## 5. 未完成

- 还没有反汇编确认引擎具体在哪一步使用这些名字；
- 4..9 号 elevation 的完整行为未做游戏实测；
- 但命名表/骨架证据足以确认不是 NDF 单位代码逐骨骼定义。


骨骼总表：[T34_BONE_HIERARCHY.md](T34_BONE_HIERARCHY.md)


跨车型验证：[TANK_WHEEL_HIERARCHY_COMPARISON.md](TANK_WHEEL_HIERARCHY_COMPARISON.md)
