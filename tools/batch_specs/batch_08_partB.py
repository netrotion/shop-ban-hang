"""Batch 08 Part B — Kỹ Sư Huyết Thiết Gothic & Đêm Đỏ Thẫm:
Gothic Cathedral Armors, Vampire-Hunter Exoskeletons, Crimson Wings & Reliquary Equipment
(66 Unique Items · 66 Unique Recipes · 12 Complete 3-Piece Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 unique 4-ingredient crafting recipes using existing GameData items & 8 Batch 08 materials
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
    RELIEF_HARLEQUIN,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4, M5 = 1, 2, 3, 4, 5


# ==============================================================================
# 12 BESPOKE HIGH-CONTRAST GOTHIC BLOOD-IRON & CRIMSON NIGHT HELM SCULPTORS
# (ZERO DARK-ON-DARK UNREADABLE HOODS · 100% DISTINCT GOTHIC SILHOUETTES)
# ==============================================================================

def _sculpt_blood_cathedral_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pointed Gothic cathedral arch-spire blood-iron engineer helm with stained-glass ear lenses."""
    sc.sculpt_capsule((0.0, 5.8, 0.0), (0.0, 8.8, 0.0), 8.2, 7.8, M4, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 13.4, 0.0), (8.2, 7.6, 8.2), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Tall Gothic pointed-arch cathedral spire vault crowning the dome
    sc.add_crystal_prism((0.0, 19.6, 0.0), (0.0, 1.0, 0.0), 9.6, 4.4, M1, 3, n_sides=4, tip_frac=0.64)
    sc.add_ring_torus((0.0, 19.2, 0.2), 7.6, 1.25, M2, 4, rot_mat=rot_x(82.0), n_seg=16, n_sides=6)
    # Central raised silver gothic arch rib & glowing crimson visor lancet grille
    for sx in (-1.0, 1.0):
        rib = [(sx * 6.8, 13.2, 4.4), (sx * 4.8, 19.4, 3.6), (0.0, 27.6, 0.6)]
        sc.add_spline_tube(rib, [1.25, 1.15, 0.72], [1.1, 1.0, 0.65], M2, 5, n_rings=14, n_sides=6)
    sc.add_beveled_box((0.0, 13.2, 6.8), (10.6, 4.2, 2.8), 0.65, M2, 6)
    sc.sculpt_capsule((-4.2, 13.2, 8.2), (4.2, 13.2, 8.2), 1.45, 1.45, M3, 7)
    sc.sculpt_capsule((0.0, 10.6, 8.2), (0.0, 15.8, 8.2), 1.05, 1.05, M3, 8)
    # Twin cathedral rose-window ear optical lenses
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 9.0, 13.4, 0.2), 3.4, 0.95, M2, 9, rot_mat=rot_y(86.0), n_seg=8, n_sides=6)
        sc.add_faceted_gem((sx * 9.4, 13.4, 0.4), (1.5, 2.4, 2.4), M3, 10, n_sides=6)


def _sculpt_silver_hunter_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic Vampire-Hunter wide upturned silver-edged tricorne hat with glowing moonlight goggles."""
    sc.sculpt_ellipsoid((0.0, 11.6, 0.0), (7.6, 7.0, 7.6), M4, 1, relief=RELIEF_FLUTED_ARMOR)
    # Bold three-cornered upturned Gothic Hunter Tricorne brim flaring dramatically!
    for ci in range(3):
        ang = ci * math.tau / 3.0 + math.pi / 2.0
        bx, bz = math.cos(ang) * 10.8, math.sin(ang) * 9.6
        flange = [(bx * 0.45, 15.6, bz * 0.45), (bx * 0.88, 17.6, bz * 0.88), (bx, 20.4, bz)]
        sc.add_spline_tube(flange, [3.0, 2.7, 1.4], [1.9, 1.7, 0.9], M1, 2 + ci, n_rings=12, n_sides=8)
    sc.add_ring_torus((0.0, 16.4, 0.0), 8.8, 1.45, M2, 5, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 22.8, 0.0), 6.2, 5.2, M4, 6, flat_caps=True)
    # Silver cross-buckle & twin strapped miniature silver stakes along the hatband
    sc.add_beveled_box((0.0, 18.8, 5.8), (4.6, 3.8, 1.8), 0.45, M1, 7)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 6.8, 18.2, 2.2), (sx * 0.12, 0.94, 0.30), 6.2, 1.25, M1, 8, n_sides=4)
    # Oversized silver-framed vampire-hunter aiming goggles with cyan moonlight lenses
    for gx in (-3.5, 3.5):
        sc.add_ring_torus((gx, 12.2, 7.0), 2.85, 0.95, M1, 9, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((gx, 12.2, 7.6), (2.2, 2.2, 1.55), M3, 10)
    sc.add_faceted_gem((0.0, 18.8, 7.0), (1.7, 2.1, 1.4), M3, 11, n_sides=6)


def _sculpt_crimson_organ_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Gothic Pipe-Organ Engineer helm crowned by 5 wide graduated brass cathedral organ pipes."""
    sc.sculpt_ellipsoid((0.0, 11.8, 0.0), (8.6, 7.6, 8.4), M2, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 8.4, 0.0), 8.0, 8.4, M4, 2, flat_caps=True)
    # Iconic 5-pipe graduated Gothic Cathedral Pipe-Organ Crown fanning wide & proud above the brow!
    for idx, (ox, plen) in enumerate([(-8.0, 7.6), (-4.0, 10.4), (0.0, 12.8), (4.0, 10.4), (8.0, 7.6)]):
        sc.sculpt_capsule((ox, 16.0, -0.2), (ox, 16.0 + plen, -0.2), 1.75, 1.65, M1, 3 + idx, flat_caps=True)
        sc.add_ring_torus((ox, 16.0 + plen - 0.6, -0.2), 1.95, 0.62, M2, 8, rot_mat=rot_x(86.0), n_seg=12, n_sides=6)
        if idx in (0, 2, 4):
            sc.sculpt_ellipsoid((ox, 16.4 + plen, -0.2), (1.35, 1.35, 1.35), M3, 9)
    # Bold wide brass pipe-clamp bridge + wide glowing crimson acoustic resonator visor grille
    sc.add_beveled_box((0.0, 19.2, 0.0), (18.6, 2.8, 4.2), 0.65, M2, 10)
    sc.add_beveled_box((0.0, 11.8, 7.0), (11.6, 5.4, 3.4), 0.85, M1, 11)
    sc.sculpt_capsule((-4.6, 12.6, 8.8), (4.6, 12.6, 8.8), 1.65, 1.65, M3, 12)
    sc.sculpt_capsule((-3.2, 9.6, 8.8), (3.2, 9.6, 8.8), 1.15, 1.15, M3, 13)


def _sculpt_gargoyle_blood_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Winged Gargoyle Horned Gothic Greathelm with curved basalt demon horns & fiery ember visor."""
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (8.4, 8.4, 8.4), M1, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((0.0, 6.2, 2.2), (11.6, 4.4, 8.6), 1.1, M2, 2, top_scale=0.88)
    # Bold twin sweeping curved stone-and-blood-iron Gargoyle Demon Horns!
    for sx in (-1.0, 1.0):
        horn = [
            (sx * 6.0, 16.8, 1.2),
            (sx * 11.2, 19.8, 2.2),
            (sx * 12.4, 25.0, 0.6),
            (sx * 8.2, 27.6, -1.2),
        ]
        sc.add_spline_tube(horn, [2.45, 2.15, 1.55, 0.78], [2.15, 1.9, 1.35, 0.7], M2, 3, n_rings=16, n_sides=8)
        # Flared serrated stone gargoyle cheek wing-fins
        fin = [(sx * 7.6, 12.8, 0.4), (sx * 11.4, 15.6, -2.6), (sx * 10.6, 10.2, -3.4)]
        sc.add_spline_tube(fin, [1.85, 1.95, 1.1], [1.2, 1.25, 0.75], M1, 4, n_rings=12, n_sides=6)
    # Blazing fiery-ember Gothic T-visor & crimson forehead crest spike
    sc.sculpt_capsule((-5.0, 13.4, 8.0), (5.0, 13.4, 8.0), 1.5, 1.5, M3, 5)
    sc.sculpt_capsule((0.0, 9.2, 8.1), (0.0, 14.0, 8.1), 1.3, 1.3, M3, 6)
    sc.add_crystal_prism((0.0, 18.4, 4.4), (0.0, 0.88, 0.48), 7.4, 2.3, M2, 7, n_sides=4)
    sc.add_faceted_gem((0.0, 17.6, 7.6), (2.2, 2.6, 1.7), M3, 8, n_sides=6)


def _sculpt_bloodmoon_stalker_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic Witch-Hunter wide-brimmed belted hat with sweeping crimson plume & bloodmoon monocle."""
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 7.0, 7.6), M4, 1, relief=RELIEF_BROCADE)
    # Wide tilted Gothic inquisitor hat brim + tall tapered buckled mahogany crown
    sc.sculpt_ellipsoid((0.0, 16.0, 0.2), (13.4, 1.8, 12.2), M1, 2, local_rot=rot_x(10.0) @ rot_z(-6.0))
    sc.sculpt_capsule((0.0, 16.2, -0.2), (0.0, 24.4, -0.8), 6.4, 4.8, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 17.8, -0.1), 6.6, 1.15, M2, 4, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((0.0, 18.2, 6.2), (4.6, 3.4, 1.8), 0.45, M2, 5)
    # Dramatic sweeping non-emissive crimson night-raven plume arching boldly off right side!
    plume = [(5.6, 18.6, 0.4), (10.6, 22.8, -1.8), (11.4, 27.6, -4.6), (7.6, 28.4, -6.2)]
    sc.add_spline_tube(plume, [2.1, 2.4, 1.85, 0.85], [1.25, 1.4, 1.1, 0.55], M5, 6, n_rings=16, n_sides=8, relief=RELIEF_FEATHER_BARBS)
    # Focal ruby hat-buckle gem + asymmetric bloodmoon sighting monocle & glowing slit eye
    sc.add_faceted_gem((0.0, 18.2, 7.2), (1.5, 1.7, 1.2), M3, 10, n_sides=6)
    sc.add_ring_torus((-3.4, 11.8, 7.0), 2.75, 0.9, M2, 7, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-3.4, 11.8, 7.6), (2.15, 2.15, 1.5), M3, 8)
    sc.sculpt_ellipsoid((3.2, 11.8, 7.4), (1.75, 1.1, 1.2), M3, 9)


