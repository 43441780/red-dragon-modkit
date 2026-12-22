"""Decode the game's XYZ0 Python script containers and dump their code objects.

The scenario/map logic is shipped as Python 2.7 bytecode:

    .xyz file = "XYZ0\\n\\r" + u16 tag + u32 uncompressed_size + 16-byte digest
                + zlib(marshal.dumps(code_object))

After decompression the payload is a Python 2.7 marshalled code object; its
co_filename still points at the original `.py` (e.g.
`gamedata:/map/scenario/_2x2_showroom_v2/scripting/effetmap/__init__.py`).

    python core\\xyz_script.py list [substring]
    python core\\xyz_script.py dump <substring> [--depth 2]
    python core\\xyz_script.py json <substring> [--out file]

Works against the layered overlay (game_data.GameData) or a single extracted
.xyz file with --file.
"""
import argparse
import json
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import game_data

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAGIC = b"XYZ0\n\r"


# --------------------------------------------------------------- container
def decode_xyz(blob):
    """Return the marshalled payload of an XYZ0 container."""
    if blob[:6] != MAGIC:
        raise ValueError("not an XYZ0 container")
    size = struct.unpack_from(">I", blob, 8)[0]   # big-endian uncompressed size
    digest = blob[12:28]
    raw = zlib.decompress(blob[28:])
    if len(raw) != size:
        raise ValueError("size mismatch: header %d, actual %d" % (size, len(raw)))
    return raw


# ---------------------------------------------------------------- marshal
class Code(object):
    def __init__(self, **kw):
        self.__dict__.update(kw)

    def __repr__(self):
        return "<code %s>" % getattr(self, "name", "?")


class Marshal(object):
    """Minimal Python 2.7 marshal reader (enough for code objects)."""

    def __init__(self, data):
        self.d = data
        self.p = 0
        self.interned = []

    def u8(self):
        v = self.d[self.p]
        self.p += 1
        return v

    def i32(self):
        v = struct.unpack_from("<i", self.d, self.p)[0]
        self.p += 4
        return v

    def i64(self):
        v = struct.unpack_from("<q", self.d, self.p)[0]
        self.p += 8
        return v

    def s(self):
        n = self.i32()
        v = self.d[self.p:self.p + n]
        self.p += n
        return v

    def text(self, b):
        for enc in ("utf-8", "latin-1"):
            try:
                return b.decode(enc)
            except UnicodeDecodeError:
                pass
        return b.decode("latin-1", "replace")

    def read_str_bytes(self):
        """Read a marshal string (tag 's'/'t'/'u'/'R'); return raw bytes."""
        t = chr(self.u8())
        if t == "s":
            return self.s()
        if t == "t":
            v = self.s()
            self.interned.append(v)
            return v
        if t == "R":
            return self.interned[self.i32()]
        if t == "u":
            return self.s()
        raise ValueError("expected string tag, got %r" % t)

    def read_str(self):
        return self.text(self.read_str_bytes())

    def read(self):
        t = chr(self.u8())
        if t == "0":
            return None
        if t == "N":
            return None
        if t == "T":
            return True
        if t == "F":
            return False
        if t == "S":
            return StopIteration
        if t == ".":
            return Ellipsis
        if t == "i":
            return self.i32()
        if t == "I":
            return self.i64()
        if t == "l":
            n = self.i32()
            v = 0
            for i in range(abs(n)):
                d = struct.unpack_from("<H", self.d, self.p)[0]
                self.p += 2
                v |= d << (15 * i)
            return -v if n < 0 else v
        if t == "f":
            n = self.u8()
            v = float(self.d[self.p:self.p + n])
            self.p += n
            return v
        if t == "g":
            v = struct.unpack_from("<d", self.d, self.p)[0]
            self.p += 8
            return v
        if t == "s":
            return self.text(self.s())
        if t == "t":
            v = self.text(self.s())
            self.interned.append(v)
            return v
        if t == "R":
            return self.interned[self.i32()]
        if t == "u":
            return self.text(self.s())
        if t == "(":
            n = self.i32()
            return tuple(self.read() for _ in range(n))
        if t == ")":
            n = self.u8()
            return tuple(self.read() for _ in range(n))
        if t == "[":
            n = self.i32()
            return [self.read() for _ in range(n)]
        if t == "{":
            out = {}
            while True:
                k = self.read()
                if k is None and self.d[self.p - 1:self.p] == b"0":
                    return out
                out[k] = self.read()
        if t in ("<", ">"):
            n = self.i32()
            items = [self.read() for _ in range(n)]
            return set(items) if t == "<" else frozenset(items)
        if t == "c":
            argcount = self.i32()
            nlocals = self.i32()
            stacksize = self.i32()
            flags = self.i32()
            code = self.read_str_bytes()
            consts = self.read()
            names = self.read()
            varnames = self.read()
            freevars = self.read()
            cellvars = self.read()
            filename = self.read_str()
            name = self.read_str()
            firstlineno = self.i32()
            lnotab = self.read_str_bytes()
            return Code(argcount=argcount, nlocals=nlocals, stacksize=stacksize,
                        flags=flags, code=code, consts=consts, names=names,
                        varnames=varnames, freevars=freevars, cellvars=cellvars,
                        filename=filename, name=name, firstlineno=firstlineno,
                        lnotab=lnotab)
        raise ValueError("marshal type %r at offset %d" % (t, self.p - 1))


