"""One-command install/restore of a brand-new model path (validated recipe).

The recipe (proven in-game for M35_Mod_C, see docs/RE_FILEREAD_INVENTORY.md 51-52):

  1. pack mesh_all.spk  : add a dictionary node for the new path (prebuilt spk passed in)
  2. pack skeleton_all.spk / skeleton_us.spk : rename the donor leaf to the new leaf
     (same length, in-place bytes -> no offsets change)
  3. NDF (every layered NDF_Win.dat) : patch the ASCII STRG path *and* the UTF-16 wide copy
     stored in the OBJE section (this is what registers the runtime wide name)
  4. pack texobject ndfbin (every layered ZZ_1.dat that still references the old path)

    python tools\\newpath_install.py build          # build patched artifacts under exported\\_newpath_build
    python tools\\newpath_install.py install        # install into the live game (refuses if not pristine)
    python tools\\newpath_install.py test           # run tools\\run_b5_test.ps1 against the built pack
    python tools\\newpath_install.py restore        # put every file back
    python tools\\newpath_install.py status

Defaults are the M35_Mod_C case; override with the options below.
"""
import argparse
import hashlib
import os
import shutil
import struct
import subprocess
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, os.path.join(ROOT, "tools"))
import edat
import ndf_container
import spk_dict
import spkmesh

GAME = r"D:\Program Files\Epic Games\WargameRedDragon"
PC = os.path.join(GAME, r"Data\WarGame\PC")
EXPORTED = os.path.join(ROOT, "exported")
BUILD = os.path.join(EXPORTED, "_newpath_build")
PACK_BASE = os.path.join(EXPORTED, "ZZ_1_131544.orig")
PACK_ORIG = os.path.join(EXPORTED, "ZZ_1_131544.orig")
PACK_DST = os.path.join(PC, r"130278\131544\ZZ_1.dat")
MESH_SPK = os.path.join(EXPORTED, "_newpath.spk")
PACK_ENTRIES = {
    "mesh": r"pc\mesh\pack\gfxdescriptor\mesh_all.spk",
    "skel_all": r"pc\mesh\pack\gfxdescriptor\skeleton_all.spk",
    "skel_us": r"pc\mesh\pack\gfxdescriptor\skeleton_us.spk",
}

DEFAULT_OLD_ASCII = "GameData:/Assets/3D/Units/US/M35_Cargo/M35_Cargo.Ase2NdfBin"
DEFAULT_NEW_ASCII = "GameData:/Assets/3D/Units/US/M35_Cargo/M35_Mod_C.Ase2NdfBin"


def md5_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def wide_of(ascii_path):
    """GameData:/Assets/3D/... -> GameData:Assets\\3D\\... (the OBJE UTF-16 form)."""
    return ascii_path.replace(":/", ":").replace("/", "\\")


def parse_args(argv):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=["build", "install", "test", "restore", "status"])
    ap.add_argument("--old-ascii", default=DEFAULT_OLD_ASCII)
    ap.add_argument("--new-ascii", default=DEFAULT_NEW_ASCII)
    ap.add_argument("--old-leaf", default=None, help="pack dictionary leaf (lower case)")
    ap.add_argument("--new-leaf", default=None)
    ap.add_argument("--pack-base", default=PACK_BASE)
    ap.add_argument("--mesh-spk", default=MESH_SPK)
    ap.add_argument("--build-mesh", action="store_true",
                    help="generate the new mesh node with tools/p3_new_path.py")
    ap.add_argument("--anchor", default=None,
                    help="pack dictionary anchor directory (build-mesh)")
    ap.add_argument("--donor", default=None, help="pack dictionary donor leaf (build-mesh)")
    ap.add_argument("--tag", default="newpath")
    ap.add_argument("--cardx", type=int, default=545)
    ap.add_argument("--cardy", type=int, default=113)
    return ap.parse_args(argv)


def derive_leaves(args):
    if args.old_leaf is None:
        args.old_leaf = args.old_ascii.rsplit("/", 1)[-1].replace(".Ase2NdfBin", ".ase2ndfbin").lower()
    if args.new_leaf is None:
        args.new_leaf = args.new_ascii.rsplit("/", 1)[-1].replace(".Ase2NdfBin", ".ase2ndfbin").lower()
    if len(args.old_leaf) != len(args.new_leaf):
        raise SystemExit("leaf names must have equal length (%d vs %d)"
                         % (len(args.old_leaf), len(args.new_leaf)))
    return args


