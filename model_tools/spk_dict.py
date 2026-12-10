"""Parse and rewrite the mesh dictionary of a MESH pack, so meshes can be added.

Node layout (little endian):

    i32 group
    u32 entry_size
    if group == 0:            mesh node
        6 x f32 bbox
        u32 flags
        u16 multi_material_index, u16 skeleton_index
        zstr name
        1 byte pad when len(name) is even
    else:                     directory node
        zstr name
        1 byte pad when len(name) is even

For a directory node `entry_size` is the distance from the node start to the end of
its whole subtree; for a mesh node it is the node's own length.  Adding a mesh
therefore means inserting the node at the end of the parent's subtree and adding
the same delta to every ancestor's entry_size.

    python tools\\spk_dict.py list <pack.spk> [substr]
    python tools\\spk_dict.py roundtrip <in.spk>
"""
import struct
import sys

sys.path.insert(0, r"D:\DeepSeek Harnees\WarGame Red Dragon\tools")
import spkmesh


class Node(object):
    __slots__ = ("group", "entry_size", "name", "start", "bbox", "flags",
                 "mm_idx", "sk_idx", "raw", "depth")

    def __init__(self):
        self.bbox = None
        self.flags = 0
        self.mm_idx = 0
        self.sk_idx = 0
        self.raw = b""
        self.depth = 0


def parse(data, off, size):
    """Return the node list of a dictionary section."""
    pos, end = off, off + size
    nodes = []
    stack = []          # (node, subtree_end)

    def zstr(p):
        e = data.index(b"\0", p)
        return data[p:e].decode("latin-1"), e + 1

    while pos < end:
        start = pos
        group = struct.unpack_from("<i", data, pos)[0]
        pos += 4
        n = Node()
        n.group = group
        n.start = start
        n.entry_size = struct.unpack_from("<I", data, pos)[0]
        pos += 4
        if group == 0:
            n.bbox = struct.unpack_from("<6f", data, pos)
            pos += 24
            n.flags = struct.unpack_from("<I", data, pos)[0]
            pos += 4
            n.mm_idx, n.sk_idx = struct.unpack_from("<HH", data, pos)
            pos += 4
            name, pos = zstr(pos)
            if len(name) % 2 == 0:
                pos += 1
            n.name = name
            n.raw = bytes(data[start:pos])
            n.depth = len(stack)
            nodes.append(n)
            while stack and pos >= stack[-1][1]:
                stack.pop()
        else:
            name, pos = zstr(pos)
            if len(name) % 2 == 0:
                pos += 1
            n.name = name
            n.raw = bytes(data[start:pos])
            n.depth = len(stack)
            node_end = start + n.entry_size if n.entry_size else (
                stack[-1][1] if stack else end)
            stack.append((n, node_end))
            nodes.append(n)
    return nodes


def rebuild(nodes, close_all=True):
    """Serialise nodes back.

    Directory `entry_size` is the distance from the node to the end of its subtree;
    a value of 0 means "to the parent's end", which is how the game stores the last
    branch.  Appending after such a node would swallow the new branch, so every
    directory node except the root gets an explicit extent here.
    """
    out = bytearray()
    starts = []
    for n in nodes:
        starts.append(len(out))
        out += n.raw
    total = len(out)

    def extent(i):
        n = nodes[i]
        for j in range(i + 1, len(nodes)):
            if nodes[j].depth <= n.depth:
                return starts[j] - starts[i]
        return total - starts[i]

    for i, n in enumerate(nodes):
        if n.group == 0:
            continue
        if i == 0 and n.name == "":
            continue                     # the root keeps its 0 ("to the end")
        if n.entry_size == 0 and not close_all:
            continue
        struct.pack_into("<I", out, starts[i] + 4, extent(i))
    return bytes(out)


def _zname(name):
    b = name.encode("latin-1") + b"\0"
    if len(name) % 2 == 0:
        b += b"\0"
    return b


