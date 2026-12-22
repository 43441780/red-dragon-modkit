"""C7 layout test: correct segment order (header, ctrl, literals, matches) + literal-only payloads."""
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus

DEC = lzplus.LzPlus()


def decode(payload, count, elem=2):
    try:
        out = DEC.decode(payload, count, elem)
        return struct.unpack("<%d%s" % (count, "H" if elem == 2 else "B"), out)
    except Exception as e:
        return "ERR"


def build_literal_only(vals, ctrl, d0, elem=2):
    count = len(vals)
    A = count
    B = 0
    fmt = "<%d%s" % (count, "H" if elem == 2 else "B")
    lits = struct.pack(fmt, *vals)
    lit_words = (len(lits) + 3) // 4
    d1 = d0 + lit_words
    head = struct.pack("<IIIIHH", 0x00101401 if elem == 2 else 0x00081401, count, A, B, d0, d1)
    payload = head + ctrl + b"\0" * (d0 * 4 - len(ctrl)) + lits
    payload += b"\0" * (d1 * 4 - (len(head) - 20) - len(lits))
    return payload


def main():
    vals = [100, 200, 300, 400]
    print("== literal-only, ctrl variations ==")
    for d0 in (0, 1, 2, 4):
        for name, ctrl in (("zeros", b"\0" * (d0 * 4)), ("ff", b"\xff" * (d0 * 4)),
                           ("seq", bytes(range(0, d0 * 4)))):
            p = build_literal_only(vals, ctrl if d0 else b"", d0)
            print("d0=%d ctrl=%s -> %s" % (d0, name, decode(p, 4)))
    print("\n== same but with ctrl prefix 0x80 flags ==")
    for b in (0x00, 0x01, 0x80, 0x40, 0xC0, 0xFF):
        ctrl = bytes([b]) * 4
        p = build_literal_only(vals, ctrl, 1)
        print("ctrl byte 0x%02X -> %s" % (b, decode(p, 4)))


if __name__ == "__main__":
    main()