def ndf_paths():
    """All layered NDF_Win.dat files, plus the backup tag used for restore."""
    out = []
    for dirpath, dirnames, filenames in os.walk(PC):
        for fn in filenames:
            if fn.lower() == "ndf_win.dat":
                p = os.path.join(dirpath, fn)
                tag = os.path.basename(dirpath)
                out.append((tag, p))
    out.sort()
    tags = [t for t, _ in out]
    if len(set(tags)) != len(tags):
        # disambiguate with parent dir
        fixed = []
        for tag, p in out:
            parent = os.path.basename(os.path.dirname(p))
            fixed.append((parent + "_" + tag, p))
        out = fixed
    return out


def rename_dictionary_leaves(spk_bytes, old_leaf, new_leaf):
    data = bytearray(spk_bytes)
    spk = spkmesh.Spk(data=bytes(data))
    off, size, count = spk.sections["Dictionary"]
    nodes = spk_dict.parse(bytes(data), off, size)
    n = 0
    for node in nodes:
        if node.group != 0:
            continue
        leaf = node.name.rsplit("\\", 1)[-1]
        if leaf.lower() != old_leaf:
            continue
        ob = leaf.encode("latin-1")
        nb = new_leaf.encode("latin-1")
        if len(ob) != len(nb):
            raise SystemExit("leaf length mismatch for %r" % leaf)
        idx = node.raw.find(ob)
        if idx < 0:
            raise SystemExit("leaf bytes not found in node raw")
        data[node.start + idx:node.start + idx + len(ob)] = nb
        n += 1
    if n == 0:
        # Skeleton packs may use a compressed directory node: e.g. directory
        # "\\m1_abrams" with child ".ase2ndfbin".  Rename the directory part.
        old_base = old_leaf[:-len(".ase2ndfbin")]
        new_base = new_leaf[:-len(".ase2ndfbin")]
        old_dir = "\\" + old_base
        new_dir = "\\" + new_base
        if len(old_dir) != len(new_dir):
            raise SystemExit("directory rename length mismatch: %r -> %r" % (old_dir, new_dir))
        for node in nodes:
            if node.group != 0 and node.name == old_dir:
                idx = node.raw.find(old_dir.encode("latin-1"))
                if idx >= 0:
                    data[node.start + idx:node.start + idx + len(old_dir)] = new_dir.encode("latin-1")
                    n += 1
    if n == 0:
        raise SystemExit("no dictionary node with leaf %r" % old_leaf)
    return bytes(data), n


def check_pristine():
    ok = True
    for name, path, want in (
        ("exe", os.path.join(GAME, "WarGame3.exe"), os.path.join(EXPORTED, "WarGame3.exe.orig")),
    ):
        if not os.path.exists(path) or not os.path.exists(want) or md5_file(path) != md5_file(want):
            print("NOT PRISTINE:", name, path)
            ok = False
    for tag, p in ndf_paths():
        bak = os.path.join(EXPORTED, "_ndfL_%s.orig" % tag)
        if os.path.exists(bak) and md5_file(p) != md5_file(bak):
            print("NOT PRISTINE: NDF layer", tag, p)
            ok = False
    if os.path.exists(PACK_ORIG) and md5_file(PACK_DST) != md5_file(PACK_ORIG):
        print("NOT PRISTINE: pack", PACK_DST)
        ok = False
    return ok


