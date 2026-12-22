# 示例：自制 T-34 方块坦克

这是作者用自己的 Blender 制作的低模坦克，用于验证 Blender → rig JSON → 游戏 SPK 的完整链路。

## 文件

| 文件 | 说明 |
|---|---|
| `user_tank_rigged.blend` | Blender 源文件，含网格、Vertex Group、Armature |
| `user_tank_rigged.glb` | GLB 预览/交换格式 |
| `rig_user_export.json` | 从 Blender 导出的 rig JSON（608 顶点 / 1120 三角 / 47 骨） |
| `rig_user_t80x.json` | 为 T-80X 新路径重映射骨骼后的 rig JSON |
| `redblue_camo_preview.png` | 红蓝像素迷彩预览 |
| `t80uk_redblue.png` | 游戏内 T-80UK 卡面截图 |

## 模型构成

- 方块车体
- 方块炮塔/炮管
- 22 个轮组柱体
- 2 条履带网格
- 47 根骨骼（用户命名）

## 说明

- 这是**用户自制低模**，不是原版 T-34 资产；
- 炮塔和炮管最初由自动流程补成方块；
- 游戏内验证是 T-80X 新路径 + T-80UK 卡面；
- T-34/85 原卡片新路径仍未打通；
- 仅供学习和模组研究，不要再分发游戏原始资产。

## 相关文档

- `docs/model/T80X_CUSTOM_MODEL.md`
- `docs/model/MODEL_ASSET_AUDIT.md`
- `docs/model/NEWPATH_T34_ANALYSIS.md`
