"""Compiled NDF ("CNDF") reader, ported from moddingSuite's NdfbinReader
(MIT, Copyright (c) 2021 Ian Staples; see THIRD_PARTY_NOTICES.md).

Layout
------
header (28 bytes):
    char  magic[4]      'EUG0'
    u32   zero
    char  tag[4]        'CNDF'
    u32   flags         128 -> body is zlib-compressed
    u64   footer_offset
    u64   header_size
    u64   uncompressedsize

footer ("TOC0") at footer_offset:
    char  magic[4]
    u32   entry_count
    entry_count x { char name[8]; i64 offset; i64 size }

sections: CLAS, PROP, STRG, TRAN, TOPO, IMPR, EXPR, CHNK, OBJE
"""
import struct
import sys
import zlib

EUG0 = 0x30475545
CNDF = 0x46444E43
TOC0 = 0x30434F54
END_MARK = 0xABABABAB

# NdfType enum
T_BOOL, T_INT8 = 0x00, 0x01
T_INT32, T_UINT32 = 0x02, 0x03
T_TIME64, T_FLOAT32, T_FLOAT64 = 0x04, 0x05, 0x06
T_TABLESTRING, T_WIDESTRING, T_REFERENCE = 0x07, 0x08, 0x09
T_VECTOR, T_COLOR128, T_COLOR32, T_TRIPPLEINT = 0x0B, 0x0C, 0x0D, 0x0E
T_LIST, T_MAPLIST, T_LONG = 0x11, 0x12, 0x13
T_BLOB, T_INT16, T_UINT16 = 0x14, 0x18, 0x19
T_TABLESTRINGFILE, T_LOCALISATIONHASH = 0x1C, 0x1D
T_ZIPBLOB, T_EUGINT2, T_EUGFLOAT2 = 0x1E, 0x1F, 0x21
T_MAP, T_HASH = 0x22, 0x25
T_TRANSTABLE = 0xAAAAAAAA
T_OBJECTREF = 0xBBBBBBBB
T_UNSET = 0xEEEEEEEE

TYPE_NAMES = {
    0x00: "Bool", 0x01: "Int8", 0x02: "Int32", 0x03: "UInt32", 0x04: "Time64",
    0x05: "Float32", 0x06: "Float64", 0x07: "TableString", 0x08: "WideString",
    0x09: "Reference", 0x0B: "Vector", 0x0C: "Color128", 0x0D: "Color32",
    0x0E: "TripleInt", 0x11: "List", 0x12: "MapList", 0x13: "Long", 0x14: "Blob",
    0x18: "Int16", 0x19: "UInt16", 0x1C: "TableStringFile", 0x1D: "LocalisationHash",
    0x1E: "ZipBlob", 0x1F: "EugInt2", 0x21: "EugFloat2", 0x22: "Map", 0x25: "Hash",
    0xAAAAAAAA: "TransTableReference", 0xBBBBBBBB: "ObjectReference", 0xEEEEEEEE: "Unset",
}

SIZES = {
    0x00: 1, 0x01: 1, 0x18: 2, 0x19: 2,
    0x02: 4, 0x03: 4, 0x05: 4, 0x07: 4, 0x08: 4, 0x0D: 4, 0x1C: 4, 0xAAAAAAAA: 4,
    0x06: 8, 0x13: 8, 0x1D: 8, 0xBBBBBBBB: 8, 0x1F: 8, 0x21: 8, 0x04: 8,
    0x0E: 12, 0x0B: 12, 0x0C: 16, 0x1A: 16, 0x25: 16,
}


class NdfError(Exception):
    pass


class Value(object):
    __slots__ = ("type", "value", "items", "length", "off")

    def __init__(self, type_, value=None, items=None, length=None):
        self.type = type_
        self.value = value
        self.items = items
        self.length = length
        self.off = None

    def text(self):
        t = self.type
        if t in (T_LIST, T_MAPLIST):
            return "[%s x%d]" % (TYPE_NAMES.get(t), len(self.items or []))
        if t == T_MAP:
            return "{%s => %s}" % (self.items[0].text(), self.items[1].text())
        if t in (T_BLOB, T_ZIPBLOB):
            return "<blob %d>" % (self.length or 0)
        if t == T_WIDESTRING:
            return repr(self.value)
        return str(self.value)


class Property(object):
    __slots__ = ("id", "name", "class_id", "value_type")

    def __init__(self, pid, name, class_id=None, value_type=None):
        self.id = pid
        self.name = name
        self.class_id = class_id
        self.value_type = value_type


class Object(object):
    __slots__ = ("id", "class_id", "props", "offset", "top")

    def __init__(self, oid, class_id):
        self.id = oid
        self.class_id = class_id
        self.props = []
        self.offset = 0
        self.top = False


