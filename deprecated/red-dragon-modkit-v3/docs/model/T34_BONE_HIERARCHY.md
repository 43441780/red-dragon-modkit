# T-34/85 骨骼层级

![骨骼父子图](../exported/model3d/t34_85/bone_tree.png)

共 46 根骨骼，14 个根骨。

```text
- `chassis` #0  head=(-0.0, -0.0, -0.0)
  - `fake` #1  head=(-0.0, -0.0, -0.0)
  - `fx_stress_02` #2  head=(439.3, -33.1, 308.0)
  - `fx_stress_03` #3  head=(-628.2, 238.9, 348.7)
  - `roue_elev_d1` #4  head=(563.8, 283.9, 156.2)
    - `roue_d1` #5  head=(563.8, 283.9, 156.2)
  - `roue_elev_d7` #6  head=(-638.2, 287.3, 145.6)
    - `roue_d7` #7  head=(-638.2, 287.3, 145.6)
  - `roue_elev_g1` #8  head=(563.8, -283.9, 156.2)
    - `roue_g1` #9  head=(563.8, -283.9, 156.2)
  - `roue_elev_g7` #10  head=(-638.2, -287.3, 145.6)
    - `roue_g7` #11  head=(-638.2, -287.3, 145.6)
  - `tourelle_01` #12  head=(90.5, 0.0, 370.8)
    - `axe_canon_01` #13  head=(317.3, 0.0, 480.0)
      - `canon_01` #14  head=(317.3, 0.0, 480.0)
        - `fx_tourelle1_tir_01` #15  head=(1139.5, 0.0, 480.0)
    - `fx_stress_01` #16  head=(-1.0, -97.6, 581.8)
    - `tourelle_02` #17  head=(-215.4, 90.3, 592.6)
      - `axe_canon_02` #18  head=(-222.3, 90.6, 658.2)
        - `canon_02` #19  head=(-222.3, 90.6, 658.2)
          - `fx_tourelle2_tir_01` #20  head=(43.7, 90.6, 658.2)
- `chenille_droite_01` #21  head=(-0.0, -0.0, -0.0)
  - `fx_fumee_chenille_d1` #22  head=(-337.6, 283.9, -0.0)
- `chenille_gauche_01` #23  head=(-0.0, -0.0, -0.0)
  - `fx_fumee_chenille_g1` #24  head=(-337.6, -283.9, -0.0)
- `particle view 001` #25  head=(-0.0, -64.3, -0.0)
- `roue_elev_d2` #26  head=(391.9, 285.1, 101.6)
  - `roue_d2` #27  head=(391.9, 285.1, 101.6)
- `roue_elev_d3` #28  head=(180.4, 285.1, 101.6)
  - `roue_d3` #29  head=(180.4, 285.1, 101.6)
- `roue_elev_d4` #30  head=(-53.0, 285.1, 101.6)
  - `roue_d4` #31  head=(-53.0, 285.1, 101.6)
- `roue_elev_d5` #32  head=(-256.5, 285.1, 101.6)
  - `roue_d5` #33  head=(-256.5, 285.1, 101.6)
- `roue_elev_d6` #34  head=(-462.3, 285.1, 101.6)
  - `roue_d6` #35  head=(-462.3, 285.1, 101.6)
- `roue_elev_g2` #36  head=(391.9, -285.1, 101.6)
  - `roue_g2` #37  head=(391.9, -285.1, 101.6)
- `roue_elev_g3` #38  head=(180.4, -285.1, 101.6)
  - `roue_g3` #39  head=(180.4, -285.1, 101.6)
- `roue_elev_g4` #40  head=(-53.0, -285.1, 101.6)
  - `roue_g4` #41  head=(-53.0, -285.1, 101.6)
- `roue_elev_g5` #42  head=(-256.5, -285.1, 101.6)
  - `roue_g5` #43  head=(-256.5, -285.1, 101.6)
- `roue_elev_g6` #44  head=(-462.3, -285.1, 101.6)
  - `roue_g6` #45  head=(-462.3, -285.1, 101.6)
```

## 观察

- `chassis` 下的固定轮：`roue_elev_d1/g1/d7/g7`，各自带一个 `roue_*` 子骨负责轮子自转。
- 独立悬挂轮：`roue_elev_d2..d6`、`g2..g6` 都是 root，各自带 `roue_*` 子骨。
- 履带：`chenille_droite_01`、`chenille_gauche_01` 也是 root，带烟雾特效子骨。
- 炮塔/火炮：`tourelle_01 → axe_canon_01 → canon_01 → fx_tourelle1_tir_01`，副炮塔同理。

这解释了实际观察：
固定端轮直接挂在 chassis 下，所以不参与悬挂；
中间负重轮是独立 root，可做上下行程；
`roue_d*` 只负责轮子旋转。

引擎 exe 中还存在 `Roue_Elev_D1..D9` / `Roue_D1..D17` 等硬编码名称表，
所以“按名称无限扩展”不成立，当前只支持表中的编号范围。
