"""Call-nesting tree for the table editor's graph view.

Starting at an object (normally a unit), walk every ObjectReference in its
properties and build a *call tree*:

    Unit -> module descriptors -> their sub-objects -> ...

TModuleSelector wrappers are transparent by default (the module descriptor they
point to is shown directly, labelled with the module key, e.g. Modules.WeaponManager).
Cycles are cut with a "cycle" marker.  The result is a nested JSON tree that the
web page draws as a collapsible left-to-right diagram.

    python core\\nest_graph.py Unit_T34_85M
    python core\\nest_graph.py Unit_T34_85M --selectors --depth 2
"""
import argparse
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ndf
import ndf_explore as E
from table_store import TableStore


def role_of(cls):
    """Coarse colour category for the diagram."""
    c = cls.lower()
    if any(k in c for k in ("weapon", "turret", "ammunition", "hitroll", "missile",
                            "pylon", "projectile", "squad", "salvo")):
        return "weapon"
    if any(k in c for k in ("damage", "armor", "blindage", "critical", "suppress",
                            "moral", "stun", "inflammable")):
        return "defense"
    if any(k in c for k in ("apparence", "depiction", "mesh", "texture", "operator",
                            "animation", "gfx", "happening", "action", "sound", "fx")):
        return "visual"
    if any(k in c for k in ("mouvement", "movement", "fuel", "physics", "speed")):
        return "move"
    if any(k in c for k in ("typeunit", "deck", "company", "experience", "visibility",
                            "scanner", "iastrat", "stateengine", "selection", "flags",
                            "linkteam", "transport", "debug", "ghost", "cadavre",
                            "position", "targetcoordinator", "command", "flare",
                            "capturable", "supply", "groupecombat")):
        return "logic"
    return "other"