def build_mesh_spk(args):
    """Generate the new mesh node with tools/p3_new_path.py and extract mesh_all.spk."""
    if not args.anchor or not args.donor:
        raise SystemExit("--build-mesh needs --anchor and --donor")
    prev = None
    if os.path.exists(os.path.join(EXPORTED, "_newpath.spk")):
        prev = open(os.path.join(EXPORTED, "_newpath.spk"), "rb").read()
    out_dat = os.path.join(BUILD, "p3_mesh.dat")
    cmd = [sys.executable, os.path.join(ROOT, "tools", "p3_new_path.py"),
           args.anchor, args.new_leaf, args.donor, out_dat]
    print("building new mesh node:", " ".join(cmd))
    subprocess.run(cmd, check=True, cwd=ROOT)
    generated = open(os.path.join(EXPORTED, "_newpath.spk"), "rb").read()
    # keep the generated spk for reference, restore the previous _newpath.spk
    out_spk = os.path.join(EXPORTED, "_newpath_%s.spk" % args.new_leaf.replace(".", "_"))
    open(out_spk, "wb").write(generated)
    if prev is not None:
        open(os.path.join(EXPORTED, "_newpath.spk"), "wb").write(prev)
    # extract mesh_all.spk from the spliced dat (same bytes, but proves the dat is sane)
    c = edat.EdatContainer(out_dat)
    f = [x for x in c.files if (x.path or x.name or "").lower().endswith("mesh_all.spk")][0]
    mesh = c.read(f)
    c.close()
    real = os.path.join(EXPORTED, "_generated_mesh.spk")
    open(real, "wb").write(mesh)
    print("generated mesh spk:", real, len(mesh), "bytes (kept", out_spk + ")")
    return real


def build(args):
    args = derive_leaves(args)
    if args.build_mesh:
        args.mesh_spk = build_mesh_spk(args)
    old_wide, new_wide = wide_of(args.old_ascii), wide_of(args.new_ascii)
    os.makedirs(BUILD, exist_ok=True)
    print("== pack ==")
    c = edat.EdatContainer(args.pack_base)
    blobs = {}
    for key, entry in PACK_ENTRIES.items():
        f = [x for x in c.files if (x.path or x.name).lower() == entry.lower()][0]
        blobs[key] = c.read(f)
    c.close()
    # skeleton renames
    # Shared leaves (e.g. T-34 exists under RDA/POL/URSS/NK) cannot be renamed
    # by leaf alone: keep the original skeleton nodes and rely on the new mesh
    # node's existing sk_idx.  The mesh node is still new; NDF/texobject are
    # patched below.
    try:
        sk_all, n1 = rename_dictionary_leaves(blobs["skel_all"], args.old_leaf, args.new_leaf)
    except SystemExit as e:
        print("skeleton_all rename skipped:", e)
        sk_all, n1 = blobs["skel_all"], 0
    try:
        sk_us, n2 = rename_dictionary_leaves(blobs["skel_us"], args.old_leaf, args.new_leaf)
    except SystemExit as e:
        print("skeleton_us rename skipped:", e)
        sk_us, n2 = blobs["skel_us"], 0
    print("skeleton_all: renamed %d node(s)" % n1)
    print("skeleton_us : renamed %d node(s)" % n2)
    # mesh spk: verify it contains the new leaf
    mesh = open(args.mesh_spk, "rb").read()
    sp = spkmesh.Spk(data=mesh)
    new_leaf_bytes = args.new_leaf.encode("latin-1")
    if new_leaf_bytes not in mesh:
        raise SystemExit("mesh spk does not contain the new leaf")
    print("mesh spk: %d bytes, contains new leaf" % len(mesh))
    paths = {
        "mesh": os.path.join(BUILD, "mesh_all.spk"),
        "skel_all": os.path.join(BUILD, "skeleton_all.spk"),
        "skel_us": os.path.join(BUILD, "skeleton_us.spk"),
    }
    open(paths["mesh"], "wb").write(mesh)
    open(paths["skel_all"], "wb").write(sk_all)
    open(paths["skel_us"], "wb").write(sk_us)
    pack_out = os.path.join(BUILD, "pack.dat")
    cmd = [sys.executable, os.path.join(ROOT, "tools", "dat_splice_multi.py"),
           args.pack_base, pack_out]
    for key in ("mesh", "skel_all", "skel_us"):
        cmd += [PACK_ENTRIES[key], paths[key]]
    print("splicing pack dat ...")
    subprocess.run(cmd, check=True, cwd=ROOT)
    print("built", pack_out, os.path.getsize(pack_out))

    print("== NDF layers ==")
    built_ndf = {}
    for tag, p in ndf_paths():
        bak = os.path.join(EXPORTED, "_ndfL_%s.orig" % tag)
        if not os.path.exists(bak):
            bak = p  # pristine now, create backup lazily in install()
        out = os.path.join(BUILD, "ndf_%s.dat" % tag)
        print("patching NDF layer", tag)
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "ndf_patch_wide.py"),
                        bak, args.old_ascii, args.new_ascii, old_wide, new_wide, out],
                       check=True, cwd=ROOT)
        # verify
        cc = edat.EdatContainer(out)
        famt = [x for x in cc.files if (x.path or x.name).lower().endswith("gfx\\everything.ndfbin")][0]
        cont = ndf_container.Container(cc.read(famt))
        hit_new = len(cont.find_string(args.new_ascii))
        hit_old = len(cont.find_string(args.old_ascii))
        wide_new = cont.body.count(new_wide.encode("utf-16-le"))
        wide_old = cont.body.count(old_wide.encode("utf-16-le"))
        cc.close()
        ok = hit_new >= 1 and hit_old == 0 and wide_new >= 1 and wide_old == 0
        print("   tag=%-8s ascii_new=%d ascii_old=%d wide_new=%d wide_old=%d %s"
              % (tag, hit_new, hit_old, wide_new, wide_old, "OK" if ok else "BAD"))
        if not ok:
            raise SystemExit("NDF patch verification failed for layer " + tag)
        built_ndf[tag] = out
    print("build complete:", BUILD)
    return 0