def _sculpt_stained_glass_mitre_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Towering Gothic Cathedral Bishop Mitre with gilded lead tracery & glowing stained-glass panes."""
    sc.sculpt_ellipsoid((0.0, 10.6, 0.0), (7.6, 6.6, 7.6), M4, 1, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 14.4, 0.2), 7.8, 1.35, M2, 2, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    # Tall unmistakable cleft Gothic pointed bishop's Mitre rising boldly to y=27!
    sc.add_beveled_box((0.0, 19.2, 0.0), (13.6, 9.2, 8.6), 1.3, M1, 3, top_scale=0.52, relief=RELIEF_BROCADE)
    sc.add_crystal_prism((0.0, 22.8, 0.4), (0.0, 1.0, 0.0), 6.2, 4.6, M2, 4, n_sides=4, tip_frac=0.72)
    # Central stained-glass lancet rose window embedded on the tall mitre brow!
    sc.add_ring_torus((0.0, 19.6, 4.0), 3.6, 0.95, M2, 5, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 19.6, 4.8), (2.8, 3.8, 1.8), M3, 6, n_sides=6)
    sc.sculpt_capsule((-4.4, 10.8, 7.2), (4.4, 10.8, 7.2), 1.35, 1.35, M3, 7)
    # Hanging embroidered gold-trimmed mitre lappets flanking both shoulders
    for sx in (-1.0, 1.0):
        lappet = [(sx * 7.2, 14.2, -1.0), (sx * 9.8, 9.6, -0.6), (sx * 8.6, 4.6, 0.4)]
        sc.add_spline_tube(lappet, [1.85, 2.05, 1.55], [1.25, 1.35, 0.95], M2, 8, n_rings=12, n_sides=6)


def _sculpt_nosferatu_bat_crown_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vampire Sovereign Bat-Ear Crown Helm: tall serrated bat-wing ear crests & high velvet collar."""
    sc.sculpt_ellipsoid((0.0, 12.2, 0.0), (7.8, 7.8, 7.8), M1, 1, relief=RELIEF_BROCADE)
    # Flared high regal vampire collar framing the lower cheeks
    collar = [(-8.6, 13.8, -1.6), (-7.8, 7.8, 1.4), (0.0, 5.2, 4.2), (7.8, 7.8, 1.4), (8.6, 13.8, -1.6)]
    sc.add_spline_tube(collar, [1.9, 2.3, 2.4, 2.3, 1.9], [1.3, 1.55, 1.65, 1.55, 1.3], M4, 2, n_rings=18, n_sides=8)
    sc.add_ring_torus((0.0, 16.4, 0.2), 7.8, 1.25, M2, 3, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    # Tall unmistakable scalloped twin vampire bat-wing ear crests soaring up-outward!
    for sx in (-1.0, 1.0):
        wing_top = [(sx * 4.2, 17.6, 0.4), (sx * 9.8, 22.8, -0.6), (sx * 12.2, 26.8, -1.4)]
        sc.add_spline_tube(wing_top, [2.1, 1.95, 0.85], [1.3, 1.2, 0.6], M2, 4, n_rings=14, n_sides=8)
        wing_web = [(sx * 4.6, 16.8, 0.0), (sx * 9.2, 19.6, -0.8), (sx * 10.6, 22.0, -1.2)]
        sc.add_spline_tube(wing_web, [2.4, 2.3, 1.15], [1.35, 1.25, 0.7], M4, 5, n_rings=12, n_sides=8)
        # Hypnotic glowing violet nocturnal eyes
        sc.sculpt_ellipsoid((sx * 3.2, 12.8, 7.4), (2.1, 1.25, 1.4), M3, 6)
    sc.add_faceted_gem((0.0, 17.8, 6.6), (2.4, 3.2, 1.8), M3, 7, n_sides=6)


def _sculpt_masquerade_phantom_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Asymmetric Gothic Opera-Phantom velvet cowl + sculpted ivory masquerade half-mask & plume."""
    sc.sculpt_ellipsoid((0.0, 12.4, -0.4), (8.0, 8.2, 8.2), M1, 1, relief=RELIEF_BROCADE)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 8.2, 0.0), 7.2, 7.8, M1, 2, flat_caps=True)
    # Sculpted curved ivory-white Phantom of the Opera half-mask covering right brow & cheek!
    sc.sculpt_ellipsoid((2.6, 13.4, 5.8), (6.8, 5.8, 4.4), M4, 3, local_rot=rot_y(16.0))
    # Pointed Venetian masquerade flare wing sweeping boldly off right temple
    flare = [(6.2, 15.2, 4.2), (11.4, 19.8, 1.8), (12.8, 24.6, -0.6)]
    sc.add_spline_tube(flare, [2.2, 2.1, 0.9], [1.35, 1.25, 0.6], M2, 4, n_rings=14, n_sides=8)
    # Sweeping non-emissive crimson feather plume arching across top crown from left to right
    plume = [(-5.4, 17.4, 2.2), (-1.2, 23.6, 1.2), (5.8, 26.8, -0.4)]
    sc.add_spline_tube(plume, [2.1, 2.4, 1.1], [1.25, 1.4, 0.7], M5, 5, n_rings=16, n_sides=8, relief=RELIEF_FEATHER_BARBS)
    # Ornate rose-gold mask filigree rim, focal ruby plume-pin jewel & twin vivid glowing phantom eyes
    sc.add_ring_torus((0.0, 16.8, 0.4), 8.2, 1.25, M2, 6, rot_mat=rot_x(80.0) @ rot_z(-10.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((-4.8, 17.6, 4.6), (2.0, 2.2, 1.8), M3, 8, n_sides=6)
    for ex in (-3.2, 3.2):
        sc.sculpt_ellipsoid((ex, 13.6, 8.8), (2.25, 1.35, 1.65), M3, 7)


def _sculpt_silver_inquisitor_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gleaming Silver Inquisitor Sallet Greathelm with soaring cathedral sunburst-cross crest."""
    sc.sculpt_ellipsoid((0.0, 13.0, -0.4), (8.2, 8.2, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Heavy pointed Gothic sallet neck-tail flaring backward & armored crimson-trimmed bevor chin guard
    sc.add_beveled_box((0.0, 7.6, 3.8), (11.2, 4.8, 6.8), 1.0, M2, 2, top_scale=0.86)
    sc.add_beveled_box((0.0, 10.6, -7.2), (10.4, 4.4, 5.2), 0.9, M1, 3, rot_mat=rot_x(-24.0))
    # Towering heraldic Gothic floriated cathedral cross & sunburst halo rising from the brow!
    sc.add_beveled_box((0.0, 23.2, 1.2), (3.4, 9.8, 2.8), 0.55, M2, 4)
    sc.add_beveled_box((0.0, 23.8, 1.2), (10.4, 3.0, 2.6), 0.55, M2, 5)
    sc.add_ring_torus((0.0, 23.8, 1.2), 4.6, 0.9, M4, 6, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 23.8, 2.8), (2.2, 2.4, 1.6), M3, 7, n_sides=6)
    # Radiant golden cathedral slit visor + flanking silver cheek rivets
    sc.sculpt_capsule((-5.2, 13.4, 7.8), (5.2, 13.4, 7.8), 1.5, 1.5, M3, 8)
    for sx in (-7.4, 7.4):
        sc.sculpt_ellipsoid((sx, 11.4, 3.8), (1.7, 1.7, 1.5), M4, 9)


def _sculpt_nocturne_opera_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Venetian Nocturne Opera Masquerade Crown with curled violin-scroll filigree wings & pearls."""
    sc.sculpt_ellipsoid((0.0, 12.0, 0.0), (7.8, 7.6, 7.8), M1, 1, relief=RELIEF_HARLEQUIN)
    sc.sculpt_capsule((0.0, 5.0, 0.0), (0.0, 8.0, 0.0), 7.0, 7.4, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 16.0, 0.4), 7.8, 1.35, M2, 3, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    # Twin dramatic curled rose-gold violin-scroll acoustic wings framing a crescent opera star!
    for sx in (-1.0, 1.0):
        scroll = [
            (sx * 3.0, 17.2, 1.4),
            (sx * 9.2, 19.6, 1.0),
            (sx * 11.0, 24.4, 0.4),
            (sx * 7.2, 26.8, 0.4),
            (sx * 5.8, 24.0, 0.6),
        ]
        sc.add_spline_tube(scroll, [1.85, 2.05, 1.75, 1.3, 0.95], [1.45, 1.6, 1.35, 1.0, 0.75], M2, 4, n_rings=18, n_sides=8)
        # Hanging ivory-pearl opera ear pendants
        sc.sculpt_capsule((sx * 8.4, 12.6, 1.2), (sx * 8.6, 8.2, 1.2), 0.85, 0.85, M2, 5)
        sc.sculpt_ellipsoid((sx * 8.6, 7.2, 1.2), (1.65, 2.0, 1.65), M4, 6)
    # Central luminous magenta opera gemstone & glowing visor band
    sc.add_faceted_gem((0.0, 21.8, 1.8), (3.1, 3.9, 2.3), M3, 7, n_sides=8)
    sc.sculpt_capsule((-4.6, 12.4, 7.4), (4.6, 12.4, 7.4), 1.35, 1.35, M3, 8)


def _sculpt_plague_beak_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Unmistakable Gothic Plague-Doctor long curved bird-beak mask with wide brimmed apothecary hat."""
    sc.sculpt_ellipsoid((0.0, 12.2, -1.0), (7.6, 7.6, 7.8), M4, 1, relief=RELIEF_BONE_VEIN)
    # Wide flat-brimmed Gothic Plague-Doctor apothecary hat + low flat crown
    sc.sculpt_ellipsoid((0.0, 17.6, -0.6), (13.6, 1.8, 12.8), M1, 2)
    sc.sculpt_capsule((0.0, 17.8, -0.6), (0.0, 23.6, -0.6), 7.0, 6.2, M1, 3, flat_caps=True, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 19.2, -0.6), 7.2, 1.05, M2, 4, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # ICONIC long curving brass-stitched Plague Doctor bird beak jutting boldly forward-downward!
    beak = [
        (0.0, 13.0, 5.6),
        (0.0, 11.4, 10.6),
        (0.0, 8.6, 14.4),
        (0.0, 6.0, 15.6),
    ]
    sc.add_spline_tube(beak, [3.6, 2.8, 1.75, 0.85], [3.2, 2.4, 1.5, 0.72], M1, 5, n_rings=16, n_sides=8, relief=RELIEF_BONE_VEIN)
    # Brass spine seam along the beak & glowing emerald-lime thick glass ocular goggles!
    sc.sculpt_capsule((0.0, 14.2, 6.2), (0.0, 9.6, 13.8), 0.78, 0.55, M2, 6)
    for gx in (-3.6, 3.6):
        sc.add_ring_torus((gx, 13.8, 6.4), 2.85, 0.95, M2, 7, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((gx, 13.8, 7.1), (2.25, 2.25, 1.65), M3, 8)


def _sculpt_belfry_clocktower_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stepped Gothic Belfry Clocktower Hood-Crown with twin lancet gables & illuminated clock brow."""
    sc.sculpt_ellipsoid((0.0, 11.6, 0.0), (8.0, 7.4, 8.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 8.2, 0.0), 7.6, 7.8, M4, 2, flat_caps=True)
    # Stepped Gothic belfry clocktower cornice & twin flanking pointed stone bell-gables!
    sc.add_beveled_box((0.0, 18.2, 0.0), (14.4, 4.6, 9.2), 0.85, M1, 3, top_scale=0.86)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 6.2, 20.0, 0.0), (sx * 0.08, 0.99, 0.0), 7.6, 2.2, M2, 4, n_sides=4, tip_frac=0.60)
        # Hanging silver clocktower pendulum weights flanking the temples
        sc.sculpt_capsule((sx * 8.8, 16.0, 0.4), (sx * 8.8, 9.6, 0.4), 0.85, 0.85, M2, 5)
        sc.add_faceted_gem((sx * 8.8, 8.2, 0.4), (1.8, 2.2, 1.8), M3, 6, n_sides=6)
    # Central glowing cyan cathedral Roman clock-face brow medallion & crossed silver clock hands
    sc.add_ring_torus((0.0, 18.8, 4.8), 4.0, 1.05, M2, 7, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 18.8, 5.2), (3.1, 3.1, 1.6), M3, 8)
    sc.sculpt_capsule((0.0, 18.8, 6.6), (0.0, 21.4, 6.6), 0.62, 0.55, M1, 9)
    sc.sculpt_capsule((0.0, 18.8, 6.6), (2.2, 19.6, 6.6), 0.62, 0.55, M1, 10)
    sc.sculpt_capsule((-4.6, 11.8, 7.6), (4.6, 11.8, 7.6), 1.35, 1.35, M3, 11)


# ==============================================================================
# 30 BESPOKE 3D GOTHIC BLOOD-IRON & CRIMSON NIGHT ACCESSORY & WING SCULPTORS
# (ZERO FLAT ROUND DISCS · ZERO GIMBAL ORBS · ZERO UPRIGHT CHALICES · ZERO MIRRORS)
# ==============================================================================

def _sculpt_blood_iron_cross_key(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crossed twin-key heraldic X-pendant keyring bound by a ruby clasp with a hanging crimson tassel."""
    # Upper silver keyring bail loop suspending the crossed cathedral twin keys
    sc.add_ring_torus((0.0, 24.4, 0.0), 2.9, 0.95, M2, 1, n_seg=16, n_sides=6)
    # Twin opposing Gothic cathedral skeleton keys crossed boldly in a crisp symmetrical X!
    for idx, (sx, z_off, bow_mat, shaft_mat, bit_mat) in enumerate([
        (-1.0, 0.5, M1, M4, M2),
        (1.0, -0.5, M2, M1, M4),
    ]):
        # Ornate circular-trefoil key bow at top-left & top-right corners of the X
        sc.add_ring_torus((sx * 7.6, 20.6, z_off), 3.3, 1.25, bow_mat, 2 + idx, n_seg=16, n_sides=6)
        sc.sculpt_capsule((sx * 5.6, 18.6, z_off), (-sx * 7.4, 6.8, z_off), 1.65, 1.5, shaft_mat, 4 + idx, flat_caps=True)
        # Stepped asymmetrical cathedral ward key-bit flaring cleanly outward near each lower tip
        sc.add_beveled_box((-sx * 7.6, 9.4, z_off), (5.0, 3.6, 2.2), 0.45, bit_mat, 6 + idx, rot_mat=rot_z(sx * 38.0))
        sc.add_beveled_box((-sx * 9.0, 7.6, z_off), (3.4, 2.0, 2.0), 0.35, M2, 8 + idx, rot_mat=rot_z(sx * 38.0))
    # Central silver heraldic X-clasp ring + blazing blood-ruby gem + hanging crimson silk tassel!
    sc.add_ring_torus((0.0, 14.0, 1.0), 4.0, 1.1, M2, 10, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 14.0, 2.4), (3.1, 3.6, 2.2), M3, 11, n_sides=6)
    sc.sculpt_capsule((0.0, 10.6, 0.8), (0.0, 6.0, 0.8), 1.35, 2.55, M1, 12, flat_caps=True, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 9.6, 0.8), 1.7, 0.65, M2, 13, rot_mat=rot_x(86.0), n_seg=12, n_sides=6)
    sc.add_faceted_gem((0.0, 4.4, 0.8), (2.2, 2.4, 2.0), M3, 14, n_sides=6)


def _sculpt_vampire_hunter_goggles(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Asymmetric Gothic vampire-hunter optical goggles with bat-wing brow & telescopic moon-lens."""
    brow = [(-10.4, 12.6, -2.0), (-6.2, 18.6, 1.0), (0.0, 19.6, 2.0), (6.2, 18.6, 1.0), (10.4, 12.6, -2.0)]
    sc.add_spline_tube(brow, [1.8, 2.2, 2.3, 2.2, 1.8], [1.45, 1.8, 1.9, 1.8, 1.45], M4, 1, n_rings=18, n_sides=8)
    # Swept silver bat-wing brow crest rising above the nose bridge
    for sx in (-1.0, 1.0):
        wing = [(0.0, 19.2, 2.2), (sx * 4.8, 23.6, 1.8), (sx * 8.4, 21.8, 1.0)]
        sc.add_spline_tube(wing, [1.55, 1.75, 0.85], [1.1, 1.2, 0.65], M1, 2, n_rings=12, n_sides=6)
    # Left wide octagonal silver hunter lens + right protruding stepped brass telephoto cylinder!
    sc.add_ring_torus((-4.6, 12.6, 2.4), 4.7, 1.35, M1, 3, n_seg=8, n_sides=6)
    sc.add_faceted_gem((-4.6, 12.6, 3.6), (3.5, 3.5, 2.2), M3, 4, n_sides=8)
    sc.sculpt_capsule((4.6, 12.6, 0.4), (4.6, 12.6, 5.4), 3.6, 4.1, M2, 5, flat_caps=True)
    sc.add_ring_torus((4.6, 12.6, 5.6), 4.2, 1.05, M1, 6, n_seg=14, n_sides=6)
    sc.add_faceted_gem((4.6, 12.6, 6.8), (3.3, 3.3, 2.3), M3, 7, n_sides=8)
    sc.add_beveled_box((0.0, 6.0, 1.6), (9.6, 3.0, 3.4), 0.7, M4, 8)


def _sculpt_ruby_capacitor_bandolier(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy blood-iron gothic war-belt with pointed cathedral-arch buckle & twin vampire-ruby tubes."""
    sc.add_beveled_box((0.0, 12.2, -1.2), (22.4, 7.2, 3.8), 0.9, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-10.8, 15.6, 0.6), (10.8, 15.6, 0.6), 1.0, 1.0, M2, 2)
    sc.sculpt_capsule((-10.8, 8.8, 0.6), (10.8, 8.8, 0.6), 1.0, 1.0, M2, 3)
    # Twin upright glowing vampire-ruby glass capacitor tubes clamped on left & right hips
    for sx in (-7.8, 7.8):
        sc.sculpt_capsule((sx, 7.4, 1.6), (sx, 17.0, 1.6), 2.5, 2.5, M3, 4, flat_caps=True)
        for ry in (8.4, 12.2, 16.0):
            sc.add_ring_torus((sx, ry, 1.6), 2.8, 0.75, M2, 5, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)
    # Pointed Gothic lancet-arch silver & crimson keystone buckle at center!
    sc.add_beveled_box((0.0, 12.2, 2.0), (6.6, 10.2, 3.4), 0.75, M1, 6, top_scale=0.78)
    sc.add_crystal_prism((0.0, 17.2, 2.2), (0.0, 1.0, 0.0), 5.6, 2.7, M2, 7, n_sides=4, tip_frac=0.62)
    sc.add_faceted_gem((0.0, 12.6, 4.0), (2.5, 4.2, 2.0), M3, 8, n_sides=6)


def _sculpt_clockwork_batwing_jetpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Clockwork Bat-Wing Jetpack: riveted crimson boiler, twin thrusters & scissor bat-wings."""
    sc.add_beveled_box((0.0, 14.0, 0.0), (7.6, 11.0, 5.2), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 14.6, 3.2), (2.8, 3.4, 2.0), M3, 2, n_sides=6)
    for sx in (-1.0, 1.0):
        # Twin vertical riveted crimson steam-thruster cylinders
        sc.sculpt_capsule((sx * 5.2, 8.4, -0.4), (sx * 5.2, 20.4, -0.4), 2.85, 2.65, M1, 3, flat_caps=True)
        for ry in (11.0, 17.4):
            sc.add_ring_torus((sx * 5.2, ry, -0.4), 3.15, 0.82, M2, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        # Articulated brass-ribbed mechanical bat-wings flaring up-outward with clawed elbow thumb!
        spar = [(sx * 3.0, 17.8, 0.4), (sx * 9.8, 25.2, -0.4), (sx * 14.8, 22.4, -0.8)]
        sc.add_spline_tube(spar, [2.1, 1.9, 1.0], [1.45, 1.3, 0.75], M2, 5, n_rings=14, n_sides=8)
        for fi, (fx1, fy1, mat_w) in enumerate([(14.2, 16.4, M1), (11.4, 13.0, M4)]):
            finger = [(sx * 9.6, 24.4, -0.4), (sx * (fx1 * 0.85), (24.4 + fy1) * 0.5, -0.8), (sx * fx1, fy1, -1.0)]
            sc.add_spline_tube(finger, [1.85, 1.65, 0.78], [1.1, 1.0, 0.52], mat_w, 6 + fi, n_rings=12, n_sides=8)
        # Roaring fiery-ember thruster exhaust cones below each tank
        sc.add_crystal_prism((sx * 5.2, 7.8, -0.4), (0.0, -1.0, 0.0), 6.2, 2.5, M3, 8, n_sides=6)


def _sculpt_stained_glass_crimson_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Stained-Glass Crimson Glider Wings: cathedral arch spars & glowing faceted glass panes."""
    sc.add_beveled_box((0.0, 13.8, 0.0), (6.8, 10.6, 4.8), 1.1, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.6, 2.8), 3.4, 0.9, M2, 2, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 14.6, 3.5), (2.6, 3.1, 1.9), M3, 3, n_sides=6)
    for sx in (-1.0, 1.0):
        # Soaring Gothic lancet silver wing frame spars
        sc.sculpt_capsule((sx * 2.8, 17.0, 0.0), (sx * 14.6, 25.6, -0.8), 1.65, 1.15, M2, 4)
        sc.sculpt_capsule((sx * 2.8, 11.4, 0.0), (sx * 12.6, 14.2, -0.8), 1.45, 0.95, M2, 5)
        # Three tiered faceted stained-glass crimson & rose-violet cathedral panes per wing
        for pi, (px, py, pw, ph, ang, mat_p) in enumerate([
            (6.4, 18.6, 4.6, 8.4, 28.0, M1),
            (10.6, 20.6, 4.6, 9.2, 32.0, M3),
            (13.6, 17.0, 3.8, 7.6, 22.0, M1),
        ]):
            sc.add_beveled_box(
                (sx * px, py, -0.6), (pw, ph, 1.5), 0.35, mat_p, 6 + pi,
                rot_mat=rot_z(sx * ang), relief=RELIEF_BROCADE,
            )
        sc.add_crystal_prism((sx * 5.6, 11.0, -0.4), (sx * 0.56, -0.82, 0.0), 6.2, 1.65, M3, 9, n_sides=4)


def _sculpt_bloodmoon_gothic_sextant(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Triangular Gothic pointed-arch silver sextant with crimson graduated arc & bloodmoon prism."""
    apex = (-1.0, 23.4, 0.0)
    left_end = (-10.2, 8.2, 0.0)
    right_end = (9.6, 8.2, 0.0)
    sc.sculpt_ellipsoid(apex, (2.8, 2.8, 2.6), M2, 1)
    sc.add_faceted_gem((-1.0, 23.4, 2.2), (2.4, 2.6, 1.8), M3, 2, n_sides=6)
    sc.sculpt_capsule(apex, left_end, 1.6, 1.6, M2, 3)
    sc.sculpt_capsule(apex, right_end, 1.6, 1.6, M2, 4)
    sc.sculpt_capsule((-6.0, 14.0, -0.4), (5.0, 14.0, -0.4), 1.35, 1.35, M4, 5)
    arc_pts = [(-10.8, 8.6, 0.0), (-6.0, 5.4, 0.0), (-0.4, 4.2, 0.0), (5.4, 5.4, 0.0), (10.0, 8.6, 0.0)]
    sc.add_spline_tube(arc_pts, [2.1, 2.35, 2.45, 2.35, 2.1], [1.5, 1.65, 1.75, 1.65, 1.5], M1, 6, n_rings=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule(apex, (3.8, 5.0, 1.2), 1.25, 1.15, M2, 7)
    sc.add_beveled_box((3.8, 5.0, 1.4), (3.6, 2.6, 2.2), 0.5, M4, 8)
    # Angled bloodmoon lens barrel crossing the triangular A-frame
    sc.sculpt_capsule((-10.2, 15.8, 1.8), (8.2, 19.8, 1.8), 2.15, 2.75, M1, 9, flat_caps=True)
    sc.add_ring_torus((6.6, 19.4, 1.8), 2.95, 0.85, M2, 10, rot_mat=rot_y(82.0) @ rot_x(-14.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((8.0, 19.8, 1.8), (0.96, 0.24, 0.10), 4.2, 2.25, M3, 11, n_sides=6)


def _sculpt_organ_bellows_backpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin pleated crimson organ bellows chambers flanking 3 stepped brass cathedral pipes."""
    sc.add_beveled_box((0.0, 5.2, 0.0), (16.4, 3.6, 5.8), 0.85, M4, 1, relief=RELIEF_WOOD_PLANKS)
    # Twin bold pleated leather bellows tanks on left & right
    for sx in (-6.6, 6.6):
        sc.add_beveled_box((sx, 11.8, 0.0), (5.8, 10.6, 5.4), 0.9, M1, 2, relief=RELIEF_FLUTED_ARMOR)
        for ry in (8.8, 11.8, 14.8):
            sc.add_ring_torus((sx, ry, 0.0), 3.3, 0.72, M2, 3, rot_mat=rot_x(86.0), n_seg=14, n_sides=6)
    # Three stepped cathedral organ pipes towering cleanly out of the center manifold!
    for idx, (ox, top_y) in enumerate([(-2.8, 22.8), (0.0, 26.2), (2.8, 22.8)]):
        sc.sculpt_capsule((ox, 6.6, 0.2), (ox, top_y, 0.2), 1.65, 1.55, M2, 4 + idx, flat_caps=True)
        sc.add_ring_torus((ox, top_y - 0.8, 0.2), 1.85, 0.58, M1, 7, rot_mat=rot_x(86.0), n_seg=12, n_sides=6)
        sc.sculpt_ellipsoid((ox, top_y + 0.6, 0.2), (1.35, 1.35, 1.35), M3, 8)
    # Central glowing ruby resonance valve
    sc.add_ring_torus((0.0, 12.0, 2.4), 3.5, 0.95, M2, 9, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 12.0, 3.2), (2.8, 3.4, 2.0), M3, 10, n_sides=6)


