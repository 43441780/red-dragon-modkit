"""Command line interface for red-dragon-modkit.

    python -m rdmodkit game-info
    python -m rdmodkit dat-info   <path.dat>
    python -m rdmodkit dat-list   <path.dat> [--filter TEXT]
    python -m rdmodkit dat-extract <path.dat> <inner-path-substr> -o out.bin
    python -m rdmodkit ndf-info   <path.dat|path.ndfbin>
    python -m rdmodkit list-models <ZZ_1.dat|mesh_all.spk> [--filter TEXT]
    python -m rdmodkit export-model <ZZ_1.dat|mesh_all.spk> <model-path-substr> -o out.obj
"""
import argparse
import os
import sys

from . import __version__
from . import config
from . import dat as edat
from . import ndf as ndflib
from . import ndf_container
from . import model_export


def _open_source(path):
    return os.path.abspath(path)


def _dat_entries(cont, needle):
    needle = needle.lower()
    return [f for f in cont.files if needle in (f.path or f.name).lower()]


def cmd_game_info(args):
    print("game dir :", config.game_dir())
    print("data dir :", config.data_pc_dir())
    layers = config.build_layers()
    print("builds   :", ", ".join(str(n) for n, _p in layers))
    try:
        build = config.active_build()
        print("active   :", build)
        print("ndf pack :", config.active_ndf_pack())
        print("mesh pack:", config.active_pack())
    except FileNotFoundError as exc:
        print("warning  :", exc)
    return 0


def cmd_dat_info(args):
    cont = edat.EdatContainer(args.path)
    print("file      :", cont.path)
    print("version   :", cont.version)
    print("files     :", len(cont.files))
    print("data area : offset %d length %d" % (cont.file_offset, cont.file_length))
    cont.close()
    return 0


def cmd_dat_list(args):
    cont = edat.EdatContainer(args.path)
    entries = _dat_entries(cont, args.filter or "")
    for f in entries:
        print("%9d  %s" % (f.size, f.path))
    print("(%d entries)" % len(entries))
    cont.close()
    return 0


def cmd_dat_extract(args):
    cont = edat.EdatContainer(args.path)
    entries = _dat_entries(cont, args.inner)
    if not entries:
        raise SystemExit("no entry matching %r" % args.inner)
    entry = entries[0]
    data = cont.read(entry)
    cont.close()
    with open(args.out, "wb") as fh:
        fh.write(data)
    print("wrote %s (%d bytes) from %s" % (args.out, len(data), entry.path))
    return 0


def _load_ndf_blob(path):
    path = os.path.abspath(path)
    if path.lower().endswith(".ndfbin"):
        return open(path, "rb").read()
    cont = edat.EdatContainer(path)
    entries = _dat_entries(cont, "everything.ndfbin") or _dat_entries(cont, ".ndfbin")
    if not entries:
        cont.close()
        raise SystemExit("no .ndfbin entry inside %s" % path)
    data = cont.read(entries[0])
    name = entries[0].path
    cont.close()
    return data, name


def cmd_ndf_info(args):
    blob = _load_ndf_blob(args.path)
    name = None
    if isinstance(blob, tuple):
        blob, name = blob
    ndf = ndflib.Ndf(blob)
    print("container :", name or args.path)
    print("classes   :", len(ndf.classes))
    print("properties:", len(ndf.properties))
    print("strings   :", len(ndf.strings))
    print("objects   :", len(ndf.objects))
    print("top-level :", len(ndf.top_objects))
    if args.objects:
        for obj in ndf.objects[:args.objects]:
            print("  #%d %s%s" % (obj.id, ndf.classes[obj.class_id] if obj.class_id < len(ndf.classes) else "?",
                                  " (top)" if obj.top else ""))
    return 0


def cmd_list_models(args):
    pack = model_export.open_mesh_pack(args.source)
    models = model_export.list_models(pack, args.filter or "")
    for path in models:
        print(path)
    print("(%d meshes)" % len(models))
    return 0


def cmd_export_model(args):
    if not args.game:
        pass  # decode needs the game exe; config falls back to WRD_GAME_DIR / defaults
    pack = model_export.open_mesh_pack(args.source)
    stats = model_export.export_unit(
        pack, args.model, args.out, scale=args.scale, up_axis=args.up_axis,
        with_normals=not args.no_normals, with_uv=not args.no_uv)
    print("wrote %(obj)s (+ %(mtl)s)" % stats)
    print("  vertices=%(vertices)d triangles=%(triangles)d subparts=%(subparts)d" % stats)
    return 0


def cmd_import_model(args):
    raise SystemExit(
        "import-model is not shipped in v0.1.0.\n"
        "The project contains a research pipeline for replacing/adding mesh nodes\n"
        "(p3_new_path, dat splice, skeleton registration) but the engine rejects\n"
        "materials on brand-new paths (black silhouette), so an import that is safe\n"
        "for end users is still on the roadmap. See docs/EXPORT_IMPORT.md.")


def build_parser():
    p = argparse.ArgumentParser(prog="rdmodkit", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--version", action="version", version=__version__)
    p.add_argument("--game", default="", help="Wargame: Red Dragon install directory")
    sub = p.add_subparsers(dest="command")

    sp = sub.add_parser("game-info", help="show detected game data layers")
    sp.set_defaults(func=cmd_game_info)

    sp = sub.add_parser("dat-info", help="summary of an edat .dat container")
    sp.add_argument("path")
    sp.set_defaults(func=cmd_dat_info)

    sp = sub.add_parser("dat-list", help="list entries inside a .dat")
    sp.add_argument("path")
    sp.add_argument("--filter", default="")
    sp.set_defaults(func=cmd_dat_list)

    sp = sub.add_parser("dat-extract", help="extract one entry from a .dat")
    sp.add_argument("path")
    sp.add_argument("inner")
    sp.add_argument("-o", "--out", required=True)
    sp.set_defaults(func=cmd_dat_extract)

    sp = sub.add_parser("ndf-info", help="summary of a compiled NDF (CNDF)")
    sp.add_argument("path")
    sp.add_argument("--objects", type=int, default=0, help="also list the first N objects")
    sp.set_defaults(func=cmd_ndf_info)

    sp = sub.add_parser("list-models", help="list mesh paths in a mesh pack")
    sp.add_argument("source", help="ZZ_1.dat or extracted mesh_all.spk")
    sp.add_argument("--filter", default="")
    sp.set_defaults(func=cmd_list_models)

    sp = sub.add_parser("export-model", help="export a model to Wavefront OBJ")
    sp.add_argument("source", help="ZZ_1.dat or extracted mesh_all.spk")
    sp.add_argument("model", help="mesh path substring, e.g. urss\\t-80\\t-80.ase2ndfbin")
    sp.add_argument("-o", "--out", required=True)
    sp.add_argument("--scale", type=float, default=1.0)
    sp.add_argument("--up-axis", choices=("z", "y"), default="z")
    sp.add_argument("--no-normals", action="store_true")
    sp.add_argument("--no-uv", action="store_true")
    sp.set_defaults(func=cmd_export_model)

    sp = sub.add_parser("import-model", help="(roadmap) import a model into the game")
    sp.add_argument("obj")
    sp.set_defaults(func=cmd_import_model)
    return p


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    parser = build_parser()
    args = parser.parse_args(argv)
    if not getattr(args, "func", None):
        parser.print_help()
        return 2
    if getattr(args, "game", ""):
        config.set_game_dir(args.game)
    return args.func(args) or 0


if __name__ == "__main__":
    sys.exit(main())
