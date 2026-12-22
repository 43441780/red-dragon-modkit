"""Eugen Systems 'edat' (v1/v2) container reader.

Format reconstructed from moddingSuite (Model/Edata/EdataHeader.cs +
BL/EdataManager.cs, itself based on Giovanni Condello's WargameEE DAT unpacker).

Header (Packed, 65 bytes):
    u32 magic           'edat'
    u32 version         1 or 2
    u8  checksum_v1[16]
    u8  skip            1 byte
    u32 dict_offset
    u32 dict_length
    u32 file_offset     data area start (0x2000 typically)
    u32 file_length
    u32 unknown
    u32 padding         0x2000
    u8  checksum_v2[16]

Dictionary = sequence of records:
    i32 group_id
      == 0 -> file record
           i32  entry_size   (relative end offset, incl. this header)
           i64  offset
           i64  size
           u8   md5[16]
           zstr name
           pad  (v2: if len(name) % 2 == 0 -> 1 byte)
      >  0 -> directory record
           i32  entry_size (absolute-ish end offset)
           zstr name
           pad
"""
import argparse
import hashlib
import json
import mmap
import os
import struct
import sys

MAGIC = b"edat"


class EdatFile(object):
    __slots__ = ("name", "path", "offset", "size", "checksum", "group", "index",
                 "md5_offset")

    def __init__(self, name, path, offset, size, checksum, group, index,
                 md5_offset=None):
        self.name = name
        self.path = path
        self.offset = offset
        self.size = size
        self.checksum = checksum
        self.group = group
        self.index = index
        self.md5_offset = md5_offset     # absolute file offset of checksum, when known

    def __repr__(self):
        return "<EdatFile %s off=%d size=%d>" % (self.path, self.offset, self.size)


class EdatContainer(object):
    def __init__(self, path):
        self.path = path
        self.fh = open(path, "rb")
        self.file_size = os.path.getsize(path)
        self._read_header()
        self.files = []
        self._read_dictionary()

    # ---------------------------------------------------------------- header
    def _read_header(self):
        self.fh.seek(0)
        head = self.fh.read(65)
        if len(head) < 65 or head[:4] != MAGIC:
            raise ValueError("not an edat container: %r" % head[:4])
        (self.magic, self.version) = struct.unpack_from("<4sI", head, 0)
        self.checksum_v1 = head[8:24]
        self.skip = head[24]
        (self.dict_offset, self.dict_length, self.file_offset,
         self.file_length, self.unknown, self.padding) = struct.unpack_from("<6I", head, 25)
        self.checksum_v2 = head[49:65]

    # ------------------------------------------------------------ dictionary
    def _read_dictionary(self):
        self.fh.seek(self.dict_offset)
        data = self.fh.read(self.dict_length)
        pos = 0
        dirs = []          # stack of (name, end_offset_relative_to_dict)
        endings = []
        index = 0

        def read_zstr(p):
            end = data.index(b"\0", p)
            raw = data[p:end]
            return raw.decode("latin-1"), end + 1

        while pos < len(data):
            start = pos
            group = struct.unpack_from("<i", data, pos)[0]
            pos += 4
            if group == 0:
                entry_size, offset, size = struct.unpack_from("<iqq", data, pos)
                pos += 20
                checksum = data[pos:pos + 16]
                pos += 16
                name, pos = read_zstr(pos)
                if self.version == 2:
                    if len(name) % 2 == 0:
                        pos += 1
                else:
                    if (len(name) + 1) % 2 == 0:
                        pos += 1
                full = "".join(d[0] for d in dirs) + name
                self.files.append(EdatFile(name, full, offset, size, checksum,
                                           group, index, self.dict_offset + start + 24))
                index += 1
                while endings and pos == endings[-1]:
                    dirs.pop()
                    endings.pop()
            else:
                entry_size = struct.unpack_from("<i", data, pos)[0]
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
                dirs.append((name, entry_size))

        self._dict_consumed = pos
        self._dict_exact = (pos == len(data))

    # --------------------------------------------------------------- reading
    def read(self, f, verify=False):
        self.fh.seek(self.file_offset + f.offset)
        blob = self.fh.read(f.size)
        if verify and hashlib.md5(blob).digest() != f.checksum:
            raise ValueError("checksum mismatch for %s" % f.path)
        return blob

    def find(self, needle):
        needle = needle.lower()
        return [f for f in self.files if needle in f.path.lower()]

    def file_type(self, f):
        self.fh.seek(self.file_offset + f.offset)
        h = self.fh.read(12)
        for name, magic in TYPE_MAGIC:
            if h.startswith(magic):
                return name
        if h[:1] == b"\x02":
            return "image/tgv?"
        return "unknown"

    def close(self):
        self.fh.close()


