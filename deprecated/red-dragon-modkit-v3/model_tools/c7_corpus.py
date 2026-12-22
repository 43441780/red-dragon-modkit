"""C7 corpus builder: collect (payload -> decoded symbols) pairs from the mesh pack.

Used to validate any candidate entropy encoder: encode(symbols) must reproduce a payload that
the engine decoder maps back to the same symbols, and ideally the original payload bit-for-bit.

    python tools\\c7_corpus.py build [limit]      -> exported\\c7_corpus.pkl
    python tools\\c7_corpus.py show               -> summary of the corpus
"""
import os
import pickle
import random
import sys

import numpy as np

ROOT = r"D:\DeepSeek Harnees\WarGame Red Dragon"
sys.path.insert(0, ROOT + r"\tools")
import lzplus
import lzplus_emu
import spkmesh

CORPUS = ROOT + r"\exported\c7_corpus.pkl"


def iter_subps(limit=None):
    s = spkmesh.Spk(data=open(ROOT + r"\exported\_base_mesh.spk", "rb").read())
    out = []
    for i, m in enumerate(s.meshes):
        try:
            rec = s.subparts(m)[0]
            off, size, count, typ = s.vbufs[rec[3]]
        except Exception:
            continue
        blob = s.vstream[off:off + size]
        if not blob.startswith(b"VBUF"):
            continue
        try:
            base_payload, subps = lzplus.split_vbuf_full(blob)
        except Exception:
            continue
        for comp, flags, payload in subps:
            out.append({
                "mesh": i,
                "path": m.path,
                "comp": comp,
                "flags": flags,
                "tag": int.from_bytes(payload[0:4], "little"),
                "count": int.from_bytes(payload[4:8], "little"),
                "payload": bytes(payload),
            })
        if limit and len(out) >= limit:
            break
    return out


def build(limit=None, seed=1234):
    recs = iter_subps(limit=None)
    random.seed(seed)
    random.shuffle(recs)
    if limit:
        recs = recs[:limit]
    dec = lzplus.LzPlus()
    codec = lzplus_emu.Codec(entry=0x5E5B40, quiet=True)
    corpus = []
    for r in recs:
        comp = r["comp"]
        elem = 1 if comp == 4 else 2
        cnt = r["count"]
        try:
            sym = dec.decode(r["payload"], cnt, elem)
        except Exception as e:
            continue
        # cross-check with the raw emulator entry (independent path)
        try:
            sym2 = codec.decode(r["payload"], cnt, src_size=len(r["payload"]))[0][:cnt * elem]
        except Exception:
            sym2 = None
        r["sym"] = bytes(sym)
        r["elem"] = elem
        r["emu_ok"] = (sym2 == sym) if sym2 is not None else None
        corpus.append(r)
    with open(CORPUS, "wb") as f:
        pickle.dump(corpus, f)
    print("wrote %s with %d records" % (CORPUS, len(corpus)))


def show():
    with open(CORPUS, "rb") as f:
        corpus = pickle.load(f)
    print("records:", len(corpus))
    from collections import Counter
    print("by comp:", dict(Counter(r["comp"] for r in corpus)))
    print("by tag:", dict(Counter(hex(r["tag"]) for r in corpus)))
    emu = Counter(str(r.get("emu_ok")) for r in corpus)
    print("emulator cross-check:", dict(emu))
    lens = sorted(len(r["payload"]) for r in corpus)
    print("payload sizes: min=%d median=%d max=%d" %
          (lens[0], lens[len(lens) // 2], lens[-1]))
    for r in corpus[:3]:
        print("  %s comp=%d tag=0x%08X cnt=%d payload=%d sym=%d" %
              (r["path"][:60], r["comp"], r["tag"], r["count"], len(r["payload"]), len(r["sym"])))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "build"
    if cmd == "build":
        lim = int(sys.argv[2]) if len(sys.argv) > 2 else 300
        build(lim)
    else:
        show()
