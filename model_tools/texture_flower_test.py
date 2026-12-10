"""Generate a flower texture and patch it into a TGV entry in the live game.

This is a visual test tool for the model pipeline.  It:
  * generates a tiled flower texture with Pillow;
  * encodes it as an uncompressed A8R8G8B8 TGV (one mip);
  * finds a TGV entry in ZZ_3a.dat and patches the file in place (same entry size,
    padded), updating the entry MD5 and dictionary checksum;
  * keeps the original TGV blob under exported/_texture_flower/ so it can restore.

    python tools\\texture_flower_test.py generate
    python tools\\texture_flower_test.py patch
    python tools\\texture_flower_test.py status
    python tools\\texture_flower_test.py restore

Target by default:
    pc\\texture\\assets\\3d\\units\\rda\\t-34\\tsccombds_combineddstexture01.tgv

The game file is restored by `restore`; this tool does not touch mesh/dat packs.
"""
import argparse
import hashlib
import json
import os
import random
import struct
import sys
import zlib

import numpy as np
from PIL import Image, ImageDraw

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
DAT = r"D:\Program Files\Epic Games\WargameRedDragon\Data\WarGame\PC\48574\ZZ_3a.dat"
ENTRY = r"pc\texture\assets\3d\units\rda\t-34\tsccombds_combineddstexture01.tgv"
BACKUP = os.path.join(ROOT, "exported", "_texture_flower")
PREVIEW = os.path.join(ROOT, "exported", "model3d", "flower_texture_preview.png")
TEX_SIZE = 2048
TEX_FORMAT = b"DXT5_SRGB"


def _rgb565(c):
    return ((c[0] >> 3) << 11) | ((c[1] >> 2) << 5) | (c[2] >> 3)


