"""Install a build (mesh archive and/or NDF) into the game, with backup and verification.

    python tools\\install_build.py --pack exported\\_addnode_dat.dat
    python tools\\install_build.py --ndf  exported\\NDF_Win_point.dat
    python tools\\install_build.py --restore            # put the pristine files back
    python tools\\install_build.py --status             # compare game files with the backups

Every install keeps `exported\\<name>.preinstall` next to the backup so an unexpected state can
still be recovered; `--restore` uses the pristine `*.orig` copies.
"""
import hashlib
import os
import shutil
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
GAME = r"D:\Program Files\Epic Games\WargameRedDragon"
PC = os.path.join(GAME, "Data", "WarGame", "PC")
PACK_DST = os.path.join(PC, "130278", "131544", "ZZ_1.dat")
NDF_DST = [os.path.join(PC, "130278", "NDF_Win.dat"),
           os.path.join(PC, "131544", "NDF_Win.dat")]
PACK_ORIG = os.path.join(ROOT, "exported", "ZZ_1_131544.orig")
NDF_ORIG = os.path.join(ROOT, "exported", "NDF_Win_131544.orig")


def md5(path):
    with open(path, "rb") as fh:
        return hashlib.md5(fh.read()).hexdigest()


def status():
    rows = [("ZZ_1.dat", PACK_DST, PACK_ORIG)]
    for i, p in enumerate(NDF_DST):
        rows.append(("NDF_Win.dat[%d]" % i, p, NDF_ORIG))
    for name, cur, orig in rows:
        ok = os.path.isfile(cur) and os.path.isfile(orig) and md5(cur) == md5(orig)
        print("%-18s %-8s %s" % (name, "pristine" if ok else "MODIFIED", cur))
    return 0


def restore():
    shutil.copyfile(PACK_ORIG, PACK_DST)
    for p in NDF_DST:
        shutil.copyfile(NDF_ORIG, p)
    print("restored pristine: pack + %d NDF copies" % len(NDF_DST))
    return status()


def install_pack(src):
    if not os.path.isfile(src):
        raise SystemExit("missing %s" % src)
    shutil.copyfile(PACK_DST, PACK_DST + ".preinstall")
    shutil.copyfile(src, PACK_DST)
    ok = md5(src) == md5(PACK_DST)
    print("pack installed: %s (%d bytes, md5 match %s)" % (PACK_DST, os.path.getsize(PACK_DST), ok))
    return ok


def install_ndf(src):
    if not os.path.isfile(src):
        raise SystemExit("missing %s" % src)
    for p in NDF_DST:
        shutil.copyfile(p, p + ".preinstall")
        shutil.copyfile(src, p)
    ok = all(md5(src) == md5(p) for p in NDF_DST)
    print("ndf installed: %d copies (%d bytes, md5 match %s)"
          % (len(NDF_DST), os.path.getsize(src), ok))
    return ok


def main():
    args = sys.argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 1
    if args[0] == "--status":
        return status()
    if args[0] == "--restore":
        return restore()
    if args[0] == "--pack":
        return 0 if install_pack(args[1]) else 1
    if args[0] == "--ndf":
        return 0 if install_ndf(args[1]) else 1
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
