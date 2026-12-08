"""Batch 07 Part B — Kỹ Sư Kim Tự Tháp Thái Dương & Ảo Ảnh Cát Vàng:
Armors, Exoskeletons, Solar Wings & Desert Equipment (66 Unique Items · 66 Recipes · 12 Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 unique crafting recipes using only existing GameData items & 8 Batch 07 Part C materials
  - `armor_sets`: 12 registered 3-piece set bonuses for `data/armor_sets_registry.json`
"""
from __future__ import annotations

import math
from typing import Any, Callable

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_HARLEQUIN,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4 = 1, 2, 3, 4


# ==============================================================================
# 12 BESPOKE HIGH-CONTRAST SOLAR PYRAMID & DESERT MIRAGE HELM SCULPTORS
# (ZERO DARK-ON-DARK HOODS · 100% DISTINCT EGYPTIAN & TECH SILHOUETTES)
# ==============================================================================

def _sculpt_solar_pyramid_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stepped golden Pyramidion engineer dome crowned by a bold stepped pyramid cap & cyan visor."""
    sc.sculpt_capsule((0.0, 6.4, 0.0), (0.0, 9.2, 0.0), 8.6, 7.8, M4, 1, flat_caps=True, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((0.0, 13.6, 0.0), (8.4, 7.0, 8.2), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Bold wide stepped golden Pyramidion roof tiers crowning the helm!
    sc.add_beveled_box((0.0, 19.2, 0.0), (14.4, 2.8, 12.0), 0.65, M2, 3, top_scale=0.80)
    sc.add_beveled_box((0.0, 22.0, 0.0), (10.2, 2.6, 8.8), 0.55, M1, 4, top_scale=0.70)
    sc.add_crystal_prism((0.0, 23.0, 0.0), (0.0, 1.0, 0.0), 5.8, 3.4, M3, 5, n_sides=4, tip_frac=0.68)
    # Wide rectangular brass-framed cyan prism visor & twin side solar collector ear plates
    sc.add_beveled_box((0.0, 13.6, 6.8), (11.6, 4.4, 3.0), 0.7, M2, 6)
    sc.sculpt_capsule((-4.4, 13.6, 8.3), (4.4, 13.6, 8.3), 1.5, 1.5, M3, 7)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 9.2, 13.4, 0.0), (2.4, 7.6, 5.8), 0.55, M2, 8)
        sc.sculpt_ellipsoid((sx * 10.2, 13.4, 0.4), (1.2, 2.3, 2.1), M3, 9)


def _sculpt_mirage_prism_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Desert Mirage Prism-Engineer helm with flared sun-shroud, tall prism fin & twin mirror dishes."""
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (8.2, 7.2, 8.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 6.4, 0.0), (0.0, 9.0, 0.0), 8.2, 7.8, M4, 2, flat_caps=True)
    # Wide flared desert sun-visor brim arching forward over brow
    sc.add_ring_torus((0.0, 16.4, 1.4), 8.8, 1.4, M2, 3, rot_mat=rot_x(78.0), n_seg=18, n_sides=6)
    # Curved luminous cyan refraction visor band
    vis = [(-6.4, 13.2, 4.8), (-3.2, 13.4, 7.8), (0.0, 13.6, 8.6), (3.2, 13.4, 7.8), (6.4, 13.2, 4.8)]
    sc.add_spline_tube(vis, [1.35, 1.95, 2.15, 1.95, 1.35], [1.15, 1.45, 1.55, 1.45, 1.15], M3, 4, n_rings=16, n_sides=8)
    # Towering faceted triangular solar-mirage prism crest sweeping boldly upward & back!
    sc.add_crystal_prism((0.0, 18.2, 3.2), (0.0, 0.90, -0.44), 11.4, 3.3, M3, 5, n_sides=3, tip_frac=0.46)
    sc.add_beveled_box((0.0, 19.2, 2.2), (3.8, 4.6, 6.6), 0.55, M2, 6, rot_mat=rot_x(-22.0))
    # Twin prominent angled octagonal golden mirror-dish focusers flanking ears
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 9.2, 13.2, 0.4), 3.9, 1.05, M2, 7, rot_mat=rot_y(84.0), n_seg=8, n_sides=6)
        sc.add_faceted_gem((sx * 9.6, 13.2, 0.6), (1.5, 2.7, 2.7), M3, 8, n_sides=6)