def _sculpt_silver_stake_gauntlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic iron-and-crimson armored gauntlet fitted with a twin-rail pneumatic silver stake-driver."""
    sc.sculpt_capsule((-1.6, 3.8, 0.0), (-0.6, 12.2, 0.0), 5.4, 4.9, M4, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-1.4, 5.4, 0.0), 5.8, 1.15, M1, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-0.8, 11.8, 0.0), 5.3, 1.05, M1, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((0.2, 15.8, 0.4), (10.2, 6.4, 6.4), 1.3, M1, 4, rot_mat=rot_z(-5.0))
    # Twin clawed gothic knuckle rails flanking a bold projecting sharpened silver vampire stake!
    for sx in (-1.0, 1.0):
        rail = [(sx * 4.0, 18.4, 0.6), (sx * 6.8, 22.8, 0.8), (sx * 3.8, 25.4, 0.8)]
        sc.add_spline_tube(rail, [1.95, 1.6, 0.82], [1.55, 1.3, 0.65], M2, 5, n_rings=12, n_sides=8)
    sc.add_crystal_prism((0.4, 18.0, 0.6), (0.04, 0.99, 0.04), 9.4, 2.55, M2, 6, n_sides=4, tip_frac=0.58)
    sc.add_faceted_gem((-1.0, 8.8, 4.7), (2.7, 3.3, 1.8), M3, 7, n_sides=6)
    sc.add_ring_torus((0.4, 19.6, 0.6), 3.1, 0.82, M3, 8, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)


def _sculpt_gargoyle_piston_greaveboot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy carved-stone gargoyle Gothic sabaton boot with clawed toe & rear brass steam piston."""
    sc.sculpt_capsule((0.8, 6.8, 0.0), (0.4, 21.4, 0.0), 4.1, 4.4, M1, 1, flat_caps=True, relief=RELIEF_VORONOI_BASALT)
    sc.sculpt_ellipsoid((4.8, 6.6, 0.0), (7.6, 3.8, 4.8), M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Heavy basalt traction sole + glowing ember steam channel + clawed toe fangs
    sc.add_beveled_box((4.4, 3.4, 0.0), (14.2, 3.0, 8.2), 0.7, M4, 3)
    sc.sculpt_capsule((-1.8, 4.2, 4.1), (10.4, 4.2, 4.1), 1.05, 1.05, M3, 4)
    sc.add_crystal_prism((10.6, 6.4, 0.0), (0.94, 0.34, 0.0), 4.2, 1.65, M2, 5, n_sides=4)
    sc.add_ring_torus((0.4, 20.4, 0.0), 5.0, 1.35, M2, 6, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Rear brass hydraulic belfry-shock piston & fiery glowing cylinder
    sc.sculpt_capsule((-4.8, 9.2, 0.0), (-4.8, 18.4, 0.0), 2.35, 2.15, M2, 7, flat_caps=True)
    sc.sculpt_ellipsoid((-4.8, 13.8, 2.2), (1.9, 2.6, 1.75), M3, 8)


def _sculpt_batspur_velvet_boots(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall crimson-velvet Gothic riding boot fitted with swept scalloped bat-wing ankle fins."""
    sc.add_beveled_box((4.2, 4.2, 0.0), (13.8, 2.8, 7.2), 0.7, M4, 1)
    sc.sculpt_ellipsoid((5.4, 6.6, 0.0), (6.8, 3.2, 4.2), M1, 2, relief=RELIEF_BROCADE)
    sc.sculpt_capsule((1.8, 6.6, 0.0), (2.0, 20.8, 0.0), 3.6, 4.1, M1, 3, flat_caps=True, relief=RELIEF_BROCADE)
    for ry in (10.6, 15.2, 19.8):
        sc.add_ring_torus((2.0, ry, 0.0), 4.4, 1.0, M2, 4, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Three scalloped sweeping crimson bat-wing ankle pinions fanning boldly off the heel!
    for fi, (y0, x1, y1, mat_w) in enumerate([(15.2, -10.0, 23.6, M2), (11.4, -10.8, 15.4, M3), (7.6, -8.8, 6.4, M4)]):
        wing = [(-1.6, y0, 0.0), (-6.0, (y0 + y1) * 0.5 + 1.2, 0.0), (x1, y1, 0.0)]
        sc.add_spline_tube(wing, [2.0, 1.85, 0.8], [1.15, 1.0, 0.52], mat_w, 5 + fi, n_rings=12, n_sides=8)
    sc.add_crystal_prism((-3.6, 8.8, 0.0), (-0.92, -0.38, 0.0), 4.6, 1.75, M3, 8, n_sides=6)


def _sculpt_silver_cross_ram_buckler(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled 3/4 faceted diamond-kite Gothic silver-cross ram-buckler with jutting stake spike."""
    rm = rot_y(28.0) @ rot_x(-6.0)
    sc.add_faceted_gem((-3.0, 13.4, 0.0), (9.4, 12.2, 3.4), M4, 1, rot_mat=rm, n_sides=4)
    sc.add_ring_torus((-2.4, 13.4, 0.8), 9.0, 1.75, M2, 2, rot_mat=rm, n_seg=4, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    # Sharp top & bottom silver keel spikes + raised glowing cathedral cross bars
    sc.add_crystal_prism((-2.6, 22.4, 0.4), (0.12, 0.98, 0.14), 4.4, 2.3, M2, 3, n_sides=4)
    sc.add_crystal_prism((-2.6, 4.4, 0.4), (0.12, -0.98, 0.14), 4.4, 2.3, M2, 4, n_sides=4)
    for ang in (0.0, math.pi / 2.0, math.pi, 3.0 * math.pi / 2.0):
        p0 = rm @ (math.cos(ang) * 2.2, math.sin(ang) * 2.6, 2.3)
        p1 = rm @ (math.cos(ang) * 6.8, math.sin(ang) * 8.4, 1.9)
        sc.sculpt_capsule(
            (-2.0 + float(p0[0]), 13.4 + float(p0[1]), float(p0[2])),
            (-2.0 + float(p1[0]), 13.4 + float(p1[1]), float(p1[2])),
            1.45, 1.15, M3, 5,
        )
    # Bold projecting silver vampire-stake ram spike thrusting forward-right!
    sc.add_ring_torus((-0.4, 13.4, 2.2), 4.0, 1.3, M1, 6, rot_mat=rm, n_seg=6, n_sides=6)
    sdir = rm @ (0.0, 0.0, 1.0)
    sc.add_crystal_prism(
        (0.0, 13.4, 2.6),
        (float(sdir[0]), float(sdir[1]), float(sdir[2])),
        11.8, 3.3, M2, 7, n_sides=4, tip_frac=0.54,
    )


def _sculpt_cathedral_buttress_aegis(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tall Gothic lancet-arch cathedral tower shield with triple stone pinnacles & ruby rose-boss."""
    sc.add_beveled_box((0.0, 12.4, 0.0), (15.4, 19.6, 4.2), 1.4, M1, 1, top_scale=0.80, relief=RELIEF_VORONOI_BASALT)
    # Triple Gothic cathedral pointed stone pinnacles crowning the upper shield rim!
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 5.6, 3.8, M2, 2, n_sides=4, tip_frac=0.65)
    for sx in (-5.6, 5.6):
        sc.add_crystal_prism((sx, 20.6, 0.0), (0.0, 1.0, 0.0), 4.4, 2.1, M4, 3, n_sides=4, tip_frac=0.60)
    sc.add_beveled_box((0.0, 3.2, 0.8), (16.0, 2.6, 4.0), 0.7, M4, 4)
    # Vertical crimson stained-glass lancet slits flanking central rose-window medallion
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 5.4, 2.4), (sx * 0.82, 20.2, 2.4), 1.1, 1.0, M3, 5)
    sc.add_ring_torus((0.0, 13.2, 3.0), 4.8, 1.25, M2, 6, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 13.2, 4.0), (3.1, 3.1, 2.1), M3, 7, n_sides=8)


def _sculpt_gargoyle_wing_pauldron(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Asymmetric draped Gothic shoulder pauldron: layered angled lames & single soaring gargoyle wing."""
    rm = rot_z(-24.0)
    # Upper curved shoulder dome + high neck haute-piece guard lip on upper-left!
    sc.sculpt_ellipsoid((-1.8, 17.6, -0.2), (8.8, 5.2, 7.6), M1, 1, local_rot=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_beveled_box((-7.6, 21.0, 0.2), (3.4, 6.2, 7.2), 0.75, M2, 2, rot_mat=rot_z(18.0))
    # Cascading angled articulated Gothic shoulder lames draping boldly down-right (unmistakable pauldron!)
    sc.sculpt_ellipsoid((1.8, 12.2, 0.4), (8.2, 4.0, 6.8), M4, 3, local_rot=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((1.8, 11.4, 0.6), 7.8, 1.15, M2, 4, rot_mat=rm @ rot_x(84.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((4.6, 7.0, 1.0), (6.6, 3.4, 5.6), M1, 5, local_rot=rm, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((4.6, 6.2, 1.0), 6.2, 1.0, M2, 6, rot_mat=rm @ rot_x(84.0), n_seg=16, n_sides=6)
    # Dramatic swept gargoyle bat-wing crest flaring off upper-right outer shoulder ridge!
    w1 = [(-1.0, 20.6, -0.4), (5.8, 25.0, -0.6), (11.6, 23.4, -0.8)]
    sc.add_spline_tube(w1, [2.3, 2.2, 0.95], [1.3, 1.2, 0.6], M2, 7, n_rings=14, n_sides=8)
    w2 = [(1.2, 17.8, -0.2), (7.6, 19.6, -0.4), (11.8, 17.0, -0.6)]
    sc.add_spline_tube(w2, [1.9, 1.85, 0.85], [1.15, 1.1, 0.55], M1, 8, n_rings=12, n_sides=8)
    # Central glowing blood-ruby rosette boss + buckled chest strap
    sc.add_ring_torus((0.8, 13.6, 6.0), 3.8, 1.05, M2, 9, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.8, 13.6, 7.0), (2.9, 2.9, 2.0), M3, 10, n_sides=8)


def _sculpt_blood_conduit_vambrace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Fluted Gothic iron-and-crimson forearm bracer wrapped with glowing ruby transfusion pipes."""
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 21.4, 0.0), 6.0, 4.9, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for ry, rr in ((6.0, 6.2), (19.6, 5.2)):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.15, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    coil = [
        (-5.6, 7.4, 2.0), (0.0, 9.8, 6.0), (5.6, 12.4, 2.0),
        (0.0, 15.0, -5.6), (-5.4, 17.6, 1.8), (0.0, 19.6, 5.4),
    ]
    sc.add_spline_tube(coil, [1.45] * 6, [1.35] * 6, M4, 3, n_rings=24, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.2, 11.4, 0.0), (sx * 8.6, 16.4, 0.0), 1.8, 1.4, M2, 4, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 8.8, 16.8, 0.0), (1.65, 1.65, 1.65), M3, 5)
    sc.add_faceted_gem((0.0, 13.0, 5.8), (3.1, 4.8, 2.2), M3, 6, n_sides=6)


def _sculpt_cathedral_bell_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Miniature tilted Gothic brass cathedral hand-bell charm with crimson trim & glowing clapper."""
    rm = rot_z(-14.0)
    # Upper silver Gothic spire handle & hanging charm bail eyelet
    sc.add_ring_torus((-2.8, 25.4, 0.0), 2.1, 0.82, M1, 1, n_seg=14, n_sides=6)
    sc.sculpt_capsule((-2.2, 23.6, 0.0), (-0.8, 17.8, 0.0), 1.65, 2.35, M1, 2, flat_caps=True)
    sc.add_ring_torus((-1.0, 18.4, 0.0), 3.2, 0.95, M4, 3, rot_mat=rm @ rot_x(86.0), n_seg=16, n_sides=6)
    # Classic flared Gothic brass cathedral bell dome widening gracefully down to a broad sound rim!
    bell_pts = [(-0.8, 18.0, 0.0), (0.0, 14.8, 0.0), (0.8, 11.4, 0.0), (1.8, 7.6, 0.0)]
    sc.add_spline_tube(bell_pts, [3.6, 5.2, 6.8, 8.8], [3.6, 5.2, 6.8, 8.8], M2, 4, n_rings=18, n_sides=14, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((1.8, 7.6, 0.0), 8.8, 1.3, M4, 5, rot_mat=rm @ rot_x(86.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.6, 12.2, 0.0), 6.5, 0.85, M1, 6, rot_mat=rm @ rot_x(86.0), n_seg=18, n_sides=6)
    # Bright glowing cathedral-gold clapper orb swinging boldly beneath the tilted bell mouth + waist stud!
    sc.sculpt_capsule((1.8, 8.4, 0.0), (3.4, 4.2, 0.8), 1.0, 1.0, M1, 7)
    sc.sculpt_ellipsoid((3.6, 3.8, 1.0), (3.1, 3.1, 3.1), M3, 8)
    sc.add_faceted_gem((0.6, 13.0, 6.2), (2.4, 2.9, 1.8), M3, 9, rot_mat=rm, n_sides=6)


def _sculpt_crimson_fang_brooch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Crossed X-shaped serrated crimson Gothic fang-blades behind a horned blood-ruby war boss."""
    for sx in (-1.0, 1.0):
        blade = [
            (-sx * 8.6, 4.6, -0.6),
            (-sx * 2.6, 10.8, -0.4),
            (sx * 4.8, 17.8, -0.2),
            (sx * 9.8, 23.6, 0.0),
            (sx * 6.8, 26.4, 0.2),
        ]
        sc.add_spline_tube(blade, [1.45, 1.85, 2.35, 1.95, 0.85], [1.1, 1.25, 1.4, 1.15, 0.6], M2, 1, n_rings=18, n_sides=8)
        sc.sculpt_ellipsoid((-sx * 9.2, 4.0, -0.6), (1.9, 1.9, 1.9), M4, 2)
    sc.add_ring_torus((0.0, 14.0, 1.4), 5.6, 1.5, M1, 3, n_seg=8, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 14.0, 2.8), (4.2, 4.8, 2.6), M3, 4, n_sides=6)


def _sculpt_bloodmoon_hunter_scope(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tapered diagonal silver-and-mahogany crossbow sighting telescope with bat-wing recoil rail."""
    sc.sculpt_capsule((-9.8, 10.4, -2.0), (-5.0, 11.6, -1.0), 2.35, 2.75, M4, 1, flat_caps=True)
    sc.sculpt_capsule((-5.0, 11.6, -1.0), (3.4, 14.2, 1.4), 2.95, 3.85, M1, 2, flat_caps=True, relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_capsule((2.8, 14.0, 1.2), (8.4, 15.6, 2.8), 3.95, 5.25, M2, 3, flat_caps=True)
    sc.add_ring_torus((8.4, 15.6, 2.8), 5.35, 1.05, M2, 4, rot_mat=rot_y(66.0) @ rot_x(-14.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((9.2, 15.8, 3.8), (3.95, 4.35, 3.6), M3, 5)
    # Jagged silver bat-wing sight fin arching along top rail
    wing_fin = [(-3.6, 15.4, -0.2), (2.2, 20.0, 0.8), (8.8, 23.0, 1.8)]
    sc.add_spline_tube(wing_fin, [1.5, 2.15, 0.9], [1.1, 1.35, 0.6], M2, 6, n_rings=12, n_sides=8)
    sc.add_crystal_prism((1.4, 18.8, 0.8), (-0.75, 0.65, -0.10), 5.4, 1.55, M1, 7, n_sides=4)
    for mx, my, mz in ((-3.6, 8.6, -0.5), (1.8, 10.2, 0.8)):
        sc.add_beveled_box((mx, my, mz), (2.8, 3.6, 3.8), 0.6, M2, 8)


def _sculpt_stained_rose_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gothic heraldic wax-seal stamp with turned rose-scroll handle & octagonal stained-glass die."""
    rm = rot_x(22.0) @ rot_z(-14.0)
    # Broad flanged octagonal gilded brass wax-seal stamp base + glowing stained-glass wax die face!
    sc.add_beveled_box((1.4, 6.8, 0.4), (15.4, 3.8, 13.4), 0.95, M2, 1, rot_mat=rm, top_scale=0.82, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((1.6, 5.2, 1.2), 7.0, 1.15, M1, 2, rot_mat=rm @ rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((1.8, 5.6, 5.8), (3.8, 2.8, 2.4), M3, 3, rot_mat=rm, n_sides=8)
    # Turned waisted Gothic royal-velvet & gold stamp handle rising cleanly above the seal base!
    handle = [(1.2, 8.6, 0.2), (0.4, 12.6, 0.0), (-0.4, 16.8, -0.2), (-1.4, 21.0, -0.4)]
    sc.add_spline_tube(handle, [4.6, 2.7, 4.3, 3.2], [4.4, 2.7, 4.1, 3.0], M1, 4, n_rings=18, n_sides=12, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.6, 11.4, 0.0), 3.6, 0.95, M2, 5, rot_mat=rm @ rot_x(86.0), n_seg=16, n_sides=6)
    # Sculpted 4-petal gilded Gothic rose blossom finial crowning the stamp grip + glowing rose crystal!
    for sx in (-1.0, 1.0):
        petal = [(-1.4 + sx * 1.4, 21.0, -0.4), (-1.8 + sx * 5.6, 23.2, -0.2), (-2.0 + sx * 4.4, 26.2, 0.0)]
        sc.add_spline_tube(petal, [1.7, 1.75, 0.9], [1.25, 1.3, 0.65], M2, 6, n_rings=10, n_sides=6)
    sc.add_faceted_gem((-1.8, 23.6, 0.4), (3.0, 3.4, 2.8), M3, 7, rot_mat=rm, n_sides=6)


def _sculpt_nosferatu_bat_cape_clasp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """High-collared crimson-and-violet Gothic vampire mantle pinned by twin spread silver bat-wings."""
    # Draped high-collared nocturnal cloak shoulders descending in a bold V-cape silhouette!
    cape = [(-10.2, 20.0, -1.0), (-9.4, 11.4, -0.2), (0.0, 5.0, 1.0), (9.4, 11.4, -0.2), (10.2, 20.0, -1.0)]
    sc.add_spline_tube(cape, [2.1, 3.0, 3.4, 3.0, 2.1], [1.5, 2.1, 2.4, 2.1, 1.5], M1, 1, n_rings=22, n_sides=8, relief=RELIEF_BROCADE)
    inner = [(-7.8, 21.6, -0.6), (-5.6, 15.2, 0.6), (0.0, 12.2, 1.4), (5.6, 15.2, 0.6), (7.8, 21.6, -0.6)]
    sc.add_spline_tube(inner, [1.6, 2.0, 2.2, 2.0, 1.6], [1.2, 1.5, 1.65, 1.5, 1.2], M4, 2, n_rings=18, n_sides=8)
    # Twin spread serrated silver vampire bat-wings clasping the throat jewel!
    for sx in (-1.0, 1.0):
        wing = [(sx * 1.6, 13.8, 2.4), (sx * 6.8, 17.8, 2.6), (sx * 10.6, 15.6, 2.0)]
        sc.add_spline_tube(wing, [1.7, 1.95, 0.9], [1.15, 1.3, 0.65], M2, 3, n_rings=12, n_sides=8)
        sc.add_crystal_prism((sx * 2.2, 15.6, 2.2), (sx * 0.28, 0.96, 0.05), 7.8, 1.65, M2, 4, n_sides=4)
    sc.add_faceted_gem((0.0, 13.2, 4.0), (3.1, 3.9, 2.3), M3, 5, n_sides=6)


def _sculpt_phantom_opera_clasp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Asymmetric Venetian-Gothic opera mask brooch pierced diagonally by a silver stiletto & plume."""
    # Curved asymmetric masquerade mask body + high pointed right cheek flare
    sc.sculpt_ellipsoid((-0.6, 11.4, 0.4), (7.2, 5.4, 3.2), M4, 1, local_rot=rot_z(10.0), relief=RELIEF_HARLEQUIN)
    flare = [(4.4, 13.6, 1.0), (9.8, 17.4, 1.4), (10.8, 22.8, 1.4)]
    sc.add_spline_tube(flare, [2.0, 2.1, 0.9], [1.3, 1.35, 0.65], M1, 2, n_rings=14, n_sides=8)
    # Diagonal silver stiletto dagger piercing behind the opera mask!
    sc.sculpt_capsule((-9.6, 5.2, -0.6), (8.4, 21.8, -0.4), 1.35, 0.72, M2, 3)
    sc.add_crystal_prism((7.4, 20.8, -0.4), (0.74, 0.67, 0.02), 5.2, 1.6, M2, 4, n_sides=4)
    sc.sculpt_capsule((-9.6, 8.6, -0.4), (-5.8, 4.6, -0.4), 1.15, 1.15, M2, 5)
    # Sweeping non-emissive crimson feather curl + focal ruby hilt gem & twin glowing mask slit eyes
    plume = [(-4.8, 15.2, 1.2), (-8.4, 21.2, 1.4), (-2.6, 25.6, 1.6)]
    sc.add_spline_tube(plume, [1.8, 2.0, 0.95], [1.15, 1.25, 0.6], M5, 6, n_rings=14, n_sides=8, relief=RELIEF_FEATHER_BARBS)
    sc.add_faceted_gem((-9.8, 5.0, -0.4), (2.2, 2.2, 2.0), M3, 8, n_sides=6)
    for ex in (-2.8, 2.2):
        sc.sculpt_ellipsoid((ex, 12.0, 3.4), (1.9, 1.15, 1.4), M3, 7)


def _sculpt_inquisitor_reliquary_kite(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cambered ivory-and-silver Gothic kite shield embossed with a raised 3D gilded cathedral cross."""
    sc.add_shield_crest((0.0, 13.4, 0.0), 17.6, 21.8, 3.4, 2.8, M1, M2, M4, part_base=1, shape="kite", relief=RELIEF_FLUTED_ARMOR)
    # Raised 3D floriated cathedral cross spanning the shield face!
    sc.sculpt_capsule((0.0, 5.2, 3.5), (0.0, 21.0, 3.5), 1.5, 1.5, M2, 6)
    sc.sculpt_capsule((-6.2, 15.2, 3.5), (6.2, 15.2, 3.5), 1.45, 1.45, M2, 7)
    for tx, ty in ((0.0, 21.2), (-6.4, 15.2), (6.4, 15.2), (0.0, 5.0)):
        sc.sculpt_ellipsoid((tx, ty, 3.6), (1.9, 1.9, 1.5), M4, 8)
    sc.add_ring_torus((0.0, 15.2, 3.8), 3.6, 0.95, M4, 9, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 15.2, 4.6), (2.9, 2.9, 2.1), M3, 10)


def _sculpt_nocturne_violin_brooch(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ornate Baroque Treble-Clef & Crimson Bat-Wing Lapel Brooch with glowing musical jewel."""
    # Twin scalloped dark-crimson Gothic bat-wing lapel plates flaring horizontally left & right!
    for sx in (-1.0, 1.0):
        top_w = [(sx * 2.0, 15.0, -0.4), (sx * 8.2, 19.6, -0.6), (sx * 12.6, 17.6, -0.8)]
        sc.add_spline_tube(top_w, [2.1, 2.3, 1.0], [1.25, 1.35, 0.65], M4, 1, n_rings=14, n_sides=8, relief=RELIEF_BROCADE)
        mid_w = [(sx * 2.2, 12.4, -0.4), (sx * 7.8, 14.2, -0.6), (sx * 10.6, 10.6, -0.8)]
        sc.add_spline_tube(mid_w, [2.0, 2.1, 0.95], [1.2, 1.25, 0.6], M1, 2, n_rings=12, n_sides=8)
        sc.add_faceted_gem((sx * 6.8, 17.4, 0.8), (1.6, 1.6, 1.3), M3, 3, n_sides=6)
    # Iconic sweeping Baroque rose-gold Treble Clef (G-clef) rising proudly through the center!
    clef_spiral = [
        (1.0, 11.8, 1.6), (4.6, 13.6, 1.8), (3.4, 17.2, 1.8),
        (-1.4, 17.4, 1.8), (-4.4, 13.6, 1.8), (-2.2, 9.2, 1.6), (3.2, 9.2, 1.6),
    ]
    sc.add_spline_tube(clef_spiral, [1.55, 1.75, 1.7, 1.7, 1.75, 1.7, 1.5], [1.3, 1.45, 1.4, 1.4, 1.45, 1.4, 1.25], M2, 4, n_rings=24, n_sides=8)
    clef_stem = [
        (0.4, 17.2, 1.6), (2.4, 22.4, 1.4), (0.0, 26.0, 1.4),
        (-2.2, 22.8, 1.4), (0.0, 14.0, 1.4), (0.0, 6.2, 1.4), (-3.0, 4.4, 1.4),
    ]
    sc.add_spline_tube(clef_stem, [1.45, 1.6, 1.65, 1.5, 1.5, 1.45, 1.2], [1.2, 1.3, 1.35, 1.25, 1.25, 1.2, 1.05], M2, 5, n_rings=26, n_sides=8)
    sc.sculpt_ellipsoid((-3.4, 4.2, 1.4), (1.9, 1.9, 1.9), M2, 6)
    # Radiant rose-magenta faceted musical gem nestled inside the baroque treble-clef spiral!
    sc.add_faceted_gem((0.2, 13.2, 3.0), (3.2, 3.8, 2.3), M3, 7, n_sides=8)


def _sculpt_plague_herb_thurible(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Belt-strapped twin-vial plague-doctor pomander leather pouch with curved brass beak clasp."""
    # Twin sturdy brass belt-loop straps rising cleanly at top (unmistakable hip-belt pouch!)
    for sx in (-5.0, 5.0):
        sc.add_beveled_box((sx, 22.2, -0.4), (3.0, 5.0, 3.8), 0.55, M2, 1)
    # Plump stitched olive-and-leather Gothic apothecary pomander pouch body + overlapping front flap
    sc.add_beveled_box((0.0, 12.0, -0.4), (13.4, 15.2, 7.2), 1.6, M1, 2, top_scale=0.92, relief=RELIEF_BONE_VEIN)
    sc.add_beveled_box((0.0, 16.4, 1.4), (14.4, 7.6, 6.2), 1.3, M4, 3, top_scale=0.96, relief=RELIEF_BROCADE)
    # Iconic sculpted curved brass Plague-Doctor Beak Latch Clasp locking the front pouch flap!
    beak = [(0.0, 15.8, 4.2), (0.0, 12.6, 7.6), (0.0, 8.6, 6.6)]
    sc.add_spline_tube(beak, [2.7, 2.1, 0.95], [2.4, 1.85, 0.85], M2, 4, n_rings=14, n_sides=8)
    sc.add_faceted_gem((0.0, 16.4, 5.2), (2.2, 2.2, 1.6), M3, 5, n_sides=6)
    # Twin glowing plague-lime apothecary herb vials holstered diagonally on left & right pouch flanks!
    for idx, (sx, tilt) in enumerate([(-1.0, 14.0), (1.0, -14.0)]):
        rm = rot_z(tilt)
        sc.sculpt_capsule((sx * 8.4, 7.8, 1.0), (sx * 9.8, 16.2, 1.0), 2.55, 2.45, M3, 6 + idx, flat_caps=True)
        for ry in (9.6, 14.6):
            sc.add_ring_torus((sx * (8.4 + (ry - 7.8) * 0.16), ry, 1.0), 2.8, 0.78, M2, 8, rot_mat=rm @ rot_x(86.0), n_seg=14, n_sides=6)
        sc.sculpt_capsule((sx * 9.8, 16.2, 1.0), (sx * 10.3, 18.6, 1.0), 1.65, 1.9, M4, 9, flat_caps=True)


def _sculpt_crimson_coffin_reaper_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Ivory-bone & dark-steel Reaper signet topped by a pointed coffin bezel & twin silver scythes."""
    rm = rot_x(24.0) @ rot_y(14.0)
    sc.add_ring_torus((0.0, 10.0, -0.4), 7.0, 2.25, M1, 1, rot_mat=rm, n_seg=20, n_sides=8, relief=RELIEF_BONE_VEIN)
    # Twin curved silver mini-scythe blades flaring outward from the coffin bezel
    for sx in (-1.0, 1.0):
        scythe = [(sx * 2.8, 16.4, 1.4), (sx * 9.8, 19.2, 1.6), (sx * 10.2, 24.4, 1.4), (sx * 6.0, 25.4, 1.2)]
        sc.add_spline_tube(scythe, [1.85, 2.1, 1.5, 0.8], [1.35, 1.5, 1.1, 0.65], M2, 2, n_rings=14, n_sides=8)
    # Hexagonal tapered Gothic coffin-lid bezel + glowing spectral cyan soul crystal
    sc.add_beveled_box((0.0, 18.6, 1.8), (7.2, 8.2, 4.4), 1.1, M4, 3, top_scale=0.76, relief=RELIEF_BONE_VEIN)
    sc.add_faceted_gem((0.0, 18.8, 3.8), (3.4, 4.6, 2.5), M3, 4, n_sides=6)
    sc.add_crystal_prism((0.0, 23.0, 1.8), (0.0, 1.0, 0.0), 3.6, 1.8, M1, 5, n_sides=4)


def _sculpt_blood_pocket_chronometer(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hinged open-lid Gothic silver pocket-chronometer with Roman hands, spire lid & chain fob."""
    # Main tilted Gothic silver pocket-watch body (distinct open-lid locket silhouette!)
    sc.sculpt_ellipsoid((2.2, 10.2, 0.0), (7.6, 7.6, 3.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((2.2, 10.2, 1.4), 6.8, 1.25, M2, 2, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((2.2, 10.2, 2.2), (5.6, 5.6, 1.3), M4, 3)
    sc.add_faceted_gem((2.2, 10.2, 3.3), (3.4, 3.4, 1.6), M3, 4, n_sides=8)
    # Sharp Gothic clock hands projecting cleanly across the illuminated face
    sc.sculpt_capsule((2.2, 10.2, 4.2), (2.2, 14.8, 4.2), 0.72, 0.52, M1, 5)
    sc.sculpt_capsule((2.2, 10.2, 4.2), (5.6, 11.4, 4.2), 0.72, 0.52, M2, 6)
    # Hinged Gothic cathedral-crested watch lid flipped OPEN up-left at 120 deg!
    lid_rm = rot_y(42.0) @ rot_z(34.0)
    sc.sculpt_ellipsoid((-5.2, 19.4, 1.0), (6.6, 6.2, 1.8), M1, 7, local_rot=lid_rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-5.2, 19.4, 1.6), 6.0, 1.0, M2, 8, rot_mat=lid_rm, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.2, 19.4, 2.4), (2.2, 2.2, 1.4), M3, 9)
    # Upper-right winding stem & ornate silver fob ring
    sc.sculpt_capsule((6.4, 16.4, 0.0), (8.6, 19.4, 0.0), 1.45, 1.35, M2, 10, flat_caps=True)
    sc.add_ring_torus((9.8, 21.4, 0.0), 2.5, 0.85, M2, 11, n_seg=14, n_sides=6)


def _sculpt_belfry_spur_boots(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pointed iron-and-crimson Gothic armored cavalry boot with silver rowel spur & fiery dash jet."""
    sc.sculpt_capsule((1.0, 6.4, 0.0), (0.2, 21.2, 0.0), 3.8, 4.2, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    # Sharp upturned Gothic medieval sabaton prow toe
    prow = [(1.2, 5.2, 0.0), (7.0, 5.4, 0.0), (11.4, 9.0, 0.0)]
    sc.add_spline_tube(prow, [3.6, 3.0, 1.1], [4.2, 3.4, 1.25], M2, 2, n_rings=14, n_sides=8)
    sc.add_beveled_box((4.4, 3.4, 0.0), (13.4, 2.2, 7.0), 0.65, M4, 3)
    sc.add_ring_torus((0.2, 20.4, 0.0), 4.6, 1.25, M2, 4, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)
    # Front gothic shin keel blade + rear glowing crimson dash-jet trail & silver rowel spur!
    sc.add_crystal_prism((3.6, 14.0, 0.0), (0.18, 0.98, 0.0), 7.6, 2.0, M2, 5, n_sides=4)
    plume = [(-3.0, 10.2, 0.0), (-7.8, 15.6, 0.0), (-10.6, 21.8, 0.0)]
    sc.add_spline_tube(plume, [2.2, 2.05, 0.85], [1.25, 1.15, 0.55], M3, 6, n_rings=14, n_sides=8)
    sc.add_ring_torus((-6.6, 6.4, 0.0), 2.3, 0.72, M2, 7, n_seg=8, n_sides=6)
    sc.sculpt_capsule((-3.0, 6.8, 0.0), (-6.2, 6.4, 0.0), 1.1, 0.9, M2, 8)


def _sculpt_iron_maiden_bulwark(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled pointed chevron Gothic siege buckler studded with forged iron spikes & ruby grate."""
    sc.add_crystal_prism((0.0, 8.6, 0.0), (0.0, -1.0, 0.0), 6.2, 7.6, M4, 1, n_sides=4, tip_frac=0.72)
    sc.add_beveled_box((0.0, 12.6, 0.0), (17.8, 10.6, 4.4), 0.9, M4, 2, top_scale=0.92, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 13.0, 0.8), (14.4, 8.6, 4.2), 0.85, M1, 3, top_scale=0.86, relief=RELIEF_VORONOI_BASALT)
    # Pointed Gothic iron-maiden top crown spike + flanking edge spikes!
    sc.add_crystal_prism((0.0, 18.0, 0.6), (0.0, 1.0, 0.0), 7.0, 4.4, M2, 4, n_sides=4, tip_frac=0.68)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 8.4, 13.0, 0.6), (sx, 0.15, 0.2), 3.8, 1.5, M2, 5, n_sides=4)
        sc.add_crystal_prism((sx * 5.2, 12.8, 2.8), (sx * 0.25, 0.0, 0.96), 4.2, 1.35, M2, 6, n_sides=4)
    sc.sculpt_capsule((0.0, 4.2, 2.8), (0.0, 19.6, 2.8), 1.45, 1.15, M2, 7)
    sc.add_ring_torus((0.0, 12.8, 2.8), 4.0, 1.1, M2, 8, n_seg=8, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 3.8), (3.1, 3.1, 2.2), M3, 9, n_sides=6)


def _sculpt_crimson_vial_rosary(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hanging Gothic silver rosary chain-loop cradling twin tilted teardrop blood-mana glass vials."""
    # Draped silver Gothic rosary necklace arch suspending two angled teardrop crystal phials!
    chain = [(-8.6, 20.8, -0.6), (-5.8, 24.4, -0.4), (0.0, 25.4, -0.2), (5.8, 24.4, -0.4), (8.6, 20.8, -0.6)]
    sc.add_spline_tube(chain, [1.2, 1.15, 1.25, 1.15, 1.2], [1.1, 1.05, 1.15, 1.05, 1.1], M2, 1, n_rings=18, n_sides=6)
    # Ornate Gothic silver trefoil cross clasp at upper-center
    sc.add_beveled_box((0.0, 18.8, 0.4), (3.2, 6.2, 2.4), 0.5, M2, 2)
    sc.add_beveled_box((0.0, 19.4, 0.4), (6.4, 2.4, 2.4), 0.5, M2, 3)
    # Twin tilted glowing teardrop sapphire-cyan & crimson mana vials suspended cleanly on chains!
    for idx, (vx, vy, tilt, mat_c) in enumerate([(-5.2, 10.6, 18.0, M1), (5.2, 10.6, -18.0, M4)]):
        rm = rot_z(tilt)
        sc.sculpt_capsule((vx * 0.72, 18.4, 0.2), (vx, vy + 4.4, 0.6), 0.95, 0.95, M2, 4 + idx)
        sc.add_faceted_gem((vx, vy, 0.8), (4.0, 5.4, 3.6), M3, 6 + idx, rot_mat=rm, n_sides=8)
        sc.add_ring_torus((vx, vy + 0.6, 0.8), 4.2, 0.9, mat_c, 8 + idx, rot_mat=rm @ rot_x(84.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((vx, vy + 4.2, 0.8), 2.1, 0.75, M2, 10, rot_mat=rm @ rot_x(84.0), n_seg=12, n_sides=6)
    sc.add_faceted_gem((0.0, 19.4, 1.8), (1.8, 2.2, 1.5), M3, 11, n_sides=6)


def _sculpt_gargoyle_obsidian_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Gargoyle Obsidian Thruster Wings: carved stone wings, iron ribs & ember jet pods."""
    sc.add_beveled_box((0.0, 14.0, 0.0), (7.4, 11.2, 5.0), 1.25, M4, 1, relief=RELIEF_VORONOI_BASALT)
    sc.add_faceted_gem((0.0, 14.6, 3.0), (2.8, 3.5, 1.9), M3, 2, n_sides=6)
    for sx in (-1.0, 1.0):
        # Twin angled dark-iron gargoyle turbine thruster pods mounted mid-back
        sc.add_ring_torus((sx * 6.4, 14.2, 0.2), 3.4, 1.05, M2, 3, rot_mat=rot_x(64.0) @ rot_y(sx * 24.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 6.4, 14.2, 0.4), (2.2, 2.2, 2.2), M3, 4)
        # Jagged carved obsidian-and-basalt gargoyle stone wing spars arcing boldly up & out!
        upper = [(sx * 3.2, 17.6, 0.0), (sx * 9.8, 24.8, -0.6), (sx * 15.2, 23.2, -1.0)]
        sc.add_spline_tube(upper, [2.35, 2.15, 0.95], [1.4, 1.25, 0.6], M1, 5, n_rings=14, n_sides=8, relief=RELIEF_VORONOI_BASALT)
        mid = [(sx * 4.4, 14.4, -0.2), (sx * 11.4, 18.4, -0.8), (sx * 14.6, 15.6, -1.0)]
        sc.add_spline_tube(mid, [2.1, 1.9, 0.85], [1.2, 1.05, 0.55], M2, 6, n_rings=12, n_sides=8)
        # Roaring fiery-crimson volcanic jet thruster cones blasting downward!
        sc.add_crystal_prism((sx * 6.2, 11.2, -0.2), (sx * 0.34, -0.94, 0.0), 6.8, 2.35, M3, 7, n_sides=6)
        sc.add_crystal_prism((sx * 3.0, 9.2, -0.2), (sx * 0.16, -0.98, 0.0), 5.0, 1.65, M3, 8, n_sides=4)


def _sculpt_nosferatu_bloodmoon_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Nosferatu Bloodmoon Shadow Wings: razor-clawed sovereign vampire wings & crimson veins."""
    sc.add_beveled_box((0.0, 13.8, 0.0), (6.8, 10.8, 4.8), 1.2, M4, 1, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 14.8, 2.7), 3.4, 0.9, M2, 2, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.8, 3.4), (2.7, 2.7, 2.1), M3, 3)
    for sx in (-1.0, 1.0):
        # Sweeping high-arching silver-clawed vampire wing leading bone spar
        spar = [(sx * 2.8, 16.2, 0.0), (sx * 8.6, 24.6, -0.5), (sx * 14.6, 27.0, -1.0), (sx * 15.2, 22.0, -1.2)]
        sc.add_spline_tube(spar, [2.4, 2.2, 1.55, 0.85], [1.65, 1.45, 1.1, 0.65], M2, 4, n_rings=16, n_sides=8)
        # Four full scalloped midnight-violet & glowing crimson bloodmoon vampire wing pinions!
        for fi, (fy0, fx1, fy1, frad, mat) in enumerate([
            (18.0, 15.0, 24.4, 2.65, M1),
            (15.0, 14.4, 18.8, 2.55, M3),
            (12.2, 12.8, 13.6, 2.35, M1),
            (9.6, 10.4, 8.8, 2.05, M4),
        ]):
            pts = [(sx * 3.0, fy0, 0.0), (sx * (fx1 * 0.60), (fy0 + fy1) * 0.5 + 1.8, -0.6), (sx * fx1, fy1, -1.1)]
            sc.add_spline_tube(pts, [frad, frad * 1.06, 0.92], [1.45, 1.25, 0.62], mat, 5 + fi, relief=RELIEF_CHITIN, n_rings=12, n_sides=8)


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
    """Return Batch 08 Part B: 66 items, 66 unique recipes, 12 complete 3-piece armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Strict Giáp: 29..42 · DR <= 0.18)
    # Tổng Giáp (tổng 3 mảnh + thưởng trọn bộ):
    #   Caster / Bard / Alchemist (29..32):
    #     nocturne_opera_bard (29), stained_glass_mage (31),
    #     plague_beak_alchemist (32)
    #   Engineer / Ranger / Rogue / Summoner / Chrono (33..37):
    #     bloodmoon_stalker_ranger (33), nosferatu_coven_summoner (33),
    #     engineer_blood_cathedral (34), masquerade_phantom_rogue (34),
    #     belfry_clocktower_chrono (35), engineer_silver_hunter (36, DR 0.06),
    #     engineer_crimson_organ (37, DR 0.08)
    #   Melee / Paladin Tank Cap (39..42, max DR 0.18):
    #     gargoyle_blood_melee (39, DR 0.06),
    #     silver_inquisitor_paladin (42, DR 0.08 + 0.10 = 0.18)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_blood_cathedral": {
            "title": "TRỌN BỘ KỸ SƯ HUYẾT THIẾT THÁNH ĐƯỜNG",
            "desc": "+26% Sát thương · +1 Ô Tháp Pháo · +16% Tốc đánh · +7.5 Mana/giây & +6 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.26,
            "turret_slots": 1,
            "haste_bonus": 0.16,
            "mp_regen": 7.5,
            "defense": 6,
        },
        "engineer_silver_hunter": {
            "title": "TRỌN BỘ KỸ SƯ DIỆT MA CÀ RỒNG BẠC",
            "desc": "+28% Sát thương · +2 Ô Tháp Pháo · +16% Chí mạng · +16% Tốc đánh · +7 Giáp & Giảm 6% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.28,
            "turret_slots": 2,
            "crit_bonus": 0.16,
            "haste_bonus": 0.16,
            "defense": 7,
            "dmg_reduction": 0.06,
        },
        "engineer_crimson_organ": {
            "title": "TRỌN BỘ KỸ SƯ ĐẠI PHONG CẦM ĐỎ",
            "desc": "+31% Sát thương · +2 Ô Tháp Pháo · +19% Tốc đánh · +16% Chí mạng · +9.0 Mana/giây · +7 Giáp & Giảm 8% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.31,
            "turret_slots": 2,
            "haste_bonus": 0.19,
            "crit_bonus": 0.16,
            "mp_regen": 9.0,
            "defense": 7,
            "dmg_reduction": 0.08,
        },
        "gargoyle_blood_melee": {
            "title": "TRỌN BỘ TRỌNG GIÁP QUỶ ĐÁ HUYẾT THIẾT",
            "desc": "+27% Sát thương Cận Chiến · Hút 4 Máu · +17% Tốc đánh · +7 Giáp & Giảm 6% Sát thương nhận!",
            "class_id": "melee",
            "dmg_bonus": 0.27,
            "lifesteal": 4,
            "haste_bonus": 0.17,
            "defense": 7,
            "dmg_reduction": 0.06,
        },
        "bloodmoon_stalker_ranger": {
            "title": "TRỌN BỘ THỢ SĂN NỎ TRĂNG MÁU",
            "desc": "+27% Sát thương Tầm Xa · +20% Chí mạng · +18% Tốc chạy · +15% Tốc đánh & +6 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.27,
            "crit_bonus": 0.20,
            "move_bonus": 0.18,
            "haste_bonus": 0.15,
            "defense": 6,
        },
        "stained_glass_mage": {
            "title": "TRỌN BỘ ĐẠI GIÁM MỤC KÍNH MÀU ĐỎ",
            "desc": "+30% Sát thương Phép · +16.0 Mana/giây Hồi Mana · -23% Hao Mana · +16% Tốc đánh & +6 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.30,
            "mp_regen": 16.0,
            "mana_discount": 0.23,
            "haste_bonus": 0.16,
            "defense": 6,
        },
        "nosferatu_coven_summoner": {
            "title": "TRỌN BỘ HUYẾT VƯƠNG DƠI ĐÊM",
            "desc": "+29% Sát thương Triệu Hồi · +2 Ô Linh Thú · +14.0 Mana/giây Hồi Mana · +15% Tốc chạy & +6 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.29,
            "summon_slots": 2,
            "mp_regen": 14.0,
            "move_bonus": 0.15,
            "defense": 6,
        },
        "masquerade_phantom_rogue": {
            "title": "TRỌN BỘ BÓNG MA VŨ HỘI ĐÊM ĐỎ",
            "desc": "+28% Sát thương Ám Sát · +20% Chí mạng · +21% Tốc chạy · -26% Hồi lướt & +7 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.28,
            "crit_bonus": 0.20,
            "move_bonus": 0.21,
            "dash_cdr": 0.26,
            "defense": 7,
        },
        "silver_inquisitor_paladin": {
            "title": "TRỌN BỘ THÁNH PHÁN QUAN BẠC CỔ",
            "desc": "+8 Giáp · Giảm 10% Sát thương nhận · +5.5 Máu/giây · Phản đòn 60% & +19% Sát thương!",
            "class_id": "paladin",
            "defense": 8,
            "dmg_reduction": 0.10,
            "hp_regen": 5.5,
            "thorns_pct": 0.60,
            "dmg_bonus": 0.19,
        },
        "nocturne_opera_bard": {
            "title": "TRỌN BỘ NHẠC SƯ DẠ KHÚC ĐỎ THẪM",
            "desc": "+25% Sát thương · +20% Tốc đánh · +19% Tốc chạy · +5.0 Máu/giây · +9.5 Mana/giây & +5 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.25,
            "haste_bonus": 0.20,
            "move_bonus": 0.19,
            "hp_regen": 5.0,
            "mp_regen": 9.5,
            "defense": 5,
        },
        "plague_beak_alchemist": {
            "title": "TRỌN BỘ Y SƯ MỎ CHIM DỊCH HẠCH",
            "desc": "+27% Sát thương · +40% Hiệu lực Bình Thuốc · Hút 4 Máu · +4.5 Máu/giây & +6 Giáp!",
            "class_id": "alchemist",
            "dmg_bonus": 0.27,
            "potion_boost": 0.40,
            "lifesteal": 4,
            "hp_regen": 4.5,
            "defense": 6,
        },
        "belfry_clocktower_chrono": {
            "title": "TRỌN BỘ THÁP CHUÔNG ĐÊM ĐỎ THỜI KHÔNG",
            "desc": "+28% Sát thương · +21% Tốc đánh · -21% Hao Mana · -24% Hồi lướt · +11.0 Mana/giây & +7 Giáp!",
            "class_id": "chronomancer",
            "dmg_bonus": 0.28,
            "haste_bonus": 0.21,
            "mana_discount": 0.21,
            "dash_cdr": 0.24,
            "mp_regen": 11.0,
            "defense": 7,
        },
    }

    # Hue-locked selective HDR emissive presets (applied ONLY on focal Gothic cores M3)
    # 100% RGB hue parity between M3 albedo palette, emissive tuple, and item glow list:
    #   crimson_core <-> EMI_BLOOD_RUBY      <-> [1.0, 0.34, 0.42]
    #   cyan_core    <-> EMI_MOON_SILVER     <-> [0.42, 0.92, 1.0]
    #   flame_core   <-> EMI_VAMPIRE_EMBER   <-> [1.0, 0.60, 0.24]
    #   magenta_core <-> EMI_VELVET_ROSE     <-> [1.0, 0.50, 0.86]
    #   void_core    <-> EMI_NOCTURNE_VIOLET <-> [0.74, 0.50, 1.0]
    #   gold_core    <-> EMI_CATHEDRAL_GOLD  <-> [1.0, 0.86, 0.36]
    #   lime_core    <-> EMI_PLAGUE_LIME     <-> [0.54, 1.0, 0.42]
    EMI_BLOOD_RUBY = {3: ((255, 148, 158), (236, 48, 68))}
    EMI_MOON_SILVER = {3: ((178, 248, 255), (52, 212, 248))}
    EMI_VAMPIRE_EMBER = {3: ((255, 218, 128), (248, 122, 34))}
    EMI_VELVET_ROSE = {3: ((255, 172, 236), (226, 68, 198))}
    EMI_NOCTURNE_VIOLET = {3: ((216, 174, 255), (144, 78, 242))}
    EMI_CATHEDRAL_GOLD = {3: ((255, 244, 174), (244, 180, 46))}
    EMI_PLAGUE_LIME = {3: ((194, 255, 138), (82, 232, 62))}

    GLOW_RUBY = [1.0, 0.34, 0.42]
    GLOW_MOON = [0.42, 0.92, 1.0]
    GLOW_EMBER = [1.0, 0.60, 0.24]
    GLOW_ROSE = [1.0, 0.50, 0.86]
    GLOW_VIOLET = [0.74, 0.50, 1.0]
    GLOW_GOLD = [1.0, 0.86, 0.36]
    GLOW_LIME = [0.54, 1.0, 0.42]

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_blood_cathedral (Engineer — 34 Giáp total)
        # Disjoint Engineer Combo #1: boiler + plate
        # ======================================================================
        _armor_item(
            "helm_engineer_blood_cathedral",
            "Mũ Tháp Vòm Huyết Thiết Thánh Đường",
            "+42 Máu, +34 Mana, +9 Giáp, +9% Tốc đánh · Mũ chóp nhọn kiến trúc Thánh Đường rèn huyết thiết gắn cặp kính hoa hồng đỏ dẫn dòng năng lượng đêm thẫm (Trọn bộ: +26% Sát thương, +1 Ô Tháp Pháo & +16% Tốc đánh).",
            "head", "engineer_blood_cathedral",
            {"bonus_hp": 42, "bonus_mana": 34, "defense": 9, "haste_bonus": 0.09},
            GLOW_RUBY,
            "helm", {"helm_style": "knight", "relief": RELIEF_FLUTED_ARMOR},
            {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            EMI_BLOOD_RUBY, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_blood_cathedral_helm,
        ),
        _armor_item(
            "chest_engineer_blood_cathedral",
            "Giáp Lò Hơi Huyết Thiết Thánh Đường",
            "+62 Máu, +46 Mana, +11 Giáp, +13% Sát thương · Thân giáp huyết thiết gắn hai ống khói bạc và lò nén huyết ngọc cung cấp áp suất cho lưới tháp pháo giữ đại sảnh (Trọn bộ: +26% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_blood_cathedral",
            {"bonus_hp": 62, "bonus_mana": 46, "defense": 11, "dmg_bonus": 0.13},
            GLOW_RUBY,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            EMI_BLOOD_RUBY, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_blood_cathedral",
            "Ủng Tấm Huyết Thiết Thánh Đường",
            "+36 Máu, +8 Giáp, +15% Tốc chạy, +7% Tốc đánh · Ủng bọc tấm huyết thiết đính đinh bạc bám vững trên nền đá cổ giữa màn đêm đỏ (Trọn bộ: +26% Sát thương & +7.5 Mana/giây).",
            "legs", "engineer_blood_cathedral",
            {"bonus_hp": 36, "defense": 8, "move_bonus": 0.15, "haste_bonus": 0.07},
            GLOW_RUBY,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 02: engineer_silver_hunter (Engineer — 36 Giáp total, DR 0.06)
        # Disjoint Engineer Combo #2: reactor + stride
        # ======================================================================
        _armor_item(
            "helm_engineer_silver_hunter",
            "Mũ Ba Góc Kính Bạc Diệt Ma Cà Rồng",
            "+44 Máu, +38 Mana, +9 Giáp, +12% Chí mạng · Mũ ba góc viền bạc gắn cặp kính quang học ánh trăng và đôi cọc bạc săn bóng tối dưới trời huyết nguyệt (Trọn bộ: +28% Sát thương, +2 Ô Tháp Pháo & Giảm 6% Sát thương nhận).",
            "head", "engineer_silver_hunter",
            {"bonus_hp": 44, "bonus_mana": 38, "defense": 9, "crit_bonus": 0.12},
            GLOW_MOON,
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "blood_ruby", 3: "cyan_core", 4: "leather_dark"},
            EMI_MOON_SILVER, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_silver_hunter_helm,
        ),
        _armor_item(
            "chest_engineer_silver_hunter",
            "Giáp Lõi Trăng Bạc Diệt Ma Cà Rồng",
            "+64 Máu, +50 Mana, +12 Giáp, +14% Sát thương, +7% Chí mạng · Thân giáp bọc bạc nguyên chất tích hợp lõi tụ ánh trăng khóa chuẩn từng sinh vật đêm (Trọn bộ: +28% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_silver_hunter",
            {"bonus_hp": 64, "bonus_mana": 50, "defense": 12, "dmg_bonus": 0.14, "crit_bonus": 0.07},
            GLOW_MOON,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "blood_ruby", 3: "cyan_core", 4: "leather_dark"},
            EMI_MOON_SILVER, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_silver_hunter",
            "Ủng Lướt Bạc Diệt Ma Cà Rồng",
            "+36 Máu, +8 Giáp, +17% Tốc chạy, +8% Chí mạng · Ủng da sẫm bọc nẹp bạc gắn cánh tản gió giúp kỹ sư truy kích mục tiêu qua mái ngói thánh đường (Trọn bộ: +28% Sát thương & +16% Tốc đánh).",
            "legs", "engineer_silver_hunter",
            {"bonus_hp": 36, "defense": 8, "move_bonus": 0.17, "crit_bonus": 0.08},
            GLOW_MOON,
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "silver", 2: "blood_ruby", 3: "cyan_core", 4: "leather_dark"},
            EMI_MOON_SILVER, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 03: engineer_crimson_organ (Flagship Engineer — 37 Giáp, DR 0.08)
        # Disjoint Engineer Combo #3: cloak + servo
        # ======================================================================
        _armor_item(
            "helm_engineer_crimson_organ",
            "Mũ Ống Sáo Đại Phong Cầm Đỏ",
            "+50 Máu, +48 Mana, +10 Giáp, +12% Chí mạng, +10% Tốc đánh · Mũ kỹ sư đỉnh gắn năm ống đại phong cầm đồng thau vang rền sóng âm cộng hưởng huyết ngọc (Trọn bộ: +31% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_crimson_organ",
            {"bonus_hp": 50, "bonus_mana": 48, "defense": 10, "crit_bonus": 0.12, "haste_bonus": 0.10},
            GLOW_RUBY,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "crimson_metal", 3: "crimson_core", 4: "mahogany"},
            EMI_BLOOD_RUBY, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_crimson_organ_helm,
        ),
        _armor_item(
            "chest_engineer_crimson_organ",
            "Áo Choàng Khung Cơ Đại Phong Cầm Đỏ",
            "+70 Máu, +58 Mana, +12 Giáp, +15% Sát thương, +10% Tốc đánh · Áo choàng cổ cao viền đồng thau nạm trâm huyết ngọc điều phối dàn tháp pháo đồng thanh khai hỏa (Trọn bộ: +31% Sát thương & Giảm 8% Sát thương nhận).",
            "body", "engineer_crimson_organ",
            {"bonus_hp": 70, "bonus_mana": 58, "defense": 12, "dmg_bonus": 0.15, "haste_bonus": 0.10},
            GLOW_RUBY,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "crimson_metal", 3: "crimson_core", 4: "mahogany"},
            EMI_BLOOD_RUBY, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_crimson_organ",
            "Ủng Trợ Lực Đại Phong Cầm Đỏ",
            "+42 Máu, +36 Mana, +8 Giáp, +17% Tốc chạy, +9% Tốc đánh · Ủng gắn trục đẩy cơ khí đồng thau truyền nhịp chân mạnh mẽ giữa đại sảnh đêm đỏ (Trọn bộ: +31% Sát thương & +9.0 Mana/giây).",
            "legs", "engineer_crimson_organ",
            {"bonus_hp": 42, "bonus_mana": 36, "defense": 8, "move_bonus": 0.17, "haste_bonus": 0.09},
            GLOW_RUBY,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "crimson_metal", 3: "crimson_core", 4: "mahogany"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 04: gargoyle_blood_melee (Melee — 39 Giáp total, DR 0.06)
        # ======================================================================
        _armor_item(
            "helm_gargoyle_blood_melee",
            "Đại Mũ Sừng Quỷ Đá Huyết Thiết",
            "+54 Máu, +10 Giáp, +10% Sát thương, Hút 2 Máu · Đại mũ đá hoa cương tạc sừng quỷ đá uốn cong viền huyết thiết rực lửa chiến đấu (Trọn bộ: +27% Sát thương Cận Chiến, Hút 4 Máu & Giảm 6% Sát thương nhận).",
            "head", "gargoyle_blood_melee",
            {"bonus_hp": 54, "defense": 10, "dmg_bonus": 0.10, "lifesteal": 2},
            GLOW_EMBER,
            "helm", {"helm_style": "horned", "relief": RELIEF_VORONOI_BASALT},
            {1: "granite_slate", 2: "crimson_metal", 3: "flame_core", 4: "dark_steel"},
            EMI_VAMPIRE_EMBER, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_gargoyle_blood_helm,
        ),
        _armor_item(
            "chest_gargoyle_blood_melee",
            "Trọng Giáp Quỷ Đá Huyết Thiết",
            "+76 Máu, +13 Giáp, +14% Sát thương, +10% Tốc đánh · Trọng giáp chạm khắc đá bazan bọc nẹp thép đỏ kiên cố như tượng quỷ gác mái thánh đường (Trọn bộ: +27% Sát thương & Hút 4 Máu).",
            "body", "gargoyle_blood_melee",
            {"bonus_hp": 76, "defense": 13, "dmg_bonus": 0.14, "haste_bonus": 0.10},
            GLOW_EMBER,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_VORONOI_BASALT},
            {1: "granite_slate", 2: "crimson_metal", 3: "flame_core", 4: "dark_steel"},
            EMI_VAMPIRE_EMBER, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_gargoyle_blood_melee",
            "Ủng Trọng Giáp Quỷ Đá Huyết Thiết",
            "+46 Máu, +9 Giáp, +14% Tốc chạy, +9% Tốc đánh · Ủng tấm đá bazan bọc móng huyết thiết nghiền nát mọi bước cản trên chiến trường (Trọn bộ: +27% Sát thương & +17% Tốc đánh).",
            "legs", "gargoyle_blood_melee",
            {"bonus_hp": 46, "defense": 9, "move_bonus": 0.14, "haste_bonus": 0.09},
            GLOW_EMBER,
            "greaves", {"greave_style": "plate", "relief": RELIEF_VORONOI_BASALT},
            {1: "granite_slate", 2: "crimson_metal", 3: "flame_core", 4: "dark_steel"},
            EMI_VAMPIRE_EMBER, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # SET 05: bloodmoon_stalker_ranger (Ranger — 33 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_bloodmoon_stalker_ranger",
            "Mũ Rộng Vành Lông Đỏ Thợ Săn Trăng Máu",
            "+38 Máu, +9 Giáp, +13% Chí mạng, +10% Tốc chạy · Mũ vành rộng gắn khóa bạc, lông vũ đỏ thẫm và mắt kính ngắm trăng máu bách phát bách trúng (Trọn bộ: +27% Sát thương Tầm Xa & +20% Chí mạng).",
            "head", "bloodmoon_stalker_ranger",
            {"bonus_hp": 38, "defense": 9, "crit_bonus": 0.13, "move_bonus": 0.10},
            GLOW_RUBY,
            "helm", {"helm_style": "knight", "relief": RELIEF_FEATHER_BARBS},
            {1: "mahogany", 2: "silver", 3: "crimson_core", 4: "leather_dark", 5: "blood_ruby"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_bloodmoon_stalker_helm,
        ),
        _armor_item(
            "chest_bloodmoon_stalker_ranger",
            "Áo Choàng Da Thợ Săn Trăng Máu",
            "+52 Máu, +11 Giáp, +14% Sát thương, +10% Chí mạng · Áo choàng da thuộc gỗ gụ viền bạc gọn gàng giữ đường bắn ổn định giữa đêm sương (Trọn bộ: +27% Sát thương & +18% Tốc chạy).",
            "body", "bloodmoon_stalker_ranger",
            {"bonus_hp": 52, "defense": 11, "dmg_bonus": 0.14, "crit_bonus": 0.10},
            GLOW_RUBY,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "mahogany", 2: "silver", 3: "crimson_core", 4: "leather_dark"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_bloodmoon_stalker_ranger",
            "Ủng Săn Đêm Nỏ Trăng Máu",
            "+34 Máu, +7 Giáp, +19% Tốc chạy, +8% Chí mạng · Ủng da cao cổ gắn khóa bạc lướt êm không tiếng động trên dãy mái thánh đường (Trọn bộ: +27% Sát thương & +20% Chí mạng).",
            "legs", "bloodmoon_stalker_ranger",
            {"bonus_hp": 34, "defense": 7, "move_bonus": 0.19, "crit_bonus": 0.08},
            GLOW_RUBY,
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "mahogany", 2: "silver", 3: "crimson_core", 4: "leather_dark"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 06: stained_glass_mage (Mage — 31 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_stained_glass_mage",
            "Mũ Giám Mục Kính Màu Thánh Đường",
            "+38 Máu, +80 Mana, +8 Giáp, -13% Hao Mana · Mũ giám mục chóp cao nạm khung vàng ôm lấy ô kính màu đỏ hồng rực rỡ hội tụ ma lực đêm trăng (Trọn bộ: +30% Sát thương Phép & +16.0 Mana/giây).",
            "head", "stained_glass_mage",
            {"bonus_hp": 38, "bonus_mana": 80, "defense": 8, "mana_discount": 0.13},
            GLOW_ROSE,
            "helm", {"helm_style": "crown", "relief": RELIEF_BROCADE},
            {1: "royal_velvet", 2: "gold", 3: "magenta_core", 4: "starlight_blue"},
            EMI_VELVET_ROSE, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_stained_glass_mitre_helm,
        ),
        _armor_item(
            "chest_stained_glass_mage",
            "Pháp Bào Nhung Đỏ Kính Màu",
            "+52 Máu, +100 Mana, +10 Giáp, +15% Sát thương, +8.5 Mana/giây · Pháp bào nhung hoàng gia thêu chỉ vàng khảm mảnh kính màu phát quang tuôn trào sóng phép thuật (Trọn bộ: +30% Sát thương & -23% Hao Mana).",
            "body", "stained_glass_mage",
            {"bonus_hp": 52, "bonus_mana": 100, "defense": 10, "dmg_bonus": 0.15, "mp_regen": 8.5},
            GLOW_ROSE,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "royal_velvet", 2: "gold", 3: "magenta_core", 4: "starlight_blue"},
            EMI_VELVET_ROSE, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_stained_glass_mage",
            "Giáp Chân Kính Màu Thánh Đường",
            "+34 Máu, +68 Mana, +7 Giáp, +16% Tốc chạy, -11% Hao Mana · Giáp chân thêu hoa văn vòm kính dẫn mạch ma lực óng ánh dưới từng bước chân (Trọn bộ: +30% Sát thương & +16.0 Mana/giây).",
            "legs", "stained_glass_mage",
            {"bonus_hp": 34, "bonus_mana": 68, "defense": 7, "move_bonus": 0.16, "mana_discount": 0.11},
            GLOW_ROSE,
            "greaves", {"greave_style": "default", "relief": RELIEF_BROCADE},
            {1: "royal_velvet", 2: "gold", 3: "magenta_core", 4: "starlight_blue"},
            EMI_VELVET_ROSE, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 07: nosferatu_coven_summoner (Summoner — 33 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_nosferatu_coven_summoner",
            "Vương Miện Tai Dơi Huyết Vương",
            "+38 Máu, +66 Mana, +8 Giáp, +1 Ô Linh Thú, +13% Sát thương · Vương miện tím đêm dựng cao đôi cánh dơi viền bạc và cổ áo dựng uy quyền hiệu lệnh bầy dơi đêm (Trọn bộ: +29% Sát thương & +2 Ô Linh Thú).",
            "head", "nosferatu_coven_summoner",
            {"bonus_hp": 38, "bonus_mana": 66, "defense": 8, "summon_slots": 1, "dmg_bonus": 0.13},
            GLOW_VIOLET,
            "helm", {"helm_style": "horned", "relief": RELIEF_BROCADE},
            {1: "void_purple", 2: "silver", 3: "void_core", 4: "blood_ruby"},
            EMI_NOCTURNE_VIOLET, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nosferatu_bat_crown_helm,
        ),
        _armor_item(
            "chest_nosferatu_coven_summoner",
            "Chiến Giáp Huyết Vương Dơi Đêm",
            "+54 Máu, +84 Mana, +11 Giáp, +2 Ô Linh Thú, +15% Sát thương · Chiến giáp nhung tím nạm lõi huyết tinh mở rộng khế ước triệu hồi binh đoàn ma cà rồng (Trọn bộ: +2 Ô Linh Thú & +14.0 Mana/giây).",
            "body", "nosferatu_coven_summoner",
            {"bonus_hp": 54, "bonus_mana": 84, "defense": 11, "summon_slots": 2, "dmg_bonus": 0.15},
            GLOW_VIOLET,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_BROCADE},
            {1: "void_purple", 2: "silver", 3: "void_core", 4: "blood_ruby"},
            EMI_NOCTURNE_VIOLET, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_nosferatu_coven_summoner",
            "Giáp Chân Dơi Đêm Huyết Vương",
            "+34 Máu, +58 Mana, +8 Giáp, +1 Ô Linh Thú, +16% Tốc chạy · Giáp chân gắn khớp trợ lực bạc dẫn bước đoàn tinh linh bóng tối tràn khắp đại điện (Trọn bộ: +29% Sát thương & +2 Ô Linh Thú).",
            "legs", "nosferatu_coven_summoner",
            {"bonus_hp": 34, "bonus_mana": 58, "defense": 8, "summon_slots": 1, "move_bonus": 0.16},
            GLOW_VIOLET,
            "greaves", {"greave_style": "servo", "relief": RELIEF_BROCADE},
            {1: "void_purple", 2: "silver", 3: "void_core", 4: "blood_ruby"},
            EMI_NOCTURNE_VIOLET, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 08: masquerade_phantom_rogue (Rogue — 34 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_masquerade_phantom_rogue",
            "Mặt Nạ Bóng Ma Vũ Hội Đêm Đỏ",
            "+36 Máu, +8 Giáp, +13% Chí mạng, -17% Hồi lướt · Mũ trùm chàm sẫm kết hợp nửa mặt nạ ngà trắng viền vàng hồng và lông vũ đỏ thẫm ẩn mình giữa dạ hội (Trọn bộ: +28% Sát thương Ám Sát & -26% Hồi lướt).",
            "head", "masquerade_phantom_rogue",
            {"bonus_hp": 36, "defense": 8, "crit_bonus": 0.13, "dash_cdr": 0.17},
            GLOW_RUBY,
            "helm", {"helm_style": "hood", "relief": RELIEF_BROCADE},
            {1: "rogue_indigo", 2: "rose_gold", 3: "crimson_core", 4: "paladin_ivory", 5: "crimson_metal"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_masquerade_phantom_helm,
        ),
        _armor_item(
            "chest_masquerade_phantom_rogue",
            "Giáp Dạ Tiệc Bóng Ma Đêm Đỏ",
            "+48 Máu, +11 Giáp, +14% Sát thương, +11% Chí mạng · Chiến giáp ôm sát dệt gấm chàm viền vàng hồng giúp sát thủ xoay chuyển nhẹ tựa làn khói (Trọn bộ: +28% Sát thương & +21% Tốc chạy).",
            "body", "masquerade_phantom_rogue",
            {"bonus_hp": 48, "defense": 11, "dmg_bonus": 0.14, "crit_bonus": 0.11},
            GLOW_RUBY,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_HARLEQUIN},
            {1: "rogue_indigo", 2: "rose_gold", 3: "crimson_core", 4: "paladin_ivory"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_masquerade_phantom_rogue",
            "Ủng Nhung Bóng Ma Vũ Hội",
            "+32 Máu, +8 Giáp, +21% Tốc chạy, -19% Hồi lướt · Ủng mũi nhọn êm nhẹ giúp sát thủ luồn lách qua bóng cột thánh đường và tung đòn kết liễu (Trọn bộ: +28% Sát thương & -26% Hồi lướt).",
            "legs", "masquerade_phantom_rogue",
            {"bonus_hp": 32, "defense": 8, "move_bonus": 0.21, "dash_cdr": 0.19},
            GLOW_RUBY,
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "rogue_indigo", 2: "rose_gold", 3: "crimson_core", 4: "paladin_ivory"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 09: silver_inquisitor_paladin (Paladin Tank Cap — 42 Giáp, 0.18 DR)
        # ======================================================================
        _armor_item(
            "helm_silver_inquisitor_paladin",
            "Đại Mũ Thập Tự Thánh Phán Quan Bạc",
            "+60 Máu, +11 Giáp, +3.5 Máu/giây · Đại mũ kỵ sĩ bạch ngọc dựng cao thánh giá bạc cổ tỏa ánh vàng ròng xua tan tà khí đêm đỏ (Trọn bộ: +8 Giáp, Giảm 10% Sát thương nhận & Phản đòn 60%).",
            "head", "silver_inquisitor_paladin",
            {"bonus_hp": 60, "defense": 11, "hp_regen": 3.5},
            GLOW_GOLD,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "silver", 3: "gold_core", 4: "crimson_metal"},
            EMI_CATHEDRAL_GOLD, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
            build_fn=_sculpt_silver_inquisitor_helm,
        ),
        _armor_item(
            "chest_silver_inquisitor_paladin",
            "Đại Giáp Tấm Thánh Phán Quan Bạc",
            "+86 Máu, +14 Giáp, Phản đòn 30%, Giảm 8% Sát thương nhận · Đại giáp bạch ngọc khảm bạc ròng và thánh ấn huyết thiết sừng sững bất khả xâm phạm (Trọn bộ: +8 Giáp & +5.5 Máu/giây).",
            "body", "silver_inquisitor_paladin",
            {"bonus_hp": 86, "defense": 14, "thorns_pct": 0.30, "dmg_reduction": 0.08},
            GLOW_GOLD,
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "silver", 3: "gold_core", 4: "crimson_metal"},
            EMI_CATHEDRAL_GOLD, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_silver_inquisitor_paladin",
            "Ủng Đại Giáp Thánh Phán Quan Bạc",
            "+56 Máu, +9 Giáp, +14% Tốc chạy, Phản đòn 24% · Ủng tấm kỵ sĩ bọc bạc rèn khắc thánh văn đứng vững trước cơn cuồng nộ của chúa tể đêm tối (Trọn bộ: +8 Giáp & Phản đòn 60%).",
            "legs", "silver_inquisitor_paladin",
            {"bonus_hp": 56, "defense": 9, "move_bonus": 0.14, "thorns_pct": 0.24},
            GLOW_GOLD,
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "silver", 3: "gold_core", 4: "crimson_metal"},
            EMI_CATHEDRAL_GOLD, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 10: nocturne_opera_bard (Bard — 29 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_nocturne_opera_bard",
            "Vương Miện Dạ Khúc Họa Tiết Vĩ Cầm",
            "+34 Máu, +52 Mana, +7 Giáp, +12% Tốc đánh · Vương miện đỏ cánh sen uốn hai cuộn xoắn vĩ cầm vàng hồng đính ngọc trai ngân vang dạ khúc thánh đường (Trọn bộ: +25% Sát thương, +20% Tốc đánh & +19% Tốc chạy).",
            "head", "nocturne_opera_bard",
            {"bonus_hp": 34, "bonus_mana": 52, "defense": 7, "haste_bonus": 0.12},
            GLOW_ROSE,
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "bard_magenta", 2: "rose_gold", 3: "magenta_core", 4: "ivory_bone"},
            EMI_VELVET_ROSE, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_nocturne_opera_helm,
        ),
        _armor_item(
            "chest_nocturne_opera_bard",
            "Lễ Phục Nhạc Sư Dạ Khúc Đỏ Thẫm",
            "+46 Máu, +72 Mana, +10 Giáp, +13% Sát thương, +11% Tốc đánh · Lễ phục nhung hồng thẫm viền vàng hồng lan tỏa thanh âm tiếp lửa cho cả chiến tuyến (Trọn bộ: +5.0 Máu/giây & +9.5 Mana/giây).",
            "body", "nocturne_opera_bard",
            {"bonus_hp": 46, "bonus_mana": 72, "defense": 10, "dmg_bonus": 0.13, "haste_bonus": 0.11},
            GLOW_ROSE,
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "bard_magenta", 2: "rose_gold", 3: "magenta_core", 4: "ivory_bone"},
            EMI_VELVET_ROSE, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_nocturne_opera_bard",
            "Ủng Vũ Khúc Đêm Đỏ Thánh Đường",
            "+32 Máu, +50 Mana, +7 Giáp, +18% Tốc chạy, +10% Tốc đánh · Ủng dạ vũ nhẹ nhàng lướt nhịp theo bản giao hưởng phong cầm vang vọng màn đêm (Trọn bộ: +25% Sát thương & +20% Tốc đánh).",
            "legs", "nocturne_opera_bard",
            {"bonus_hp": 32, "bonus_mana": 50, "defense": 7, "move_bonus": 0.18, "haste_bonus": 0.10},
            GLOW_ROSE,
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "bard_magenta", 2: "rose_gold", 3: "magenta_core", 4: "ivory_bone"},
            EMI_VELVET_ROSE, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # SET 11: plague_beak_alchemist (Alchemist/Reaper — 32 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_plague_beak_alchemist",
            "Mặt Nạ Mỏ Chim Y Sư Dịch Hạch",
            "+40 Máu, +44 Mana, +8 Giáp, +19% Hiệu lực Bình Thuốc · Mặt nạ mỏ chim khâu da đội mũ vành rộng gắn kính lục bảo lọc sạch chướng khí đêm đỏ (Trọn bộ: +27% Sát thương, +40% Hiệu lực Bình Thuốc & Hút 4 Máu).",
            "head", "plague_beak_alchemist",
            {"bonus_hp": 40, "bonus_mana": 44, "defense": 8, "potion_boost": 0.19},
            GLOW_LIME,
            "helm", {"helm_style": "goggles", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_PLAGUE_LIME, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_plague_beak_helm,
        ),
        _armor_item(
            "chest_plague_beak_alchemist",
            "Áo Choàng Lò Thuốc Y Sư Mỏ Chim",
            "+56 Máu, +58 Mana, +11 Giáp, +14% Sát thương, +3.0 Máu/giây · Áo giáp y sư tích hợp bình chưng cất huyết dược và ống đồng khuếch tán tinh chất hồi sinh (Trọn bộ: +27% Sát thương & +40% Hiệu lực Bình Thuốc).",
            "body", "plague_beak_alchemist",
            {"bonus_hp": 56, "bonus_mana": 58, "defense": 11, "dmg_bonus": 0.14, "hp_regen": 3.0},
            GLOW_LIME,
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_PLAGUE_LIME, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_plague_beak_alchemist",
            "Ủng Y Sư Chưng Cất Dịch Hạch",
            "+36 Máu, +38 Mana, +7 Giáp, +16% Tốc chạy, Hút 2 Máu · Ủng bọc da tẩm sáp kháng độc giúp y sư rút sinh lực kẻ thù ngay giữa vùng dịch chướng (Trọn bộ: +40% Hiệu lực Bình Thuốc & +4.5 Máu/giây).",
            "legs", "plague_beak_alchemist",
            {"bonus_hp": 36, "bonus_mana": 38, "defense": 7, "move_bonus": 0.16, "lifesteal": 2},
            GLOW_LIME,
            "greaves", {"greave_style": "default", "relief": RELIEF_BONE_VEIN},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_PLAGUE_LIME, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 12: belfry_clocktower_chrono (Chronomancer — 35 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_belfry_clocktower_chrono",
            "Mũ Tháp Chuông Đồng Hồ Đêm Đỏ",
            "+42 Máu, +72 Mana, +9 Giáp, +12% Tốc đánh, -12% Hao Mana · Mũ chóp tháp chuông xanh đêm dựng hai chóp bạc, quả lắc song sinh và mặt đồng hồ sáng ánh trăng (Trọn bộ: +28% Sát thương & +21% Tốc đánh).",
            "head", "belfry_clocktower_chrono",
            {"bonus_hp": 42, "bonus_mana": 72, "defense": 9, "haste_bonus": 0.12, "mana_discount": 0.12},
            GLOW_MOON,
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "glass_ice"},
            EMI_MOON_SILVER, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_belfry_clocktower_helm,
        ),
        _armor_item(
            "chest_belfry_clocktower_chrono",
            "Chiến Giáp Quả Lắc Tháp Chuông",
            "+58 Máu, +90 Mana, +11 Giáp, +15% Sát thương, +8.0 Mana/giây · Chiến giáp khảm lõi đồng hồ tháp chuông đóng băng nhịp tích tắc của mọi đòn đánh kẻ thù (Trọn bộ: +28% Sát thương & -24% Hồi lướt).",
            "body", "belfry_clocktower_chrono",
            {"bonus_hp": 58, "bonus_mana": 90, "defense": 11, "dmg_bonus": 0.15, "mp_regen": 8.0},
            GLOW_MOON,
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "glass_ice"},
            EMI_MOON_SILVER, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_belfry_clocktower_chrono",
            "Giáp Chân Nhịp Chuông Thời Không",
            "+38 Máu, +58 Mana, +8 Giáp, +17% Tốc chạy, -16% Hồi lướt · Giáp chân cơ khí điều tốc bước nhảy xuyên qua từng khoảnh khắc giao thừa đêm đỏ (Trọn bộ: +21% Tốc đánh & -21% Hao Mana).",
            "legs", "belfry_clocktower_chrono",
            {"bonus_hp": 38, "bonus_mana": 58, "defense": 8, "move_bonus": 0.17, "dash_cdr": 0.16},
            GLOW_MOON,
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_navy", 2: "silver", 3: "cyan_core", 4: "glass_ice"},
            EMI_MOON_SILVER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # 15 ENGINEER GOTHIC BLOOD-IRON ACCESSORIES & WINGS/JETPACKS (#37 .. #51)
        # Strict turret_slots cap: EXACTLY 3 accessories (+1 each):
        #   acc_blood_iron_cross_key (+1), acc_vampire_hunter_goggles (+1),
        #   acc_ruby_capacitor_bandolier (+1).
        # Engineer Gothic Wings / Bat-Wing Jetpack (2 of 4, ALL wing_tier == 3):
        #   acc_clockwork_batwing_jetpack (Bậc 3), acc_stained_glass_crimson_wings (Bậc 3).
        # ======================================================================
        _acc_item(
            "acc_blood_iron_cross_key",
            "Chìa Khóa Thập Tự Huyết Thiết",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +21% Sát thương & +13% Tốc đánh từ vòng song chìa khóa huyết thiết bắt chéo gắn khóa huyết ngọc và tua đỏ chỉ huy lưới hỏa lực!",
            {"turret_slots": 1, "dmg_bonus": 0.21, "haste_bonus": 0.13},
            GLOW_RUBY,
            "emblem_ring", {"form": "medallion"},
            {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_blood_iron_cross_key,
        ),
        _acc_item(
            "acc_vampire_hunter_goggles",
            "Kính Thợ Săn Huyết Nguyệt Cơ Khí",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +17% Sát thương & +15% Chí mạng với cặp kính thấu kính kép gắn ống viễn vọng bạc khóa chuẩn mục tiêu trong màn đêm!",
            {"turret_slots": 1, "dmg_bonus": 0.17, "crit_bonus": 0.15},
            GLOW_MOON,
            "emblem_ring", {"form": "monocle"},
            {1: "silver", 2: "brass", 3: "cyan_core", 4: "leather_dark"},
            EMI_MOON_SILVER, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_vampire_hunter_goggles,
        ),
        _acc_item(
            "acc_ruby_capacitor_bandolier",
            "Đai Tụ Huyết Ngọc Thánh Đường",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +19% Tốc đánh & +16% Sát thương nhờ khóa vòm nhọn bạc và hai ống tụ huyết ngọc bơm xung điện liên tục!",
            {"turret_slots": 1, "haste_bonus": 0.19, "dmg_bonus": 0.16},
            GLOW_RUBY,
            "emblem_ring", {"form": "medallion"},
            {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_ruby_capacitor_bandolier,
        ),
        _acc_item(
            "acc_clockwork_batwing_jetpack",
            "Ba Lô Phản Lực Cánh Dơi Dây Cót",
            "Phụ kiện Bay Kỹ Sư (Bậc 3 Tế Đàn Cổ): Cặp cánh dơi khung đồng dây cót bung rộng trên hai bình đẩy huyết thiết rực lửa, Nhảy Đôi, +35% Tốc chạy, +15% Tốc đánh & +8 Giáp!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.35, "haste_bonus": 0.15, "defense": 8},
            GLOW_EMBER,
            "wings", {"jetpack": True, "relief": RELIEF_FLUTED_ARMOR},
            {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            EMI_VAMPIRE_EMBER, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_clockwork_batwing_jetpack,
        ),
        _acc_item(
            "acc_stained_glass_crimson_wings",
            "Đôi Cánh Kính Màu Đỏ Thánh Đường",
            "Phụ kiện Bay Kỹ Sư (Bậc 3 Tế Đàn Cổ): Đôi cánh lượn khung vòm bạc khảm ô kính màu đỏ hồng lấp lánh dưới trăng máu, Nhảy Đôi, +36% Tốc chạy, +16% Sát thương & +14% Chí mạng!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.36, "dmg_bonus": 0.16, "crit_bonus": 0.14},
            GLOW_ROSE,
            "wings", {"jetpack": False, "relief": RELIEF_BROCADE},
            {1: "royal_velvet", 2: "silver", 3: "magenta_core", 4: "dark_steel"},
            EMI_VELVET_ROSE, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_stained_glass_crimson_wings,
        ),
        _acc_item(
            "acc_bloodmoon_gothic_sextant",
            "Kính Lục Phân Trăng Máu Thánh Đường",
            "Phụ kiện Kỹ Sư: +21% Chí mạng, +16% Sát thương & +11% Tốc đánh nhờ kính lục phân khung bạc đo góc trăng đỏ căn chỉnh đường đạn chính xác tuyệt đối!",
            {"crit_bonus": 0.21, "dmg_bonus": 0.16, "haste_bonus": 0.11},
            GLOW_RUBY,
            "emblem_ring", {"form": "watch"},
            {1: "blood_ruby", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_bloodmoon_gothic_sextant,
        ),
        _acc_item(
            "acc_organ_bellows_backpack",
            "Bình Bễ Đại Phong Cầm Huyết Thiết",
            "Phụ kiện Kỹ Sư: +85 Mana tối đa, +10.5 Mana/giây Hồi Mana, -22% Hao Mana & +11% Tốc đánh nén sóng âm từ ba ống phong cầm đồng thành nguồn điện dồi dào!",
            {"bonus_mana": 85, "mp_regen": 10.5, "mana_discount": 0.22, "haste_bonus": 0.11},
            GLOW_RUBY,
            "emblem_ring", {"form": "medallion"},
            {1: "crimson_metal", 2: "brass", 3: "crimson_core", 4: "mahogany"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_organ_bellows_backpack,
        ),
        _acc_item(
            "acc_silver_stake_gauntlet",
            "Găng Tay Đóng Cọc Bạc Cơ Khí",
            "Phụ kiện Kỹ Sư: +50% Sức đào khoáng sản, +17% Tốc đánh, +12% Tốc chạy & +11% Chí mạng phóng mũi cọc bạc khí nén xuyên thủng đá đen hầm mộ!",
            {"mine_bonus": 0.50, "haste_bonus": 0.17, "move_bonus": 0.12, "crit_bonus": 0.11},
            GLOW_MOON,
            "emblem_ring", {"form": "medallion"},
            {1: "crimson_metal", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            EMI_MOON_SILVER, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_silver_stake_gauntlet,
        ),
        _acc_item(
            "acc_gargoyle_piston_greaveboot",
            "Ủng Pít-Tông Quỷ Đá Tháp Chuông",
            "Phụ kiện Kỹ Sư: +27% Tốc chạy, -23% Hồi lướt, +36% Sức đào khoáng sản & +8 Giáp nhờ mũi móng đá bazan và ống giảm chấn đồng rực lửa!",
            {"move_bonus": 0.27, "dash_cdr": 0.23, "mine_bonus": 0.36, "defense": 8},
            GLOW_EMBER,
            "emblem_ring", {"form": "boot"},
            {1: "granite_slate", 2: "brass", 3: "flame_core", 4: "dark_steel"},
            EMI_VAMPIRE_EMBER, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_gargoyle_piston_greaveboot,
        ),
        _acc_item(
            "acc_batspur_velvet_boots",
            "Ủng Cánh Dơi Nhung Đỏ Lướt Đêm",
            "Phụ kiện Kỹ Sư: +30% Tốc chạy, Mở khóa Nhảy Đôi với ba tầng cánh dơi cổ chân phản lực ánh trăng, -24% Hồi lướt & +7 Giáp!",
            {"move_bonus": 0.30, "double_jump": 1, "dash_cdr": 0.24, "defense": 7},
            GLOW_MOON,
            "emblem_ring", {"form": "boot"},
            {1: "royal_velvet", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            EMI_MOON_SILVER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_batspur_velvet_boots,
        ),
        _acc_item(
            "acc_silver_cross_ram_buckler",
            "Khiên Xung Kích Thập Tự Bạc Gai",
            "Phụ kiện Kỹ Sư: +11 Giáp, -26% Hồi lướt, Giảm 6% Sát thương nhận & húc văng kẻ địch bằng mũi cọc bạc thánh giá gây 64 Sát thương xung kích!",
            {"defense": 11, "dash_bash": 64, "dash_cdr": 0.26, "dmg_reduction": 0.06},
            GLOW_MOON,
            "shield_acc", {"shape": "buckler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "crimson_metal", 2: "silver", 3: "cyan_core", 4: "dark_steel"},
            EMI_MOON_SILVER, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_silver_cross_ram_buckler,
        ),
        _acc_item(
            "acc_cathedral_buttress_aegis",
            "Đại Khiên Vòm Cột Thánh Đường",
            "Phụ kiện Phòng Thủ Kỹ Sư: +13 Giáp, +75 Máu, Giảm 8% Sát thương nhận & Phản đòn 38% chấn lực từ bức tường đá bazan ba đỉnh nhọn kiên cố!",
            {"defense": 13, "bonus_hp": 75, "dmg_reduction": 0.08, "thorns_pct": 0.38},
            GLOW_RUBY,
            "shield_acc", {"shape": "aegis", "relief": RELIEF_VORONOI_BASALT},
            {1: "granite_slate", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            EMI_BLOOD_RUBY, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_cathedral_buttress_aegis,
        ),
        _acc_item(
            "acc_gargoyle_wing_pauldron",
            "Giáp Vai Cánh Quỷ Đá Huyết Thiết",
            "Phụ kiện Kỹ Sư: +11 Giáp, +80 Máu, hồi +4.4 Máu/giây & Giảm 6% Sát thương nhận nhờ tầng giáp vai đá bazan đính đôi cánh quỷ huyết thiết!",
            {"defense": 11, "bonus_hp": 80, "hp_regen": 4.4, "dmg_reduction": 0.06},
            GLOW_RUBY,
            "shield_acc", {"shape": "heater"},
            {1: "granite_slate", 2: "crimson_metal", 3: "crimson_core", 4: "dark_steel"},
            EMI_BLOOD_RUBY, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_gargoyle_wing_pauldron,
        ),
        _acc_item(
            "acc_blood_conduit_vambrace",
            "Vòng Tay Ống Dẫn Huyết Ngọc",
            "Phụ kiện Kỹ Sư: +18% Sát thương, Hút 3 Máu, +15% Tốc đánh & hồi +3.0 Máu/giây luân chuyển tinh huyết đỏ qua vòng ống dẫn cơ khí!",
            {"dmg_bonus": 0.18, "lifesteal": 3, "haste_bonus": 0.15, "hp_regen": 3.0},
            GLOW_RUBY,
            "emblem_ring", {"form": "medallion"},
            {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "mahogany"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_blood_conduit_vambrace,
        ),
        _acc_item(
            "acc_cathedral_bell_signet",
            "Chuông Tay Đồng Cổ Thánh Đường",
            "Phụ kiện Kỹ Sư: +19% Tốc đánh, +9.0 Mana/giây Hồi Mana, hồi +3.4 Máu/giây & -17% Hao Mana với chiếc chuông tay đồng thau lắc quả chuông vàng phát nhịp cơ khí!",
            {"haste_bonus": 0.19, "mp_regen": 9.0, "hp_regen": 3.4, "mana_discount": 0.17},
            GLOW_GOLD,
            "emblem_ring", {"form": "medallion"},
            {1: "silver", 2: "brass", 3: "gold_core", 4: "crimson_metal"},
            EMI_CATHEDRAL_GOLD, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_cathedral_bell_signet,
        ),

        # ======================================================================
        # 15 MULTI-CLASS GOTHIC & CRIMSON NIGHT ACCESSORIES & WINGS (#52 .. #66)
        # Covers ALL 10 non-Engineer classes (melee, ranger, mage, summoner,
        # rogue, paladin, bard, alchemist, reaper, chronomancer)
        # + 3 Gothic Mobility / Bulwark / Auto-Mana + 2x Tier-3 Gothic Wings
        # ======================================================================
        _acc_item(
            "acc_crimson_fang_brooch",
            "Huy Hiệu Song Nanh Huyết Kiếm",
            "Phụ kiện Chiến Binh: +21% Sát thương, Hút 4 Máu cận chiến, +14% Tốc đánh & +8 Giáp từ cặp lưỡi nanh răng cưa bắt chéo quanh trái tim huyết ngọc!",
            {"dmg_bonus": 0.21, "lifesteal": 4, "haste_bonus": 0.14, "defense": 8},
            GLOW_RUBY,
            "emblem_ring", {"form": "medallion"},
            {1: "crimson_metal", 2: "silver", 3: "crimson_core", 4: "dark_steel"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_crimson_fang_brooch,
        ),
        _acc_item(
            "acc_bloodmoon_hunter_scope",
            "Ống Ngắm Nỏ Bạc Trăng Máu",
            "Phụ kiện Xạ Thủ: +22% Chí mạng, +18% Sát thương tầm xa & +14% Tốc chạy dẫn chuẩn từng mũi tên bạc xuyên màn sương đêm đỏ!",
            {"crit_bonus": 0.22, "dmg_bonus": 0.18, "move_bonus": 0.14},
            GLOW_RUBY,
            "emblem_ring", {"form": "monocle"},
            {1: "mahogany", 2: "silver", 3: "crimson_core", 4: "leather_dark"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=-34.0, icon_pitch_deg=11.0, icon_tilt_deg=10.0,
            build_fn=_sculpt_bloodmoon_hunter_scope,
        ),
        _acc_item(
            "acc_stained_rose_signet",
            "Con Dấu Sáp Hoa Hồng Kính Màu",
            "Phụ kiện Pháp Sư: +85 Mana tối đa, -23% Hao Mana, +10.5 Mana/giây Hồi Mana & +16% Sát thương phép từ con dấu sáp tay cầm hoa hồng vàng khắc mặt kính màu!",
            {"bonus_mana": 85, "mana_discount": 0.23, "mp_regen": 10.5, "dmg_bonus": 0.16},
            GLOW_ROSE,
            "emblem_ring", {"form": "medallion"},
            {1: "royal_velvet", 2: "gold", 3: "magenta_core", 4: "starlight_blue"},
            EMI_VELVET_ROSE, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_stained_rose_signet,
        ),
        _acc_item(
            "acc_nosferatu_bat_cape_clasp",
            "Áo Choàng Khóa Dơi Huyết Vương",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +20% Sát thương triệu hồi & +8.5 Mana/giây Hồi Mana từ áo choàng cổ dựng ghim đôi cánh dơi bạc!",
            {"summon_slots": 2, "dmg_bonus": 0.20, "mp_regen": 8.5},
            GLOW_VIOLET,
            "emblem_ring", {"form": "medallion"},
            {1: "void_purple", 2: "silver", 3: "void_core", 4: "blood_ruby"},
            EMI_NOCTURNE_VIOLET, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nosferatu_bat_cape_clasp,
        ),
        _acc_item(
            "acc_phantom_opera_clasp",
            "Khóa Áo Mặt Nạ Bóng Ma Đêm Đỏ",
            "Phụ kiện Sát Thủ: +20% Chí mạng, -30% Hồi lướt & +20% Tốc chạy với chiếc mặt nạ dạ hội cài trâm dao găm bạc và lông vũ đỏ thẫm!",
            {"crit_bonus": 0.20, "dash_cdr": 0.30, "move_bonus": 0.20},
            GLOW_RUBY,
            "emblem_ring", {"form": "medallion"},
            {1: "rogue_indigo", 2: "silver", 3: "crimson_core", 4: "paladin_ivory", 5: "crimson_metal"},
            EMI_BLOOD_RUBY, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_phantom_opera_clasp,
        ),
        _acc_item(
            "acc_inquisitor_reliquary_kite",
            "Khiên Thánh Tích Thập Tự Bạc",
            "Phụ kiện Thánh Kỵ Sĩ: +13 Giáp, +75 Máu, Phản đòn 46% & Giảm 8% Sát thương nhận dưới thánh giá bạc đúc nổi tỏa hào quang hộ mệnh!",
            {"defense": 13, "bonus_hp": 75, "thorns_pct": 0.46, "dmg_reduction": 0.08},
            GLOW_GOLD,
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "silver", 3: "gold_core", 4: "crimson_metal"},
            EMI_CATHEDRAL_GOLD, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_inquisitor_reliquary_kite,
        ),
        _acc_item(
            "acc_nocturne_violin_brooch",
            "Trâm Khóa Nhạc Cánh Dơi Dạ Khúc",
            "Phụ kiện Nhạc Sư: +21% Tốc đánh, +18% Sát thương, +17% Tốc chạy & hồi +3.6 Máu/giây từ ghim cài áo khóa son vàng hồng mở cánh dơi đỏ ngân vang dạ khúc!",
            {"haste_bonus": 0.21, "dmg_bonus": 0.18, "move_bonus": 0.17, "hp_regen": 3.6},
            GLOW_ROSE,
            "emblem_ring", {"form": "medallion"},
            {1: "mahogany", 2: "rose_gold", 3: "magenta_core", 4: "bard_magenta"},
            EMI_VELVET_ROSE, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nocturne_violin_brooch,
        ),
        _acc_item(
            "acc_plague_herb_thurible",
            "Túi Hương Liệu Khóa Mỏ Chim Y Sư",
            "Phụ kiện Giả Kim Sư: +48% Hiệu lực Bình Thuốc, hồi +4.8 Máu/giây, +17% Sát thương & +12% Tốc đánh từ túi da đeo hông gắn khóa mỏ chim đồng và đôi lọ thảo dược xanh!",
            {"potion_boost": 0.48, "hp_regen": 4.8, "dmg_bonus": 0.17, "haste_bonus": 0.12},
            GLOW_LIME,
            "emblem_ring", {"form": "medallion"},
            {1: "alchemist_olive", 2: "brass", 3: "lime_core", 4: "leather_dark"},
            EMI_PLAGUE_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_plague_herb_thurible,
        ),
        _acc_item(
            "acc_crimson_coffin_reaper_signet",
            "Nhẫn Quan Tài Huyết Ngọc Tử Thần",
            "Phụ kiện Tử Thần: +21% Sát thương, +17% Chí mạng, Hút 4 Máu & +13% Tốc đánh với mặt nhẫn quan tài cổ kẹp song lưỡi hái bạc thu hoạch linh hồn!",
            {"dmg_bonus": 0.21, "crit_bonus": 0.17, "lifesteal": 4, "haste_bonus": 0.13},
            GLOW_MOON,
            "emblem_ring", {"form": "ring"},
            {1: "ivory_bone", 2: "silver", 3: "cyan_core", 4: "abyssal_slate"},
            EMI_MOON_SILVER, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_crimson_coffin_reaper_signet,
        ),
        _acc_item(
            "acc_blood_pocket_chronometer",
            "Đồng Hồ Bỏ Túi Tháp Chuông Đêm Đỏ",
            "Phụ kiện Thời Không: +20% Tốc đánh, -20% Hao Mana, -27% Hồi lướt & +70 Mana tối đa với nắp lật chạm bạc và bộ kim quay ngược chuông nửa đêm!",
            {"haste_bonus": 0.20, "mana_discount": 0.20, "dash_cdr": 0.27, "bonus_mana": 70},
            GLOW_MOON,
            "emblem_ring", {"form": "watch"},
            {1: "silver", 2: "blood_ruby", 3: "cyan_core", 4: "chrono_navy"},
            EMI_MOON_SILVER, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_blood_pocket_chronometer,
        ),
        _acc_item(
            "acc_belfry_spur_boots",
            "Ủng Cựa Bạc Tháp Chuông Đột Kích",
            "Phụ kiện Cơ Động: +27% Tốc chạy, -28% Hồi lướt, +7 Giáp & húc văng kẻ địch bằng bánh răng cựa bạc gây 54 Sát thương lửa đỏ!",
            {"move_bonus": 0.27, "dash_cdr": 0.28, "dash_bash": 54, "defense": 7},
            GLOW_EMBER,
            "emblem_ring", {"form": "boot"},
            {1: "crimson_metal", 2: "silver", 3: "flame_core", 4: "dark_steel"},
            EMI_VAMPIRE_EMBER, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_belfry_spur_boots,
        ),
        _acc_item(
            "acc_iron_maiden_bulwark",
            "Khiên Gai Sắt Thành Quách Đêm Đỏ",
            "Phụ kiện Hộ Vệ: +12 Giáp, +65 Máu, Phản đòn 42% & hồi +4.0 Máu/giây với mặt khiên mũi nhọn đóng gai sắt đỏ rực giữa tâm!",
            {"defense": 12, "bonus_hp": 65, "thorns_pct": 0.42, "hp_regen": 4.0},
            GLOW_RUBY,
            "shield_acc", {"shape": "heater", "relief": RELIEF_VORONOI_BASALT},
            {1: "granite_slate", 2: "crimson_metal", 3: "crimson_core", 4: "dark_steel"},
            EMI_BLOOD_RUBY, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_iron_maiden_bulwark,
        ),
        _acc_item(
            "acc_crimson_vial_rosary",
            "Chuỗi Bình Huyết Lộ Tự Nạp Pháp Lực",
            "Phụ kiện Pháp Lực: +85 Mana tối đa, -22% Hao Mana, +9.0 Mana/giây Hồi Mana & Tự động uống Bình Mana từ cặp bình giọt lệ treo xích bạc!",
            {"bonus_mana": 85, "auto_mana": 1, "mana_discount": 0.22, "mp_regen": 9.0},
            GLOW_MOON,
            "emblem_ring", {"form": "medallion"},
            {1: "blood_ruby", 2: "silver", 3: "cyan_core", 4: "starlight_blue"},
            EMI_MOON_SILVER, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_crimson_vial_rosary,
        ),
        _acc_item(
            "acc_gargoyle_obsidian_wings",
            "Đôi Cánh Phản Lực Quỷ Đá Hắc Diện",
            "Phụ kiện Bay Đa Hệ (Bậc 3 Tế Đàn Cổ): Đôi cánh quỷ đá bazan gia cố gân sắt lắp tua-bin lửa đỏ rực, Nhảy Đôi, +36% Tốc chạy, +16% Tốc đánh, +15% Sát thương & -22% Hồi lướt!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.36, "haste_bonus": 0.16, "dmg_bonus": 0.15, "dash_cdr": 0.22},
            GLOW_EMBER,
            "wings", {"jetpack": True, "relief": RELIEF_VORONOI_BASALT},
            {1: "granite_slate", 2: "crimson_metal", 3: "flame_core", 4: "obsidian"},
            EMI_VAMPIRE_EMBER, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_gargoyle_obsidian_wings,
        ),
        _acc_item(
            "acc_nosferatu_bloodmoon_wings",
            "Đôi Cánh Bóng Đêm Huyết Nguyệt",
            "Phụ kiện Bay Đa Hệ (Bậc 3 Tế Đàn Cổ): Đôi cánh dơi chúa tể tím đêm nạm vuốt bạc và mạch huyết ngọc rực sáng dưới trăng đỏ, Nhảy Đôi, +37% Tốc chạy, +17% Sát thương, +16% Chí mạng & -23% Hồi lướt!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.37, "dmg_bonus": 0.17, "crit_bonus": 0.16, "dash_cdr": 0.23},
            GLOW_RUBY,
            "wings", {"jetpack": False, "relief": RELIEF_CHITIN},
            {1: "void_purple", 2: "silver", 3: "crimson_core", 4: "blood_ruby"},
            EMI_BLOOD_RUBY, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nosferatu_bloodmoon_wings,
        ),
    ]

    # ==========================================================================
    # 66 UNIQUE 4-INGREDIENT CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS)
    # 66/66 unique (station, frozenset(ing.keys())) signatures · ZERO collisions
    # Allowed ingredients ONLY: existing GameData items + 8 Batch 08 materials:
    #   mat_blood_iron_ingot, mat_crimson_stained_glass, mat_silver_stake_alloy,
    #   mat_gothic_organ_pipe, mat_vampire_ruby_capacitor, mat_gargoyle_basalt_plate,
    #   mat_nocturne_velvet_weave, mat_bloodmoon_lens_prism
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_blood_cathedral
        _recipe("helm_engineer_blood_cathedral", "station_furnace", {"mat_blood_iron_ingot": 4, "mat_crimson_stained_glass": 3, "mat_bloodmoon_lens_prism": 2, "item_lens": 2}),
        _recipe("chest_engineer_blood_cathedral", "station_furnace", {"mat_blood_iron_ingot": 6, "mat_gargoyle_basalt_plate": 4, "mat_vampire_ruby_capacitor": 3, "mat_boiler_plate": 3}),
        _recipe("greaves_engineer_blood_cathedral", "station_furnace", {"mat_blood_iron_ingot": 5, "mat_gargoyle_basalt_plate": 3, "mat_gothic_organ_pipe": 2, "mat_steam_piston": 2}),

        # Set 02: engineer_silver_hunter
        _recipe("helm_engineer_silver_hunter", "station_workbench", {"mat_silver_stake_alloy": 4, "mat_bloodmoon_lens_prism": 3, "mat_nocturne_velvet_weave": 3, "mat_optic_crystal": 2}),
        _recipe("chest_engineer_silver_hunter", "station_workbench", {"mat_silver_stake_alloy": 6, "mat_vampire_ruby_capacitor": 4, "mat_nocturne_velvet_weave": 4, "mat_prism_mirror": 3}),
        _recipe("greaves_engineer_silver_hunter", "station_workbench", {"mat_silver_stake_alloy": 5, "mat_nocturne_velvet_weave": 4, "mat_blood_iron_ingot": 3, "mat_frost_piston": 3}),

        # Set 03: engineer_crimson_organ
        _recipe("helm_engineer_crimson_organ", "station_altar", {"mat_gothic_organ_pipe": 4, "mat_vampire_ruby_capacitor": 3, "mat_bloodmoon_lens_prism": 2, "mat_living_amber_lens": 2}),
        _recipe("chest_engineer_crimson_organ", "station_altar", {"mat_gothic_organ_pipe": 6, "mat_vampire_ruby_capacitor": 4, "mat_nocturne_velvet_weave": 4, "mat_solar_crucible_core": 2}),
        _recipe("greaves_engineer_crimson_organ", "station_altar", {"mat_gothic_organ_pipe": 4, "mat_blood_iron_ingot": 4, "mat_vampire_ruby_capacitor": 3, "mat_servo_motor": 3}),

        # Set 04: gargoyle_blood_melee
        _recipe("helm_gargoyle_blood_melee", "station_furnace", {"mat_gargoyle_basalt_plate": 5, "mat_blood_iron_ingot": 5, "mat_vampire_ruby_capacitor": 3, "mat_furnace_lens": 2}),
        _recipe("chest_gargoyle_blood_melee", "station_furnace", {"mat_gargoyle_basalt_plate": 7, "mat_blood_iron_ingot": 6, "mat_silver_stake_alloy": 4, "mat_obsidian_plate": 4}),
        _recipe("greaves_gargoyle_blood_melee", "station_furnace", {"mat_gargoyle_basalt_plate": 5, "mat_blood_iron_ingot": 5, "mat_silver_stake_alloy": 3, "mat_forge_hydraulic_piston": 2}),

        # Set 05: bloodmoon_stalker_ranger
        _recipe("helm_bloodmoon_stalker_ranger", "station_workbench", {"mat_bloodmoon_lens_prism": 3, "mat_silver_stake_alloy": 4, "mat_nocturne_velvet_weave": 4, "mat_boreal_lens": 2}),
        _recipe("chest_bloodmoon_stalker_ranger", "station_workbench", {"mat_nocturne_velvet_weave": 5, "mat_silver_stake_alloy": 4, "mat_blood_iron_ingot": 4, "mat_chitin_plate": 3}),
        _recipe("greaves_bloodmoon_stalker_ranger", "station_workbench", {"mat_nocturne_velvet_weave": 4, "mat_silver_stake_alloy": 4, "mat_bloodmoon_lens_prism": 2, "mat_chitin_leaf_spring": 3}),

        # Set 06: stained_glass_mage
        _recipe("helm_stained_glass_mage", "station_altar", {"mat_crimson_stained_glass": 4, "mat_nocturne_velvet_weave": 4, "mat_bloodmoon_lens_prism": 3, "mat_prism_lens": 2}),
        _recipe("chest_stained_glass_mage", "station_altar", {"mat_crimson_stained_glass": 6, "mat_nocturne_velvet_weave": 5, "mat_vampire_ruby_capacitor": 3, "item_bar_aether": 5}),
        _recipe("greaves_stained_glass_mage", "station_altar", {"mat_crimson_stained_glass": 4, "mat_nocturne_velvet_weave": 4, "mat_gothic_organ_pipe": 2, "mat_clockwork_escapement": 2}),

        # Set 07: nosferatu_coven_summoner
        _recipe("helm_nosferatu_coven_summoner", "station_altar", {"mat_nocturne_velvet_weave": 4, "mat_vampire_ruby_capacitor": 4, "mat_silver_stake_alloy": 3, "mat_cyber_sensor": 2}),
        _recipe("chest_nosferatu_coven_summoner", "station_altar", {"mat_nocturne_velvet_weave": 6, "mat_vampire_ruby_capacitor": 4, "mat_crimson_stained_glass": 4, "item_soul_ectoplasm": 5}),
        _recipe("greaves_nosferatu_coven_summoner", "station_altar", {"mat_nocturne_velvet_weave": 4, "mat_vampire_ruby_capacitor": 3, "mat_gargoyle_basalt_plate": 3, "mat_hellfire_servo": 2}),

        # Set 08: masquerade_phantom_rogue
        _recipe("helm_masquerade_phantom_rogue", "station_workbench", {"mat_nocturne_velvet_weave": 4, "mat_crimson_stained_glass": 3, "mat_bloodmoon_lens_prism": 2, "mat_laser_diode": 2}),
        _recipe("chest_masquerade_phantom_rogue", "station_workbench", {"mat_nocturne_velvet_weave": 5, "mat_crimson_stained_glass": 4, "mat_blood_iron_ingot": 4, "mat_obsidian_bulkhead": 2}),
        _recipe("greaves_masquerade_phantom_rogue", "station_workbench", {"mat_nocturne_velvet_weave": 4, "mat_bloodmoon_lens_prism": 3, "mat_blood_iron_ingot": 4, "mat_thermal_coil_spring": 3}),

        # Set 09: silver_inquisitor_paladin
        _recipe("helm_silver_inquisitor_paladin", "station_altar", {"mat_silver_stake_alloy": 5, "mat_gargoyle_basalt_plate": 4, "mat_crimson_stained_glass": 4, "mat_holo_projector": 2}),
        _recipe("chest_silver_inquisitor_paladin", "station_altar", {"mat_silver_stake_alloy": 7, "mat_gargoyle_basalt_plate": 6, "mat_blood_iron_ingot": 5, "mat_glacial_plate": 4}),
        _recipe("greaves_silver_inquisitor_paladin", "station_altar", {"mat_silver_stake_alloy": 5, "mat_gargoyle_basalt_plate": 5, "mat_blood_iron_ingot": 4, "mat_hydro_piston": 2}),

        # Set 10: nocturne_opera_bard
        _recipe("helm_nocturne_opera_bard", "station_workbench", {"mat_gothic_organ_pipe": 4, "mat_nocturne_velvet_weave": 4, "mat_crimson_stained_glass": 3, "mat_sonar_transducer": 2}),
        _recipe("chest_nocturne_opera_bard", "station_workbench", {"mat_gothic_organ_pipe": 5, "mat_nocturne_velvet_weave": 5, "mat_vampire_ruby_capacitor": 3, "item_essence_nature": 4}),
        _recipe("greaves_nocturne_opera_bard", "station_workbench", {"mat_gothic_organ_pipe": 4, "mat_nocturne_velvet_weave": 4, "mat_silver_stake_alloy": 2, "mat_cryo_spring": 2}),

        # Set 11: plague_beak_alchemist
        _recipe("helm_plague_beak_alchemist", "station_workbench", {"mat_nocturne_velvet_weave": 4, "mat_bloodmoon_lens_prism": 3, "mat_vampire_ruby_capacitor": 3, "mat_deepsea_lens": 2}),
        _recipe("chest_plague_beak_alchemist", "station_workbench", {"mat_nocturne_velvet_weave": 5, "mat_vampire_ruby_capacitor": 4, "mat_gothic_organ_pipe": 3, "mat_alchemical_retort": 3}),
        _recipe("greaves_plague_beak_alchemist", "station_workbench", {"mat_nocturne_velvet_weave": 4, "mat_vampire_ruby_capacitor": 4, "mat_blood_iron_ingot": 3, "mat_bio_servo": 2}),

        # Set 12: belfry_clocktower_chrono
        _recipe("helm_belfry_clocktower_chrono", "station_altar", {"mat_gothic_organ_pipe": 4, "mat_bloodmoon_lens_prism": 3, "mat_silver_stake_alloy": 4, "item_gear_chrono": 2}),
        _recipe("chest_belfry_clocktower_chrono", "station_altar", {"mat_gothic_organ_pipe": 5, "mat_crimson_stained_glass": 4, "mat_silver_stake_alloy": 5, "mat_sun_dial_escapement": 2}),
        _recipe("greaves_belfry_clocktower_chrono", "station_altar", {"mat_gothic_organ_pipe": 4, "mat_silver_stake_alloy": 4, "mat_bloodmoon_lens_prism": 3, "mat_hydro_mainspring": 2}),

        # 15 Engineer Gothic Accessories & Wings/Jetpacks
        _recipe("acc_blood_iron_cross_key", "station_workbench", {"mat_blood_iron_ingot": 5, "mat_silver_stake_alloy": 4, "mat_crimson_stained_glass": 3, "mat_brass_ingot": 4}),
        _recipe("acc_vampire_hunter_goggles", "station_altar", {"mat_silver_stake_alloy": 4, "mat_bloodmoon_lens_prism": 4, "mat_nocturne_velvet_weave": 3, "mat_optic_crystal": 3}),
        _recipe("acc_ruby_capacitor_bandolier", "station_altar", {"mat_vampire_ruby_capacitor": 5, "mat_blood_iron_ingot": 4, "mat_silver_stake_alloy": 3, "mat_pressure_gauge": 2}),
        _recipe("acc_clockwork_batwing_jetpack", "station_altar", {"mat_blood_iron_ingot": 6, "mat_gothic_organ_pipe": 5, "mat_vampire_ruby_capacitor": 5, "mat_turbine_blade": 4}),
        _recipe("acc_stained_glass_crimson_wings", "station_altar", {"mat_crimson_stained_glass": 7, "mat_silver_stake_alloy": 5, "mat_nocturne_velvet_weave": 4, "mat_aurora_fiber": 4}),
        _recipe("acc_bloodmoon_gothic_sextant", "station_workbench", {"mat_bloodmoon_lens_prism": 4, "mat_silver_stake_alloy": 4, "mat_crimson_stained_glass": 3, "mat_amber_gyro_compass": 2}),
        _recipe("acc_organ_bellows_backpack", "station_furnace", {"mat_gothic_organ_pipe": 6, "mat_vampire_ruby_capacitor": 4, "mat_nocturne_velvet_weave": 3, "mat_copper_piping": 4}),
        _recipe("acc_silver_stake_gauntlet", "station_furnace", {"mat_silver_stake_alloy": 5, "mat_blood_iron_ingot": 5, "mat_gargoyle_basalt_plate": 3, "mat_brass_gear": 4}),
        _recipe("acc_gargoyle_piston_greaveboot", "station_furnace", {"mat_gargoyle_basalt_plate": 5, "mat_blood_iron_ingot": 5, "mat_gothic_organ_pipe": 3, "mat_tendon_piston": 2}),
        _recipe("acc_batspur_velvet_boots", "station_workbench", {"mat_nocturne_velvet_weave": 5, "mat_silver_stake_alloy": 4, "mat_vampire_ruby_capacitor": 3, "mat_flywheel_disc": 3}),
        _recipe("acc_silver_cross_ram_buckler", "station_furnace", {"mat_silver_stake_alloy": 5, "mat_blood_iron_ingot": 5, "mat_gargoyle_basalt_plate": 4, "item_bar_iron": 6}),
        _recipe("acc_cathedral_buttress_aegis", "station_altar", {"mat_gargoyle_basalt_plate": 7, "mat_crimson_stained_glass": 4, "mat_blood_iron_ingot": 5, "mat_bulkhead_rib_frame": 3}),
        _recipe("acc_gargoyle_wing_pauldron", "station_workbench", {"mat_gargoyle_basalt_plate": 5, "mat_blood_iron_ingot": 5, "mat_vampire_ruby_capacitor": 3, "item_bar_copper": 6}),
        _recipe("acc_blood_conduit_vambrace", "station_furnace", {"mat_vampire_ruby_capacitor": 5, "mat_blood_iron_ingot": 4, "mat_crimson_stained_glass": 3, "mat_thermal_heat_sink": 3}),
        _recipe("acc_cathedral_bell_signet", "station_workbench", {"mat_gothic_organ_pipe": 4, "mat_silver_stake_alloy": 4, "mat_blood_iron_ingot": 3, "mat_pyro_gyro_ring": 2}),

        # 15 Multi-Class Gothic & Crimson Night Accessories & Wings
        _recipe("acc_crimson_fang_brooch", "station_furnace", {"mat_blood_iron_ingot": 5, "mat_silver_stake_alloy": 4, "mat_vampire_ruby_capacitor": 3, "item_core_crimson": 3}),
        _recipe("acc_bloodmoon_hunter_scope", "station_workbench", {"mat_bloodmoon_lens_prism": 4, "mat_silver_stake_alloy": 4, "mat_nocturne_velvet_weave": 3, "mat_mirage_quartz_lens": 2}),
        _recipe("acc_stained_rose_signet", "station_altar", {"mat_crimson_stained_glass": 5, "mat_nocturne_velvet_weave": 4, "mat_vampire_ruby_capacitor": 3, "item_crystal_aether": 5}),
        _recipe("acc_nosferatu_bat_cape_clasp", "station_altar", {"mat_nocturne_velvet_weave": 5, "mat_silver_stake_alloy": 4, "mat_vampire_ruby_capacitor": 4, "mat_faraday_mesh": 3}),
        _recipe("acc_phantom_opera_clasp", "station_workbench", {"mat_nocturne_velvet_weave": 4, "mat_silver_stake_alloy": 4, "mat_crimson_stained_glass": 3, "mat_venom_gland": 3}),
        _recipe("acc_inquisitor_reliquary_kite", "station_altar", {"mat_silver_stake_alloy": 6, "mat_gargoyle_basalt_plate": 5, "mat_crimson_stained_glass": 4, "item_shard_solar": 4}),
        _recipe("acc_nocturne_violin_brooch", "station_workbench", {"mat_gothic_organ_pipe": 4, "mat_nocturne_velvet_weave": 4, "mat_crimson_stained_glass": 3, "mat_copper_coil": 4}),
        _recipe("acc_plague_herb_thurible", "station_workbench", {"mat_vampire_ruby_capacitor": 4, "mat_gothic_organ_pipe": 4, "mat_nocturne_velvet_weave": 3, "mat_herb_mortar_bowl": 3}),
        _recipe("acc_crimson_coffin_reaper_signet", "station_altar", {"mat_gargoyle_basalt_plate": 5, "mat_silver_stake_alloy": 4, "mat_vampire_ruby_capacitor": 3, "item_soul_ectoplasm": 6}),
        _recipe("acc_blood_pocket_chronometer", "station_altar", {"mat_silver_stake_alloy": 4, "mat_bloodmoon_lens_prism": 4, "mat_gothic_organ_pipe": 4, "mat_abyssal_gyroscope": 2}),
        _recipe("acc_belfry_spur_boots", "station_furnace", {"mat_blood_iron_ingot": 5, "mat_silver_stake_alloy": 4, "mat_gothic_organ_pipe": 4, "mat_steam_valve": 3}),
        _recipe("acc_iron_maiden_bulwark", "station_furnace", {"mat_gargoyle_basalt_plate": 6, "mat_blood_iron_ingot": 5, "mat_crimson_stained_glass": 4, "item_brick": 12}),
        _recipe("acc_crimson_vial_rosary", "station_altar", {"mat_crimson_stained_glass": 5, "mat_silver_stake_alloy": 4, "mat_bloodmoon_lens_prism": 3, "mat_seawater_alembic": 2}),
        _recipe("acc_gargoyle_obsidian_wings", "station_altar", {"mat_gargoyle_basalt_plate": 7, "mat_blood_iron_ingot": 5, "mat_vampire_ruby_capacitor": 5, "mat_magma_blower_turbine": 3}),
        _recipe("acc_nosferatu_bloodmoon_wings", "station_altar", {"mat_nocturne_velvet_weave": 7, "mat_silver_stake_alloy": 5, "mat_bloodmoon_lens_prism": 5, "mat_scarab_gear_train": 3}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
