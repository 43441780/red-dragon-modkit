# 导出与导入

> **项目声明**：本项目由 **DSH（DeepSeek Harness，AI 编码代理）主导制作**，代码、文档与逆向工作绝大部分由 DSH 完成；作者本人对代码几乎不懂，只负责授权、需求方向与审核。项目仍在完善中，可能存在各种 BUG，请以实验性工具的心态使用，并先备份游戏文件与存档。

## 模型导出（v0.1 已实现）

```bash
python -m rdmodkit --game "<游戏目录>" export-model \
    "<游戏目录>\Data\WarGame\PC\130278\131544\ZZ_1.dat" \
    "urss\t-80\t-80.ase2ndfbin" \
    -o t80.obj
```

输出：
- `t80.obj`：每个子部件一个 `o <name>_<i>`，含 `v` / `vn` / `vt` / `f`
- `t80.mtl`：占位材质（`material_<idx>`），因为网格包里的材质是索引，贴图在
  `texobject.ndfbin` 的纹理组里；贴图导出在路线图中

坐标：游戏数据 Z 轴向上、单位约等于厘米；`--scale 0.01` 可换成米，
`--up-axis y` 可换成 Y 轴向上（Unity/glTF 习惯）。

常用参数：

| 参数 | 说明 |
|---|---|
| `--filter TEXT`（`list-models`） | 按路径子串过滤模型 |
| `--scale F` | 缩放所有顶点 |
| `--up-axis z\|y` | 输出坐标轴 |
| `--no-normals` / `--no-uv` | 不导出法线/UV |

```bash
# 先列出模型路径
python -m rdmodkit list-models "<...>\ZZ_1.dat" --filter "us\m1a2"

# 也可以先把 mesh_all.spk 导出来，后续导出更快
python -m rdmodkit dat-extract "<...>\ZZ_1.dat" mesh_all.spk -o mesh_all.spk
python -m rdmodkit list-models mesh_all.spk --filter "m1a1"
```

## 为什么必须用本机游戏 exe？

顶点位置/法线/UV 是 LZ+ 熵编码的 SUBP 流。重新实现熵编码器成本极高，而游戏 exe
里就有解码函数且 exe 无重定位。本工具用 Unicorn 模拟执行
`WarGame3.exe` 的 `0x5E5B40` / `0x5E5A70` 两个入口，逐字节得到与游戏一致的结果。
因此：

- 必须安装游戏（或至少有 `WarGame3.exe`）并设置 `--game` / `WRD_GAME_DIR`
- 本仓库不分发 exe，也不包含它的副本
- 只解码模型顶点流，不触碰反作弊/网络功能

## 模型导入：现状与路线图

**v0.1 不提供命令行导入功能**，原因（详见 `HOW_WE_UNPACKED.md` §6）：

1. 把自定义模型写进**已有**出厂模型路径（接管/takeover）在游戏里可行：
   网格节点、顶点缓冲、材质引用都可以替换，骨架沿用原模型；
2. 把模型放到**全新路径**已经做到"引擎不崩、卡片能加载"，但材质/贴图会渲染成
   黑色剪影——新路径的材质/纹理组注册链路尚未完全定位；
3. 克隆全新单位 + 卡组序列化还存在稳定性问题（档案会崩）。

路线图：

- [ ] OBJ → 引擎顶点流编码器（位置/法线/UV/索引 + SUBP 分块）
- [ ] 接管式替换（安全、现有 mod 已验证）
- [ ] 新路径材质/纹理组注册（黑色剪影根因）
- [ ] 新单位克隆 + 卡组/档案安全写入
- [ ] 纹理组导出（texobject → DDS/PNG）

在这些完成之前，请把本仓库当成**只读分析 + 导出工具**使用，不要在联机对局中使用
未经充分验证的改写包。
