"""Eugen TGV texture -> DDS converter.

TGV layout (verified against Wargame: Red Dragon assets):

    u32 version
    i32 is_compressed
    u32 width, height
    u32 image_width, image_height
    u16 mip_count
    u16 pixel_format_len
    char pixel_format[pixel_format_len]
    pad to 4
    u8 checksum[16]
    u32 offsets[mip_count]        ; absolute file offsets
    u32 sizes[mip_count]          ; stored (compressed) sizes
    records:
        if is_compressed: "ZIPO" + u32 decompressed_size + zlib stream
        else: raw bytes

The records are stored **smallest mip first**; DDS wants the largest first.
"""
import struct
import sys
import zlib

MAGIC_ZIPO = b"ZIPO"

FOURCC = {
    "DXT1": b"DXT1", "DXT1_LIN": b"DXT1", "DXT1_SRGB": b"DXT1",
    "DXT2": b"DXT3", "DXT3": b"DXT3", "DXT3_LIN": b"DXT3", "DXT3_SRGB": b"DXT3",
    "DXT4": b"DXT5", "DXT5": b"DXT5", "DXT5_LIN": b"DXT5",
    "DXT5_FROM_ENCODE": b"DXT5", "DXT5_SRGB": b"DXT5",
}

# (bytes per pixel, R mask, G mask, B mask, A mask)
MASKS = {
    "A8R8G8B8": (4, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000),
    "A8R8G8B8_LIN": (4, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000),
    "A8R8G8B8_SRGB": (4, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000),
    "X8R8G8B8": (4, 0x00FF0000, 0x0000FF00, 0x000000FF, 0),
    "X8R8G8B8_LE": (4, 0x00FF0000, 0x0000FF00, 0x000000FF, 0),
    "L8": (1, 0xFF, 0, 0, 0), "L8_LIN": (1, 0xFF, 0, 0, 0),
    "A8": (1, 0, 0, 0, 0xFF), "A8_LIN": (1, 0, 0, 0, 0xFF),
}


class Tgv(object):
    def __init__(self, data):
        self.data = data
        (self.version, self.is_compressed, self.width, self.height,
         self.image_width, self.image_height) = struct.unpack_from("<IiIIII", data, 0)
        pos = 24
        self.mip_count, self.pixel_format_len = struct.unpack_from("<HH", data, pos)
        pos += 4
        self.pixel_format = data[pos:pos + self.pixel_format_len].decode("latin-1")
        pos += self.pixel_format_len
        pos += (-pos) % 4
        self.checksum = data[pos:pos + 16]
        pos += 16
        self.offsets = list(struct.unpack_from("<%dI" % self.mip_count, data, pos))
        pos += 4 * self.mip_count
        self.sizes = list(struct.unpack_from("<%dI" % self.mip_count, data, pos))

        records = []
        for i in range(self.mip_count):
            start = self.offsets[i]
            size = self.sizes[i]
            if self.is_compressed:
                if data[start:start + 4] != MAGIC_ZIPO:
                    raise ValueError("mip %d: missing ZIPO at %d" % (i, start))
                want = struct.unpack_from("<I", data, start + 4)[0]
                payload = data[start + 8:start + size]
                d = zlib.decompressobj(15)
                out = d.decompress(payload)
                out += d.flush()
                if len(out) < want:                 # truncated stream: pad
                    out += b"\0" * (want - len(out))
                elif len(out) > want:
                    out = out[:want]
            else:
                out = data[start:start + size]
            records.append(out)

        # smallest-first -> largest-first
        if len(records) > 1 and len(records[0]) <= len(records[-1]):
            records.reverse()
            self.offsets.reverse()
            self.sizes.reverse()
        self.mips = records

    def mip_size(self, level):
        w = max(1, self.width >> level)
        h = max(1, self.height >> level)
        fmt = self.pixel_format
        if fmt in FOURCC:
            return max(1, (w + 3) // 4) * max(1, (h + 3) // 4) * (8 if FOURCC[fmt] in (b"DXT1",) else 16)
        bpp = MASKS.get(fmt, (4,))[0]
        return w * h * bpp


def make_dds(tgv):
    fmt = tgv.pixel_format
    header = bytearray()
    header += b"DDS "
    if fmt in FOURCC:
        flags = 0x00081007          # CAPS|HEIGHT|WIDTH|PIXELFORMAT|LINEARSIZE
        pitch = 0
    else:
        bpp = MASKS[fmt][0]
        flags = 0x0000100F          # CAPS|HEIGHT|WIDTH|PIXELFORMAT|PITCH
        pitch = tgv.width * bpp
    if tgv.mip_count > 1:
        flags |= 0x00020000
    header += struct.pack("<7I", 124, flags, tgv.height, tgv.width, pitch, 0, tgv.mip_count)
    header += b"\0" * 44
    header += struct.pack("<I", 32)
    if fmt in FOURCC:
        header += struct.pack("<I", 0x4)  # DDPF_FOURCC
        header += FOURCC[fmt]
        header += b"\0" * 20
    elif fmt in MASKS:
        bpp, rm, gm, bm, am = MASKS[fmt]
        pfflags = 0x40 | (0x1 if am else 0)
        header += struct.pack("<5I", pfflags, 0, bpp, rm, gm)
        header += struct.pack("<2I", bm, am)
    else:
        raise ValueError("unsupported pixel format %r" % fmt)
    header += struct.pack("<5I", 0x1000, 0, 0, 0, 0)
    out = bytearray(header)
    for m in tgv.mips:
        out += m
    return bytes(out)


def convert(data):
    t = Tgv(data)
    return make_dds(t), t


def main():
    src, dst = sys.argv[1], sys.argv[2]
    with open(src, "rb") as f:
        data = f.read()
    dds, t = convert(data)
    with open(dst, "wb") as f:
        f.write(dds)
    print("%s: %s %dx%d mips=%d compressed=%s -> %s (%d bytes)" %
          (src, t.pixel_format, t.width, t.height, t.mip_count, t.is_compressed, dst, len(dds)))


if __name__ == "__main__":
    main()
