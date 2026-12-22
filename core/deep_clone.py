"""Deep-clone a unit: copy it together with its module graph, so the clone is independent.

Batch version: the whole graph is collected read-only first, every new record is
appended in a single rebuild, and the references inside the copies are repointed by
patching bytes at their in-record offsets.  Cloning 38 objects this way takes a few
seconds instead of ~6 minutes.

    python core\\deep_clone.py <in.ndfbin> <out.ndfbin> <src-name> <new-name> [depth]
"""
import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ndf_build
import ndf_container
import ndf_edit

CLONE_CLASSES = {
    "TModuleSelector",
    "TWeaponManagerModuleDescriptor",
    "TTurretTwoAxisDescriptor",
    "TMountedWeaponDescriptor",
    "TAmmunition",
    "TApparenceModelModuleDescriptor",
    "TModernWarfareHitRollRule",
    "TTypeUnitModuleDescriptor",
    "TModernWarfareDamageModuleDescriptor",
    "TModernWarfareScannerModuleDescriptor",
    "TTurretSkeletonModuleDescriptor",
    "TCriticalEffectModuleDescriptor",
}


def _oid(val):
    return val.value[0] if isinstance(val.value, (tuple, list)) else val.value


def _refs_of(val, out):
    if val.type == 0xBBBBBBBB:
        out.append(val)
    elif val.type in (0x11, 0x12):
        for it in (val.items or []):
            _refs_of(it[1] if val.type == 0x12 else it, out)
    elif val.type == 0x22:
        _refs_of(val.items[1], out)


def _collect(doc, ed, oid, depth, budget, seen, order):
    if oid in seen or budget[0] <= 0 or depth < 1:
        return
    budget[0] -= 1
    seen.add(oid)
    order.append(oid)
    refs = []
    for _pid, val in doc.objects[oid].props:
        _refs_of(val, refs)
    for val in refs:
        tgt = _oid(val)
        if not (0 <= tgt < len(doc.objects)):
            continue
        if ed.cname.get(doc.objects[tgt].class_id) not in CLONE_CLASSES:
            continue
        _collect(doc, ed, tgt, depth - 1, budget, seen, order)


def clone_unit_deep(cont, doc, ed, src_oid, new_name, depth=8, budget=200):
    s1 = ndf_build.add_string(cont, new_name)
    s2 = ndf_build.add_string(cont, "Descriptor_" + new_name)
    doc = ndf_build.parse(cont)

    seen, order = set(), []
    _collect(doc, ed, src_oid, depth, [budget], seen, order)
    base_id = len(doc.objects)
    remap = {src: base_id + i for i, src in enumerate(order)}

    obje_off, obje_size = ndf_build._section(cont, "OBJE")
    chnk_off, chnk_size = ndf_build._section(cont, "CHNK")
    topo_off, topo_size = ndf_build._section(cont, "TOPO")

    # materialise every record, repointing refs that point inside the cloned set
    blobs = []
    for src in order:
        rec = bytearray(ndf_build.object_record(doc, src))
        src_off = doc.objects[src].offset
        refs = []
        for _pid, val in doc.objects[src].props:
            _refs_of(val, refs)
        for val in refs:
            tgt = _oid(val)
            if tgt in remap:
                rel = val.off - src_off
                struct.pack_into("<I", rec, rel, remap[tgt])
        blobs.append(bytes(rec))

    extra = b"".join(blobs)
    obje = cont.body[obje_off:obje_off + obje_size] + extra

    chnk = bytearray(cont.body[chnk_off:chnk_off + chnk_size])
    count = struct.unpack_from("<I", chnk, 4)[0]
    struct.pack_into("<I", chnk, 4, count + len(order))
    for _ in order:
        chnk += struct.pack("<I", 0)

    topo = bytearray(cont.body[topo_off:topo_off + topo_size])
    for src in order:
        topo += struct.pack("<I", remap[src])

    ndf_build.rebuild(cont, {"OBJE": obje, "CHNK": bytes(chnk), "TOPO": bytes(topo)})

    # rename the clone (in-place 4-byte patches, no rebuild)
    doc = ndf_build.parse(cont)
    body = bytearray(cont.body)
    for pid, val in doc.objects[remap[src_oid]].props:
        pname = ed.pname.get(pid)
        off = val.off - doc.header_size
        if pname == "ClassNameForDebug":
            body[off:off + 4] = s1.to_bytes(4, "little")
        elif pname == "_ShortDatabaseName":
            body[off:off + 4] = s2.to_bytes(4, "little")
    cont.body = bytes(body)
    cont.dirty = True
    return remap[src_oid], remap


def main():
    src, dst, src_name, new_name = sys.argv[1:5]
    depth = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    raw = open(src, "rb").read()
    cont = ndf_container.Container(raw)
    ed = ndf_edit.NdfEditor(raw)
    doc = ndf_build.parse(cont)
    unit = None
    for o in doc.objects:
        for pid, val in o.props:
            if ed.pname.get(pid) == "ClassNameForDebug" and val.type == 7:
                if doc.strings[val.value] == src_name:
                    unit = o
                    break
        if unit:
            break
    if unit is None:
        raise SystemExit("not found: " + src_name)
    nid, remap = clone_unit_deep(cont, doc, ed, unit.id, new_name, depth)
    print("clone #%d, copied %d objects" % (nid, len(remap)))
    open(dst, "wb").write(cont.to_bytes())
    d2 = ndf_build.parse(cont)
    print("objects %d -> %d" % (len(doc.objects), len(d2.objects)))
    for pid, val in d2.objects[nid].props:
        if ed.pname.get(pid) == "ClassNameForDebug":
            print("clone name:", d2.strings[val.value])


if __name__ == "__main__":
    main()
