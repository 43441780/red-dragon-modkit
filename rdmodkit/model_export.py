"""Export Wargame: Red Dragon meshes to Wavefront OBJ + MTL.

Usage from the CLI::

    python -m rdmodkit export-model <ZZ_1.dat | mesh_all.spk> "urss\\t-80\\t-80.ase2ndfbin" -o t80.obj

The mesh pack is the ``pc\\mesh\\pack\\gfxdescriptor\\mesh_all.spk`` entry of a
layered ``ZZ_1.dat``.  Vertex positions/normals/UVs are decoded from the VBUF
SUBP streams (see docs/HOW_WE_UNPACKED.md); triangles come from the index
buffers (delta-coded uint16 stream).

Coordinate system: the game stores positions in centimetre-like units with Z
up.  OBJ is exported as-is; use ``--scale`` if you need metres, and
``--up-axis`` to swap Z-up -> Y-up for engines that expect that.
"""
import os

from . import config
from . import dat as edat
from . import geom
from . import ibuf
from . import lzplus
from . import spkmesh


def open_mesh_pack(path):
    """Open either an extracted .spk file or a layered .dat containing one."""
    path = os.path.abspath(path)
    if path.lower().endswith(".spk"):
        return spkmesh.Spk(path)
    container = edat.EdatContainer(path)
    entries = [f for f in container.files
               if (f.path or f.name).lower().endswith("mesh_all.spk")]
    if not entries:
        container.close()
        raise SystemExit("no mesh_all.spk entry inside %s" % path)
    data = container.read(entries[0])
    container.close()
    return spkmesh.Spk(data=data)


def list_models(pack, needle=""):
    needle = (needle or "").lower()
    return [m.path for m in pack.meshes if needle in m.path.lower()]


def _material_name(mat_index):
    return "material_%d" % mat_index


def export_obj(pack, mesh, out_path, mtl_path=None, scale=1.0, up_axis="z",
               with_normals=True, with_uv=True, dec=None):
    """Write one mesh (all subparts) to OBJ; returns a stats dict."""
    dec = dec or lzplus.LzPlus()
    out_path = os.path.abspath(out_path)
    if mtl_path is None:
        mtl_path = os.path.splitext(out_path)[0] + ".mtl"
    cache = {}
    parts = geom.mesh_geometry(pack, mesh, dec=dec, cache=cache)

    base = os.path.basename(out_path)
    mtl_name = os.path.basename(mtl_path)
    lines = ["# red-dragon-modkit model export",
             "# source: %s" % mesh.path,
             "# vertices: %d subparts: %d" % (sum(len(p[0]) for p in parts), len(parts)),
             "mtllib %s" % mtl_name]
    nverts = ntris = 0
    vbase = 1
    materials = set()
    for i, (pos, nrm, uv, tris, g) in enumerate(parts):
        if pos is None or tris is None or not len(tris):
            continue
        rec = pack.subparts(mesh)[i]
        mat_index = rec[1]
        materials.add(mat_index)
        lines.append("o %s_%d" % (os.path.splitext(os.path.basename(mesh.path))[0], i))
        lines.append("usemtl %s" % _material_name(mat_index))
        for k in range(len(pos)):
            x, y, z = (pos[k] * float(scale))
            if up_axis == "y":
                lines.append("v %.6f %.6f %.6f" % (x, -z, y))
            else:
                lines.append("v %.6f %.6f %.6f" % (x, y, z))
        if with_normals and nrm is not None:
            for k in range(len(nrm)):
                nx, ny, nz = nrm[k]
                if up_axis == "y":
                    lines.append("vn %.6f %.6f %.6f" % (nx, -nz, ny))
                else:
                    lines.append("vn %.6f %.6f %.6f" % (nx, ny, nz))
        if with_uv and uv is not None:
            for k in range(len(uv)):
                lines.append("vt %.6f %.6f" % (uv[k][0], uv[k][1]))
        for t in tris:
            a, b, c = (int(t[0]) + vbase, int(t[1]) + vbase, int(t[2]) + vbase)
            if with_normals and with_uv:
                lines.append("f %d/%d/%d %d/%d/%d %d/%d/%d" % (a, a, a, b, b, b, c, c, c))
            elif with_normals:
                lines.append("f %d//%d %d//%d %d//%d" % (a, a, b, b, c, c))
            else:
                lines.append("f %d %d %d" % (a, b, c))
        nverts += len(pos)
        ntris += len(tris)
        vbase += len(pos)

    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    with open(mtl_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("# placeholder materials: map these to the game textures\n")
        fh.write("# (mesh materials are referenced by index in the game data)\n")
        for mat in sorted(materials):
            fh.write("\nnewmtl %s\nKd 0.8 0.8 0.8\nKa 0 0 0\nKs 0.1 0.1 0.1\nNs 32\n"
                     % _material_name(mat))
    return {"obj": out_path, "mtl": mtl_path, "vertices": nverts, "triangles": ntris,
            "subparts": len(parts), "materials": sorted(materials)}


def export_unit(pack, needle, out_path, **kw):
    """Convenience: find a unique mesh whose path contains ``needle`` and export it."""
    hits = [m for m in pack.meshes if needle.lower() in m.path.lower()]
    if not hits:
        raise SystemExit("model not found: %r" % needle)
    if len(hits) > 1:
        exact = [m for m in hits if m.path.lower().endswith(needle.lower())]
        hits = exact or hits
    return export_obj(pack, hits[0], out_path, **kw)
