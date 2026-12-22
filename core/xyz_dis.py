"""Disassembler + statement reconstruction for the .xyz script VM.

The .xyz scripts are *not* plain CPython 2.7 bytecode: they were compiled for a
custom Python-style VM.  Its code objects use the CPython marshal layout but the
instruction stream is variable length:

    opcode : u8
    operand: u16 LE, present when opcode >= 90   (CPython HAVE_ARGUMENT convention)

Opcode numbers mostly match CPython 2.7 for the common ops, with a few local
differences (LOAD_ATTR = 105, IMPORT_NAME = 107) and one custom op
(EXPORT_NAME = 91, emitted once per module-level name at the end of a module).

    python core\\xyz_dis.py dump "<xyz 路径片段>" [--func name] [--listing]
    python core\\xyz_dis.py list

This is a reconstruction, not a decompiler: call arguments and simple
assignments are rebuilt from the stack, control flow is not.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xyz_script as X

# VM opcode table (provisional names; confirmed by cross-checking many scripts)
OPS = {
    83: ("RETURN_VALUE", 0),
    90: ("STORE_NAME", 1),
    91: ("EXPORT_NAME", 1),
    95: ("STORE_ATTR", 1),
    100: ("LOAD_CONST", 1),
    101: ("LOAD_NAME", 1),
    103: ("BUILD_LIST", 1),
    105: ("LOAD_ATTR", 1),
    107: ("IMPORT_NAME", 1),
    116: ("LOAD_GLOBAL", 1),
    124: ("LOAD_FAST", 1),
    125: ("STORE_FAST", 1),
    131: ("CALL_FUNCTION", 1),
    132: ("MAKE_FUNCTION", 1),
    1: ("POP_TOP", 0),
}
HAVE_ARG = 90


def iter_ops(code_bytes):
    i = 0
    n = len(code_bytes)
    while i < n:
        off = i
        op = code_bytes[i]
        i += 1
        arg = None
        if op >= HAVE_ARG:
            if i + 1 >= n:
                break
            arg = code_bytes[i] | (code_bytes[i + 1] << 8)
            i += 2
        yield off, op, arg


def op_arg(code, op, arg):
    """Human-readable operand."""
    name = OPS.get(op, ("OP_%d" % op, 1 if op >= HAVE_ARG else 0))[0]
    if arg is None:
        return name, ""
    if name == "LOAD_CONST":
        consts = code.consts
        if 0 <= arg < len(consts):
            v = consts[arg]
            return name, "<code %s>" % v.name if isinstance(v, X.Code) else repr(v)
        return name, "?"
    if name in ("STORE_NAME", "LOAD_NAME", "LOAD_ATTR", "IMPORT_NAME",
                "EXPORT_NAME", "LOAD_GLOBAL", "STORE_ATTR", "DELETE_NAME"):
        names = code.names
        return name, names[arg] if 0 <= arg < len(names) else "?"
    if name in ("LOAD_FAST", "STORE_FAST"):
        v = code.varnames
        return name, v[arg] if 0 <= arg < len(v) else "?"
    if name == "CALL_FUNCTION":
        return name, "pos=%d kw=%d" % (arg & 0xFF, arg >> 8)
    return name, str(arg)


def listing(code, limit=4000):
    out = []
    for off, op, arg in list(iter_ops(code.code))[:limit]:
        name, argstr = op_arg(code, op, arg)
        out.append("%-6d %-14s %s" % (off, name, argstr))
    return out


def statements(code):
    """Rebuild simple statements from the stack machine (linear, no branches)."""
    stack = []
    lines = []

    def pop(default="?"):
        return stack.pop() if stack else default

    for off, op, arg in iter_ops(code.code):
        name, argstr = op_arg(code, op, arg)
        if name == "LOAD_CONST":
            v = code.consts[arg] if 0 <= arg < len(code.consts) else None
            stack.append("<func %s>" % v.name if isinstance(v, X.Code) else repr(v))
        elif name in ("LOAD_NAME", "LOAD_GLOBAL", "LOAD_FAST"):
            stack.append(argstr)
        elif name == "LOAD_ATTR":
            stack.append("%s.%s" % (pop(), argstr))
        elif name == "IMPORT_NAME":
            stack.pop()  # fromlist
            stack.pop()  # level
            stack.append("import %s" % argstr)
        elif name == "BUILD_LIST":
            items = [pop() for _ in range(arg or 0)]
            items.reverse()
            stack.append("[" + ", ".join(items) + "]")
        elif name == "MAKE_FUNCTION":
            stack.pop()  # code object
            stack.append("<def>")
        elif name == "CALL_FUNCTION":
            npos, nkw = arg & 0xFF, arg >> 8
            kwargs = []
            for _ in range(nkw):
                v = pop()
                k = pop()
                kwargs.append("%s=%s" % (k.strip("'\""), v))
            args = [pop() for _ in range(npos)]
            args.reverse()
            fn = pop()
            stack.append("%s(%s)" % (fn, ", ".join(args + kwargs)))
        elif name == "POP_TOP":
            v = pop("")
            if v:
                lines.append(v)
        elif name in ("STORE_NAME", "STORE_FAST"):
            v = pop()
            if v == "<def>":
                lines.append("# def %s(...)" % argstr)
            else:
                lines.append("%s = %s" % (argstr, v))
        elif name == "STORE_ATTR":
            obj = pop()
            v = pop()
            lines.append("%s.%s = %s" % (obj, argstr, v))
        elif name == "EXPORT_NAME":
            lines.append("# export %s" % argstr)
        elif name == "RETURN_VALUE":
            v = pop("")
            if v and v != "None":
                lines.append("return %s" % v)
            stack.clear()
    return lines


def code_nodes(code, out=None):
    out = out if out is not None else []
    out.append(code)
    for c in getattr(code, "consts", ()):
        if isinstance(c, X.Code):
            code_nodes(c, out)
    return out


def dump(code, func=None, show_listing=False, limit=200):
    for c in code_nodes(code):
        if func and c.name != func:
            continue
        print("=" * 78)
        print("code %s  args=%d  line=%d  consts=%d names=%d" % (
            c.name, c.argcount, c.firstlineno, len(c.consts), len(c.names)))
        print("source:", c.filename)
        stmts = statements(c)
        print("-- statements (%d) --" % len(stmts))
        for s in stmts[:limit]:
            print("   ", s)
        if show_listing:
            print("-- listing --")
            for line in listing(c)[:limit]:
                print("   ", line)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["dump", "list"])
    ap.add_argument("pattern", nargs="?", default=".xyz")
    ap.add_argument("--func", default=None)
    ap.add_argument("--listing", action="store_true")
    ap.add_argument("--file", default=None)
    ap.add_argument("--limit", type=int, default=200)
    args = ap.parse_args()

    if args.file:
        blob = open(args.file, "rb").read()
        dump(X.parse_payload(X.decode_xyz(blob)), args.func, args.listing, args.limit)
        return 0

    import game_data
    g = game_data.GameData()
    hits = [(rel, f) for rel, f in g.files.values() if args.pattern.lower() in f.path.lower()]
    if not hits:
        raise SystemExit("no overlay file matching %r" % args.pattern)
    if args.cmd == "list":
        for rel, f in hits:
            print("%-10s %s" % (rel, f.path))
        return 0
    rel, f = hits[0]
    dump(X.parse_payload(X.decode_xyz(g.read(rel, f))), args.func, args.listing, args.limit)
    return 0


if __name__ == "__main__":
    sys.exit(main())
