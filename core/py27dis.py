"""Python 2.7 bytecode disassembler for the game's .xyz scenario scripts.

The .xyz payload is a Python 2.7 marshalled code object (see core/xyz_script.py).
This module turns co_code into a readable listing and, for simple straight-line
sections, reconstructs the original call statements (e.g.
`leveldesign.launcher.launch("ER_207")`).

    python core\\py27dis.py dump "<xyz 路径片段>" [--func name]
    python core\\py27dis.py list

It is a heuristic decompiler: expressions built across branches are printed as a
stack listing, but the call reconstruction covers the common statement pattern.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import xyz_script as X

# Python 2.7 opcode table (opcode.py / dis.py)
OPCODES = {
    0: "STOP_CODE", 1: "POP_TOP", 2: "ROT_TWO", 3: "ROT_THREE", 4: "DUP_TOP",
    5: "ROT_FOUR", 9: "NOP", 10: "UNARY_POSITIVE", 11: "UNARY_NEGATIVE",
    12: "UNARY_NOT", 13: "UNARY_CONVERT", 15: "UNARY_INVERT", 19: "BINARY_POWER",
    20: "BINARY_MULTIPLY", 21: "BINARY_DIVIDE", 22: "BINARY_MODULO",
    23: "BINARY_ADD", 24: "BINARY_SUBTRACT", 25: "BINARY_SUBSCR",
    26: "BINARY_FLOOR_DIVIDE", 27: "BINARY_TRUE_DIVIDE",
    28: "INPLACE_FLOOR_DIVIDE", 29: "INPLACE_TRUE_DIVIDE",
    30: "SLICE+0", 31: "SLICE+1", 32: "SLICE+2", 33: "SLICE+3",
    40: "STORE_SLICE+0", 41: "STORE_SLICE+1", 42: "STORE_SLICE+2", 43: "STORE_SLICE+3",
    50: "DELETE_SLICE+0", 51: "DELETE_SLICE+1", 52: "DELETE_SLICE+2", 53: "DELETE_SLICE+3",
    54: "STORE_MAP", 55: "INPLACE_ADD", 56: "INPLACE_SUBTRACT",
    57: "INPLACE_MULTIPLY", 58: "INPLACE_DIVIDE", 59: "INPLACE_MODULO",
    60: "STORE_SUBSCR", 61: "DELETE_SUBSCR", 62: "BINARY_LSHIFT",
    63: "BINARY_RSHIFT", 64: "BINARY_AND", 65: "BINARY_XOR", 66: "BINARY_OR",
    67: "INPLACE_POWER", 68: "GET_ITER", 70: "PRINT_EXPR", 71: "PRINT_ITEM",
    72: "PRINT_NEWLINE", 73: "PRINT_ITEM_TO", 74: "PRINT_NEWLINE_TO",
    75: "INPLACE_LSHIFT", 76: "INPLACE_RSHIFT", 77: "INPLACE_AND",
    78: "INPLACE_XOR", 79: "INPLACE_OR", 80: "BREAK_LOOP", 81: "WITH_CLEANUP",
    82: "LOAD_LOCALS", 83: "RETURN_VALUE", 84: "IMPORT_STAR", 85: "EXEC_STMT",
    86: "YIELD_VALUE", 87: "POP_BLOCK", 88: "END_FINALLY", 89: "BUILD_CLASS",
    90: "STORE_NAME", 91: "DELETE_NAME", 92: "UNPACK_SEQUENCE", 93: "FOR_ITER",
    94: "LIST_APPEND", 95: "STORE_ATTR", 96: "DELETE_ATTR", 97: "STORE_GLOBAL",
    98: "DELETE_GLOBAL", 99: "DUP_TOPX", 100: "LOAD_CONST", 101: "LOAD_NAME",
    102: "BUILD_TUPLE", 103: "BUILD_LIST", 104: "BUILD_SET", 105: "BUILD_MAP",
    106: "LOAD_ATTR", 107: "COMPARE_OP", 108: "IMPORT_NAME", 109: "IMPORT_FROM",
    110: "JUMP_FORWARD", 111: "JUMP_IF_FALSE_OR_POP", 112: "JUMP_IF_TRUE_OR_POP",
    113: "JUMP_ABSOLUTE", 114: "POP_JUMP_IF_FALSE", 115: "POP_JUMP_IF_TRUE",
    116: "LOAD_GLOBAL", 119: "CONTINUE_LOOP", 120: "SETUP_LOOP",
    121: "SETUP_EXCEPT", 122: "SETUP_FINALLY", 124: "LOAD_FAST",
    125: "STORE_FAST", 126: "DELETE_FAST", 130: "RAISE_VARARGS",
    131: "CALL_FUNCTION", 132: "MAKE_FUNCTION", 133: "BUILD_SLICE",
    134: "MAKE_CLOSURE", 135: "LOAD_CLOSURE", 136: "LOAD_DEREF",
    137: "STORE_DEREF", 140: "CALL_FUNCTION_VAR", 141: "CALL_FUNCTION_KW",
    142: "CALL_FUNCTION_VAR_KW", 143: "SETUP_WITH", 145: "EXTENDED_ARG",
    146: "SET_ADD", 147: "MAP_ADD",
}
NAME_BY_CODE = OPCODES
HAVE_ARGUMENT = 90
CMP_OPS = ("<", "<=", "==", "!=", ">", ">=")
REL_JUMP = {"FOR_ITER", "JUMP_FORWARD", "JUMP_IF_FALSE_OR_POP",
            "JUMP_IF_TRUE_OR_POP", "POP_JUMP_IF_FALSE", "POP_JUMP_IF_TRUE",
            "SETUP_LOOP", "SETUP_EXCEPT", "SETUP_FINALLY", "SETUP_WITH"}
CONST_OPS = {"LOAD_CONST"}
NAME_OPS = {"STORE_NAME", "DELETE_NAME", "LOAD_NAME", "STORE_GLOBAL",
            "DELETE_GLOBAL", "LOAD_GLOBAL", "IMPORT_NAME", "IMPORT_FROM",
            "LOAD_ATTR", "STORE_ATTR", "DELETE_ATTR"}
FAST_OPS = {"LOAD_FAST", "STORE_FAST", "DELETE_FAST", "LOAD_CLOSURE",
            "LOAD_DEREF", "STORE_DEREF"}
BINOPS = {
    "BINARY_ADD": "+", "BINARY_SUBTRACT": "-", "BINARY_MULTIPLY": "*",
    "BINARY_DIVIDE": "/", "BINARY_TRUE_DIVIDE": "/", "BINARY_FLOOR_DIVIDE": "//",
    "BINARY_MODULO": "%", "BINARY_POWER": "**", "BINARY_SUBSCR": "[]",
    "BINARY_LSHIFT": "<<", "BINARY_RSHIFT": ">>", "BINARY_AND": "&",
    "BINARY_OR": "|", "BINARY_XOR": "^",
}


def iter_ops(code_bytes):
    """Yield (offset, opcode, arg) with EXTENDED_ARG handled."""
    i = 0
    ext = 0
    n = len(code_bytes)
    while i < n:
        op = code_bytes[i]
        if op >= HAVE_ARGUMENT:
            if i + 1 >= n:
                break
            arg = code_bytes[i + 1] | (ext << 8)
            yield i, op, arg
            i += 2
            if op == 145:  # EXTENDED_ARG
                ext = arg
            else:
                ext = 0
        else:
            yield i, op, None
            i += 1
            ext = 0


def resolve(code, op, arg, off):
    name = NAME_BY_CODE.get(op, "OP_%d" % op)
    if arg is None:
        return name, "", None
    if op in CONST_OPS:
        consts = code.consts
        val = consts[arg] if 0 <= arg < len(consts) else "?"
        if isinstance(val, X.Code):
            return name, "<code %s>" % val.name, val
        return name, repr(val)[:60], val
    if op in NAME_OPS:
        names = code.names
        return name, names[arg] if 0 <= arg < len(names) else "?", None
    if op in FAST_OPS:
        v = code.varnames
        return name, v[arg] if 0 <= arg < len(v) else "?", None
    if op == 107:  # COMPARE_OP
        return name, CMP_OPS[arg] if 0 <= arg < len(CMP_OPS) else "?", None
    if name in REL_JUMP:
        return name, "-> %d" % (off + 3 + arg), None
    return name, str(arg), None


def disassemble(code, max_ins=4000):
    listing = []
    for off, op, arg in list(iter_ops(code.code))[:max_ins]:
        name, argstr, _ = resolve(code, op, arg, off)
        listing.append((off, name, arg, argstr))
    return listing


def pseudo_calls(code):
    """Heuristic: rebuild simple call statements from the stack machine."""
    stack = []
    lines = []
    for off, op, arg in iter_ops(code.code):
        name, argstr, extra = resolve(code, op, arg, off)
        if name == "LOAD_CONST":
            stack.append(repr(extra) if not isinstance(extra, X.Code) else "<func>")
        elif name in ("LOAD_NAME", "LOAD_GLOBAL", "LOAD_FAST", "LOAD_DEREF",
                      "LOAD_CLOSURE"):
            stack.append(argstr)
        elif name == "LOAD_ATTR":
            base = stack.pop() if stack else "?"
            stack.append("%s.%s" % (base, argstr))
        elif name in ("BINARY_ADD", "BINARY_SUBTRACT", "BINARY_MULTIPLY",
                      "BINARY_DIVIDE", "BINARY_TRUE_DIVIDE", "BINARY_MODULO",
                      "BINARY_POWER", "BINARY_AND", "BINARY_OR", "BINARY_XOR"):
            b = stack.pop() if stack else "?"
            a = stack.pop() if stack else "?"
            stack.append("(%s %s %s)" % (a, BINOPS[name], b))
        elif name == "COMPARE_OP":
            b = stack.pop() if stack else "?"
            a = stack.pop() if stack else "?"
            stack.append("%s %s %s" % (a, argstr, b))
        elif name in ("BUILD_TUPLE", "BUILD_LIST"):
            items = [stack.pop() for _ in range(arg) if stack]
            items.reverse()
            bracket = "()" if name == "BUILD_TUPLE" else "[]"
            stack.append(bracket[0] + ", ".join(items) + bracket[1])
        elif name == "BUILD_MAP":
            pairs = []
            for _ in range(arg):
                v = stack.pop() if stack else "?"
                k = stack.pop() if stack else "?"
                pairs.append("%s: %s" % (k, v))
            stack.append("{" + ", ".join(reversed(pairs)) + "}")
        elif name == "CALL_FUNCTION":
            npos = arg & 0xFF
            nkw = arg >> 8
            args = [stack.pop() for _ in range(npos + 2 * nkw) if stack]
            args.reverse()
            fn = stack.pop() if stack else "?"
            rendered = ", ".join(a for a in args)
            lines.append("%s(%s)" % (fn, rendered))
        elif name in ("STORE_NAME", "STORE_GLOBAL", "STORE_FAST"):
            v = stack.pop() if stack else "?"
            lines.append("%s = %s" % (argstr, v))
        elif name == "STORE_ATTR":
            v = stack.pop() if stack else "?"
            obj = stack.pop() if stack else "?"
            lines.append("%s.%s = %s" % (obj, argstr, v))
        elif name == "POP_TOP":
            if stack:
                v = stack.pop()
                if not v.startswith("("):
                    lines.append(v)
        elif name in ("RETURN_VALUE", "RETURN"):
            v = stack.pop() if stack else ""
            if v:
                lines.append("return %s" % v)
            stack.clear()
    return lines


def render_listing(code, out=None, limit=400):
    out = out if out is not None else []
    out.append("%-6s %-22s %s" % ("offset", "op", "arg"))
    for off, name, arg, argstr in disassemble(code)[:limit]:
        out.append("%-6d %-22s %s" % (off, name, argstr))
    return out


def find_code_nodes(code, out=None):
    out = out if out is not None else []
    out.append(code)
    for c in getattr(code, "consts", ()):
        if isinstance(c, X.Code):
            find_code_nodes(c, out)
    return out


def dump_tree(code, want=None, show_listing=True):
    nodes = find_code_nodes(code)
    for c in nodes:
        if want and c.name != want:
            continue
        print("=" * 78)
        print("code: %s   args=%d  line=%d  consts=%d names=%d" % (
            c.name, c.argcount, c.firstlineno, len(c.consts), len(c.names)))
        print("source:", c.filename)
        calls = pseudo_calls(c)
        if calls:
            print("-- reconstructed statements --")
            for line in calls[:80]:
                print("   ", line)
        if show_listing:
            print("-- bytecode listing --")
            for line in render_listing(c)[:200]:
                print("   ", line)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["dump", "list"])
    ap.add_argument("pattern", nargs="?", default=".xyz")
    ap.add_argument("--func", default=None)
    ap.add_argument("--no-listing", action="store_true")
    ap.add_argument("--file", default=None)
    args = ap.parse_args()

    if args.file:
        blob = open(args.file, "rb").read()
        code = X.parse_payload(X.decode_xyz(blob))
        dump_tree(code, args.func, not args.no_listing)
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
    code = X.parse_payload(X.decode_xyz(g.read(rel, f)))
    dump_tree(code, args.func, not args.no_listing)
    return 0


if __name__ == "__main__":
    sys.exit(main())