class NestGraph(object):
    def __init__(self, store=None):
        self.st = store or TableStore()
        self.m = self.st.m
        self.pname = self.m.pname
        self.max_nodes = 5000

    # ------------------------------------------------------------ reference walk
    def _key_text(self, val):
        try:
            s = self.m.render(val, 0, 0, 0)
        except Exception:  # noqa: BLE001
            return "?"
        if len(s) >= 2 and s[0] == '"' and s[-1] == '"':
            s = s[1:-1]
        return s.replace("\n", " ")[:32]

    def _walk(self, val, path, out):
        t = val.type
        if t == ndf.T_OBJECTREF:
            out.append((val.value[0], path))
        elif t == ndf.T_LIST:
            for i, x in enumerate(val.items or []):
                self._walk(x, "%s[%d]" % (path, i), out)
        elif t == ndf.T_MAPLIST:
            for k, x in (val.items or []):
                kt = self._key_text(k)
                np = kt if path == "" else (kt if path == "Modules" else "%s.%s" % (path, kt))
                self._walk(x, np, out)
        elif t == ndf.T_MAP:
            k, x = val.items
            kt = self._key_text(k)
            self._walk(x, "%s{%s}" % (path, kt), out)

    def refs(self, obj):
        out = []
        for pid, val in obj.props:
            self._walk(val, self.pname.get(pid, "?"), out)
        return out

    @staticmethod
    def _short_rel(label):
        """'Modules[0]{TypeUnit}' -> 'Modules · TypeUnit' (short, readable edge label)."""
        if label.startswith("Modules[") and "]{" in label and label.endswith("}"):
            return "Modules · " + label[label.index("]{") + 2:-1]
        return label

    def _selector(self, sel):
        """TModuleSelector -> (controller, [(target id, '默认'|'条件')])."""
        ctrl = None
        targets = []
        for pid, val in sel.props:
            nm = self.pname.get(pid)
            if nm == "ControllerName":
                ctrl = self._key_text(val)
            elif nm == "Default" and val.type == ndf.T_OBJECTREF:
                targets.append((val.value[0], "默认"))
            elif nm == "Selection":
                for x in (val.items or []):
                    if x.type != ndf.T_OBJECTREF:
                        continue
                    f = self.m.by_id.get(x.value[0])
                    if f is None:
                        continue
                    for fp, fv in f.props:
                        if self.pname.get(fp) == "Descriptor" and fv.type == ndf.T_OBJECTREF:
                            targets.append((fv.value[0], "条件"))
        uniq = []
        for t in targets:
            if t[0] not in [u[0] for u in uniq]:
                uniq.append(t)
        return ctrl, uniq

    # ----------------------------------------------------------------- build
    def build(self, root, skip_selectors=True, max_depth=None):
        """root: debug name (str) or object id (int).  Returns a nested tree dict."""
        m = self.m
        if isinstance(root, str) and root.isdigit():
            root = int(root)
        if isinstance(root, int):
            robj = m.by_id.get(root)
        else:
            robj = m.find(root)
        if robj is None:
            raise KeyError("object not found: %s" % (root,))
        stats = {"nodes": 0, "max_depth": 0, "cycles": 0, "truncated": False, "refs": 0}
        mk = self._selector

        def make(oid, rel, ancestors, depth, parent_sel=None):
            if stats["nodes"] >= self.max_nodes:
                stats["truncated"] = True
                return None
            stats["nodes"] += 1
            if depth > stats["max_depth"]:
                stats["max_depth"] = depth
            t = m.by_id.get(oid)
            if t is None:
                return None
            cls = m.cls(t)
            try:
                title = self.st.title_info(cls)[0]
            except Exception:  # noqa: BLE001
                title = cls
            node = {"id": t.id, "cls": cls, "title": title,
                    "name": self.m.debug.get(t.id) or ("%s_%d" % (cls.lower(), t.id)),
                    "rel": rel, "role": role_of(cls), "kids": []}
            if parent_sel is not None:
                node["ctrl"] = parent_sel
            if oid in ancestors:
                node["cycle"] = True
                stats["cycles"] += 1
                return node
            if max_depth is not None and depth >= max_depth:
                return node
            newanc = ancestors | {oid}
            for tid, label in self.refs(t):
                stats["refs"] += 1
                target = m.by_id.get(tid)
                if target is None:
                    continue
                tcls = m.cls(target)
                if skip_selectors and tcls == "TModuleSelector":
                    ctrl, targets = mk(target)
                    if not targets:
                        continue
                    multi = len(targets) > 1
                    for tg, kind in targets:
                        lab = self._short_rel(label) + (("（%s）" % kind) if multi else "")
                        kid = make(tg, lab, newanc, depth + 1, ctrl)
                        if kid is not None:
                            node["kids"].append(kid)
                else:
                    kid = make(tid, self._short_rel(label), newanc, depth + 1)
                    if kid is not None:
                        node["kids"].append(kid)
                if stats["truncated"]:
                    break
            return node

        root_node = make(robj.id, "", frozenset(), 0)
        root_node["root"] = True
        return {"root": root_node, "stats": stats,
                "root_id": robj.id, "root_name": self.m.debug.get(robj.id) or str(robj.id)}

    # --------------------------------------------------------------- helpers
    def units(self):
        """[{'id', 'label'}] for every TUniteAuSolDescriptor (for the root picker)."""
        out = []
        for o in self.m.n.objects:
            if self.m.cls(o) == "TUniteAuSolDescriptor":
                out.append({"id": o.id, "label": self.m.debug.get(o.id) or ("#%d" % o.id)})
        out.sort(key=lambda x: x["label"])
        return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("root")
    ap.add_argument("--selectors", action="store_true", help="show TModuleSelector nodes too")
    ap.add_argument("--depth", type=int, default=None)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    g = NestGraph()
    tree = g.build(args.root, skip_selectors=not args.selectors, max_depth=args.depth)
    if args.json:
        print(json.dumps(tree, ensure_ascii=False))
        return
    print("root:", tree["root"].get("name"), "|", tree["root"].get("cls"))
    print("stats:", tree["stats"])

    def show(n, d=0, limit=4):
        if d > 5:
            return
        mark = " ↺" if n.get("cycle") else ""
        print("%s%s %s (%s)%s  [%s]" % ("  " * d, ("└─ " + n["rel"]) if n.get("rel") else "",
                                        n["title"], n["cls"], mark, n["role"]))
        for k in n["kids"][:limit]:
            show(k, d + 1)
        if len(n["kids"]) > limit:
            print("%s  … +%d" % ("  " * (d + 1), len(n["kids"]) - limit))

    show(tree["root"])


if __name__ == "__main__":
    main()
