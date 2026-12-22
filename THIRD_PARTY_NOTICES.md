# Third-party notices and attribution

> v4 alpha root notice. The old model toolkit's full notices (including the MIT text of ModdingSuite and runtime dependencies) are archived at `deprecated/red-dragon-modkit-v3/THIRD_PARTY_NOTICES.md`. For our additional sources and thanks see `SOURCES_AND_THANKS.md`.

# Third-party notices and attribution

## 本项目与 ModdingSuite 的关系（重要）

**本项目基于 / 移植自开源项目
[ModdingSuite](https://github.com/is-consulting/moddingSuite)（MIT，
Copyright (c) 2021 Ian Staples）的 NDF/edat 格式实现与格式描述。**

具体来说，以下模块的格式知识与实现思路来自 ModdingSuite：

- `rdmodkit/ndf.py`、`rdmodkit/ndf_container.py`：编译版 NDF（CNDF）容器、
  `CLAS/PROP/STRG/TRAN/TOPO/IMPR/EXPR/CHNK/OBJE` 段、对象与值类型解析
  —— 对应 ModdingSuite 的 `NdfbinReader`
- `rdmodkit/dat.py`、`rdmodkit/dat_write.py`：edat (v1/v2) 容器格式
  —— 对应 ModdingSuite 的 `Model/Edata/EdataHeader.cs` + `BL/EdataManager.cs`
  及其上游 Giovanni Condello 的 WargameEE DAT unpacker

SPK 网格包、VBUF/SUBP/LZ+ 顶点流、OBJ 导出等部分是在 ModdingSuite 之外
独立逆向并实现的。

本项目是**非官方**的 Python 重实现，与 ModdingSuite 作者无隶属关系，也未获其
背书。按 MIT 许可要求，原项目的版权声明与完整许可文本在下方予以保留。

## ModdingSuite (MIT)

This project is an independent reimplementation for interoperability.  It
contains **no game code and no game assets**.  Format knowledge was obtained by
reverse engineering the game's data files and was cross-checked against the
following open-source project:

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

## Runtime dependencies (not vendored here)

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

