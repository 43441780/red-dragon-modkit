"""Unit editor CLI for the module-graph project format.

    python core\\unit_editor.py import-unit Unit_T34_85M
    python core\\unit_editor.py list --units
    python core\\unit_editor.py tree Unit_T34_85M
    python core\\unit_editor.py new-module TAmmunition --id my_ammo --prop Arme=25
    python core\\unit_editor.py new-module TMountedWeaponDescriptor --id my_gun \\
        --prop Ammunition=@my_ammo --prop SalvoStockIndex=0
    python core\\unit_editor.py copy-unit Unit_T34_85M Unit_MyTank
    python core\\unit_editor.py new-module TTurretTwoAxisDescriptor --id my_turret \\
        --prop MountedWeaponDescriptorList=[{"$ref":"my_gun"}]
    python core\\unit_editor.py new-module TWeaponManagerModuleDescriptor --id my_wm \\
        --prop TurretDescriptorList=[{"$ref":"my_turret"}]
    python core\\unit_editor.py link Unit_MyTank WeaponManagerController my_wm
    python core\\unit_editor.py set unit:Unit_MyTank Category 3
    python core\\unit_editor.py check

Values are JSON when possible, `@module_id` means a module reference,
`~external_id` means an external (unit) reference.
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import unit_model as UM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_PROJECT = os.path.join(ROOT, "data", "editor", "project.json")


def parse_value(text):
    """Editor value syntax (no quotes needed, so it survives any shell):
        @module_id      module reference
        ~external_id    external/unit reference
        hash:12345      LocalisationHash
        str:text        TableString
        tran:VFX_Bank   TransTableReference
        refs:a,b,c      list of module references
        nums:1,2,3      list of numbers
        json:{...}      raw JSON
    Plain JSON is also accepted when it survives the shell.
    """
    s = text.strip()
    try:
        if s.startswith("@"):
            return {"$ref": s[1:]}
        if s.startswith("~"):
            return {"$unit": s[1:]}
        if s.startswith("hash:"):
            return {"$hash": int(s[5:])}
        if s.startswith("str:"):
            return {"$str": s[4:]}
        if s.startswith("tran:"):
            return {"$tran": s[5:]}
        if s.startswith("refs:"):
            return [{"$ref": x.strip()} for x in s[5:].split(",") if x.strip()]
        if s.startswith("nums:"):
            return [float(x) if "." in x else int(x)
                    for x in s[5:].split(",") if x.strip()]
        if s.startswith("json:"):
            return json.loads(s[5:])
        try:
            return json.loads(s)
        except ValueError:
            return s
    except ValueError as exc:
        raise SystemExit("bad value %r: %s" % (text, exc))


def load_model():
    return UM.E.Model(UM.DEFAULT_DB)


def cmd_import(project, args):
    m = load_model()
    project, imported = UM.import_unit(m, args.name, project)
    print("imported %s: +%d modules, units=%d, external=%d" % (
        args.name, len(imported), len(project.units), len(project.external)))


def cmd_list(project, args):
    if args.modules:
        for mid, mod in sorted(project.modules.items()):
            if args.cls and mod.get("class") != args.cls:
                continue
            print("%-40s %s" % (mid, mod.get("class")))
        return
    if args.units:
        for uid, unit in sorted(project.units.items()):
            print("%-32s %s  modules=%d" % (uid, unit.get("class"),
                                            len(unit.get("modules") or [])))
        return
    print("units:", len(project.units), " modules:", len(project.modules),
          " external:", len(project.external))


def cmd_show(project, args):
    print("\n".join(UM.show_target(project, args.target)))


def cmd_tree(project, args):
    uid = args.unit[5:] if args.unit.startswith("unit:") else args.unit
    print("\n".join(UM.tree_lines(project, uid)))


def cmd_new_module(project, args):
    props = {}
    for kv in args.prop or []:
        if "=" not in kv:
            raise SystemExit("--prop expects k=v, got %r" % kv)
        k, v = kv.split("=", 1)
        props[k.strip()] = parse_value(v)
    mid = project.add_module(args.cls, args.id, props)
    print("module %s (%s) props=%d" % (mid, args.cls, len(props)))


def cmd_clone_module(project, args):
    mid = project.clone_module(args.module, args.id)
    print("module %s cloned -> %s (%s)" % (args.module, mid, project.modules[mid]["class"]))


def cmd_new_unit(project, args):
    if args.clone:
        project.copy_unit(args.clone, args.name)
        print("unit %s cloned from %s" % (args.name, args.clone))
    else:
        project.add_unit(args.name, {}, [], cls=args.cls)
        print("unit %s created (%s)" % (args.name, args.cls))


def cmd_link(project, args):
    project.link(args.unit, args.controller, args.module, replace=not args.add)
    print("linked %s.%s -> %s" % (args.unit, args.controller, args.module))


def cmd_unlink(project, args):
    project.unlink(args.unit, args.controller)
    print("unlinked %s.%s" % (args.unit, args.controller))


def cmd_set(project, args):
    project.set_prop(args.target, args.prop, parse_value(args.value))
    print("set %s.%s" % (args.target, args.prop))


def cmd_rm_prop(project, args):
    project.rm_prop(args.target, args.prop)
    print("removed %s.%s" % (args.target, args.prop))


def cmd_del_module(project, args):
    project.del_module(args.module)
    print("deleted module", args.module)


def cmd_check(project, args):
    schema = UM.load_schema()
    errors, warnings = UM.validate(project, schema)
    print("units:%d modules:%d" % (len(project.units), len(project.modules)))
    print("errors:", len(errors), " warnings:", len(warnings))
    for e in errors[:40]:
        print("  E", e)
    for w in warnings[:40]:
        print("  W", w)
    return 1 if errors else 0


def main():
    ap = argparse.ArgumentParser(description="Wargame RD unit/module editor")
    ap.add_argument("--project", default=DEFAULT_PROJECT)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("import-unit"); p.add_argument("name")
    p.set_defaults(fn=cmd_import)
    p = sub.add_parser("list")
    p.add_argument("--units", action="store_true")
    p.add_argument("--modules", action="store_true")
    p.add_argument("--class", dest="cls", default=None)
    p.set_defaults(fn=cmd_list)
    p = sub.add_parser("show"); p.add_argument("target"); p.set_defaults(fn=cmd_show)
    p = sub.add_parser("tree"); p.add_argument("unit"); p.set_defaults(fn=cmd_tree)
    p = sub.add_parser("new-module")
    p.add_argument("cls")
    p.add_argument("--id", default=None)
    p.add_argument("--prop", action="append")
    p.set_defaults(fn=cmd_new_module)
    p = sub.add_parser("clone-module")
    p.add_argument("module")
    p.add_argument("--id", default=None)
    p.set_defaults(fn=cmd_clone_module)
    p = sub.add_parser("new-unit")
    p.add_argument("name")
    p.add_argument("--clone", default=None)
    p.add_argument("--class", dest="cls", default="TUniteAuSolDescriptor")
    p.set_defaults(fn=cmd_new_unit)
    p = sub.add_parser("link")
    p.add_argument("unit"); p.add_argument("controller"); p.add_argument("module")
    p.add_argument("--add", action="store_true", help="keep existing link instead of replace")
    p.set_defaults(fn=cmd_link)
    p = sub.add_parser("unlink")
    p.add_argument("unit"); p.add_argument("controller")
    p.set_defaults(fn=cmd_unlink)
    p = sub.add_parser("set")
    p.add_argument("target"); p.add_argument("prop"); p.add_argument("value")
    p.set_defaults(fn=cmd_set)
    p = sub.add_parser("rm-prop")
    p.add_argument("target"); p.add_argument("prop")
    p.set_defaults(fn=cmd_rm_prop)
    p = sub.add_parser("del-module"); p.add_argument("module"); p.set_defaults(fn=cmd_del_module)
    p = sub.add_parser("check"); p.set_defaults(fn=cmd_check)

    args = ap.parse_args()
    project = UM.Project.load(args.project)
    rc = args.fn(project, args) or 0
    project.save(args.project)
    return rc


if __name__ == "__main__":
    sys.exit(main())
