"""Extract text from a legacy Word 97-2003 .doc (OLE) using olefile + piece table."""
import struct
import sys

import olefile


def extract(fn):
    ole = olefile.OleFileIO(fn)
    wd = ole.openstream("WordDocument").read()
    flags = struct.unpack_from("<H", wd, 0x0A)[0]
    tbl_name = "1Table" if (flags >> 9) & 1 else "0Table"
    tbl = ole.openstream(tbl_name).read()
    fcClx, lcbClx = struct.unpack_from("<II", wd, 0x01A2)
    clx = tbl[fcClx:fcClx + lcbClx]
    i = 0
    plc = None
    while i < len(clx):
        if clx[i] == 0x01:
            cb = struct.unpack_from("<H", clx, i + 1)[0]
            i += 3 + cb
        elif clx[i] == 0x02:
            lcb = struct.unpack_from("<I", clx, i + 1)[0]
            plc = clx[i + 5:i + 5 + lcb]
            break
        else:
            raise ValueError("bad clx byte %r at %d" % (clx[i], i))
    n = (len(plc) - 4) // 12
    cps = [struct.unpack_from("<I", plc, 4 * k)[0] for k in range(n + 1)]
    out = []
    for k in range(n):
        pcd = plc[4 * (n + 1) + 8 * k:4 * (n + 1) + 8 * (k + 1)]
        fc = struct.unpack_from("<I", pcd, 2)[0]
        compressed = bool(fc & 0x40000000)
        fcv = fc & 0x3FFFFFFF
        nchars = cps[k + 1] - cps[k]
        if compressed:
            off = fcv // 2
            out.append(wd[off:off + nchars].decode("cp1252", errors="replace"))
        else:
            off = fcv
            out.append(wd[off:off + nchars * 2].decode("utf-16le", errors="replace"))
    text = "".join(out)
    return text


def clean(t):
    t = t.replace("\x07", "\t").replace("\r", "\n").replace("\x0b", "\n").replace("\x0c", "\n\n")
    t = t.replace("\x01", "").replace("\x02", "").replace("\x08", "").replace("\x13", "").replace("\x14", "").replace("\x15", "")
    t = t.replace("\u0000", "")
    return t


if __name__ == "__main__":
    src = sys.argv[1]
    dst = sys.argv[2]
    txt = clean(extract(src))
    with open(dst, "w", encoding="utf-8") as f:
        f.write(txt)
    print("chars:", len(txt), "lines:", txt.count("\n"))
