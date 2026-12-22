"""Locate the user's Wargame: Red Dragon installation.

Nothing in this project ships game files; every command that touches game data
needs the user's own copy.  The install directory can be provided with

* ``--game "C:\\path\\to\\WargameRedDragon"``
* the ``WRD_GAME_DIR`` environment variable
* the common default locations below (last resort).

The game keeps a chain of build layers under ``Data/WarGame/PC``::

    PC/<build>/NDF_Win.dat                  # logic data for one build
    PC/<prev-build>/<build>/ZZ_1.dat        # model/mesh resource pack for that build

The active build is the highest-numbered ``NDF_Win.dat`` layer (e.g. 131544);
its mesh/NDF packs are resolved by that build number.
"""
import os
import re

DEFAULTS = [
    r"C:\Program Files (x86)\Steam\steamapps\common\Wargame Red Dragon",
    r"C:\Program Files\Epic Games\WargameRedDragon",
    r"D:\Program Files\Epic Games\WargameRedDragon",
    r"D:\SteamLibrary\steamapps\common\Wargame Red Dragon",
    r"E:\SteamLibrary\steamapps\common\Wargame Red Dragon",
]

GAME_DIR = None  # set by the CLI (--game) before anything touches the game


def set_game_dir(path):
    global GAME_DIR
    GAME_DIR = os.path.abspath(path) if path else None


def game_dir():
    if GAME_DIR:
        return GAME_DIR
    env = os.environ.get("WRD_GAME_DIR")
    if env and os.path.isdir(env):
        return os.path.abspath(env)
    for cand in DEFAULTS:
        if os.path.isfile(os.path.join(cand, "WarGame3.exe")):
            return cand
    raise FileNotFoundError(
        "Wargame: Red Dragon installation not found. "
        "Pass --game <dir> or set WRD_GAME_DIR.")


def game_exe():
    path = os.path.join(game_dir(), "WarGame3.exe")
    if not os.path.isfile(path):
        raise FileNotFoundError("WarGame3.exe not found under %r" % game_dir())
    return path


def data_pc_dir():
    """``Data\\WarGame\\PC`` — root of the versioned game data packs."""
    path = os.path.join(game_dir(), "Data", "WarGame", "PC")
    if not os.path.isdir(path):
        raise FileNotFoundError("Data\\WarGame\\PC not found under %r" % game_dir())
    return path


def _build_number(name):
    m = re.fullmatch(r"(\d+)", name or "")
    return int(m.group(1)) if m else -1


def build_layers():
    """[(build_number, dir)] for every ``PC/<build>/NDF_Win.dat`` layer."""
    pc = data_pc_dir()
    out = []
    for name in os.listdir(pc):
        path = os.path.join(pc, name)
        if os.path.isdir(path) and os.path.isfile(os.path.join(path, "NDF_Win.dat")):
            out.append((_build_number(name), path))
    return sorted(out)


def active_build():
    layers = build_layers()
    if not layers:
        raise FileNotFoundError("no NDF_Win.dat build layers found")
    return layers[-1][0]


def active_ndf_pack():
    """``PC/<build>/NDF_Win.dat`` of the active build."""
    return os.path.join(data_pc_dir(), str(active_build()), "NDF_Win.dat")


def _find_resource_pack(build):
    """Find ZZ_1.dat belonging to ``build`` (lives in PC/<prev>/<build>/)."""
    pc = data_pc_dir()
    hits = []
    for root, dirs, files in os.walk(pc):
        if "ZZ_1.dat" not in files:
            continue
        if os.path.basename(root) == str(build):
            hits.append(os.path.join(root, "ZZ_1.dat"))
    if hits:
        return max(hits, key=os.path.getsize)
    # fallback: the largest ZZ_1.dat anywhere (usually a full resource pack)
    all_packs = []
    for root, dirs, files in os.walk(pc):
        if "ZZ_1.dat" in files:
            all_packs.append(os.path.join(root, "ZZ_1.dat"))
    if not all_packs:
        raise FileNotFoundError("no ZZ_1.dat resource pack found")
    return max(all_packs, key=os.path.getsize)


def active_pack():
    """Path of the active ZZ_1.dat (mesh pack) for the active build."""
    return _find_resource_pack(active_build())
