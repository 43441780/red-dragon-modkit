"""Patch one file inside a Eugen .dat, growing it if the new blob is larger.

Unlike edat_write.rebuild() this keeps every other byte (including the gaps
between records) exactly where it was: the blob is spliced in and every record
that follows is shifted by the difference, with the offsets in the dictionary
and the archive length updated to match.

    python tools\\dat_splice.py <dat> <inner-path> <blob> <out-dat>
"""
import hashlib
import struct
import sys

sys.path.insert(0, r"D:\DeepSeek Harnees\WarGame Red Dragon\tools")
import edat_write


def main():
    dat, inner, blob_path, out_path = sys.argv[1:5]
    w = edat_write.EdatWriter(dat)
    rec = None
    for r in w.records:
        if r[0].lower() == inner.lower():
            rec = r
            break
    if rec is None:
        raise SystemExit("record not found: " + inner)
    name, off_pos, size_pos, md5_pos, offset, size = rec
    blob = open(blob_path, "rb").read()
    delta = len(blob) - size
    print("record %s: offset=%d size=%d" % (name, offset, size))
    print("blob %d bytes, delta %+d" % (len(blob), delta))
    if len(blob) < size:
        blob = blob + b"\0" * (-delta)
        delta = 0
        print("  padded to the slot size")

    data = bytearray(w.data)
    start = w.file_offset + offset
    data[start:start + size] = blob

    struct.pack_into("<q", data, size_pos, len(blob))
    if delta:
        for r in w.records:
            if r[4] > offset:
                struct.pack_into("<q", data, r[1], r[4] + delta)
        struct.pack_into("<I", data, 37, w.file_length + delta)   # file_len lives at 37, not 41

    # per-file MD5 + dictionary checksum
    dict_copy = bytearray(data[w.dict_offset:w.dict_offset + w.dict_length])
    dict_copy[md5_pos - w.dict_offset:md5_pos - w.dict_offset + 16] = hashlib.md5(blob).digest()
    data[w.dict_offset:w.dict_offset + w.dict_length] = dict_copy
    data[49:65] = hashlib.md5(bytes(dict_copy)).digest()

    with open(out_path, "wb") as f:
        f.write(bytes(data))
    print("wrote %s (%d bytes, was %d)" % (out_path, len(data), len(w.data)))


if __name__ == "__main__":
    main()
