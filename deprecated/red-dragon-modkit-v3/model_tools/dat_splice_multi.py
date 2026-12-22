"""Replace MULTIPLE entries in one edat .dat in a single pass (chained splices).

    python tools\\dat_splice_multi.py <base.dat> <out.dat> <entry-path> <blob-file> [<entry-path> <blob-file> ...]

Each pair is spliced with tools\\dat_splice.py logic (sizes/offsets/MD5/dictionary kept
consistent); chaining is safe because every splice re-parses the intermediate dat.
Used by the "new model path" registration flow to update mesh_all.spk and mesh_all.ppk
inside ZZ_1.dat together.
"""
import hashlib
import os
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, os.path.join(ROOT, "tools"))
import dat_splice
import edat


def entry_hashes(dat_path, entries):
    c = edat.EdatContainer(dat_path)
    out = {}
    for f in c.files:
        p = (f.path or f.name).lower()
        for want in entries:
            if p == want.lower() or p.endswith("\\" + want.lower()):
                out[want] = (len(c.read(f)), hashlib.md5(c.read(f)).hexdigest())
    c.close()
    return out


def main():
    if len(sys.argv) < 5 or (len(sys.argv) - 3) % 2:
        print(__doc__)
        return 2
    base, out = sys.argv[1], sys.argv[2]
    pairs = [(sys.argv[3 + 2 * i], sys.argv[4 + 2 * i]) for i in range((len(sys.argv) - 3) // 2)]
    tmpdir = os.path.join(ROOT, "exported")
    cur = base
    made = []
    try:
        for i, (entry, blob) in enumerate(pairs):
            nxt = os.path.join(tmpdir, "_dsm_%d.dat" % i)
            made.append(nxt)
            sys.argv = ["dat_splice", cur, entry, blob, nxt]
            dat_splice.main()
            cur = nxt
        # final copy under the requested name
        if os.path.abspath(cur) != os.path.abspath(out):
            import shutil
            shutil.copyfile(cur, out)
        print("multi-splice done ->", out)
        entries = [e for e, _b in pairs]
        hashes = entry_hashes(out, entries)
        for e in entries:
            print("  %-52s size=%s md5=%s" % (e, *hashes.get(e, ("MISSING", "?"))))
        return 0
    finally:
        for p in made:
            if p != out and os.path.exists(p):
                os.unlink(p)


if __name__ == "__main__":
    sys.exit(main())
