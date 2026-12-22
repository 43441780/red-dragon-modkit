"""Rewrite SPK sections in place without touching anything outside them.

Four pitfalls, each of which broke an earlier build:
  * sections are listed in the table in one order but laid out in another - so "what comes
    next" must come from the offset-sorted list;
  * there are 3+ MB of data between SingleMaterialMeshes and Index1DBufferHeaders that is
    NOT described by any known section: replacing the whole span deletes it, so grow or
    shrink the section **in place** and leave the gap alone;
  * `spk_pack_preserve.rebuild_preserve` keeps the old section sizes and would overwrite
    the following bytes when a section grows;
  * every section starts 4-byte aligned, so the inserted byte count must be padded to a
    multiple of four (otherwise every later section is read misaligned).

    from pack_sections import rewrite
    rewrite(src_bytes, {"Dictionary": blob, ...}, counts={"Dictionary": n}) -> bytes
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import copy_mesh_v8 as V
import spkmesh

NO_COUNT = ("Index1DBufferStreams", "Vertex1DBufferStreams")


def _table(out):
    entries = []
    pos = 52
    for nm in spkmesh.NAMES:
        off, size = struct.unpack_from("<II", out, pos)
        cnt = None
        if nm not in NO_COUNT:
            cnt = struct.unpack_from("<I", out, pos + 8)[0]
        entries.append([nm, off, size, cnt, pos])
        pos += 8
        if nm not in NO_COUNT:
            pos += 4
    return entries




def _fix_stream_total(d):
    """Keep the spk header 'total resident stream bytes' (+0x2C) in sync with the section table.

    The engine sizes its shared-memory stream over the index+vertex stream sections from this
    field; a stale value silently truncates appended stream data (reads become zeros).
    """
    isize = vsize = None
    for nm, off, size, _c, _tp in _table(d):
        if nm == "Index1DBufferStreams":
            isize = size
        elif nm == "Vertex1DBufferStreams":
            vsize = size
    if isize is not None and vsize is not None:
        struct.pack_into("<I", d, 0x2C, isize + vsize)


def rewrite(src, edits, counts=None):
    d = bytearray(src)
    for name, blob in edits.items():
        entry = [e for e in _table(d) if e[0] == name][0]
        _nm, off, size, _cnt, tpos = entry
        if blob == bytes(d[off:off + size]):
            continue
        delta = len(blob) - size
        pad = (4 - (delta % 4)) % 4 if delta % 4 else 0
        shift = delta + pad
        at = off + size
        if shift > 0:
            d[at:at] = b"\x00" * shift
        elif shift < 0:
            del d[at + shift:at]
        d[off:off + len(blob)] = blob
        # move every later section / header field by `shift`
        for nm, o, _sz, _c, tp in _table(d):
            if nm != name and o >= at:
                struct.pack_into("<I", d, tp, o + shift)
        co = struct.unpack_from("<I", d, 40)[0]
        if co >= at:
            struct.pack_into("<I", d, 40, co + shift)
            struct.pack_into("<I", d, 36, co + shift)
        V.shift_header(d, at, shift)
        struct.pack_into("<I", d, tpos + 4, len(blob))
        struct.pack_into("<I", d, 12, len(d))
    if counts:
        for name, off, size, cnt, tpos in _table(d):
            if name in counts and cnt is not None:
                struct.pack_into("<I", d, tpos + 8, counts[name])
    struct.pack_into("<I", d, 12, len(d))
    _fix_stream_total(d)
    return bytes(d)
