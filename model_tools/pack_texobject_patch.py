"""Patch (<-> restore) the model path inside the per-model texturegroup texobject ndfbin
that lives in every pack layer ZZ_1.dat.

The file `pc\\texturegroup\\assets\\3d\\units\\us\\m35_cargo\\texobject_.ndfbin` contains the
mix-cased model path `Assets/3D/Units/US/M35_Cargo/M35_Cargo.Ase2NdfBin`; it is one of the
sources the engine uses to build its runtime wide-name list, so it must be redirected
together with the NDF titles.

Because the replacement has the same length, only that one STRG string changes; the entry
is spliced back with tools/dat_splice.py semantics (offsets/MD5/dictionary fixed).

    python tools\\pack_texobject_patch.py patch <old-path> <new-path>
    python tools\\pack_texobject_patch.py reverse <old-path> <new-path>
    python tools\\pack_texobject_patch.py status

`patch` reads old -> new; `reverse` reads new -> old (both require equal lengths).
It records the pristine MD5 of every touched .dat in exported\\_texobject_pristine.md5.
"""
import glob
import hashlib
import json
import os
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, os.path.join(ROOT, "tools"))
import edat
import edat_write
import ndf_container

BASE = r"D:\Program Files\Epic Games\WargameRedDragon\Data\WarGame\PC"
ENTRY = "pc\\texturegroup\\assets\\3d\\units\\us\\m35_cargo\\texobject_.ndfbin"
RECORD_FILE = os.path.join(ROOT, "exported", "_texobject_pristine.md5")


def md5_file(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def find_dat_with_entry_containing(needle):
    out = []
    for p in sorted(glob.glob(BASE + r"\**\ZZ_1.dat", recursive=True)):
        try:
            c = edat.EdatContainer(p)
        except Exception:
            continue
        hit = None
        for f in c.files:
            if (f.path or f.name).lower() == ENTRY.lower():
                blob = c.read(f)
                if blob and needle in blob:
                    hit = len(blob)
                break
        c.close()
        if hit is not None:
            out.append((p, hit))
    return out


def splice(dat_path, blob):
    w = edat_write.EdatWriter(dat_path)
    rec = None
    for r in w.records:
        if r[0].lower() == ENTRY.lower():
            rec = r
            break
    if rec is None:
        raise SystemExit("record not found in " + dat_path)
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
    return bytes(data)


def load_pristine():
    if os.path.exists(RECORD_FILE):
        with open(RECORD_FILE, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_pristine(d):
    with open(RECORD_FILE, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1, sort_keys=True)


def do_patch(src, dst, record):
    targets = find_dat_with_entry_containing(src.encode("latin-1"))
    if not targets:
        raise SystemExit("no ZZ_1.dat contains %r" % src)
    pristine = load_pristine()
    for path, size in targets:
        key = os.path.relpath(path, BASE)
        if key not in pristine:
            pristine[key] = md5_file(path)
        c = edat.EdatContainer(path)
        f = [x for x in c.files if (x.path or x.name).lower() == ENTRY.lower()][0]
        blob = c.read(f)
        c.close()
        cont = ndf_container.Container(blob)
        if not cont.find_string(src):
            print("  skip (no string):", key)
            continue
        cont.patch_string(src, dst)
        new_blob = cont.to_bytes()
        data = splice(path, new_blob)
        open(path, "wb").write(data)
        print("  patched %-32s %d -> %d bytes dat %d -> %d"
              % (key, size, len(new_blob), len(edat_write.EdatWriter(path).data) if False else -1, len(data)))
        record.append(key)
    save_pristine(pristine)
    return record


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    cmd = sys.argv[1]
    touched = []
    if cmd == "status":
        pristine = load_pristine()
        for k in sorted(pristine):
            p = os.path.join(BASE, k)
            cur = md5_file(p) if os.path.exists(p) else "MISSING"
            print("%-32s %s %s" % (k, "pristine" if cur == pristine[k] else "PATCHED", cur))
        return 0
    if cmd not in ("patch", "reverse"):
        print(__doc__)
        return 2
    old, new = sys.argv[2], sys.argv[3]
    if len(old) != len(new):
        raise SystemExit("lengths differ")
    src, dst = (old, new) if cmd == "patch" else (new, old)
    do_patch(src, dst, touched)
    print("touched:", touched)


if __name__ == "__main__":
    main()