def parse_payload(raw):
    return Marshal(raw).read()


# ------------------------------------------------------------------- dump
def short(v, limit=60):
    s = repr(v)
    return s if len(s) <= limit else s[:limit - 3] + "..."


def walk_code(code, depth=0, maxdepth=3, out=None):
    out = out if out is not None else []
    out.append({
        "depth": depth,
        "name": getattr(code, "name", "?"),
        "filename": getattr(code, "filename", "?"),
        "argcount": getattr(code, "argcount", 0),
        "line": getattr(code, "firstlineno", 0),
        "consts": [short(c) for c in getattr(code, "consts", ())
                   if not isinstance(c, Code)][:40],
        "names": list(getattr(code, "names", ()))[:40],
        "varnames": list(getattr(code, "varnames", ()))[:20],
        "children": [],
    })
    if depth >= maxdepth:
        return out
    for c in getattr(code, "consts", ()):
        if isinstance(c, Code):
            out[-1]["children"].extend(walk_code(c, depth + 1, maxdepth, []))
    return out


def render(nodes, indent=0):
    lines = []
    for n in nodes:
        pad = "  " * indent
        lines.append("%s%s  (args=%d line=%d)" % (pad, n["name"], n["argcount"], n["line"]))
        strings = [c for c in n["consts"] if c.startswith("'") and len(c) > 3]
        if strings:
            lines.append("%s  strings: %s" % (pad, ", ".join(strings[:10])))
        names = [x for x in n["names"] if not x.startswith("__")]
        if names:
            lines.append("%s  globals: %s" % (pad, ", ".join(names[:12])))
        if n["children"]:
            lines.extend(render(n["children"], indent + 1))
    return lines


def find_in_overlay(substr):
    g = game_data.GameData()
    hits = [(rel, f) for rel, f in g.files.values() if substr.lower() in f.path.lower()]
    return g, hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["list", "dump", "json"])
    ap.add_argument("pattern", nargs="?", default=".xyz")
    ap.add_argument("--file", default=None)
    ap.add_argument("--depth", type=int, default=2)
    ap.add_argument("--out", default=None)
    ap.add_argument("--limit", type=int, default=40)
    args = ap.parse_args()

    if args.file:
        blob = open(args.file, "rb").read()
        files = [("<file>", args.file)]
        reader = lambda: blob
    else:
        g, hits = find_in_overlay(args.pattern)
        files = [(rel, f.path) for rel, f in hits]
        if not files:
            raise SystemExit("no overlay file matching %r" % args.pattern)
        reader = lambda rel=files[0][0]: g.read(rel, next(
            f for r, f in g.files.values() if r == rel))

    if args.cmd == "list":
        print("%d file(s) matching %r" % (len(files), args.pattern))
        for rel, path in files[:args.limit]:
            print("  %-10s %s" % (rel, path))
        return 0

    if not args.file:
        rel, path = files[0]
        blob = g.read(rel, next(f for r, f in g.files.values() if r == rel))
    else:
        path = args.file
    raw = decode_xyz(blob)
    code = parse_payload(raw)
    print("file:    %s" % path)
    print("xyz:     %d B -> marshal %d B" % (len(blob), len(raw)))
    print("module:  %s  (line %d)" % (code.name, code.firstlineno))
    print("source:  %s" % code.filename)
    print("names:   %s" % ", ".join(code.names[:20]))
    nodes = walk_code(code, 0, args.depth)
    if args.cmd == "json":
        text = json.dumps(nodes, ensure_ascii=False, indent=1)
        if args.out:
            open(args.out, "w", encoding="utf-8").write(text)
            print("wrote", args.out)
        else:
            print(text)
    else:
        print("\n".join(render(nodes)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
