# red-dragon-modkit

**Wargame: Red Dragon 数据格式工具包 / Wargame: Red Dragon data-format toolkit**

> ## ⚠️ 项目声明（务必先读）
>
> - **本项目由 DSH（DeepSeek Harness，AI 编码代理）主导制作**：代码、文档、格式逆向
>   与测试绝大部分由 DSH 完成。
> - **作者本人对代码几乎不懂**，只负责提供授权、需求方向、测试反馈与"指指点点"；
>   不能对代码质量做技术担保。
> - 项目**仍在完善中**，可能存在各种 BUG、不完整功能或错误结论；遇到问题欢迎提
>   Issue，但请以"实验性工具"的心态使用，**使用前务必备份游戏文件与存档**。
> - 本项目按 **MIT** 协议、以"现状"提供，不附带任何担保。

纯 Python 实现的《战争游戏：红龙》(Wargame: Red Dragon) 资源包读取与模型导出工具：
解开 `.dat` (edat) 容器、解析编译版 NDF (`.ndfbin`)、读取 `.spk` 网格包与骨架包，
并把游戏模型导出为 **Wavefront OBJ / MTL**。

> ⚠️ 本项目不包含任何游戏代码或游戏素材。使用前请自备合法购买的游戏副本；
> 导出/修改的游戏资源仅供个人学习和模组制作，请勿再分发。

## 来源与致谢：基于 ModdingSuite

