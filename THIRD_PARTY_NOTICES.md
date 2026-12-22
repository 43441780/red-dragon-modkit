# Third-party notices and attribution

> **v4.0.1 root notice (2026-12-22).** The MIT text below applies to software code only. Deep dossiers / statistics derived from the game or external sources are **not relicensed as MIT** (see `SOURCES_AND_THANKS.md`). The archived old model toolkit's full notices, including its runtime-dependency table, remain at `deprecated/red-dragon-modkit-v3/THIRD_PARTY_NOTICES.md`.

# Third-party notices and attribution

## 本项目与 ModdingSuite 的关系（重要）

**NDF / edat 格式实现基于 / 移植自开源项目
[ModdingSuite](https://github.com/is-consulting/moddingSuite)（MIT，
Copyright (c) 2021 Ian Staples）的格式实现与格式描述。**

当前 v4 `core/` 中的对应文件（2026-12-22 代码来源审计；方法见 `docs/CODE_PROVENANCE_AUDIT.md`）：

- `core/ndf.py`、`core/ndf_container.py`：编译版 NDF（CNDF）容器、
  `CLAS/PROP/STRG/TRAN/TOPO/IMPR/EXPR/CHNK/OBJE` 段、对象与值类型解析
  —— 对应 ModdingSuite 的 `NdfbinReader`；与旧 MIT 仓库 `model_tools/ndf.py` / `rdmodkit/ndf.py` 逐字/近同。
- `core/edat.py`、`core/edat_write.py`：edat (v1/v2) 容器格式与写回
  —— 对应 ModdingSuite 的 `Model/Edata/EdataHeader.cs` + `BL/EdataManager.cs`
  及其上游 Giovanni Condello 的 WargameEE DAT unpacker；来自旧 MIT 仓库 `model_tools/edat.py` / `rdmodkit/dat_write.py`。
- `core/ndf_edit.py`、`core/ndf_build.py` 等 NDF 修改/重建文件，以及 `core/` 中的模型/SPK 工具：多数直接继承自旧 `red-dragon-modkit` v3 的 MIT 代码（归档在 `deprecated/red-dragon-modkit-v3/`）。

其余 `core/*.py` 中的 v4 新写/低相似部分（网页服务器、单位模型、深档 KB、审计/导出器等，含随审计增加的脚本）是 v4 新写或在旧工具基础上扩展的代码。完整文件级相似度与许可审计结果见 `docs/CODE_PROVENANCE_AUDIT.md`；该审计是静态/启发式比对，不是法律意见。

本项目是**非官方**的独立实现，与 ModdingSuite 或其他被引用项目的作者无隶属关系，也未获其背书。按 MIT 许可要求，ModdingSuite 的版权声明与完整许可文本在下方予以保留。

## ModdingSuite (MIT)

This section describes the NDF/edat format implementation used by the project.
The code is an independent reimplementation for interoperability and contains
**no game code and no game assets**.  Format knowledge was obtained by reverse
engineering the game's data files and cross-checked against the following
open-source project:

- Repository: <https://github.com/is-consulting/moddingSuite>
- License: MIT
- Copyright: Copyright (c) 2021 Ian Staples
- What we use: the NDF ("CNDF") binary format description and the overall
  container layout (sections `CLAS/PROP/STRG/TRAN/TOPO/IMPR/EXPR/CHNK/OBJE`,
  object/value encoding) and the edat container format.  The original C# code
  was not copied; the Python modules are rewrites based on the format
  description.  The MIT notice is reproduced below because the format
  description and API design are derived from that project.

```
MIT License

Copyright (c) 2021 Ian Staples

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Other community projects consulted / cross-checked

These are referenced for format cross-checks and tool interoperability; no code
is included in this repository.

- ModdingSuite forks: <https://github.com/RemiGC/moddingSuite>,
  <https://github.com/TK3600/moddingSuite>, <https://github.com/enohka/moddingSuite>
  (MIT)
- Eugen Systems modding community documentation and format notes (various
  community authors) – thanks to everyone who published findings about the
  Eden/NDF/SPK formats.

## Runtime dependencies (archived v3 model toolkit only, not vendored here)

The current v4 unit editor (`core/table_server.py`, `core/bootstrap_local_data.py`, etc.) uses only the Python standard library. The following were dependencies of the **archived v3 model tools**, whose own notice remains in `deprecated/red-dragon-modkit-v3/THIRD_PARTY_NOTICES.md`:

| Package | License | Used for |
|---|---|---|
| numpy | BSD-3-Clause | vertex/index array math |
| pefile | MIT | parse `WarGame3.exe` PE headers before emulating the codec |
| unicorn | GPL-2.0 | CPU emulation used to run the game's own LZ+ entropy decoder |

`unicorn` is an optional runtime dependency: the decoder does **not** ship or
redistribute Unicorn or any part of the game.  Users install it themselves
(`pip install -r requirements.txt`).  If you redistribute a *binary bundle* that
includes Unicorn, you must comply with GPL-2.0 for that bundle.

## Game content

Wargame: Red Dragon and all of its data files, models, textures, names and
trademarks are the property of Eugen Systems.  This project only reads files
from a game installation the user already owns, for interoperability and
research.  Do not redistribute extracted game content; share only your own
modifications and scripts.