class Ndf(object):
    def __init__(self, data, path=None):
        self.path = path
        self.raw_size = len(data)
        self.compressed = False
        self.header_size = 0
        self.footer_offset = 0
        self.uncompressed_size = 0
        self.sections = {}
        self.classes = []      # list of names
        self.class_offsets = []
        self.properties = []
        self.strings = []
        self.trans = []
        self.top_objects = set()
        self.objects = []

        if len(data) < 28 or struct.unpack_from("<I", data, 0)[0] != EUG0:
            raise NdfError("not an EUG0/CNDF file")
        tag = struct.unpack_from("<I", data, 8)[0]
        if tag != CNDF:
            raise NdfError("missing CNDF at 0x08")
        flags = struct.unpack_from("<I", data, 12)[0]
        self.footer_offset, self.header_size, self.uncompressed_size = struct.unpack_from("<QQQ", data, 16)
        self.compressed = (flags == 128)
        if self.compressed:
            body = data[self.header_size:]
            payload = None
            for skip in (4, 0):
                d = zlib.decompressobj(15)
                try:
                    out = d.decompress(body[skip:])
                    out += d.flush()
                except zlib.error:
                    continue
                if len(out) >= 16:
                    payload = out
                    break
            if payload is None:
                raise NdfError("cannot inflate NDF body")
            data = data[:self.header_size] + payload
        self.data = data
        self._read_footer()
        self._read_classes()
        self._read_properties()
        self._read_strings()
        self._read_trans()
        self._read_uint_list("TOPO", self.top_objects)
        self._read_objects()

    # ------------------------------------------------------------- sections
    def _read_footer(self):
        data = self.data
        if struct.unpack_from("<I", data, self.footer_offset)[0] != TOC0:
            raise NdfError("footer does not start with TOC0")
        count = struct.unpack_from("<I", data, self.footer_offset + 4)[0]
        pos = self.footer_offset + 8
        for _ in range(count):
            name = data[pos:pos + 8].split(b"\0")[0].decode("latin-1")
            off, size = struct.unpack_from("<QQ", data, pos + 8)
            self.sections[name] = (off, size)
            pos += 24

    def section(self, name):
        if name not in self.sections:
            raise NdfError("missing section %s" % name)
        return self.sections[name]

    def _read_classes(self):
        off, size = self.section("CLAS")
        data = self.data
        pos = off
        end = off + size
        while pos < end:
            n = struct.unpack_from("<i", data, pos)[0]
            pos += 4
            self.classes.append(data[pos:pos + n].decode("latin-1"))
            pos += n

    def _read_properties(self):
        off, size = self.section("PROP")
        data = self.data
        pos = off
        end = off + size
        pid = 0
        while pos < end:
            n = struct.unpack_from("<i", data, pos)[0]
            pos += 4
            name = data[pos:pos + n].decode("latin-1")
            pos += n
            class_id = struct.unpack_from("<I", data, pos)[0]
            pos += 4
            self.properties.append(Property(pid, name, class_id))
            pid += 1

    def _read_strings(self):
        off, size = self.section("STRG")
        data = self.data
        pos = off
        end = off + size
        while pos < end:
            n = struct.unpack_from("<i", data, pos)[0]
            pos += 4
            self.strings.append(data[pos:pos + n].decode("latin-1"))
            pos += n

    def _read_trans(self):
        if "TRAN" not in self.sections:
            return
        off, size = self.section("TRAN")
        data = self.data
        pos = off
        end = off + size
        while pos < end:
            n = struct.unpack_from("<i", data, pos)[0]
            pos += 4
            self.trans.append(data[pos:pos + n].decode("latin-1"))
            pos += n

    def _read_uint_list(self, name, target):
        if name not in self.sections:
            return
        off, size = self.section(name)
        n = size // 4
        target.update(struct.unpack_from("<%dI" % n, self.data, off))

    # -------------------------------------------------------------- objects
    def _read_objects(self):
        off, size = self.section("CHNK")
        count = struct.unpack_from("<I", self.data, off + 4)[0]
        off, size = self.section("OBJE")
        data = self.data
        pos = off
        for i in range(count):
            start = pos
            class_id = struct.unpack_from("<i", data, pos)[0]
            pos += 4
            obj = Object(i, class_id)
            obj.offset = start
            obj.top = i in self.top_objects
            while True:
                if pos + 4 > len(data):
                    raise NdfError("truncated object %d" % i)
                prop_id = struct.unpack_from("<I", data, pos)[0]
                pos += 4
                if prop_id == END_MARK:
                    break
                val, pos = self._read_value(pos)
                obj.props.append((prop_id, val))
            self.objects.append(obj)

    def _read_value(self, pos):
        data = self.data
        t = struct.unpack_from("<I", data, pos)[0]
        pos += 4
        if t == T_REFERENCE:
            t = struct.unpack_from("<I", data, pos)[0]
            pos += 4
        if t in (T_LIST, T_MAPLIST, T_BLOB, T_ZIPBLOB):
            n = struct.unpack_from("<I", data, pos)[0]
            pos += 4
            if t == T_BLOB:
                v = Value(t, value=data[pos:pos + n], length=n)
                v.off = pos
                return v, pos + n
            if t == T_ZIPBLOB:
                v = Value(t, value=data[pos:pos + n], length=n)
                v.off = pos
                return v, pos + n
            items = []
            if t == T_LIST:
                for _ in range(n):
                    v, pos = self._read_value(pos)
                    items.append(v)
            else:
                for _ in range(n):
                    k, pos = self._read_value(pos)
                    v, pos = self._read_value(pos)
                    items.append((k, v))
            v = Value(t, items=items, length=n)
            v.off = pos
            return v, pos
        if t == T_MAP:
            k, pos = self._read_value(pos)
            v, pos = self._read_value(pos)
            return Value(t, items=(k, v)), pos
        if t == T_WIDESTRING:
            n = struct.unpack_from("<I", data, pos)[0]
            pos += 4
            raw = data[pos:pos + n]
            v = Value(t, value=raw.decode("utf-16-le", "replace"), length=n)
            v.off = pos
            return v, pos + n
        size = SIZES.get(t)
        if size is None:
            raise NdfError("unknown type 0x%08x at 0x%x" % (t, pos - 4))
        raw = data[pos:pos + size]
        v = Value(t, value=decode_scalar(t, raw), length=size)
        v.off = pos
        return v, pos + size