def _dxt5_color_block(block):
    # block: 16 (r,g,b) tuples
    lo = [min(p[i] for p in block) for i in range(3)]
    hi = [max(p[i] for p in block) for i in range(3)]
    c0 = _rgb565(hi)
    c1 = _rgb565(lo)
    if c0 <= c1:
        c0, c1 = c1, c0
    # 4-color mode: c0 > c1
    r0 = ((c0 >> 11) & 31) * 255 // 31
    g0 = ((c0 >> 5) & 63) * 255 // 63
    b0 = (c0 & 31) * 255 // 31
    r1 = ((c1 >> 11) & 31) * 255 // 31
    g1 = ((c1 >> 5) & 63) * 255 // 63
    b1 = (c1 & 31) * 255 // 31
    pal = [(r0, g0, b0), (r1, g1, b1),
           ((2 * r0 + r1) // 3, (2 * g0 + g1) // 3, (2 * b0 + b1) // 3),
           ((r0 + 2 * r1) // 3, (g0 + 2 * g1) // 3, (b0 + 2 * b1) // 3)]
    bits = 0
    for i, p in enumerate(block):
        best = min(range(4), key=lambda j: sum((p[k] - pal[j][k]) ** 2 for k in range(3)))
        bits |= best << (2 * i)
    return struct.pack("<HHI", c1, c0, bits)


def _dxt5_alpha_block():
    # all opaque: two 8-bit endpoints + 6 bytes indices
    return b"\xff\xff" + b"\0" * 6


def encode_dxt5(img):
    w, h = img.size
    rgb = np.asarray(img.convert("RGB"), np.uint8)
    out = bytearray()
    for by in range(0, h, 4):
        for bx in range(0, w, 4):
            block = []
            for yy in range(4):
                for xx in range(4):
                    x = min(w - 1, bx + xx)
                    y = min(h - 1, by + yy)
                    block.append(tuple(int(v) for v in rgb[y, x]))
            out += _dxt5_alpha_block()
            out += _dxt5_color_block(block)
    return bytes(out)


def parse_header(dat_path):
    with open(dat_path, "rb") as f:
        h = f.read(65)
    if h[:4] != b"edat":
        raise SystemExit("not an edat container: " + dat_path)
    version = struct.unpack_from("<I", h, 4)[0]
    dict_off, dict_len, file_off = struct.unpack_from("<III", h, 25)
    return h, version, dict_off, dict_len, file_off


def find_record(dat_path, entry):
    """Return (offset, size, md5_pos) for one entry without reading the data area."""
    h, version, dict_off, dict_len, file_off = parse_header(dat_path)
    with open(dat_path, "rb") as f:
        f.seek(dict_off)
        d = f.read(dict_len)
    pos = 0
    stack = []
    endings = []

    def zstr(p):
        e = d.index(b"\0", p)
        return d[p:e].decode("latin-1"), e + 1

    while pos < len(d):
        start = pos
        group = struct.unpack_from("<i", d, pos)[0]
        pos += 4
        if group == 0:
            entry_size, offset, size = struct.unpack_from("<iqq", d, pos)
            pos += 20
            md5_pos = dict_off + pos
            pos += 16
            name, pos = zstr(pos)
            if version == 2:
                if len(name) % 2 == 0:
                    pos += 1
            else:
                if (len(name) + 1) % 2 == 0:
                    pos += 1
            full = "".join(s[0] for s in stack) + name
            if full.replace("/", "\\").lower() == entry.replace("/", "\\").lower():
                return file_off + offset, int(size), md5_pos
            while endings and pos == endings[-1]:
                stack.pop()
                endings.pop()
        else:
            entry_size = struct.unpack_from("<i", d, pos)[0]
            pos += 4
            name, pos = zstr(pos)
            if version == 2:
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
    raise SystemExit("entry not found: " + entry)


def flower_image():
    rnd = random.Random(20261209)
    img = Image.new("RGB", (TEX_SIZE, TEX_SIZE), (96, 112, 58))
    px = img.load()
    # mottled olive background
    for y in range(TEX_SIZE):
        for x in range(TEX_SIZE):
            n = ((x * 37 + y * 91 + (x // 17) * 13 + (y // 23) * 7) % 31) - 15
            px[x, y] = (max(0, min(255, 96 + n)),
                        max(0, min(255, 112 + n // 2)),
                        max(0, min(255, 58 + n // 3)))
    dr = ImageDraw.Draw(img)
    # flowers in a loose grid
    colors = [(230, 55, 65), (245, 165, 35), (225, 70, 160),
              (240, 225, 90), (205, 95, 215), (250, 240, 235)]
    for gy in range(8):
        for gx in range(8):
            cx = int((gx + 0.5) * TEX_SIZE / 8 + rnd.randint(-18, 18))
            cy = int((gy + 0.5) * TEX_SIZE / 8 + rnd.randint(-18, 18))
            r = rnd.randint(34, 54)
            col = colors[(gx * 7 + gy * 3) % len(colors)]
            petals = rnd.choice((5, 6, 7))
            for p in range(petals):
                a = 2 * 3.141592653589793 * p / petals
                ex = int(cx + r * 0.95 * __import__("math").cos(a))
                ey = int(cy + r * 0.95 * __import__("math").sin(a))
                rr = int(r * 0.48)
                dr.ellipse((ex - rr, ey - rr, ex + rr, ey + rr), fill=col, outline=(70, 35, 30))
            cr = int(r * 0.38)
            dr.ellipse((cx - cr, cy - cr, cx + cr, cy + cr), fill=(238, 190, 40), outline=(70, 45, 15))
    os.makedirs(os.path.dirname(PREVIEW), exist_ok=True)
    img.save(PREVIEW)
    return img


def make_tgv(img, total_size):
    # Match the donor: DXT5_SRGB, 10 mips, ZIPO-compressed records, smallest first.
    mips = []
    w = h = TEX_SIZE
    while True:
        data = encode_dxt5(img.resize((w, h)))
        rec = b"ZIPO" + struct.pack("<I", len(data)) + zlib.compress(data, 9)
        mips.append((w, h, rec))
        if w <= 4 and h <= 4:
            break
        w = max(1, w // 2)
        h = max(1, h // 2)
    records = list(reversed(mips))  # smallest -> largest
    header = bytearray(struct.pack("<IiIIII", 2, 1, TEX_SIZE, TEX_SIZE, TEX_SIZE, TEX_SIZE))
    header += struct.pack("<HH", len(records), len(TEX_FORMAT)) + TEX_FORMAT
    while len(header) % 4:
        header.append(0)
    header += b"\0" * 16
    records_start = len(header) + 8 * len(records)
    offs = []
    pos = records_start
    for (_w, _h, data) in records:
        offs.append(pos)
        pos += len(data)
    for o in offs:
        header += struct.pack("<I", o)
    for (_w, _h, data) in records:
        header += struct.pack("<I", len(data))
    blob = bytes(header) + b"".join(data for (_w, _h, data) in records)
    if len(blob) > total_size:
        raise SystemExit("new TGV too large: %d > %d" % (len(blob), total_size))
    return blob + b"\0" * (total_size - len(blob))


def patch_common(path, blob):
    h, version, dict_off, dict_len, file_off = parse_header(path)
    target = find_record(path, ENTRY)
    if target is None:
        raise SystemExit("entry not found")
    data_off, size, md5_pos = target
    if len(blob) != size:
        raise SystemExit("patch size mismatch %d != %d" % (len(blob), size))
    with open(path, "r+b") as f:
        f.seek(data_off)
        f.write(blob)
        f.seek(dict_off)
        db = bytearray(f.read(dict_len))
        abs_md5 = md5_pos - dict_off
        db[abs_md5:abs_md5 + 16] = hashlib.md5(blob).digest()
        f.seek(dict_off)
        f.write(db)
        h2 = bytearray(h)
        h2[49:65] = hashlib.md5(bytes(db)).digest()
        f.seek(0)
        f.write(h2)
    return target


def generate():
    img = flower_image()
    print("preview", PREVIEW)
    return img


def backup_paths():
    return os.path.join(BACKUP, "ZZ_3a_RDA_T34.json"), os.path.join(BACKUP, "ZZ_3a_RDA_T34.orig.tgv")


def status():
    meta, blob = backup_paths()
    print("dat     :", DAT)
    print("entry   :", ENTRY)
    print("backup  :", os.path.exists(blob), "meta", os.path.exists(meta))
    if os.path.exists(meta):
        print(json.dumps(json.load(open(meta, encoding="utf-8")), indent=2))


def patch():
    data_off, size, _md5 = find_record(DAT, ENTRY)
    with open(DAT, "rb") as f:
        f.seek(data_off)
        orig = f.read(size)
    os.makedirs(BACKUP, exist_ok=True)
    meta, blobpath = backup_paths()
    if not os.path.exists(blobpath):
        open(blobpath, "wb").write(orig)
        h, version, dict_off, dict_len, file_off = parse_header(DAT)
        json.dump({"dat": DAT, "entry": ENTRY, "offset": data_off, "size": size,
                   "md5": hashlib.md5(orig).hexdigest()},
                  open(meta, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    img = generate()
    blob = make_tgv(img, size)
    patch_common(DAT, blob)
    print("patched", ENTRY, "size", size, "new md5", hashlib.md5(blob).hexdigest())
    return 0


def restore():
    meta, blobpath = backup_paths()
    if not os.path.exists(meta) or not os.path.exists(blobpath):
        raise SystemExit("no backup")
    m = json.load(open(meta, encoding="utf-8"))
    orig = open(blobpath, "rb").read()
    patch_common(m["dat"], orig)
    print("restored", m["dat"], m["entry"], "size", len(orig))
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=("generate", "patch", "restore", "status"))
    args = ap.parse_args()
    if args.cmd == "generate":
        generate(); return 0
    if args.cmd == "patch":
        return patch()
    if args.cmd == "restore":
        return restore()
    status(); return 0


if __name__ == "__main__":
    sys.exit(main())
