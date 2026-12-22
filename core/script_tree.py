"""Render the declarative action graph inside ndfscripting.ndfbin files.

A scenario's `ndfscripting.ndfbin` contains two kinds of content:
  * campaign data (battle groups, grid placement, ...) — big
  * a small action/happening graph — what this tool renders

The graph is a set of objects:
  TSequencingActionHappening -> ActionDescriptor -> TActionDescriptor*
  TActionCall (NamedParams map + Action TRAN)
  TCompositeHappening / TSoundHappening
  TConstantBool/Integer/Float, TPinnableValue
  TModuleSelectorFilter -> TModuleSelectorCondition_*

    python core\\script_tree.py dump "<ndfscripting 路径片段>"
    python core\\script_tree.py dump "<...>" --json
    python core\\script_tree.py list
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ndf
import ndf_explore as E

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GRAPH_PREFIXES = (
    "TSequencingActionHappening", "TCompositeHappening", "TSoundHappening",
    "TActionCall", "TActionDescriptor", "TPinnableValue", "TConstant",
    "TModuleSelectorFilter", "TModuleSelectorCondition", "TAdditionalMaterialTags",
)


def is_graph_class(cls):
    return any(cls.startswith(p) for p in GRAPH_PREFIXES)


def render_value(m, val, depth, max_depth, indent):
    pad = "  " * indent
    n = m.n
    if val.type == ndf.T_OBJECTREF:
        oid = val.value[0]
        o = m.by_id.get(oid)
        if o is None:
            return "%s#%d (missing)" % (pad, oid)
        head = "%s#%d %s%s" % (pad, oid, m.cls(o),
                               (" [" + m.debug[oid] + "]") if oid in m.debug else "")
        if depth < max_depth and is_graph_class(m.cls(o)):
            return head + "\n" + render_object(m, o, depth + 1, max_depth, indent + 1, False)
        return head
    if val.type == ndf.T_TRANSTABLE:
        idx = val.value
        return pad + ("TRAN: %s" % (n.trans[idx] if 0 <= idx < len(n.trans) else "?"))
    if val.type in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
        s = n.strings[val.value] if 0 <= val.value < len(n.strings) else "?"
        return pad + repr(s)
    if val.type == ndf.T_WIDESTRING:
        return pad + repr(val.value)
    if val.type == ndf.T_LOCALISATIONHASH:
        return pad + "hash %d" % val.value
    if val.type == ndf.T_LIST:
        items = val.items or []
        if not items:
            return pad + "[]"
        if all(x.type != ndf.T_OBJECTREF and x.type not in (ndf.T_LIST, ndf.T_MAPLIST)
               for x in items):
            return pad + "[" + ", ".join(m.render(x, 0, 0)[:30] for x in items) + "]"
        lines = [pad + "["]
        for it in items:
            lines.append(render_value(m, it, depth + 1, max_depth, indent + 1))
        lines.append(pad + "]")
        return "\n".join(lines)
    if val.type == ndf.T_MAPLIST:
        items = val.items or []
        if not items:
            return pad + "{}"
        lines = [pad + "{"]
        for k, v in items:
            key = m.render(k, 0, 0).strip("'\"")
            rv = render_value(m, v, depth + 1, max_depth, indent + 1)
            lines.append("%s  %-28s %s" % (pad, key, rv.lstrip()))
        lines.append(pad + "}")
        return "\n".join(lines)
    return pad + m.render(val, 0, 0, 2)


def render_object(m, o, depth, max_depth, indent, show_class=True):
    pad = "  " * indent
    pname = m.pname
    lines = []
    if show_class:
        lines.append("%s#%d %s" % (pad, o.id, m.cls(o)))
        indent += 1
        pad = "  " * indent
    for pid, val in o.props:
        name = pname.get(pid)
        rv = render_value(m, val, depth, max_depth, indent + 1)
        first, *rest = rv.splitlines()
        lines.append("%s  %-26s %s" % (pad, name, first.lstrip()))
        lines.extend(rest)
    return "\n".join(lines)


def build(m, max_depth=5):
    tops = [o for o in m.n.objects if is_graph_class(m.cls(o)) and o.id in m.n.top_objects]
    if not tops:
        tops = [o for o in m.n.objects if is_graph_class(m.cls(o))]
    out = []
    for o in tops:
        out.append({
            "id": o.id,
            "class": m.cls(o),
            "debug": m.debug.get(o.id),
            "tree": render_object(m, o, 0, max_depth, 0, False).splitlines(),
        })
    return out


def model_from_ndf(n):
    """Build an ndf_explore.Model around an already parsed Ndf."""
    m = E.Model.__new__(E.Model)
    m.n = n
    m.pname = {p.id: p.name for p in n.properties}
    m.by_id = {o.id: o for o in n.objects}
    m.debug = {}
    for o in n.objects:
        for pid, val in o.props:
            if m.pname.get(pid) == "ClassNameForDebug" and val.type in (
                    ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
                m.debug[o.id] = n.strings[val.value]
                break
    return m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["dump", "list"])
    ap.add_argument("pattern", nargs="?", default="ndfscripting.ndfbin")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--out", default=None)
    ap.add_argument("--depth", type=int, default=5)
    ap.add_argument("--file", default=None)
    args = ap.parse_args()

    if args.file:
        blob = open(args.file, "rb").read()
        path = args.file
    else:
        import game_data
        g = game_data.GameData()
        hits = [(rel, f) for rel, f in g.files.values()
                if args.pattern.lower() in f.path.lower()]
        if not hits:
            raise SystemExit("no overlay file matching %r" % args.pattern)
        if args.cmd == "list":
            for rel, f in hits:
                print("%-10s %s" % (rel, f.path))
            return 0
        rel, f = hits[0]
        path = f.path
        blob = g.read(rel, f)

    n = ndf.Ndf(blob)
    m = model_from_ndf(n)
    tree = build(m, args.depth)
    counts = {}
    for o in n.objects:
        c = m.cls(o)
        if is_graph_class(c):
            counts[c] = counts.get(c, 0) + 1

    if args.json:
        data = {"file": path, "objects": len(n.objects), "graph_classes": counts,
                "graph": tree}
        text = json.dumps(data, ensure_ascii=False, indent=1)
        if args.out:
            open(args.out, "w", encoding="utf-8").write(text)
            print("wrote", args.out)
        else:
            print(text)
        return 0

    print("file:   %s" % path)
    print("objects: %d   action-graph objects: %d" % (
        len(n.objects), sum(counts.values())))
    print("graph classes:", ", ".join("%s×%d" % kv for kv in sorted(counts.items())))
    for item in tree:
        print("\n" + "=" * 70)
        print("#%d %s%s" % (item["id"], item["class"],
                            ("  [" + item["debug"] + "]") if item["debug"] else ""))
        for line in item["tree"]:
            print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
