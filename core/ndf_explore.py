"""Browse the compiled NDF database: classes, properties, objects, references.

The NDF is the game's data language. There is no text source in the package:
definitions are objects of a class, and a class just declares which properties
may appear. This tool prints those declarations and any concrete object with
references resolved to class + debug name.

    python core\\ndf_explore.py classes --filter Sound
    python core\\ndf_explore.py props TUniteAuSolDescriptor
    python core\\ndf_explore.py object Unit_T34_85M --depth 2
    python core\\ndf_explore.py class-objs TSoundDescriptor --limit 5
    python core\\ndf_explore.py refs Unit_T34_85M

Default database: data\\ndf\\everything.ndfbin (pristine).
"""
import argparse
import collections
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ndf

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DB = os.path.join(ROOT, "data", "ndf", "everything.ndfbin")


class Model(object):
    def __init__(self, path=DEFAULT_DB):
        self.n = ndf.load(path)
        self.pname = {p.id: p.name for p in self.n.properties}
        self.by_id = {o.id: o for o in self.n.objects}
        self.debug = {}                     # object id -> ClassNameForDebug
        for o in self.n.objects:
            for pid, val in o.props:
                if self.pname.get(pid) == "ClassNameForDebug" and val.type in (
                        ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
                    self.debug[o.id] = self.n.strings[val.value]
                    break

    def cls(self, o):
        return self.n.classes[o.class_id]

    def label(self, o):
        d = self.debug.get(o.id)
        return "%s%s #%d" % (self.cls(o), (" " + d) if d else "", o.id)

    def find(self, debug_name):
        for oid, d in self.debug.items():
            if d == debug_name:
                return self.by_id[oid]
        return None

    # -------------------------------------------------------------- render
    def render(self, val, depth=0, maxdepth=0, maxitems=6):
        t = val.type
        n = self.n
        if t in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
            s = n.strings[val.value] if 0 <= val.value < len(n.strings) else "?%d" % val.value
            return '"%s"' % s
        if t == ndf.T_TRANSTABLE:
            s = n.trans[val.value] if 0 <= val.value < len(n.trans) else "?%d" % val.value
            return "TRAN[%d] %s" % (val.value, s)
        if t == ndf.T_OBJECTREF:
            oid = val.value[0]
            target = self.by_id.get(oid)
            if target is None:
                return "-> #%d (missing)" % oid
            return "-> %s" % self.label(target)
        if t == ndf.T_LIST:
            items = val.items or []
            if depth >= maxdepth or not items:
                return "[%d items]" % len(items)
            shown = items[:maxitems]
            body = ", ".join(self.render(v, depth + 1, maxdepth, maxitems) for v in shown)
            if len(items) > maxitems:
                body += ", ... +%d" % (len(items) - maxitems)
            return "[" + body + "]"
        if t == ndf.T_MAPLIST:
            items = val.items or []
            if depth >= maxdepth or not items:
                return "{%d pairs}" % len(items)
            shown = items[:maxitems]
            body = ", ".join("%s: %s" % (self.render(k, depth + 1, maxdepth, maxitems),
                                         self.render(v, depth + 1, maxdepth, maxitems))
                             for k, v in shown)
            if len(items) > maxitems:
                body += ", ... +%d" % (len(items) - maxitems)
            return "{" + body + "}"
        if t == ndf.T_MAP:
            k, v = val.items
            return "{%s: %s}" % (self.render(k, depth + 1, maxdepth, maxitems),
                                 self.render(v, depth + 1, maxdepth, maxitems))
        if t in (ndf.T_BLOB, ndf.T_ZIPBLOB):
            return "<blob %d>" % (val.length or 0)
        return str(val.value)


def dump_object(m, o, depth=0, maxdepth=2):
    print("%s  (%d properties set)" % (m.label(o), len(o.props)))
    for pid, val in o.props:
        name = m.pname.get(pid, "?%d" % pid)
        print("    %-42s %-14s %s" % (name, ndf.TYPE_NAMES.get(val.type, hex(val.type)),
                                      m.render(val, 0, maxdepth)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["classes", "props", "object", "class-objs", "refs", "stats"])
    ap.add_argument("target", nargs="?")
    ap.add_argument("--db", default=DEFAULT_DB)
    ap.add_argument("--filter", default=None)
    ap.add_argument("--limit", type=int, default=8)
    ap.add_argument("--depth", type=int, default=2)
    args = ap.parse_args()

    m = Model(args.db)
    n = m.n

    if args.cmd == "classes":
        cnt = collections.Counter(o.class_id for o in n.objects)
        for i, cname in enumerate(n.classes):
            if args.filter and args.filter.lower() not in cname.lower():
                continue
            print("%3d  %-56s %6d objects" % (i, cname, cnt[i]))
        return

    if args.cmd == "stats":
        cnt = collections.Counter(o.class_id for o in n.objects)
        print("objects=%d classes=%d props=%d strings=%d" % (
            len(n.objects), len(n.classes), len(n.properties), len(n.strings)))
        for cid, k in cnt.most_common(args.limit):
            print("  %-56s %6d" % (n.classes[cid], k))
        return

    if args.cmd == "props":
        want = args.target
        try:
            cid = n.classes.index(want)
        except ValueError:
            raise SystemExit("no such class: %s" % want)
        rows = [p for p in n.properties if p.class_id == cid]
        print("%s  (%d declared properties)" % (want, len(rows)))
        for p in rows:
            print("  %-3d %s" % (p.id, p.name))
        return

    if args.cmd in ("object", "refs"):
        o = m.find(args.target)
        if o is None and args.target.lstrip("#").isdigit():
            o = m.by_id.get(int(args.target.lstrip("#")))
        if o is None:
            raise SystemExit("no object with ClassNameForDebug = %s" % args.target)
        if args.cmd == "object":
            dump_object(m, o, 0, args.depth)
            return

    if args.cmd == "class-objs":
        try:
            cid = n.classes.index(args.target)
        except ValueError:
            raise SystemExit("no such class: %s" % args.target)
        objs = [o for o in n.objects if o.class_id == cid]
        print("%s: %d objects" % (args.target, len(objs)))
        for o in objs[:args.limit]:
            print("   #%-6d %s" % (o.id, m.debug.get(o.id, "")))
        return

    if args.cmd == "refs":
        o = m.find(args.target)
        if o is None:
            raise SystemExit("no object with ClassNameForDebug = %s" % args.target)
        out = []

        def walk(val, path, depth):
            if depth > 3:
                return
            if val.type == ndf.T_LIST:
                for i, v in enumerate(val.items or []):
                    walk(v, "%s[%d]" % (path, i), depth + 1)
            elif val.type == ndf.T_MAPLIST:
                for k, v in val.items or []:
                    walk(v, "%s{%s}" % (path, m.render(k)), depth + 1)
            elif val.type == ndf.T_OBJECTREF:
                t = m.by_id.get(val.value[0])
                if t is not None:
                    out.append((path, t))

        for pid, val in o.props:
            walk(val, m.pname.get(pid, "?%d" % pid), 0)
        print("%s references %d objects:" % (m.label(o), len(out)))
        for path, t in out:
            print("   %-40s -> %s" % (path, m.label(t)))
        return


if __name__ == "__main__":
    main()
