"""Export a rigged Blender tank to the JSON format consumed by rig_import.py.

Run with Blender in background mode:

    tools\\_vendor3d\\blender-4.5.17-windows-x64\\blender.exe -b ^
      exported\\model3d\\t34_85\\user_rigged\\user_tank_rigged.blend ^
      --python tools\\blender_rig_export.py -- ^
      --out exported\\model3d\\user_tank_export.json ^
      --fit-json exported\\model3d\\t34_85\\rig.json ^
      --skeleton-index 1941

The exporter:
  * skips Ground/Light/Camera objects;
  * applies object transforms;
  * exports vertex positions/normals/UVs/triangles;
  * reads vertex-group weights as Blender bone names -> weight pairs;
  * groups non-hull objects into material 1 when they look like wheels/tracks,
    everything else into material 0 (can be overridden with --all-material0);
  * optionally fits the model bbox to a target rig's bbox (T-34 by default).
"""
import argparse
import json
import math
import os
import sys

import bpy
import mathutils


def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--fit-json", default=None, help="rig.json whose bbox is the target")
    ap.add_argument("--skeleton-index", type=int, default=1941)
    ap.add_argument("--all-material0", action="store_true")
    ap.add_argument("--scale", type=float, default=None, help="override fit scale")
    ap.add_argument("--no-fit", action="store_true")
    ap.add_argument("--json-summary", action="store_true")
    return ap.parse_args(argv)


def target_bbox(path):
    if not path:
        return None
    d = json.load(open(path, encoding="utf-8"))
    bb = d.get("bbox")
    if bb and len(bb) == 2:
        return [float(x) for x in bb[0]], [float(x) for x in bb[1]]
    # Fallback: derive from rig mesh vertices.
    vs = d.get("mesh", {}).get("vertices") or []
    if not vs:
        return None
    lo = [min(v[i] for v in vs) for i in range(3)]
    hi = [max(v[i] for v in vs) for i in range(3)]
    return lo, hi


def is_track_or_wheel(obj):
    name = obj.name.lower()
    groups = {g.name.lower() for g in obj.vertex_groups}
    if any(k in name for k in ("柱", "track", "wheel", "chenille")):
        return True
    if any(k.startswith(("roue", "chenille")) for k in groups):
        return True
    return False


def main():
    args = parse_args()
    arm = next((o for o in bpy.data.objects if o.type == "ARMATURE"), None)
    if arm is None:
        raise SystemExit("no armature found")
    bones = []
    bindex = {}
    for i, b in enumerate(arm.data.bones):
        bones.append({"name": b.name,
                      "parent": bindex.get(b.parent.name, -1) if b.parent else -1})
        bindex[b.name] = i

    meshes = [o for o in bpy.data.objects
              if o.type == "MESH" and "ground" not in o.name.lower()]
    if not meshes:
        raise SystemExit("no mesh objects found")

    verts = []
    norms = []
    uvs = []
    faces = []
    face_material = []
    weights = []
    parts = []
    for obj in meshes:
        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
        me = obj.data
        me.calc_loop_triangles()
        uv_layer = me.uv_layers.active.data if me.uv_layers.active else None
        base = len(verts)
        mat_group = 0 if args.all_material0 or not is_track_or_wheel(obj) else 1
        # first UV per vertex (good enough for this low-poly tank)
        vuv = {}
        for poly in me.polygons:
            for li in poly.loop_indices:
                vi = me.loops[li].vertex_index
                if uv_layer is not None and vi not in vuv:
                    vuv[vi] = tuple(uv_layer[li].uv)
        for v in me.vertices:
            p = v.co
            verts.append([float(p.x), float(p.y), float(p.z)])
            n = v.normal
            norms.append([float(n.x), float(n.y), float(n.z)])
            uv = vuv.get(v.index, (0.5, 0.5))
            uvs.append([float(uv[0]), float(uv[1])])
            pairs = []
            for g in v.groups:
                if g.group >= len(obj.vertex_groups) or g.weight <= 0:
                    continue
                name = obj.vertex_groups[g.group].name
                bi = bindex.get(name)
                if bi is not None:
                    pairs.append([bi, float(g.weight)])
            weights.append(pairs)
        for tri in me.loop_triangles:
            faces.append([base + int(tri.vertices[0]),
                          base + int(tri.vertices[1]),
                          base + int(tri.vertices[2])])
            face_material.append(mat_group)
        parts.append({"object": obj.name, "vertices": len(me.vertices),
                      "triangles": len(me.loop_triangles), "material": mat_group})

    lo = [min(v[i] for v in verts) for i in range(3)]
    hi = [max(v[i] for v in verts) for i in range(3)]
    tb = target_bbox(args.fit_json)
    scale = args.scale
    if tb and not args.no_fit:
        tlo, thi = tb
        tsize = [thi[i] - tlo[i] for i in range(3)]
        size = [max(hi[i] - lo[i], 1e-9) for i in range(3)]
        if scale is None:
            # uniform fit by X length; keeps a tank-like proportion
            scale = min(tsize[0] / size[0], tsize[1] / size[1], tsize[2] / size[2])
        cx = (lo[0] + hi[0]) * 0.5
        cy = (lo[1] + hi[1]) * 0.5
        for v in verts:
            v[0] = (v[0] - cx) * scale + (tlo[0] + thi[0]) * 0.5
            v[1] = (v[1] - cy) * scale + (tlo[1] + thi[1]) * 0.5
            v[2] = (v[2] - lo[2]) * scale + tlo[2]
    elif scale and scale != 1.0:
        for v in verts:
            v[0] *= scale
            v[1] *= scale
            v[2] *= scale

    nlo = [min(v[i] for v in verts) for i in range(3)]
    nhi = [max(v[i] for v in verts) for i in range(3)]
    data = {
        "schema": 1,
        "source_model": "",
        "skeleton_index": int(args.skeleton_index),
        "bbox": [nlo, nhi],
        "mesh": {
            "vertices": verts,
            "normals": norms,
            "uvs": uvs,
            "faces": faces,
            "face_material": face_material,
        },
        "materials": [
            {"name": "Standard_1", "slot": "CombinedDSTexture", "technique": "standard"},
            {"name": "droite", "slot": "CombinedDASTexture", "technique": "standard"},
        ],
        "bones": bones,
        "weights": weights,
        "exporter": {
            "blend": bpy.data.filepath,
            "objects": parts,
            "fit_scale": scale,
            "fit_bbox": tb,
        },
    }
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))
    summary = {
        "out": os.path.abspath(args.out),
        "vertices": len(verts),
        "triangles": len(faces),
        "bones": len(bones),
        "parts": parts,
        "material_faces": {
            str(k): sum(1 for m in face_material if m == k) for k in sorted(set(face_material))
        },
        "bbox": [nlo, nhi],
        "fit_scale": scale,
    }
    if args.json_summary:
        print("EXPORT_JSON=" + json.dumps(summary, ensure_ascii=False))
    print("wrote", args.out, "vertices", len(verts), "triangles", len(faces),
          "bones", len(bones), "bbox", nlo, nhi)


if __name__ == "__main__":
    main()
