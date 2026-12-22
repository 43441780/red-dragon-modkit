"""Parser for Eugen .spk mesh packs (MESH/PCPC, version 7).

Header:
    char magic[4]      'MESH'
    char platform[4]   'PCPC'
    u32  version
    u32  file_size
    u8   md5[16]
    u32  header_offset
    u32  header_size
    u32  content_offset
    u32  content_size

Sub header (at 0x30):
    u32  mesh_count
    11 section entries, each { u32 offset; u32 size; [u32 count] }
       Dictionary, VertexTypeNames, MeshMaterial, KeyedMeshSubPart,
       KeyedMeshSubPartVectors, MultiMaterialMeshes, SingleMaterialMeshes,
       Index1DBufferHeaders, Index1DBufferStreams(no count),
       Vertex1DBufferHeaders, Vertex1DBufferStreams(no count)
"""
import struct
import zlib

NAMES = ["Dictionary", "VertexTypeNames", "MeshMaterial", "KeyedMeshSubPart",
         "KeyedMeshSubPartVectors", "MultiMaterialMeshes", "SingleMaterialMeshes",
         "Index1DBufferHeaders", "Index1DBufferStreams", "Vertex1DBufferHeaders",
         "Vertex1DBufferStreams"]


class MeshFileEntry(object):
    __slots__ = ("name", "path", "entry_size", "bbox_min", "bbox_max", "flags",
                 "multi_material_index", "skeleton_index", "offset")

    def __init__(self):
        self.name = ""
        self.path = ""
        self.bbox_min = (0.0, 0.0, 0.0)
        self.bbox_max = (0.0, 0.0, 0.0)
        self.flags = 0
        self.multi_material_index = 0
        self.skeleton_index = 0

    def __repr__(self):
        return "<Mesh %s>" % self.path


