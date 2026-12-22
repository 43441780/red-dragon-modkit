"""Rebuild a compiled NDF body with resized sections, and add objects/strings.

The container stores its sections back to back with an absolute-offset TOC; changing
a section's size therefore means recomputing every later offset and moving the TOC.
That is what `rebuild` does.  On top of it:

    add_string(cont, text)          append an entry to STRG -> new string index
    clone_object(cont, doc, oid)    duplicate an object record, bump CHNK, extend TOPO

Object records are copied verbatim (class id + property list + END_MARK), so no
property serialiser is needed: every reference the record holds stays valid.
"""
import struct

import ndf_container as NC

END_MARK = 0xABABABAB



def parse(cont):
    """Parse the (already decompressed) body without asking Ndf to inflate it again."""
    import ndf
    buf = bytearray(cont.header) + bytearray(cont.body)
    struct.pack_into("<I", buf, 12, 12)
    return ndf.Ndf(bytes(buf))


def _toc(cont):
    off = cont.footer_offset - cont.header_size
    body = cont.body
    if struct.unpack_from("<I", body, off)[0] != NC.TOC0:
        raise ValueError("bad TOC")
    n = struct.unpack_from("<I", body, off + 4)[0]
    out = []
    p = off + 8
    for _ in range(n):
        name = body[p:p + 8].split(b"\0")[0].decode("latin-1")
        o, s = struct.unpack_from("<QQ", body, p + 8)
        out.append([name, o, s])
        p += 24
    return out, off


def _toc_bytes(entries):
    out = bytearray(struct.pack("<II", NC.TOC0, len(entries)))
    for name, o, s in entries:
        out += name.encode("latin-1").ljust(8, b"\0") + struct.pack("<QQ", o, s)
    return bytes(out)


def rebuild(cont, replacements):
    """Concatenate every section in offset order, substituting `replacements`."""
    entries, footer_off = _toc(cont)
    ordered = sorted(entries, key=lambda e: e[1])
    base = cont.header_size
    body = bytearray()
    new_entries = []
    for name, o, s in ordered:
        blob = replacements.get(name)
        if blob is None:
            blob = cont.body[o - base:o - base + s]
        new_entries.append([name, len(body) + base, len(blob)])
        body += blob
    new_footer = len(body)
    body += _toc_bytes(new_entries)
    cont.body = bytes(body)
    cont.dirty = True
    cont.footer_offset = new_footer + cont.header_size
    cont.uncompressed_size = len(body) + cont.header_size
    hdr = bytearray(cont.header)
    struct.pack_into("<Q", hdr, 16, cont.footer_offset)
    struct.pack_into("<Q", hdr, 32, cont.uncompressed_size)
    cont.header = bytes(hdr)
    return cont


def _section(cont, name):
    for n, o, s in _toc(cont)[0]:
        if n == name:
            return o - cont.header_size, s
    raise KeyError(name)


def add_string(cont, text):
    """Append a STRG entry; returns its index."""
    off, size = _section(cont, "STRG")
    blob = cont.body[off:off + size]
    # reuse the container parser so the index matches what readers will see
    idx = len(cont.strings())
    p, i = 0, 0
    while p + 4 <= len(blob):
        n = struct.unpack_from("<I", blob, p)[0]
        if n == 0 or p + 4 + n > len(blob):
            break
        p += 4 + n
        i += 1
    if i != idx:
        raise RuntimeError("string walk %d != parser %d" % (i, idx))
    data = text.encode("latin-1")
    new_blob = bytes(blob[:p]) + struct.pack("<I", len(data)) + data + bytes(blob[p:])
    rebuild(cont, {"STRG": new_blob})
    return idx


def object_record(doc, oid):
    """Raw bytes of one object record (class id .. END_MARK)."""
    data = doc.data
    start = doc.objects[oid].offset
    p = start + 4
    while True:
        pid = struct.unpack_from("<I", data, p)[0]
        p += 4
        if pid == END_MARK:
            return bytes(data[start:p])
        _v, p = doc._read_value(p)


def clone_object(cont, doc, oid):
    """Duplicate an object; returns the new object id."""
    oje_off, oje_size = _section(cont, "OBJE")
    chnk_off, chnk_size = _section(cont, "CHNK")
    topo_off, topo_size = _section(cont, "TOPO")

    rec = object_record(doc, oid)
    obje = cont.body[oje_off:oje_off + oje_size] + rec
    chnk = bytearray(cont.body[chnk_off:chnk_off + chnk_size])
    count = struct.unpack_from("<I", chnk, 4)[0]
    struct.pack_into("<I", chnk, 4, count + 1)
    # Object ids are sequential: CHNK has one entry per object, so grow that table too
    if len(chnk) >= 8 + 4 * count:
        chnk += struct.pack("<I", 0)
    topo = bytearray(cont.body[topo_off:topo_off + topo_size])
    topo += struct.pack("<I", count)
    rebuild(cont, {"OBJE": obje, "CHNK": bytes(chnk), "TOPO": bytes(topo)})
    return count


def main():
    import sys
    src = sys.argv[1]
    raw = open(src, "rb").read()
    cont = NC.Container(raw)
    doc = parse(cont)
    print("objects before:", len(doc.objects), "strings:", len(doc.strings))
    idx = add_string(cont, "Hello_From_Editor")
    print("added string index:", idx, "->", cont.strings()[-1][1])
    nid = clone_object(cont, doc, 19974)
    print("cloned Unit_T80 -> new id", nid)
    out = cont.to_bytes()
    open(src.replace(".ndfbin", "_clone.ndfbin"), "wb").write(out)
    d2 = parse(cont)
    print("objects after:", len(d2.objects), "strings:", len(d2.strings))
    print("new object class:", d2.classes[d2.objects[nid].class_id])


if __name__ == "__main__":
    main()
