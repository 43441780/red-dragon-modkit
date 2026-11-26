"""red-dragon-modkit — Wargame: Red Dragon data/format toolkit.

Pure-python readers (and a small writer) for the containers and formats used by
Eugen Systems' Wargame: Red Dragon:

* ``edat`` / ``edat2`` .dat containers  (``rdmodkit.dat``)
* compiled NDF ("CNDF") .ndfbin files    (``rdmodkit.ndf_container`` / ``ndf``)
* .spk mesh / skeleton packs             (``rdmodkit.spkmesh`` / ``spk_dict``)
* compressed vertex streams (LZ+ / SUBP) (``rdmodkit.lzplus`` / ``geom``)

The model exporter (``python -m rdmodkit export-model``) turns a game model into
Wavefront OBJ.  It needs a local, legally-owned copy of the game because the
TLZ+ entropy decoder in ``lzplus_emu`` executes the game's own codec routine
inside a Unicorn CPU emulator; no game code or data is distributed with this
project.

This is an independent reimplementation; the NDF reader follows the format
description of the MIT-licensed ModdingSuite project (see THIRD_PARTY_NOTICES.md).
"""

__version__ = "0.1.0"
__all__ = ["dat", "ndf_container", "ndf", "spkmesh", "spk_dict", "geom", "lzplus"]
