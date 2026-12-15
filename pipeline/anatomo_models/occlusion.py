"""Ambient occlusion per vertex, baked for the app's lighting: the share of the sky each vertex sees.

The app lights its meshes with a few lights and no shadows; without occlusion, the sulci of the brain, the folds
of the heart or the recess between the bulb and its muscles read as flat. For each vertex, 32 rays leave the
surface over the hemisphere of its normal (cosine-weighted, the same golden-angle spiral for every vertex,
turned by a random angle around the normal from a fixed seed: the result is deterministic). A ray that hits
the occluding surface at distance d blocks 1 - d / reach of its share, so a far wall darkens less than a near
one and the shading stays local; 1 means fully open, 0 fully enclosed.

Occluders are chosen so that what the app shows alone keeps a correct shading:

- organs: the whole system (the gyri shade the sulci between them, the atria and the great vessels the base
  of the heart). Organs are shown together, by organ or by view, and the coarse meshes leave little else.
- bones and muscles: each structure alone, because the app shows a deep muscle or a bone without the ones
  that cover it; a shading from a hidden neighbour would read as a dirty stain.
- the other systems (vessels, nerves, skin) are thin tubes or an envelope: no attribute.

Embree (embreex, requirements.txt) does the ray casting: the pure-Python ray test would take hours.
"""
import numpy as np
import trimesh
from trimesh.ray.ray_pyembree import RayMeshIntersector

RAYS = 32
# Distance (m) beyond which a hit no longer occludes: a sulcus is a few millimetres deep, a muscle groove one to two
# centimetres wide.
REACH = {"organes": 0.025, "muscles": 0.02, "os": 0.02}
WHOLE_SYSTEM = {"organes"}
OFFSET = 2e-4  # m: rays start this far above the surface, past the facets of the vertex itself
SEED = 1


def _directions():
    """Cosine-weighted unit directions around +Z (golden-angle spiral)."""
    u = (np.arange(RAYS) + 0.5) / RAYS
    phi = np.arange(RAYS) * 2.399963229728653
    r = np.sqrt(u)
    return np.stack([r * np.cos(phi), r * np.sin(phi), np.sqrt(1 - u)], 1)


def occlusion(system, positions, normals, indices, ranges):
    """Openness in [0, 1] per vertex of a system's merged mesh (glTF frame, m).

    ranges: (first vertex, vertex count) of each structure, in order; triangles never span two structures."""
    pos = np.asarray(positions, np.float64)
    nrm = np.asarray(normals, np.float64)
    nrm = nrm / (np.linalg.norm(nrm, axis=1, keepdims=True) + 1e-12)
    idx = np.asarray(indices).reshape(-1, 3)
    # Tangent frame of each vertex, turned by a random angle so that neighbours sample different directions.
    a = np.where(np.abs(nrm[:, :1]) < 0.9, [[1.0, 0.0, 0.0]], [[0.0, 1.0, 0.0]])
    t1 = np.cross(nrm, a)
    t1 /= np.linalg.norm(t1, axis=1, keepdims=True)
    t2 = np.cross(nrm, t1)
    ang = np.random.default_rng(SEED).uniform(0, 2 * np.pi, len(pos))
    c, s = np.cos(ang)[:, None], np.sin(ang)[:, None]
    u, v = t1 * c + t2 * s, t2 * c - t1 * s
    base = _directions()
    reach = REACH[system]

    owner = np.empty(len(pos), np.int64)
    for k, (first, count) in enumerate(ranges):
        owner[first:first + count] = k
    if system in WHOLE_SYSTEM:
        groups = [(np.arange(len(pos)), idx)]
    else:
        tri_owner = owner[idx[:, 0]]
        order = np.argsort(tri_owner, kind="stable")
        bounds = np.searchsorted(tri_owner[order], np.arange(len(ranges) + 1))
        groups = [(np.arange(first, first + count), idx[order[bounds[k]:bounds[k + 1]]])
                  for k, (first, count) in enumerate(ranges)]

    blocked = np.zeros(len(pos))
    for verts, tris in groups:
        if len(tris) == 0 or len(verts) == 0:
            continue
        caster = RayMeshIntersector(trimesh.Trimesh(pos, tris, process=False))
        origins = pos[verts] + nrm[verts] * OFFSET
        for d in base:
            dirs = u[verts] * d[0] + v[verts] * d[1] + nrm[verts] * d[2]
            locs, ray, _ = caster.intersects_location(origins, dirs, multiple_hits=False)
            if len(ray):
                dist = np.linalg.norm(locs - origins[ray], axis=1)
                np.add.at(blocked, verts[ray], np.clip(1 - dist / reach, 0, 1))
    return np.clip(1 - blocked / RAYS, 0, 1)