def decode_scalar(t, raw):
    if t == T_BOOL:
        return raw[0] != 0
    if t == T_INT8:
        return struct.unpack("<b", raw)[0]
    if t == T_INT16:
        return struct.unpack("<h", raw)[0]
    if t == T_UINT16:
        return struct.unpack("<H", raw)[0]
    if t == T_INT32:
        return struct.unpack("<i", raw)[0]
    if t == T_UINT32:
        return struct.unpack("<I", raw)[0]
    if t == T_FLOAT32:
        return struct.unpack("<f", raw)[0]
    if t == T_FLOAT64:
        return struct.unpack("<d", raw)[0]
    if t == T_LONG:
        return struct.unpack("<q", raw)[0]
    if t == T_TABLESTRING or t == T_TABLESTRINGFILE:
        return struct.unpack("<i", raw)[0]          # string index
    if t == T_TRANSTABLE:
        return struct.unpack("<i", raw)[0]
    if t == T_OBJECTREF:
        return struct.unpack("<II", raw)
    if t == T_VECTOR:
        return struct.unpack("<3f", raw)
    if t == T_COLOR32:
        return struct.unpack("<4B", raw)
    if t == T_COLOR128:
        return struct.unpack("<4f", raw)
    if t == T_LOCALISATIONHASH:
        return struct.unpack("<Q", raw)[0]
    if t == T_EUGINT2:
        return struct.unpack("<2i", raw)
    if t == T_EUGFLOAT2:
        return struct.unpack("<2f", raw)
    if t == T_TRIPPLEINT:
        return struct.unpack("<3i", raw)
    return raw


def load(path):
    with open(path, "rb") as f:
        return Ndf(f.read(), path)


def main(argv=None):
    argv = argv or sys.argv[1:]
    if not argv:
        print("usage: ndf.py <file.ndfbin> [info|classes|strings|objects [classname]]")
        return 1
    path = argv[0]
    cmd = argv[1] if len(argv) > 1 else "info"
    n = load(path)
    if cmd == "info":
        print("file: %s" % path)
        print("  compressed=%s header=0x%x footer=0x%x size=%d/%d" %
              (n.compressed, n.header_size, n.footer_offset, n.raw_size, len(n.data)))
        print("  sections: %s" % ", ".join("%s(0x%x,%d)" % (k, v[0], v[1]) for k, v in sorted(n.sections.items())))
        print("  classes=%d props=%d strings=%d trans=%d objects=%d top=%d" %
              (len(n.classes), len(n.properties), len(n.strings), len(n.trans), len(n.objects), len(n.top_objects)))
    elif cmd == "classes":
        for name in n.classes:
            print(name)
    elif cmd == "strings":
        for i, s in enumerate(n.strings):
            print("%5d %s" % (i, s))
    elif cmd == "objects":
        want = argv[2] if len(argv) > 2 else None
        pname = {p.id: p.name for p in n.properties}
        for o in n.objects:
            cname = n.classes[o.class_id]
            if want and cname != want:
                continue
            print("#%d class=%s top=%s" % (o.id, cname, o.top))
            for pid, val in o.props:
                print("   %-40s %-14s %s" % (pname.get(pid, "?%d" % pid), TYPE_NAMES.get(val.type, val.type), val.text()))
    else:
        print("unknown command")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
