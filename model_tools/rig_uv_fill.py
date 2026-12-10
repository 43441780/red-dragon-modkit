"""Fill UVs on a blockout rig from a target model's per-bone UVs.

Useful for user-made blockout models whose primitive UVs sample a dark/empty part
of a donor texture.  For every vertex, the dominant target bone selects a mean UV
from the source rig's vertices weighted to the same bone.

    python tools\\rig_uv_fill.py ^
      --source-rig exported\\model3d\\t34_85\\rig.json ^
      --target-rig exported\\model3d\\t34_85\\rig_user_target.json ^
      --skeleton-pack exported\\_skeleton_all.spk --skeleton-index 1941 ^
      --out exported\\model3d\\t34_85\\rig_user_target_uv.json
"""
import argparse
import json
import struct
import sys

import numpy as np

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import skeleton_tree


def read_skeleton_names(pack, sk_idx):
    d = open(pack, "rb").read()
    toff, tsz, _cnt = struct.unpack_from("<III", d, 176)
    base = toff + tsz
    off, size = struct.unpack_from("<II", d, toff + sk_idx * 8)
    return skeleton_tree.read_block(d[base + off:base + off + size])["names"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source-rig", required=True)
    ap.add_argument("--target-rig", required=True)
    ap.add_argument("--skeleton-pack", default=ROOT + r"\exported\_skeleton_all.spk")
    ap.add_argument("--skeleton-index", type=int, default=1941)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    src = json.load(open(args.source_rig, encoding="utf-8"))
    tgt = json.load(open(args.target_rig, encoding="utf-8"))
    names = read_skeleton_names(args.skeleton_pack, args.skeleton_index)
    src_names = [b["name"] for b in src["bones"]]
    src_uv = np.asarray(src["mesh"]["uvs"], np.float64)
    src_weights = src.get("weights", [])

    by_bone = {}
    global_uv = src_uv.mean(0)
    for vi, w in enumerate(src_weights):
        if vi >= len(src_uv):
            break
        for bi, _wt in w:
            bn = src_names[int(bi)]
            by_bone.setdefault(bn, []).append(src_uv[vi])
    mean_uv = {}
    for bn, vals in by_bone.items():
        mean_uv[bn] = np.asarray(vals).mean(0)
    fallback = global_uv
    print("source bones", len(mean_uv), "global uv", np.round(global_uv, 4).tolist())

    # Target weights use target skeleton indices.
    tgt_weights = tgt.get("weights", [])
    uvs = []
    used = 0
    for w in tgt_weights:
        best = None
        for bi, wt in w:
            bi = int(bi)
            if best is None or wt > best[1]:
                best = (bi, wt)
        if best is not None and 0 <= best[0] < len(names) and names[best[0]] in mean_uv:
            uvs.append(mean_uv[names[best[0]]].tolist())
            used += 1
        else:
            uvs.append(fallback.tolist())
    tgt["mesh"]["uvs"] = [[float(u[0]), float(u[1])] for u in uvs]
    tgt["uv_fill"] = {
        "source_rig": args.source_rig,
        "skeleton_index": args.skeleton_index,
        "fallback_uv": fallback.tolist(),
        "bones_with_uv": len(mean_uv),
        "vertices_with_bone_uv": used,
        "vertices": len(uvs),
    }
    open(args.out, "w", encoding="utf-8", newline="\n").write(
        json.dumps(tgt, ensure_ascii=False, separators=(",", ":")))
    print("wrote", args.out, "uv modes", len(set(tuple(round(float(x), 3) for x in u) for u in uvs)),
          "vertices", len(uvs), "bone_uv", used)


if __name__ == "__main__":
    main()
