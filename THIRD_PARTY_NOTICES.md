# Third-party notices and attribution

This project is an independent, clean-room style reimplementation of readers for
Eugen Systems' Wargame data formats.  It contains **no game code and no game
assets**.  Format knowledge was obtained by reverse engineering the game's data
files and was cross-checked against the following open-source project:

## ModdingSuite (MIT)

- Repository: <https://github.com/is-consulting/moddingSuite>
- License: MIT
- Copyright: Copyright (c) 2021 Ian Staples
- What we use: the NDF ("CNDF") binary format description and the overall
  container layout (sections `CLAS/PROP/STRG/TRAN/TOPO/IMPR/EXPR/CHNK/OBJE`,
  object/value encoding).  `rdmodkit/ndf.py`, `rdmodkit/ndf_container.py` are
  independent Python implementations written from that format description; the
  original C# code was not copied.  The MIT notice is reproduced below because
  the format description and API design are derived from that project.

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
