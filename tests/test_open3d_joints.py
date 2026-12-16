"""Joint structures of the Open3DModel (ligaments, menisci, capsules, labra, discs): tables and sides."""
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, os.path.join(ROOT, "pipeline"))
from anatomo_models import open3d, open3d_full_body as fb, open3d_joints as J, open3d_lower  # noqa: E402
from anatomo_models.overrides import SYSTEM_OVERRIDES  # noqa: E402

TABLES = (J.UPPER, J.LOWER)


def test_tables_have_fma_ids_and_names():
    for table in TABLES:
        concepts = fb.concepts(table)  # asserts that objects sharing a concept agree on its names
        assert len({fr for _, fr, _ in concepts.values()}) == len(concepts)
        for fid, (en, fr, _) in concepts.items():
            assert re.fullmatch(r"FMA\d+", fid), fid
            assert en == en.lower() and fr.strip() and not fr[0].islower(), fid
            assert not re.search(r"\b(droite?|gauche)\b", fr), fid  # no side in French names (docs/NOMS.md)
            assert (fid in J.MEDIAN) != bool(re.search(r"\bright\b", en)), fid


def test_key_structures_of_knee_and_shoulder():
    lower, upper = fb.concepts(J.LOWER), fb.concepts(J.UPPER)
    for fid, fr in [("FMA44615", "Ligament croisé antérieur"), ("FMA44618", "Ligament croisé postérieur"),
                    ("FMA44622", "Ménisque médial"), ("FMA44632", "Ménisque latéral"),
                    ("FMA44601", "Ligament collatéral tibial"), ("FMA44609", "Ligament collatéral fibulaire"),
                    ("FMA43610", "Capsule de l'articulation du genou"), ("FMA43528", "Labrum acétabulaire")]:
        assert lower[fid][1] == fr
    for fid, fr in [("FMA23291", "Labrum glénoïdal"), ("FMA34945", "Capsule de l'articulation gléno-humérale"),
                    ("FMA35439", "Ligament gléno-huméral supérieur"), ("FMA34952", "Ligament coraco-huméral")]:
        assert upper[fid][1] == fr
    assert len(lower["FMA44622"][2]) == 3  # the meniscus and its two horns are one structure


def test_sides_are_consistent():
    rights = {fid for t in TABLES for fid in fb.concepts(t)} - J.MEDIAN
    assert set(J.LEFT) | J.SIDED == rights and not set(J.LEFT) & J.SIDED
    assert J.MEDIAN <= {fid for t in TABLES for fid in fb.concepts(t)}
    assert len(set(J.LEFT.values())) == len(J.LEFT) and not set(J.LEFT.values()) & rights
    for t in TABLES:
        for fid, (en, _, _) in fb.concepts(t).items():
            if fid in J.MEDIAN:
                continue
            (rid, ren), (lid, len_) = fb.sided(fid, en, "right"), fb.sided(fid, en, "left")
            assert (rid, ren) == (fid, en) and len_ == re.sub(r"\bright\b", "left", en)
            assert lid == (f"{fid}-L" if fid in J.SIDED else J.LEFT[fid])


def test_no_clash_with_nerves_bodyparts3d_or_other_sources():
    fr = json.load(open(os.path.join(ROOT, "data", "fr_names.json"), encoding="utf-8"))
    ids = {fid for t in TABLES for fid in fb.concepts(t)} | set(J.LEFT.values())
    ids |= {f"{fid}-L" for fid in J.SIDED}
    nerves = set(open3d.concepts()) | set(fb.concepts(open3d_lower.NERVES)) | set(fb.LEFT.values())
    assert not ids & set(fr) and not ids & nerves
    # BodyParts3D ligaments of the same joints go to the same mesh.
    for fid in ("FMA23707", "FMA23708", "FMA35192", "FMA35193", "FMA44249", "FMA44250"):
        assert SYSTEM_OVERRIDES[fid][0] == J.SYSTEM


def test_whitelist_leaves_out_tendon_apparatus_and_duplicates():
    objs = set(J.UPPER) | set(J.LOWER)
    assert not {o for o in objs if re.search(r"bursa|Art_cart|cartilage_of|Synovial|fat_pad|Annular_ligaments?[_(]|Cruciform", o, re.I)}
    assert not objs & {"Quadriceps_common_tendon_and_patellar_ligament", "Collateral_ligaments_of_metacarpal_joints.r",
                       "Interosseous_membrane_of_forearm.r", "Interosseous_membrane_of_leg.r", "Long_plantar_ligament.r",
                       "Flexor_retinaculum", "Anterior_ligament_of_fibular_head.r", "Posterior_ligament_of_fibular_head.r",
                       "Coracoclavicular_ligament.r", "Bifurcatum_ligament"}
    # A whole is not drawn over its parts: one selectable structure per place.
    ids = {f for f, _, _ in list(J.UPPER.values()) + list(J.LOWER.values())}
    assert {"FMA26032", "FMA26034", "FMA44237", "FMA44235"} <= ids and not ids & {"FMA26036", "FMA44223"}
    assert not objs & set(open3d.NERVES) and not objs & set(open3d_lower.NERVES)
