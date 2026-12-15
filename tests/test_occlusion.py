import os
import sys

import numpy as np
import trimesh

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "pipeline"))
from anatomo_models.glb import read_glb  # noqa: E402
from anatomo_models.model import build  # noqa: E402
from anatomo_models.occlusion import occlusion  # noqa: E402


def merged(meshes):
    pos, nrm, idx, ranges, n = [], [], [], [], 0
    for m in meshes:
        pos.append(m.vertices / 1000); nrm.append(m.vertex_normals); idx.append(m.faces + n)
        ranges.append((n, len(m.vertices))); n += len(m.vertices)
    return np.concatenate(pos), np.concatenate(nrm), np.concatenate(idx), ranges


def facing_boxes():
    """Two 40 mm slabs, 4 mm apart: the faces that look at each other are enclosed by the other slab."""
    a = trimesh.creation.box(extents=(40, 40, 10)); a = a.subdivide().subdivide()
    b = a.copy(); b.apply_translation((0, 0, 14))
    return [a, b]


def test_isolated_convex_shape_is_open():
    pos, nrm, idx, ranges = merged([trimesh.creation.icosphere(subdivisions=3, radius=10)])
    for system in ("organes", "muscles", "os"):
        ao = occlusion(system, pos, nrm, idx, ranges)
        assert ao.shape == (len(pos),) and ao.min() > 0.99


def test_organs_shade_each_other_muscles_do_not():
    pos, nrm, idx, ranges = merged(facing_boxes())
    inner = (np.abs(pos[:, 2] - 0.005) < 1e-6) & (np.abs(pos[:, :2]).max(1) < 0.01)  # top face of the lower slab, centre
    assert inner.sum() > 0
    organs = occlusion("organes", pos, nrm, idx, ranges)
    assert organs[inner].max() < 0.4
    # Each muscle or bone shades only itself: a hidden neighbour must not leave a stain.
    muscles = occlusion("muscles", pos, nrm, idx, ranges)
    assert muscles[inner].min() > 0.99


def test_deterministic():
    pos, nrm, idx, ranges = merged(facing_boxes())
    assert np.array_equal(occlusion("organes", pos, nrm, idx, ranges), occlusion("organes", pos, nrm, idx, ranges))


def test_glb_carries_ao(tmp_path):
    a, b = facing_boxes()
    items = [dict(id="FMA1", en="a", fr="A", system="organes", mesh=a, source="t"),
             dict(id="FMA2", en="b", fr="B", system="organes", mesh=b, source="t"),
             dict(id="FMA3", en="c", fr="C", system="arteres", mesh=trimesh.creation.icosphere(radius=5), source="t")]
    build(items, str(tmp_path / "x.glb"), str(tmp_path / "x.json"), "x", "0.0.0", [])
    gltf, nodes = read_glb(str(tmp_path / "x.glb"))
    ao = nodes["organes"]["_AO"]
    assert ao.dtype == np.float32 and 0 <= ao.min() < 0.4 and ao.max() == 1
    assert "_AO" not in nodes["arteres"]
    mesh = next(m for m in gltf["meshes"] if m["name"] == "organes")
    acc = gltf["accessors"][mesh["primitives"][0]["attributes"]["_AO"]]
    assert acc["componentType"] == 5121 and acc["normalized"] and gltf["bufferViews"][acc["bufferView"]]["byteStride"] == 4
