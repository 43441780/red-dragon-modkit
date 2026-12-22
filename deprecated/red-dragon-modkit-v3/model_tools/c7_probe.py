"""C7 black-box probe: build synthetic LZ+ payloads and decode them with the engine decoder.

Usage examples:
    python tools\\c7_probe.py basic        # literal-only payloads, control stream variations
    python tools\\c7_probe.py control      # A=count,B=0: does the control stream matter?
    python tools\\c7_probe.py matches      # one match with known offset/length
"""
import struct
import sys

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus


def decode(payload, count, elem=2):
    dec = lzplus.LzPlus()
    try:
        out = dec.decode(payload, count, elem)
        return struct.unpack("<%d%s" % (count, "H" if elem == 2 else "B"), out)
    except Exception as e:
        return "ERR %s" % e


def build(count, A, B, d0, d1, ctrl=b"", literals=b"", matches=b"", tag=0x00101401):
    """payload = tag,count,A,B,d0,d1, ctrl up to d0*4 bytes, literals (2*A), matches."""
    out = bytearray(struct.pack("<IIIIHH", tag, count, A, B, d0, d1))
    out += ctrl
    out += b"\0" * ((d0 * 4) - len(ctrl)) if len(ctrl) < d0 * 4 else b""
    out += literals
    out += matches
    return bytes(out)


def cmd_basic():
    lits = struct.pack("<4H", 100, 200, 300, 400)
    print("== literal-only payloads ==")
    for ctrl_len in (0, 4, 8, 16, 32):
        for A, B_ in ((4, 0),):
            p = build(4, A, B_, ctrl_len // 4, 1, ctrl=b"\0" * ctrl_len, literals=lits)
            print("ctrl=%2d bytes A=%d B=%d -> %s" % (ctrl_len, A, B_, decode(p, 4)))

    print("\n== control byte variations (A=4,B=0, d0=4 -> 16 ctrl bytes) ==")
    for val in (0x00, 0xFF, 0x01, 0x10, 0x55, 0xAA):
        ctrl = bytes([val]) * 16
        p = build(4, 4, 0, 4, 1, ctrl=ctrl, literals=lits)
        print("ctrl=0x%02X x16 -> %s" % (val, decode(p, 4)))


def cmd_control():
    print("== does A=count,B=0 need control at all? ==")
    for d0 in (0, 1, 2):
        lits = struct.pack("<4H", 11, 22, 33, 44)
        p = build(4, 4, 0, d0, 1, ctrl=b"", literals=lits)
        print("d0=%d (ctrl %d bytes) -> %s" % (d0, d0 * 4, decode(p, 4)))


def cmd_matches():
    print("== one match: literals 'A B' then match len 2 from offset 2 ==")
    # expect: A B A B
    for d0 in (1, 2, 4):
        ctrl = b"\0" * (d0 * 4)
        lits = struct.pack("<2H", 0x1111, 0x2222)
        # match record guess: u16 offset, u16 length
        m = struct.pack("<2H", 2, 2)
        p = build(4, 2, 1, d0, 1, ctrl=ctrl, literals=lits, matches=m)
        print("d0=%d match=(off 2,len 2) -> %s" % (d0, decode(p, 4)))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "basic"
    {"basic": cmd_basic, "control": cmd_control, "matches": cmd_matches}[cmd]()