**本项目基于/移植自开源项目
[ModdingSuite](https://github.com/is-consulting/moddingSuite)（MIT，
Copyright (c) 2021 Ian Staples）的 NDF/edat 格式实现与格式描述**。
ModdingSuite 是 Wargame 系列（含红龙）的 .NET 模组工具，本项目把其中的
NDF（CNDF）对象解析、edat 容器格式等用 Python 重写，并扩展到
SPK 网格包、VBUF 顶点流解码与 OBJ 导出。

- 原项目代码版权归 ModdingSuite 作者所有（MIT 许可）；本项目是**非官方**的
  Python 重实现，与 ModdingSuite 作者无隶属关系，也未获其背书；
- 按 MIT 许可要求，原项目的完整 MIT 许可文本与版权声明已保留在
  [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md)；
- 早期社区工作（如 Giovanni Condello 的 WargameEE DAT unpacker 等）
  一并致谢，详见 `THIRD_PARTY_NOTICES.md`。

## 功能状态

| 功能 | 状态 |
|---|---|
| `.dat` (edat/edat2) 容器读取、条目列表、导出 | ✅ 已实现 |
| `.dat` 容器写回（替换条目并更新 MD5/偏移） | ✅ 已实现（库层面） |
| 编译版 NDF (`CNDF`) 解析：段/类/属性/字符串/对象/值类型 | ✅ 已实现 |
| NDF 字符串/对象改写、克隆对象 | 🧪 研究代码（未包含在 v0.1 CLI） |
| `.spk` 网格包：字典、材质表、子部件、顶点/索引缓冲 | ✅ 已实现 |
| 骨架包（skeleton_all / skeleton_us）读取 | ✅ 已实现 |
| 压缩顶点流 (LZ+ / SUBP) 解码 | ✅ 已实现（需本机游戏 exe） |
| 模型导出 OBJ + MTL | ✅ 已实现 |
| 纹理/贴图导出 | 🧪 路线图 |
| 模型导入（OBJ → 游戏） | 🧪 研究阶段（见 `docs/EXPORT_IMPORT.md`） |

## 安装

```bash
python -m pip install -r requirements.txt
```

- Python 3.10+
- 需要本机安装 Wargame: Red Dragon（解码压缩顶点流时会在 Unicorn 模拟器里执行
  游戏自己的 LZ+ 解码函数；不读游戏代码以外的内容，也不分发游戏文件）
- 游戏目录可用 `--game` 或环境变量 `WRD_GAME_DIR` 指定

## 快速开始

```bash
# 1. 查看游戏数据层
python -m rdmodkit --game "D:\Program Files\Epic Games\WargameRedDragon" game-info

# 2. 列出当前活动网格包里的模型
python -m rdmodkit list-models "C:\...\PC\130278\131544\ZZ_1.dat" --filter "urss\t-80"

# 3. 导出 T-80 模型（OBJ + MTL）
python -m rdmodkit export-model "C:\...\PC\130278\131544\ZZ_1.dat" ^
    "urss\t-80\t-80.ase2ndfbin" -o t80.obj

# 4. 查看 NDF 文件摘要
python -m rdmodkit ndf-info "C:\...\PC\130278\131544\NDF_Win.dat"

# 5. 从 dat 里导出某个内部文件（如 mesh_all.spk / everything.ndfbin）
python -m rdmodkit dat-extract "C:\...\PC\130278\131544\ZZ_1.dat" mesh_all.spk -o mesh_all.spk
```

也可以先用 `dat-extract` 把 `mesh_all.spk` 导出来，之后对 `.spk` 直接操作，速度更快。

## 技术文档

- **[docs/HOW_WE_UNPACKED.md](docs/HOW_WE_UNPACKED.md)** — 我们是如何解开这些包的：
  edat 容器、CNDF/NDF、SPK 网格包、VBUF/SUBP/LZ+ 顶点流、骨架包、纹理组（texobject）、
  NDF 中的模型路径注册，逐层讲清楚。
- **[docs/FORMATS.md](docs/FORMATS.md)** — 格式速查（字段偏移、段名、记录布局）。
- **[docs/EXPORT_IMPORT.md](docs/EXPORT_IMPORT.md)** — 导出/导入流程、限制与路线图。
- **[docs/LEGAL.md](docs/LEGAL.md)** — 版权、互操作性说明、素材再分发红线。
- **[docs/PUBLISHING.md](docs/PUBLISHING.md)** — 如何把本仓库发布到 GitHub。

## 目录结构

```
rdmodkit/
  dat.py            edat (v1/v2) 容器读取
  dat_write.py      容器写回（替换条目）
  ndf_container.py  编译版 NDF 容器（CNDF：zlib/TOC/段）
  ndf.py            NDF 对象/属性/值解析
  spkmesh.py        .spk 网格/骨架包读取
  spk_dict.py       字典树解析
  lzplus.py         LZ+ 熵解码封装
  lzplus_emu.py     在 Unicorn 中执行游戏自带解码函数
  geom.py           顶点流解码（位置/法线/UV/图集）
  ibuf.py           索引缓冲解码（差分 uint16 流）
  model_export.py   OBJ/MTL 导出
  cli.py            命令行入口
docs/               技术原理与格式文档
```

## 许可

- 本项目代码：**MIT**（见 [LICENSE](LICENSE)）
- 参考项目 **ModdingSuite**（MIT, Copyright (c) 2021 Ian Staples）的格式说明与许可声明：
  见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)
- 运行时依赖：numpy (BSD-3)、pefile (MIT)、unicorn (GPL-2.0，需自行安装)

## English summary

A small, dependency-light Python toolkit that reads Wargame: Red Dragon data
containers (edat `.dat`), compiled NDF (`.ndfbin`) files, and `.spk` mesh packs,
and exports game models to Wavefront OBJ.  The LZ+/SUBP vertex decoder reuses
the local game executable inside a Unicorn emulator; no game code or assets are
included.  Licensed MIT.  **Based on the MIT-licensed ModdingSuite project**
(<https://github.com/is-consulting/moddingSuite>, Copyright (c) 2021 Ian
Staples) for the NDF/edat format research; this is an unofficial Python
reimplementation and is not endorsed by the original authors.
See THIRD_PARTY_NOTICES.md.  Not affiliated with or
endorsed by Eugen Systems.
