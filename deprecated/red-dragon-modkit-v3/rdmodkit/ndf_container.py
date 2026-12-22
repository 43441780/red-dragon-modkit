"""Read / patch / rewrite a compiled NDF ("CNDF") container without re-serialising it.

Format based on the MIT-licensed ModdingSuite project
(https://github.com/is-consulting/moddingSuite, Copyright (c) 2021 Ian Staples);
see THIRD_PARTY_NOTICES.md.

Layout
    +0   'EUG0'
    +4   u32 zero
    +8   'CNDF'
    +12  u32 flags          128 = body is zlib compressed, 12 = stored
    +16  u64 footer_offset  (offset of TOC0 *inside the uncompressed body*)
    +24  u64 header_size
    +32  u64 uncompressed_size
    +40  body              (zlib stream, sometimes preceded by 4 bytes)

Because every string lives in the STRG section and is referenced by a 4-byte
index, a same-length string swap can be done in place: no offsets shift, so the
whole file round-trips byte-for-byte.

    python tools\\ndf_container.py info <file>
    python tools\\ndf_container.py roundtrip <file>
    python tools\\ndf_container.py patch <in> <out> <old> <new>
"""
import struct
import sys
import zlib

EUG0 = 0x30475545
CNDF = 0x46444E43
TOC0 = 0x30434F54


class Container(object):
    def __init__(self, data):
        self.raw = bytes(data)
        self.dirty = False
        if len(data) < 40 or struct.unpack_from("<I", data, 0)[0] != EUG0:
            raise ValueError("not an EUG0 file")
        if struct.unpack_from("<I", data, 8)[0] != CNDF:
            raise ValueError("missing CNDF tag")
        self.flags = struct.unpack_from("<I", data, 12)[0]
        self.footer_offset, self.header_size, self.uncompressed_size = \
            struct.unpack_from("<QQQ", data, 16)
        self.header = bytes(data[:self.header_size])
        self.prefix = b""
        if self.flags == 128:
            body = data[self.header_size:]
            out = None
            for skip in (4, 0):
                try:
                    d = zlib.decompressobj(15)
                    out = d.decompress(body[skip:]) + d.flush()
                except zlib.error:
                    out = None
                    continue
                if out and len(out) >= 16:
                    self.prefix = body[:skip]
                    break
                out = None
            if out is None:
                raise ValueError("cannot inflate body")
            self.body = out
        else:
            self.body = bytes(data[self.header_size:self.header_size + self.uncompressed_size])

    # ---------------------------------------------------------------- sections
    def sections(self):
        off = self.footer_offset - self.header_size
        if off < 0 or struct.unpack_from("<I", self.body, off)[0] != TOC0:
            off = self.footer_offset
        if struct.unpack_from("<I", self.body, off)[0] != TOC0:
            raise ValueError("footer is not TOC0 (tried %d and %d)"
                             % (self.footer_offset - self.header_size, self.footer_offset))
        self._footer_off = off
        n = struct.unpack_from("<I", self.body, off + 4)[0]
        out = {}
        p = off + 8
        for _ in range(n):
            name = self.body[p:p + 8].split(b"\0")[0].decode("latin-1")
            o, s = struct.unpack_from("<QQ", self.body, p + 8)
            out[name] = (o, s)
            p += 24
        return out

    def body_offset(self, name):
        """TOC offsets are absolute in the header+body buffer; body ones are -header."""
        off, size = self.sections()[name]
        return off - self.header_size, size

    def strings(self):
        """STRG is a flat sequence of <u32 length><bytes>, not NUL separated."""
        off, size = self.body_offset("STRG")
        blob = self.body[off:off + size]
        out = []
        p = 0
        while p + 4 <= len(blob):
            n = struct.unpack_from("<I", blob, p)[0]
            p += 4
            if n == 0 or p + n > len(blob):
                break
            out.append((off + p, blob[p:p + n].decode("latin-1")))
            p += n
        return out

    def find_string(self, needle):
        hits = []
        for off, s in self.strings():
            if s == needle:
                hits.append(off)
        return hits

    def patch_string(self, old, new):
        if len(old) != len(new):
            raise ValueError("patch must keep the length (%d != %d)" % (len(old), len(new)))
        hits = self.find_string(old)
        if not hits:
            raise KeyError("string not found: %r" % old)
        body = bytearray(self.body)
        for off in hits:
            body[off:off + len(old)] = new.encode("latin-1")
        self.body = bytes(body)
        self.dirty = True
        return len(hits)

    # ------------------------------------------------------------------- write
    def to_bytes(self):
        if not self.dirty:
            return self.raw
        # the 4-byte prefix in front of the zlib stream is the uncompressed body
        # length; it has to follow any resize
        prefix = struct.pack("<I", len(self.body)) if self.prefix else b""
        if self.flags == 128:
            comp = zlib.compress(self.body, 9)
            return self.header + prefix + comp
        return self.header + self.body


def main():
    argv = sys.argv[1:]
    if not argv:
        print(__doc__)
        return 1
    cmd = argv[0]
    if cmd == "info":
        c = Container(open(argv[1], "rb").read())
        print("file            %s" % argv[1])
        print("flags           %d (%s)" % (c.flags, "zlib" if c.flags == 128 else "stored"))
        print("header_size     %d" % c.header_size)
        print("footer_offset   %d" % c.footer_offset)
        print("uncompressed    %d" % c.uncompressed_size)
        print("body            %d bytes, prefix %r" % (len(c.body), c.prefix))
        for name, (o, s) in sorted(c.sections().items()):
            print("  %-6s off %-9d size %d" % (name, o, s))
        print("strings         %d" % len(c.strings()))
        return 0
    if cmd == "roundtrip":
        raw = open(argv[1], "rb").read()
        c = Container(raw)
        out = c.to_bytes()
        same = out == raw
        print("original %d bytes -> rewritten %d bytes, identical: %s" % (len(raw), len(out), same))
        if not same:
            c2 = Container(out)
            print("  body identical:", c2.body == c.body)
            for i in range(min(len(raw), len(out))):
                if raw[i] != out[i]:
                    print("  first difference at 0x%X" % i)
                    break
        return 0
    if cmd == "patch":
        src, dst, old, new = argv[1:5]
        c = Container(open(src, "rb").read())
        n = c.patch_string(old, new)
        open(dst, "wb").write(c.to_bytes())
        print("patched %d occurrence(s) -> %s" % (n, dst))
        c2 = Container(open(dst, "rb").read())
        print("verify:", c2.find_string(new), "new hits,", len(c2.find_string(old)), "old left")
        return 0
    print("unknown command")
    return 1


if __name__ == "__main__":
    sys.exit(main())
