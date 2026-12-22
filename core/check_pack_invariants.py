"""Offline invariant checker for a mesh pack (.spk) or a .dat containing mesh_all.spk.

Checks the structural invariants the engine relies on; used as the oracle for the
"append a complete model (five record types)" work and for final verification.

    python core\\check_pack_invariants.py <file.spk|file.dat> [--spk-name NAME]

Exit code 0 = all checks pass.
"""
import os
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_dict_tree
import spk_dict
import spkmesh

SPK_IN_DAT = r"pc\mesh\pack\gfxdescriptor\mesh_all.spk"
MM_REC = 4          # MultiMaterialMeshes entry
SINGLE_REC = 12     # SingleMaterialMeshes entry
HDR_REC = 16        # vbuf/ibuf header entry


def load_blob(path, spk_name=SPK_IN_DAT):
    """Return spk bytes if `path` is a raw .spk, else extract from an edat container."""
    data = open(path, "rb").read()
    if data[:4] == b"MESH":
        return data, None
    import edat
    c = edat.EdatContainer(path)
    for f in c.files:
        nm = (getattr(f, "path", None) or f.name).lower()
        if nm == spk_name.lower() or nm.endswith("\\" + spk_name.lower()):
            return c.read(f), c
    raise SystemExit("spk entry %r not found in %s" % (spk_name, path))


class Checker(object):
    def __init__(self):
        self.problems = []
        self.notes = []

    def fail(self, msg):
        self.problems.append(msg)

    def note(self, msg):
        self.notes.append(msg)

    def eq(self, what, got, want):
        if got != want:
            self.fail("%s: %r != expected %r" % (what, got, want))

    def le(self, what, got, limit):
        if got > limit:
            self.fail("%s: %r > %r" % (what, got, limit))


