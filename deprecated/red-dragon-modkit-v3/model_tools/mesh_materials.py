"""Read TMeshMaterial records from a mesh SPK pack.

The MeshMaterial section is an embedded compiled NDF.  Each subpart's second
u16 is a 0-based index into that material list.  The important field for a
skinned import is SkinningRemapping: it maps a vertex's local BlIdx to a global
skeleton bone index.
"""
import sys

import ndf

T_STRING = 7
T_STRINGFILE = 28
T_LIST = 17
T_MAPLIST = 18
T_MAP = 34
T_VECTOR = 11


def resolve(n, val, depth=0):
    t = val.type
    if t in (ndf.T_TABLESTRING, ndf.T_TABLESTRINGFILE):
        i = val.value
        return n.strings[i] if 0 <= i < len(n.strings) else None
    if t == getattr(ndf, "T_TRANSTABLE", -999):
        i = val.value
        return n.trans[i] if 0 <= i < len(n.trans) else None
    if t == getattr(ndf, "T_OBJECTREF", -999):
        return list(val.value) if isinstance(val.value, tuple) else val.value
    if t in (ndf.T_LIST, ndf.T_VECTOR):
        return [resolve(n, v, depth + 1) for v in (val.items or [])] if depth < 5 else []
    if t == ndf.T_MAPLIST:
        return [[resolve(n, k, depth + 1), resolve(n, v, depth + 1)]
                for k, v in (val.items or [])] if depth < 5 else []
    if t == ndf.T_MAP:
        items = val.items or []
        if len(items) >= 2:
            return [resolve(n, items[0], depth + 1), resolve(n, items[1], depth + 1)]
    if isinstance(val.value, bytes):
        return val.value.hex()
    if isinstance(val.value, tuple):
        return list(val.value)
    return val.value


def _class_name(n, obj):
    try:
        return n.classes[obj.class_id]
    except Exception:
        return "?"


def _str(n, idx):
    try:
        return n.strings[idx]
    except Exception:
        return None


def _texture_value(n, v):
    if v.type == T_MAP:
        items = v.items or []
        if items and not isinstance(items[0], tuple):
            for k in items[::2]:
                if k.type in (T_STRINGFILE, T_STRING):
                    return _str(n, k.value)
        for it in items:
            if isinstance(it, tuple) and it[0].type in (T_STRINGFILE, T_STRING):
                return _str(n, it[0].value)
    if v.type == T_MAPLIST:
        for it in (v.items or []):
            if isinstance(it, tuple) and it[0].type in (T_STRINGFILE, T_STRING):
                return _str(n, it[0].value)
    if v.type in (T_STRING, T_STRINGFILE):
        return _str(n, v.value)
    return None


def read_materials(spk):
    """Return a list of TMeshMaterial dicts in NDF object order."""
    off, size, _cnt = spk.sections["MeshMaterial"]
    n = ndf.Ndf(spk.data[off:off + size])
    pnames = {p.id: p.name for p in n.properties}
    out = []
    for obj in n.objects:
        if _class_name(n, obj) != "TMeshMaterial":
            continue
        d = {"id": obj.id, "name": None, "type": None, "technique": None,
             "textures": {}, "remap": None}
        for pid, val in obj.props:
            pname = pnames.get(pid)
            if pname in ("MaterialName", "MaterialType", "TechniqueName") and val.type == T_STRING:
                key = {"MaterialName": "name", "MaterialType": "type",
                       "TechniqueName": "technique"}[pname]
                d[key] = _str(n, val.value)
            elif pname == "Textures":
                items = val.items or []
                for it in items:
                    if isinstance(it, tuple):
                        k, v = it
                        slot = _str(n, k.value) if k.type == T_STRING else str(k.value)
                        d["textures"][slot] = _texture_value(n, v)
                if items and not isinstance(items[0], tuple):
                    for k, v in zip(items[::2], items[1::2]):
                        slot = _str(n, k.value) if k.type in (T_STRING, T_STRINGFILE) else str(k.value)
                        d["textures"][slot] = _texture_value(n, v)
            elif pname == "SkinningRemapping":
                try:
                    rv = resolve(n, val)
                    if isinstance(rv, list):
                        d["remap"] = [int(x) for x in rv if isinstance(x, int)]
                except Exception:
                    pass
            elif pname == "ParameterDico":
                pass
        out.append(d)
    return out


def for_subpart(materials, rec):
    """Return the material for a SingleMaterialMesh record.

    The record's second u16 is a 0-based material-list index; material object
    ids commonly start at 1.
    """
    idx = rec[1]
    if 0 <= idx < len(materials):
        return materials[idx]
    mid = idx + 1
    for m in materials:
        if m.get("id") == mid:
            return m
    return None


def main():
    import spkmesh
    p = sys.argv[1] if len(sys.argv) > 1 else "exported/_base_mesh.spk"
    needle = sys.argv[2] if len(sys.argv) > 2 else "rda\\t-34\\t-34."
    s = spkmesh.Spk(p)
    mesh = [m for m in s.meshes if needle.lower() in m.path.lower()][0]
    mats = read_materials(s)
    print(mesh.path, "subparts", s.subparts(mesh), "materials", len(mats))
    for rec in s.subparts(mesh):
        m = for_subpart(mats, rec)
        print(" subpart", rec)
        if m:
            print("   name=%r remap=%s textures=%s" % (
                m["name"], (m["remap"] or [])[:12], list(m["textures"].items())[:3]))


if __name__ == "__main__":
    main()
