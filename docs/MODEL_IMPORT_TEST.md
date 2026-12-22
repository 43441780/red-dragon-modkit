# 自建模型导入游戏测试（阶段 3，第一版）

> 目标：把 Blender 自建网格变成 Wargame 可加载的 SPK 几何，进游戏启动验证。
> 结论：**几何注入和游戏加载已走通；LOD/新单位路径仍未完成。**

## 1. 测试模型

来源：[tools/bigmek_blender_smoke.py](../tools/bigmek_blender_smoke.py)

- 底盘 + 炮塔 + 火炮 + 8 个负重轮
- Blender 导出 `exported/model3d/smoke.obj`
- 合并后 488 个顶点、932 个三角面

## 2. 导入器

[tools/bigmek_obj_inject.py](../tools/bigmek_obj_inject.py)

流程：

1. 从 Blender OBJ 读取 position / normal / UV / faces；
2. 变换到 Wargame 模型空间（X 前后、Y 左右、Z 上）；
3. 缩放到目标模型包围盒；
4. 使用目标 T-80 的原始 VBUF 布局（6 个 SUBP block、stride 32）；
5. 写入 position / normal / UV / BlW / BlIdx / atlas 载荷；
6. 重建 IBUF（zlib 压缩、delta 索引）；
7. 保留目标材质和 skeleton 索引，写入自建几何；
8. 与 pristine skeleton pack 一起 splice 成测试 `.dat`。

关键点：

- 目标 T-80 顶点布局：
  - `comp 2, off 0` = position
  - `comp 4, off 12` = normal
  - `comp 4, off 16` = BlW
  - `comp 4, off 20` = BlIdx
  - `comp 6, off 24` = UV
  - `comp 4, off 28` = atlas
- 测试模型使用刚性骨骼 `BlIdx=0`，`BlW=(255,0,0,0)`；
- 材质沿用原 T-80 第一个子网格的材质；
- 目标 `MultiMaterialMeshes` 子网格数量降为 1，避免旧履带/炮塔网格残留。

## 3. 生成产物

```text
exported/model3d/test_mesh.spk   149,946,396 bytes
exported/model3d/test_mesh.dat   211,230,720 bytes
```

验证 SPK：

```text
target: assets\3d\units\urss\t-80\t-80.ase2ndfbin
vertices: 488
triangles: 932
subparts: 1
max_index: 487
```

离线渲染：

![注入网格离线渲染](../exported/model3d/test_mesh_render.png)

## 4. 游戏测试

- 安装 `test_mesh.dat`，使用 blank profile；
- 游戏启动成功，主菜单 ≈ 843 MB；
- 兵工厂可进入，进程保持存活（≈ 885 MB）；
- 退出后还原 NDF/ZZ/profile，验证：
  - DataMap `True`
  - NDF 130278 / 131544 `True`
  - `dirty=false`

## 5. 游戏内视觉验证结果（失败）

第二轮尝试：

- 将同一测试网格注入 `T-80U` 高模路径，生成 `test_mesh_u.dat`；
- 兵工厂点击 T-80UK 卡片（T-80U 模型）；
- 游戏进程存活，但卡片模型预览区域为空白，未显示注入网格；
- 截图：`exported/ui_visualcard_card1.png`。

结论：**SPK 几何能被游戏加载（启动/兵工厂不崩溃），但当前注入网格的可见性/朝向/LOD 还有问题，不能算视觉通过。**

可能原因：
- 三角形绕序/法线导致背面剔除；
- 卡面加载的不是高模 LOD；
- 目标模型的 bbox/材质/骨骼引用与卡片实际模型链不一致；
- 注入的 `MultiMaterialMeshes`/子网格处理导致 draw call 为空。

## 6. 未完成 / 失败点

1. **兵工厂视觉预览空白**
   - 需要检查三角形绕序、法线、bbox、LOD 选择和 multi-material 记录；
   - 或者直接进战斗部署验证。

2. **兵工厂搜索/筛选不稳定**  
   自动输入 `T-80` / `t80` 后，搜索栏显示了字符串，但卡片选择落到了 T813 KOLOS 等其它卡，未能截到 T-80 卡面。  
   → 需要改进自动搜索/列表定位，或直接走战斗部署截图。

3. **LOD 未生成**  
   当前只替换高模 VBUF/IBUF；中模、低模、残骸模型仍是原版。  
   → 下一轮需要写 LOD 降面/替换链路。

4. **新单位路径未注册**  
   当前是“接管原 T-80 的 shipped path”，不是新建 `assets\3d\units\...` 模型并注册到 NDF。  
   → 阶段 3 后续：走 `add_new_model` 的新路径/新 NDF 资源链。

5. **骨骼仍继承原 T-80 骨架**  
   自建节点没有自定义骨骼层级；只用 rigid BlIdx 到已有骨骼。  
   → 阶段 4 统计命名规则后再做可扩展骨骼。

6. **材质/UV 继承**  
   未生成新材质与贴图集，使用原 T-80 材质。

## 6. 判定

阶段 3 **部分完成**：

- ✅ Blender 自建模型
- ✅ OBJ → Wargame SPK 几何注入
- ✅ VBUF/IBUF 重建
- ✅ 与 skeleton/材质索引兼容
- ✅ 测试 `.dat` 生成
- ✅ 游戏可启动加载
- ⬜ 游戏内视觉截图确认
- ⬜ 三 LOD
- ⬜ 新路径/新单位注册


## 7. 阶段 3 最终验证（拼装模型）

- 使用 `exported/bigmek/packages/accept_inplace_acc1/mesh_diy2.dat`；
- 兵工厂 T-80UK 卡面显示自定义拼装模型；
- 截图：`exported/ui_diyknown_card1.png`；
- 游戏正常启动/退出，NDF/ZZ/DataMap 已还原。

结论：

- **拼装 + 原路径接管：可用**
- **任意 Blender OBJ 原位替换 body：仍不稳定，作为后续限制**