class Spk(object):
    def __init__(self, path=None, data=None):
        if data is None:
            with open(path, "rb") as f:
                data = f.read()
        self.path = path
        self.data = data
        d = data
        self.magic = d[0:4]
        self.platform = d[4:8]
        self.version, self.file_size = struct.unpack_from("<II", d, 8)
        self.checksum = d[16:32]
        self.header_offset, self.header_size, self.content_offset, self.content_size = \
            struct.unpack_from("<IIII", d, 32)
        self.mesh_count = struct.unpack_from("<I", d, 48)[0]
        pos = 52
        self.sections = {}
        for name in NAMES:
            off, size = struct.unpack_from("<II", d, pos)
            pos += 8
            count = None
            if name not in ("Index1DBufferStreams", "Vertex1DBufferStreams"):
                count = struct.unpack_from("<I", d, pos)[0]
                pos += 4
            self.sections[name] = (off, size, count)
        self.subheader_end = pos
        self._parse_vertex_types()
        self._parse_dictionary()
        self._parse_meshes()

    # ------------------------------------------------------------------ data
    def blob(self, name):
        off, size, _ = self.sections[name]
        return self.data[off:off + size]

    # --------------------------------------------------------- vertex types
    def _parse_vertex_types(self):
        blob = self.blob("VertexTypeNames")
        self.vertex_types = []
        stride = len(blob) // max(1, self.sections["VertexTypeNames"][2] or 1)
        for i in range(self.sections["VertexTypeNames"][2] or 0):
            rec = blob[i * stride:(i + 1) * stride]
            name = rec[4:].split(b"\0")[0].decode("latin-1")
            self.vertex_types.append(name)

    def vertex_layout(self, type_index):
        """Return list of (semantic, components, bytes) for a vertex type index."""
        if type_index >= len(self.vertex_types):
            return []
        name = self.vertex_types[type_index]
        fields = [f for f in name.split("__") if f]
        out = []
        for f in fields[1:]:            # first field is 'TVertex'
            f = f.strip("_")
            if f.startswith("Position"):
                out.append(("position", 3, 12))
            elif f.startswith("NormalIn01"):
                out.append(("normal", 4, 4))
            elif f.startswith("NormalAndChenilleIndexIn01"):
                out.append(("normal_chenille", 4, 4))
            elif f.startswith("BlW"):
                out.append(("blendweights", 4, 4))
            elif f.startswith("BlIdx"):
                out.append(("blendindices", 4, 4))
            elif f.startswith("TexCoord0"):
                out.append(("uv0", 2, 4))
            elif f.startswith("TexPackedAtlas0"):
                out.append(("atlas", 4, 4))
            else:
                out.append((f, 0, 0))
        return out

    # ------------------------------------------------------------ dictionary
    def _parse_dictionary(self):
        d = self.data
        off, size, count = self.sections["Dictionary"]
        pos = off
        end = off + size
        stack = []           # (name, end_pos)
        self.meshes = []

        def read_zstr(p):
            e = d.index(b"\0", p)
            return d[p:e].decode("latin-1"), e + 1

        while pos < end:
            start = pos
            group = struct.unpack_from("<i", d, pos)[0]
            pos += 4
            if group == 0:
                entry_size = struct.unpack_from("<I", d, pos)[0]
                pos += 4
                bbox = struct.unpack_from("<6f", d, pos)
                pos += 24
                flags = struct.unpack_from("<I", d, pos)[0]
                pos += 4
                mm_idx, sk_idx = struct.unpack_from("<HH", d, pos)
                pos += 4
                name, pos = read_zstr(pos)
                if len(name) % 2 == 0:
                    pos += 1
                e = MeshFileEntry()
                e.name = name
                e.path = "".join(s[0] for s in stack) + name
                e.bbox_min = bbox[:3]
                e.bbox_max = bbox[3:]
                e.flags = flags
                e.multi_material_index = mm_idx
                e.skeleton_index = sk_idx
                e.entry_size = entry_size
                e.offset = start
                self.meshes.append(e)
                while stack and pos >= stack[-1][1]:
                    stack.pop()
            else:
                entry_size = struct.unpack_from("<I", d, pos)[0]
                pos += 4
                name, pos = read_zstr(pos)
                if len(name) % 2 == 0:
                    pos += 1
                node_end = start + entry_size if entry_size else (stack[-1][1] if stack else end)
                stack.append((name, node_end))
                while stack and pos >= stack[-1][1]:
                    stack.pop()

    # ---------------------------------------------------------------- meshes
    def _parse_meshes(self):
        mm = self.blob("MultiMaterialMeshes")
        sm = self.blob("SingleMaterialMeshes")
        self.multi = [struct.unpack_from("<HH", mm, i * 4) for i in range(len(mm) // 4)]
        self.single = [struct.unpack_from("<6H", sm, i * 12) for i in range(len(sm) // 12)]
        vh = self.blob("Vertex1DBufferHeaders")
        ih = self.blob("Index1DBufferHeaders")
        self.vbufs = [struct.unpack_from("<4I", vh, i * 16) for i in range(len(vh) // 16)]
        self.ibufs = [struct.unpack_from("<4I", ih, i * 16) for i in range(len(ih) // 16)]
        self.vstream = self.blob("Vertex1DBufferStreams")
        self.istream = self.blob("Index1DBufferStreams")

    # ---------------------------------------------------------------- access
    def vertices(self, buffer_index):
        off, size, count, typ = self.vbufs[buffer_index]
        raw = self.vstream[off:off + size]
        type_index = typ & 0x3FFFFFFF
        compressed = bool(typ & 0xC0000000)
        return raw, count, type_index, compressed

    def indices(self, buffer_index):
        off, size, count, typ = self.ibufs[buffer_index]
        raw = self.istream[off:off + size]
        if raw[:1] == b"\x78":
            d = zlib.decompressobj(15)
            out = d.decompress(raw)
            out += d.flush()
            return struct.unpack_from("<%dH" % (len(out) // 2), out, 0)
        if raw[4:5] == b"\x78":
            d = zlib.decompressobj(15)
            out = d.decompress(raw[4:])
            out += d.flush()
            return struct.unpack_from("<%dH" % (len(out) // 2), out, 0)
        return struct.unpack_from("<%dH" % (count,), raw, 0)

    def subparts(self, mesh):
        start, count = self.multi[mesh.multi_material_index]
        return [self.single[start + i] for i in range(count)]

    def describe(self, max_meshes=10):
        print("file      %s" % self.path)
        print("version   %d  meshes=%d" % (self.version, self.mesh_count))
        print("sections:")
        for n in NAMES:
            o, s, c = self.sections[n]
            print("   %-24s off=%-10d size=%-10d count=%s" % (n, o, s, c))
        print("vertex types:")
        for i, t in enumerate(self.vertex_types):
            print("   %d: %s" % (i, t))
        print("first meshes:")
        for m in self.meshes[:max_meshes]:
            print("   %-60s mm=%d skel=%d bbox=(%.1f %.1f %.1f)-(%.1f %.1f %.1f)" %
                  (m.path, m.multi_material_index, m.skeleton_index, *(m.bbox_min + m.bbox_max)))
