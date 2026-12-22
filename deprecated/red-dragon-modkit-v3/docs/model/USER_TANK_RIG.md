# 用户自定义坦克绑骨记录

来源：`exported/model3d/t34_85/t34_85.blend`（用户在 T-34 工程里新建的低模）
输出：`exported/model3d/t34_85/user_rigged/user_tank_rigged.blend`

## 绑定结果

- 骨架：`Tank_Armature`
- 骨骼：47 根
  - `chassis`
  - `tourelle_01`
  - `canon_01`
  - D/G 两侧各 11 根 `roue_elev_dN/gN`（升降/悬挂）
  - 对应 22 根 `roue_dN/gN`（轮子自转）
- 固定端轮：D/G 的 1、2、11 号，父级 `chassis`
- 悬挂轮：D/G 的 3–10 号，独立 root
- 履带组：
  - `立方体.001`（Y=+1.0，D 侧）组 1..11 改名为 `roue_elev_d1..d11`
  - `立方体.002`（Y=-1.65，G 侧）组 1..11 改名为 `roue_elev_g1..g11`
- 车体、炮塔、火炮分别 1.0 权重绑定 `chassis`、`tourelle_01`、`canon_01`

## 轮组映射

| 组 | D 侧对象 | G 侧对象 | 角色 |
|---:|---|---|---|
| 1 | 柱体.018 | 柱体.021 | 前上端轮（固定） |
| 2 | 柱体.017 | 柱体.020 | 前下端轮（固定） |
| 3 | 柱体.016 | 柱体.008 | 负重轮 |
| 4 | 柱体.015 | 柱体.007 | 负重轮 |
| 5 | 柱体.010 | 柱体.002 | 负重轮 |
| 6 | 柱体.009 | 柱体.001 | 负重轮 |
| 7 | 柱体.011 | 柱体.003 | 负重轮 |
| 8 | 柱体.012 | 柱体.004 | 负重轮 |
| 9 | 柱体.013 | 柱体.005 | 负重轮 |
| 10 | 柱体.014 | 柱体.006 | 负重轮 |
| 11 | 柱体.019 | 柱体.022 | 后上端轮（固定） |

## 姿态测试

```
炮塔 Z 30° → 最大位移 2.37
火炮 X 15° → 最大位移 3.44
roue_d3 Y 30° → 最大位移 2.81
履带 roue_elev_d3 Z 10° → 最大位移 1.11
```

绑定生效。

## 游戏导入尝试

- 把全部网格合并导出为 `user_tank.obj`
- 用现有 `bigmek_obj_inject.py` 注入 T-80U high body
- 生成 `user_tank_game.dat`
- 游戏启动、兵工厂进入均正常
- 但卡面显示巨大白色几何块，位置/缩放/材质不正确
- 原因：
  - 现有游戏导入器只传入静态几何，不创建自定义 skeleton/skin
  - 用户模型每侧 11 个轮组，而引擎名称表只覆盖 Roue_Elev_D/G1..9
  - 新模型路径/NDF 注册尚未接入
- 因此：**Blender 内绑定成功；游戏内仅做了几何注入尝试，未达到可玩/可验证悬挂状态。**


## 2026-12-09 导出/重映射

新增 `tools/blender_rig_export.py`，直接把用户 `.blend` 导出成 rig JSON：

```text
exported/model3d/t34_85/user_rigged/user_tank_rigged.blend
→ exported/model3d/t34_85/rig_user_export.json
```

实际导出：

```text
608 顶点 / 1120 三角 / 47 骨
22 个轮组柱体
2 条履带网格（各 116 顶点 / 234 三角）
车体 + 炮塔 + 炮管方块
```

用户 rig 的轮组名是 `roue_elev_d/g1..11`，T-34 block 1941 只有 `1..7`。
当前测试把 d8..d11 / g8..g11 折叠到 d4..d7 / g4..g7，未知骨回退 chassis。

单 subpart 测试目标：

```text
exported/_base_mesh_t34_single.spk
→ 用户模型导入
→ exported/_user_tank_single.spk
→ exported/_user_tank_single.dat
```

离线验证：608 顶点 / 1120 面 / 0 error。仍是覆盖 T-34 路径的测试包，游戏内
选中/截图与正式新路径尚未完成。


## 2026-12-09 游戏内验证

安装：

```text
exported/_user_tank_single.dat
```

兵工厂搜索 `t-34`，选中 `T-34/85`，用户 Blender 坦克在游戏内显示：

- 方块车体
- 炮塔/炮管
- 22 个轮组
- 两条履带

截图：

```text
exported/ui_user_tank_final.png
```

说明用户 `.blend` → rig JSON → 目标骨骼映射 → 单 subpart SPK → 游戏显示
链路已打通。游戏文件测试后已恢复 pristine。
