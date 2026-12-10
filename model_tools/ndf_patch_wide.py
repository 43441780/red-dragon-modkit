"""Patch BOTH representations of a model path in NDF titles of an NDF .dat:

1. the ASCII STRG string   ("GameData:/Assets/3D/..." with forward slashes)
2. the UTF-16 wide copy stored in the OBJE section ("GameData:Assets\\3D\\..." with
   backslashes), which the engine uses for its runtime wide-name list.

Both replacements keep the byte length, so the NDF body size is unchanged (only the
zlib stream changes); the .dat entry is spliced back with dat_splice.py semantics.
Multiple matching titles are handled sequentially with temporary files so the stored
offsets stay consistent.

    python tools\\ndf_patch_wide.py <ndf.dat> <old-ascii> <new-ascii>
                                   <old-wide> <new-wide> <out.dat>
"""
import hashlib
import os
import struct
import sys
import tempfile

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import edat
import edat_write
import ndf_container


def splice_one(dat_path, inner_path, blob, out_path):
    w = edat_write.EdatWriter(dat_path)
    rec = None
    for r in w.records:
        if r[0].lower() == inner_path.lower():
            rec = r
            break
    if rec is None:
        raise SystemExit("record not found: " + inner_path)
    name, off_pos, size_pos, md5_pos, offset, size = rec
    delta = len(blob) - size
    data = bytearray(w.data)
    if len(blob) < size:
        blob = blob + b"\0" * (-delta)
        delta = 0
    start = w.file_offset + offset
    data[start:start + size] = blob
    struct.pack_into("<q", data, size_pos, len(blob))
    if delta:
        for r in w.records:
            if r[4] > offset:
                struct.pack_into("<q", data, r[1], r[4] + delta)
        struct.pack_into("<I", data, 37, w.file_length + delta)
    dict_copy = bytearray(data[w.dict_offset:w.dict_offset + w.dict_length])
    dict_copy[md5_pos - w.dict_offset:md5_pos - w.dict_offset + 16] = hashlib.md5(blob).digest()
    data[w.dict_offset:w.dict_offset + w.dict_length] = dict_copy
    data[49:65] = hashlib.md5(bytes(dict_copy)).digest()
    with open(out_path, "wb") as f:
        f.write(bytes(data))


def main():
    if len(sys.argv) < 7:
        print(__doc__)
        return 2
    dat_path, old_a, new_a, old_w, new_w, out = sys.argv[1:7]
    # The splice path below handles size deltas, so differing replacement
    # lengths are allowed; older callers passed equal-length strings only.

    c = edat.EdatContainer(dat_path)
    patches = []
    for f in c.files:
        blob = c.read(f)
        if not blob:
            continue
        try:
            cont = ndf_container.Container(blob)
        except Exception:
            continue
        changed = False
        n_ascii = len(cont.find_string(old_a))
        if n_ascii:
            cont.patch_string(old_a, new_a)
            changed = True
        # UTF-16 wide copy lives in the raw body (OBJE section)
        body = bytearray(cont.body)
        w_old = old_w.encode("utf-16-le")
        w_new = new_w.encode("utf-16-le")
        n_wide = body.count(w_old)
        if n_wide:
            body = bytearray(bytes(body).replace(w_old, w_new))
            cont.body = bytes(body)
            cont.dirty = True
            changed = True
        if changed:
            new_blob = cont.to_bytes()
            patches.append((f.path or f.name, new_blob))
            print("%s: ascii=%d wide=%d  %d -> %d bytes"
                  % (f.path or f.name, n_ascii, n_wide, len(blob), len(new_blob)))
    c.close()
    if not patches:
        raise SystemExit("nothing matched")

    cur = dat_path
    temps = []
    for name, blob in patches:
        fd, tmp = tempfile.mkstemp(suffix=".dat", dir=os.path.dirname(out) or None)
        os.close(fd)
        splice_one(cur, name, blob, tmp)
        if cur != dat_path:
            try:
                os.unlink(cur)
            except OSError:
                pass
        cur = tmp
        temps.append(tmp)
    data = open(cur, "rb").read()
    with open(out, "wb") as f:
        f.write(data)
    for t in temps:
        if os.path.abspath(t) != os.path.abspath(out) and os.path.exists(t):
            try:
                os.unlink(t)
            except OSError:
                pass
    print("wrote", out, len(data), "bytes")


if __name__ == "__main__":
    main()