def install(args):
    args = derive_leaves(args)
    pack = os.path.join(BUILD, "pack.dat")
    if not os.path.exists(pack):
        raise SystemExit("run build first")
    if not check_pristine():
        raise SystemExit("game files are not pristine; run restore first")
    print("== install pack ==")
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "install_build.py"),
                    "--pack", pack], check=True, cwd=ROOT)
    print("== install NDF layers ==")
    for tag, p in ndf_paths():
        src = os.path.join(BUILD, "ndf_%s.dat" % tag)
        if not os.path.exists(src):
            raise SystemExit("missing built NDF for layer " + tag)
        bak = os.path.join(EXPORTED, "_ndfL_%s.orig" % tag)
        if not os.path.exists(bak):
            shutil.copyfile(p, bak)
        shutil.copyfile(src, p)
        print("   %-8s -> %s" % (tag, p))
    print("== texobject layers (optional) ==")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "pack_texobject_patch.py"),
                        "patch", args.old_ascii, args.new_ascii], cwd=ROOT)
    if r.returncode != 0:
        print("   (no texobject entry contains this path - skipped)")
    print("installed. run `newpath_install.py test` for the in-game check.")
    return 0


def restore(args):
    args = derive_leaves(args)
    print("== restore texobject (optional) ==")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "pack_texobject_patch.py"),
                        "reverse", args.old_ascii, args.new_ascii], cwd=ROOT)
    if r.returncode != 0:
        print("   (nothing to reverse)")
    print("== restore NDF layers ==")
    for tag, p in ndf_paths():
        bak = os.path.join(EXPORTED, "_ndfL_%s.orig" % tag)
        if os.path.exists(bak):
            shutil.copyfile(bak, p)
            print("   %-8s restored" % tag)
    print("== restore pack/exe ==")
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "install_build.py"),
                    "--restore"], check=True, cwd=ROOT)
    print("pristine:", check_pristine())
    return 0


def status(args):
    print("pristine:", check_pristine())
    return 0


def test(args):
    pack = os.path.join(BUILD, "pack.dat")
    if not os.path.exists(pack):
        raise SystemExit("run build first")
    cmd = ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass",
           "-File", os.path.join(ROOT, "tools", "run_b5_test.ps1"),
           "-Pack", pack, "-NoNdf", "-Tag", args.tag,
           "-CardX", str(args.cardx), "-CardY", str(args.cardy)]
    print("running", " ".join(cmd))
    subprocess.run(cmd, cwd=ROOT)
    return 0


def main(argv):
    args = parse_args(argv)
    if args.command == "build":
        return build(args)
    if args.command == "install":
        return install(args)
    if args.command == "test":
        return test(args)
    if args.command == "restore":
        return restore(args)
    if args.command == "status":
        return status(args)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