def make_dir_node(name, entry_size=4):
    return struct.pack("<iI", 1, entry_size) + _zname(name)


def make_mesh_node(name, bbox, flags, mm_idx, sk_idx):
    body = struct.pack("<6f", *bbox) + struct.pack("<I", flags) + \
        struct.pack("<HH", mm_idx, sk_idx) + _zname(name)
    size = 8 + len(body)
    return struct.pack("<iI", 0, size) + body


def add_mesh(nodes, path, bbox, flags=1, mm_idx=0, sk_idx=0xCDCD):
    """Append a mesh node with its own full directory chain at the END of the tree.

    Inserting in the middle would shift the index of every later mesh, and the
    index is stored in SingleMaterialMeshes entries, so the new node must go last.
    """
    parts = path.split("\\")
    segs = [p + "\\" for p in parts[:-1]] + [parts[-1]]
    new_nodes = []
    for k in range(len(segs) - 1):
        nd = Node()
        nd.group = 1
        nd.name = segs[k]
        nd.raw = make_dir_node(segs[k])
        nd.depth = k
        nd.entry_size = 4
        new_nodes.append(nd)
    m = Node()
    m.group = 0
    m.name = segs[-1]
    m.raw = make_mesh_node(segs[-1], bbox, flags, mm_idx, sk_idx)
    m.depth = len(segs) - 1
    m.entry_size = struct.unpack_from("<I", m.raw, 4)[0]
    new_nodes.append(m)
    return nodes + new_nodes


def main():
    argv = sys.argv[1:]
    if not argv:
        print(__doc__)
        return 1
    cmd = argv[0]
    if cmd == "list":
        s = spkmesh.Spk(argv[1])
        off, size, count = s.sections["Dictionary"]
        nodes = parse(s.data, off, size)
        print("nodes %d (meshes %d), section %d bytes" % (len(nodes), count, size))
        filt = argv[2].lower() if len(argv) > 2 else None
        for m in s.meshes:
            if filt and filt not in m.path.lower():
                continue
            print("  %-70s mm=%-5d sk=%-5d flags=%d" % (m.path, m.multi_material_index,
                                                        m.skeleton_index, m.flags))
        return 0
    if cmd == "add":
        pack, newpath = argv[1], argv[2]
        mm = int(argv[3]) if len(argv) > 3 else 0
        sk = int(argv[4]) if len(argv) > 4 else 0xCDCD
        out_path = argv[5] if len(argv) > 5 else "out.spk"
        s2 = spkmesh.Spk(pack)
        off, size, count = s2.sections["Dictionary"]
        nodes = parse(s2.data, off, size)
        t80 = [m for m in s2.meshes if "urss\\t-80\\" in m.path.lower()][0]
        nodes = add_mesh(nodes, newpath, list(t80.bbox_min) + list(t80.bbox_max),
                         flags=t80.flags, mm_idx=mm, sk_idx=sk)
        blob = rebuild(nodes)
        print("dictionary %d -> %d bytes" % (size, len(blob)))
        with open(r"D:\DeepSeek Harnees\WarGame Red Dragon\exported\_dict.bin", "wb") as f:
            f.write(blob)
        print("wrote exported\\_dict.bin")
        return 0
    if cmd == "roundtrip":
        s = spkmesh.Spk(argv[1])
        off, size, count = s.sections["Dictionary"]
        raw = bytes(s.data[off:off + size])
        nodes = parse(s.data, off, size)
        out = rebuild(nodes)
        print("dictionary %d bytes -> %d bytes, identical: %s" % (len(raw), len(out), raw == out))
        if raw != out:
            for i in range(min(len(raw), len(out))):
                if raw[i] != out[i]:
                    print("  first diff at +0x%X" % i)
                    break
            print("  nodes:", len(nodes))
        return 0
    print("unknown command")
    return 1


if __name__ == "__main__":
    sys.exit(main())