TYPE_MAGIC = [
    ("ndfbin", b"EUG0\x00\x00\x00\x00CNDF"),
    ("package", b"edat"),
    ("dictionary", b"TRAD"),
    ("save", b"SAV0\x00\x00\x00\x00"),
    ("mesh", b"MESH"),
    ("scenario", b"SCENARIO\r\n"),
]


def guess_type(container, f):
    return container.file_type(f)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("dat")
    sub = ap.add_subparsers(dest="cmd")

    p_list = sub.add_parser("list")
    p_list.add_argument("--filter", default=None)
    p_list.add_argument("--json", action="store_true")

    p_ex = sub.add_parser("extract")
    p_ex.add_argument("path", help="path inside container (substring ok if unique)")
    p_ex.add_argument("out")
    p_ex.add_argument("--verify", action="store_true")

    p_all = sub.add_parser("extract-all")
    p_all.add_argument("outdir")
    p_all.add_argument("--filter", default=None)
    p_all.add_argument("--types", default=None)

    p_tree = sub.add_parser("tree")

    args = ap.parse_args(argv)
    c = EdatContainer(args.dat)

    if args.cmd == "list":
        rows = c.files
        if args.filter:
            rows = [f for f in rows if args.filter.lower() in f.path.lower()]
        if args.json:
            print(json.dumps([{"path": f.path, "offset": f.offset, "size": f.size,
                               "type": guess_type(c, f)} for f in rows], indent=1))
        else:
            for f in rows:
                print("%12d %12d  %-8s %s" % (f.offset, f.size, guess_type(c, f), f.path))
        print("-- %d file(s), dict %d bytes, consumed %d, exact=%s" %
              (len(rows), c.dict_length, c._dict_consumed, c._dict_exact), file=sys.stderr)
    elif args.cmd == "extract":
        hits = c.find(args.path)
        if not hits:
            print("no match", file=sys.stderr)
            return 2
        if len(hits) > 1:
            exact = [f for f in hits if f.path == args.path]
            if not exact:
                print("ambiguous: %s" % ", ".join(h.path for h in hits[:10]), file=sys.stderr)
                return 2
            hits = exact
        f = hits[0]
        blob = c.read(f, verify=args.verify)
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "wb") as o:
            o.write(blob)
        print("%s -> %s (%d bytes)" % (f.path, args.out, len(blob)))
    elif args.cmd == "extract-all":
        n = 0
        for f in c.files:
            if args.filter and args.filter.lower() not in f.path.lower():
                continue
            t = guess_type(c, f)
            if args.types and t not in args.types.split(","):
                continue
            out = os.path.join(args.outdir, f.path.replace("/", os.sep))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "wb") as o:
                o.write(c.read(f))
            n += 1
        print("extracted %d files to %s" % (n, args.outdir))
    elif args.cmd == "tree":
        from collections import Counter
        cnt = Counter()
        for f in c.files:
            parts = f.path.split("/")
            for i in range(1, len(parts)):
                cnt["/".join(parts[:i]) + "/"] += 1
        for k in sorted(cnt):
            print("%5d  %s" % (cnt[k], k))
        print("%5d  (files)" % len(c.files))
    else:
        ap.print_help()
    c.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
