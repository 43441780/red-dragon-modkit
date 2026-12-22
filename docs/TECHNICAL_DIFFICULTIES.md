# 当前技术难点与已知限制

版本：`2.0.0`
更新：2026-12-02

本文记录本次骨骼 / 模型导入导出工作中已经证实的事实、失败案例和尚未解决的问题。不要把本文的“可用”理解为“任意模型/任意骨架都可以”。

## 1. skeleton pack 容器层：已解决

已确认 skeleton 数据存放在两个 SPK 合集包：

```text
skeleton_all.spk
skeleton_us.spk
```

不是单文件、不是每单位一个文件。

header +176：

```text
u32 table_offset
u32 table_size
u32 skeleton_count
u32 block_base       (+188)
u32 block_bytes      (+192)
```

表项：

```text
u32 block_offset     (相对 block_base)
u32 block_size
```

新增 block 时必须同时更新：

```text
+180 table_size
+184 count
+188 block_base
+192 block_bytes
文件大小/段指针
```

验证过：只加表项指向原 block 不卡载入；只追加未被引用的 block 也不卡载入；两者一起且新 block 被引用时，早期版本卡载入，根因后来定位为 dictionary 重建，而不是 block 本身。

## 2. dictionary 不能重建，只能同长度原地改

这是最重要的硬约束。

失败做法：

```text
解析 dictionary -> 重建 -> 重新拼接 pack
```

结果：

```text
游戏卡在“载入中”
```

可行做法：

```text
在原始字节中同长度替换名称
```

M1 的路径名还有目录节点压缩：

```text
\m1_abrams
  .ase2ndfbin
```

所以在 `skeleton_all.spk` 中：

- 完整 leaf 匹配不到；
- 必须找到目录节点 `\m1_abrams`；
- 同长度改成 `\m1_abramx`；
- skeleton_us 仍是完整 leaf，单独改名。

`newpath_install.py` 已加入这条 fallback。

## 3. 克隆 skeleton block：可用

已验证：

- M1 60 骨 skeleton block；
- 克隆到新 sk_idx 3540 / 2127；
- 新路径节点指向新 sk_idx；
- 新路径 mesh + NDF；
- 游戏内 CMD M1 ABRAMS 卡面正常；
- 实战部署成功；
- 战场单位可见、可移动。

这说明：

```text
新 skeleton 表项 + 新 block + 新路径
→ 引擎可以读取并渲染
```

但这是“完全相同结构”的克隆。

## 4. 新增骨骼 / 改名骨骼：仍未解决

### 4.1 新增第 50 根骨

在 T-80U 49 骨 block 上追加 `custom_gun`：

- block 能解析；
- 主菜单正常；
- 兵工厂卡面模型不可见。

### 4.2 改名 `fake`

保持 49 骨，仅把 `fake` 改名为 `custom_gun2`：

- 卡面正常；
- 战斗部署后单位不可见。

### 4.3 结论

不是 skeleton 包压不进去；是引擎侧的骨骼名称/顺序/数量、mesh BlIdx/BlW、材质 SkinningRemapping 和动画绑定没有同步。

需要继续研究：

1. 引擎是否有骨骼名称表/预编译槽位；
2. mesh 的 BlIdx 是否必须引用原有名称/索引；
3. 材质 SkinningRemapping 的完整重写方式；
4. 新增骨骼是否需要同步动画通道。

## 5. 骨骼矩阵语义：未完全掌握

block 中每根骨有 3 组 48 字节矩阵：

```text
world
local
inverse bind
```

实验：

- 把全部顶点绑到 `custom_gun`，矩阵复制 chassis → 巨大黑色面；
- 复制 bone16 矩阵 → 仍巨大/不可读；
- 只改一根骨的矩阵，兵工厂卡面可能完全不变（被 bind pose/其他矩阵覆盖）；
- 局部改绑 488 个顶点 → 未绑顶点与已绑顶点之间的三角形被拉成长条。

结论：

```text
骨骼矩阵不是简单世界变换
```

绑定空间、坐标系、逆绑定矩阵必须一起正确，且运动验证必须在战斗/部署中做，不能只看兵工厂静态卡面。

## 6. mesh 导入：自动绑定是“刚性绑定”

`bigmek_obj_inject.py` / `model_io_v2.py import-obj` 当前行为：

- 读取 OBJ 顶点/法线/UV/三角形；
- 按目标子部件 bbox 归一化；
- 所有顶点：

  ```text
  BlIdx = 0
  BlW   = 255
  ```

- 保留目标材质的 SkinningRemapping；
- 默认把一个 subpart 折叠成单 subpart。

因此：

- 可以让自建网格显示；
- 但整个网格刚性跟随一根骨；
- 不会自动产生车体/炮塔/轮子多骨权重；
- 目标 subpart 选择错误或材质不匹配时，会出现块状/无纹理/比例异常。

## 7. OBJ 导出：IBUF 必须走 delta 解码

早期 `export_obj.py` 直接读 u16 索引，对 M1 这类 IBUF 会得到：

```text
65534 / 65535 restart 标记和 delta 值
```

导致 `index out of range`。

v2 导出器改用：

```text
ibuf.triangles()
```

已实测 M1 新路径：

```text
2 subparts
14292 vertices
11590 triangles
```

可正常写出 OBJ。

## 8. 部署/测试自动化：卡需双击

Wargame 单位面板：

- 单击卡：打开卡面详情，不进入部署；
- 双击卡：进入部署选择；
- 点蓝色部署区：部署，资金减少；
- 之后才进入“设定目的地位置”。

只单击会表现为“进入移动指令但资金不变/无单位”，这是测试脚本常见误判。

## 9. 发布包安全限制

- 发布包不包含游戏原始资产、NDF 或完整 dat；
- 工具中的路径常量默认指向本地项目目录；
- 使用前备份、使用后 `restore`；
- skeleton 修改必须保持同长度原地替换。

## 10. 下一步建议

1. 解析引擎骨骼名称/绑定表，确认为什么改名会破坏战斗渲染；
2. 实现 mesh 多骨权重导入（按 Blender vertex group 写 BlIdx/BlW）；
3. 完善材质/SkinningRemapping 自动同步；
4. 把矩阵 3 组语义做成离线姿态预览器；
5. 增加 deployment 自动化的双击/部署区检测。
