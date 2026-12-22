"""Edit scalar properties of a compiled NDF in place.

Because the parser records the byte offset of every value, a same-size scalar can
be patched directly in the decompressed body and written back without
re-serialising the whole file.

    python core\\ndf_edit.py test <file.ndfbin>
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ndf
import ndf_container


class NdfEditor(object):
    def __init__(self, raw):
        self.cont = ndf_container.Container(raw)
        # parse the already-decompressed body: build a "stored" copy so ndf.Ndf
        # does not try to inflate it again
        combined = bytearray(self.cont.header) + bytearray(self.cont.body)
        struct.pack_into("<I", combined, 12, 12)
        self.doc = ndf.Ndf(bytes(combined))
        self.cname = {i: c for i, c in enumerate(self.doc.classes)}
        self.pname = {p.id: p.name for p in self.doc.properties}
        self.body = bytearray(self.cont.body)
        self.base = self.doc.header_size      # doc offsets include the header

    # ------------------------------------------------------------------ query
    def units(self):
        return [o for o in self.doc.objects if self.cname.get(o.class_id) == "TUniteDescriptor"]

    def props(self, obj):
        out = []
        for pid, val in obj.props:
            out.append(dict(name=self.pname.get(pid, "?%d" % pid), type=val.type,
                            value=val.value if val.type not in (0x11, 0x12, 0x22) else None,
                            items=val.items if val.type in (0x11, 0x12, 0x22) else None,
                            off=val.off, length=val.length))
        return out

    def find(self, obj, name):
        for pid, val in obj.props:
            if self.pname.get(pid) == name:
                return val
        for pid, val in obj.props:
            if val.type == ndf.T_LIST and val.items:
                for it in val.items:
                    if it.type in (ndf.T_OBJECTREF, ndf.T_REFERENCE) and isinstance(it.value, int):
                        pass
        return None

    # ------------------------------------------------------------------- edit
    def set_scalar(self, obj, name, new):
        val = self.find(obj, name)
        if val is None:
            raise KeyError(name)
        size = val.length
        pos = val.off - self.base
        if val.type == ndf.T_FLOAT32:
            data = struct.pack("<f", float(new))
        elif val.type == ndf.T_FLOAT64:
            data = struct.pack("<d", float(new))
        elif val.type == ndf.T_INT32:
            data = struct.pack("<i", int(new))
        elif val.type == ndf.T_UINT32:
            data = struct.pack("<I", int(new))
        elif val.type == ndf.T_INT16:
            data = struct.pack("<h", int(new))
        elif val.type == ndf.T_UINT16:
            data = struct.pack("<H", int(new))
        elif val.type == ndf.T_INT8:
            data = struct.pack("<b", int(new))
        elif val.type == ndf.T_BOOL:
            data = bytes([1 if new else 0])
        else:
            raise TypeError("unsupported scalar type 0x%x" % val.type)
        assert len(data) == size, (len(data), size)
        self.body[pos:pos + size] = data
        val.value = new
        self.cont.body = bytes(self.body)
        self.cont.dirty = True
        return pos, size

    def to_bytes(self):
        return self.cont.to_bytes()


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        raw = open(sys.argv[2], "rb").read()
        ed = NdfEditor(raw)
        units = ed.units()
        print("units:", len(units))
        for u in units[:3]:
            nm = None
            for pid, val in u.props:
                if ed.pname.get(pid) == "ClassNameForDebug":
                    nm = val.value
            print("  #%d %s" % (u.id, nm))
        u = units[0]
        v = ed.find(u, "HitRollSizeModifier")
        print("before: %s @%d (body %d)" % (v.value, v.off, v.off - ed.base))
        pos, size = ed.set_scalar(u, "HitRollSizeModifier", 20.0)
        out = ed.to_bytes()
        print("patched at body %d, new file %d bytes (was %d)" % (pos, len(out), len(raw)))
        ed2 = NdfEditor(out)
        v2 = ed2.find(ed2.units()[0], "HitRollSizeModifier")
        print("after reload: %s" % v2.value)
        return 0
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main())