def check_spk(blob, chk):
    S = spkmesh.Spk(data=blob)
    n = len(blob)

    # --- header basics -------------------------------------------------------
    chk.eq("header magic", blob[:4], b"MESH")
    filelen = struct.unpack_from("<I", blob, 12)[0]
    chk.eq("header file length (+12)", filelen, n)
    chk.eq("header +0x2C (resident streams)",
           struct.unpack_from("<I", blob, 0x2C)[0],
           S.sections["Index1DBufferStreams"][1] + S.sections["Vertex1DBufferStreams"][1])
    chk.eq("header +0x30 (mesh count)", struct.unpack_from("<I", blob, 0x30)[0],
           S.sections["MultiMaterialMeshes"][2])
    for off in (0x3C, 0x78):
        chk.eq("header +0x%02X (mesh/dict count)" % off,
               struct.unpack_from("<I", blob, off)[0], S.sections["Dictionary"][2])
    chk.eq("header +0x54 (material count)", struct.unpack_from("<I", blob, 0x54)[0],
           S.sections["MeshMaterial"][2])
    chk.eq("header +0x84 (single count)", struct.unpack_from("<I", blob, 0x84)[0],
           S.sections["SingleMaterialMeshes"][2])
    chk.eq("header +0x90 (ibuf count)", struct.unpack_from("<I", blob, 0x90)[0],
           S.sections["Index1DBufferHeaders"][2])
    chk.eq("header +0xA4 (vbuf count)", struct.unpack_from("<I", blob, 0xA4)[0],
           S.sections["Vertex1DBufferHeaders"][2])

    # --- section layout ------------------------------------------------------
    spans = []
    for nm in spkmesh.NAMES:
        off, size, cnt = S.sections[nm]
        if off < 0 or off + size > n:
            chk.fail("section %s out of file: off=%d size=%d" % (nm, off, size))
        if size and off % 4:
            chk.fail("section %s not 4-byte aligned: off=%d size=%d" % (nm, off, size))
        if size or cnt:
            spans.append((off, off + size, nm))
    spans.sort()
    for (a0, a1, nm0), (b0, b1, nm1) in zip(spans, spans[1:]):
        if b0 < a1:
            chk.fail("sections overlap: %s [%d,%d) vs %s [%d,%d)" % (nm0, a0, a1, nm1, b0, b1))

    # --- fixed-record sections ----------------------------------------------
    mo, msz, mcnt = S.sections["MultiMaterialMeshes"]
    chk.eq("MultiMaterialMeshes size", msz, mcnt * MM_REC)
    so, ssz, scnt = S.sections["SingleMaterialMeshes"]
    chk.eq("SingleMaterialMeshes size", ssz, scnt * SINGLE_REC)
    vho, vhsz, vhcnt = S.sections["Vertex1DBufferHeaders"]
    chk.eq("Vertex1DBufferHeaders size", vhsz, vhcnt * HDR_REC)
    iho, ihsz, ihcnt = S.sections["Index1DBufferHeaders"]
    chk.eq("Index1DBufferHeaders size", ihsz, ihcnt * HDR_REC)

    # mesh count in header == Multi count == dictionary group-0 node count
    dict_count = S.sections["Dictionary"][2]
    chk.eq("Dictionary count == Multi count", dict_count, mcnt)

    # --- dictionary ---------------------------------------------------------
    doff, dsize, _ = S.sections["Dictionary"]
    nodes = spk_dict.parse(blob, doff, dsize)
    leaves = [x for x in nodes if x.group == 0]
    chk.eq("dictionary group-0 nodes", len(leaves), dict_count)
    for x in leaves:
        mmi, ski = struct.unpack_from("<HH", blob, x.start + 36)
        chk.le("dictionary node mm index (%s)" % x.name[:40], mmi, mcnt - 1)

    # --- multi-material records ---------------------------------------------
    mm_starts = []
    for i in range(mcnt):
        start, cnt = struct.unpack_from("<HH", blob, mo + i * MM_REC)
        mm_starts.append((start, cnt))
    run = 0
    for i, (start, cnt) in enumerate(mm_starts):
        if start != run:
            chk.fail("Multi[%d].start=%d != prefix sum %d" % (i, start, run))
        run += cnt
    chk.eq("sum(Multi counts) == Single count", run, scnt)

    # --- single-material records --------------------------------------------
    mat_cnt = S.sections["MeshMaterial"][2]
    bad_mm = bad_mat = bad_ib = bad_vb = 0
    for i in range(scnt):
        r = struct.unpack_from("<6H", blob, so + i * SINGLE_REC)
        if r[0] >= mcnt:
            bad_mm += 1
        if r[1] >= mat_cnt:
            bad_mat += 1
        if r[2] >= ihcnt:
            bad_ib += 1
        if r[3] >= vhcnt:
            bad_vb += 1
    chk.eq("Single records bad mm index", bad_mm, 0)
    chk.eq("Single records bad material id", bad_mat, 0)
    chk.eq("Single records bad ibuf id", bad_ib, 0)
    chk.eq("Single records bad vbuf id", bad_vb, 0)

    # --- buffer tables -------------------------------------------------------
    voff, vsize, _ = S.sections["Vertex1DBufferStreams"]
    prev_end = 0
    for i in range(vhcnt):
        o, s, c, t = struct.unpack_from("<4I", blob, vho + i * HDR_REC)
        if o < prev_end:
            chk.fail("vbuf[%d] off=%d overlaps previous end=%d" % (i, o, prev_end))
        if s == 0:
            chk.fail("vbuf[%d] size == 0" % i)
        if o + s > vsize:
            chk.fail("vbuf[%d] out of streams section: %d+%d>%d" % (i, o, s, vsize))
        if c == 0:
            chk.fail("vbuf[%d] count == 0" % i)
        prev_end = o + s
    ioff, isize, _ = S.sections["Index1DBufferStreams"]
    prev_end = 0
    for i in range(ihcnt):
        o, s, c, t = struct.unpack_from("<4I", blob, iho + i * HDR_REC)
        if o < prev_end:
            chk.fail("ibuf[%d] off=%d overlaps previous end=%d" % (i, o, prev_end))
        if o + s > isize:
            chk.fail("ibuf[%d] out of streams section: %d+%d>%d" % (i, o, s, isize))
        prev_end = o + s

    # --- tail / gap bookkeeping ---------------------------------------------
    tail = [struct.unpack_from("<I", blob, 176 + 4 * k)[0] for k in range(12)]
    chk.eq("tail identity +208 == +196 + +200", tail[8], tail[5] + tail[6])
    gap_start, rec_bytes, table_bytes = 176 + 5 * 4, 176 + 6 * 4, 176 + 9 * 4
    g0 = struct.unpack_from("<I", blob, 196)[0]
    rb = struct.unpack_from("<I", blob, 200)[0]
    tb = struct.unpack_from("<I", blob, 212)[0]
    tcount = struct.unpack_from("<I", blob, 216)[0]
    chk.eq("gap end == Index headers off", g0 + rb + tb, iho)
    chk.eq("gap table size", tb, tcount * 12)

    # --- dictionary linkage --------------------------------------------------
    try:
        import contextlib
        import io
        import os
        import tempfile
        fd, tmp = tempfile.mkstemp(suffix=".spk")
        os.close(fd)
        with open(tmp, "wb") as f:
            f.write(blob)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            nerr = check_dict_tree.check(tmp)
        os.unlink(tmp)
        if nerr:
            chk.fail("dictionary link problems: %d (first: %s)"
                     % (nerr, buf.getvalue().splitlines()[-2:]))
    except Exception as e:
        chk.fail("dictionary link check raised: %s" % e)
    return S


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    path = sys.argv[1]
    spk_name = SPK_IN_DAT
    if "--spk-name" in sys.argv:
        spk_name = sys.argv[sys.argv.index("--spk-name") + 1]
    blob, container = load_blob(path, spk_name)
    chk = Checker()
    S = check_spk(blob, chk)
    print("file:", path)
    print("mesh_count=%d single=%d mm=%d mat=%d ibuf=%d vbuf=%d"
          % (S.sections["MultiMaterialMeshes"][2], S.sections["SingleMaterialMeshes"][2],
             S.sections["MultiMaterialMeshes"][2], S.sections["MeshMaterial"][2],
             S.sections["Index1DBufferHeaders"][2], S.sections["Vertex1DBufferHeaders"][2]))
    for m in chk.notes:
        print("  note:", m)
    if chk.problems:
        print("FAILED: %d problem(s)" % len(chk.problems))
        for p in chk.problems[:25]:
            print("  -", p)
        return 1
    print("OK: all invariants pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
