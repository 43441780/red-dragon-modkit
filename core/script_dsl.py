"""Extract parameter tables for the effect-map DSL used by the .xyz scripts.

Each script is a generated, straight-line Python-style file that builds
descriptors:  <NAME> = leveldesign.foo.DescriptorX(A=1, B='x', C=[...])

This tool reconstructs those statements (core/xyz_dis.py), parses the keyword
arguments and aggregates, per descriptor class: how many instances, which
parameters appear, their value kinds and samples.

    python core\\script_dsl.py                 # write data/reports/script_dsl.json
    python core\\script_dsl.py --md            # also write a markdown table
    python core\\script_dsl.py --class LDPosition
"""
import argparse
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game_data
import xyz_script as X
import xyz_dis as D

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_JSON = os.path.join(ROOT, "data", "reports", "script_dsl.json")
OUT_MD = os.path.join(ROOT, "docs", "SCRIPT_DSL.md")

ASSIGN_CALL = re.compile(r"^(\w+) = ([A-Za-z_][\w.]*)\((.*)\)$")


def split_top_level(s):
    """Split a comma list, ignoring commas inside (), [], {}, quotes."""
    out, depth, buf, quote = [], 0, [], None
    for ch in s:
        if quote:
            buf.append(ch)
            if ch == quote:
                quote = None
            continue
        if ch in "'\"":
            quote = ch
            buf.append(ch)
        elif ch in "([{":
            depth += 1
            buf.append(ch)
        elif ch in ")]}":
            depth -= 1
            buf.append(ch)
        elif ch == "," and depth == 0:
            out.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
    if buf:
        out.append("".join(buf).strip())
    return [x for x in out if x]


def split_kwargs(argtext):
    kwargs = {}
    for part in split_top_level(argtext):
        if "=" not in part:
            continue
        k, v = part.split("=", 1)
        kwargs[k.strip()] = v.strip()
    return kwargs


def value_kind(v):
    if re.match(r"^-?\d+$", v):
        return "int"
    if re.match(r"^-?\d+\.\d*$", v):
        return "float"
    if v in ("True", "False"):
        return "bool"
    if v == "None":
        return "None"
    if v.startswith(("'", '"')):
        return "str"
    if v.startswith("["):
        return "list"
    if v.startswith("{"):
        return "dict"
    return "ref/enum"


def collect():
    g = game_data.GameData()
    xyz = [(rel, f) for rel, f in g.files.values() if f.path.lower().endswith(".xyz")]
    classes = {}
    errors = 0
    for rel, f in xyz:
        try:
            top = X.parse_payload(X.decode_xyz(g.read(rel, f)))
        except Exception:
            errors += 1
            continue
        for c in D.code_nodes(top):
            for stmt in D.statements(c):
                m = ASSIGN_CALL.match(stmt)
                if not m:
                    continue
                lhs, fn, argtext = m.groups()
                cls = fn.split(".")[-1]
                info = classes.setdefault(cls, {"fn": fn, "instances": 0, "params": {},
                                                "scripts": set()})
                info["instances"] += 1
                info["scripts"].add(f.path)
                for k, v in split_kwargs(argtext).items():
                    p = info["params"].setdefault(k, {"count": 0, "kinds": collections.Counter(),
                                                      "samples": []})
                    p["count"] += 1
                    p["kinds"][value_kind(v)] += 1
                    if len(p["samples"]) < 3 and v not in p["samples"]:
                        p["samples"].append(v if len(v) <= 40 else v[:37] + "...")
    out = {}
    for cls, info in sorted(classes.items(), key=lambda kv: -kv[1]["instances"]):
        out[cls] = {
            "fn": info["fn"],
            "instances": info["instances"],
            "used_in_scripts": len(info["scripts"]),
            "params": {
                k: {"count": v["count"], "kinds": dict(v["kinds"]), "samples": v["samples"]}
                for k, v in sorted(info["params"].items())},
        }
    return out, len(xyz), errors


def render_md(data):
    L = ["# effect-map DSL 参数表（自动生成）\n",
         "> 由 `python core\\script_dsl.py --md` 生成，勿手改。\n",
         "> 来源：26 个 `.xyz` 场景脚本的语句重建结果（`core/xyz_dis.py`）。\n"]
    L += ["| 描述符类 | 实例数 | 脚本数 | 参数数 |", "|---|---|---|---|"]
    for cls, d in data.items():
        L.append("| `%s` | %d | %d | %d |" % (cls, d["instances"],
                                             d["used_in_scripts"], len(d["params"])))
    for cls, d in data.items():
        L += ["\n## `%s`（%d 个实例）\n" % (cls, d["instances"]),
              "| 参数 | 出现次数 | 值类型 | 样例 |", "|---|---|---|---|"]
        for k, p in d["params"].items():
            kinds = ", ".join("%s:%d" % kv for kv in
                              sorted(p["kinds"].items(), key=lambda kv: -kv[1]))
            L.append("| `%s` | %d | %s | %s |" % (
                k, p["count"], kinds, "; ".join(p["samples"])))
    L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--class", dest="cls", default=None)
    ap.add_argument("--json", default=OUT_JSON)
    ap.add_argument("--md", default=OUT_MD)
    ap.add_argument("--write-md", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    data, nfiles, errors = collect()
    if args.cls:
        d = data.get(args.cls)
        if not d:
            raise SystemExit("class not found: %s" % args.cls)
        print("%s  instances=%d  params=%d" % (args.cls, d["instances"], len(d["params"])))
        for k, p in d["params"].items():
            print("  %-26s n=%-4d kinds=%-22s samples=%s" % (
                k, p["count"], p["kinds"], p["samples"]))
        return 0

    os.makedirs(os.path.dirname(args.json), exist_ok=True)
    json.dump(data, open(args.json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    md = render_md(data)
    if args.write_md:
        open(args.md, "w", encoding="utf-8").write(md)
    if not args.quiet:
        print("scripts: %d (errors %d)  descriptors: %d" % (nfiles, errors, len(data)))
        for cls, d in data.items():
            print("  %-52s inst=%-4d params=%d" % (cls, d["instances"], len(d["params"])))
        print("wrote", args.json, ("and " + args.md) if args.write_md else "")
    return 0


if __name__ == "__main__":
    sys.exit(main())
