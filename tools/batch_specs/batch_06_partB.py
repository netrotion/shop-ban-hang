"""Batch 06 Part B — Kỹ Sư Tàu Lặn Thẳm Sâu & Đại Dương Vực Đen:
Armors, Exoskeletons, Wings & Equipment (66 Unique Items · 66 Recipes · 12 Armor Sets).

Exports `get_pack() -> dict[str, Any]` returning:
  - `items`: 66 items (36 armor pieces across 12 complete 3-piece sets + 30 accessories/wings)
  - `recipes`: 66 unique crafting recipes using only existing GameData items & 8 Batch 06 Part C materials
  - `armor_sets`: 12 registered 3-piece set bonuses for `data/armor_sets_registry.json`
"""
from __future__ import annotations

import math
from typing import Any, Callable

from lib_item_sculptor import (
    ItemSculptBuilder,
    RELIEF_BARK,
    RELIEF_BONE_VEIN,
    RELIEF_BROCADE,
    RELIEF_CHITIN,
    RELIEF_FEATHER_BARBS,
    RELIEF_FLUTED_ARMOR,
    RELIEF_GEL_CAUSTIC,
    RELIEF_HARLEQUIN,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    rot_x,
    rot_y,
    rot_z,
)

M1, M2, M3, M4 = 1, 2, 3, 4


# ==============================================================================
# 12 BESPOKE HIGH-CONTRAST DEEP-SEA & ABYSSAL HELM SCULPTORS
# (ZERO DARK-ON-DARK OBSIDIAN HOODS · 100% DISTINCT SILHOUETTES & PALETTES)
# ==============================================================================

def _sculpt_bathysphere_diving_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Iconic riveted brass bathysphere diving bell helmet with glowing cross-barred porthole."""
    # Wide riveted copper diving breastplate collar + spherical brass pressure dome
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 8.8, 0.0), 8.6, 8.2, M2, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 14.4, 0.0), (8.4, 8.6, 8.4), M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Bolted equatorial brass pressure ring & top copper air-release handwheel valve
    sc.add_ring_torus((0.0, 8.8, 0.0), 8.4, 1.35, M4, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((0.0, 22.4, 0.0), (0.0, 25.0, 0.0), 1.6, 1.4, M2, 4, flat_caps=True)
    sc.add_ring_torus((0.0, 25.2, 0.0), 3.6, 0.95, M2, 5, rot_mat=rot_x(82.0), n_seg=16, n_sides=6)
    # Prominent circular bolted front diving porthole + protective cross-grille + glowing aqua glass
    sc.add_ring_torus((0.0, 14.4, 7.2), 4.6, 1.25, M2, 6, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.4, 7.6), (3.8, 3.8, 2.0), M3, 7)
    sc.sculpt_capsule((-4.2, 14.4, 9.2), (4.2, 14.4, 9.2), 0.72, 0.72, M4, 8)
    sc.sculpt_capsule((0.0, 10.2, 9.2), (0.0, 18.6, 9.2), 0.72, 0.72, M4, 8)
    # Twin side brass mini-portholes
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 7.8, 14.4, 1.0), 2.5, 0.85, M2, 9, rot_mat=rot_y(84.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 8.1, 14.4, 1.0), (1.4, 2.0, 2.0), M3, 10)


def _sculpt_sonar_diver_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Streamlined aqua-teal sonar diver helmet with acoustic dish ear-pods & swept dorsal fin."""
    sc.sculpt_ellipsoid((0.0, 13.6, 0.0), (8.2, 8.6, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 8.8, 0.0), 7.2, 7.8, M4, 2, flat_caps=True)
    # Sleek panoramic glowing cyan sonar visor band
    vis = [(-6.4, 13.8, 5.0), (-3.4, 14.0, 7.6), (0.0, 14.2, 8.5), (3.4, 14.0, 7.6), (6.4, 13.8, 5.0)]
    sc.add_spline_tube(vis, [1.4, 2.0, 2.2, 2.0, 1.4], [1.2, 1.5, 1.6, 1.5, 1.2], M3, 3, n_rings=16, n_sides=8)
    sc.add_ring_torus((0.0, 16.6, 0.8), 7.8, 1.15, M2, 4, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    # Swept silver dorsal hydro-fin crest curving backward overhead
    fin = [(0.0, 19.6, 4.6), (0.0, 24.4, 0.4), (0.0, 25.8, -5.8)]
    sc.add_spline_tube(fin, [1.7, 2.1, 1.1], [1.2, 1.35, 0.75], M2, 5, n_rings=14, n_sides=8)
    # Twin side acoustic sonar dish transducers with pulsing central cyan emitters
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 8.6, 14.0, 0.0), 3.4, 1.0, M2, 6, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((sx * 9.0, 14.0, 0.0), (1.3, 2.3, 2.3), M3, 7)


def _sculpt_nautilus_spiral_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pearlescent nautilus-shell exo-helm with twin ribbed rose-gold spiral ear chambers."""
    sc.sculpt_ellipsoid((0.0, 13.4, 0.0), (8.2, 8.6, 8.4), M1, 1, relief=RELIEF_SCALES)
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 8.6, 0.0), 7.4, 8.0, M4, 2, flat_caps=True)
    # Ribbed nautilus brow arch + radiant golden-pearl crown gem + eye slit
    sc.add_ring_torus((0.0, 17.4, 1.2), 7.8, 1.4, M2, 3, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((-5.0, 13.2, 7.8), (5.0, 13.2, 7.8), 1.45, 1.45, M3, 4)
    sc.add_faceted_gem((0.0, 19.8, 6.2), (2.6, 3.2, 1.9), M3, 5, n_sides=6)
    # Twin bold coiled rose-gold nautilus spirals sweeping around ears & rising high
    for sx in (-1.0, 1.0):
        spiral = [
            (sx * 7.8, 11.2, 1.4),
            (sx * 10.6, 14.6, 0.0),
            (sx * 9.4, 20.4, -1.2),
            (sx * 5.2, 24.4, -0.6),
            (sx * 4.4, 21.0, 1.0),
        ]
        sc.add_spline_tube(spiral, [1.4, 2.3, 2.4, 1.75, 1.1], [1.3, 2.0, 2.0, 1.45, 0.95], M2, 6, n_rings=18, n_sides=8)
        sc.sculpt_ellipsoid((sx * 7.8, 15.8, 1.4), (1.7, 1.7, 1.7), M3, 7)


def _sculpt_abyssal_mech_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-5 Flagship Abyssal Sea-Dragon Mech helm with sweeping gilded fin-horns & bright visor."""
    sc.sculpt_ellipsoid((0.0, 13.4, 0.0), (8.4, 8.8, 8.4), M1, 1, relief=RELIEF_SCALES)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 8.8, 0.0), 7.4, 8.2, M4, 2, flat_caps=True)
    # Angular sea-dragon faceplate brow & glowing neon-lime bioluminescent V-visor
    sc.add_beveled_box((0.0, 15.8, 5.4), (10.6, 3.0, 5.2), 0.7, M2, 3)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((0.0, 12.6, 8.3), (sx * 5.2, 14.2, 7.2), 1.45, 1.25, M3, 4)
        # Sweeping twin solar-gold sea-dragon fin-horns curving dramatically outward & upward!
        horn = [(sx * 6.0, 18.2, 1.0), (sx * 11.4, 22.0, -0.2), (sx * 10.2, 27.6, -2.4)]
        sc.add_spline_tube(horn, [2.5, 2.05, 0.8], [2.1, 1.65, 0.65], M2, 5, n_rings=14, n_sides=8)
        # Cheek gill-fin stabilizers
        sc.add_crystal_prism((sx * 7.2, 11.0, 1.2), (sx * 0.85, -0.25, -0.45), 4.8, 1.65, M2, 6, n_sides=4)
    sc.add_crystal_prism((0.0, 19.2, 5.4), (0.0, 0.92, 0.36), 6.2, 2.1, M3, 7, n_sides=6)


def _sculpt_trench_gladiator_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy verdigris crab-shell gladiator helm with crimson-coral ridge crest & curved pincer horns."""
    sc.sculpt_ellipsoid((0.0, 13.4, 0.0), (8.6, 8.6, 8.6), M1, 1, relief=RELIEF_CHITIN)
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 8.8, 0.0), 7.6, 8.2, M4, 2, flat_caps=True)
    # Bold serrated coral gladiator Mohawk crest sweeping front-to-back
    crest = [(0.0, 18.8, 6.2), (0.0, 23.6, 1.4), (0.0, 24.8, -4.6), (0.0, 19.2, -7.8)]
    sc.add_spline_tube(crest, [1.8, 2.5, 2.2, 1.4], [1.4, 1.9, 1.7, 1.1], M2, 3, n_rings=16, n_sides=8, relief=RELIEF_SCALES)
    # Glowing hydrothermal-vent eye grille + twin armored crab-claw cheek horns
    sc.sculpt_capsule((-5.4, 13.2, 7.8), (5.4, 13.2, 7.8), 1.55, 1.55, M3, 4)
    for sx in (-1.0, 1.0):
        claw = [(sx * 7.4, 14.0, 2.6), (sx * 11.2, 17.8, 4.4), (sx * 8.6, 22.8, 5.6)]
        sc.add_spline_tube(claw, [2.1, 1.85, 0.85], [1.75, 1.5, 0.7], M2, 5, n_rings=14, n_sides=8)
    sc.add_faceted_gem((0.0, 17.6, 7.6), (2.4, 2.6, 1.6), M3, 6, n_sides=6)


def _sculpt_harpoon_hunter_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Storm-blue harpooner storm-hood helm with parchment brow brim & twin golden sea-goggles."""
    sc.sculpt_ellipsoid((0.0, 13.5, -0.4), (8.4, 8.6, 8.4), M1, 1, relief=RELIEF_CHITIN)
    sc.add_crystal_prism((0.0, 18.6, -2.4), (0.0, 0.76, -0.64), 9.6, 4.8, M1, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.6, -0.4), (0.0, 8.6, -0.4), 7.4, 8.0, M4, 3, flat_caps=True)
    # Warm bleached-bone/parchment protective storm visor brim arching over brow
    sc.add_ring_torus((0.0, 17.6, 1.4), 8.2, 1.4, M2, 4, rot_mat=rot_x(78.0), n_seg=18, n_sides=6)
    # Oversized golden-amber twin harpooner target goggles + side brass hydro-fin rangefinder
    for gx in (-3.6, 3.6):
        sc.add_ring_torus((gx, 14.2, 7.1), 2.85, 0.95, M2, 5, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((gx, 14.2, 7.7), (2.25, 2.25, 1.55), M3, 6)
    sc.sculpt_capsule((7.6, 15.0, 0.0), (10.6, 22.8, 1.2), 1.35, 0.85, M2, 7)
    sc.add_crystal_prism((10.6, 22.8, 1.2), (0.35, 0.92, 0.14), 4.0, 1.5, M3, 8, n_sides=4)


def _sculpt_coral_oracle_diadem(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Vibrant coral-red & ivory Sea-Oracle diadem crowned by branching staghorn coral & aqua pearl."""
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (8.2, 8.2, 8.0), M2, 1, relief=RELIEF_BROCADE)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 8.4, 0.0), 7.2, 7.8, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 17.6, 0.0), 8.2, 1.45, M1, 3, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    # Glowing aqua oracle eye visor + central levitating ocean pearl
    sc.sculpt_capsule((-4.8, 12.8, 7.4), (4.8, 12.8, 7.4), 1.35, 1.35, M3, 4)
    sc.sculpt_ellipsoid((0.0, 21.8, 3.8), (3.1, 3.1, 3.1), M3, 5)
    # Five sculpted branching staghorn coral antlers rising boldly into a reef crown!
    for sx in (-1.0, 1.0):
        outer = [(sx * 6.2, 17.8, 1.2), (sx * 10.0, 22.6, 0.4), (sx * 10.6, 26.8, -0.8)]
        sc.add_spline_tube(outer, [1.85, 1.55, 0.85], [1.65, 1.35, 0.75], M1, 6, n_rings=14, n_sides=8)
        inner = [(sx * 3.4, 18.6, 2.4), (sx * 5.8, 24.0, 1.6), (sx * 4.4, 27.6, 0.6)]
        sc.add_spline_tube(inner, [1.65, 1.35, 0.78], [1.45, 1.2, 0.7], M1, 7, n_rings=12, n_sides=8)
    sc.add_crystal_prism((0.0, 18.4, 4.8), (0.0, 0.94, 0.32), 6.4, 1.9, M1, 8, n_sides=6)


def _sculpt_kraken_tamer_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Royal-violet Kraken mantle helm with twin curled sea-teal tentacles & glowing magenta eye."""
    sc.sculpt_ellipsoid((0.0, 13.6, 0.0), (8.4, 8.8, 8.4), M1, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 8.8, 0.0), 7.2, 8.0, M4, 2, flat_caps=True)
    # Prominent hypnotic magenta abyssal kraken-eye jewel on the brow + dual eye slits
    sc.add_ring_torus((0.0, 17.4, 7.0), 3.4, 1.0, M2, 3, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 17.4, 7.8), (2.7, 3.0, 2.0), M3, 4, n_sides=8)
    for ex in (-2.8, 2.8):
        sc.sculpt_ellipsoid((ex, 12.6, 7.8), (1.7, 1.15, 1.3), M3, 5)
    # Twin dramatic curling kraken tentacle crests rising & coiling outward-upward
    for sx in (-1.0, 1.0):
        tent = [
            (sx * 5.6, 18.6, 1.2),
            (sx * 10.4, 22.8, 1.6),
            (sx * 10.6, 26.8, -0.4),
            (sx * 6.8, 26.2, -1.6),
        ]
        sc.add_spline_tube(tent, [2.35, 1.95, 1.3, 0.75], [2.05, 1.7, 1.15, 0.65], M2, 6, n_rings=16, n_sides=8)
        sc.sculpt_ellipsoid((sx * 9.8, 23.6, 2.4), (1.35, 1.35, 1.35), M3, 7)


def _sculpt_abyss_fin_cowl(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """High-contrast jade & crystal-ice stealth shark-fin cowl with glowing angler-fish lure orb."""
    sc.sculpt_ellipsoid((0.0, 13.4, 0.0), (8.4, 8.6, 8.4), M1, 1, relief=RELIEF_SCALES)
    sc.add_crystal_prism((0.0, 18.6, -2.0), (0.0, 0.80, -0.58), 10.4, 4.9, M1, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 8.6, 0.0), 7.2, 8.0, M4, 3, flat_caps=True)
    # Bright crystalline ice-silver cowl border & swept razor shark dorsal fin!
    sc.add_ring_torus((0.0, 13.4, 6.0), 5.9, 1.45, M2, 4, n_seg=18, n_sides=6)
    fin = [(0.0, 19.6, 2.4), (0.0, 24.4, -0.6), (0.0, 26.6, -5.2)]
    sc.add_spline_tube(fin, [1.8, 2.2, 0.95], [1.15, 1.3, 0.65], M2, 5, n_rings=14, n_sides=8)
    # Arched glowing angler-fish esca lure dangling over the forehead + glowing neon-lime eyes
    lure = [(0.0, 19.8, 3.6), (0.0, 24.2, 7.0), (0.0, 21.8, 9.8)]
    sc.add_spline_tube(lure, [1.1, 0.95, 0.75], [1.0, 0.9, 0.7], M2, 6, n_rings=12, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 21.0, 10.0), (2.2, 2.2, 2.2), M3, 7)
    sc.sculpt_ellipsoid((0.0, 13.4, 6.2), (4.4, 4.1, 1.7), M4, 8)
    for ex in (-2.5, 2.5):
        sc.sculpt_ellipsoid((ex, 13.8, 7.9), (1.75, 1.15, 1.35), M3, 9)


def _sculpt_leviathan_trident_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Majestic mother-of-pearl Paladin great-helm crowned by a towering golden 3-pronged trident."""
    sc.sculpt_ellipsoid((0.0, 13.4, 0.0), (8.6, 8.8, 8.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 8.8, 0.0), 7.6, 8.4, M4, 2, flat_caps=True)
    # Golden royal brow circlet + glowing sapphire-cyan T-visor
    sc.add_ring_torus((0.0, 17.6, 0.0), 8.2, 1.45, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((-5.4, 13.6, 7.8), (5.4, 13.6, 7.8), 1.45, 1.45, M3, 4)
    sc.sculpt_capsule((0.0, 9.2, 7.9), (0.0, 14.2, 7.9), 1.3, 1.3, M3, 5)
    # Towering golden Leviathan Trident crest rising proudly from the front crown!
    sc.add_crystal_prism((0.0, 18.2, 5.4), (0.0, 0.98, 0.18), 9.6, 2.0, M2, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 19.6, 6.2), (2.4, 2.8, 1.8), M3, 7, n_sides=6)
    for sx in (-1.0, 1.0):
        prong = [(sx * 2.2, 18.6, 5.0), (sx * 6.8, 21.4, 4.6), (sx * 6.4, 26.6, 4.0)]
        sc.add_spline_tube(prong, [1.65, 1.55, 0.85], [1.4, 1.3, 0.75], M2, 8, n_rings=12, n_sides=6)


def _sculpt_siren_shell_tiara(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Iridescent rose-pearl & sea-glass Siren crown helm with fanned scallop seashell halo."""
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (8.1, 8.2, 8.0), M1, 1, relief=RELIEF_HARLEQUIN)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 8.4, 0.0), 7.0, 7.8, M4, 2, flat_caps=True)
    sc.add_ring_torus((0.0, 17.0, 0.6), 8.0, 1.35, M2, 3, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    # Luminous sea-foam pearl visor + central siren pearl medallion
    sc.sculpt_capsule((-4.6, 12.8, 7.4), (4.6, 12.8, 7.4), 1.3, 1.3, M3, 4)
    sc.sculpt_ellipsoid((0.0, 18.2, 6.8), (2.8, 2.8, 2.2), M3, 5)
    # Fanned 5-ray scallop seashell crest rising like a glistening ocean crown!
    for ci in range(5):
        ca = (ci - 2) * 0.44
        slen = 9.0 if ci == 2 else (7.4 if abs(ci - 2) == 1 else 5.8)
        mat_ray = M2 if ci % 2 == 0 else M1
        sc.add_crystal_prism(
            (math.sin(ca) * 5.8, 17.8, math.cos(ca) * 3.8 - 0.8),
            (math.sin(ca) * 0.52, 0.88, -0.18),
            slen, 2.0, mat_ray, 6 + ci, n_sides=6,
        )
    for sx in (-1.0, 1.0):
        sc.add_ring_torus((sx * 8.0, 13.0, 0.4), 2.8, 1.05, M4, 11, rot_mat=rot_y(85.0), n_seg=14, n_sides=6)


def _sculpt_maelstrom_chrono_helm(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Celestial sea-blue & gold Tidal Chronomancer helm orbited by twin gilded maelstrom hoops."""
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (8.2, 8.4, 8.2), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 8.6, 0.0), 7.2, 8.0, M4, 2, flat_caps=True)
    sc.sculpt_capsule((-4.8, 12.8, 7.6), (4.8, 12.8, 7.6), 1.4, 1.4, M3, 3)
    # Twin intersecting tilted golden tidal-vortex astrolabe halo rings crowning the helm!
    sc.add_ring_torus((0.0, 21.8, 0.0), 7.2, 1.25, M2, 4, rot_mat=rot_x(64.0) @ rot_z(18.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 21.8, 0.0), 5.6, 1.05, M4, 5, rot_mat=rot_x(-58.0) @ rot_z(-22.0), n_seg=18, n_sides=6)
    # Floating violet-blue temporal whirlpool diamond levitating inside the vortex rings
    sc.add_faceted_gem((0.0, 22.0, 0.0), (3.4, 4.0, 3.4), M3, 6, n_sides=8)


# ==============================================================================
# 30 BESPOKE 3D DEEP-SEA ACCESSORY, JETPACK & WING SCULPTORS
# (ZERO BARE POTIONS/BLUEPRINTS/CIRCUITS/REACTORS/GEARS · 100% UNIQUE SILHOUETTES)
# ==============================================================================

def _sculpt_bathysphere_seal(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Octagonal riveted brass diving-hatch clasp with glowing depth-porthole & anchor flukes."""
    sc.add_beveled_box((0.0, 22.2, -0.3), (11.4, 3.0, 3.8), 0.7, M2, 1)
    # Heavy octagonal brass bathysphere porthole housing with twin bolted flanges
    sc.add_ring_torus((0.0, 13.0, 0.0), 7.4, 1.8, M1, 2, n_seg=8, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.0, 1.3), 5.6, 1.05, M2, 3, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 13.0, 1.9), (4.6, 4.6, 2.5), M3, 4)
    # Twin curved copper pressure manifolds flanking left & right + lower anchor fluke
    for sx in (-1.0, 1.0):
        pipe = [(sx * 6.4, 8.0, -0.2), (sx * 10.6, 13.0, 0.6), (sx * 8.6, 19.8, 0.6)]
        sc.add_spline_tube(pipe, [1.75, 2.0, 1.4], [1.45, 1.65, 1.2], M2, 5, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 4.8, 6.4, 0.2), (sx * 0.45, -0.89, 0.0), 4.6, 1.5, M4, 6, n_sides=4)
    sc.add_crystal_prism((0.0, 5.6, 0.4), (0.0, -1.0, 0.0), 4.8, 2.1, M1, 7, n_sides=6)


