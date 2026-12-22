"""Eugen 'edat' container writer.

Rewrites a container with one file replaced, keeping everything else byte
identical.  Header/dictionary layout follows tools/edat.py.

    python core\\edat_write.py roundtrip <in.dat> <out.dat>
    python core\\edat_write.py replace <in.dat> <out.dat> <inner-path> <newfile>
"""
import hashlib
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import edat


class EdatWriter(object):
    def __init__(self, path):
        with open(path, "rb") as f:
            self.data = bytearray(f.read())
        d = self.data
        if d[:4] != b"edat":
            raise ValueError("not an edat container")
        self.version = struct.unpack_from("<I", d, 4)[0]
        self.header = d[:65]
        (self.dict_offset, self.dict_length, self.file_offset,
         self.file_length, self.unknown, self.padding) = struct.unpack_from("<6I", d, 25)
        self.records = []          # (name, off_pos, size_pos, md5_pos, offset, size)
        self._parse_dict()

    def _parse_dict(self):
        d = self.data
        pos = self.dict_offset
        end = self.dict_offset + self.dict_length
        stack = []
        endings = []

        def read_zstr(p):
            e = d.index(b"\0", p)
            return d[p:e].decode("latin-1"), e + 1

        while pos < end:
            start = pos
            group = struct.unpack_from("<i", d, pos)[0]
            pos += 4
            if group == 0:
                off_pos = pos
                entry_size, offset, size = struct.unpack_from("<iqq", d, pos)
                pos += 20
                md5_pos = pos
                pos += 16
                name, pos = read_zstr(pos)
                if self.version == 2:
                    if len(name) % 2 == 0:
                        pos += 1
                else:
                    if (len(name) + 1) % 2 == 0:
                        pos += 1
                full = "".join(s[0] for s in stack) + name
                self.records.append([full, off_pos + 4, off_pos + 12, md5_pos, offset, size])
                while endings and pos == endings[-1]:
                    stack.pop()
                    endings.pop()
            else:
                entry_size = struct.unpack_from("<i", d, pos)[0]
                pos += 4
                name, pos = read_zstr(pos)
                if self.version == 2:
                    if len(name) % 2 == 0:
                        pos += 1
                else:
                    if (len(name) + 1) % 2 == 1:
                        pos += 1
                if entry_size != 0:
                    endings.append(start + entry_size)
                elif endings:
                    endings.append(endings[-1])
                stack.append((name, entry_size))

    def blob(self, rec):
        o, s = rec[4], rec[5]
        return bytes(self.data[self.file_offset + o:self.file_offset + o + s])

    def rebuild(self, replacements):
        """replacements: {inner_path: bytes}"""
        d = self.data
        out_dict = bytearray(d[self.dict_offset:self.dict_offset + self.dict_length])
        new_data = bytearray()
        for rec in self.records:
            name, off_pos, size_pos, md5_pos, offset, size = rec
            blob = replacements.get(name)
            if blob is None:
                blob = bytes(d[self.file_offset + offset:self.file_offset + offset + size])
            new_off = len(new_data)
            new_data += blob
            # patch the dictionary copy
            rel_off = off_pos - self.dict_offset
            rel_size = size_pos - self.dict_offset
            rel_md5 = md5_pos - self.dict_offset
            struct.pack_into("<q", out_dict, rel_off, new_off)
            struct.pack_into("<q", out_dict, rel_size, len(blob))
            out_dict[rel_md5:rel_md5 + 16] = hashlib.md5(blob).digest()

        header = bytearray(self.header)
        struct.pack_into("<I", header, 37, len(new_data))       # file_length lives at 37
        # checksum_v2 is the MD5 of the dictionary (verified empirically)
        header[49:65] = hashlib.md5(bytes(out_dict)).digest()
        head_len = self.file_offset
        total = head_len + len(new_data)
        out = bytearray()
        out += header
        out += d[65:self.dict_offset]                            # padding up to dict
        out += out_dict
        out += d[self.dict_offset + self.dict_length:head_len]   # padding up to data
        out += new_data
        return bytes(out)


def patch_inplace(path, inner, blob):
    """Replace one entry in place when the new blob has exactly the same size.

    Only three regions are written: the file data, the entry md5 in the
    dictionary, and the header's dictionary checksum.  The rest of the container
    (including its total size) is untouched — required for the base layer, where
    the engine refuses a size change.
    """
    c = edat.EdatContainer(path)
    hits = [f for f in c.files if f.path.lower() == inner.lower()]
    if not hits:
        c.close()
        raise KeyError(inner)
    f = hits[0]
    if len(blob) != f.size:
        c.close()
        raise ValueError("size must stay %d (got %d) for in-place patch" % (f.size, len(blob)))
    dict_len = c.dict_length
    dict_off = c.dict_offset
    c.fh.seek(dict_off)
    dict_bytes = bytearray(c.fh.read(dict_len))
    c.close()

    rel = f.md5_offset - dict_off
    dict_bytes[rel:rel + 16] = hashlib.md5(blob).digest()

    with open(path, "r+b") as out:
        out.seek(c.file_offset + f.offset)
        out.write(blob)
        out.seek(f.md5_offset)
        out.write(hashlib.md5(blob).digest())
        out.seek(dict_off)
        out.write(dict_bytes)
        out.seek(49)
        out.write(hashlib.md5(bytes(dict_bytes)).digest())
    return f


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "roundtrip":
        src, dst = sys.argv[2], sys.argv[3]
        w = EdatWriter(src)
        out = w.rebuild({})
        orig = open(src, "rb").read()
        open(dst, "wb").write(out)
        print("rebuilt %d, original %d, identical=%s" % (len(out), len(orig), out == orig))
        if out != orig:
            for i in range(min(len(out), len(orig))):
                if out[i] != orig[i]:
                    print("first diff at 0x%X: %02X vs %02X" % (i, out[i], orig[i]))
                    break
    elif cmd == "replace":
        src, dst, inner, newfile = sys.argv[2:6]
        w = EdatWriter(src)
        names = [r[0] for r in w.records]
        if inner not in names:
            cand = [n for n in names if inner.lower() in n.lower()]
            print("no exact match; candidates:", cand[:5])
            return 2
        blob = open(newfile, "rb").read()
        out = w.rebuild({inner: blob})
        open(dst, "wb").write(out)
        print("wrote %s (%d bytes), replaced %s (%d bytes)" % (dst, len(out), inner, len(blob)))
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
