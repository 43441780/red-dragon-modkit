# T-80X 新路径 + T-34 自制模型（2026-12-10）

## 1. 目标与结果

原始目标包含两件事：

1. T-34 自制模型在游戏内正常显示（车体/履带/承重轮/骨骼/材质）；
2. 新路径导入并让游戏正常调用。

T-34 原路径直接改新路径会在 `TMeshLifeOwner` 处崩溃
（详见 `NEWPATH_T34_ANALYSIS.md`）。最终采用稳定路径：

```text
T-80U → T-80X 新路径
把用户 T-34 自制模型放到 T-80X
T-80UK 卡片调用该新路径
```

游戏内截图：

```text
exported/ui_t80x_custom_card.png
```

结果：

```text
T-80UK 卡片显示用户 T-34 自制模型
新路径 T80X 被引擎加载
进程 alive
```

## 2. 新路径数据

```text
旧路径：GameData:/Assets/3D/Units/URSS/T-80U/T-80U.Ase2NdfBin
新路径：GameData:/Assets/3D/Units/URSS/T-80U/T-80X.Ase2NdfBin

旧 leaf：t-80u.ase2ndfbin
新 leaf：t-80x.ase2ndfbin

donor：usmc\lav_25\lav_25.ase2ndfbin
```

同步：

1. `mesh_all.spk` 新节点（index 5378）；
2. `skeleton_all.spk` + `skeleton_us.spk` 同长度 leaf 改名；
3. 11 层 NDF ASCII + OBJE UTF-16 wide；
4. texobject T-80U 路径同步。

先验证：

```text
T-80UK 显示 LAV-25
截图：exported/ui_t80uk_clean_card.png
```

说明新路径机制有效。

## 3. 用户 T-34 模型放到 T-80X

源：

```text
exported/model3d/t34_85/rig_user_export.json
```

实际模型：

```text
608 顶点 / 1120 三角
22 个轮组柱体
2 条履带
车体 + 炮塔 + 炮管
```

重定向到 T-80X：

- 权重按骨骼名映射到 T-80U skeleton block 3162；
- 材质改用 T-80U `Standard_1`，remap 49；
- 目标 T-80X 节点单 subpart；
- `rig_import.py` 写入新 mesh。

产物：

```text
exported/model3d/t34_85/rig_user_t80x.json
exported/_t80x_custom.spk
exported/_t80x_custom.dat
```

离线验证：

```text
subparts：1
vertices：608
triangles：1120
remap_len：49
errors：0
```

## 4. 游戏内验证

安装新路径 + 自定义 mesh 后：

- 兵工厂正常；
- T-80UK 卡片正常显示；
- 模型为用户 T-34 方块模型（履带/轮组/炮塔可见）；
- 截图：

```text
exported/ui_t80x_custom_card.png
```

## 5. 已知限制

- **T-34 原卡片本身仍不能直接指向新路径**：
  选 T-34 卡会崩在 `TMeshLifeOwner`；T-34 有共享 skeleton leaf、
  2-subpart 高模、LOD/texobject 组合等特殊条件。
- 当前成果把 T-34 模型挂到 **T-80UK 的新路径 T80X**；
  这是模型+新路径的可用交付，但不是“T-34 卡片原单位调用新路径”。
- 贴图仍使用 T-80U 材质，用户自定义花纹 TGV 没有绑定到这个材质。
- 轮组/履带静态显示已验证；战斗内运动未验证。

## 6. 复现命令

```bat
python tools\newpath_install.py build --build-mesh ^
  --old-ascii "GameData:/Assets/3D/Units/URSS/T-80U/T-80U.Ase2NdfBin" ^
  --new-ascii "GameData:/Assets/3D/Units/URSS/T-80U/T-80X.Ase2NdfBin" ^
  --old-leaf t-80u.ase2ndfbin --new-leaf t-80x.ase2ndfbin ^
  --anchor assets\3d\units\urss\t-80u ^
  --donor usmc\lav_25\lav_25.ase2ndfbin --tag t80x

python tools\newpath_install.py install --tag t80x

python tools\rig_import.py --rig exported\model3d\t34_85\rig_user_t80x.json ^
  --mesh-pack exported\_t80x_custom_base.spk ^
  --target "urss\t-80u\t-80x.ase2ndfbin" ^
  --skeleton-all exported\_newpath_build\skeleton_all.spk ^
  --skeleton-us exported\_newpath_build\skeleton_us.spk ^
  --base-dat exported\_newpath_build\pack.dat ^
  --out-spk exported\_t80x_custom.spk ^
  --out-dat exported\_t80x_custom.dat

python tools\install_build.py --pack exported\_t80x_custom.dat
```

最后必须：

```bat
python tools\newpath_install.py restore --tag t80x
python tools\install_build.py --status
```


## 7. 贴图试验（未成功）

把 T-80U 主贴图替换成花纹 TGV 后，再进入 T-80UK 卡面：

- T-80U 贴图 dat 条目已成功替换、可解码；
- 游戏内自定义模型仍显示为深色，没有出现花纹。

结论：

```text
TGV 编写/替换成功
游戏内材质仍未采用该贴图
```

与之前 T-34 花纹贴图试验一致，问题在材质/贴图绑定层，不在 TGV 编码。

## 8. 当前验证边界

已验证：

- T80X 新路径可加载；
- T80UK 卡面可显示用户 T-34 模型；
- 608 顶点/1120 三角/49 骨 remap 导入通过。

未验证：

- T-34 原卡片直接调用新路径；
- 自定义花纹在游戏内可见；
- 战斗内履带/轮组运动。


## 9. 红蓝像素迷彩（成功）

最终按用户要求做了红蓝高对比像素迷彩：

- 生成 2048×2048 红/蓝/白/黑像素块贴图；
- 写入 T-80U 主 TGV；
- 同时写入 mesh_all.ppk 中匹配的 T-80U 纹理代理条目
  （PPK entry 1364，64×64 DXT5）；
- T80X 自定义模型 + T80UK 卡面显示成功。

截图：

```text
exported/ui_t80x_redblue_card_clean2.png
```

这说明之前花纹贴图不显示，是因为只改了 TGV，没有同步纹理代理 PPK。
同时修改 TGV + PPK 后，游戏内可以看到红蓝迷彩。

当前游戏保持安装状态，可直接在游戏内查看 T-80UK。