def _sculpt_sonar_goggles(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Deep-sea acoustic sonar goggles with concentric dish-lens, glowing optics & hydrophone."""
    # Curved wrap-around teal armored goggle strap bridge
    brow = [(-10.4, 12.6, -2.6), (-6.4, 18.6, 1.0), (0.0, 19.8, 2.2), (6.4, 18.6, 1.0), (10.4, 12.6, -2.6)]
    sc.add_spline_tube(brow, [1.7, 2.05, 2.2, 2.05, 1.7], [1.4, 1.7, 1.85, 1.7, 1.4], M1, 1, n_rings=18, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Left lens: large concentric silver sonar dish emitter; right lens: deep-sea magnifying scope
    sc.add_ring_torus((-4.4, 13.0, 2.4), 5.2, 1.4, M2, 2, n_seg=18, n_sides=6)
    sc.add_ring_torus((-4.4, 13.0, 3.4), 3.2, 0.85, M4, 3, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-4.4, 13.0, 3.6), (3.6, 3.6, 2.0), M3, 4)
    sc.add_ring_torus((4.8, 13.0, 2.4), 4.6, 1.35, M2, 5, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((4.8, 13.0, 3.3), (3.5, 3.5, 2.1), M3, 6)
    # Upright silver hydrophone antenna fin on +X temple + acoustic transducer bead
    sc.sculpt_capsule((8.4, 15.8, -0.4), (9.8, 24.4, 0.2), 1.3, 0.85, M2, 7)
    sc.sculpt_ellipsoid((9.8, 25.0, 0.2), (2.0, 2.0, 2.0), M3, 8)
    # Lower chin-mounted depth breather bar
    sc.add_beveled_box((0.0, 6.2, 1.8), (9.2, 3.2, 3.6), 0.8, M4, 9)


def _sculpt_nautilus_pressure_belt(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Diving harness belt with central spiral nautilus valve wheel & twin pearl pressure gauges."""
    sc.add_beveled_box((0.0, 12.2, -1.4), (19.6, 7.8, 3.8), 1.0, M4, 1, relief=RELIEF_SCALES)
    # Twin side pressurized depth-gauge dials in rose-gold bezels
    for sx in (-7.6, 7.6):
        sc.add_ring_torus((sx, 12.6, 1.2), 4.0, 1.15, M2, 2, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((sx, 12.6, 1.8), (3.0, 3.0, 1.8), M1, 3)
        sc.sculpt_ellipsoid((sx, 12.6, 3.2), (1.7, 1.7, 1.3), M3, 4)
    # Central oversized pearlescent-cream & rose-gold spiral nautilus pressure valve buckle
    sc.add_ring_torus((0.0, 13.0, 1.6), 6.2, 1.5, M1, 5, n_seg=20, n_sides=8)
    s_pts = []
    for k in range(18):
        t = k / 17.0
        ang = t * math.tau * 1.45
        rr = 1.4 + t * 4.4
        s_pts.append((math.cos(ang) * rr, 13.0 + math.sin(ang) * rr, 2.8))
    sc.add_spline_tube(s_pts, [1.1] * 18, [1.0] * 18, M2, 6, n_rings=18, n_sides=6)
    sc.add_faceted_gem((0.0, 13.0, 3.5), (2.8, 2.8, 2.0), M3, 7, n_sides=8)


def _sculpt_hydro_turbine_jetpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-2 Engineer Hydro-Thruster Jetpack: twin ballast cylinders, brass valves & aqua plumes."""
    sc.add_beveled_box((0.0, 14.4, 0.0), (7.4, 11.2, 5.2), 1.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.8, 2.9), 3.3, 0.9, M2, 2, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.8, 3.4), (2.5, 2.5, 1.6), M3, 3)
    # Twin pressurized teal ballast tanks banded in brass hoops + top valve wheels
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 6.0, 8.6, -0.4), (sx * 6.0, 21.8, -0.4), 3.2, 3.0, M1, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (11.4, 18.8):
            sc.add_ring_torus((sx * 6.0, ry, -0.4), 3.45, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
        sc.add_ring_torus((sx * 6.0, 23.4, -0.4), 2.3, 0.72, M2, 6, rot_mat=rot_x(82.0), n_seg=14, n_sides=6)
        # Side ducted hydro-turbine intake shrouds
        sc.add_ring_torus((sx * 10.2, 16.4, -0.8), 2.9, 0.95, M2, 7, rot_mat=rot_x(72.0) @ rot_y(sx * 24.0), n_seg=14, n_sides=6)
        # Glowing cyan cavitation thrust jet plumes below each nozzle!
        sc.add_crystal_prism((sx * 6.0, 7.8, -0.4), (0.0, -1.0, 0.0), 6.2, 2.55, M3, 8, n_sides=6)


def _sculpt_abyssal_leviathan_jetpack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Flagship Abyssal Sea-Dragon Hydro-Jetpack: gilded twin thrusters & swept manta foils."""
    sc.add_beveled_box((0.0, 14.2, 0.0), (8.0, 11.6, 5.4), 1.3, M4, 1, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 14.8, 3.0), 3.6, 0.95, M2, 2, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 3.6), (2.7, 3.5, 1.9), M3, 3, n_sides=6)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.8, 8.6, -0.4), (sx * 5.8, 22.0, -0.4), 3.1, 2.8, M1, 4, flat_caps=True, relief=RELIEF_SCALES)
        for ry in (11.2, 15.6, 19.8):
            sc.add_ring_torus((sx * 5.8, ry, -0.4), 3.4, 0.85, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
        # Twin sweeping hydro-manta stabilizer wings arching boldly high & wide
        foil_hi = [(sx * 6.8, 17.8, -0.6), (sx * 11.8, 23.4, -1.2), (sx * 14.2, 25.4, -1.4)]
        sc.add_spline_tube(foil_hi, [2.2, 1.95, 0.9], [1.25, 1.05, 0.55], M2, 6, n_rings=14, n_sides=8)
        foil_lo = [(sx * 7.0, 13.8, -0.6), (sx * 11.8, 16.8, -1.0), (sx * 13.6, 18.6, -1.2)]
        sc.add_spline_tube(foil_lo, [1.85, 1.55, 0.8], [1.1, 0.9, 0.5], M1, 7, n_rings=12, n_sides=8)
        # Quad bioluminescent sea-green cavitation exhaust plumes
        sc.add_crystal_prism((sx * 5.8, 7.8, -0.4), (0.0, -1.0, 0.0), 6.2, 2.6, M3, 8, n_sides=6)
        sc.add_crystal_prism((sx * 3.0, 8.6, -0.2), (sx * 0.24, -0.97, 0.0), 4.4, 1.5, M3, 9, n_sides=4)


def _sculpt_deepsea_periscope_monocle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Articulated brass submarine periscope-eyepiece with hood lens & depth-calibration dial."""
    # Main optical brass monocle housing + glowing amber crosshair lens
    sc.add_ring_torus((-1.6, 11.8, 0.0), 6.8, 1.75, M1, 1, n_seg=20, n_sides=8)
    sc.add_ring_torus((-1.6, 11.8, 1.1), 5.2, 0.85, M2, 2, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((-1.6, 11.8, 1.1), (4.8, 4.8, 2.2), M3, 3)
    # Articulated L-shaped brass submarine periscope turret rising from +X rim!
    tube = [(4.4, 13.4, 0.0), (7.4, 15.8, 0.0), (7.4, 22.8, 0.0), (2.8, 24.4, 0.6)]
    sc.add_spline_tube(tube, [2.1, 2.2, 2.2, 2.4], [2.0, 2.1, 2.1, 2.3], M1, 4, n_rings=16, n_sides=8)
    sc.add_ring_torus((2.2, 24.4, 0.6), 2.7, 0.85, M2, 5, rot_mat=rot_y(84.0), n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((1.5, 24.4, 0.8), (1.7, 2.2, 2.2), M3, 6)
    # Calibration vernier knob & brass suspension chain below
    sc.sculpt_capsule((-8.4, 11.8, 0.0), (-11.2, 11.8, 0.0), 1.5, 1.3, M4, 7, flat_caps=True)
    chain = [(-5.4, 6.4, 0.0), (-1.4, 3.6, 0.2), (3.8, 4.8, 0.2)]
    sc.add_spline_tube(chain, [1.05, 0.95, 1.0], [0.95, 0.85, 0.9], M4, 8, n_rings=10, n_sides=6)


def _sculpt_hydro_ballast_pack(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Twin sapphire-blue deep-sea pressure ballast cylinders bound by copper pipes & top valve."""
    # Upper arched copper pressure manifold & handwheel shutoff valve
    arch = [(-6.0, 17.8, 0.0), (-3.6, 21.6, 0.0), (0.0, 22.6, 0.0), (3.6, 21.6, 0.0), (6.0, 17.8, 0.0)]
    sc.add_spline_tube(arch, [1.7, 1.85, 2.0, 1.85, 1.7], [1.5, 1.65, 1.8, 1.65, 1.5], M2, 1, n_rings=16, n_sides=8)
    sc.add_ring_torus((0.0, 24.4, 0.0), 2.8, 0.85, M2, 2, rot_mat=rot_x(82.0), n_seg=14, n_sides=6)
    # Twin vertical pressurized sapphire hydro-energy bottles with navy clamp bands
    for idx, sx in enumerate((-5.8, 5.8)):
        sc.sculpt_capsule((sx, 6.4, 0.0), (sx, 17.6, 0.0), 3.3, 3.2, M1, 3 + idx, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
        for ry in (7.8, 12.2, 16.6):
            sc.add_ring_torus((sx, ry, 0.0), 3.65, 0.88, M4, 5, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Lower manifold collector plate + glowing central cyan hydro-crystal gauge
    sc.add_beveled_box((0.0, 5.0, 0.0), (15.4, 3.4, 5.6), 0.8, M4, 6)
    sc.add_ring_torus((0.0, 12.2, 1.4), 3.6, 1.0, M2, 7, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.2, 2.4), (2.9, 3.6, 2.1), M3, 8, n_sides=6)


def _sculpt_abyssal_claw_gauntlet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Heavy copper diving-suit manipulator claw gauntlet with hydraulic pincers & thermal bore."""
    sc.sculpt_capsule((-1.6, 3.8, 0.0), (-0.6, 12.2, 0.0), 5.4, 4.9, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-1.4, 5.4, 0.0), 5.8, 1.15, M2, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((-0.8, 11.8, 0.0), 5.3, 1.05, M2, 3, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((0.2, 15.8, 0.4), (10.2, 6.6, 6.4), 1.3, M4, 4, rot_mat=rot_z(-5.0))
    # Twin heavy curved brass-and-copper hydraulic submarine salvage claw jaws
    for sx in (-1.0, 1.0):
        jaw = [(sx * 4.0, 18.6, 0.6), (sx * 7.2, 22.6, 0.8), (sx * 4.2, 25.8, 0.8)]
        sc.add_spline_tube(jaw, [2.0, 1.65, 0.8], [1.65, 1.35, 0.65], M2, 5, n_rings=12, n_sides=8)
    # Central glowing hydrothermal-orange acoustic rock-cutter drill cone
    sc.add_crystal_prism((0.4, 18.6, 0.6), (0.04, 0.99, 0.04), 7.4, 2.6, M3, 6, n_sides=6)
    sc.add_faceted_gem((-1.0, 8.8, 4.7), (2.7, 3.2, 1.7), M3, 7, n_sides=6)


def _sculpt_magnetic_hull_boots(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Weighted copper-and-iron deep-sea magnetic hull-walker boot with glowing induction coil."""
    sc.sculpt_capsule((0.8, 6.8, 0.0), (0.4, 21.4, 0.0), 4.1, 4.4, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((4.6, 6.6, 0.0), (7.6, 3.8, 4.8), M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Chunky weighted iron magnetic hull-lock sole block with glowing cyan induction strip!
    sc.add_beveled_box((4.4, 3.4, 0.0), (14.0, 3.0, 8.2), 0.7, M4, 3)
    sc.sculpt_capsule((-1.8, 4.2, 4.1), (10.4, 4.2, 4.1), 1.05, 1.05, M3, 4)
    sc.add_ring_torus((0.4, 20.4, 0.0), 5.0, 1.35, M2, 5, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Rear brass hydraulic pressure canister & ankle stabilizer clamp
    sc.sculpt_capsule((-4.8, 9.6, 0.0), (-4.8, 17.8, 0.0), 2.3, 2.1, M2, 6, flat_caps=True)
    sc.sculpt_ellipsoid((-4.8, 13.8, 2.2), (1.8, 2.4, 1.6), M3, 7)


def _sculpt_cavitation_jet_fins(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hydro-diving ankle boot fitted with a wide forked turquoise flipper fin & twin rear jets."""
    sc.sculpt_capsule((2.0, 7.0, 0.0), (2.2, 21.4, 0.0), 3.7, 4.1, M1, 1, flat_caps=True, relief=RELIEF_SCALES)
    sc.sculpt_ellipsoid((5.4, 6.2, 0.0), (7.2, 3.4, 4.4), M1, 2)
    sc.add_ring_torus((2.2, 20.4, 0.0), 4.6, 1.25, M2, 3, rot_mat=rot_x(86.0), n_seg=16, n_sides=6)
    # Wide sweeping forked hydro-flipper propulsion blades curving back from the heel
    for fi, (y0, x1, y1) in enumerate([(14.2, -9.8, 22.0), (9.8, -10.4, 13.6), (6.4, -8.8, 4.4)]):
        fin = [(-1.8, y0, 0.0), (-6.2, (y0 + y1) * 0.5 + 0.6, 0.0), (x1, y1, 0.0)]
        sc.add_spline_tube(fin, [1.85, 1.65, 0.75], [1.1, 0.95, 0.5], M2 if fi == 0 else M1, 4 + fi, n_rings=12, n_sides=8)
    # Twin glowing neon-lime cavitation nozzle jets mounted on the rear ankle pod
    sc.sculpt_ellipsoid((-3.4, 10.6, 0.0), (3.0, 3.0, 3.2), M4, 7)
    sc.add_crystal_prism((-5.2, 10.6, 0.0), (-0.96, 0.28, 0.0), 4.8, 1.85, M3, 8, n_sides=6)


def _sculpt_porthole_buckler(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Angled 3/4 convex octagonal armored ram-buckler with bold protruding bronze spike & cyan vents."""
    # Strong 3/4 turn (+38 deg + icon_yaw_deg=+22 deg) so the convex dome & jutting ram-spike jump out!
    rm = rot_y(38.0) @ rot_x(-6.0)
    # Convex octagonal beveled verdigris armor body + heavy bolted brass octagonal rim
    sc.add_faceted_gem((-3.4, 13.4, 0.0), (8.2, 11.2, 3.2), M2, 1, rot_mat=rm, n_sides=8)
    sc.add_ring_torus((-2.8, 13.4, 0.8), 8.2, 1.65, M1, 2, rot_mat=rm, n_seg=8, n_sides=6, relief=RELIEF_FLUTED_ARMOR)
    # Sharp top & bottom armored keel flanges + 6 heavy bronze octagonal edge bolts
    sc.add_crystal_prism((-3.0, 21.6, 0.4), (0.14, 0.98, 0.14), 4.6, 2.2, M1, 3, n_sides=4)
    sc.add_crystal_prism((-3.0, 5.2, 0.4), (0.14, -0.98, 0.14), 4.6, 2.2, M1, 4, n_sides=4)
    for bi in range(8):
        ang = bi * math.tau / 8.0 + math.pi / 8.0
        p = rm @ (math.cos(ang) * 8.4, math.sin(ang) * 9.8, 1.2)
        sc.sculpt_ellipsoid((-2.8 + float(p[0]), 13.4 + float(p[1]), float(p[2])), (1.45, 1.45, 1.35), M4, 5)
    # Four radial glowing cyan pressure-vent slots flanking the central ram-boss
    for vi in range(4):
        ang = vi * math.tau / 4.0 + math.pi / 4.0
        p0 = rm @ (math.cos(ang) * 3.0, math.sin(ang) * 3.8, 2.3)
        p1 = rm @ (math.cos(ang) * 6.0, math.sin(ang) * 7.2, 1.9)
        sc.sculpt_capsule(
            (-2.4 + float(p0[0]), 13.4 + float(p0[1]), float(p0[2])),
            (-2.4 + float(p1[0]), 13.4 + float(p1[1]), float(p1[2])),
            1.25, 0.95, M3, 6 + vi,
        )
    # Heavy brass ram-boss collar + long dramatic protruding copper-bronze ram-spike thrusting forward-right!
    sc.add_ring_torus((-0.6, 13.4, 2.2), 3.7, 1.25, M1, 10, rot_mat=rm, n_seg=8, n_sides=6)
    sdir = rm @ (0.0, 0.0, 1.0)
    sc.add_crystal_prism(
        (-0.2, 13.4, 2.5),
        (float(sdir[0]), float(sdir[1]), float(sdir[2])),
        12.4, 3.2, M4, 11, n_sides=6,
    )


def _sculpt_bulkhead_hull_aegis(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Armored submarine watertight bulkhead door aegis with X-ribs & rotary central lock wheel."""
    sc.add_beveled_box((0.0, 13.4, 0.0), (15.6, 20.6, 4.2), 1.5, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Heavy outer steel watertight gasket frame + bold diagonal X-reinforcement struts
    sc.add_beveled_box((0.0, 22.8, 1.0), (16.2, 2.6, 4.0), 0.7, M4, 2)
    sc.add_beveled_box((0.0, 4.0, 1.0), (16.2, 2.6, 4.0), 0.7, M4, 3)
    sc.sculpt_capsule((-6.2, 5.6, 2.2), (6.2, 21.2, 2.2), 1.35, 1.35, M4, 4)
    sc.sculpt_capsule((6.2, 5.6, 2.2), (-6.2, 21.2, 2.2), 1.35, 1.35, M4, 5)
    # Prominent gilded solar-gold submarine hatch locking handwheel + glowing core pressure seal
    sc.add_ring_torus((0.0, 13.4, 3.2), 5.6, 1.25, M2, 6, n_seg=18, n_sides=6)
    for si in range(4):
        ang = si * math.tau / 4.0 + 0.39
        sc.sculpt_capsule((0.0, 13.4, 3.2), (math.cos(ang) * 5.6, 13.4 + math.sin(ang) * 5.6, 3.2), 0.85, 0.85, M2, 7)
    sc.add_faceted_gem((0.0, 13.4, 4.2), (2.8, 2.8, 2.0), M3, 8, n_sides=8)


def _sculpt_coral_scrubber_pauldron(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Stepped verdigris diving-bell shoulder mantle encrusted with living rose-coral gill filters."""
    sc.sculpt_ellipsoid((0.0, 17.6, -0.4), (9.6, 3.8, 7.6), M1, 1, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 16.2, -0.2), 9.4, 1.25, M2, 2, rot_mat=rot_x(84.0), n_seg=20, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 12.2, 0.4), (8.6, 3.6, 7.0), M4, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 10.8, 0.6), 8.4, 1.15, M2, 4, rot_mat=rot_x(84.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 6.8, 1.0), (7.0, 3.2, 5.8), M1, 5, relief=RELIEF_SCALES)
    # Branching coral filtration chimneys rising from the top mantle + glowing aqua rebreather core
    for sx in (-1.0, 1.0):
        branch = [(sx * 3.8, 19.6, -0.8), (sx * 6.8, 23.4, -1.2), (sx * 5.6, 25.8, -1.2)]
        sc.add_spline_tube(branch, [1.75, 1.45, 0.9], [1.5, 1.25, 0.8], M2, 6, n_rings=12, n_sides=8)
        sc.sculpt_ellipsoid((sx * 5.6, 26.2, -1.2), (1.6, 1.6, 1.6), M3, 7)
    sc.add_ring_torus((0.0, 12.6, 6.4), 3.8, 1.05, M2, 8, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 12.6, 7.3), (2.9, 2.9, 1.8), M3, 9, n_sides=8)


def _sculpt_thermal_vent_vambrace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Volcanic-bronze hydrothermal forearm bracer coiled by brass exchanger pipes & molten core."""
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 21.4, 0.0), 6.0, 4.9, M1, 1, flat_caps=True, relief=RELIEF_VORONOI_BASALT)
    for ry, rr in ((6.0, 6.2), (19.6, 5.2)):
        sc.add_ring_torus((0.0, ry, 0.0), rr, 1.15, M4, 2, rot_mat=rot_x(86.0), n_seg=18, n_sides=6)
    # Helical brass hydrothermal heat-exchanger coil wrapping around the cuff
    coil = [
        (-5.6, 7.4, 2.0), (0.0, 9.8, 6.0), (5.6, 12.4, 2.0),
        (0.0, 15.0, -5.6), (-5.4, 17.6, 1.8), (0.0, 19.6, 5.4),
    ]
    sc.add_spline_tube(coil, [1.45] * 6, [1.35] * 6, M2, 3, n_rings=24, n_sides=8)
    # Twin side hydrothermal chimney vents + central glowing molten-orange thermal core
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.2, 11.4, 0.0), (sx * 8.6, 16.2, 0.0), 1.8, 1.4, M2, 4, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 8.8, 16.6, 0.0), (1.6, 1.6, 1.6), M3, 5)
    sc.add_faceted_gem((0.0, 13.0, 5.8), (3.0, 4.8, 2.1), M3, 6, n_sides=6)


def _sculpt_nautilus_gyro_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Rose-gold signet band crowned with a 3D logarithmic nautilus spiral shell & glowing pearl."""
    rm = rot_x(26.0) @ rot_y(16.0)
    sc.add_ring_torus((0.0, 10.2, -0.4), 7.2, 2.2, M1, 1, rot_mat=rm, n_seg=22, n_sides=8)
    # Sculpted pearlescent-cream 3D spiral nautilus crown sitting atop the signet bezel
    naut = [
        (-1.4, 19.4, 2.0), (1.8, 19.8, 2.2), (3.6, 22.0, 2.2),
        (1.6, 25.0, 2.2), (-3.2, 24.8, 2.0), (-6.0, 20.6, 1.6),
        (-3.6, 16.6, 1.4), (2.4, 16.2, 1.4),
    ]
    sc.add_spline_tube(naut, [1.1, 1.35, 1.65, 1.95, 2.25, 2.4, 2.3, 2.0], [1.0, 1.25, 1.5, 1.75, 2.0, 2.15, 2.05, 1.8], M2, 2, n_rings=24, n_sides=8, relief=RELIEF_SCALES)
    # Luminous golden-amber sea-pearl nestled inside the nautilus mouth + teal accent band
    sc.sculpt_ellipsoid((1.2, 19.8, 3.4), (3.0, 3.0, 2.8), M3, 3)
    sc.add_ring_torus((0.0, 10.2, 0.2), 7.4, 0.9, M4, 4, rot_mat=rot_x(26.0) @ rot_y(-18.0), n_seg=20, n_sides=6)


def _sculpt_abyssal_crab_crest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Coral-red & sea-bronze Melee medallion crowned with giant serrated king-crab crushing pincers."""
    sc.sculpt_ellipsoid((0.0, 10.2, 0.0), (7.8, 6.8, 3.8), M1, 1, relief=RELIEF_CHITIN)
    sc.add_ring_torus((0.0, 10.2, 1.2), 7.4, 1.4, M2, 2, n_seg=18, n_sides=6)
    sc.add_crystal_prism((0.0, 4.2, 0.4), (0.0, -1.0, 0.0), 3.6, 2.2, M4, 3, n_sides=4)
    # Twin massive curved serrated king-crab crushing claws arching boldly overhead!
    for sx in (-1.0, 1.0):
        claw = [(sx * 4.4, 15.2, 0.6), (sx * 10.2, 18.8, 1.0), (sx * 9.6, 24.4, 1.2), (sx * 4.2, 26.2, 1.2)]
        sc.add_spline_tube(claw, [2.6, 2.45, 1.8, 0.85], [2.05, 1.9, 1.4, 0.7], M1, 4, n_rings=16, n_sides=8, relief=RELIEF_CHITIN)
        # Inner movable crab pincer thumb
        sc.add_crystal_prism((sx * 7.6, 20.6, 1.0), (-sx * 0.85, 0.52, 0.0), 4.2, 1.4, M2, 5, n_sides=4)
    sc.add_faceted_gem((0.0, 10.4, 3.6), (3.8, 4.2, 2.4), M3, 6, n_sides=6)


def _sculpt_harpoon_sight(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nautical steel-blue spyglass rangefinder flanked by barbed ivory harpoon fins & amber optic."""
    sc.sculpt_capsule((-9.8, 10.4, -2.0), (-5.0, 11.6, -1.0), 2.3, 2.7, M4, 1, flat_caps=True)
    sc.sculpt_capsule((-5.0, 11.6, -1.0), (3.4, 14.2, 1.4), 2.9, 3.8, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((2.8, 14.0, 1.2), (8.4, 15.6, 2.8), 3.9, 5.2, M2, 3, flat_caps=True)
    sc.add_ring_torus((8.4, 15.6, 2.8), 5.3, 1.05, M2, 4, rot_mat=rot_y(66.0) @ rot_x(-14.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((9.2, 15.8, 3.8), (3.9, 4.3, 3.6), M3, 5)
    # Barbed ivory bone harpoon-head fin crest mounted along the upper scope rail!
    sc.add_crystal_prism((1.0, 18.0, 0.6), (0.85, 0.52, 0.14), 7.8, 1.85, M4, 6, n_sides=4)
    sc.add_crystal_prism((2.6, 18.8, 0.6), (-0.75, 0.65, -0.10), 5.6, 1.6, M4, 7, n_sides=4)
    for mx, my, mz in ((-3.6, 8.6, -0.5), (1.8, 10.2, 0.8)):
        sc.add_beveled_box((mx, my, mz), (2.8, 3.6, 3.8), 0.6, M2, 8)


def _sculpt_coral_pearl_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Branching staghorn coral crown ring cradling a large levitating luminescent aqua sea-pearl."""
    rm = rot_x(26.0) @ rot_y(-16.0)
    sc.add_ring_torus((0.0, 9.6, -0.4), 7.2, 2.25, M2, 1, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_BROCADE)
    # Four splayed branching crimson-coral prongs rising from the ring crown
    for sx in (-1.0, 1.0):
        b_out = [(sx * 2.4, 16.4, 1.6), (sx * 7.2, 19.2, 2.0), (sx * 9.8, 23.4, 2.2)]
        sc.add_spline_tube(b_out, [1.85, 1.7, 0.9], [1.45, 1.35, 0.75], M1, 2, n_rings=12, n_sides=8)
        b_in = [(sx * 1.8, 17.4, 2.0), (sx * 4.8, 22.4, 2.4), (sx * 4.4, 25.6, 2.4)]
        sc.add_spline_tube(b_in, [1.55, 1.4, 0.8], [1.25, 1.15, 0.65], M1, 3, n_rings=12, n_sides=8)
    # Large radiant glowing cyan-aqua sea-pearl orb levitating in the coral crown!
    sc.sculpt_ellipsoid((0.0, 20.6, 2.8), (4.2, 4.2, 4.2), M3, 4)
    sc.add_ring_torus((0.0, 20.6, 2.8), 5.0, 0.75, M4, 5, rot_mat=rot_x(72.0), n_seg=18, n_sides=6)


def _sculpt_kraken_tentacle_clasp(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Four curling violet kraken tentacles radiating around a glowing magenta abyssal-eye brooch."""
    sc.sculpt_ellipsoid((0.0, 13.4, 0.4), (6.4, 6.8, 3.6), M4, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 13.4, 1.8), 6.2, 1.3, M2, 2, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 13.4, 3.0), (4.2, 4.8, 2.6), M3, 3, n_sides=8)
    # Four dramatic undulating kraken tentacles sweeping diagonally outward in 4 quadrants!
    for idx, (sx, sy) in enumerate([(-1.0, 1.0), (1.0, 1.0), (-1.0, -1.0), (1.0, -1.0)]):
        t_pts = [
            (sx * 4.8, 13.4 + sy * 4.4, 0.6),
            (sx * 9.8, 13.4 + sy * 7.8, 1.0),
            (sx * 10.6, 13.4 + sy * 11.2, 0.4),
            (sx * 6.8, 13.4 + sy * 10.8, -0.2),
        ]
        sc.add_spline_tube(t_pts, [2.15, 1.85, 1.25, 0.72], [1.8, 1.55, 1.05, 0.62], M1, 4 + idx, n_rings=14, n_sides=8)
        sc.sculpt_ellipsoid((sx * 9.4, 13.4 + sy * 8.2, 2.0), (1.35, 1.35, 1.35), M2, 8 + idx)


def _sculpt_angler_lure_compass(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Jade abyssal maritime compass locket topped by an arched angler-fish luminous lantern lure."""
    # Round armored sea-jade compass body with silver crystal compass rose
    sc.sculpt_ellipsoid((0.0, 11.2, 0.0), (8.0, 8.0, 3.6), M1, 1, relief=RELIEF_SCALES)
    sc.add_ring_torus((0.0, 11.2, 1.5), 7.0, 1.25, M2, 2, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 11.2, 2.3), (5.6, 5.6, 1.5), M4, 3)
    # Crisp 4-point luminous compass needle star on face
    sc.sculpt_capsule((0.0, 6.8, 3.7), (0.0, 15.6, 3.7), 0.95, 0.7, M3, 4)
    sc.sculpt_capsule((-4.2, 11.2, 3.7), (4.2, 11.2, 3.7), 0.9, 0.7, M2, 5)
    sc.sculpt_ellipsoid((0.0, 11.2, 3.9), (1.7, 1.7, 1.3), M3, 6)
    # Sweeping arched crystal-silver angler-fish lantern stalk curving gracefully overhead!
    stalk = [(-2.6, 18.6, 0.4), (-1.4, 24.4, 1.0), (4.8, 25.4, 1.8), (8.2, 21.6, 2.4)]
    sc.add_spline_tube(stalk, [1.5, 1.3, 1.05, 0.8], [1.3, 1.15, 0.95, 0.72], M2, 7, n_rings=16, n_sides=8)
    sc.sculpt_ellipsoid((8.4, 20.6, 2.6), (2.7, 2.7, 2.7), M3, 8)
    sc.add_ring_torus((8.4, 20.6, 2.6), 3.3, 0.72, M1, 9, rot_mat=rot_y(32.0), n_seg=14, n_sides=6)


def _sculpt_leviathan_trident_shield(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nacreous-ivory & royal-gold Paladin kite shield embossed with a bold 3D golden trident."""
    sc.add_shield_crest((0.0, 13.4, 0.0), 17.6, 21.8, 3.4, 2.8, M1, M2, M4, part_base=1, shape="kite", relief=RELIEF_FLUTED_ARMOR)
    # Bold raised 3D golden Leviathan Trident relief mounted proud on the shield face!
    sc.sculpt_capsule((0.0, 5.2, 3.4), (0.0, 22.0, 3.4), 1.3, 1.2, M2, 6)
    sc.add_crystal_prism((0.0, 18.8, 3.6), (0.0, 1.0, 0.0), 5.4, 1.75, M2, 7, n_sides=4)
    for sx in (-1.0, 1.0):
        side = [(sx * 0.8, 15.2, 3.4), (sx * 4.8, 16.4, 3.4), (sx * 4.6, 21.6, 3.4)]
        sc.add_spline_tube(side, [1.25, 1.25, 0.75], [1.15, 1.15, 0.7], M2, 8, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 14.8, 4.2), (2.9, 3.6, 2.0), M3, 9, n_sides=6)


def _sculpt_siren_conch_necklace(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pearlescent pink-and-lavender crescent torc suspending a sculpted fluted spiral conch horn."""
    torc = [(-9.4, 20.4, -1.0), (-7.0, 14.4, 0.6), (0.0, 12.2, 1.6), (7.0, 14.4, 0.6), (9.4, 20.4, -1.0)]
    sc.add_spline_tube(torc, [1.55, 2.15, 2.5, 2.15, 1.55], [1.3, 1.8, 2.1, 1.8, 1.3], M2, 1, n_rings=20, n_sides=8, relief=RELIEF_HARLEQUIN)
    # Gleaming pearl beads studding the crescent collar
    for bx, by in [(-8.6, 18.4), (-5.4, 13.8), (5.4, 13.8), (8.6, 18.4)]:
        sc.sculpt_ellipsoid((bx, by, 1.8), (1.75, 1.75, 1.75), M3, 2)
    # Prominent fluted spiral pink-pearl Siren conch horn hanging cleanly at center!
    conch = [(-4.8, 9.2, 2.4), (-1.4, 10.6, 2.8), (2.4, 9.2, 2.6), (6.0, 6.2, 2.0)]
    sc.add_spline_tube(conch, [3.6, 3.2, 2.3, 0.9], [3.1, 2.8, 2.0, 0.8], M1, 3, n_rings=16, n_sides=8, relief=RELIEF_SCALES)
    sc.add_ring_torus((-4.8, 9.2, 2.4), 3.6, 0.95, M4, 4, rot_mat=rot_y(78.0), n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((-5.0, 9.2, 2.8), (2.2, 2.6, 2.6), M3, 5)


def _sculpt_brine_alembic_sash(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Diver-alchemist copper harness carrying twin bulbous bioluminescent kelp ampoules & coil."""
    sc.add_beveled_box((0.0, 12.8, -1.2), (19.4, 7.2, 3.6), 0.95, M4, 1, rot_mat=rot_z(12.0), relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 22.4, 0.0), 2.7, 0.95, M2, 2, n_seg=14, n_sides=6)
    # Twin bulbous glowing lime-kelp spherical glass ampoules caged in copper rings
    for idx, (px, py) in enumerate([(-6.0, 12.2), (6.0, 14.0)]):
        sc.sculpt_ellipsoid((px, py, 1.8), (3.8, 4.4, 3.6), M3, 3 + idx, relief=RELIEF_GEL_CAUSTIC)
        sc.add_ring_torus((px, py, 1.8), 4.0, 0.85, M2, 5, rot_mat=rot_x(82.0), n_seg=16, n_sides=6)
        sc.sculpt_capsule((px, py + 4.0, 1.8), (px, py + 6.4, 1.8), 1.5, 1.7, M1, 6, flat_caps=True)
    # Central copper pressure alembic valve + lower looped siphon tubing
    sc.add_ring_torus((0.0, 13.0, 2.0), 3.4, 1.05, M1, 7, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 13.0, 2.8), (2.2, 2.2, 1.8), M3, 8)
    siphon = [(-6.0, 7.6, 1.6), (-2.0, 4.6, 2.0), (2.4, 5.2, 2.0), (6.0, 9.2, 1.6)]
    sc.add_spline_tube(siphon, [1.3, 1.4, 1.4, 1.3], [1.2, 1.3, 1.3, 1.2], M2, 9, n_rings=14, n_sides=8)


def _sculpt_drowned_anchor_signet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Bleached-bone & spectral-teal Reaper signet crowned by twin ghostly anchor-scythe flukes."""
    rm = rot_x(24.0) @ rot_y(14.0)
    sc.add_ring_torus((0.0, 10.2, -0.4), 7.0, 2.25, M1, 1, rot_mat=rm, n_seg=20, n_sides=8, relief=RELIEF_BONE_VEIN)
    # Twin hooked ghostly anchor-scythe flukes sweeping up and inward from the bezel
    for sx in (-1.0, 1.0):
        fluke = [(sx * 2.8, 16.2, 1.4), (sx * 9.8, 18.6, 1.6), (sx * 10.2, 23.6, 1.4), (sx * 6.4, 24.4, 1.2)]
        sc.add_spline_tube(fluke, [1.85, 2.1, 1.5, 0.78], [1.35, 1.5, 1.1, 0.62], M2, 2, n_rings=14, n_sides=8)
    # Central dark-slate anchor stock + glowing spectral cyan sea-soul diamond
    sc.add_beveled_box((0.0, 18.2, 1.8), (7.6, 6.0, 4.6), 1.1, M4, 3, relief=RELIEF_BONE_VEIN)
    sc.add_faceted_gem((0.0, 18.6, 3.8), (3.8, 4.6, 2.6), M3, 4, n_sides=6)
    sc.add_ring_torus((0.0, 23.4, 1.8), 2.5, 0.85, M1, 5, n_seg=14, n_sides=6)


def _sculpt_maelstrom_astrolabe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Nautical golden sextant: triangular A-frame, graduated bottom arc, diagonal scope & cyan mirror."""
    apex = (-1.0, 23.0, 0.0)
    left_end = (-10.0, 8.2, 0.0)
    right_end = (9.4, 8.2, 0.0)
    # Apex brass index pivot boss + glowing cyan index-mirror prism!
    sc.sculpt_ellipsoid(apex, (2.8, 2.8, 2.6), M2, 1)
    sc.add_faceted_gem((-1.0, 23.0, 2.2), (2.2, 2.5, 1.6), M3, 2, n_sides=6)
    # Triangular A-frame sextant arms + inner nautical brace bar
    sc.sculpt_capsule(apex, left_end, 1.55, 1.55, M2, 3)
    sc.sculpt_capsule(apex, right_end, 1.55, 1.55, M2, 4)
    sc.sculpt_capsule((-6.2, 14.0, -0.4), (5.0, 14.0, -0.4), 1.3, 1.3, M1, 5)
    # Wide sweeping graduated golden bottom sextant limb arc (distinct open sector silhouette!)
    arc_pts = [
        (-10.8, 8.6, 0.0),
        (-6.2, 5.8, 0.0),
        (-0.4, 4.6, 0.0),
        (5.4, 5.8, 0.0),
        (10.0, 8.6, 0.0),
    ]
    sc.add_spline_tube(arc_pts, [2.1, 2.25, 2.35, 2.25, 2.1], [1.5, 1.6, 1.7, 1.6, 1.5], M2, 6, n_rings=20, n_sides=8)
    for ti in (-6.0, -2.0, 2.0, 6.0):
        ty = 4.9 + (ti * ti) * 0.032
        sc.sculpt_ellipsoid((ti, ty, 1.5), (0.95, 1.15, 0.95), M4, 7)
    # Movable index pointer arm sweeping down-right onto the graduated arc
    sc.sculpt_capsule(apex, (3.6, 5.4, 1.2), 1.2, 1.1, M1, 8)
    sc.add_beveled_box((3.6, 5.4, 1.4), (3.4, 2.6, 2.2), 0.5, M2, 9)
    # Diagonal optical sighting telescope tube crossing the frame + glowing cyan horizon mirror!
    sc.sculpt_capsule((-10.2, 15.6, 1.8), (8.2, 20.0, 1.8), 2.1, 2.6, M1, 10, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-8.6, 16.0, 1.8), 2.4, 0.75, M2, 11, rot_mat=rot_y(82.0) @ rot_x(-14.0), n_seg=14, n_sides=6)
    sc.add_ring_torus((6.4, 19.6, 1.8), 2.9, 0.85, M2, 12, rot_mat=rot_y(82.0) @ rot_x(-14.0), n_seg=14, n_sides=6)
    # Prominent glowing cyan horizon mirror mounted at the forward telescope end
    sc.add_beveled_box((9.2, 20.2, 1.8), (3.2, 5.2, 3.0), 0.6, M4, 13, rot_mat=rot_z(-18.0))
    sc.add_faceted_gem((9.6, 20.2, 3.0), (2.5, 3.4, 2.0), M3, 14, n_sides=6)


def _sculpt_riptide_fin_boot(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Azure-and-silver sea-rider sprint boot with swept shark-dorsal ankle wings & wave prow."""
    sc.sculpt_capsule((1.0, 6.2, 0.0), (0.2, 21.2, 0.0), 3.8, 4.2, M1, 1, flat_caps=True, relief=RELIEF_SCALES)
    sc.sculpt_ellipsoid((4.6, 5.8, 0.0), (7.6, 3.6, 4.4), M1, 2, relief=RELIEF_SCALES)
    sc.add_beveled_box((4.4, 3.6, 0.0), (13.6, 2.4, 7.2), 0.65, M4, 3)
    sc.add_ring_torus((0.2, 20.4, 0.0), 4.6, 1.25, M2, 4, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)
    # Gleaming silver front shin wave-cutter blade + swept cyan shark-fin heel wing
    sc.add_crystal_prism((3.6, 14.0, 0.0), (0.18, 0.98, 0.0), 7.8, 2.0, M2, 5, n_sides=4)
    wing = [(-3.0, 10.2, 0.0), (-7.8, 15.6, 0.0), (-10.6, 22.0, 0.0)]
    sc.add_spline_tube(wing, [2.2, 2.1, 0.85], [1.25, 1.15, 0.55], M3, 6, n_rings=14, n_sides=8)
    sc.add_crystal_prism((-3.2, 6.8, 0.0), (-0.94, -0.32, 0.0), 5.4, 1.55, M2, 7, n_sides=4)


def _sculpt_giant_clam_bulwark(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Fluted scalloped giant-clam pearl-shell buckler cradling an incandescent golden giant pearl."""
    # Wide scalloped fan-shaped giant-clam shell body with 5 bold radiating ribs!
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (9.6, 9.2, 3.4), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    for ri in range(5):
        ang = (ri - 2) * 0.42
        rib = [
            (0.0, 5.2, 1.2),
            (math.sin(ang) * 5.8, 13.4 + math.cos(ang) * 2.2, 2.4),
            (math.sin(ang) * 9.8, 16.0 + math.cos(ang) * 6.8, 1.2),
        ]
        sc.add_spline_tube(rib, [1.5, 1.85, 1.55], [1.1, 1.35, 1.15], M1 if ri % 2 == 0 else M2, 2 + ri, n_rings=12, n_sides=6)
    # Bronze shell hinge at base + coral accent rim + giant luminous golden pearl in center boss!
    sc.add_beveled_box((0.0, 4.8, 0.4), (7.8, 3.4, 4.2), 0.8, M2, 7)
    sc.add_ring_torus((0.0, 13.4, 2.4), 4.6, 1.1, M4, 8, n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 13.4, 3.4), (3.8, 3.8, 3.0), M3, 9)


def _sculpt_abyssal_pearl_chalice(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Hanging diagonal mana-siphon amphora/censer amulet on angled brass chain with pearl pendant."""
    # Upper-left ornate brass suspension bail ring + sweeping angled golden chain
    sc.add_ring_torus((-7.2, 23.6, 0.0), 2.5, 0.9, M2, 1, n_seg=14, n_sides=6)
    chain = [(-5.4, 22.4, 0.0), (-2.0, 21.4, 0.2), (1.4, 20.4, 0.2), (3.8, 19.6, 0.0)]
    sc.add_spline_tube(chain, [1.1, 1.05, 1.05, 1.15], [1.0, 0.95, 0.95, 1.05], M2, 2, n_rings=14, n_sides=6)
    # Tapered diagonal hanging amphora/censer vessel lofted along a -28 deg diagonal spine!
    rm = rot_z(-28.0)
    body = [(-2.6, 6.2, 0.0), (-0.8, 9.6, 0.0), (1.0, 13.0, 0.0), (2.6, 16.2, 0.0), (4.4, 19.6, 0.0)]
    sc.add_spline_tube(body, [1.6, 4.9, 5.8, 4.1, 2.1], [1.5, 4.4, 5.2, 3.8, 2.0], M1, 3, n_rings=20, n_sides=10, relief=RELIEF_SCALES)
    # Flared golden amphora spout collar cap at upper-right
    sc.add_ring_torus((4.4, 19.6, 0.0), 2.9, 0.95, M2, 4, rot_mat=rm @ rot_x(86.0), n_seg=16, n_sides=6)
    # Twin gilded scroll amphora handles sweeping gracefully off the tilted shoulders
    h_left = [(1.2, 18.0, 0.0), (-4.6, 17.6, 0.2), (-5.2, 12.6, 0.2)]
    sc.add_spline_tube(h_left, [1.2, 1.5, 1.15], [1.05, 1.3, 1.0], M2, 5, n_rings=12, n_sides=8)
    h_right = [(5.0, 16.4, 0.0), (8.6, 12.6, 0.2), (5.2, 8.6, 0.2)]
    sc.add_spline_tube(h_right, [1.2, 1.5, 1.15], [1.05, 1.3, 1.0], M2, 6, n_rings=12, n_sides=8)
    # Starlight-blue censer girdle band + glowing cyan mana-siphon porthole window on belly!
    sc.add_ring_torus((1.0, 13.0, 0.4), 5.9, 1.05, M4, 7, rot_mat=rm @ rot_x(84.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((1.1, 13.0, 4.3), 3.4, 0.92, M2, 8, rot_mat=rm, n_seg=16, n_sides=6)
    sc.add_faceted_gem((1.1, 13.0, 5.0), (2.8, 3.6, 2.1), M3, 9, rot_mat=rm, n_sides=8)
    # Pointed lower censer tail + hanging luminous cyan pearl pendant suspended straight down!
    sc.add_crystal_prism((-2.4, 6.8, 0.0), (-0.42, -0.90, 0.0), 4.0, 1.9, M2, 10, n_sides=6)
    sc.sculpt_ellipsoid((-4.0, 3.2, 0.4), (2.4, 2.4, 2.4), M3, 11)


def _sculpt_bioluminescent_manta_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-2 Bioluminescent Manta-Ray Wings: broad sweeping teal-and-violet hydro-mantle wings."""
    sc.add_beveled_box((0.0, 13.8, 0.0), (6.4, 10.6, 4.6), 1.2, M4, 1, relief=RELIEF_SCALES)
    sc.add_faceted_gem((0.0, 14.6, 2.8), (2.5, 3.4, 1.7), M3, 2, n_sides=6)
    # Broad sweeping diamond-curved manta-ray hydro-wings with glowing cyan bioluminescent stripes!
    for sx in (-1.0, 1.0):
        lead = [
            (sx * 2.6, 16.4, 0.0),
            (sx * 8.4, 23.6, -0.4),
            (sx * 14.8, 25.4, -1.0),
            (sx * 12.2, 17.6, -1.0),
        ]
        sc.add_spline_tube(lead, [2.4, 2.3, 1.5, 1.15], [1.55, 1.45, 0.95, 0.8], M2, 3, n_rings=16, n_sides=8)
        for fi, (fy0, fx1, fy1, frad, mat) in enumerate([
            (17.2, 14.4, 23.4, 2.35, M1),
            (14.4, 13.2, 18.2, 2.15, M3),
            (11.6, 11.0, 13.2, 1.9, M1),
        ]):
            pts = [(sx * 2.8, fy0, 0.0), (sx * (fx1 * 0.60), (fy0 + fy1) * 0.5 + 1.5, -0.5), (sx * fx1, fy1, -1.0)]
            sc.add_spline_tube(pts, [frad, frad * 1.05, 0.85], [1.2, 1.05, 0.55], mat, 4 + fi, relief=RELIEF_GEL_CAUSTIC, n_rings=12, n_sides=8)
        # Delicate trailing manta tail filaments streaming cleanly below
        tail = [(sx * 2.4, 9.2, -0.4), (sx * 4.4, 5.2, -0.6), (sx * 3.0, 2.6, -0.6)]
        sc.add_spline_tube(tail, [1.2, 0.95, 0.65], [1.0, 0.8, 0.55], M3, 8, n_rings=10, n_sides=6)


def _sculpt_abyssal_coral_wings(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tier-3 Flagship Abyssal Coral Seraph Wings: gilded coral spars, rose-coral & aqua pinions."""
    sc.add_beveled_box((0.0, 13.8, 0.0), (6.8, 10.8, 4.8), 1.2, M4, 1, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 14.6, 2.7), 3.3, 0.88, M2, 2, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.6, 3.4), (2.6, 2.6, 2.0), M3, 3)
    # Majestic high-arching golden coral-bone wing spars with branching apex coral tips & 4 pinions!
    for sx in (-1.0, 1.0):
        spar = [
            (sx * 2.8, 16.0, 0.0),
            (sx * 8.4, 24.4, -0.5),
            (sx * 14.2, 26.8, -1.0),
            (sx * 15.2, 22.4, -1.2),
        ]
        sc.add_spline_tube(spar, [2.35, 2.15, 1.55, 0.85], [1.65, 1.45, 1.1, 0.65], M2, 4, n_rings=16, n_sides=8)
        sc.add_crystal_prism((sx * 8.6, 24.6, -0.4), (sx * 0.28, 0.96, 0.0), 4.2, 1.35, M1, 5, n_sides=4)
        for fi, (fy0, fx1, fy1, frad, mat) in enumerate([
            (17.8, 14.8, 24.4, 2.25, M1),
            (15.2, 14.2, 19.2, 2.1, M3),
            (12.6, 12.6, 14.2, 1.9, M1),
            (10.0, 10.2, 9.6, 1.65, M4),
        ]):
            pts = [
                (sx * 3.0, fy0, 0.0),
                (sx * (fx1 * 0.60), (fy0 + fy1) * 0.5 + 1.6, -0.6),
                (sx * fx1, fy1, -1.1),
            ]
            sc.add_spline_tube(pts, [frad, frad * 1.02, 0.78], [1.25, 1.1, 0.55], mat, 6 + fi, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)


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
    """Return Batch 06 Part B: 66 items, 66 recipes, 12 armor sets."""
    # ==========================================================================
    # 12 COMPLETE 3-PIECE ARMOR SETS REGISTRY (Strict Tier 4-5 Giáp: 27..39)
    # Tổng Giáp (tổng 3 mảnh + thưởng trọn bộ):
    #   Caster / Rogue / Bard (27..31):
    #     siren_chorus_bard (27), coral_oracle_mage (29),
    #     abyss_fin_rogue (29, wired dash_cdr: 0.24)
    #   Engineer / Melee / Ranger / Summoner / Chrono (30..36):
    #     engineer_sonar_diver (31), harpoon_hunter_ranger (31),
    #     engineer_bathysphere (32), kraken_tamer_summoner (32),
    #     maelstrom_chrono (33), engineer_nautilus_exo (34),
    #     engineer_abyssal_mech (36), trench_gladiator_melee (36)
    #   Tank Leviathan Paladin Cap (39 Giáp, tổng Giảm sát thương nhận 0.16 <= 0.16):
    #     leviathan_trident_paladin (39)
    # ==========================================================================
    armor_sets: dict[str, dict[str, Any]] = {
        "engineer_bathysphere": {
            "title": "TRỌN BỘ GIÁP KỸ SƯ TÀU LẶN ÁP SUẤT",
            "desc": "+23% Sát thương · +1 Ô Tháp Pháo · +14% Tốc đánh · +6.5 MP/s & +6 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.23,
            "turret_slots": 1,
            "haste_bonus": 0.14,
            "mp_regen": 6.5,
            "defense": 6,
        },
        "engineer_sonar_diver": {
            "title": "TRỌN BỘ GIÁP KỸ SƯ SÓNG ÂM BIỂN SÂU",
            "desc": "+25% Sát thương · +1 Ô Tháp Pháo · +14% Chí mạng · +15% Tốc đánh & +6 Giáp!",
            "class_id": "engineer",
            "dmg_bonus": 0.25,
            "turret_slots": 1,
            "crit_bonus": 0.14,
            "haste_bonus": 0.15,
            "defense": 6,
        },
        "engineer_nautilus_exo": {
            "title": "TRỌN BỘ KHUNG XƯƠNG ỐC ANH VŨ VỰC THẲM",
            "desc": "+27% Sát thương · +2 Ô Tháp Pháo · +17% Tốc đánh · +8.0 MP/s · +7 Giáp & Giảm 5% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.27,
            "turret_slots": 2,
            "haste_bonus": 0.17,
            "mp_regen": 8.0,
            "defense": 7,
            "dmg_reduction": 0.05,
        },
        "engineer_abyssal_mech": {
            "title": "TRỌN BỘ GIÁP CƠ KHÍ HẢI LONG ĐẠI DƯƠNG",
            "desc": "+29% Sát thương · +2 Ô Tháp Pháo · +18% Tốc đánh · +14% Chí mạng · +7 Giáp & Giảm 7% Sát thương nhận!",
            "class_id": "engineer",
            "dmg_bonus": 0.29,
            "turret_slots": 2,
            "haste_bonus": 0.18,
            "crit_bonus": 0.14,
            "defense": 7,
            "dmg_reduction": 0.07,
        },
        "trench_gladiator_melee": {
            "title": "TRỌN BỘ TRỌNG GIÁP ĐẤU SĨ VỰC SÂU",
            "desc": "+24% Sát thương Cận Chiến · +4 HP Hút máu · +15% Tốc đánh & +7 Giáp!",
            "class_id": "melee",
            "dmg_bonus": 0.24,
            "lifesteal": 4,
            "haste_bonus": 0.15,
            "defense": 7,
        },
        "harpoon_hunter_ranger": {
            "title": "TRỌN BỘ THỢ SĂN LAO MÓC BIỂN ĐEN",
            "desc": "+25% Sát thương Tầm Xa · +18% Chí mạng · +16% Tốc chạy · +13% Tốc đánh & +6 Giáp!",
            "class_id": "ranger",
            "dmg_bonus": 0.25,
            "crit_bonus": 0.18,
            "move_bonus": 0.16,
            "haste_bonus": 0.13,
            "defense": 6,
        },
        "coral_oracle_mage": {
            "title": "TRỌN BỘ TIÊN TRI SAN HÔ ĐẠI DƯƠNG",
            "desc": "+28% Sát thương Phép · +14.5 MP/s Hồi Mana · -21% Hao Mana · +14% Tốc đánh & +6 Giáp!",
            "class_id": "mage",
            "dmg_bonus": 0.28,
            "mp_regen": 14.5,
            "mana_discount": 0.21,
            "haste_bonus": 0.14,
            "defense": 6,
        },
        "kraken_tamer_summoner": {
            "title": "TRỌN BỘ NGỰ THÚ BẠCH TUỘC VỰC ĐEN",
            "desc": "+27% Sát thương Triệu Hồi · +2 Ô Linh Thú · +12.5 MP/s Hồi Mana · +13% Tốc chạy & +6 Giáp!",
            "class_id": "summoner",
            "dmg_bonus": 0.27,
            "summon_slots": 2,
            "mp_regen": 12.5,
            "move_bonus": 0.13,
            "defense": 6,
        },
        "abyss_fin_rogue": {
            "title": "TRỌN BỘ SÁT THỦ VÂY CÁ VỰC THẲM",
            "desc": "+26% Sát thương Ám Sát · +18% Chí mạng · +19% Tốc chạy · -24% Hồi lướt & +6 Giáp!",
            "class_id": "rogue",
            "dmg_bonus": 0.26,
            "crit_bonus": 0.18,
            "move_bonus": 0.19,
            "dash_cdr": 0.24,
            "defense": 6,
        },
        "leviathan_trident_paladin": {
            "title": "TRỌN BỘ THÁNH GIÁP ĐINH BA HẢI THẦN",
            "desc": "+7 Giáp · Giảm 10% Sát thương nhận · +4.8 HP/s · Phản đòn 50% & +17% Sát thương!",
            "class_id": "paladin",
            "defense": 7,
            "dmg_reduction": 0.10,
            "hp_regen": 4.8,
            "thorns_pct": 0.50,
            "dmg_bonus": 0.17,
        },
        "siren_chorus_bard": {
            "title": "TRỌN BỘ HỢP XƯỚNG MỸ NHÂN NGƯ",
            "desc": "+23% Sát thương · +18% Tốc đánh · +17% Tốc chạy · +4.6 HP/s · +8.5 MP/s & +5 Giáp!",
            "class_id": "bard",
            "dmg_bonus": 0.23,
            "haste_bonus": 0.18,
            "move_bonus": 0.17,
            "hp_regen": 4.6,
            "mp_regen": 8.5,
            "defense": 5,
        },
        "maelstrom_chrono": {
            "title": "TRỌN BỘ THỜI KHÔNG VÒNG XOÁY ĐẠI DƯƠNG",
            "desc": "+26% Sát thương · +19% Tốc đánh · -19% Hao Mana · -22% Hồi lướt · +10.0 MP/s & +7 Giáp!",
            "class_id": "chronomancer",
            "dmg_bonus": 0.26,
            "haste_bonus": 0.19,
            "mana_discount": 0.19,
            "dash_cdr": 0.22,
            "mp_regen": 10.0,
            "defense": 7,
        },
    }

    # Selective HDR emissive presets (applied ONLY on focal bioluminescent cores M3)
    EMI_ABYSS_CYAN = {3: ((164, 248, 255), (42, 212, 246))}
    EMI_SONAR_PULSE = {3: ((148, 255, 248), (38, 224, 232))}
    EMI_NAUTILUS_PEARL = {3: ((255, 244, 174), (242, 186, 62))}
    EMI_BIOLUME_LIME = {3: ((196, 255, 138), (82, 236, 68))}
    EMI_THERMAL_VENT = {3: ((255, 214, 126), (246, 122, 34))}
    EMI_KRAKEN_VIOLET = {3: ((252, 162, 255), (210, 68, 232))}
    EMI_SIREN_AQUA = {3: ((182, 255, 252), (72, 226, 238))}
    EMI_MAELSTROM_VOID = {3: ((216, 178, 255), (132, 86, 250))}
    EMI_HARPOON_AMBER = {3: ((255, 234, 146), (242, 168, 42))}

    items: list[dict[str, Any]] = [
        # ======================================================================
        # SET 01: engineer_bathysphere (Tier 4-5 Engineer — 32 Giáp total)
        # Disjoint Engineer Combo #1: goggles + boiler + plate
        # ======================================================================
        _armor_item(
            "helm_engineer_bathysphere",
            "Mũ Chuông Lặn Áp Suất Đồng Thau",
            "+38 HP, +28 MP, +8 Giáp, +7% Tốc đánh · Mũ chuông tàu lặn đồng thau gắn cửa sổ kính cường lực chịu áp suất đáy vực (Trọn bộ: +23% Sát thương, +1 Ô Tháp Pháo & +14% Tốc đánh).",
            "head", "engineer_bathysphere",
            {"bonus_hp": 38, "bonus_mana": 28, "defense": 8, "haste_bonus": 0.07},
            [0.36, 0.92, 1.0],
            "helm", {"helm_style": "goggles", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "bronze"},
            EMI_ABYSS_CYAN, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_bathysphere_diving_helm,
        ),
        _armor_item(
            "chest_engineer_bathysphere",
            "Giáp Bình Khí Tàu Lặn Áp Suất",
            "+56 HP, +40 MP, +11 Giáp, +11% Sát thương · Thân giáp chịu áp suất tích hợp hai ống bình khí đồng thau vận hành lưới tháp pháo đáy biển (Trọn bộ: +23% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_bathysphere",
            {"bonus_hp": 56, "bonus_mana": 40, "defense": 11, "dmg_bonus": 0.11},
            [0.36, 0.92, 1.0],
            "chestplate", {"reactor": True, "chest_style": "boiler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "bronze"},
            EMI_ABYSS_CYAN, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_bathysphere",
            "Ủng Chì Tàu Lặn Áp Suất",
            "+32 HP, +7 Giáp, +13% Tốc chạy, +6% Tốc đánh · Ủng tấm đồng thau bọc đế nặng giúp kỹ sư đứng vững giữa dòng hải lưu xiết (Trọn bộ: +23% Sát thương & +6.5 MP/s).",
            "legs", "engineer_bathysphere",
            {"bonus_hp": 32, "defense": 7, "move_bonus": 0.13, "haste_bonus": 0.06},
            [0.36, 0.92, 1.0],
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "bronze"},
            EMI_ABYSS_CYAN, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 02: engineer_sonar_diver (Tier 4-5 Engineer — 31 Giáp total)
        # Disjoint Engineer Combo #2: knight + reactor + stride
        # ======================================================================
        _armor_item(
            "helm_engineer_sonar_diver",
            "Mũ Kính Sóng Âm Biển Sâu",
            "+38 HP, +32 MP, +8 Giáp, +10% Chí mạng · Mũ lặn thủy âm gắn cặp loa định vị bạc quét xuyên bóng tối đáy đại dương (Trọn bộ: +25% Sát thương, +1 Ô Tháp Pháo & +14% Chí mạng).",
            "head", "engineer_sonar_diver",
            {"bonus_hp": 38, "bonus_mana": 32, "defense": 8, "crit_bonus": 0.10},
            [0.32, 0.98, 0.96],
            "helm", {"helm_style": "knight", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SONAR_PULSE, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_sonar_diver_helm,
        ),
        _armor_item(
            "chest_engineer_sonar_diver",
            "Giáp Lõi Sóng Âm Biển Sâu",
            "+54 HP, +44 MP, +10 Giáp, +12% Sát thương, +6% Chí mạng · Thân giáp phát xung thủy âm đồng bộ hóa mục tiêu cho toàn bộ máy bay và tháp pháo (Trọn bộ: +25% Sát thương & +1 Ô Tháp Pháo).",
            "body", "engineer_sonar_diver",
            {"bonus_hp": 54, "bonus_mana": 44, "defense": 10, "dmg_bonus": 0.12, "crit_bonus": 0.06},
            [0.32, 0.98, 0.96],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SONAR_PULSE, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_engineer_sonar_diver",
            "Ủng Vây Lặn Sóng Âm",
            "+30 HP, +7 Giáp, +15% Tốc chạy, +6% Chí mạng · Ủng gắn vây ổn định khí động học lướt êm như cá kiếm dưới lòng vực sâu (Trọn bộ: +25% Sát thương & +15% Tốc đánh).",
            "legs", "engineer_sonar_diver",
            {"bonus_hp": 30, "defense": 7, "move_bonus": 0.15, "crit_bonus": 0.06},
            [0.32, 0.98, 0.96],
            "greaves", {"greave_style": "stride", "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SONAR_PULSE, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 03: engineer_nautilus_exo (Tier 5 Engineer Exo — 34 Giáp total)
        # Disjoint Engineer Combo #3: crown + cloak + servo
        # ======================================================================
        _armor_item(
            "helm_engineer_nautilus_exo",
            "Mũ Xoắn Ốc Anh Vũ Vực Thẳm",
            "+42 HP, +38 MP, +9 Giáp, +9% Tốc đánh, -9% Hao Mana · Mũ xoắn vỏ ốc anh vũ ánh xà cừ viền vàng hồng chống chịu áp lực nghìn mét nước (Trọn bộ: +27% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_nautilus_exo",
            {"bonus_hp": 42, "bonus_mana": 38, "defense": 9, "haste_bonus": 0.09, "mana_discount": 0.09},
            [1.0, 0.88, 0.62],
            "helm", {"helm_style": "crown", "relief": RELIEF_SCALES},
            {1: "usagi_cream", 2: "rose_gold", 3: "gold_core", 4: "verdigris"},
            EMI_NAUTILUS_PEARL, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nautilus_spiral_helm,
        ),
        _armor_item(
            "chest_engineer_nautilus_exo",
            "Khung Giáp Ốc Anh Vũ Vực Thẳm",
            "+60 HP, +48 MP, +11 Giáp, +13% Sát thương, +7% Tốc đánh · Khung xương cổ cao rèn theo cấu trúc buồng xoắn ốc anh vũ phân tán hoàn hảo mọi chấn động (Trọn bộ: +27% Sát thương & +2 Ô Tháp Pháo).",
            "body", "engineer_nautilus_exo",
            {"bonus_hp": 60, "bonus_mana": 48, "defense": 11, "dmg_bonus": 0.13, "haste_bonus": 0.07},
            [1.0, 0.88, 0.62],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_SCALES},
            {1: "usagi_cream", 2: "rose_gold", 3: "gold_core", 4: "verdigris"},
            EMI_NAUTILUS_PEARL, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_nautilus_exo",
            "Giáp Chân Trợ Lực Ốc Anh Vũ",
            "+34 HP, +7 Giáp, +16% Tốc chạy, +7% Tốc đánh · Khung chân gắn pít-tông trợ lực thủy lực điều tiết áp suất bước nhảy cực linh hoạt (Trọn bộ: +27% Sát thương & Giảm 5% Sát thương nhận).",
            "legs", "engineer_nautilus_exo",
            {"bonus_hp": 34, "defense": 7, "move_bonus": 0.16, "haste_bonus": 0.07},
            [1.0, 0.88, 0.62],
            "greaves", {"greave_style": "servo", "relief": RELIEF_SCALES},
            {1: "usagi_cream", 2: "rose_gold", 3: "gold_core", 4: "verdigris"},
            EMI_NAUTILUS_PEARL, held_style="carry", icon_yaw_deg=26.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # SET 04: engineer_abyssal_mech (Tier 5 Flagship Engineer — 36 Giáp total)
        # Disjoint Engineer Combo #4: horned + plate + default
        # ======================================================================
        _armor_item(
            "helm_engineer_abyssal_mech",
            "Mũ Sừng Cơ Khí Hải Long Đại Dương",
            "+46 HP, +44 MP, +9 Giáp, +11% Chí mạng, +8% Tốc đánh · Mũ chiến cơ Hải Long lam điện nạm sừng vây vàng ròng thống lĩnh chiến trường đại dương (Trọn bộ: +29% Sát thương & +2 Ô Tháp Pháo).",
            "head", "engineer_abyssal_mech",
            {"bonus_hp": 46, "bonus_mana": 44, "defense": 9, "crit_bonus": 0.11, "haste_bonus": 0.08},
            [0.36, 1.0, 0.84],
            "helm", {"helm_style": "horned", "relief": RELIEF_SCALES},
            {1: "aether_cyan", 2: "solar_gold", 3: "lime_core", 4: "starlight_blue"},
            EMI_BIOLUME_LIME, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_abyssal_mech_helm,
        ),
        _armor_item(
            "chest_engineer_abyssal_mech",
            "Chiến Giáp Cơ Khí Hải Long Đại Dương",
            "+66 HP, +54 MP, +12 Giáp, +14% Sát thương, +7% Chí mạng · Chiến giáp cơ khí vảy Hải Long hợp kim vực đen cường hóa toàn bộ hệ thống vũ khí tự động (Trọn bộ: +29% Sát thương & Giảm 7% Sát thương nhận).",
            "body", "engineer_abyssal_mech",
            {"bonus_hp": 66, "bonus_mana": 54, "defense": 12, "dmg_bonus": 0.14, "crit_bonus": 0.07},
            [0.36, 1.0, 0.84],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_SCALES},
            {1: "aether_cyan", 2: "solar_gold", 3: "lime_core", 4: "starlight_blue"},
            EMI_BIOLUME_LIME, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=13.0,
        ),
        _armor_item(
            "greaves_engineer_abyssal_mech",
            "Giáp Chân Cơ Khí Hải Long Đại Dương",
            "+40 HP, +8 Giáp, +16% Tốc chạy, +7% Tốc đánh · Giáp chân cơ giới vảy rồng biển rẽ sóng lao tới với sức đẩy áp suất tối thượng (Trọn bộ: +29% Sát thương & +18% Tốc đánh).",
            "legs", "engineer_abyssal_mech",
            {"bonus_hp": 40, "defense": 8, "move_bonus": 0.16, "haste_bonus": 0.07},
            [0.36, 1.0, 0.84],
            "greaves", {"greave_style": "default", "relief": RELIEF_SCALES},
            {1: "aether_cyan", 2: "solar_gold", 3: "lime_core", 4: "starlight_blue"},
            EMI_BIOLUME_LIME, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 05: trench_gladiator_melee (Tier 5 Melee — 36 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_trench_gladiator_melee",
            "Mũ Đấu Sĩ Vực Sâu Càng Cua",
            "+46 HP, +9 Giáp, +10% Sát thương, +7% Tốc đánh · Mũ đấu sĩ đồng xanh viền mào san hô đỏ lửa khơi dậy cơn thịnh nộ đáy vực (Trọn bộ: +24% Sát thương Cận Chiến & +4 HP Hút máu).",
            "head", "trench_gladiator_melee",
            {"bonus_hp": 46, "defense": 9, "dmg_bonus": 0.10, "haste_bonus": 0.07},
            [1.0, 0.56, 0.36],
            "helm", {"helm_style": "horned", "relief": RELIEF_CHITIN},
            {1: "verdigris", 2: "hamster_coral", 3: "flame_core", 4: "copper"},
            EMI_THERMAL_VENT, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_trench_gladiator_helm,
        ),
        _armor_item(
            "chest_trench_gladiator_melee",
            "Trọng Giáp Đấu Sĩ Vực Sâu",
            "+66 HP, +12 Giáp, +12% Sát thương, +2 HP Hút máu · Đại giáp vỏ giáp xác đáy vực nung nóng bên mạch dung nham biển sâu (Trọn bộ: +24% Sát thương & +4 HP Hút máu).",
            "body", "trench_gladiator_melee",
            {"bonus_hp": 66, "defense": 12, "dmg_bonus": 0.12, "lifesteal": 2},
            [1.0, 0.56, 0.36],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_CHITIN},
            {1: "verdigris", 2: "hamster_coral", 3: "flame_core", 4: "copper"},
            EMI_THERMAL_VENT, held_style="heavy", icon_yaw_deg=-14.0, icon_pitch_deg=10.0,
        ),
        _armor_item(
            "greaves_trench_gladiator_melee",
            "Ủng Giáp Đấu Sĩ Vực Sâu",
            "+38 HP, +8 Giáp, +14% Tốc chạy, +7% Sát thương · Ủng giáp tấm đồng xanh nghiền nát san hô đá ngầm trong từng bước xung phong (Trọn bộ: +24% Sát thương & +15% Tốc đánh).",
            "legs", "trench_gladiator_melee",
            {"bonus_hp": 38, "defense": 8, "move_bonus": 0.14, "dmg_bonus": 0.07},
            [1.0, 0.56, 0.36],
            "greaves", {"greave_style": "plate", "relief": RELIEF_CHITIN},
            {1: "verdigris", 2: "hamster_coral", 3: "flame_core", 4: "copper"},
            EMI_THERMAL_VENT, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 06: harpoon_hunter_ranger (Tier 4-5 Ranger — 31 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_harpoon_hunter_ranger",
            "Mũ Kính Thợ Săn Lao Móc",
            "+34 HP, +8 Giáp, +11% Chí mạng, +8% Sát thương · Mũ trùm xanh bão biển tích hợp kính ngắm hổ phách khóa mục tiêu xuyên màn nước đục (Trọn bộ: +25% Sát thương Tầm Xa & +18% Chí mạng).",
            "head", "harpoon_hunter_ranger",
            {"bonus_hp": 34, "defense": 8, "crit_bonus": 0.11, "dmg_bonus": 0.08},
            [0.54, 0.84, 1.0],
            "helm", {"helm_style": "goggles", "relief": RELIEF_CHITIN},
            {1: "hachiware_blue", 2: "parchment", 3: "gold_core", 4: "leather_warm"},
            EMI_HARPOON_AMBER, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_harpoon_hunter_helm,
        ),
        _armor_item(
            "chest_harpoon_hunter_ranger",
            "Áo Choàng Thợ Săn Lao Móc",
            "+48 HP, +10 Giáp, +12% Sát thương, +9% Chí mạng · Áo choàng da thủy quái viền xương cá voi giữ thăng bằng hoàn hảo khi bắn lao móc (Trọn bộ: +25% Sát thương & +16% Tốc chạy).",
            "body", "harpoon_hunter_ranger",
            {"bonus_hp": 48, "defense": 10, "dmg_bonus": 0.12, "crit_bonus": 0.09},
            [0.54, 0.84, 1.0],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_CHITIN},
            {1: "hachiware_blue", 2: "parchment", 3: "gold_core", 4: "leather_warm"},
            EMI_HARPOON_AMBER, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
        ),
        _armor_item(
            "greaves_harpoon_hunter_ranger",
            "Ủng Lướt Thợ Săn Lao Móc",
            "+30 HP, +7 Giáp, +17% Tốc chạy, +7% Chí mạng · Ủng săn biển gắn vây giữ thăng bằng trên boong tàu giữa tâm bão tố (Trọn bộ: +25% Sát thương & +18% Chí mạng).",
            "legs", "harpoon_hunter_ranger",
            {"bonus_hp": 30, "defense": 7, "move_bonus": 0.17, "crit_bonus": 0.07},
            [0.54, 0.84, 1.0],
            "greaves", {"greave_style": "stride", "relief": RELIEF_CHITIN},
            {1: "hachiware_blue", 2: "parchment", 3: "gold_core", 4: "leather_warm"},
            EMI_HARPOON_AMBER, held_style="carry", icon_yaw_deg=-26.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 07: coral_oracle_mage (Tier 4-5 Mage — 29 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_coral_oracle_mage",
            "Vương Miện Tiên Tri San Hô",
            "+34 HP, +72 MP, +7 Giáp, -12% Hao Mana · Vương miện san hô sừng hươu nâng viên ngọc trai xanh lam hội tụ pháp lực đại dương (Trọn bộ: +28% Sát thương Phép & +14.5 MP/s).",
            "head", "coral_oracle_mage",
            {"bonus_hp": 34, "bonus_mana": 72, "defense": 7, "mana_discount": 0.12},
            [1.0, 0.54, 0.62],
            "helm", {"helm_style": "crown", "relief": RELIEF_BROCADE},
            {1: "hamster_coral", 2: "paladin_ivory", 3: "cyan_core", 4: "rose_gold"},
            EMI_ABYSS_CYAN, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_coral_oracle_diadem,
        ),
        _armor_item(
            "chest_coral_oracle_mage",
            "Pháp Bào Tiên Tri San Hô",
            "+48 HP, +92 MP, +10 Giáp, +14% Sát thương, +7.6 MP/s · Pháp bào san hô đỏ viền ngọc trai trắng dẫn truyền làn sóng ma pháp vô tận (Trọn bộ: +28% Sát thương & -21% Hao Mana).",
            "body", "coral_oracle_mage",
            {"bonus_hp": 48, "bonus_mana": 92, "defense": 10, "dmg_bonus": 0.14, "mp_regen": 7.6},
            [1.0, 0.54, 0.62],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_BROCADE},
            {1: "hamster_coral", 2: "paladin_ivory", 3: "cyan_core", 4: "rose_gold"},
            EMI_ABYSS_CYAN, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_coral_oracle_mage",
            "Giáp Chân Tiên Tri San Hô",
            "+30 HP, +60 MP, +6 Giáp, +15% Tốc chạy, -10% Hao Mana · Giáp chân thêu hoa văn rạn san hô luân chuyển dòng chảy ma lực không ngơi nghỉ (Trọn bộ: +28% Sát thương & +14.5 MP/s).",
            "legs", "coral_oracle_mage",
            {"bonus_hp": 30, "bonus_mana": 60, "defense": 6, "move_bonus": 0.15, "mana_discount": 0.10},
            [1.0, 0.54, 0.62],
            "greaves", {"greave_style": "stride", "relief": RELIEF_BROCADE},
            {1: "hamster_coral", 2: "paladin_ivory", 3: "cyan_core", 4: "rose_gold"},
            EMI_ABYSS_CYAN, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
        ),

        # ======================================================================
        # SET 08: kraken_tamer_summoner (Tier 4-5 Summoner — 32 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_kraken_tamer_summoner",
            "Mũ Xúc Tu Ngự Thú Bạch Tuộc",
            "+34 HP, +58 MP, +8 Giáp, +1 Ô Linh Thú, +11% Sát thương · Mũ tím hoàng gia gắn cặp xúc tu lục lam và con mắt vực thẳm điều khiển bầy thủy quái (Trọn bộ: +27% Sát thương & +2 Ô Linh Thú).",
            "head", "kraken_tamer_summoner",
            {"bonus_hp": 34, "bonus_mana": 58, "defense": 8, "summon_slots": 1, "dmg_bonus": 0.11},
            [0.86, 0.44, 1.0],
            "helm", {"helm_style": "horned", "relief": RELIEF_GEL_CAUSTIC},
            {1: "aether_violet", 2: "soul_teal", 3: "magenta_core", 4: "eggplant_purple"},
            EMI_KRAKEN_VIOLET, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_kraken_tamer_helm,
        ),
        _armor_item(
            "chest_kraken_tamer_summoner",
            "Giáp Tâm Mực Ngự Thú Bạch Tuộc",
            "+50 HP, +76 MP, +11 Giáp, +2 Ô Linh Thú, +14% Sát thương · Thân giáp chứa lõi quang cầu vực đen mở rộng khế ước triệu hồi đại quân bạch tuộc (Trọn bộ: +2 Ô Linh Thú & +12.5 MP/s).",
            "body", "kraken_tamer_summoner",
            {"bonus_hp": 50, "bonus_mana": 76, "defense": 11, "summon_slots": 2, "dmg_bonus": 0.14},
            [0.86, 0.44, 1.0],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_GEL_CAUSTIC},
            {1: "aether_violet", 2: "soul_teal", 3: "magenta_core", 4: "eggplant_purple"},
            EMI_KRAKEN_VIOLET, held_style="heavy", icon_yaw_deg=14.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_kraken_tamer_summoner",
            "Giáp Chân Ngự Thú Bạch Tuộc",
            "+30 HP, +52 MP, +7 Giáp, +1 Ô Linh Thú, +15% Tốc chạy · Giáp chân thủy lực đồng bộ hóa bước tiến cùng xúc tu khổng lồ đáy vực (Trọn bộ: +27% Sát thương & +2 Ô Linh Thú).",
            "legs", "kraken_tamer_summoner",
            {"bonus_hp": 30, "bonus_mana": 52, "defense": 7, "summon_slots": 1, "move_bonus": 0.15},
            [0.86, 0.44, 1.0],
            "greaves", {"greave_style": "servo", "relief": RELIEF_GEL_CAUSTIC},
            {1: "aether_violet", 2: "soul_teal", 3: "magenta_core", 4: "eggplant_purple"},
            EMI_KRAKEN_VIOLET, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),

        # ======================================================================
        # SET 09: abyss_fin_rogue (Tier 4-5 Rogue — 29 Giáp, wired dash_cdr: 0.24)
        # ======================================================================
        _armor_item(
            "helm_abyss_fin_rogue",
            "Mũ Trùm Vây Cá Sát Thủ Vực Thẳm",
            "+32 HP, +7 Giáp, +12% Chí mạng, -15% Hồi lướt · Mũ trùm ngọc bích vây băng gắn đèn dụ cá vực sâu dẫn lối nhát đâm chí tử (Trọn bộ: +26% Sát thương Ám Sát & -24% Hồi lướt).",
            "head", "abyss_fin_rogue",
            {"bonus_hp": 32, "defense": 7, "crit_bonus": 0.12, "dash_cdr": 0.15},
            [0.44, 1.0, 0.72],
            "helm", {"helm_style": "hood", "relief": RELIEF_SCALES},
            {1: "jade", 2: "glass_ice", 3: "lime_core", 4: "soul_teal"},
            EMI_BIOLUME_LIME, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_abyss_fin_cowl,
        ),
        _armor_item(
            "chest_abyss_fin_rogue",
            "Giáp Vảy Cá Sát Thủ Vực Thẳm",
            "+44 HP, +10 Giáp, +12% Sát thương, +10% Chí mạng · Chiến giáp vảy cá mập ngọc bích cắt nước êm ru không để lại một vệt sóng (Trọn bộ: +26% Sát thương & +19% Tốc chạy).",
            "body", "abyss_fin_rogue",
            {"bonus_hp": 44, "defense": 10, "dmg_bonus": 0.12, "crit_bonus": 0.10},
            [0.44, 1.0, 0.72],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_SCALES},
            {1: "jade", 2: "glass_ice", 3: "lime_core", 4: "soul_teal"},
            EMI_BIOLUME_LIME, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),
        _armor_item(
            "greaves_abyss_fin_rogue",
            "Ủng Vây Lướt Bóng Vực Thẳm",
            "+28 HP, +6 Giáp, +20% Tốc chạy, -17% Hồi lướt · Ủng gắn vây thủy tinh băng xé toạc dòng nước lao tới chớp nhoáng (Trọn bộ: +26% Sát thương & -24% Hồi lướt).",
            "legs", "abyss_fin_rogue",
            {"bonus_hp": 28, "defense": 6, "move_bonus": 0.20, "dash_cdr": 0.17},
            [0.44, 1.0, 0.72],
            "greaves", {"greave_style": "stride", "relief": RELIEF_SCALES},
            {1: "jade", 2: "glass_ice", 3: "lime_core", 4: "soul_teal"},
            EMI_BIOLUME_LIME, held_style="carry", icon_yaw_deg=28.0, icon_pitch_deg=13.0,
        ),

        # ======================================================================
        # SET 10: leviathan_trident_paladin (Tier 5 Tank Cap — 39 Giáp, 0.16 DR)
        # ======================================================================
        _armor_item(
            "helm_leviathan_trident_paladin",
            "Mũ Thánh Giáp Đinh Ba Hải Thần",
            "+52 HP, +11 Giáp, +3.0 HP/s · Mũ thánh giáp bạch ngọc đội mào đinh ba vàng ròng hiên ngang trấn giữ đại dương (Trọn bộ: +7 Giáp, Giảm 10% Sát thương nhận & Phản đòn 50%).",
            "head", "leviathan_trident_paladin",
            {"bonus_hp": 52, "defense": 11, "hp_regen": 3.0},
            [0.64, 0.94, 1.0],
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_ABYSS_CYAN, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=10.0,
            build_fn=_sculpt_leviathan_trident_helm,
        ),
        _armor_item(
            "chest_leviathan_trident_paladin",
            "Đại Giáp Thánh Kỵ Sĩ Đinh Ba",
            "+76 HP, +13 Giáp, Phản đòn 26%, Giảm 6% Sát thương nhận · Đại giáp tấm xà cừ viền vàng ròng sừng sững như pháo đài san hô bất diệt (Trọn bộ: +7 Giáp & +4.8 HP/s).",
            "body", "leviathan_trident_paladin",
            {"bonus_hp": 76, "defense": 13, "thorns_pct": 0.26, "dmg_reduction": 0.06},
            [0.64, 0.94, 1.0],
            "chestplate", {"reactor": False, "chest_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_ABYSS_CYAN, held_style="heavy", icon_yaw_deg=16.0, icon_pitch_deg=11.0,
        ),
        _armor_item(
            "greaves_leviathan_trident_paladin",
            "Ủng Giáp Thánh Kỵ Sĩ Đinh Ba",
            "+48 HP, +8 Giáp, +12% Tốc chạy, Phản đòn 20% · Ủng giáp pháo đài bạch ngọc đứng vững trước ngàn đợt sóng thần cuồng nộ (Trọn bộ: +7 Giáp & Phản đòn 50%).",
            "legs", "leviathan_trident_paladin",
            {"bonus_hp": 48, "defense": 8, "move_bonus": 0.12, "thorns_pct": 0.20},
            [0.64, 0.94, 1.0],
            "greaves", {"greave_style": "plate", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_ABYSS_CYAN, held_style="heavy", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
        ),

        # ======================================================================
        # SET 11: siren_chorus_bard (Tier 4-5 Bard — 27 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_siren_chorus_bard",
            "Vương Miện Vỏ Sò Mỹ Nhân Ngư",
            "+30 HP, +46 MP, +7 Giáp, +10% Tốc đánh · Vương miện vỏ sò hồng ánh xà cừ khuếch đại khúc ca mê hoặc biển sâu (Trọn bộ: +23% Sát thương, +18% Tốc đánh & +17% Tốc chạy).",
            "head", "siren_chorus_bard",
            {"bonus_hp": 30, "bonus_mana": 46, "defense": 7, "haste_bonus": 0.10},
            [1.0, 0.74, 0.90],
            "helm", {"helm_style": "crown", "relief": RELIEF_HARLEQUIN},
            {1: "chiikawa_pink", 2: "glass_ice", 3: "cyan_core", 4: "unicorn_pastel"},
            EMI_SIREN_AQUA, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_siren_shell_tiara,
        ),
        _armor_item(
            "chest_siren_chorus_bard",
            "Lễ Phục Hợp Xướng Mỹ Nhân Ngư",
            "+42 HP, +64 MP, +9 Giáp, +11% Sát thương, +10% Tốc đánh · Lễ phục dệt tơ bọt biển lấp lánh hồi sinh sinh lực cho cả đoàn thám hiểm (Trọn bộ: +4.6 HP/s & +8.5 MP/s).",
            "body", "siren_chorus_bard",
            {"bonus_hp": 42, "bonus_mana": 64, "defense": 9, "dmg_bonus": 0.11, "haste_bonus": 0.10},
            [1.0, 0.74, 0.90],
            "chestplate", {"reactor": False, "chest_style": "cloak", "relief": RELIEF_HARLEQUIN},
            {1: "chiikawa_pink", 2: "glass_ice", 3: "cyan_core", 4: "unicorn_pastel"},
            EMI_SIREN_AQUA, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_siren_chorus_bard",
            "Ủng Vũ Điệu Bọt Biển Mỹ Nhân Ngư",
            "+28 HP, +42 MP, +6 Giáp, +16% Tốc chạy, +9% Tốc đánh · Ủng vũ điệu lướt nhẹ trên ngọn sóng hòa nhịp cùng bản hợp xướng đại dương (Trọn bộ: +23% Sát thương & +18% Tốc đánh).",
            "legs", "siren_chorus_bard",
            {"bonus_hp": 28, "bonus_mana": 42, "defense": 6, "move_bonus": 0.16, "haste_bonus": 0.09},
            [1.0, 0.74, 0.90],
            "greaves", {"greave_style": "stride", "relief": RELIEF_HARLEQUIN},
            {1: "chiikawa_pink", 2: "glass_ice", 3: "cyan_core", 4: "unicorn_pastel"},
            EMI_SIREN_AQUA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=16.0,
        ),

        # ======================================================================
        # SET 12: maelstrom_chrono (Tier 5 Chronomancer — 33 Giáp total)
        # ======================================================================
        _armor_item(
            "helm_maelstrom_chrono",
            "Mũ Tinh Bàn Vòng Xoáy Đại Dương",
            "+38 HP, +64 MP, +8 Giáp, +10% Tốc đánh, -11% Hao Mana · Mũ thời không xanh tinh tú gắn hai vòng xoáy thủy triều đảo ngược dòng thời gian (Trọn bộ: +26% Sát thương & +19% Tốc đánh).",
            "head", "maelstrom_chrono",
            {"bonus_hp": 38, "bonus_mana": 64, "defense": 8, "haste_bonus": 0.10, "mana_discount": 0.11},
            [0.64, 0.72, 1.0],
            "helm", {"helm_style": "crown", "relief": RELIEF_FLUTED_ARMOR},
            {1: "starlight_blue", 2: "gold", 3: "void_core", 4: "glass_ice"},
            EMI_MAELSTROM_VOID, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_maelstrom_chrono_helm,
        ),
        _armor_item(
            "chest_maelstrom_chrono",
            "Chiến Giáp Vòng Xoáy Thời Không",
            "+54 HP, +82 MP, +11 Giáp, +13% Sát thương, +7.2 MP/s · Chiến giáp gắn lõi xoáy thủy triều ngưng đọng mọi đòn tấn công trong tích tắc (Trọn bộ: +26% Sát thương & -22% Hồi lướt).",
            "body", "maelstrom_chrono",
            {"bonus_hp": 54, "bonus_mana": 82, "defense": 11, "dmg_bonus": 0.13, "mp_regen": 7.2},
            [0.64, 0.72, 1.0],
            "chestplate", {"reactor": True, "chest_style": "reactor", "relief": RELIEF_FLUTED_ARMOR},
            {1: "starlight_blue", 2: "gold", 3: "void_core", 4: "glass_ice"},
            EMI_MAELSTROM_VOID, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
        ),
        _armor_item(
            "greaves_maelstrom_chrono",
            "Giáp Chân Thủy Triều Thời Không",
            "+34 HP, +50 MP, +7 Giáp, +16% Tốc chạy, -14% Hồi lướt · Giáp chân thủy lực dịch chuyển tức thời dọc theo dòng xoáy thời gian đại dương (Trọn bộ: +19% Tốc đánh & -19% Hao Mana).",
            "legs", "maelstrom_chrono",
            {"bonus_hp": 34, "bonus_mana": 50, "defense": 7, "move_bonus": 0.16, "dash_cdr": 0.14},
            [0.64, 0.72, 1.0],
            "greaves", {"greave_style": "servo", "relief": RELIEF_FLUTED_ARMOR},
            {1: "starlight_blue", 2: "gold", 3: "void_core", 4: "glass_ice"},
            EMI_MAELSTROM_VOID, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
        ),

        # ======================================================================
        # 15 ENGINEER DEEP-SEA ACCESSORIES & HYDRO-JETPACKS (#37 .. #51)
        # Strict turret_slots cap: EXACTLY 3 accessories (+1 each):
        #   acc_bathysphere_command_seal (+1), acc_sonar_echo_goggles (+1),
        #   acc_nautilus_pressure_belt (+1).
        # Hydro-Thruster Jetpacks (2):
        #   acc_hydro_turbine_jetpack (Bậc 2), acc_abyssal_leviathan_jetpack (Bậc 3).
        # ======================================================================
        _acc_item(
            "acc_bathysphere_command_seal",
            "Ấn Chỉ Huy Tàu Lặn Áp Suất",
            "Phụ kiện Kỹ Sư (Biểu tượng): +1 Ô Tháp Pháo, +19% Sát thương & +11% Tốc đánh từ ấn cửa sập đồng thau kết nối hệ thống hỏa lực đáy biển!",
            {"turret_slots": 1, "dmg_bonus": 0.19, "haste_bonus": 0.11},
            [0.36, 0.92, 1.0],
            "emblem_ring", {"form": "medallion"},
            {1: "brass", 2: "copper", 3: "cyan_core", 4: "bronze"},
            EMI_ABYSS_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_bathysphere_seal,
        ),
        _acc_item(
            "acc_sonar_echo_goggles",
            "Kính Sóng Âm Định Vị Vực Thẳm",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +15% Sát thương & +13% Chí mạng nhờ kính định vị thủy âm phát hiện mọi kẻ địch ẩn náu!",
            {"turret_slots": 1, "dmg_bonus": 0.15, "crit_bonus": 0.13},
            [0.32, 0.98, 0.96],
            "emblem_ring", {"form": "monocle"},
            {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_SONAR_PULSE, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_sonar_goggles,
        ),
        _acc_item(
            "acc_nautilus_pressure_belt",
            "Đai Van Áp Suất Ốc Anh Vũ",
            "Phụ kiện Kỹ Sư: +1 Ô Tháp Pháo, +17% Tốc đánh & +14% Sát thương khi van xoắn ốc anh vũ bơm xung thủy lực cho dàn pháo!",
            {"turret_slots": 1, "haste_bonus": 0.17, "dmg_bonus": 0.14},
            [1.0, 0.88, 0.62],
            "emblem_ring", {"form": "medallion"},
            {1: "usagi_cream", 2: "rose_gold", 3: "gold_core", 4: "verdigris"},
            EMI_NAUTILUS_PEARL, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_nautilus_pressure_belt,
        ),
        _acc_item(
            "acc_hydro_turbine_jetpack",
            "Ba Lô Phản Lực Thủy Lực Vực Sâu",
            "Phụ kiện Bay Kỹ Sư (Bậc 2): Động cơ phản lực nén thủy áp kép, Nhảy Đôi, +27% Tốc chạy, +12% Tốc đánh & +6 Giáp!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.27, "haste_bonus": 0.12, "defense": 6},
            [0.32, 0.96, 1.0],
            "wings", {"jetpack": True, "relief": RELIEF_FLUTED_ARMOR},
            {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "copper"},
            EMI_SONAR_PULSE, held_style="heavy", icon_yaw_deg=-24.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_hydro_turbine_jetpack,
        ),
        _acc_item(
            "acc_abyssal_leviathan_jetpack",
            "Động Cơ Phản Lực Hải Long Vực Đen",
            "Phụ kiện Bay Kỹ Sư (Bậc 3 Tế Đàn Cổ): Động cơ phản lực Hải Long tối thượng gắn cánh lướt thủy động, Nhảy Đôi, +34% Tốc chạy, +14% Tốc đánh & +14% Sát thương!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.34, "haste_bonus": 0.14, "dmg_bonus": 0.14},
            [0.36, 1.0, 0.84],
            "wings", {"jetpack": True, "relief": RELIEF_SCALES},
            {1: "aether_cyan", 2: "solar_gold", 3: "lime_core", 4: "starlight_blue"},
            EMI_BIOLUME_LIME, held_style="heavy", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_abyssal_leviathan_jetpack,
        ),
        _acc_item(
            "acc_deepsea_periscope_monocle",
            "Kính Tiềm Vọng Biển Đen",
            "Phụ kiện Kỹ Sư: +19% Chí mạng, +14% Sát thương & +9% Tốc đánh nhờ kính tiềm vọng lăng kính đồng thau đo chuẩn cự ly đáy biển!",
            {"crit_bonus": 0.19, "dmg_bonus": 0.14, "haste_bonus": 0.09},
            [1.0, 0.86, 0.38],
            "emblem_ring", {"form": "monocle"},
            {1: "brass", 2: "verdigris", 3: "gold_core", 4: "bronze"},
            EMI_HARPOON_AMBER, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_deepsea_periscope_monocle,
        ),
        _acc_item(
            "acc_hydro_ballast_pack",
            "Bình Cân Bằng Áp Lực Thủy Năng",
            "Phụ kiện Kỹ Sư: +75 MP tối đa, +9.5 MP/s Hồi Mana, -20% Hao Mana & +9% Tốc đánh chuyển hóa áp suất nước biển thành năng lượng!",
            {"bonus_mana": 75, "mp_regen": 9.5, "mana_discount": 0.20, "haste_bonus": 0.09},
            [0.38, 0.86, 1.0],
            "emblem_ring", {"form": "medallion"},
            {1: "gel_blue", 2: "copper", 3: "cyan_core", 4: "chrono_navy"},
            EMI_ABYSS_CYAN, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_hydro_ballast_pack,
        ),
        _acc_item(
            "acc_abyssal_claw_gauntlet",
            "Găng Kìm Khoan Đáy Vực",
            "Phụ kiện Kỹ Sư: +46% Sức đào khoáng sản, +15% Tốc đánh, +11% Tốc chạy & +9% Chí mạng phá tan quặng trầm tích đáy biển!",
            {"mine_bonus": 0.46, "haste_bonus": 0.15, "move_bonus": 0.11, "crit_bonus": 0.09},
            [1.0, 0.62, 0.30],
            "emblem_ring", {"form": "medallion"},
            {1: "copper", 2: "brass", 3: "flame_core", 4: "granite_slate"},
            EMI_THERMAL_VENT, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_abyssal_claw_gauntlet,
        ),
        _acc_item(
            "acc_magnetic_hull_boots",
            "Ủng Hút Thân Tàu Nam Châm",
            "Phụ kiện Kỹ Sư: +24% Tốc chạy, -21% Hồi lướt, +32% Sức đào khoáng sản & +7 Giáp bám chặt vỏ tàu lặn giữa dòng hải lưu!",
            {"move_bonus": 0.24, "dash_cdr": 0.21, "mine_bonus": 0.32, "defense": 7},
            [0.48, 0.88, 1.0],
            "emblem_ring", {"form": "boot"},
            {1: "iron", 2: "copper", 3: "cyan_core", 4: "dark_steel"},
            EMI_ABYSS_CYAN, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=15.0,
            build_fn=_sculpt_magnetic_hull_boots,
        ),
        _acc_item(
            "acc_cavitation_jet_fins",
            "Chân Vịt Phản Lực Tạo Bọt",
            "Phụ kiện Kỹ Sư: +27% Tốc chạy, Mở khóa Nhảy Đôi nhờ luồng phản lực bọt khí siêu áp, -22% Hồi lướt & +6 Giáp!",
            {"move_bonus": 0.27, "double_jump": 1, "dash_cdr": 0.22, "defense": 6},
            [0.40, 1.0, 0.78],
            "emblem_ring", {"form": "boot"},
            {1: "aether_cyan", 2: "gold", 3: "lime_core", 4: "chrono_navy"},
            EMI_BIOLUME_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_cavitation_jet_fins,
        ),
        _acc_item(
            "acc_porthole_pressure_buckler",
            "Khiên Cửa Sổ Tàu Lặn Xung Kích",
            "Phụ kiện Kỹ Sư: +9 Giáp, -24% Hồi lướt, Giảm 5% Sát thương nhận & húc văng kẻ địch gây 56 Sát thương áp suất!",
            {"defense": 9, "dash_bash": 56, "dash_cdr": 0.24, "dmg_reduction": 0.05},
            [0.36, 0.92, 1.0],
            "shield_acc", {"shape": "buckler", "relief": RELIEF_FLUTED_ARMOR},
            {1: "brass", 2: "verdigris", 3: "cyan_core", 4: "copper"},
            EMI_ABYSS_CYAN, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_porthole_buckler,
        ),
        _acc_item(
            "acc_bulkhead_hull_aegis",
            "Đại Khiên Vách Ngăn Thép Chịu Áp",
            "Phụ kiện Phòng Thủ Kỹ Sư: +11 Giáp, +65 HP, Giảm 8% Sát thương nhận & Phản đòn 32% chấn động thép chịu áp!",
            {"defense": 11, "bonus_hp": 65, "dmg_reduction": 0.08, "thorns_pct": 0.32},
            [1.0, 0.76, 0.36],
            "shield_acc", {"shape": "aegis", "relief": RELIEF_FLUTED_ARMOR},
            {1: "granite_slate", 2: "solar_gold", 3: "flame_core", 4: "dark_steel"},
            EMI_THERMAL_VENT, held_style="heavy", icon_yaw_deg=20.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_bulkhead_hull_aegis,
        ),
        _acc_item(
            "acc_coral_scrubber_pauldron",
            "Giáp Vai Lọc Khí San Hô",
            "Phụ kiện Kỹ Sư: +9 Giáp, +70 HP, hồi +4.0 HP/s & Giảm 6% Sát thương nhận nhờ tầng san hô sống tự thanh lọc dưỡng khí!",
            {"defense": 9, "bonus_hp": 70, "hp_regen": 4.0, "dmg_reduction": 0.06},
            [1.0, 0.56, 0.64],
            "shield_acc", {"shape": "heater"},
            {1: "verdigris", 2: "hamster_coral", 3: "cyan_core", 4: "bronze"},
            EMI_ABYSS_CYAN, held_style="heavy", icon_yaw_deg=-18.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_coral_scrubber_pauldron,
        ),
        _acc_item(
            "acc_thermal_vent_vambrace",
            "Vòng Tay Hấp Thụ Mạch Nóng Đáy Biển",
            "Phụ kiện Kỹ Sư: +16% Sát thương, +3 HP Hút máu, +13% Tốc đánh & hồi +2.6 HP/s thu nhiệt lượng từ mạch phun đáy đại dương!",
            {"dmg_bonus": 0.16, "lifesteal": 3, "haste_bonus": 0.13, "hp_regen": 2.6},
            [1.0, 0.56, 0.28],
            "emblem_ring", {"form": "medallion"},
            {1: "terracotta_brick", 2: "brass", 3: "flame_core", 4: "bronze"},
            EMI_THERMAL_VENT, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_thermal_vent_vambrace,
        ),
        _acc_item(
            "acc_nautilus_gyro_signet",
            "Nhẫn Con Quay Ốc Anh Vũ",
            "Phụ kiện Kỹ Sư: +17% Tốc đánh, +8.0 MP/s Hồi Mana, hồi +3.0 HP/s & -15% Hao Mana điều hòa nhịp xoay con quay hồi chuyển đáy biển!",
            {"haste_bonus": 0.17, "mp_regen": 8.0, "hp_regen": 3.0, "mana_discount": 0.15},
            [1.0, 0.88, 0.62],
            "emblem_ring", {"form": "ring"},
            {1: "rose_gold", 2: "usagi_cream", 3: "gold_core", 4: "chrono_teal"},
            EMI_NAUTILUS_PEARL, held_style="carry", icon_yaw_deg=-24.0, icon_pitch_deg=16.0, icon_tilt_deg=-10.0,
            build_fn=_sculpt_nautilus_gyro_signet,
        ),

        # ======================================================================
        # 15 MULTI-CLASS ABYSSAL / OCEAN / KRAKEN ACCESSORIES & WINGS (#52 .. #66)
        # Covers ALL 10 non-Engineer classes (melee, ranger, mage, summoner,
        # rogue, paladin, bard, alchemist, reaper, chronomancer)
        # + 3 Deep-Sea Utility/Ward/Auto-Mana + 2x Manta/Coral Wings (Bậc 2 & 3)
        # ======================================================================
        _acc_item(
            "acc_abyssal_crab_crest",
            "Huy Hiệu Càng Cua Vực Thẳm",
            "Phụ kiện Chiến Binh: +19% Sát thương, +3 HP Hút máu cận chiến, +12% Tốc đánh & +7 Giáp từ cặp càng cua khổng lồ đáy vực!",
            {"dmg_bonus": 0.19, "lifesteal": 3, "haste_bonus": 0.12, "defense": 7},
            [1.0, 0.56, 0.36],
            "emblem_ring", {"form": "medallion"},
            {1: "hamster_coral", 2: "verdigris", 3: "flame_core", 4: "mahogany"},
            EMI_THERMAL_VENT, held_style="carry", icon_yaw_deg=18.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_abyssal_crab_crest,
        ),
        _acc_item(
            "acc_harpoon_barbed_sight",
            "Kính Ngắm Lao Móc Săn Cá Voi",
            "Phụ kiện Xạ Thủ: +20% Chí mạng, +16% Sát thương tầm xa & +12% Tốc chạy dẫn chuẩn mũi lao móc xuyên qua sóng lớn!",
            {"crit_bonus": 0.20, "dmg_bonus": 0.16, "move_bonus": 0.12},
            [0.54, 0.84, 1.0],
            "emblem_ring", {"form": "monocle"},
            {1: "hachiware_blue", 2: "brass", 3: "gold_core", 4: "parchment"},
            EMI_HARPOON_AMBER, held_style="carry", icon_yaw_deg=-34.0, icon_pitch_deg=11.0, icon_tilt_deg=10.0,
            build_fn=_sculpt_harpoon_sight,
        ),
        _acc_item(
            "acc_coral_pearl_signet",
            "Nhẫn Ngọc Trai San Hô Đỏ",
            "Phụ kiện Pháp Sư: +75 MP tối đa, -21% Hao Mana, +9.5 MP/s Hồi Mana & +14% Sát thương phép biển sâu từ viên ngọc san hô cổ!",
            {"bonus_mana": 75, "mana_discount": 0.21, "mp_regen": 9.5, "dmg_bonus": 0.14},
            [1.0, 0.54, 0.62],
            "emblem_ring", {"form": "ring"},
            {1: "hamster_coral", 2: "paladin_ivory", 3: "cyan_core", 4: "rose_gold"},
            EMI_ABYSS_CYAN, held_style="carry", icon_yaw_deg=20.0, icon_pitch_deg=12.0, icon_tilt_deg=8.0,
            build_fn=_sculpt_coral_pearl_signet,
        ),
        _acc_item(
            "acc_kraken_tentacle_clasp",
            "Khóa Áo Xúc Tu Bạch Tuộc Đen",
            "Phụ kiện Triệu Hồi Sư: +2 Ô Linh Thú, +18% Sát thương triệu hồi & +7.5 MP/s Hồi Mana gọi dậy đàn xúc tu vực đen!",
            {"summon_slots": 2, "dmg_bonus": 0.18, "mp_regen": 7.5},
            [0.86, 0.44, 1.0],
            "emblem_ring", {"form": "medallion"},
            {1: "aether_violet", 2: "soul_teal", 3: "magenta_core", 4: "eggplant_purple"},
            EMI_KRAKEN_VIOLET, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_kraken_tentacle_clasp,
        ),
        _acc_item(
            "acc_angler_lure_compass",
            "La Bàn Đèn Lồng Cá Vực Sâu",
            "Phụ kiện Sát Thủ: +18% Chí mạng, -28% Hồi lướt & +18% Tốc chạy dẫn dụ con mồi vào cái bẫy chết người trong đêm đen đại dương!",
            {"crit_bonus": 0.18, "dash_cdr": 0.28, "move_bonus": 0.18},
            [0.44, 1.0, 0.72],
            "emblem_ring", {"form": "watch"},
            {1: "jade", 2: "glass_ice", 3: "lime_core", 4: "soul_teal"},
            EMI_BIOLUME_LIME, held_style="carry", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_angler_lure_compass,
        ),
        _acc_item(
            "acc_leviathan_scale_kite",
            "Khiên Vảy Hải Thần Đinh Ba",
            "Phụ kiện Thánh Kỵ Sĩ: +11 Giáp, +65 HP, Phản đòn 40% & Giảm 8% Sát thương nhận dưới dấu ấn Đinh Ba Hải Thần!",
            {"defense": 11, "bonus_hp": 65, "thorns_pct": 0.40, "dmg_reduction": 0.08},
            [0.64, 0.94, 1.0],
            "shield_acc", {"shape": "kite", "relief": RELIEF_FLUTED_ARMOR},
            {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_ABYSS_CYAN, held_style="heavy", icon_yaw_deg=-16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_leviathan_trident_shield,
        ),
        _acc_item(
            "acc_siren_conch_necklace",
            "Vòng Cổ Ốc Tù Và Mỹ Nhân Ngư",
            "Phụ kiện Nhạc Sư: +19% Tốc đánh, +16% Sát thương, +15% Tốc chạy & hồi +3.2 HP/s ngân vang thanh âm đại dương bất tận!",
            {"haste_bonus": 0.19, "dmg_bonus": 0.16, "move_bonus": 0.15, "hp_regen": 3.2},
            [1.0, 0.74, 0.90],
            "emblem_ring", {"form": "medallion"},
            {1: "chiikawa_pink", 2: "glass_ice", 3: "cyan_core", 4: "unicorn_pastel"},
            EMI_SIREN_AQUA, held_style="carry", icon_yaw_deg=16.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_siren_conch_necklace,
        ),
        _acc_item(
            "acc_brine_alembic_sash",
            "Đai Bình Tinh Lọc Nước Muối Biển Sâu",
            "Phụ kiện Giả Kim Sư: +44% Hiệu lực Bình Thuốc, hồi +4.4 HP/s, +15% Sát thương & +10% Tốc đánh cô đặc tinh chất tảo phát quang!",
            {"potion_boost": 0.44, "hp_regen": 4.4, "dmg_bonus": 0.15, "haste_bonus": 0.10},
            [0.44, 1.0, 0.76],
            "emblem_ring", {"form": "medallion"},
            {1: "soul_teal", 2: "copper", 3: "lime_core", 4: "alchemist_olive"},
            EMI_BIOLUME_LIME, held_style="carry", icon_yaw_deg=-18.0, icon_pitch_deg=13.0,
            build_fn=_sculpt_brine_alembic_sash,
        ),
        _acc_item(
            "acc_drowned_anchor_signet",
            "Nhẫn Mỏ Neo Linh Hồn Đáy Biển",
            "Phụ kiện Tử Thần: +19% Sát thương, +15% Chí mạng, +3 HP Hút máu & +11% Tốc đánh kéo chìm linh hồn kẻ địch xuống đáy vực tối!",
            {"dmg_bonus": 0.19, "crit_bonus": 0.15, "lifesteal": 3, "haste_bonus": 0.11},
            [0.46, 0.94, 1.0],
            "emblem_ring", {"form": "ring"},
            {1: "ivory_bone", 2: "chrono_teal", 3: "cyan_core", 4: "abyssal_slate"},
            EMI_SONAR_PULSE, held_style="carry", icon_yaw_deg=-20.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_drowned_anchor_signet,
        ),
        _acc_item(
            "acc_maelstrom_tide_astrolabe",
            "Tinh Bàn Thủy Triều Vòng Xoáy",
            "Phụ kiện Thời Không: +18% Tốc đánh, -18% Hao Mana, -25% Hồi lướt & +60 MP tối đa bẻ cong quy luật lên xuống của thủy triều thời gian!",
            {"haste_bonus": 0.18, "mana_discount": 0.18, "dash_cdr": 0.25, "bonus_mana": 60},
            [0.44, 0.92, 1.0],
            "emblem_ring", {"form": "watch"},
            {1: "starlight_blue", 2: "gold", 3: "cyan_core", 4: "glass_ice"},
            EMI_ABYSS_CYAN, held_style="carry", icon_yaw_deg=-16.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_maelstrom_astrolabe,
        ),
        _acc_item(
            "acc_riptide_fin_greaves",
            "Ủng Vây Dòng Chảy Xiết",
            "Phụ kiện Cơ Động: +25% Tốc chạy, -26% Hồi lướt, +6 Giáp & húc văng kẻ địch gây 46 Sát thương xoáy nước!",
            {"move_bonus": 0.25, "dash_cdr": 0.26, "dash_bash": 46, "defense": 6},
            [0.36, 0.88, 1.0],
            "emblem_ring", {"form": "boot"},
            {1: "gel_blue", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
            EMI_ABYSS_CYAN, held_style="carry", icon_yaw_deg=24.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_riptide_fin_boot,
        ),
        _acc_item(
            "acc_giant_clam_bulwark",
            "Khiên Vỏ Sò Khổng Lồ Ngọc Trai",
            "Phụ kiện Hộ Vệ: +10 Giáp, +55 HP, Phản đòn 36% & hồi +3.6 HP/s nhờ lớp vỏ sò khổng lồ bao bọc viên ngọc trai hoàng kim!",
            {"defense": 10, "bonus_hp": 55, "thorns_pct": 0.36, "hp_regen": 3.6},
            [1.0, 0.90, 0.56],
            "shield_acc", {"shape": "heater", "relief": RELIEF_FLUTED_ARMOR},
            {1: "usagi_cream", 2: "bronze", 3: "gold_core", 4: "hamster_coral"},
            EMI_NAUTILUS_PEARL, held_style="heavy", icon_yaw_deg=18.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_giant_clam_bulwark,
        ),
        _acc_item(
            "acc_abyssal_pearl_chalice",
            "Chén Ngọc Trai Hấp Thụ Thủy Lực",
            "Phụ kiện Pháp Lực: +75 MP tối đa, -20% Hao Mana, +8.0 MP/s Hồi Mana & Tự động uống Bình Mana khi cạn MP!",
            {"bonus_mana": 75, "auto_mana": 1, "mana_discount": 0.20, "mp_regen": 8.0},
            [0.56, 0.94, 1.0],
            "emblem_ring", {"form": "medallion"},
            {1: "glass_ice", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
            EMI_SIREN_AQUA, held_style="carry", icon_yaw_deg=-22.0, icon_pitch_deg=11.0,
            build_fn=_sculpt_abyssal_pearl_chalice,
        ),
        _acc_item(
            "acc_bioluminescent_manta_wings",
            "Đôi Cánh Cá Đuối Huỳnh Quang",
            "Phụ kiện Bay Đa Hệ (Bậc 2): Đôi cánh cá đuối đại dương phát quang sải rộng thanh thoát, Nhảy Đôi, +28% Tốc chạy, +14% Chí mạng & -18% Hồi lướt!",
            {"wing_tier": 2, "double_jump": 1, "move_bonus": 0.28, "crit_bonus": 0.14, "dash_cdr": 0.18},
            [0.42, 0.92, 1.0],
            "wings", {"jetpack": False},
            {1: "soul_teal", 2: "aether_violet", 3: "cyan_core", 4: "chrono_navy"},
            EMI_ABYSS_CYAN, held_style="heavy", icon_yaw_deg=-22.0, icon_pitch_deg=12.0,
            build_fn=_sculpt_bioluminescent_manta_wings,
        ),
        _acc_item(
            "acc_abyssal_coral_seraph_wings",
            "Đôi Cánh San Hô Vực Đen Huyền Thoại",
            "Phụ kiện Bay Đa Hệ (Bậc 3 Tế Đàn Cổ): Đôi cánh san hô đỏ khảm vàng ròng và ngọc lam uy nghi, Nhảy Đôi, +34% Tốc chạy, +15% Sát thương, +14% Chí mạng & -21% Hồi lướt!",
            {"wing_tier": 3, "double_jump": 1, "move_bonus": 0.34, "dmg_bonus": 0.15, "crit_bonus": 0.14, "dash_cdr": 0.21},
            [1.0, 0.62, 0.70],
            "wings", {"jetpack": False},
            {1: "hamster_coral", 2: "solar_gold", 3: "cyan_core", 4: "paladin_ivory"},
            EMI_SIREN_AQUA, held_style="heavy", icon_yaw_deg=22.0, icon_pitch_deg=14.0,
            build_fn=_sculpt_abyssal_coral_wings,
        ),
    ]

    # ==========================================================================
    # 66 UNIQUE CRAFTING RECIPES (1-TO-1 WITH ALL 66 ITEMS · 66 UNIQUE ING DICTS)
    # Allowed ingredients ONLY: existing GameData items + 8 Batch 06 Part C materials
    #   (mat_abyssal_ingot, mat_pressure_hull_plate, mat_sonar_crystal,
    #    mat_hydro_turbine, mat_coral_capacitor, mat_deepsea_lens,
    #    mat_nautilus_servo, mat_bathysphere_circuit)
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # Set 01: engineer_bathysphere
        _recipe("helm_engineer_bathysphere", "station_furnace", {"mat_abyssal_ingot": 4, "mat_pressure_hull_plate": 3, "mat_deepsea_lens": 2}),
        _recipe("chest_engineer_bathysphere", "station_furnace", {"mat_abyssal_ingot": 6, "mat_pressure_hull_plate": 5, "mat_hydro_turbine": 2}),
        _recipe("greaves_engineer_bathysphere", "station_furnace", {"mat_abyssal_ingot": 5, "mat_pressure_hull_plate": 4, "mat_nautilus_servo": 2}),

        # Set 02: engineer_sonar_diver
        _recipe("helm_engineer_sonar_diver", "station_workbench", {"mat_sonar_crystal": 4, "mat_deepsea_lens": 2, "mat_abyssal_ingot": 4, "mat_optic_crystal": 2}),
        _recipe("chest_engineer_sonar_diver", "station_workbench", {"mat_sonar_crystal": 6, "mat_hydro_turbine": 3, "mat_abyssal_ingot": 5}),
        _recipe("greaves_engineer_sonar_diver", "station_workbench", {"mat_sonar_crystal": 4, "mat_hydro_turbine": 2, "mat_nautilus_servo": 2}),

        # Set 03: engineer_nautilus_exo
        _recipe("helm_engineer_nautilus_exo", "station_altar", {"mat_nautilus_servo": 3, "mat_bathysphere_circuit": 2, "mat_coral_capacitor": 3}),
        _recipe("chest_engineer_nautilus_exo", "station_altar", {"mat_nautilus_servo": 4, "mat_bathysphere_circuit": 3, "mat_pressure_hull_plate": 5}),
        _recipe("greaves_engineer_nautilus_exo", "station_altar", {"mat_nautilus_servo": 4, "mat_bathysphere_circuit": 2, "mat_hydro_turbine": 3}),

        # Set 04: engineer_abyssal_mech
        _recipe("helm_engineer_abyssal_mech", "station_altar", {"mat_bathysphere_circuit": 3, "mat_abyssal_ingot": 5, "mat_sonar_crystal": 4}),
        _recipe("chest_engineer_abyssal_mech", "station_altar", {"mat_bathysphere_circuit": 5, "mat_pressure_hull_plate": 6, "mat_hydro_turbine": 4}),
        _recipe("greaves_engineer_abyssal_mech", "station_altar", {"mat_bathysphere_circuit": 4, "mat_nautilus_servo": 4, "mat_abyssal_ingot": 5}),

        # Set 05: trench_gladiator_melee
        _recipe("helm_trench_gladiator_melee", "station_furnace", {"mat_pressure_hull_plate": 5, "mat_abyssal_ingot": 4, "item_bar_copper": 6}),
        _recipe("chest_trench_gladiator_melee", "station_furnace", {"mat_pressure_hull_plate": 7, "mat_abyssal_ingot": 6, "mat_coral_capacitor": 3}),
        _recipe("greaves_trench_gladiator_melee", "station_furnace", {"mat_pressure_hull_plate": 5, "mat_abyssal_ingot": 5, "item_bar_iron": 6}),

        # Set 06: harpoon_hunter_ranger
        _recipe("helm_harpoon_hunter_ranger", "station_workbench", {"mat_deepsea_lens": 3, "mat_abyssal_ingot": 4, "item_lens": 2}),
        _recipe("chest_harpoon_hunter_ranger", "station_workbench", {"mat_pressure_hull_plate": 4, "mat_deepsea_lens": 3, "mat_hydro_turbine": 2}),
        _recipe("greaves_harpoon_hunter_ranger", "station_workbench", {"mat_nautilus_servo": 2, "mat_hydro_turbine": 3, "item_bar_iron": 5}),

        # Set 07: coral_oracle_mage
        _recipe("helm_coral_oracle_mage", "station_altar", {"mat_coral_capacitor": 4, "mat_sonar_crystal": 3, "item_bar_aether": 4}),
        _recipe("chest_coral_oracle_mage", "station_altar", {"mat_coral_capacitor": 6, "mat_bathysphere_circuit": 3, "item_bar_aether": 5}),
        _recipe("greaves_coral_oracle_mage", "station_altar", {"mat_coral_capacitor": 4, "mat_sonar_crystal": 2, "item_crystal_aether": 4}),

        # Set 08: kraken_tamer_summoner
        _recipe("helm_kraken_tamer_summoner", "station_altar", {"mat_sonar_crystal": 4, "mat_coral_capacitor": 3, "item_crystal_aether": 5, "item_soul_ectoplasm": 4}),
        _recipe("chest_kraken_tamer_summoner", "station_altar", {"mat_sonar_crystal": 5, "mat_bathysphere_circuit": 4, "mat_coral_capacitor": 4}),
        _recipe("greaves_kraken_tamer_summoner", "station_altar", {"mat_sonar_crystal": 4, "mat_nautilus_servo": 3, "mat_coral_capacitor": 3}),

        # Set 09: abyss_fin_rogue
        _recipe("helm_abyss_fin_rogue", "station_workbench", {"mat_deepsea_lens": 3, "mat_sonar_crystal": 3, "mat_nautilus_servo": 1}),
        _recipe("chest_abyss_fin_rogue", "station_altar", {"mat_sonar_crystal": 5, "mat_pressure_hull_plate": 4, "mat_bathysphere_circuit": 2}),
        _recipe("greaves_abyss_fin_rogue", "station_workbench", {"mat_sonar_crystal": 4, "mat_hydro_turbine": 3, "mat_deepsea_lens": 2}),

        # Set 10: leviathan_trident_paladin
        _recipe("helm_leviathan_trident_paladin", "station_altar", {"mat_pressure_hull_plate": 5, "mat_coral_capacitor": 4, "item_shard_solar": 3}),
        _recipe("chest_leviathan_trident_paladin", "station_altar", {"mat_pressure_hull_plate": 7, "mat_coral_capacitor": 5, "item_shard_solar": 4, "mat_brass_ingot": 4}),
        _recipe("greaves_leviathan_trident_paladin", "station_altar", {"mat_pressure_hull_plate": 5, "mat_abyssal_ingot": 6, "item_shard_solar": 3}),

        # Set 11: siren_chorus_bard
        _recipe("helm_siren_chorus_bard", "station_workbench", {"mat_coral_capacitor": 3, "mat_sonar_crystal": 3, "item_essence_nature": 3}),
        _recipe("chest_siren_chorus_bard", "station_workbench", {"mat_coral_capacitor": 5, "mat_sonar_crystal": 4, "item_essence_nature": 4, "item_gel": 8}),
        _recipe("greaves_siren_chorus_bard", "station_workbench", {"mat_coral_capacitor": 4, "mat_nautilus_servo": 2, "item_essence_nature": 3}),

        # Set 12: maelstrom_chrono
        _recipe("helm_maelstrom_chrono", "station_altar", {"mat_bathysphere_circuit": 3, "mat_sonar_crystal": 4, "item_gear_chrono": 2}),
        _recipe("chest_maelstrom_chrono", "station_altar", {"mat_bathysphere_circuit": 4, "mat_hydro_turbine": 4, "item_gear_chrono": 3}),
        _recipe("greaves_maelstrom_chrono", "station_altar", {"mat_nautilus_servo": 3, "mat_hydro_turbine": 3, "item_gear_chrono": 2}),

        # 15 Engineer Deep-Sea Accessories & Hydro-Jetpacks
        _recipe("acc_bathysphere_command_seal", "station_workbench", {"mat_abyssal_ingot": 5, "mat_pressure_hull_plate": 3, "mat_bathysphere_circuit": 2}),
        _recipe("acc_sonar_echo_goggles", "station_altar", {"mat_sonar_crystal": 4, "mat_deepsea_lens": 3, "mat_bathysphere_circuit": 2}),
        _recipe("acc_nautilus_pressure_belt", "station_altar", {"mat_nautilus_servo": 3, "mat_coral_capacitor": 4, "mat_bathysphere_circuit": 3, "mat_pressure_gauge": 2}),
        _recipe("acc_hydro_turbine_jetpack", "station_furnace", {"mat_hydro_turbine": 5, "mat_pressure_hull_plate": 4, "mat_abyssal_ingot": 5, "mat_steam_valve": 3}),
        _recipe("acc_abyssal_leviathan_jetpack", "station_altar", {"mat_hydro_turbine": 6, "mat_bathysphere_circuit": 5, "mat_nautilus_servo": 4, "item_shard_solar": 4}),
        _recipe("acc_deepsea_periscope_monocle", "station_workbench", {"mat_deepsea_lens": 4, "mat_abyssal_ingot": 3, "mat_brass_ingot": 4}),
        _recipe("acc_hydro_ballast_pack", "station_furnace", {"mat_hydro_turbine": 4, "mat_coral_capacitor": 4, "mat_copper_piping": 4}),
        _recipe("acc_abyssal_claw_gauntlet", "station_furnace", {"mat_pressure_hull_plate": 5, "mat_nautilus_servo": 3, "mat_abyssal_ingot": 4, "mat_brass_gear": 4}),
        _recipe("acc_magnetic_hull_boots", "station_furnace", {"mat_pressure_hull_plate": 4, "mat_abyssal_ingot": 5, "item_bar_iron": 7, "mat_copper_piping": 4}),
        _recipe("acc_cavitation_jet_fins", "station_workbench", {"mat_hydro_turbine": 4, "mat_nautilus_servo": 3, "mat_sonar_crystal": 3, "mat_turbine_blade": 3}),
        _recipe("acc_porthole_pressure_buckler", "station_furnace", {"mat_pressure_hull_plate": 5, "mat_deepsea_lens": 3, "mat_brass_ingot": 5}),
        _recipe("acc_bulkhead_hull_aegis", "station_altar", {"mat_pressure_hull_plate": 6, "mat_abyssal_ingot": 5, "mat_boiler_plate": 4}),
        _recipe("acc_coral_scrubber_pauldron", "station_workbench", {"mat_coral_capacitor": 5, "mat_pressure_hull_plate": 4, "mat_copper_piping": 3}),
        _recipe("acc_thermal_vent_vambrace", "station_furnace", {"mat_abyssal_ingot": 5, "mat_hydro_turbine": 3, "item_core_crimson": 3}),
        _recipe("acc_nautilus_gyro_signet", "station_workbench", {"mat_nautilus_servo": 3, "mat_coral_capacitor": 3, "mat_sonar_crystal": 3}),

        # 15 Multi-Class Abyssal / Ocean / Kraken Accessories & Wings
        _recipe("acc_abyssal_crab_crest", "station_furnace", {"mat_pressure_hull_plate": 5, "mat_coral_capacitor": 3, "item_bar_copper": 5}),
        _recipe("acc_harpoon_barbed_sight", "station_workbench", {"mat_deepsea_lens": 4, "mat_nautilus_servo": 2, "item_lens": 3}),
        _recipe("acc_coral_pearl_signet", "station_altar", {"mat_coral_capacitor": 5, "mat_bathysphere_circuit": 3, "item_bar_aether": 4, "mat_prism_lens": 2}),
        _recipe("acc_kraken_tentacle_clasp", "station_altar", {"mat_sonar_crystal": 5, "mat_bathysphere_circuit": 3, "item_crystal_aether": 5}),
        _recipe("acc_angler_lure_compass", "station_workbench", {"mat_deepsea_lens": 3, "mat_sonar_crystal": 4, "item_gear_chrono": 1}),
        _recipe("acc_leviathan_scale_kite", "station_altar", {"mat_pressure_hull_plate": 6, "mat_coral_capacitor": 5, "item_shard_solar": 3, "item_bar_copper": 6}),
        _recipe("acc_siren_conch_necklace", "station_workbench", {"mat_coral_capacitor": 4, "mat_sonar_crystal": 3, "item_crystal_aether": 3}),
        _recipe("acc_brine_alembic_sash", "station_workbench", {"mat_coral_capacitor": 4, "mat_hydro_turbine": 3, "item_gel": 10}),
        _recipe("acc_drowned_anchor_signet", "station_altar", {"mat_abyssal_ingot": 4, "mat_bathysphere_circuit": 2, "item_soul_ectoplasm": 6}),
        _recipe("acc_maelstrom_tide_astrolabe", "station_altar", {"mat_sonar_crystal": 4, "mat_bathysphere_circuit": 3, "item_gear_chrono": 3, "mat_clockwork_spring": 3}),
        _recipe("acc_riptide_fin_greaves", "station_furnace", {"mat_abyssal_ingot": 5, "mat_hydro_turbine": 4, "mat_nautilus_servo": 2}),
        _recipe("acc_giant_clam_bulwark", "station_furnace", {"mat_pressure_hull_plate": 5, "mat_coral_capacitor": 4, "item_stone": 16}),
        _recipe("acc_abyssal_pearl_chalice", "station_altar", {"mat_coral_capacitor": 5, "mat_deepsea_lens": 3, "item_crystal_aether": 4}),
        _recipe("acc_bioluminescent_manta_wings", "station_furnace", {"mat_sonar_crystal": 5, "mat_hydro_turbine": 4, "mat_coral_capacitor": 4}),
        _recipe("acc_abyssal_coral_seraph_wings", "station_altar", {"mat_coral_capacitor": 6, "mat_bathysphere_circuit": 4, "mat_pressure_hull_plate": 5, "item_shard_solar": 4}),
    ]

    return {
        "items": items,
        "recipes": recipes,
        "armor_sets": armor_sets,
    }