def _sculpt_clockwork_scarab_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Mechanical Scarab Engineer helm: curved beetle horn, brass goggles & mandible guards."""
    sc.sculpt_ellipsoid((0.0, 13.4, -0.2), (8.4, 8.4, 8.6), M1, 1, relief=RELIEF_CHITIN)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 8.6, 0.0), 7.4, 8.0, M4, 2, flat_caps=True)
    # Sweeping ribbed golden-bronze rhinoceros scarab horn arching boldly forward-upward!
    horn = [(0.0, 17.8, 5.4), (0.0, 21.8, 9.2), (0.0, 26.8, 6.2), (0.0, 28.0, 2.2)]
    sc.add_spline_tube(horn, [2.4, 2.1, 1.45, 0.78], [2.1, 1.85, 1.3, 0.7], M2, 3, n_rings=16, n_sides=8)
    # Twin oversized brass compound-eye solar goggles with bright glowing amber-gold lenses
    for gx in (-3.6, 3.6):
        sc.add_ring_torus((gx, 13.8, 7.2), 2.9, 1.0, M2, 4, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((gx, 13.8, 7.8), (2.3, 2.3, 1.65), M3, 5)
    # Twin curved serrated scarab mandible cheek guards + ridged elytra crown seam
    for sx in (-1.0, 1.0):
        mand = [(sx * 7.2, 11.2, 2.8), (sx * 9.8, 10.4, 6.6), (sx * 5.8, 9.0, 9.2)]
        sc.add_spline_tube(mand, [1.85, 1.6, 0.85], [1.5, 1.3, 0.7], M2, 6, n_rings=12, n_sides=8)
    sc.sculpt_capsule((0.0, 18.8, 4.6), (0.0, 21.6, -5.8), 1.45, 1.2, M2, 7)


def _sculpt_khopesh_pharaoh_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Iconic Pharaoh Nemes striped headdress great-helm with wide flared lappets & cobra Uraeus."""
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (8.2, 8.6, 8.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Broad horizontal royal Nemes headdress brow crown + flared striped side lappets draping down!
    sc.add_beveled_box((0.0, 18.4, 0.6), (17.2, 4.8, 9.6), 1.3, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-1.0, 1.0):
        lappet = [
            (sx * 7.4, 19.6, 0.4),
            (sx * 10.8, 14.8, 1.4),
            (sx * 9.8, 8.6, 2.2),
            (sx * 7.2, 4.4, 2.4),
        ]
        sc.add_spline_tube(lappet, [2.8, 3.2, 2.9, 2.2], [2.0, 2.3, 2.1, 1.5], M2, 3, n_rings=16, n_sides=8)
        for ry in (8.6, 12.6, 16.4):
            sc.sculpt_capsule((sx * 8.2, ry, 3.6), (sx * 11.4, ry, 1.2), 0.78, 0.78, M1, 4)
    # Coiled golden royal cobra Uraeus hood rising proudly at center brow + glowing fiery visor!
    cobra = [(0.0, 18.2, 5.8), (0.0, 23.0, 7.6), (0.0, 26.2, 5.4), (0.0, 24.4, 8.0)]
    sc.add_spline_tube(cobra, [1.85, 2.4, 1.7, 1.05], [1.4, 1.65, 1.2, 0.8], M1, 5, n_rings=14, n_sides=8)
    sc.sculpt_capsule((-5.0, 13.4, 7.6), (5.0, 13.4, 7.6), 1.5, 1.5, M3, 6)
    sc.add_faceted_gem((0.0, 22.4, 8.2), (2.2, 2.6, 1.6), M3, 7, n_sides=6)


def _sculpt_falcon_dune_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horus Falcon-Beak desert ranger mask with hooked bronze beak, swept plumes & amber eyes."""
    sc.sculpt_ellipsoid((0.0, 13.4, -0.6), (8.0, 8.4, 8.4), M1, 1, relief=RELIEF_FEATHER_BARBS)
    sc.sculpt_capsule((0.0, 5.6, -0.4), (0.0, 8.6, -0.4), 7.2, 7.8, M4, 2, flat_caps=True)
    # Bold fiercely hooked bronze-copper Horus falcon beak projecting forward & curving down!
    beak = [(0.0, 14.8, 6.2), (0.0, 13.6, 10.4), (0.0, 9.6, 12.0)]
    sc.add_spline_tube(beak, [3.1, 2.3, 0.9], [2.7, 2.0, 0.8], M2, 3, n_rings=14, n_sides=8)
    # Glowing solar-gold hooded falcon eyes + arched brow ridges
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid((sx * 3.8, 15.2, 6.6), (2.2, 1.5, 1.6), M3, 4)
        sc.sculpt_capsule((sx * 1.4, 16.8, 7.2), (sx * 6.4, 17.8, 4.4), 1.15, 1.0, M2, 5)
        # Swept twin feathered desert-falcon ear plumes arching backward-upward
        plume = [(sx * 6.4, 16.6, 1.0), (sx * 10.6, 21.0, -2.6), (sx * 9.2, 25.4, -6.4)]
        sc.add_spline_tube(plume, [2.2, 2.0, 0.95], [1.3, 1.15, 0.6], M2, 6, n_rings=14, n_sides=8, relief=RELIEF_FEATHER_BARBS)
    sc.add_crystal_prism((0.0, 19.6, 2.6), (0.0, 0.78, -0.62), 7.6, 2.2, M1, 7, n_sides=4)


def _sculpt_helios_hierophant_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """High ivory Sun-Hierophant mitre crowned by sweeping golden lyre-horns cradling a radiant sun-disk."""
    sc.sculpt_ellipsoid((0.0, 12.6, 0.0), (7.8, 8.0, 7.8), M1, 1, relief=RELIEF_BROCADE)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 8.2, 0.0), 7.0, 7.6, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 16.6, 0.4), 7.8, 1.35, M2, 3, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((-4.6, 12.6, 7.4), (4.6, 12.6, 7.4), 1.3, 1.3, M3, 4)
    # Iconic Hathor/Ra lyre-shaped sweeping solar-gold horns framing a huge glowing cyan sun-disk!
    for sx in (-1.0, 1.0):
        horn = [
            (sx * 3.2, 17.6, 1.2),
            (sx * 9.6, 19.4, 0.8),
            (sx * 10.4, 24.4, 0.4),
            (sx * 6.8, 27.4, 0.2),
        ]
        sc.add_spline_tube(horn, [1.8, 1.95, 1.55, 0.85], [1.65, 1.75, 1.4, 0.75], M2, 5, n_rings=16, n_sides=8)
    # Giant radiant faceted solar-prism sun-disk levitating cleanly between the lyre horns!
    sc.add_ring_torus((0.0, 22.8, 0.8), 4.6, 1.0, M2, 6, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 22.8, 1.0), (3.8, 3.8, 2.2), M3, 7)


def _sculpt_anubis_automaton_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Mechanical Anubis Jackal Mask: tall twin upright golden-rimmed ears, armored snout & violet eyes."""
    sc.sculpt_ellipsoid((0.0, 12.4, -0.4), (7.8, 7.8, 8.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.2, -0.2), (0.0, 8.2, -0.2), 7.2, 7.8, M4, 2, flat_caps=True)
    # Elongated angular armored jackal snout projecting proudly forward with golden nose bridge!
    sc.add_beveled_box((0.0, 11.4, 7.4), (6.0, 4.8, 7.6), 0.9, M1, 3, top_scale=0.78)
    sc.sculpt_capsule((0.0, 13.6, 5.4), (0.0, 12.8, 11.2), 1.25, 1.05, M2, 4)
    # Hypnotic glowing violet mechanical Anubis eyes
    for sx in (-1.0, 1.0):
        sc.sculpt_ellipsoid((sx * 3.6, 14.4, 6.2), (2.1, 1.35, 1.6), M3, 5)
        # Unmistakable TALL twin upright pointed Anubis jackal ears edged in radiant gold!
        sc.add_crystal_prism((sx * 4.4, 17.6, -0.4), (sx * 0.14, 0.99, 0.02), 11.2, 2.55, M1, 6, n_sides=4, tip_frac=0.55)
        sc.sculpt_capsule((sx * 4.4, 17.6, 1.4), (sx * 5.6, 26.8, 0.6), 0.95, 0.55, M2, 7)
    sc.add_faceted_gem((0.0, 17.4, 5.4), (2.2, 2.8, 1.6), M3, 8, n_sides=6)


def _sculpt_scorpion_mirage_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Desert Scorpion Nomad Cowl topped by an arched segmented brass scorpion-tail stinger crest."""
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (8.2, 8.2, 8.2), M1, 1, relief=RELIEF_CHITIN)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 8.4, 0.0), 7.4, 8.0, M4, 2, flat_caps=True)
    # Wrapped layered desert turban cloth bands around brow & cheek scarf
    sc.add_ring_torus((0.0, 16.4, 0.4), 8.2, 1.65, M1, 3, rot_mat=rot_x(82.0) @ rot_z(8.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 9.6, 1.6), 7.2, 1.5, M4, 4, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Dramatic segmented brass scorpion tail arching from back crown forward over the brow!
    tail = [
        (0.0, 17.2, -5.6),
        (0.0, 23.6, -4.6),
        (0.0, 26.8, 1.2),
        (0.0, 23.4, 7.2),
        (0.0, 19.6, 9.8),
    ]
    sc.add_spline_tube(tail, [2.2, 2.05, 1.8, 1.45, 0.95], [1.9, 1.8, 1.6, 1.3, 0.85], M2, 5, n_rings=18, n_sides=8)
    # Glowing emerald-lime venom stinger barb at the arched tail tip + glowing assassin slit eyes!
    sc.add_crystal_prism((0.0, 19.8, 9.4), (0.0, -0.78, 0.62), 4.2, 1.55, M3, 6, n_sides=4)
    for ex in (-2.8, 2.8):
        sc.sculpt_ellipsoid((ex, 13.4, 7.6), (1.9, 1.15, 1.4), M3, 7)


def _sculpt_sphinx_sunshield_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Majestic Royal Sphinx Lion-Mane Paladin great-helm with sunburst collar & Pharaoh beard guard."""
    sc.sculpt_ellipsoid((0.0, 13.6, 0.0), (8.2, 8.6, 8.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Ceremonial braided golden Pharaoh chin-beard guard descending proudly from lower jaw!
    sc.sculpt_capsule((0.0, 3.6, 5.2), (0.0, 8.4, 6.2), 1.9, 2.4, M2, 2, flat_caps=True)
    # Broad sculpted solar lion-mane sunburst halo rays radiating around the crown & cheeks!
    for ri in range(7):
        ang = (ri - 3) * 0.42
        ray_len = 8.4 if ri == 3 else (7.6 if abs(ri - 3) == 1 else 6.8)
        mat_r = M2 if ri % 2 == 0 else M1
        sc.add_crystal_prism(
            (math.sin(ang) * 7.0, 15.6 + math.cos(ang) * 4.4, -0.6),
            (math.sin(ang) * 0.85, math.cos(ang) * 0.78, -0.15),
            ray_len, 2.1, mat_r, 3 + ri, n_sides=4,
        )
    # Radiant golden T-visor + central forehead sun-crest gem
    sc.sculpt_capsule((-5.0, 13.8, 7.8), (5.0, 13.8, 7.8), 1.45, 1.45, M3, 10)
    sc.sculpt_capsule((0.0, 9.6, 7.9), (0.0, 14.2, 7.9), 1.25, 1.25, M3, 11)
    sc.add_faceted_gem((0.0, 18.2, 7.2), (2.5, 2.8, 1.8), M3, 12, n_sides=8)


def _sculpt_sistrum_oasis_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cleopatra Rose-Gold Oasis Diadem crowned with a flared triple Nile lotus crest & ear chimes."""
    sc.sculpt_ellipsoid((0.0, 12.6, 0.0), (8.0, 8.0, 7.8), M2, 1, relief=RELIEF_HARLEQUIN)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 8.2, 0.0), 7.0, 7.6, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 16.6, 0.4), 8.0, 1.4, M1, 3, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((-4.6, 12.6, 7.4), (4.6, 12.6, 7.4), 1.3, 1.3, M3, 4)
    # Flared 3-petal sculptural Nile Lotus blossom crown rising boldly above the brow!
    sc.add_crystal_prism((0.0, 17.6, 3.4), (0.0, 0.96, 0.24), 9.4, 2.7, M1, 5, n_sides=6)
    for sx in (-1.0, 1.0):
        petal = [(sx * 2.2, 17.6, 2.6), (sx * 7.6, 21.2, 2.0), (sx * 10.0, 25.4, 0.8)]
        sc.add_spline_tube(petal, [2.1, 2.2, 0.95], [1.4, 1.45, 0.65], M1, 6, n_rings=14, n_sides=8)
        # Hanging oasis temple sistrum chime hoops on both ears
        sc.add_ring_torus((sx * 8.2, 11.4, 1.2), 2.8, 0.95, M4, 7, rot_mat=rot_y(78.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 8.4, 8.4, 1.4), (1.45, 1.45, 1.45), M3, 8)
    sc.add_faceted_gem((0.0, 19.6, 5.6), (2.7, 3.2, 1.9), M3, 9, n_sides=8)


def _sculpt_embalmer_canopic_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bandaged ivory-olive Embalmer Apothecary mask with brass incense snout & emerald goggles."""
    sc.sculpt_ellipsoid((0.0, 13.2, 0.0), (8.0, 8.4, 8.0), M1, 1, relief=RELIEF_BONE_VEIN)
    # Crossed ivory-linen embalmer wrappings ringing the dome
    for ry, tilt in ((17.4, 10.0), (14.4, -8.0), (8.6, 6.0)):
        sc.add_ring_torus((0.0, ry, 0.0), 8.0, 1.15, M4, 2, rot_mat=rot_x(86.0) @ rot_z(tilt), n_seg=18, n_sides=6)
    # Twin glowing emerald-lime alchemy goggle lenses + protruding brass incense-filter respirator snout!
    for gx in (-3.4, 3.4):
        sc.add_ring_torus((gx, 14.4, 6.9), 2.65, 0.92, M2, 3, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((gx, 14.4, 7.5), (2.05, 2.05, 1.5), M3, 4)
    sc.sculpt_capsule((0.0, 10.6, 6.2), (0.0, 8.8, 11.6), 2.8, 3.3, M2, 5, flat_caps=True)
    sc.add_ring_torus((0.0, 8.8, 11.6), 3.3, 0.9, M1, 6, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 8.8, 12.2), (2.1, 2.1, 1.4), M3, 7)
    # Sculpted miniature brass canopic stopper finial crowning the top!
    sc.sculpt_capsule((0.0, 21.0, 0.0), (0.0, 25.4, 0.0), 3.2, 2.0, M2, 8, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 26.2, 0.0), (2.3, 2.3, 2.3), M3, 9)


def _sculpt_sundial_obelisk_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Celestial lapis-blue Sundial Chronomancer helm with tall angled golden gnomon fin & horizon arc."""
    sc.sculpt_ellipsoid((0.0, 12.6, 0.0), (8.2, 7.0, 8.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 6.4, 0.0), (0.0, 9.0, 0.0), 8.0, 7.6, M4, 2, flat_caps=True)
    sc.sculpt_capsule((-4.8, 12.6, 7.6), (4.8, 12.6, 7.6), 1.45, 1.45, M3, 3)
    # Wide tilted golden sundial horizon dial rim sweeping around the brow!
    sc.add_ring_torus((0.0, 17.6, 0.4), 9.4, 1.35, M2, 4, rot_mat=rot_x(64.0) @ rot_z(-14.0), arc_rad=math.pi * 1.55, start_rad=-0.78, n_seg=20, n_sides=6)
    # Towering angular triangular golden sundial gnomon fin slicing sharply upward & forward!
    sc.add_beveled_box((0.0, 22.8, 0.6), (2.4, 11.2, 9.4), 0.5, M2, 5, rot_mat=rot_x(26.0), top_scale=0.22)
    # Floating glowing violet temporal crystal diamond suspended at the gnomon apex
    sc.add_faceted_gem((0.0, 25.2, 5.4), (3.0, 3.8, 2.6), M3, 6, n_sides=6)


# ==============================================================================
# 30 BESPOKE 3D SOLAR PYRAMID, SCARAB & DESERT MIRAGE ACCESSORY & WING SCULPTORS
# (ZERO FLAT CIRCULAR PORTHOLES · ZERO GIMBAL ORBS · ZERO UPRIGHT GOBLETS)
# ==============================================================================

def _sculpt_pyramid_command_ankh(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hanging Egyptian solar Ankh command key suspended on an angled brass chain with blazing core."""
    # Upper-left bail ring + angled gold suspension chain holding the Ankh cleanly
    sc.add_ring_torus((-7.2, 24.2, 0.0), 2.3, 0.85, M2, 1, n_seg=14, n_sides=6)
    chain = [(-5.4, 23.4, 0.0), (-2.4, 22.8, 0.2), (0.4, 22.4, 0.2)]
    sc.add_spline_tube(chain, [1.05, 1.0, 1.05], [0.95, 0.9, 0.95], M2, 2, n_rings=10, n_sides=6)
    # Iconic tear-looped Ankh top ring cradling a luminous cyan-gold prism diamond!
    sc.add_ring_torus((1.4, 19.6, 0.0), 4.6, 1.6, M1, 3, n_seg=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((1.4, 19.6, 1.6), (3.0, 3.6, 2.2), M3, 4, n_sides=6)
    # Bold stepped pyramid crossbar arms + flared lower sandstone-brass obelisk shaft
    sc.add_beveled_box((1.4, 13.6, 0.0), (16.4, 3.6, 3.6), 0.75, M2, 5, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((1.4, 7.6, 0.0), (4.6, 10.6, 3.6), 0.75, M1, 6, top_scale=0.82, relief=RELIEF_VORONOI_BASALT)
    # Flanking sandstone-gold corner studs & lower crystal keystone
    for sx in (-6.6, 9.4):
        sc.add_faceted_gem((sx, 13.6, 1.8), (1.7, 1.7, 1.5), M3, 7, n_sides=4)
    sc.add_crystal_prism((1.4, 3.0, 0.2), (0.0, -1.0, 0.0), 3.6, 2.0, M4, 8, n_sides=4)


def _sculpt_scarab_optic_goggles(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Egyptian Scarab compound-eye solar goggles with beetle-horn brow arch & optic antenna."""
    brow = [(-10.4, 12.4, -2.4), (-6.2, 18.4, 1.0), (0.0, 19.6, 2.2), (6.2, 18.4, 1.0), (10.4, 12.4, -2.4)]
    sc.add_spline_tube(brow, [1.75, 2.1, 2.25, 2.1, 1.75], [1.45, 1.75, 1.9, 1.75, 1.45], M1, 1, n_rings=18, n_sides=8, relief=RELIEF_CHITIN)
    # Sweeping miniature golden scarab horn rising proudly from the nose bridge!
    horn = [(0.0, 18.6, 2.6), (0.0, 23.2, 4.4), (0.0, 25.4, 1.8)]
    sc.add_spline_tube(horn, [1.85, 1.5, 0.85], [1.55, 1.25, 0.72], M2, 2, n_rings=12, n_sides=8)
    # Twin faceted hexagonal brass goggle housings with glowing emerald-gold compound-eye lenses
    for gx, rad in ((-4.6, 4.9), (4.6, 4.5)):
        sc.add_ring_torus((gx, 12.6, 2.4), rad, 1.4, M2, 3, n_seg=6, n_sides=6)
        sc.add_faceted_gem((gx, 12.6, 3.4), (rad * 0.74, rad * 0.74, 2.1), M3, 4, n_sides=6)
    # Side brass temple rangefinder fin + chin guard bar
    sc.sculpt_capsule((8.4, 15.2, -0.4), (10.2, 23.6, 0.4), 1.3, 0.85, M2, 5)
    sc.add_crystal_prism((10.2, 23.6, 0.4), (0.25, 0.96, 0.08), 3.6, 1.4, M3, 6, n_sides=4)
    sc.add_beveled_box((0.0, 6.0, 1.8), (9.6, 3.0, 3.4), 0.75, M4, 7)


def _sculpt_obelisk_capacitor_belt(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy sandstone-and-gold war belt with vertical sculpted obelisk buckle & twin amber capacitors."""
    # Wide unmistakable horizontal sandstone-bronze war-belt strap with upper & lower golden trim rails
    sc.add_beveled_box((0.0, 12.4, -1.2), (22.4, 7.2, 3.8), 0.9, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_capsule((-10.8, 15.8, 0.6), (10.8, 15.8, 0.6), 1.0, 1.0, M2, 7)
    sc.sculpt_capsule((-10.8, 9.0, 0.6), (10.8, 9.0, 0.6), 1.0, 1.0, M2, 8)
    # Twin upright amber solar capacitor cylinders clamped on left & right hip flanks!
    for sx in (-7.8, 7.8):
        sc.sculpt_capsule((sx, 7.8, 1.6), (sx, 17.2, 1.6), 2.45, 2.45, M3, 2, flat_caps=True)
        for ry in (8.8, 12.6, 16.4):
            sc.add_ring_torus((sx, ry, 1.6), 2.75, 0.72, M2, 3, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)
    # Prominent vertical tapered golden Obelisk keystone buckle at center!
    sc.add_beveled_box((0.0, 12.4, 2.0), (6.2, 11.4, 3.4), 0.75, M1, 4, top_scale=0.74, relief=RELIEF_FLUTED_ARMOR)
    sc.add_crystal_prism((0.0, 18.0, 2.2), (0.0, 1.0, 0.0), 5.2, 2.4, M2, 5, n_sides=4, tip_frac=0.58)
    sc.add_faceted_gem((0.0, 12.8, 4.0), (2.4, 4.2, 1.9), M3, 6, n_sides=6)


def _sculpt_golden_scarab_jetpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Golden Scarab Jetpack: hinged curved scarab elytra opening over twin brass solar thrusters."""
    sc.add_beveled_box((0.0, 14.2, 0.0), (7.6, 11.0, 5.0), 1.2, M4, 1, relief=RELIEF_CHITIN)
    sc.add_faceted_gem((0.0, 14.8, 3.2), (2.7, 3.4, 1.9), M3, 2, n_sides=6)
    for sx in (-1.0, 1.0):
        # Twin brass solar-fuel thruster cans beneath the lifted elytra
        sc.sculpt_capsule((sx * 5.2, 8.6, -0.4), (sx * 5.2, 20.6, -0.4), 2.9, 2.7, M2, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (11.2, 17.6):
            sc.add_ring_torus((sx * 5.2, ry, -0.4), 3.2, 0.82, M4, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        # Hinged curved iridescent jade-gold Scarab elytra shells opening boldly outward-upward!
        elytra = [
            (sx * 2.8, 18.6, 0.8),
            (sx * 9.6, 24.4, -0.2),
            (sx * 14.4, 21.8, -0.8),
            (sx * 12.2, 14.6, -0.8),
        ]
        sc.add_spline_tube(elytra, [2.4, 3.2, 2.8, 1.4], [1.4, 1.75, 1.55, 0.9], M1, 5, n_rings=16, n_sides=8, relief=RELIEF_CHITIN)
        # Translucent inner golden scarab flight wing extending beneath elytra
        inner = [(sx * 4.4, 15.6, -0.6), (sx * 11.2, 16.4, -1.2), (sx * 13.8, 12.2, -1.2)]
        sc.add_spline_tube(inner, [2.0, 2.2, 0.95], [1.05, 1.1, 0.55], M3, 6, n_rings=12, n_sides=8)
        # Blazing twin sun-plasma exhaust jet plumes below each thruster!
        sc.add_crystal_prism((sx * 5.2, 8.0, -0.4), (0.0, -1.0, 0.0), 6.2, 2.5, M3, 7, n_sides=6)


def _sculpt_helios_mirror_glider_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Helios Mirror Glider Wings: angular faceted solar-mirror collector sails & cyan prism beams."""
    sc.add_beveled_box((0.0, 14.0, 0.0), (6.8, 10.6, 4.6), 1.1, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.8, 2.8), 3.3, 0.88, M2, 2, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.5), (2.6, 3.0, 1.8), M3, 3, n_sides=6)
    # Sweeping angular bronze-and-gold solar mirror glider arms with glowing faceted prism sails!
    for sx in (-1.0, 1.0):
        # Upper rigid solar-collector spar
        sc.sculpt_capsule((sx * 2.8, 17.0, 0.0), (sx * 14.8, 25.4, -0.8), 1.65, 1.15, M2, 4)
        sc.sculpt_capsule((sx * 2.8, 11.8, 0.0), (sx * 12.6, 14.8, -0.8), 1.45, 0.95, M2, 5)
        # Three tiered faceted reflective mirror-sail panels spanning each wing
        for pi, (px, py, pw, ph, ang, mat_p) in enumerate([
            (6.4, 18.6, 4.6, 8.2, 28.0, M1),
            (10.6, 20.6, 4.6, 9.0, 32.0, M3),
            (13.6, 17.2, 3.8, 7.6, 22.0, M1),
        ]):
            sc.add_beveled_box(
                (sx * px, py, -0.6), (pw, ph, 1.5), 0.35, mat_p, 6 + pi,
                rot_mat=rot_z(sx * ang), relief=RELIEF_FLUTED_ARMOR,
            )
        # Lower trailing radiant cyan prism light-stabilizer fins
        sc.add_crystal_prism((sx * 5.4, 11.2, -0.4), (sx * 0.58, -0.81, 0.0), 6.2, 1.65, M3, 9, n_sides=4)


def _sculpt_mirage_quartz_sextant(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Triangular desert solar sextant: brass A-frame, graduated sandstone limb, prism scope & mirror."""
    apex = (-1.0, 23.2, 0.0)
    left_end = (-10.2, 8.2, 0.0)
    right_end = (9.6, 8.2, 0.0)
    sc.sculpt_ellipsoid(apex, (2.8, 2.8, 2.6), M2, 1)
    sc.add_faceted_gem((-1.0, 23.2, 2.2), (2.3, 2.5, 1.7), M3, 2, n_sides=6)
    sc.sculpt_capsule(apex, left_end, 1.6, 1.6, M2, 3)
    sc.sculpt_capsule(apex, right_end, 1.6, 1.6, M2, 4)
    sc.sculpt_capsule((-6.0, 14.0, -0.4), (5.0, 14.0, -0.4), 1.35, 1.35, M4, 5)
    # Wide sweeping graduated sandstone-gold lower sextant arc
    arc_pts = [(-10.8, 8.6, 0.0), (-6.0, 5.6, 0.0), (-0.4, 4.4, 0.0), (5.4, 5.6, 0.0), (10.0, 8.6, 0.0)]
    sc.add_spline_tube(arc_pts, [2.1, 2.3, 2.4, 2.3, 2.1], [1.5, 1.65, 1.75, 1.65, 1.5], M1, 6, n_rings=20, n_sides=8, relief=RELIEF_VORONOI_BASALT)
    # Index pointer arm & vernier clamp
    sc.sculpt_capsule(apex, (3.8, 5.2, 1.2), 1.25, 1.15, M2, 7)
    sc.add_beveled_box((3.8, 5.2, 1.4), (3.6, 2.6, 2.2), 0.5, M4, 8)
    # Angled optical mirage-quartz sighting barrel crossing the frame + glowing horizon prism!
    sc.sculpt_capsule((-10.2, 15.8, 1.8), (8.2, 19.8, 1.8), 2.15, 2.7, M1, 9, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((6.6, 19.4, 1.8), 2.95, 0.85, M2, 10, rot_mat=rot_y(82.0) @ rot_x(-14.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((8.0, 19.8, 1.8), (0.96, 0.24, 0.10), 4.2, 2.2, M3, 11, n_sides=6)


def _sculpt_solar_capacitor_backpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin copper-and-amber pyramid solar battery cells bridged by arched golden busbars & arc."""
    # Upper arched golden busbar bridge + glowing central solar plasma discharge crystal
    arch = [(-6.0, 18.0, 0.0), (-3.6, 21.8, 0.0), (0.0, 22.8, 0.0), (3.6, 21.8, 0.0), (6.0, 18.0, 0.0)]
    sc.add_spline_tube(arch, [1.7, 1.85, 2.0, 1.85, 1.7], [1.5, 1.65, 1.8, 1.65, 1.5], M2, 1, n_rings=16, n_sides=8)
    sc.add_crystal_prism((0.0, 22.8, 0.0), (0.0, 1.0, 0.0), 4.4, 1.9, M3, 2, n_sides=4)
    # Twin vertical stepped amber-glass solar capacitor cells banded in copper rings
    for idx, sx in enumerate((-5.8, 5.8)):
        sc.sculpt_capsule((sx, 6.2, 0.0), (sx, 17.8, 0.0), 3.35, 3.2, M1, 3 + idx, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (7.8, 12.2, 16.6):
            sc.add_ring_torus((sx, ry, 0.0), 3.65, 0.88, M4, 5, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Lower stepped sandstone manifold base + central glowing amber sun-capacitor core
    sc.add_beveled_box((0.0, 4.8, 0.0), (15.6, 3.4, 5.6), 0.8, M4, 6, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 12.2, 1.4), 3.6, 1.0, M2, 7, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 12.2, 2.4), (2.9, 3.6, 2.1), M3, 8, n_sides=6)


def _sculpt_sandstone_drill_gauntlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy bronze-and-sandstone excavation gauntlet with curved scarab claws & spinning drill cone."""
    sc.sculpt_capsule((-1.6, 3.8, 0.0), (-0.6, 12.2, 0.0), 5.4, 4.9, M1, 1, flat_caps=True, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((-1.4, 5.4, 0.0), 5.8, 1.15, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-0.8, 11.8, 0.0), 5.3, 1.05, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((0.2, 15.8, 0.4), (10.2, 6.4, 6.4), 1.3, M4, 4, rot_mat=rot_z(-5.0))
    for sx in (-1.0, 1.0):
        jaw = [(sx * 4.0, 18.6, 0.6), (sx * 7.4, 22.8, 0.8), (sx * 4.0, 26.0, 0.8)]
        sc.add_spline_tube(jaw, [2.05, 1.7, 0.8], [1.65, 1.35, 0.65], M2, 5, n_rings=12, n_sides=8)
    # Central glowing golden-amber faceted excavation crystal drill cone!
    sc.add_crystal_prism((0.4, 18.4, 0.6), (0.04, 0.99, 0.04), 7.8, 2.75, M3, 6, n_sides=6, tip_frac=0.55)
    sc.add_faceted_gem((-1.0, 8.8, 4.7), (2.7, 3.2, 1.7), M3, 7, n_sides=6)


def _sculpt_dune_piston_boots(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Weighted bronze-and-sandstone desert boot with rear amber hydraulic piston & spiked sole."""
    sc.sculpt_capsule((0.8, 6.8, 0.0), (0.4, 21.4, 0.0), 4.1, 4.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((4.8, 6.6, 0.0), (7.6, 3.8, 4.8), M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Chunky sandstone-iron traction sole with glowing amber dune-glide strip & cleats
    sc.add_beveled_box((4.4, 3.4, 0.0), (14.2, 3.0, 8.2), 0.7, M4, 3)
    sc.sculpt_capsule((-1.8, 4.2, 4.1), (10.4, 4.2, 4.1), 1.05, 1.05, M3, 4)
    sc.add_ring_torus((0.4, 20.4, 0.0), 5.0, 1.35, M2, 5, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Rear brass hydraulic sand-shock piston & glowing amber energy cylinder
    sc.sculpt_capsule((-4.8, 9.4, 0.0), (-4.8, 18.2, 0.0), 2.35, 2.15, M2, 6, flat_caps=True)
    sc.sculpt_ellipsoid((-4.8, 13.8, 2.2), (1.9, 2.5, 1.7), M3, 7)


def _sculpt_scarab_wing_sandals(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gilded desert combat sandal fitted with swept iridescent turquoise-gold scarab ankle wings."""
    # Strapped Egyptian golden sandal sole & open ankle shin-guard
    sc.add_beveled_box((4.2, 4.2, 0.0), (13.8, 2.8, 7.2), 0.7, M2, 1)
    sc.sculpt_ellipsoid((5.4, 6.6, 0.0), (6.8, 3.2, 4.2), M4, 2)
    sc.sculpt_capsule((1.8, 6.6, 0.0), (2.0, 20.8, 0.0), 3.6, 4.0, M1, 3, flat_caps=True, relief=RELIEF_CHITIN)
    for ry in (10.6, 15.2, 19.8):
        sc.add_ring_torus((2.0, ry, 0.0), 4.4, 1.0, M2, 4, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Sweeping curved scarab flight-wings fanning boldly backward-upward from the heel!
    for fi, (y0, x1, y1, mat_w) in enumerate([(15.0, -9.8, 23.4, M2), (11.2, -10.6, 15.2, M3), (7.6, -8.8, 6.2, M1)]):
        wing = [(-1.6, y0, 0.0), (-6.0, (y0 + y1) * 0.5 + 1.0, 0.0), (x1, y1, 0.0)]
        sc.add_spline_tube(wing, [2.0, 1.85, 0.8], [1.15, 1.0, 0.52], mat_w, 5 + fi, n_rings=12, n_sides=8)
    # Glowing solar heel thruster crystal
    sc.add_crystal_prism((-3.6, 8.8, 0.0), (-0.92, -0.38, 0.0), 4.6, 1.75, M3, 8, n_sides=6)


def _sculpt_sunbeam_prism_ram_buckler(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled 3/4 convex hexagonal brass-and-lapis ram-shield with protruding pyramidion ram-spike."""
    # Strong 3/4 turn (+38 deg + icon_yaw_deg=+22 deg) -> unmistakable angled hexagonal ram-shield!
    rm = rot_y(38.0) @ rot_x(-6.0)
    sc.add_faceted_gem((-3.4, 13.4, 0.0), (8.4, 11.4, 3.2), M2, 1, rot_mat=rm, n_sides=6)
    sc.add_ring_torus((-2.8, 13.4, 0.8), 8.4, 1.7, M1, 2, rot_mat=rm, n_seg=6, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    # Sharp top & bottom golden sun-keel blades + 6 hexagonal corner rivets
    sc.add_crystal_prism((-3.0, 21.8, 0.4), (0.14, 0.98, 0.14), 4.6, 2.2, M1, 3, n_sides=4)
    sc.add_crystal_prism((-3.0, 5.0, 0.4), (0.14, -0.98, 0.14), 4.6, 2.2, M1, 4, n_sides=4)
    for bi in range(6):
        ang = bi * math.tau / 6.0
        p = rm @ (math.cos(ang) * 8.4, math.sin(ang) * 9.8, 1.2)
        sc.sculpt_ellipsoid((-2.8 + float(p[0]), 13.4 + float(p[1]), float(p[2])), (1.5, 1.5, 1.35), M4, 5)
    # Four radial glowing cyan sun-prism vent slits flanking the central ram boss
    for vi in range(4):
        ang = vi * math.tau / 4.0 + math.pi / 4.0
        p0 = rm @ (math.cos(ang) * 3.0, math.sin(ang) * 3.8, 2.3)
        p1 = rm @ (math.cos(ang) * 6.0, math.sin(ang) * 7.2, 1.9)
        sc.sculpt_capsule(
            (-2.4 + float(p0[0]), 13.4 + float(p0[1]), float(p0[2])),
            (-2.4 + float(p1[0]), 13.4 + float(p1[1]), float(p1[2])),
            1.25, 0.95, M3, 6 + vi,
        )
    # Bold jutting golden 4-sided pyramidion ram-spike thrusting forward-right!
    sc.add_ring_torus((-0.6, 13.4, 2.2), 3.8, 1.25, M1, 10, rot_mat=rm, n_seg=6, n_sides=6)
    sdir = rm @ (0.0, 0.0, 1.0)
    sc.add_crystal_prism(
        (-0.2, 13.4, 2.5),
        (float(sdir[0]), float(sdir[1]), float(sdir[2])),
        12.4, 3.25, M4, 11, n_sides=4, tip_frac=0.52,
    )


def _sculpt_obelisk_monolith_aegis(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall tapered sandstone-and-gold monolith tower shield with inlaid circuit grooves & sun-eye."""
    sc.add_beveled_box((0.0, 12.8, 0.0), (15.2, 20.0, 4.2), 1.4, M1, 1, top_scale=0.78, relief=RELIEF_VORONOI_BASALT)
    # Pointed gilded pyramidion top crown on the monolith shield
    sc.add_crystal_prism((0.0, 22.0, 0.0), (0.0, 1.0, 0.0), 4.6, 5.2, M2, 2, n_sides=4, tip_frac=0.65)
    # Heavy outer golden frame struts + inlaid glowing cyan obelisk circuit rune channels
    sc.add_beveled_box((0.0, 3.4, 0.8), (16.0, 2.6, 4.0), 0.7, M4, 3)
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 5.4, 2.4), (sx * 0.78, 20.6, 2.4), 1.1, 1.0, M3, 4)
    sc.sculpt_capsule((-5.2, 13.4, 2.4), (5.2, 13.4, 2.4), 1.1, 1.1, M2, 5)
    # Central solar-gold Eye-of-Ra medallion boss!
    sc.add_ring_torus((0.0, 13.4, 3.0), 4.8, 1.25, M2, 6, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, 4.0), (3.1, 3.1, 2.1), M3, 7, n_sides=8)


def _sculpt_khopesh_barbed_pauldron(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Layered Egyptian gilded shoulder mantle crowned with twin sweeping curved khopesh blade fins."""
    sc.sculpt_ellipsoid((0.0, 17.4, -0.4), (9.6, 3.8, 7.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 16.0, -0.2), 9.4, 1.25, M2, 2, rot_mat=rot_x(84.0), n_seg=20, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 12.0, 0.4), (8.6, 3.6, 6.8), M4, 3, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 10.6, 0.6), 8.4, 1.15, M2, 4, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 6.8, 1.0), (7.0, 3.2, 5.6), M1, 5, relief=RELIEF_FLUTED_ARMOR)
    # Twin dramatic sickle-curved bronze-gold Khopesh blade fins flaring boldly from top mantle!
    for sx in (-1.0, 1.0):
        blade = [(sx * 3.6, 19.6, -0.4), (sx * 8.6, 23.2, -0.6), (sx * 10.2, 26.8, -0.4), (sx * 6.8, 27.2, -0.2)]
        sc.add_spline_tube(blade, [2.1, 2.25, 1.65, 0.78], [1.15, 1.2, 0.9, 0.55], M2, 6, n_rings=14, n_sides=8)
    # Radiant glowing amber sun-gem clasp on the front shoulder plate
    sc.add_ring_torus((0.0, 12.6, 6.2), 3.9, 1.05, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.6, 7.2), (3.0, 3.0, 1.9), M3, 8, n_sides=8)


def _sculpt_amber_heat_vambrace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Terracotta-bronze solar forearm bracer coiled by golden copper heat tubes & blazing amber gem."""
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 21.4, 0.0), 6.0, 4.9, M1, 1, flat_caps=True, relief=RELIEF_VORONOI_BASALT)
    for ry, rr in ((6.0, 6.2), (19.6, 5.2)):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.15, M4, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    coil = [
        (-5.6, 7.4, 2.0), (0.0, 9.8, 6.0), (5.6, 12.4, 2.0),
        (0.0, 15.0, -5.6), (-5.4, 17.6, 1.8), (0.0, 19.6, 5.4),
    ]
    sc.add_spline_tube(coil, [1.45] * 6, [1.35] * 6, M2, 3, n_rings=24, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.2, 11.4, 0.0), (sx * 8.6, 16.4, 0.0), 1.8, 1.4, M2, 4, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 8.8, 16.8, 0.0), (1.65, 1.65, 1.65), M3, 5)
    sc.add_faceted_gem((0.0, 13.0, 5.8), (3.1, 4.8, 2.2), M3, 6, n_sides=6)


def _sculpt_scarab_royal_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Chunky hammered solar-gold signet band topped by a winged jade scarab clutching a sun-orb."""
    rm = rot_x(26.0) @ rot_y(16.0)
    sc.add_ring_torus((0.0, 9.6, -0.4), 7.2, 2.25, M1, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Sculpted 3D oval emerald-jade Scarab carapace + wide spread golden scarab mini-wings!
    sc.sculpt_ellipsoid((0.0, 18.6, 2.0), (4.6, 5.2, 3.0), M2, 2, relief=RELIEF_CHITIN)
    sc.sculpt_capsule((0.0, 14.0, 4.2), (0.0, 22.6, 4.2), 0.72, 0.72, M1, 3)
    for sx in (-1.0, 1.0):
        wing = [(sx * 3.8, 19.2, 1.8), (sx * 8.8, 21.8, 1.6), (sx * 10.4, 18.2, 1.2)]
        sc.add_spline_tube(wing, [1.8, 1.95, 0.9], [1.1, 1.2, 0.6], M2, 4, n_rings=10, n_sides=6)
        leg = [(sx * 3.2, 22.0, 2.2), (sx * 5.2, 24.8, 2.6), (sx * 2.6, 26.4, 2.8)]
        sc.add_spline_tube(leg, [1.15, 1.05, 0.8], [1.0, 0.9, 0.7], M1, 5, n_rings=10, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 24.8, 3.0), (3.1, 3.1, 2.9), M3, 6)


def _sculpt_khopesh_war_brooch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crossed curved X-shaped golden Khopesh scimitars framing a blazing ruby-sun war medallion."""
    # Twin bold crossed sickle-curved golden Khopesh war blades forming an unmistakable X!
    for sx in (-1.0, 1.0):
        khopesh = [
            (-sx * 8.4, 4.8, -0.6),
            (-sx * 2.8, 10.6, -0.4),
            (sx * 4.8, 17.6, -0.2),
            (sx * 9.8, 22.8, 0.0),
            (sx * 6.2, 26.4, 0.2),
        ]
        sc.add_spline_tube(khopesh, [1.5, 1.8, 2.35, 2.0, 0.85], [1.1, 1.25, 1.4, 1.15, 0.6], M2, 1, n_rings=18, n_sides=8)
        sc.sculpt_ellipsoid((-sx * 9.0, 4.2, -0.6), (1.85, 1.85, 1.85), M4, 2)
    # Heavy sculpted bronze-gold central war boss with blazing blood-ruby crystal core!
    sc.add_ring_torus((0.0, 14.0, 1.4), 5.6, 1.5, M1, 3, n_seg=8, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 14.0, 2.8), (4.2, 4.8, 2.6), M3, 4, n_sides=6)


def _sculpt_horus_falcon_scope(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tapered diagonal gilded falcon-beak optical telescope with swept turquoise feather fins."""
    sc.sculpt_capsule((-9.8, 10.4, -2.0), (-5.0, 11.6, -1.0), 2.35, 2.75, M4, 1, flat_caps=True)
    sc.sculpt_capsule((-5.0, 11.6, -1.0), (3.4, 14.2, 1.4), 2.95, 3.85, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((2.8, 14.0, 1.2), (8.4, 15.6, 2.8), 3.95, 5.25, M2, 3, flat_caps=True)
    sc.add_ring_torus((8.4, 15.6, 2.8), 5.35, 1.05, M2, 4, rot_mat=rot_y(66.0) @ rot_x(-14.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((9.2, 15.8, 3.8), (3.95, 4.35, 3.6), M3, 5)
    # Swept Horus falcon feather-wing fin & golden eye-crest along top optical rail!
    wing_fin = [(-3.6, 15.4, -0.2), (2.2, 19.6, 0.8), (8.8, 22.8, 1.8)]
    sc.add_spline_tube(wing_fin, [1.5, 2.1, 0.9], [1.1, 1.35, 0.6], M4, 6, n_rings=12, n_sides=8, relief=RELIEF_FEATHER_BARBS)
    sc.add_crystal_prism((1.4, 18.6, 0.8), (-0.75, 0.65, -0.10), 5.4, 1.55, M2, 7, n_sides=4)
    for mx, my, mz in ((-3.6, 8.6, -0.5), (1.8, 10.2, 0.8)):
        sc.add_beveled_box((mx, my, mz), (2.8, 3.6, 3.8), 0.6, M2, 8)


def _sculpt_helios_lotus_ring(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tilted ivory-and-gold Nile lotus blossom ring cradling a levitating cyan prism gem."""
    rm = rot_x(26.0) @ rot_y(-16.0)
    sc.add_ring_torus((0.0, 9.6, -0.4), 7.2, 2.25, M2, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_BROCADE)
    # Four splayed sculpted white-ivory Nile lotus petals blossoming outward from the ring bezel!
    for sx in (-1.0, 1.0):
        outer = [(sx * 2.2, 16.4, 1.6), (sx * 7.6, 18.8, 2.0), (sx * 10.2, 23.0, 2.0)]
        sc.add_spline_tube(outer, [1.9, 2.0, 0.9], [1.35, 1.4, 0.65], M1, 2, n_rings=12, n_sides=8)
        inner = [(sx * 1.6, 17.4, 2.0), (sx * 4.8, 22.6, 2.4), (sx * 4.0, 25.8, 2.4)]
        sc.add_spline_tube(inner, [1.65, 1.55, 0.82], [1.2, 1.15, 0.62], M1, 3, n_rings=12, n_sides=8)
    # Faceted radiant cyan solar-lotus prism levitating inside the open blossom!
    sc.add_faceted_gem((0.0, 21.0, 2.8), (4.0, 4.6, 3.6), M3, 4, n_sides=8)
    sc.add_ring_torus((0.0, 21.0, 2.8), 4.9, 0.78, M4, 5, rot_mat=rot_x(72.0), n_seg=18, n_sides=6)


def _sculpt_anubis_jackal_collar(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Broad Egyptian Wesekh ceremonial crescent collar topped by twin upright Anubis jackal ears."""
    # Layered wide Egyptian Wesekh beaded gold-and-slate crescent neck collar
    outer = [(-10.4, 19.0, -0.6), (-8.2, 11.2, 0.6), (0.0, 7.6, 1.6), (8.2, 11.2, 0.6), (10.4, 19.0, -0.6)]
    sc.add_spline_tube(outer, [1.8, 2.7, 3.1, 2.7, 1.8], [1.45, 2.1, 2.4, 2.1, 1.45], M2, 1, n_rings=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    inner = [(-8.6, 19.6, -0.2), (-6.2, 13.4, 0.8), (0.0, 11.2, 1.6), (6.2, 13.4, 0.8), (8.6, 19.6, -0.2)]
    sc.add_spline_tube(inner, [1.3, 1.75, 2.0, 1.75, 1.3], [1.1, 1.45, 1.65, 1.45, 1.1], M1, 2, n_rings=18, n_sides=8)
    # Sculpted Anubis Jackal totem head medallion at bottom-center with TALL twin jackal ears!
    sc.sculpt_ellipsoid((0.0, 11.6, 2.4), (4.2, 4.2, 3.0), M1, 3)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 2.6, 14.8, 2.2), (sx * 0.22, 0.97, 0.05), 10.0, 2.0, M1, 4, n_sides=4, tip_frac=0.52)
        sc.sculpt_capsule((sx * 2.6, 15.0, 3.4), (sx * 4.4, 23.0, 2.8), 0.78, 0.48, M2, 5)
    sc.add_faceted_gem((0.0, 11.4, 4.6), (2.9, 3.6, 2.2), M3, 6, n_sides=6)


def _sculpt_scorpion_stinger_clasp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Dramatic C-curved segmented brass scorpion-tail brooch curling overhead into a lime stinger."""
    sc.sculpt_ellipsoid((0.0, 10.2, 0.0), (6.6, 5.6, 3.6), M1, 1, relief=RELIEF_CHITIN)
    sc.add_ring_torus((0.0, 10.2, 1.2), 6.2, 1.25, M2, 2, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 10.2, 3.2), (3.4, 3.6, 2.2), M3, 3, n_sides=6)
    # Twin hooked forward desert-scorpion pincers flanking the lower brooch
    for sx in (-1.0, 1.0):
        claw = [(sx * 4.4, 7.6, 0.8), (sx * 9.6, 9.0, 1.4), (sx * 8.4, 14.2, 1.6)]
        sc.add_spline_tube(claw, [1.85, 2.0, 0.9], [1.5, 1.6, 0.72], M4, 4, n_rings=12, n_sides=8)
    # Sweeping segmented armored scorpion tail rising from right flank & curling sharply over center!
    tail = [
        (4.8, 12.6, 0.6),
        (9.6, 17.8, 1.0),
        (7.4, 24.4, 1.4),
        (0.6, 26.2, 1.8),
        (-4.8, 22.8, 2.2),
    ]
    sc.add_spline_tube(tail, [2.35, 2.15, 1.85, 1.5, 1.1], [2.0, 1.85, 1.6, 1.3, 0.95], M2, 5, n_rings=18, n_sides=8)
    # Glowing emerald-lime venom bulb & razor curved stinger tip!
    sc.sculpt_ellipsoid((-5.4, 22.2, 2.4), (2.2, 2.2, 2.2), M3, 6)
    sc.add_crystal_prism((-6.2, 21.4, 2.4), (-0.78, -0.62, 0.08), 4.6, 1.45, M3, 7, n_sides=4)


def _sculpt_sphinx_wing_kite(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ivory-and-gold Paladin kite shield embossed with raised 3D sweeping Sphinx wings & sun-disk."""
    sc.add_shield_crest((0.0, 13.4, 0.0), 17.6, 21.8, 3.4, 2.8, M1, M2, M4, part_base=1, shape="kite", relief=RELIEF_FLUTED_ARMOR)
    # Raised 3D golden sweeping Sphinx wings spreading gracefully across the shield face!
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 1.4, 15.6, 3.4), (sx * 5.6, 18.8, 3.6), (sx * 7.8, 20.4, 3.2)]
        sc.add_spline_tube(w_hi, [1.5, 1.65, 0.85], [1.15, 1.25, 0.65], M2, 6, n_rings=12, n_sides=6)
        w_lo = [(sx * 1.4, 13.4, 3.4), (sx * 5.2, 15.0, 3.5), (sx * 6.8, 16.0, 3.1)]
        sc.add_spline_tube(w_lo, [1.3, 1.35, 0.72], [1.0, 1.05, 0.58], M2, 7, n_rings=10, n_sides=6)
    # Radiant central golden sun-disk boss + lower golden obelisk ridge
    sc.sculpt_capsule((0.0, 5.2, 3.4), (0.0, 13.0, 3.4), 1.35, 1.1, M2, 8)
    sc.add_ring_torus((0.0, 15.2, 3.6), 3.6, 0.95, M4, 9, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.2, 4.4), (2.9, 2.9, 2.1), M3, 10)


def _sculpt_oasis_sistrum_pendant(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Iconic Egyptian horseshoe-frame golden Sistrum rattle with 3 chime bars & lotus handle."""
    # Flared carved rose-gold & cream lotus-column lower handle!
    sc.sculpt_capsule((0.0, 3.4, 0.0), (0.0, 11.0, 0.0), 2.15, 2.75, M2, 1, flat_caps=True, relief=RELIEF_HARLEQUIN)
    sc.add_ring_torus((0.0, 11.0, 0.0), 3.4, 1.05, M1, 2, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Tall bold horseshoe Sistrum harp frame rising proudly from the handle!
    arch = [
        (-5.8, 11.8, 0.0),
        (-7.4, 17.6, 0.0),
        (-5.6, 23.2, 0.0),
        (0.0, 25.4, 0.0),
        (5.6, 23.2, 0.0),
        (7.4, 17.6, 0.0),
        (5.8, 11.8, 0.0),
    ]
    sc.add_spline_tube(arch, [1.65, 1.85, 1.85, 1.95, 1.85, 1.85, 1.65], [1.4, 1.55, 1.55, 1.65, 1.55, 1.55, 1.4], M1, 3, n_rings=24, n_sides=8)
    # Three horizontal jingling turquoise chime rods studded with glowing rose-magenta bells!
    for ri, ry in enumerate((14.6, 18.2, 21.6)):
        hw = 8.4 if ri == 1 else 7.4
        sc.sculpt_capsule((-hw, ry, 0.0), (hw, ry, 0.0), 0.92, 0.92, M4, 4 + ri)
        for bx in (-3.2, 3.2):
            sc.add_ring_torus((bx, ry, 0.0), 1.6, 0.65, M2, 7, rot_mat=rot_y(84.0), n_seg=12, n_sides=6)
    sc.add_faceted_gem((0.0, 18.2, 1.4), (3.1, 3.6, 2.2), M3, 8, n_sides=8)


def _sculpt_canopic_alembic_sash(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Diagonal embalmer leather-and-brass bandolier carrying twin jackal-capped emerald canopic jars."""
    # Bold diagonal leather-and-gold bandolier strap sweeping from lower-left to upper-right!
    strap = [(-9.8, 5.6, -1.0), (-3.4, 10.6, -0.6), (3.4, 15.6, -0.6), (9.8, 20.6, -1.0)]
    sc.add_spline_tube(strap, [2.7, 3.0, 3.0, 2.7], [1.5, 1.7, 1.7, 1.5], M4, 1, n_rings=16, n_sides=8, relief=RELIEF_BONE_VEIN)
    sc.add_ring_torus((9.6, 21.2, -0.4), 2.3, 0.85, M2, 2, n_seg=14, n_sides=6)
    # Twin tall slender Egyptian canopic jars holstered cleanly apart along the diagonal bandolier!
    for idx, (px, py) in enumerate([(-6.4, 10.2), (4.6, 15.4)]):
        sc.sculpt_capsule((px, py - 4.4, 1.8), (px, py + 3.2, 1.8), 2.3, 3.1, M1, 3 + idx, flat_caps=True)
        sc.sculpt_ellipsoid((px, py - 0.6, 2.8), (2.2, 2.9, 1.8), M3, 5 + idx)
        sc.add_ring_torus((px, py + 3.0, 1.8), 3.1, 0.8, M2, 7, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((px, py + 3.4, 1.8), (0.0, 1.0, 0.0), 4.0, 2.0, M2, 8, n_sides=4, tip_frac=0.55)
    # Central brass alembic buckle + copper distillation coil linking both jars
    sc.add_ring_torus((-0.8, 12.8, 2.0), 2.8, 0.9, M2, 9, n_seg=14, n_sides=6)
    siphon = [(-6.4, 5.6, 1.8), (-1.2, 4.4, 2.2), (4.6, 10.6, 1.8)]
    sc.add_spline_tube(siphon, [1.15, 1.25, 1.15], [1.05, 1.15, 1.05], M2, 10, n_rings=12, n_sides=6)


def _sculpt_pharaoh_crypt_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bleached-bone & slate Reaper signet crowned by crossed golden crook-and-flail scythe hooks."""
    rm = rot_x(24.0) @ rot_y(14.0)
    sc.add_ring_torus((0.0, 10.0, -0.4), 7.0, 2.25, M1, 1, rot_mat=rm, n_seg=20, n_sides=8, relief=RELIEF_BONE_VEIN)
    # Twin crossed Pharaoh crook-and-scythe hooks sweeping boldly up & outward!
    for sx in (-1.0, 1.0):
        hook = [(sx * 2.6, 16.2, 1.4), (sx * 9.8, 18.8, 1.6), (sx * 10.2, 24.0, 1.4), (sx * 6.0, 25.0, 1.2)]
        sc.add_spline_tube(hook, [1.85, 2.1, 1.5, 0.8], [1.35, 1.5, 1.1, 0.65], M2, 2, n_rings=14, n_sides=8)
    # Dark obsidian sarcophagus bezel box + glowing spectral cyan crypt soul diamond
    sc.add_beveled_box((0.0, 18.2, 1.8), (7.6, 6.2, 4.6), 1.1, M4, 3, relief=RELIEF_BONE_VEIN)
    sc.add_faceted_gem((0.0, 18.6, 3.8), (3.8, 4.6, 2.6), M3, 4, n_sides=6)
    sc.add_crystal_prism((0.0, 22.8, 1.8), (0.0, 1.0, 0.0), 3.6, 1.8, M1, 5, n_sides=4)


def _sculpt_sun_pocket_chronometer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hinged open-lid golden pocket sun-chronometer with arched sundial gnomon & crown chain fob."""
    # Main tilted golden pocket watch case body (distinct hinged locket silhouette, NOT gimbal orbs!)
    sc.sculpt_ellipsoid((2.2, 10.2, 0.0), (7.6, 7.6, 3.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((2.2, 10.2, 1.4), 6.8, 1.25, M2, 2, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((2.2, 10.2, 2.2), (5.6, 5.6, 1.3), M4, 3)
    # Glowing violet time-dial face + angled triangular golden sundial gnomon blade rising off face!
    sc.add_faceted_gem((2.2, 10.2, 3.3), (3.4, 3.4, 1.6), M3, 4, n_sides=8)
    sc.add_beveled_box((2.2, 11.4, 4.4), (1.4, 5.8, 4.2), 0.35, M2, 5, rot_mat=rot_z(-24.0), top_scale=0.35)
    # Hinged golden watch cover lid flipped OPEN up-left at 120 deg!
    lid_rm = rot_y(42.0) @ rot_z(34.0)
    sc.sculpt_ellipsoid((-5.2, 19.4, 1.0), (6.6, 6.2, 1.8), M1, 6, local_rot=lid_rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-5.2, 19.4, 1.6), 6.0, 1.0, M2, 7, rot_mat=lid_rm, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.2, 19.4, 2.4), (2.2, 2.2, 1.4), M3, 8)
    # Top winding stem & crown pocket-fob bail ring at upper-right
    sc.sculpt_capsule((6.4, 16.4, 0.0), (8.6, 19.4, 0.0), 1.45, 1.35, M2, 9, flat_caps=True)
    sc.add_ring_torus((9.8, 21.4, 0.0), 2.5, 0.85, M2, 10, n_seg=14, n_sides=6)


def _sculpt_sandskiff_spur_boots(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Curved upturned desert sand-skiff prow boot with bronze heel spur & glowing amber jet."""
    sc.sculpt_capsule((1.0, 6.4, 0.0), (0.2, 21.2, 0.0), 3.8, 4.2, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Swept upturned curved desert sand-skiff ski prow toe!
    prow = [(1.2, 5.2, 0.0), (7.0, 5.4, 0.0), (11.2, 8.8, 0.0)]
    sc.add_spline_tube(prow, [3.6, 3.0, 1.15], [4.2, 3.4, 1.3], M2, 2, n_rings=14, n_sides=8)
    sc.add_beveled_box((4.4, 3.4, 0.0), (13.4, 2.2, 7.0), 0.65, M4, 3)
    sc.add_ring_torus((0.2, 20.4, 0.0), 4.6, 1.25, M2, 4, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)
    # Bold front shin sand-cutter fin + rear glowing blazing-orange sandstorm jet plume & spur!
    sc.add_crystal_prism((3.6, 14.0, 0.0), (0.18, 0.98, 0.0), 7.6, 2.0, M2, 5, n_sides=4)
    plume = [(-3.0, 10.2, 0.0), (-7.8, 15.6, 0.0), (-10.6, 21.8, 0.0)]
    sc.add_spline_tube(plume, [2.2, 2.05, 0.85], [1.25, 1.15, 0.55], M3, 6, n_rings=14, n_sides=8)
    sc.add_crystal_prism((-3.2, 6.8, 0.0), (-0.94, -0.32, 0.0), 5.4, 1.55, M2, 7, n_sides=4)


def _sculpt_pyramid_capstone_bulwark(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled 3/4 inverted-chevron armored pyramidion tower-shield with heavy bronze rim & pointed lower keel."""
    # Pointed bottom kite keel + heavy beveled bronze shield armor border (unmistakably a shield, NOT a tabletop pyramid!)
    sc.add_crystal_prism((0.0, 8.6, 0.0), (0.0, -1.0, 0.0), 6.2, 7.6, M4, 1, n_sides=4, tip_frac=0.72)
    sc.add_beveled_box((0.0, 12.6, 0.0), (17.8, 10.6, 4.4), 0.9, M4, 2, top_scale=0.92, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 13.0, 0.8), (14.4, 8.6, 4.2), 0.85, M1, 3, top_scale=0.86, relief=RELIEF_VORONOI_BASALT)
    # Stepped golden-sun pyramidion crest crowning the top shield rim
    sc.add_crystal_prism((0.0, 18.0, 0.6), (0.0, 1.0, 0.0), 7.0, 4.8, M2, 4, n_sides=4, tip_frac=0.68)
    # Heavy bronze vertical ridge spine + twin side shield spikes + glowing central sun-eye boss
    sc.sculpt_capsule((0.0, 4.2, 2.8), (0.0, 19.6, 2.8), 1.45, 1.15, M2, 5)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 8.4, 13.0, 0.6), (sx, 0.15, 0.2), 3.4, 1.4, M2, 6, n_sides=4)
    sc.add_ring_torus((0.0, 12.8, 2.8), 4.0, 1.1, M2, 7, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 3.8), (3.1, 3.1, 2.2), M3, 8, n_sides=6)


def _sculpt_oasis_censer_amphora(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hanging diagonal lapis-and-gold incense amphora censer on an angled chain with teardrop pendant."""
    # Upper-left ornate golden suspension bail ring + sweeping angled brass chain
    sc.add_ring_torus((-7.2, 23.6, 0.0), 2.5, 0.9, M2, 1, n_seg=14, n_sides=6)
    chain = [(-5.4, 22.4, 0.0), (-2.0, 21.4, 0.2), (1.4, 20.4, 0.2), (3.8, 19.6, 0.0)]
    sc.add_spline_tube(chain, [1.1, 1.05, 1.05, 1.15], [1.0, 0.95, 0.95, 1.05], M2, 2, n_rings=14, n_sides=6)
    # Tapered diagonal hanging Egyptian amphora censer vessel tilted at -28 deg!
    rm = rot_z(-28.0)
    body = [(-2.6, 6.2, 0.0), (-0.8, 9.6, 0.0), (1.0, 13.0, 0.0), (2.6, 16.2, 0.0), (4.4, 19.6, 0.0)]
    sc.add_spline_tube(body, [1.6, 4.9, 5.8, 4.1, 2.1], [1.5, 4.4, 5.2, 3.8, 2.0], M1, 3, n_rings=20, n_sides=10, relief=RELIEF_BROCADE)
    sc.add_ring_torus((4.4, 19.6, 0.0), 2.9, 0.95, M2, 4, rot_mat=rm @ rot_x(86.0), n_seg=16, n_sides=6)
    h_left = [(1.2, 18.0, 0.0), (-4.6, 17.6, 0.2), (-5.2, 12.6, 0.2)]
    sc.add_spline_tube(h_left, [1.2, 1.5, 1.15], [1.05, 1.3, 1.0], M2, 5, n_rings=12, n_sides=8)
    h_right = [(5.0, 16.4, 0.0), (8.6, 12.6, 0.2), (5.2, 8.6, 0.2)]
    sc.add_spline_tube(h_right, [1.2, 1.5, 1.15], [1.05, 1.3, 1.0], M2, 6, n_rings=12, n_sides=8)
    sc.add_ring_torus((1.0, 13.0, 0.4), 5.9, 1.05, M4, 7, rot_mat=rm @ rot_x(84.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((1.1, 13.0, 4.3), 3.4, 0.92, M2, 8, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((1.1, 13.0, 5.0), (2.8, 3.6, 2.1), M3, 9, rot_mat=rm, n_sides=8)
    sc.add_crystal_prism((-2.4, 6.8, 0.0), (-0.42, -0.90, 0.0), 4.0, 1.9, M2, 10, n_sides=6)
    sc.sculpt_ellipsoid((-4.0, 3.2, 0.4), (2.4, 2.4, 2.4), M3, 11)


def _sculpt_pharaoh_falcon_solar_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Pharaoh Falcon Solar Wings: multi-tiered lapis & solar-gold Horus falcon feathered wings."""
    sc.add_beveled_box((0.0, 13.8, 0.0), (6.8, 10.8, 4.8), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    # Horned sun-disk royal Horus dorsal harness clasp!
    sc.add_ring_torus((0.0, 14.8, 2.7), 3.4, 0.9, M2, 2, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.8, 3.4), (2.7, 2.7, 2.1), M3, 3)
    for sx in (-1.0, 1.0):
        # Sweeping high-arching royal solar-gold falcon wing leading spar
        spar = [(sx * 2.8, 16.2, 0.0), (sx * 8.6, 24.4, -0.5), (sx * 14.4, 26.8, -1.0), (sx * 15.2, 22.4, -1.2)]
        sc.add_spline_tube(spar, [2.4, 2.2, 1.55, 0.85], [1.65, 1.45, 1.1, 0.65], M2, 4, n_rings=16, n_sides=8)
        # Four layered sweeping Horus falcon primary pinions in lapis, blazing gold & turquoise!
        for fi, (fy0, fx1, fy1, frad, mat) in enumerate([
            (17.8, 14.8, 24.4, 2.25, M1),
            (15.2, 14.2, 19.2, 2.1, M3),
            (12.6, 12.6, 14.2, 1.9, M1),
            (10.0, 10.2, 9.6, 1.65, M2),
        ]):
            pts = [(sx * 3.0, fy0, 0.0), (sx * (fx1 * 0.60), (fy0 + fy1) * 0.5 + 1.6, -0.6), (sx * fx1, fy1, -1.1)]
            sc.add_spline_tube(pts, [frad, frad * 1.02, 0.78], [1.25, 1.1, 0.55], mat, 5 + fi, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)


def _sculpt_mirage_sandstorm_thruster_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Mirage Sandstorm Thruster Wings: swept terracotta-violet crescent-turbines & amber plumes."""
    sc.add_beveled_box((0.0, 14.0, 0.0), (7.4, 11.2, 5.0), 1.25, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_faceted_gem((0.0, 14.6, 3.0), (2.8, 3.5, 1.9), M3, 2, n_sides=6)
    for sx in (-1.0, 1.0):
        # Twin angled desert sandstorm turbine pods mounted mid-back
        sc.add_ring_torus((sx * 6.4, 14.2, 0.2), 3.4, 1.05, M2, 3, rot_mat=rot_x(64.0) @ rot_y(sx * 24.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 6.4, 14.2, 0.4), (2.2, 2.2, 2.2), M3, 4)
        # Sweeping sharp crescent sandstorm scythe-wings arcing boldly up & out!
        upper = [(sx * 3.2, 17.6, 0.0), (sx * 9.8, 24.6, -0.6), (sx * 15.2, 23.4, -1.0)]
        sc.add_spline_tube(upper, [2.3, 2.1, 0.95], [1.35, 1.2, 0.6], M1, 5, n_rings=14, n_sides=8, relief=RELIEF_SCALES)
        mid = [(sx * 4.4, 14.4, -0.2), (sx * 11.4, 18.4, -0.8), (sx * 14.6, 15.8, -1.0)]
        sc.add_spline_tube(mid, [2.1, 1.9, 0.85], [1.2, 1.05, 0.55], M2, 6, n_rings=12, n_sides=8)
        # Swirling fiery-amber sand-vortex thruster jets blasting downward-outward!
        sc.add_crystal_prism((sx * 6.2, 11.2, -0.2), (sx * 0.34, -0.94, 0.0), 6.8, 2.35, M3, 7, n_sides=6)
        sc.add_crystal_prism((sx * 3.0, 9.2, -0.2), (sx * 0.16, -0.98, 0.0), 5.0, 1.65, M3, 8, n_sides=4)


# ==============================================================================
# DECLARATIVE ITEM & RECIPE BUILDERS
# ==============================================================================

def _armor_item(
    item_id: str,
    name: str,
    desc: str,
    slot: str,
    armor_set: str,
    stats: dict[str, Any],
    glow: list[float],
    archetype: str,
    params: dict[str, Any],
    mats: dict[int, str],
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    *,
    held_style: str = "carry",
    icon_yaw_deg: float = -18.0,
    icon_pitch_deg: float = 12.0,
    icon_tilt_deg: float = 0.0,
    icon_fill: float = 25.5,
    spec_mats: set[int] | None = None,
    build_fn: Callable[[ItemSculptBuilder, dict[str, int]], None] | None = None,
) -> dict[str, Any]:
    sculpt: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": emissive,
        "spec_mats": spec_mats if spec_mats is not None else {1, 2},
        "icon_yaw_deg": icon_yaw_deg,
        "icon_pitch_deg": icon_pitch_deg,
        "icon_tilt_deg": icon_tilt_deg,
        "icon_fill": icon_fill,
    }
    if build_fn is not None:
        sculpt["build_fn"] = build_fn
    it: dict[str, Any] = {
        "id": item_id,
        "name": name,
        "kind": "armor",
        "slot": slot,
        "armor_set": armor_set,
        "held_style": held_style,
        "glow": glow,
        "desc": desc,
        "sculpt": sculpt,
    }
    it.update(stats)
    return it


def _acc_item(
    item_id: str,
    name: str,
    desc: str,
    stats: dict[str, Any],
    glow: list[float],
    archetype: str,
    params: dict[str, Any],
    mats: dict[int, str],
    emissive: dict[int, tuple[tuple[int, int, int], tuple[int, int, int]]],
    *,
    held_style: str = "carry",
    icon_yaw_deg: float = -18.0,
    icon_pitch_deg: float = 12.0,
    icon_tilt_deg: float = 0.0,
    icon_fill: float = 25.5,
    spec_mats: set[int] | None = None,
    build_fn: Callable[[ItemSculptBuilder, dict[str, int]], None] | None = None,
) -> dict[str, Any]:
    sculpt: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": emissive,
        "spec_mats": spec_mats if spec_mats is not None else {1, 2},
        "icon_yaw_deg": icon_yaw_deg,
        "icon_pitch_deg": icon_pitch_deg,
        "icon_tilt_deg": icon_tilt_deg,
        "icon_fill": icon_fill,
    }
    if build_fn is not None:
        sculpt["build_fn"] = build_fn
    it: dict[str, Any] = {
        "id": item_id,
        "name": name,
        "kind": "accessory",
        "slot": "accessory",
        "held_style": held_style,
        "glow": glow,
        "desc": desc,
        "sculpt": sculpt,
    }
    it.update(stats)
    return it


def _recipe(result: str, station: str, ing: dict[str, int], count: int = 1) -> dict[str, Any]:
    return {
        "result": result,
        "count": count,
        "station": station,
        "ing": ing,
    }


def get_pack() -> dict[str, Any]:
    """Return Batch 07 Part B: 66 items, 66 recipes, 12 armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Strict Giáp: 28..40 · DR <= 0.17)
    # Tổng Giáp (tổng 3 mảnh + thưởng trọn bộ):
    #   Caster / Bard / Alchemist-Necro (28..31):
    #     sistrum_oasis_bard (28), helios_hierophant_mage (30),
    #     embalmer_canopic_alchemist (31)
    #   Engineer / Ranger / Rogue / Summoner / Chrono (32..36):
    #     engineer_solar_pyramid (32), falcon_dune_ranger (32),
    #     scorpion_mirage_rogue (32), anubis_automaton_summoner (33),
    #     engineer_mirage_prism (34, DR 0.05), sundial_obelisk_chrono (34),
    #     engineer_clockwork_scarab (36, DR 0.07)
    #   Melee / Paladin Tank Cap (37..40, max DR 0.17):
    #     khopesh_pharaoh_melee (37, DR 0.05),
    #     sphinx_sunshield_paladin (40, DR 0.07 + 0.10 = 0.17)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_solar_pyramid": {
            "title": "TRỌN BỘ KỸ SƯ CỰ THÁP MẶT TRỜI",
            "desc": "+25% Sát thương · +1 Ô Tháp Pháo · +15% Tốc đánh · +7.0 Mana/giây & +6 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.25,
            "turret_slots": 1,
            "haste_bonus": 0.15,
            "mp_regen": 7.0,
            "defense": 6,
        },
        "engineer_mirage_prism": {
            "title": "TRỌN BỘ KỸ SƯ LĂNG KÍNH SA MẠC",
            "desc": "+27% Sát thương · +2 Ô Tháp Pháo · +15% Chí mạng · +16% Tốc đánh · +7 Giáp & Giảm 5% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.27,
            "turret_slots": 2,
            "crit_bonus": 0.15,
            "haste_bonus": 0.16,
            "defense": 7,
            "dmg_reduction": 0.05,
        },
        "engineer_clockwork_scarab": {
            "title": "TRỌN BỘ KỸ SƯ BỌ HUNG CƠ KHÍ",
            "desc": "+30% Sát thương · +2 Ô Tháp Pháo · +18% Tốc đánh · +15% Chí mạng · +8.5 Mana/giây · +7 Giáp & Giảm 7% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.30,
            "turret_slots": 2,
            "haste_bonus": 0.18,
            "crit_bonus": 0.15,
            "mp_regen": 8.5,
            "defense": 7,
            "dmg_reduction": 0.07,
        },
        "khopesh_pharaoh_melee": {
            "title": "TRỌN BỘ TRỌNG GIÁP ĐAO CONG KIM TỰ THÁP",
            "desc": "+26% Sát thương Cận Chiến · Hút 4 Máu · +16% Tốc đánh · +7 Giáp & Giảm 5% Sát thương nhận!",
            "class_id": "melee",
            "dmg_bonus": 0.26,
            "lifesteal": 4,
            "haste_bonus": 0.16,
            "defense": 7,
            "dmg_reduction": 0.05,
        },
        "falcon_dune_ranger": {
            "title": "TRỌN BỘ THỢ SĂN ƯNG CÁT THÁI DƯƠNG",
            "desc": "+26% Sát thương Tầm Xa · +19% Chí mạng · +17% Tốc chạy · +14% Tốc đánh & +6 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.26,
            "crit_bonus": 0.19,
            "move_bonus": 0.17,
            "haste_bonus": 0.14,
            "defense": 6,
        },
        "helios_hierophant_mage": {
            "title": "TRỌN BỘ ĐẠI TƯ TẾ LĂNG KÍNH THÁI DƯƠNG",
            "desc": "+29% Sát thương Phép · +15.0 Mana/giây Hồi Mana · -22% Hao Mana · +15% Tốc đánh & +6 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.29,
            "mp_regen": 15.0,
            "mana_discount": 0.22,
            "haste_bonus": 0.15,
            "defense": 6,
        },
        "anubis_automaton_summoner": {
            "title": "TRỌN BỘ NGỰ THÚ CƠ KHÍ CHÓ RỪNG LĂNG MỘ",
            "desc": "+28% Sát thương Triệu Hồi · +2 Ô Linh Thú · +13.0 Mana/giây Hồi Mana · +14% Tốc chạy & +6 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.28,
            "summon_slots": 2,
            "mp_regen": 13.0,
            "move_bonus": 0.14,
            "defense": 6,
        },
        "scorpion_mirage_rogue": {
            "title": "TRỌN BỘ SÁT THỦ ẢO ẢNH BỌ CẠP CÁT",
            "desc": "+27% Sát thương Ám Sát · +19% Chí mạng · +20% Tốc chạy · -25% Hồi lướt & +6 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.27,
            "crit_bonus": 0.19,
            "move_bonus": 0.20,
            "dash_cdr": 0.25,
            "defense": 6,
        },
        "sphinx_sunshield_paladin": {
            "title": "TRỌN BỘ THÁNH GIÁP NHÂN SƯ HỘ THÁP",
            "desc": "+7 Giáp · Giảm 10% Sát thương nhận · +5.0 Máu/giây · Phản đòn 55% & +18% Sát thương!",
            "class_id": "paladin",
            "defense": 7,
            "dmg_reduction": 0.10,
            "hp_regen": 5.0,
            "thorns_pct": 0.55,
            "dmg_bonus": 0.18,
        },
        "sistrum_oasis_bard": {
            "title": "TRỌN BỘ NHẠC SƯ CHUÔNG LẮC ỐC ĐẢO",
            "desc": "+24% Sát thương · +19% Tốc đánh · +18% Tốc chạy · +4.8 Máu/giây · +9.0 Mana/giây & +5 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.24,
            "haste_bonus": 0.19,
            "move_bonus": 0.18,
            "hp_regen": 4.8,
            "mp_regen": 9.0,
            "defense": 5,
        },
        "embalmer_canopic_alchemist": {
            "title": "TRỌN BỘ GIẢ KIM HŨ THIÊNG XÁC ƯỚP",
            "desc": "+26% Sát thương · +38% Hiệu lực Bình Thuốc · Hút 3 Máu · +4.2 Máu/giây & +6 Giáp!",
            "class_id": "alchemist",
            "dmg_bonus": 0.26,
            "potion_boost": 0.38,
            "lifesteal": 3,
            "hp_regen": 4.2,
            "defense": 6,
        },
        "sundial_obelisk_chrono": {
            "title": "TRỌN BỘ THỜI KHÔNG ĐỒNG HỒ MẶT TRỜI",
            "desc": "+27% Sát thương · +20% Tốc đánh · -20% Hao Mana · -23% Hồi lướt · +10.5 Mana/giây & +7 Giáp!",
            "class_id": "chronomancer",
            "dmg_bonus": 0.27,
            "haste_bonus": 0.20,
            "mana_discount": 0.20,
            "dash_cdr": 0.23,
            "mp_regen": 10.5,
            "defense": 7,
        },
    }

    # Hue-locked selective HDR emissive presets (applied ONLY on focal solar/mirage cores M3)
    # 100% RGB hue parity between M3 albedo palette, emissive tuple, and item glow list:
    #   gold_core    <-> EMI_SOLAR_GOLD    <-> [1.0, 0.88, 0.36]
    #   flame_core   <-> EMI_SUN_FLAME     <-> [1.0, 0.64, 0.24]
    #   cyan_core    <-> EMI_MIRAGE_CYAN   <-> [0.38, 0.92, 1.0]
    #   lime_core    <-> EMI_SCARAB_LIME   <-> [0.54, 1.0, 0.42]
    #   void_core    <-> EMI_ANUBIS_VIOLET <-> [0.74, 0.52, 1.0]
    #   magenta_core <-> EMI_LOTUS_MAGENTA <-> [1.0, 0.52, 0.88]
    #   crimson_core <-> EMI_PHARAOH_RUBY  <-> [1.0, 0.38, 0.44]
    EMI_SOLAR_GOLD = {3: ((255, 246, 178), (244, 184, 48))}
    EMI_SUN_FLAME = {3: ((255, 224, 134), (250, 128, 34))}
    EMI_MIRAGE_CYAN = {3: ((172, 248, 255), (48, 214, 248))}
    EMI_SCARAB_LIME = {3: ((196, 255, 138), (82, 232, 62))}
    EMI_ANUBIS_VIOLET = {3: ((218, 176, 255), (146, 82, 244))}
    EMI_LOTUS_MAGENTA = {3: ((255, 174, 240), (228, 72, 204))}
    EMI_PHARAOH_RUBY = {3: ((255, 154, 162), (236, 52, 72))}

    GLOW_GOLD = [1.0, 0.88, 0.36]
    GLOW_FLAME = [1.0, 0.64, 0.24]
    GLOW_CYAN = [0.38, 0.92, 1.0]
    GLOW_LIME = [0.54, 1.0, 0.42]
    GLOW_VIOLET = [0.74, 0.52, 1.0]
    GLOW_MAGENTA = [1.0, 0.52, 0.88]
    GLOW_RUBY = [1.0, 0.38, 0.44]

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_solar_pyramid (Engineer — 32 Giáp total)
        # Disjoint Engineer Combo #1: boiler + plate
        # ======================================================================
        _armor_item(
            "helm_engineer_solar_pyramid",
            "Mũ Cự Tháp Mặt Trời Đồng Thau",
            "+40 Máu, +30 Mana, +8 Giáp, +8% Tốc đánh · Mũ chóp Kim Tự Tháp bậc thang rèn đồng thau khảm lăng kính ngọc lam hội tụ quang năng sa mạc (Trọn bộ: +25% Sát thương, +1 Ô Tháp Pháo & +15% Tốc đánh).",
            "head", "engineer_solar_pyramid",
            {"bonus_hp": 40, "bonus_mana": 30, "defense": 8, "haste_bonus": 0.08},
            GLOW_CYAN,
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "solar_gold", 3: "cyan_core", 4: "terracotta_brick"},
            EMI_MIRAGE_CYAN, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_solar_pyramid_helm,
        ),
        _armor_item(
            "chest_engineer_solar_pyramid",
            "Giáp Lò Quang Năng Cự Tháp Mặt Trời",
            "+58 Máu, +42 Mana, +11 Giáp, +12% Sát thương · Thân giáp đồng thau gắn ống dẫn nhiệt quang năng nuôi dưỡng lưới tháp pháo giữ đền cổ (Trọn bộ: +25% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_solar_pyramid",
            {"bonus_hp": 58, "bonus_mana": 42, "defense": 11, "dmg_bonus": 0.12},
            GLOW_CYAN,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "solar_gold", 3: "cyan_core", 4: "terracotta_brick"},
            EMI_MIRAGE_CYAN, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_solar_pyramid",
            "Ủng Tấm Đồng Cự Tháp Mặt Trời",
            "+34 Máu, +7 Giáp, +14% Tốc chạy, +7% Tốc đánh · Ủng tấm đồng thau bọc đá sa thạch giúp kỹ sư bám chắc từng bậc thềm Kim Tự Tháp (Trọn bộ: +25% Sát thương & +7.0 Mana/giây).",
            "legs", "engineer_solar_pyramid",
            {"bonus_hp": 34, "defense": 7, "move_bonus": 0.14, "haste_bonus": 0.07},
            GLOW_CYAN,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "solar_gold", 3: "cyan_core", 4: "terracotta_brick"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 02: engineer_mirage_prism (Engineer — 34 Giáp total, DR 0.05)
        # Disjoint Engineer Combo #2: reactor + stride
        # ======================================================================
        _armor_item(
            "helm_engineer_mirage_prism",
            "Mũ Lăng Kính Khúc Xạ Ảo Ảnh",
            "+42 Máu, +36 Mana, +9 Giáp, +11% Chí mạng · Mũ kỹ sư sa mạc gắn đỉnh lăng kính thạch anh và cặp gương vàng bẻ cong tia nắng chói lòa (Trọn bộ: +27% Sát thương, +2 Ô Tháp Pháo & Giảm 5% Sát thương nhận).",
            "head", "engineer_mirage_prism",
            {"bonus_hp": 42, "bonus_mana": 36, "defense": 9, "crit_bonus": 0.11},
            GLOW_CYAN,
            "helm", {"helm_style": "knight", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_teal", 2: "gold", 3: "cyan_core", 4: "parchment"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_mirage_prism_helm,
        ),
        _armor_item(
            "chest_engineer_mirage_prism",
            "Giáp Lõi Lăng Kính Sa Mạc",
            "+60 Máu, +48 Mana, +11 Giáp, +13% Sát thương, +7% Chí mạng · Thân giáp gắn buồng cộng hưởng gương thái dương nhân đôi độ chính xác cho dàn pháo (Trọn bộ: +27% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_mirage_prism",
            {"bonus_hp": 60, "bonus_mana": 48, "defense": 11, "dmg_bonus": 0.13, "crit_bonus": 0.07},
            GLOW_CYAN,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_teal", 2: "gold", 3: "cyan_core", 4: "parchment"},
            EMI_MIRAGE_CYAN, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_mirage_prism",
            "Ủng Khúc Xạ Lăng Kính Sa Mạc",
            "+34 Máu, +7 Giáp, +16% Tốc chạy, +7% Chí mạng · Ủng lắp vây tản nhiệt lướt êm qua những cồn cát rực nắng như bóng ảo ảnh (Trọn bộ: +27% Sát thương & +16% Tốc đánh).",
            "legs", "engineer_mirage_prism",
            {"bonus_hp": 34, "defense": 7, "move_bonus": 0.16, "crit_bonus": 0.07},
            GLOW_CYAN,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_teal", 2: "gold", 3: "cyan_core", 4: "parchment"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 03: engineer_clockwork_scarab (Flagship Engineer — 36 Giáp, DR 0.07)
        # Disjoint Engineer Combo #3: cloak + servo
        # ======================================================================
        _armor_item(
            "helm_engineer_clockwork_scarab",
            "Mũ Kính Sừng Bọ Hung Cơ Khí",
            "+48 Máu, +46 Mana, +9 Giáp, +11% Chí mạng, +9% Tốc đánh · Mũ giáp vỏ bọ hung ngọc bích vươn sừng vàng ròng tích hợp cặp kính đa tròng thái dương (Trọn bộ: +30% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_clockwork_scarab",
            {"bonus_hp": 48, "bonus_mana": 46, "defense": 9, "crit_bonus": 0.11, "haste_bonus": 0.09},
            GLOW_GOLD,
            "helm", {"helm_style": "horned", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "solar_gold", 3: "gold_core", 4: "bronze"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_clockwork_scarab_helm,
        ),
        _armor_item(
            "chest_engineer_clockwork_scarab",
            "Khung Giáp Bọ Hung Cơ Khí Hoàng Kim",
            "+68 Máu, +56 Mana, +12 Giáp, +14% Sát thương, +8% Tốc đánh · Khung giáp cơ khí mô phỏng cánh cứng bọ hung cổ đại điều khiển cả binh đoàn cơ giới sa mạc (Trọn bộ: +30% Sát thương & Giảm 7% Sát thương nhận).",
            "body", "engineer_clockwork_scarab",
            {"bonus_hp": 68, "bonus_mana": 56, "defense": 12, "dmg_bonus": 0.14, "haste_bonus": 0.08},
            GLOW_GOLD,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "solar_gold", 3: "gold_core", 4: "bronze"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_clockwork_scarab",
            "Giáp Chân Trợ Lực Bọ Hung Cơ Khí",
            "+42 Máu, +8 Giáp, +17% Tốc chạy, +8% Tốc đánh · Giáp chân gắn pít-tông dây cót đồng bộ từng bước nhảy bứt phá giữa bão cát rực lửa (Trọn bộ: +30% Sát thương & +8.5 Mana/giây).",
            "legs", "engineer_clockwork_scarab",
            {"bonus_hp": 42, "defense": 8, "move_bonus": 0.17, "haste_bonus": 0.08},
            GLOW_GOLD,
            "greaves", {"greave_style": "servo", "relief": RELIEF_CHITIN},
            {1: "jade", 2: "solar_gold", 3: "gold_core", 4: "bronze"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=26.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # SET 04: khopesh_pharaoh_melee (Melee — 37 Giáp total, DR 0.05)
        # ======================================================================
        _armor_item(
            "helm_khopesh_pharaoh_melee",
            "Mũ Trùm Hoàng Kim Chiến Binh Đao Cong",
            "+50 Máu, +10 Giáp, +11% Sát thương, +8% Tốc đánh · Mũ trùm sọc xanh lam và vàng ròng đội rắn hổ mang thánh uy quyền thống lĩnh sa trường cát đỏ (Trọn bộ: +26% Sát thương Cận Chiến & Hút 4 Máu).",
            "head", "khopesh_pharaoh_melee",
            {"bonus_hp": 50, "defense": 10, "dmg_bonus": 0.11, "haste_bonus": 0.08},
            GLOW_FLAME,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "solar_gold", 2: "chrono_navy", 3: "flame_core", 4: "bronze"},
            EMI_SUN_FLAME, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_khopesh_pharaoh_helm,
        ),
        _armor_item(
            "chest_khopesh_pharaoh_melee",
            "Trọng Giáp Đao Cong Kim Tự Tháp",
            "+70 Máu, +12 Giáp, +13% Sát thương, Hút 2 Máu · Đại giáp lá vàng dày dặn nung trong nắng gắt sa mạc mang ngọn lửa bất diệt của vương triều cổ (Trọn bộ: +26% Sát thương & Giảm 5% Sát thương nhận).",
            "body", "khopesh_pharaoh_melee",
            {"bonus_hp": 70, "defense": 12, "dmg_bonus": 0.13, "lifesteal": 2},
            GLOW_FLAME,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "solar_gold", 2: "chrono_navy", 3: "flame_core", 4: "bronze"},
            EMI_SUN_FLAME, held_style="heavy", icon_yaw_deg=-14.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "greaves_khopesh_pharaoh_melee",
            "Ủng Giáp Đao Cong Kim Tự Tháp",
            "+42 Máu, +8 Giáp, +15% Tốc chạy, +8% Sát thương · Ủng chiến giáp tấm vàng ròng dẫm nát mọi phòng tuyến địch bằng sức nặng không gì cản nổi (Trọn bộ: +26% Sát thương & +16% Tốc đánh).",
            "legs", "khopesh_pharaoh_melee",
            {"bonus_hp": 42, "defense": 8, "move_bonus": 0.15, "dmg_bonus": 0.08},
            GLOW_FLAME,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "solar_gold", 2: "chrono_navy", 3: "flame_core", 4: "bronze"},
            EMI_SUN_FLAME, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 05: falcon_dune_ranger (Ranger — 32 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_falcon_dune_ranger",
            "Mặt Nạ Thần Ưng Cát Vàng",
            "+36 Máu, +8 Giáp, +12% Chí mạng, +9% Sát thương · Mặt nạ mỏ ưng đồng đỏ viền lông vũ cát vàng ngắm chuẩn mục tiêu từ bên kia cồn cát (Trọn bộ: +26% Sát thương Tầm Xa & +19% Chí mạng).",
            "head", "falcon_dune_ranger",
            {"bonus_hp": 36, "defense": 8, "crit_bonus": 0.12, "dmg_bonus": 0.09},
            GLOW_GOLD,
            "helm", {"helm_style": "knight", "relief": RELIEF_FEATHER_BARBS},
            {1: "parchment", 2: "copper", 3: "gold_core", 4: "leather_warm"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=34.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_falcon_dune_helm,
        ),
        _armor_item(
            "chest_falcon_dune_ranger",
            "Áo Choàng Thợ Săn Ưng Cát",
            "+50 Máu, +11 Giáp, +13% Sát thương, +9% Chí mạng · Áo choàng da thuộc viền đồng đỏ nhẹ bẫng giữ tư thế bắn hoàn hảo giữa gió sa mạc (Trọn bộ: +26% Sát thương & +17% Tốc chạy).",
            "body", "falcon_dune_ranger",
            {"bonus_hp": 50, "defense": 11, "dmg_bonus": 0.13, "crit_bonus": 0.09},
            GLOW_GOLD,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_FEATHER_BARBS},
            {1: "parchment", 2: "copper", 3: "gold_core", 4: "leather_warm"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_falcon_dune_ranger",
            "Ủng Lướt Thợ Săn Ưng Cát",
            "+32 Máu, +7 Giáp, +18% Tốc chạy, +7% Chí mạng · Ủng da cát vàng linh hoạt lướt nhanh trên đỉnh đụn cát không để lại dấu chân (Trọn bộ: +26% Sát thương & +19% Chí mạng).",
            "legs", "falcon_dune_ranger",
            {"bonus_hp": 32, "defense": 7, "move_bonus": 0.18, "crit_bonus": 0.07},
            GLOW_GOLD,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FEATHER_BARBS},
            {1: "parchment", 2: "copper", 3: "gold_core", 4: "leather_warm"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 06: helios_hierophant_mage (Mage — 30 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_helios_hierophant_mage",
            "Vương Miện Sừng Mặt Trời Đại Tư Tế",
            "+36 Máu, +76 Mana, +7 Giáp, -12% Hao Mana · Vương miện bạch ngọc vươn cặp sừng vàng nâng vầng nhật luân lam ngọc hội tụ pháp lực vô biên (Trọn bộ: +29% Sát thương Phép & +15.0 Mana/giây).",
            "head", "helios_hierophant_mage",
            {"bonus_hp": 36, "bonus_mana": 76, "defense": 7, "mana_discount": 0.12},
            GLOW_CYAN,
            "helm", {"helm_style": "crown", "relief": RELIEF_BROCADE},
            {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_helios_hierophant_helm,
        ),
        _armor_item(
            "chest_helios_hierophant_mage",
            "Pháp Bào Đại Tư Tế Lăng Kính",
            "+50 Máu, +96 Mana, +10 Giáp, +14% Sát thương, +8.0 Mana/giây · Pháp bào gấm trắng thêu chỉ vàng khảm lăng kính thái dương tuôn trào sóng ma lực (Trọn bộ: +29% Sát thương & -22% Hao Mana).",
            "body", "helios_hierophant_mage",
            {"bonus_hp": 50, "bonus_mana": 96, "defense": 10, "dmg_bonus": 0.14, "mp_regen": 8.0},
            GLOW_CYAN,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_MIRAGE_CYAN, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_helios_hierophant_mage",
            "Giáp Chân Đại Tư Tế Lăng Kính",
            "+32 Máu, +64 Mana, +7 Giáp, +15% Tốc chạy, -10% Hao Mana · Giáp chân thêu ấn thái dương dẫn dòng năng lượng quang học dọc theo từng bước tiến (Trọn bộ: +29% Sát thương & +15.0 Mana/giây).",
            "legs", "helios_hierophant_mage",
            {"bonus_hp": 32, "bonus_mana": 64, "defense": 7, "move_bonus": 0.15, "mana_discount": 0.10},
            GLOW_CYAN,
            "greaves", {"greave_style": "default", "relief": RELIEF_BROCADE},
            {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 07: anubis_automaton_summoner (Summoner — 33 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_anubis_automaton_summoner",
            "Mặt Nạ Cơ Khí Chó Rừng Lăng Mộ",
            "+36 Máu, +62 Mana, +8 Giáp, +1 Ô Linh Thú, +12% Sát thương · Mặt nạ chó rừng đá hoa cương viền vàng dựng cao đôi tai sắc bén đánh thức đoàn vệ binh cổ đại (Trọn bộ: +28% Sát thương & +2 Ô Linh Thú).",
            "head", "anubis_automaton_summoner",
            {"bonus_hp": 36, "bonus_mana": 62, "defense": 8, "summon_slots": 1, "dmg_bonus": 0.12},
            GLOW_VIOLET,
            "helm", {"helm_style": "horned", "relief": RELIEF_FLUTED_ARMOR},
            {1: "granite_slate", 2: "gold", 3: "void_core", 4: "chrono_navy"},
            EMI_ANUBIS_VIOLET, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_anubis_automaton_helm,
        ),
        _armor_item(
            "chest_anubis_automaton_summoner",
            "Giáp Lõi Linh Hồn Chó Rừng Lăng Mộ",
            "+52 Máu, +80 Mana, +11 Giáp, +2 Ô Linh Thú, +14% Sát thương · Chiến giáp khảm lõi linh hồn tím mở rộng khế ước triệu hồi binh đoàn người máy lăng mộ (Trọn bộ: +2 Ô Linh Thú & +13.0 Mana/giây).",
            "body", "anubis_automaton_summoner",
            {"bonus_hp": 52, "bonus_mana": 80, "defense": 11, "summon_slots": 2, "dmg_bonus": 0.14},
            GLOW_VIOLET,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "granite_slate", 2: "gold", 3: "void_core", 4: "chrono_navy"},
            EMI_ANUBIS_VIOLET, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_anubis_automaton_summoner",
            "Giáp Chân Cơ Khí Chó Rừng Lăng Mộ",
            "+32 Máu, +54 Mana, +8 Giáp, +1 Ô Linh Thú, +15% Tốc chạy · Giáp chân gắn trục trợ lực cổ dẫn dắt đoàn hộ vệ kim tự tháp lao vào trận địa (Trọn bộ: +28% Sát thương & +2 Ô Linh Thú).",
            "legs", "anubis_automaton_summoner",
            {"bonus_hp": 32, "bonus_mana": 54, "defense": 8, "summon_slots": 1, "move_bonus": 0.15},
            GLOW_VIOLET,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "granite_slate", 2: "gold", 3: "void_core", 4: "chrono_navy"},
            EMI_ANUBIS_VIOLET, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 08: scorpion_mirage_rogue (Rogue — 32 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_scorpion_mirage_rogue",
            "Mũ Trùm Đuôi Bọ Cạp Ảo Ảnh",
            "+34 Máu, +8 Giáp, +12% Chí mạng, -16% Hồi lướt · Mũ trùm cát đỏ đội mào đuôi bọ cạp đồng thau rỉ độc lục quang cho những nhát chém bất ngờ (Trọn bộ: +27% Sát thương Ám Sát & -25% Hồi lướt).",
            "head", "scorpion_mirage_rogue",
            {"bonus_hp": 34, "defense": 8, "crit_bonus": 0.12, "dash_cdr": 0.16},
            GLOW_LIME,
            "helm", {"helm_style": "hood", "relief": RELIEF_CHITIN},
            {1: "terracotta_brick", 2: "brass", 3: "lime_core", 4: "mahogany"},
            EMI_SCARAB_LIME, held_style="carry", icon_yaw_deg=-34.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_scorpion_mirage_helm,
        ),
        _armor_item(
            "chest_scorpion_mirage_rogue",
            "Giáp Vỏ Bọ Cạp Ảo Ảnh Cát",
            "+46 Máu, +11 Giáp, +13% Sát thương, +10% Chí mạng · Chiến giáp ghép vảy bọ cạp đỏ sa mạc ôm gọn thân mình, thoắt ẩn thoắt hiện giữa sóng nhiệt (Trọn bộ: +27% Sát thương & +20% Tốc chạy).",
            "body", "scorpion_mirage_rogue",
            {"bonus_hp": 46, "defense": 11, "dmg_bonus": 0.13, "crit_bonus": 0.10},
            GLOW_LIME,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_CHITIN},
            {1: "terracotta_brick", 2: "brass", 3: "lime_core", 4: "mahogany"},
            EMI_SCARAB_LIME, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_scorpion_mirage_rogue",
            "Ủng Bọ Cạp Lướt Ảo Ảnh",
            "+30 Máu, +7 Giáp, +20% Tốc chạy, -18% Hồi lướt · Ủng bọc khớp bọ cạp nhẹ như gió lốc giúp sát thủ áp sát và rút lui trong chớp mắt (Trọn bộ: +27% Sát thương & -25% Hồi lướt).",
            "legs", "scorpion_mirage_rogue",
            {"bonus_hp": 30, "defense": 7, "move_bonus": 0.20, "dash_cdr": 0.18},
            GLOW_LIME,
            "greaves", {"greave_style": "stride", "relief": RELIEF_CHITIN},
            {1: "terracotta_brick", 2: "brass", 3: "lime_core", 4: "mahogany"},
            EMI_SCARAB_LIME, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 09: sphinx_sunshield_paladin (Paladin Tank Cap — 40 Giáp, 0.17 DR)
        # ======================================================================
        _armor_item(
            "helm_sphinx_sunshield_paladin",
            "Mũ Thánh Giáp Bờm Sư Tử Nhân Sư",
            "+56 Máu, +11 Giáp, +3.2 Máu/giây · Mũ đại giáp bạch ngọc tỏa vòng hào quang bờm sư tử vàng ròng uy nghiêm canh giữ cửa Kim Tự Tháp (Trọn bộ: +7 Giáp, Giảm 10% Sát thương nhận & Phản đòn 55%).",
            "head", "sphinx_sunshield_paladin",
            {"bonus_hp": 56, "defense": 11, "hp_regen": 3.2},
            GLOW_GOLD,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "rose_gold"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
            build_fn=_sculpt_sphinx_sunshield_helm,
        ),
        _armor_item(
            "chest_sphinx_sunshield_paladin",
            "Đại Giáp Thánh Kỵ Sĩ Nhân Sư",
            "+80 Máu, +13 Giáp, Phản đòn 28%, Giảm 7% Sát thương nhận · Đại giáp tấm bạch ngọc khảm vàng hồng vững chãi như tượng Nhân Sư nghìn năm bất hoại (Trọn bộ: +7 Giáp & +5.0 Máu/giây).",
            "body", "sphinx_sunshield_paladin",
            {"bonus_hp": 80, "defense": 13, "thorns_pct": 0.28, "dmg_reduction": 0.07},
            GLOW_GOLD,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "rose_gold"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_sphinx_sunshield_paladin",
            "Ủng Giáp Thánh Kỵ Sĩ Nhân Sư",
            "+52 Máu, +9 Giáp, +13% Tốc chạy, Phản đòn 22% · Ủng tấm pháo đài bạch ngọc đứng sừng sững giữa tâm bão cát cuồng nộ (Trọn bộ: +7 Giáp & Phản đòn 55%).",
            "legs", "sphinx_sunshield_paladin",
            {"bonus_hp": 52, "defense": 9, "move_bonus": 0.13, "thorns_pct": 0.22},
            GLOW_GOLD,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "rose_gold"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 10: sistrum_oasis_bard (Bard — 28 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_sistrum_oasis_bard",
            "Vương Miện Liên Hoa Ốc Đảo",
            "+32 Máu, +48 Mana, +7 Giáp, +11% Tốc đánh · Vương miện vàng hồng nở ba cánh sen sông cổ gắn chuông lắc khuếch đại khúc ca hồi sinh giữa sa mạc (Trọn bộ: +24% Sát thương, +19% Tốc đánh & +18% Tốc chạy).",
            "head", "sistrum_oasis_bard",
            {"bonus_hp": 32, "bonus_mana": 48, "defense": 7, "haste_bonus": 0.11},
            GLOW_MAGENTA,
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "rose_gold", 2: "usagi_cream", 3: "magenta_core", 4: "chrono_teal"},
            EMI_LOTUS_MAGENTA, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_sistrum_oasis_helm,
        ),
        _armor_item(
            "chest_sistrum_oasis_bard",
            "Lễ Phục Chuông Lắc Ốc Đảo",
            "+44 Máu, +68 Mana, +9 Giáp, +12% Sát thương, +10% Tốc đánh · Lễ phục dệt lụa kem viền vàng hồng rung lên thanh âm ngân nga tiếp sức toàn đội (Trọn bộ: +4.8 Máu/giây & +9.0 Mana/giây).",
            "body", "sistrum_oasis_bard",
            {"bonus_hp": 44, "bonus_mana": 68, "defense": 9, "dmg_bonus": 0.12, "haste_bonus": 0.10},
            GLOW_MAGENTA,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "rose_gold", 2: "usagi_cream", 3: "magenta_core", 4: "chrono_teal"},
            EMI_LOTUS_MAGENTA, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_sistrum_oasis_bard",
            "Ủng Vũ Điệu Ốc Đảo Hoa Sen",
            "+30 Máu, +46 Mana, +7 Giáp, +17% Tốc chạy, +9% Tốc đánh · Ủng vũ điệu êm nhẹ hòa nhịp cùng tiếng chuông lắc thánh điện dưới trăng sa mạc (Trọn bộ: +24% Sát thương & +19% Tốc đánh).",
            "legs", "sistrum_oasis_bard",
            {"bonus_hp": 30, "bonus_mana": 46, "defense": 7, "move_bonus": 0.17, "haste_bonus": 0.09},
            GLOW_MAGENTA,
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "rose_gold", 2: "usagi_cream", 3: "magenta_core", 4: "chrono_teal"},
            EMI_LOTUS_MAGENTA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # SET 11: embalmer_canopic_alchemist (Alchemist/Necro — 31 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_embalmer_canopic_alchemist",
            "Mặt Nạ Giả Kim Hũ Thiêng Xác Ướp",
            "+38 Máu, +40 Mana, +8 Giáp, +18% Hiệu lực Bình Thuốc · Mặt nạ vải lanh quấn khung đồng gắn bầu lọc hương liệu và kính lục bảo chưng cất cổ dược (Trọn bộ: +26% Sát thương, +38% Hiệu lực Bình Thuốc & Hút 3 Máu).",
            "head", "embalmer_canopic_alchemist",
            {"bonus_hp": 38, "bonus_mana": 40, "defense": 8, "potion_boost": 0.18},
            GLOW_LIME,
            "helm", {"helm_style": "goggles", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "ivory_bone"},
            EMI_SCARAB_LIME, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_embalmer_canopic_helm,
        ),
        _armor_item(
            "chest_embalmer_canopic_alchemist",
            "Áo Giáp Lò Chưng Cất Hũ Thiêng",
            "+54 Máu, +54 Mana, +10 Giáp, +13% Sát thương, +2.8 Máu/giây · Áo giáp giả kim tích hợp bình chưng cất tinh dầu trường sinh từ hầm mộ cổ (Trọn bộ: +26% Sát thương & +38% Hiệu lực Bình Thuốc).",
            "body", "embalmer_canopic_alchemist",
            {"bonus_hp": 54, "bonus_mana": 54, "defense": 10, "dmg_bonus": 0.13, "hp_regen": 2.8},
            GLOW_LIME,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "ivory_bone"},
            EMI_SCARAB_LIME, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_embalmer_canopic_alchemist",
            "Giáp Chân Giả Kim Hũ Thiêng",
            "+34 Máu, +36 Mana, +7 Giáp, +15% Tốc chạy, Hút 2 Máu · Giáp chân bọc dải vải yểm bùa cổ dẫn truyền nhựa thảo dược hồi phục sinh lực (Trọn bộ: +38% Hiệu lực Bình Thuốc & +4.2 Máu/giây).",
            "legs", "embalmer_canopic_alchemist",
            {"bonus_hp": 34, "bonus_mana": 36, "defense": 7, "move_bonus": 0.15, "lifesteal": 2},
            GLOW_LIME,
            "greaves", {"greave_style": "default", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "ivory_bone"},
            EMI_SCARAB_LIME, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 12: sundial_obelisk_chrono (Chronomancer — 34 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_sundial_obelisk_chrono",
            "Mũ Kim Bóng Nắng Đồng Hồ Mặt Trời",
            "+40 Máu, +68 Mana, +8 Giáp, +11% Tốc đánh, -11% Hao Mana · Mũ lam tinh tú gắn kim tam giác vàng đón bóng nắng và vòng cung nhật quỹ xoay chuyển dòng thời gian (Trọn bộ: +27% Sát thương & +20% Tốc đánh).",
            "head", "sundial_obelisk_chrono",
            {"bonus_hp": 40, "bonus_mana": 68, "defense": 8, "haste_bonus": 0.11, "mana_discount": 0.11},
            GLOW_VIOLET,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "starlight_blue", 2: "solar_gold", 3: "void_core", 4: "glass_ice"},
            EMI_ANUBIS_VIOLET, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_sundial_obelisk_helm,
        ),
        _armor_item(
            "chest_sundial_obelisk_chrono",
            "Chiến Giáp Nhật Quỹ Cự Tháp",
            "+56 Máu, +86 Mana, +11 Giáp, +14% Sát thương, +7.6 Mana/giây · Chiến giáp khảm lõi nhật quỹ tím làm chậm mọi đòn tấn công xung quanh người mặc (Trọn bộ: +27% Sát thương & -23% Hồi lướt).",
            "body", "sundial_obelisk_chrono",
            {"bonus_hp": 56, "bonus_mana": 86, "defense": 11, "dmg_bonus": 0.14, "mp_regen": 7.6},
            GLOW_VIOLET,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "starlight_blue", 2: "solar_gold", 3: "void_core", 4: "glass_ice"},
            EMI_ANUBIS_VIOLET, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_sundial_obelisk_chrono",
            "Giáp Chân Thời Không Nhật Quỹ",
            "+36 Máu, +54 Mana, +8 Giáp, +16% Tốc chạy, -15% Hồi lướt · Giáp chân cơ khí dẫn bước nhảy xuyên qua những khoảng dừng cát thời gian sa mạc (Trọn bộ: +20% Tốc đánh & -20% Hao Mana).",
            "legs", "sundial_obelisk_chrono",
            {"bonus_hp": 36, "bonus_mana": 54, "defense": 8, "move_bonus": 0.16, "dash_cdr": 0.15},
            GLOW_VIOLET,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "starlight_blue", 2: "solar_gold", 3: "void_core", 4: "glass_ice"},
            EMI_ANUBIS_VIOLET, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # 15 ENGINEER SOLAR-PYRAMID ACCESSORIES & WINGS/JETPACKS (#37 .. #51)
        # Strict turret_slots cap: EXACTLY 3 accessories (+1 each):
        #   acc_pyramid_command_ankh (+1), acc_scarab_optic_goggles (+1),
        #   acc_obelisk_capacitor_belt (+1).
        # Engineer Solar Wings / Scarab Jetpack (2 of 4, ALL wing_tier == 3):
        #   acc_golden_scarab_jetpack (Bậc 3), acc_helios_mirror_glider_wings (Bậc 3).
        # ======================================================================
        _acc_item(
            "acc_pyramid_command_ankh",
            "Ấn Chìa Khóa Mặt Trời Chỉ Huy Cự Tháp",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +20% Sát thương & +12% Tốc đánh từ ấn chìa khóa sự sống treo xích vàng kết nối toàn bộ lưới pháo Kim Tự Tháp!",
            {"turret_slots": 1, "dmg_bonus": 0.20, "haste_bonus": 0.12},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "brass", 2: "solar_gold", 3: "cyan_core", 4: "terracotta_brick"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_pyramid_command_ankh,
        ),
        _acc_item(
            "acc_scarab_optic_goggles",
            "Kính Bọ Hung Cảm Biến Thái Dương",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +16% Sát thương & +14% Chí mạng nhờ kính lục giác đa tròng quét xuyên bão cát và ảo ảnh sa mạc!",
            {"turret_slots": 1, "dmg_bonus": 0.16, "crit_bonus": 0.14},
            GLOW_GOLD,
            "emblem_ring", {"form": "monocle"},
            {1: "jade", 2: "solar_gold", 3: "gold_core", 4: "bronze"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_scarab_optic_goggles,
        ),
        _acc_item(
            "acc_obelisk_capacitor_belt",
            "Đai Tụ Điện Cột Đá Thái Dương",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +18% Tốc đánh & +15% Sát thương khi khóa cột đá và hai ống tụ hổ phách truyền xung quang năng liên tục!",
            {"turret_slots": 1, "haste_bonus": 0.18, "dmg_bonus": 0.15},
            GLOW_GOLD,
            "emblem_ring", {"form": "medallion"},
            {1: "solar_gold", 2: "copper", 3: "gold_core", 4: "parchment"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_obelisk_capacitor_belt,
        ),
        _acc_item(
            "acc_golden_scarab_jetpack",
            "Ba Lô Phản Lực Bọ Hung Hoàng Kim",
            "Phụ kiện Bay Kỹ Sư (Bậc 3 Tế Đàn Cổ): Cặp cánh cứng bọ hung ngọc bích mở rộng trên hai ống phản lực đồng thau, Nhảy Đôi, +34% Tốc chạy, +14% Tốc đánh & +7 Giáp!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.34, "haste_bonus": 0.14, "defense": 7},
            GLOW_FLAME,
            "wings", {"jetpack": True, "relief": RELIEF_CHITIN},
            {1: "jade", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            EMI_SUN_FLAME, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_golden_scarab_jetpack,
        ),
        _acc_item(
            "acc_helios_mirror_glider_wings",
            "Đôi Cánh Lăng Kính Gương Thái Dương",
            "Phụ kiện Bay Kỹ Sư (Bậc 3 Tế Đàn Cổ): Đôi cánh buồm gương thái dương xếp tầng hội tụ tia sáng lam đẩy người bay vút lên trời, Nhảy Đôi, +35% Tốc chạy, +15% Sát thương & +13% Chí mạng!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.35, "dmg_bonus": 0.15, "crit_bonus": 0.13},
            GLOW_CYAN,
            "wings", {"jetpack": False, "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_teal", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
            EMI_MIRAGE_CYAN, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_helios_mirror_glider_wings,
        ),
        _acc_item(
            "acc_mirage_quartz_sextant",
            "Kính Lục Phân Thạch Anh Ảo Ảnh",
            "Phụ kiện Kỹ Sư: +20% Chí mạng, +15% Sát thương & +10% Tốc đánh nhờ kính lục phân sa thạch đo góc nắng chính xác từng tấc!",
            {"crit_bonus": 0.20, "dmg_bonus": 0.15, "haste_bonus": 0.10},
            GLOW_CYAN,
            "emblem_ring", {"form": "watch"},
            {1: "parchment", 2: "solar_gold", 3: "cyan_core", 4: "bronze"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_mirage_quartz_sextant,
        ),
        _acc_item(
            "acc_solar_capacitor_backpack",
            "Bình Tụ Quang Năng Sa Mạc",
            "Phụ kiện Kỹ Sư: +80 Mana tối đa, +10.0 Mana/giây Hồi Mana, -21% Hao Mana & +10% Tốc đánh tích trữ trực tiếp nắng gắt sa mạc thành điện năng!",
            {"bonus_mana": 80, "mp_regen": 10.0, "mana_discount": 0.21, "haste_bonus": 0.10},
            GLOW_GOLD,
            "emblem_ring", {"form": "medallion"},
            {1: "copper", 2: "solar_gold", 3: "gold_core", 4: "terracotta_brick"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_solar_capacitor_backpack,
        ),
        _acc_item(
            "acc_sandstone_drill_gauntlet",
            "Găng Khoan Đá Sa Thạch Cơ Khí",
            "Phụ kiện Kỹ Sư: +48% Sức đào khoáng sản, +16% Tốc đánh, +11% Tốc chạy & +10% Chí mạng nghiền nát tường đá Kim Tự Tháp cổ!",
            {"mine_bonus": 0.48, "haste_bonus": 0.16, "move_bonus": 0.11, "crit_bonus": 0.10},
            GLOW_GOLD,
            "emblem_ring", {"form": "medallion"},
            {1: "bronze", 2: "brass", 3: "gold_core", 4: "granite_slate"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_sandstone_drill_gauntlet,
        ),
        _acc_item(
            "acc_dune_piston_boots",
            "Ủng Pít-Tông Vượt Cồn Cát",
            "Phụ kiện Kỹ Sư: +26% Tốc chạy, -22% Hồi lướt, +34% Sức đào khoáng sản & +7 Giáp với đế đinh và ống giảm chấn vượt bão cát!",
            {"move_bonus": 0.26, "dash_cdr": 0.22, "mine_bonus": 0.34, "defense": 7},
            GLOW_FLAME,
            "emblem_ring", {"form": "boot"},
            {1: "bronze", 2: "brass", 3: "flame_core", 4: "leather_dark"},
            EMI_SUN_FLAME, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_dune_piston_boots,
        ),
        _acc_item(
            "acc_scarab_wing_sandals",
            "Giày Xăng-Đan Cánh Bọ Hung Phản Lực",
            "Phụ kiện Kỹ Sư: +29% Tốc chạy, Mở khóa Nhảy Đôi nhờ đôi cánh bọ hung lam vàng quạt gió sa mạc, -23% Hồi lướt & +6 Giáp!",
            {"move_bonus": 0.29, "double_jump": 1, "dash_cdr": 0.23, "defense": 6},
            GLOW_CYAN,
            "emblem_ring", {"form": "boot"},
            {1: "chrono_teal", 2: "solar_gold", 3: "cyan_core", 4: "leather_warm"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_scarab_wing_sandals,
        ),
        _acc_item(
            "acc_sunbeam_prism_ram_buckler",
            "Khiên Lăng Kính Lục Giác Xung Kích",
            "Phụ kiện Kỹ Sư: +10 Giáp, -25% Hồi lướt, Giảm 6% Sát thương nhận & húc văng kẻ địch bằng mũi chóp Kim Tự Tháp gây 60 Sát thương quang xung!",
            {"defense": 10, "dash_bash": 60, "dash_cdr": 0.25, "dmg_reduction": 0.06},
            GLOW_CYAN,
            "shield_acc", {"shape": "buckler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "chrono_navy", 3: "cyan_core", 4: "solar_gold"},
            EMI_MIRAGE_CYAN, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_sunbeam_prism_ram_buckler,
        ),
        _acc_item(
            "acc_obelisk_monolith_aegis",
            "Đại Khiên Bia Đá Khắc Mạch Thái Dương",
            "Phụ kiện Phòng Thủ Kỹ Sư: +12 Giáp, +70 Máu, Giảm 8% Sát thương nhận & Phản đòn 36% chấn động từ khối bia đá sa thạch bọc vàng!",
            {"defense": 12, "bonus_hp": 70, "dmg_reduction": 0.08, "thorns_pct": 0.36},
            GLOW_CYAN,
            "shield_acc", {"shape": "aegis", "relief": RELIEF_VORONOI_BASALT},
            {1: "parchment", 2: "solar_gold", 3: "cyan_core", 4: "bronze"},
            EMI_MIRAGE_CYAN, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_obelisk_monolith_aegis,
        ),
        _acc_item(
            "acc_khopesh_barbed_pauldron",
            "Giáp Vai Lưỡi Liềm Đao Cong Thái Dương",
            "Phụ kiện Kỹ Sư: +10 Giáp, +75 Máu, hồi +4.2 Máu/giây & Giảm 6% Sát thương nhận nhờ tầng giáp vai nạm cặp lưỡi liềm vàng ròng!",
            {"defense": 10, "bonus_hp": 75, "hp_regen": 4.2, "dmg_reduction": 0.06},
            GLOW_GOLD,
            "shield_acc", {"shape": "heater"},
            {1: "bronze", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_khopesh_barbed_pauldron,
        ),
        _acc_item(
            "acc_amber_heat_vambrace",
            "Vòng Tay Tụ Nhiệt Hổ Phách",
            "Phụ kiện Kỹ Sư: +17% Sát thương, Hút 3 Máu, +14% Tốc đánh & hồi +2.8 Máu/giây chuyển hóa sức nóng sa mạc qua vòng ống đồng vàng!",
            {"dmg_bonus": 0.17, "lifesteal": 3, "haste_bonus": 0.14, "hp_regen": 2.8},
            GLOW_FLAME,
            "emblem_ring", {"form": "medallion"},
            {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
            EMI_SUN_FLAME, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_amber_heat_vambrace,
        ),
        _acc_item(
            "acc_scarab_royal_signet",
            "Nhẫn Ấn Bọ Hung Hoàng Gia",
            "Phụ kiện Kỹ Sư: +18% Tốc đánh, +8.5 Mana/giây Hồi Mana, hồi +3.2 Máu/giây & -16% Hao Mana từ tượng bọ hung ngọc lam đẩy vầng thái dương!",
            {"haste_bonus": 0.18, "mp_regen": 8.5, "hp_regen": 3.2, "mana_discount": 0.16},
            GLOW_GOLD,
            "emblem_ring", {"form": "ring"},
            {1: "solar_gold", 2: "jade", 3: "gold_core", 4: "bronze"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=16.0, icon_tilt_deg=-10.0,
            build_fn=_sculpt_scarab_royal_signet,
        ),

        # ======================================================================
        # 15 MULTI-CLASS SOLAR PYRAMID / MIRAGE ACCESSORIES & WINGS (#52 .. #66)
        # Covers ALL 10 non-Engineer classes (melee, ranger, mage, summoner,
        # rogue, paladin, bard, alchemist, reaper, chronomancer)
        # + 3 Desert Utility/Ward/Auto-Mana + 2x Tier-3 Solar/Mirage Wings
        # ======================================================================
        _acc_item(
            "acc_khopesh_war_brooch",
            "Huy Hiệu Song Đao Cong Vàng Ròng",
            "Phụ kiện Chiến Binh: +20% Sát thương, Hút 3 Máu cận chiến, +13% Tốc đánh & +7 Giáp từ cặp đao cong bắt chéo quanh viên hồng ngọc mặt trời!",
            {"dmg_bonus": 0.20, "lifesteal": 3, "haste_bonus": 0.13, "defense": 7},
            GLOW_RUBY,
            "emblem_ring", {"form": "medallion"},
            {1: "bronze", 2: "solar_gold", 3: "crimson_core", 4: "mahogany"},
            EMI_PHARAOH_RUBY, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_khopesh_war_brooch,
        ),
        _acc_item(
            "acc_horus_falcon_scope",
            "Ống Ngắm Mắt Thần Ưng Cát Vàng",
            "Phụ kiện Xạ Thủ: +21% Chí mạng, +17% Sát thương tầm xa & +13% Tốc chạy dẫn chuẩn mọi phát bắn xuyên qua màn bụi cát chói chang!",
            {"crit_bonus": 0.21, "dmg_bonus": 0.17, "move_bonus": 0.13},
            GLOW_GOLD,
            "emblem_ring", {"form": "monocle"},
            {1: "copper", 2: "solar_gold", 3: "gold_core", 4: "chrono_teal"},
            EMI_SOLAR_GOLD, held_style="carry", icon_yaw_deg=-34.0, icon_pitch_deg=11.0, icon_tilt_deg=10.0,
            build_fn=_sculpt_horus_falcon_scope,
        ),
        _acc_item(
            "acc_helios_lotus_ring",
            "Nhẫn Liên Hoa Thái Dương Lăng Kính",
            "Phụ kiện Pháp Sư: +80 Mana tối đa, -22% Hao Mana, +10.0 Mana/giây Hồi Mana & +15% Sát thương phép từ đóa sen bạch ngọc nâng tinh thể lam!",
            {"bonus_mana": 80, "mana_discount": 0.22, "mp_regen": 10.0, "dmg_bonus": 0.15},
            GLOW_CYAN,
            "emblem_ring", {"form": "ring"},
            {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=12.0, icon_tilt_deg=8.0,
            build_fn=_sculpt_helios_lotus_ring,
        ),
        _acc_item(
            "acc_anubis_jackal_collar",
            "Vòng Cổ Chó Rừng Lăng Mộ Cơ Khí",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +19% Sát thương triệu hồi & +8.0 Mana/giây Hồi Mana hiệu lệnh đội quân tượng đá kim tự tháp!",
            {"summon_slots": 2, "dmg_bonus": 0.19, "mp_regen": 8.0},
            GLOW_VIOLET,
            "emblem_ring", {"form": "medallion"},
            {1: "granite_slate", 2: "gold", 3: "void_core", 4: "chrono_navy"},
            EMI_ANUBIS_VIOLET, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_anubis_jackal_collar,
        ),
        _acc_item(
            "acc_scorpion_stinger_clasp",
            "Khóa Áo Đuôi Bọ Cạp Ảo Ảnh",
            "Phụ kiện Sát Thủ: +19% Chí mạng, -29% Hồi lướt & +19% Tốc chạy tung ra những cú đâm tẩm nọc lục quang nhanh hơn bóng nắng!",
            {"crit_bonus": 0.19, "dash_cdr": 0.29, "move_bonus": 0.19},
            GLOW_LIME,
            "emblem_ring", {"form": "medallion"},
            {1: "terracotta_brick", 2: "brass", 3: "lime_core", 4: "mahogany"},
            EMI_SCARAB_LIME, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_scorpion_stinger_clasp,
        ),
        _acc_item(
            "acc_sphinx_wing_kite",
            "Khiên Cánh Nhân Sư Kim Tự Tháp",
            "Phụ kiện Thánh Kỵ Sĩ: +12 Giáp, +70 Máu, Phản đòn 44% & Giảm 8% Sát thương nhận dưới đôi cánh Nhân Sư mạ vàng che chở!",
            {"defense": 12, "bonus_hp": 70, "thorns_pct": 0.44, "dmg_reduction": 0.08},
            GLOW_GOLD,
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "rose_gold"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_sphinx_wing_kite,
        ),
        _acc_item(
            "acc_oasis_sistrum_pendant",
            "Dây Chuyền Chuông Lắc Ốc Đảo",
            "Phụ kiện Nhạc Sư: +20% Tốc đánh, +17% Sát thương, +16% Tốc chạy & hồi +3.4 Máu/giây ngân vang điệu nhạc thánh điện giữa ốc đảo xanh!",
            {"haste_bonus": 0.20, "dmg_bonus": 0.17, "move_bonus": 0.16, "hp_regen": 3.4},
            GLOW_MAGENTA,
            "emblem_ring", {"form": "medallion"},
            {1: "rose_gold", 2: "usagi_cream", 3: "magenta_core", 4: "chrono_teal"},
            EMI_LOTUS_MAGENTA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_oasis_sistrum_pendant,
        ),
        _acc_item(
            "acc_canopic_alembic_sash",
            "Đai Hũ Thiêng Chưng Cất Sa Mạc",
            "Phụ kiện Giả Kim Sư: +46% Hiệu lực Bình Thuốc, hồi +4.6 Máu/giây, +16% Sát thương & +11% Tốc đánh cô đặc cổ dược trường sinh!",
            {"potion_boost": 0.46, "hp_regen": 4.6, "dmg_bonus": 0.16, "haste_bonus": 0.11},
            GLOW_LIME,
            "emblem_ring", {"form": "medallion"},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_warm"},
            EMI_SCARAB_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_canopic_alembic_sash,
        ),
        _acc_item(
            "acc_pharaoh_crypt_signet",
            "Nhẫn Lăng Mộ Tử Thần Cổ Đại",
            "Phụ kiện Tử Thần: +20% Sát thương, +16% Chí mạng, Hút 3 Máu & +12% Tốc đánh thu hoạch linh hồn lạc lối dưới hầm mộ Kim Tự Tháp!",
            {"dmg_bonus": 0.20, "crit_bonus": 0.16, "lifesteal": 3, "haste_bonus": 0.12},
            GLOW_CYAN,
            "emblem_ring", {"form": "ring"},
            {1: "ivory_bone", 2: "solar_gold", 3: "cyan_core", 4: "abyssal_slate"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_pharaoh_crypt_signet,
        ),
        _acc_item(
            "acc_sun_pocket_chronometer",
            "Đồng Hồ Thái Dương Bỏ Túi Cổ Đại",
            "Phụ kiện Thời Không: +19% Tốc đánh, -19% Hao Mana, -26% Hồi lướt & +65 Mana tối đa với nắp lật vàng và kim bóng nắng quay ngược thời gian!",
            {"haste_bonus": 0.19, "mana_discount": 0.19, "dash_cdr": 0.26, "bonus_mana": 65},
            GLOW_VIOLET,
            "emblem_ring", {"form": "watch"},
            {1: "solar_gold", 2: "bronze", 3: "void_core", 4: "starlight_blue"},
            EMI_ANUBIS_VIOLET, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_sun_pocket_chronometer,
        ),
        _acc_item(
            "acc_sandskiff_spur_boots",
            "Ủng Mũi Thuyền Cát Lướt Bão",
            "Phụ kiện Cơ Động: +26% Tốc chạy, -27% Hồi lướt, +6 Giáp & húc văng kẻ địch gây 50 Sát thương luồng cát xoáy!",
            {"move_bonus": 0.26, "dash_cdr": 0.27, "dash_bash": 50, "defense": 6},
            GLOW_FLAME,
            "emblem_ring", {"form": "boot"},
            {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "leather_dark"},
            EMI_SUN_FLAME, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_sandskiff_spur_boots,
        ),
        _acc_item(
            "acc_pyramid_capstone_bulwark",
            "Khiên Đỉnh Kim Tự Tháp Vàng Ròng",
            "Phụ kiện Hộ Vệ: +11 Giáp, +60 Máu, Phản đòn 38% & hồi +3.8 Máu/giây nhờ khối chóp tam giác bậc thang tụ ánh nắng thành hào quang bảo hộ!",
            {"defense": 11, "bonus_hp": 60, "thorns_pct": 0.38, "hp_regen": 3.8},
            GLOW_GOLD,
            "shield_acc", {"shape": "heater", "relief": RELIEF_VORONOI_BASALT},
            {1: "parchment", 2: "solar_gold", 3: "gold_core", 4: "bronze"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_pyramid_capstone_bulwark,
        ),
        _acc_item(
            "acc_oasis_censer_amphora",
            "Lư Hương Bình Gốm Ốc Đảo Dẫn Ma Lực",
            "Phụ kiện Pháp Lực: +80 Mana tối đa, -21% Hao Mana, +8.5 Mana/giây Hồi Mana & Tự động uống Bình Mana khi cạn năng lượng!",
            {"bonus_mana": 80, "auto_mana": 1, "mana_discount": 0.21, "mp_regen": 8.5},
            GLOW_CYAN,
            "emblem_ring", {"form": "medallion"},
            {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "chrono_teal"},
            EMI_MIRAGE_CYAN, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_oasis_censer_amphora,
        ),
        _acc_item(
            "acc_pharaoh_falcon_solar_wings",
            "Đôi Cánh Thần Ưng Thái Dương Hoàng Kim",
            "Phụ kiện Bay Đa Hệ (Bậc 3 Tế Đàn Cổ): Đôi cánh lông vũ xanh lưu ly khảm vàng ròng và nhật luân uy nghi, Nhảy Đôi, +35% Tốc chạy, +16% Sát thương, +15% Chí mạng & -22% Hồi lướt!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.35, "dmg_bonus": 0.16, "crit_bonus": 0.15, "dash_cdr": 0.22},
            GLOW_GOLD,
            "wings", {"jetpack": False, "relief": RELIEF_FEATHER_BARBS},
            {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
            EMI_SOLAR_GOLD, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_pharaoh_falcon_solar_wings,
        ),
        _acc_item(
            "acc_mirage_sandstorm_thruster_wings",
            "Đôi Cánh Phản Lực Bão Cát Ảo Ảnh",
            "Phụ kiện Bay Đa Hệ (Bậc 3 Tế Đàn Cổ): Đôi cánh lưỡi liềm cát đỏ lắp tua-bin xoáy lốc lửa hổ phách, Nhảy Đôi, +36% Tốc chạy, +15% Tốc đánh, +14% Sát thương & -21% Hồi lướt!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.36, "haste_bonus": 0.15, "dmg_bonus": 0.14, "dash_cdr": 0.21},
            GLOW_FLAME,
            "wings", {"jetpack": True, "relief": RELIEF_SCALES},
            {1: "terracotta_brick", 2: "aether_violet", 3: "flame_core", 4: "bronze"},
            EMI_SUN_FLAME, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_mirage_sandstorm_thruster_wings,
        ),
    ]

    # ==========================================================================
    # 66 UNIQUE CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS · 66 UNIQUE SIGNATURES)
    # Every recipe uses 4 ingredients (>= 3 -> ZERO 2-ingredient collisions with Part C!)
    # Allowed ingredients ONLY: existing GameData items + 8 Batch 07 Part C materials:
    #   mat_solar_brass_ingot, mat_sandstone_runestone, mat_helios_mirror_prism,
    #   mat_scarab_clockwork_core, mat_amber_sun_capacitor, mat_obelisk_circuit_tablet,
    #   mat_pharaoh_gold_foil, mat_mirage_quartz_lens
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_solar_pyramid
        _recipe("helm_engineer_solar_pyramid", "station_furnace", {"mat_solar_brass_ingot": 4, "mat_sandstone_runestone": 3, "mat_mirage_quartz_lens": 2, "item_lens": 2}),
        _recipe("chest_engineer_solar_pyramid", "station_furnace", {"mat_solar_brass_ingot": 6, "mat_sandstone_runestone": 5, "mat_pharaoh_gold_foil": 3, "mat_boiler_plate": 3}),
        _recipe("greaves_engineer_solar_pyramid", "station_furnace", {"mat_solar_brass_ingot": 5, "mat_sandstone_runestone": 4, "mat_scarab_clockwork_core": 2, "mat_steam_piston": 2}),

        # Set 02: engineer_mirage_prism
        _recipe("helm_engineer_mirage_prism", "station_workbench", {"mat_helios_mirror_prism": 4, "mat_mirage_quartz_lens": 3, "mat_solar_brass_ingot": 4, "mat_optic_crystal": 2}),
        _recipe("chest_engineer_mirage_prism", "station_workbench", {"mat_helios_mirror_prism": 6, "mat_pharaoh_gold_foil": 4, "mat_solar_brass_ingot": 5, "mat_prism_mirror": 3}),
        _recipe("greaves_engineer_mirage_prism", "station_workbench", {"mat_helios_mirror_prism": 4, "mat_scarab_clockwork_core": 2, "mat_solar_brass_ingot": 4, "mat_clockwork_spring": 3}),

        # Set 03: engineer_clockwork_scarab
        _recipe("helm_engineer_clockwork_scarab", "station_altar", {"mat_scarab_clockwork_core": 4, "mat_obelisk_circuit_tablet": 3, "mat_mirage_quartz_lens": 2, "mat_living_amber_lens": 2}),
        _recipe("chest_engineer_clockwork_scarab", "station_altar", {"mat_scarab_clockwork_core": 5, "mat_obelisk_circuit_tablet": 4, "mat_pharaoh_gold_foil": 5, "mat_solar_crucible_core": 2}),
        _recipe("greaves_engineer_clockwork_scarab", "station_altar", {"mat_scarab_clockwork_core": 4, "mat_obelisk_circuit_tablet": 3, "mat_amber_sun_capacitor": 3, "mat_servo_motor": 3}),

        # Set 04: khopesh_pharaoh_melee
        _recipe("helm_khopesh_pharaoh_melee", "station_furnace", {"mat_pharaoh_gold_foil": 5, "mat_solar_brass_ingot": 5, "mat_amber_sun_capacitor": 3, "mat_furnace_lens": 2}),
        _recipe("chest_khopesh_pharaoh_melee", "station_furnace", {"mat_pharaoh_gold_foil": 7, "mat_solar_brass_ingot": 6, "mat_sandstone_runestone": 5, "mat_obsidian_plate": 4}),
        _recipe("greaves_khopesh_pharaoh_melee", "station_furnace", {"mat_pharaoh_gold_foil": 5, "mat_solar_brass_ingot": 5, "mat_sandstone_runestone": 4, "mat_forge_hydraulic_piston": 2}),

        # Set 05: falcon_dune_ranger
        _recipe("helm_falcon_dune_ranger", "station_workbench", {"mat_mirage_quartz_lens": 3, "mat_solar_brass_ingot": 4, "mat_pharaoh_gold_foil": 3, "mat_boreal_lens": 2}),
        _recipe("chest_falcon_dune_ranger", "station_workbench", {"mat_sandstone_runestone": 5, "mat_pharaoh_gold_foil": 4, "mat_amber_sun_capacitor": 3, "mat_chitin_plate": 3}),
        _recipe("greaves_falcon_dune_ranger", "station_workbench", {"mat_solar_brass_ingot": 4, "mat_scarab_clockwork_core": 2, "mat_sandstone_runestone": 3, "mat_chitin_leaf_spring": 3}),

        # Set 06: helios_hierophant_mage
        _recipe("helm_helios_hierophant_mage", "station_altar", {"mat_helios_mirror_prism": 4, "mat_amber_sun_capacitor": 4, "mat_pharaoh_gold_foil": 3, "mat_prism_lens": 2}),
        _recipe("chest_helios_hierophant_mage", "station_altar", {"mat_helios_mirror_prism": 6, "mat_obelisk_circuit_tablet": 3, "mat_pharaoh_gold_foil": 4, "item_bar_aether": 5}),
        _recipe("greaves_helios_hierophant_mage", "station_altar", {"mat_helios_mirror_prism": 4, "mat_amber_sun_capacitor": 3, "mat_mirage_quartz_lens": 2, "mat_clockwork_escapement": 2}),

        # Set 07: anubis_automaton_summoner
        _recipe("helm_anubis_automaton_summoner", "station_altar", {"mat_obelisk_circuit_tablet": 4, "mat_sandstone_runestone": 4, "mat_scarab_clockwork_core": 3, "mat_cyber_sensor": 2}),
        _recipe("chest_anubis_automaton_summoner", "station_altar", {"mat_obelisk_circuit_tablet": 5, "mat_scarab_clockwork_core": 4, "mat_pharaoh_gold_foil": 4, "item_soul_ectoplasm": 5}),
        _recipe("greaves_anubis_automaton_summoner", "station_altar", {"mat_obelisk_circuit_tablet": 4, "mat_scarab_clockwork_core": 3, "mat_sandstone_runestone": 3, "mat_hellfire_servo": 2}),

        # Set 08: scorpion_mirage_rogue
        _recipe("helm_scorpion_mirage_rogue", "station_workbench", {"mat_mirage_quartz_lens": 3, "mat_helios_mirror_prism": 3, "mat_amber_sun_capacitor": 2, "mat_laser_diode": 2}),
        _recipe("chest_scorpion_mirage_rogue", "station_workbench", {"mat_helios_mirror_prism": 5, "mat_sandstone_runestone": 4, "mat_scarab_clockwork_core": 3, "mat_obsidian_bulkhead": 2}),
        _recipe("greaves_scorpion_mirage_rogue", "station_workbench", {"mat_mirage_quartz_lens": 3, "mat_scarab_clockwork_core": 3, "mat_solar_brass_ingot": 4, "mat_thermal_coil_spring": 3}),

        # Set 09: sphinx_sunshield_paladin
        _recipe("helm_sphinx_sunshield_paladin", "station_altar", {"mat_pharaoh_gold_foil": 5, "mat_sandstone_runestone": 5, "mat_amber_sun_capacitor": 4, "mat_holo_projector": 2}),
        _recipe("chest_sphinx_sunshield_paladin", "station_altar", {"mat_pharaoh_gold_foil": 7, "mat_sandstone_runestone": 6, "mat_obelisk_circuit_tablet": 3, "mat_glacial_plate": 4}),
        _recipe("greaves_sphinx_sunshield_paladin", "station_altar", {"mat_pharaoh_gold_foil": 5, "mat_sandstone_runestone": 5, "mat_scarab_clockwork_core": 3, "mat_hydro_piston": 2}),

        # Set 10: sistrum_oasis_bard
        _recipe("helm_sistrum_oasis_bard", "station_workbench", {"mat_pharaoh_gold_foil": 4, "mat_helios_mirror_prism": 3, "mat_amber_sun_capacitor": 3, "mat_sonar_transducer": 2}),
        _recipe("chest_sistrum_oasis_bard", "station_workbench", {"mat_pharaoh_gold_foil": 5, "mat_helios_mirror_prism": 4, "mat_mirage_quartz_lens": 2, "item_essence_nature": 4}),
        _recipe("greaves_sistrum_oasis_bard", "station_workbench", {"mat_pharaoh_gold_foil": 4, "mat_amber_sun_capacitor": 3, "mat_scarab_clockwork_core": 2, "mat_cryo_spring": 2}),

        # Set 11: embalmer_canopic_alchemist
        _recipe("helm_embalmer_canopic_alchemist", "station_workbench", {"mat_sandstone_runestone": 4, "mat_amber_sun_capacitor": 4, "mat_mirage_quartz_lens": 2, "mat_deepsea_lens": 2}),
        _recipe("chest_embalmer_canopic_alchemist", "station_workbench", {"mat_sandstone_runestone": 6, "mat_amber_sun_capacitor": 5, "mat_obelisk_circuit_tablet": 2, "mat_alchemical_retort": 3}),
        _recipe("greaves_embalmer_canopic_alchemist", "station_workbench", {"mat_sandstone_runestone": 4, "mat_amber_sun_capacitor": 4, "mat_scarab_clockwork_core": 2, "mat_bio_servo": 2}),

        # Set 12: sundial_obelisk_chrono
        _recipe("helm_sundial_obelisk_chrono", "station_altar", {"mat_obelisk_circuit_tablet": 4, "mat_helios_mirror_prism": 4, "mat_mirage_quartz_lens": 3, "item_gear_chrono": 2}),
        _recipe("chest_sundial_obelisk_chrono", "station_altar", {"mat_obelisk_circuit_tablet": 5, "mat_pharaoh_gold_foil": 5, "mat_amber_sun_capacitor": 4, "item_gear_chrono": 3}),
        _recipe("greaves_sundial_obelisk_chrono", "station_altar", {"mat_obelisk_circuit_tablet": 4, "mat_scarab_clockwork_core": 3, "mat_helios_mirror_prism": 3, "mat_hydro_mainspring": 2}),

        # 15 Engineer Solar-Pyramid Accessories & Wings/Jetpacks
        _recipe("acc_pyramid_command_ankh", "station_workbench", {"mat_solar_brass_ingot": 5, "mat_pharaoh_gold_foil": 4, "mat_obelisk_circuit_tablet": 2, "mat_brass_ingot": 4}),
        _recipe("acc_scarab_optic_goggles", "station_altar", {"mat_scarab_clockwork_core": 4, "mat_mirage_quartz_lens": 3, "mat_obelisk_circuit_tablet": 2, "mat_optic_crystal": 3}),
        _recipe("acc_obelisk_capacitor_belt", "station_altar", {"mat_amber_sun_capacitor": 5, "mat_obelisk_circuit_tablet": 3, "mat_sandstone_runestone": 4, "mat_pressure_gauge": 2}),
        _recipe("acc_golden_scarab_jetpack", "station_altar", {"mat_scarab_clockwork_core": 6, "mat_pharaoh_gold_foil": 6, "mat_amber_sun_capacitor": 5, "mat_turbine_blade": 4}),
        _recipe("acc_helios_mirror_glider_wings", "station_altar", {"mat_helios_mirror_prism": 6, "mat_pharaoh_gold_foil": 5, "mat_mirage_quartz_lens": 4, "mat_aurora_fiber": 4}),
        _recipe("acc_mirage_quartz_sextant", "station_workbench", {"mat_mirage_quartz_lens": 4, "mat_helios_mirror_prism": 3, "mat_solar_brass_ingot": 4, "mat_amber_gyro_compass": 2}),
        _recipe("acc_solar_capacitor_backpack", "station_furnace", {"mat_amber_sun_capacitor": 5, "mat_solar_brass_ingot": 5, "mat_obelisk_circuit_tablet": 2, "mat_copper_piping": 4}),
        _recipe("acc_sandstone_drill_gauntlet", "station_furnace", {"mat_sandstone_runestone": 5, "mat_scarab_clockwork_core": 4, "mat_solar_brass_ingot": 4, "mat_brass_gear": 4}),
        _recipe("acc_dune_piston_boots", "station_furnace", {"mat_sandstone_runestone": 4, "mat_solar_brass_ingot": 5, "mat_scarab_clockwork_core": 3, "mat_tendon_piston": 2}),
        _recipe("acc_scarab_wing_sandals", "station_workbench", {"mat_scarab_clockwork_core": 4, "mat_pharaoh_gold_foil": 4, "mat_amber_sun_capacitor": 3, "mat_flywheel_disc": 3}),
        _recipe("acc_sunbeam_prism_ram_buckler", "station_furnace", {"mat_helios_mirror_prism": 5, "mat_solar_brass_ingot": 5, "mat_sandstone_runestone": 4, "mat_bronze_alloy": 4}),
        _recipe("acc_obelisk_monolith_aegis", "station_altar", {"mat_sandstone_runestone": 7, "mat_obelisk_circuit_tablet": 4, "mat_pharaoh_gold_foil": 5, "mat_bulkhead_rib_frame": 3}),
        _recipe("acc_khopesh_barbed_pauldron", "station_workbench", {"mat_pharaoh_gold_foil": 5, "mat_solar_brass_ingot": 5, "mat_amber_sun_capacitor": 3, "mat_rivet_pack": 4}),
        _recipe("acc_amber_heat_vambrace", "station_furnace", {"mat_amber_sun_capacitor": 5, "mat_solar_brass_ingot": 4, "mat_pharaoh_gold_foil": 3, "mat_thermal_heat_sink": 3}),
        _recipe("acc_scarab_royal_signet", "station_workbench", {"mat_scarab_clockwork_core": 4, "mat_pharaoh_gold_foil": 4, "mat_helios_mirror_prism": 3, "mat_pyro_gyro_ring": 2}),

        # 15 Multi-Class Solar Pyramid / Mirage Accessories & Wings
        _recipe("acc_khopesh_war_brooch", "station_furnace", {"mat_pharaoh_gold_foil": 5, "mat_solar_brass_ingot": 4, "mat_amber_sun_capacitor": 3, "item_core_crimson": 3}),
        _recipe("acc_horus_falcon_scope", "station_workbench", {"mat_mirage_quartz_lens": 4, "mat_pharaoh_gold_foil": 3, "mat_helios_mirror_prism": 3, "item_lens": 3}),
        _recipe("acc_helios_lotus_ring", "station_altar", {"mat_helios_mirror_prism": 5, "mat_pharaoh_gold_foil": 4, "mat_amber_sun_capacitor": 3, "item_crystal_aether": 5}),
        _recipe("acc_anubis_jackal_collar", "station_altar", {"mat_obelisk_circuit_tablet": 4, "mat_pharaoh_gold_foil": 4, "mat_sandstone_runestone": 4, "mat_faraday_mesh": 3}),
        _recipe("acc_scorpion_stinger_clasp", "station_workbench", {"mat_mirage_quartz_lens": 3, "mat_sandstone_runestone": 4, "mat_scarab_clockwork_core": 3, "mat_venom_gland": 3}),
        _recipe("acc_sphinx_wing_kite", "station_altar", {"mat_pharaoh_gold_foil": 6, "mat_sandstone_runestone": 6, "mat_amber_sun_capacitor": 4, "item_shard_solar": 4}),
        _recipe("acc_oasis_sistrum_pendant", "station_workbench", {"mat_pharaoh_gold_foil": 4, "mat_helios_mirror_prism": 4, "mat_mirage_quartz_lens": 2, "mat_copper_coil": 4}),
        _recipe("acc_canopic_alembic_sash", "station_workbench", {"mat_sandstone_runestone": 5, "mat_amber_sun_capacitor": 4, "mat_obelisk_circuit_tablet": 2, "mat_herb_mortar_bowl": 3}),
        _recipe("acc_pharaoh_crypt_signet", "station_altar", {"mat_sandstone_runestone": 5, "mat_pharaoh_gold_foil": 4, "mat_obelisk_circuit_tablet": 3, "item_soul_ectoplasm": 6}),
        _recipe("acc_sun_pocket_chronometer", "station_altar", {"mat_obelisk_circuit_tablet": 4, "mat_scarab_clockwork_core": 4, "mat_pharaoh_gold_foil": 4, "mat_abyssal_gyroscope": 2}),
        _recipe("acc_sandskiff_spur_boots", "station_furnace", {"mat_solar_brass_ingot": 5, "mat_amber_sun_capacitor": 4, "mat_sandstone_runestone": 4, "mat_steam_valve": 3}),
        _recipe("acc_pyramid_capstone_bulwark", "station_furnace", {"mat_sandstone_runestone": 6, "mat_pharaoh_gold_foil": 5, "mat_helios_mirror_prism": 4, "item_brick": 12}),
        _recipe("acc_oasis_censer_amphora", "station_altar", {"mat_helios_mirror_prism": 5, "mat_amber_sun_capacitor": 4, "mat_mirage_quartz_lens": 3, "mat_seawater_alembic": 2}),
        _recipe("acc_pharaoh_falcon_solar_wings", "station_altar", {"mat_pharaoh_gold_foil": 7, "mat_helios_mirror_prism": 5, "mat_amber_sun_capacitor": 5, "item_shard_solar": 5}),
        _recipe("acc_mirage_sandstorm_thruster_wings", "station_altar", {"mat_mirage_quartz_lens": 5, "mat_scarab_clockwork_core": 5, "mat_sandstone_runestone": 5, "mat_magma_blower_turbine": 3}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
