"""Batch 06 — Part A: Kỹ Sư Tàu Lặn Thẳm Sâu & Đại Dương Vực Đen — Weapons & Tools (70 Items + 70 Recipes).

Tier 4-5 Hardmode | Theme: Abyssal Bathysphere Engineering, Deep-Sea Sonar, Bioluminescent Coral & Kraken Trench Tech.

Breakdown (EXACTLY 70 unique items + 70 unique crafting recipes):
  - 42 Engineer Weapons & Tools:
      * engineer_turret  x7 (Harpoon depth-turrets, sonar pulse sentries, hydro-jet gatlings, depth-charge mortars, coral-beam pylons | dmg 74..98)
      * engineer_railgun x7 (Abyssal harpoon railguns, bathysphere sonar rifles, hydro-pressure lances, trench sniper cannons | 246.2..368.0 DPS)
      * engineer_drone   x6 (Mini-submarine drones, jellyfish shock orbs, sonar buoys, nautilus interceptors, manta strikers, angler-lure sentinels | dmg 70..94)
      * engineer_tesla   x6 (Electric-eel arc projectors, abyssal hydro-coils, bioluminescent storm emitters | 244.4..369.0 DPS)
      * engineer_wrench  x6 (Diving-bell spanners, hydro-valve wheels, pressure-hull ratchets, nautilus claws, bulkhead keys, sonar forks | ALL 6 distinct | 243.8..366.7 DPS)
      * engineer_mine    x6 (Naval depth-charges, sonar proximity mines, coral shrapnel buoys, jelly pods, kraken ink-blast mines | 245.8..367.3 DPS)
      * pickaxe          x4 (Mining power 225, 238, 252, 265 trench-bores & sonar cutters | combat dmg 43..52, 215.0..260.0 DPS < Melee!)
  - 28 Abyssal / Ocean / Kraken Multi-Class Weapons (All 10 other classes):
      * melee_wave x4 | ranger x4 | mage x3 | summoner (2x whip + 1x bee) x3 | rogue x3
      * paladin x3 | bard x2 | alchemist x2 | reaper x2 | chronomancer x2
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
    RELIEF_NONE,
    RELIEF_SCALES,
    RELIEF_VORONOI_BASALT,
    RELIEF_WOOD_PLANKS,
    rot_x,
    rot_y,
    rot_z,
)

# Material slot aliases for bespoke ItemSculptBuilder functions
M1, M2, M3, M4 = 1, 2, 3, 4

# High-contrast Abyssal Bathysphere / Deep-Sea Sonar / Bioluminescent Coral Selective HDR Emissives: (peak_rgb, mid_glow_rgb)
EMI_SONAR_CYAN = ((218, 255, 255), (42, 232, 252))
EMI_CORAL_PINK = ((255, 224, 238), (255, 92, 152))
EMI_ELECTRIC_EEL = ((226, 255, 224), (66, 248, 206))
EMI_ANGLER_GOLD = ((255, 250, 202), (255, 198, 48))
EMI_PEARL_ICE = ((238, 252, 255), (126, 222, 255))
EMI_KRAKEN_VIOLET = ((246, 220, 255), (178, 92, 255))
EMI_HYDRO_AZURE = ((216, 242, 255), (56, 172, 255))


# ==============================================================================
# BESPOKE 3D ABYSSAL BATHYSPHERE / SONAR / CORAL / KRAKEN SCULPT BUILDERS (31)
# ==============================================================================

def _build_harpoon_depth_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Harpoon Depth-Turret: diving-bell tripod, twin brass winch drums & barbed harpoon launcher."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.6, 1.8, math.sin(la) * 7.6), (-1.4, 9.2, 0.0), 1.75, 1.95, M4, 1)
    sc.sculpt_capsule((-1.4, 7.6, 0.0), (-1.4, 14.2, 0.0), 3.8, 3.4, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Spherical bathysphere turret housing + side brass cable winch drums
    sc.sculpt_ellipsoid((-2.0, 17.6, 0.0), (5.6, 5.2, 5.6), M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sz in (-4.8, 4.8):
        sc.sculpt_capsule((-2.6, 17.2, sz * 0.72), (-2.6, 17.2, sz * 1.12), 2.8, 2.8, M2, 4, flat_caps=True)
    # Glowing dorsal sonar dome
    sc.add_ring_torus((-2.0, 22.0, 0.0), 3.5, 0.9, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((-2.0, 23.4, 0.0), (2.8, 2.5, 2.8), M3, 6, n_sides=6)
    # Heavy harpoon guide rail + barbed glowing spearhead pointing +X
    sc.sculpt_capsule((2.2, 17.6, 0.0), (10.6, 18.4, 0.0), 2.1, 1.7, M4, 7, flat_caps=True)
    sc.add_ring_torus((7.2, 18.1, 0.0), 2.75, 0.8, M2, 8, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((9.4, 18.3, 0.0), (1.0, 0.08, 0.0), 5.2, 2.4, M3, 9, n_sides=4)
    for sy in (-1.0, 1.0):
        sc.sculpt_capsule((10.6, 18.4, 0.0), (7.6, 18.4 + sy * 3.1, 0.0), 1.05, 0.65, M2, 10)


def _build_coral_beam_pylon_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Bioluminescent Coral-Beam Pylon Turret: reef-fin stabilizers cradling a glowing pearl spire."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.40
        rpts = [(math.cos(la) * 8.8, 1.8, math.sin(la) * 7.8), (math.cos(la) * 4.8, 5.8, math.sin(la) * 4.4), (0.0, 9.2, 0.0)]
        sc.add_spline_tube(rpts, [1.8, 1.9, 2.1], [1.6, 1.7, 1.9], M4, 1, relief=RELIEF_SCALES, n_rings=10, n_sides=8)
    sc.add_beveled_box((0.0, 11.4, 0.0), (8.8, 6.4, 8.8), 1.35, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Branching coral-pink reef wings flanking central luminescent beam crystal
    for sx in (-1.0, 1.0):
        c1 = [(sx * 3.6, 12.8, 0.0), (sx * 9.0, 18.4, -0.4), (sx * 10.6, 25.0, -0.8)]
        sc.add_spline_tube(c1, [2.3, 2.0, 1.05], [1.6, 1.4, 0.75], M1, 3, relief=RELIEF_GEL_CAUSTIC, n_rings=14, n_sides=8)
        c2 = [(sx * 6.8, 16.4, 0.0), (sx * 10.4, 15.2, 0.4)]
        sc.sculpt_capsule(c2[0], c2[1], 1.35, 0.85, M1, 4)
        sc.sculpt_ellipsoid((sx * 10.6, 25.4, -0.8), (1.7, 1.7, 1.7), M3, 5)
    sc.add_ring_torus((0.0, 17.0, 0.0), 5.6, 1.15, M2, 6, rot_mat=rot_x(78.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 14.0, 0.0), (0.0, 1.0, 0.0), 12.2, 2.9, M3, 7, n_sides=6)
    sc.add_faceted_gem((0.0, 26.2, 0.0), (3.5, 3.6, 3.5), M3, 8, n_sides=8)


def _build_charybdis_kraken_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Charybdis Abyssal Laser Spire Turret: armored cupola, twin curling kraken horns & azure crystal."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.55
        sc.sculpt_capsule((math.cos(la) * 9.0, 1.8, math.sin(la) * 8.0), (0.0, 9.4, 0.0), 1.8, 2.0, M4, 1)
    sc.sculpt_ellipsoid((0.0, 13.0, 0.0), (6.4, 4.8, 6.4), M1, 2, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 13.4, 0.0), 7.0, 1.3, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Twin curling pearl-violet kraken tentacles embracing a floating glowing sonar-laser prism
    for sx in (-1.0, 1.0):
        tpts = [(sx * 5.2, 14.4, 0.0), (sx * 10.4, 19.4, 0.0), (sx * 8.2, 26.6, 0.0), (sx * 4.2, 28.4, 0.0)]
        sc.add_spline_tube(tpts, [2.3, 2.0, 1.45, 0.85], [1.8, 1.55, 1.15, 0.7], M2, 4, relief=RELIEF_SCALES, n_rings=16, n_sides=8)
        sc.sculpt_ellipsoid((sx * 8.2, 22.8, 1.4), (1.35, 1.35, 1.35), M3, 5)
    sc.add_ring_torus((0.0, 21.8, 0.0), 4.8, 1.05, M1, 6, rot_mat=rot_x(26.0) @ rot_y(18.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 21.8, 0.0), (3.8, 4.6, 3.8), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 25.4, 0.0), (0.0, 1.0, 0.0), 5.4, 2.0, M3, 8, n_sides=6)


def _build_abyssal_harpoon_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Abyssal Harpoon Railgun: under-slung brass winch drum, pressurized twin rails & barbed glowing harpoon."""
    sc.add_beveled_box((-2.4, 4.2, 0.0), (5.8, 7.8, 3.3), 0.85, M4, 1, rot_mat=rot_z(13.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (8.4, 9.6, 4.8), 1.15, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Under-barrel diving winch drum + glowing tension core
    sc.sculpt_capsule((-5.4, 18.0, -2.6), (-5.4, 18.0, 2.6), 3.1, 3.1, M2, 4, flat_caps=True)
    sc.sculpt_ellipsoid((-5.4, 18.0, 3.0), (2.0, 2.0, 1.4), M3, 5)
    # Parallel harpoon accelerator rails + thick glowing cyan lance shaft + barbed harpoon tip
    for sx in (-2.8, 2.8):
        sc.add_beveled_box((sx, 23.6, 0.0), (1.9, 13.8, 2.5), 0.5, M2, 6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 31.6, 0.0), 1.65, 1.35, M3, 7)
    sc.add_crystal_prism((0.0, 30.6, 0.0), (0.0, 1.0, 0.0), 6.2, 2.6, M3, 8, n_sides=4)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 1.4, 32.0, 0.0), (sx * 4.4, 28.4, 0.0), 1.1, 0.7, M2, 9)


def _build_coral_pulse_gauss_rifle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Bioluminescent Coral Pulse Gauss Rifle: organic curved reef rails, pearl core & glowing coral fins."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.8, 7.8, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (8.8, 9.4, 5.0), 1.15, M1, 3, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((0.0, 13.0, 3.0), (2.9, 3.1, 1.9), M3, 4, n_sides=6)
    for sx in (-1.0, 1.0):
        cpts = [(sx * 3.4, 16.4, 0.0), (sx * 4.8, 24.0, 0.0), (sx * 2.6, 32.0, 0.0)]
        sc.add_spline_tube(cpts, [2.05, 1.85, 1.15], [1.6, 1.45, 0.9], M2, 5, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 33.4, 0.0), 1.8, 1.35, M3, 6)
    for fi in range(3):
        fy = 18.8 + fi * 4.0
        sc.add_crystal_prism((4.6, fy, 0.0), (0.92, 0.38, 0.0), 3.8, 1.35, M1 if fi != 1 else M3, 7, n_sides=4)


def _build_charybdis_abyss_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Charybdis Abyssal Cannon-Lance: sweeping bathysphere pressure shrouds, porthole & aqua lance."""
    sc.add_beveled_box((-2.2, 4.4, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.8, 0.0), (-8.2, 4.0, 0.0), 1.85, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.8, 9.4, 5.0), 1.15, M1, 3, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 12.8, 2.8), 3.1, 0.85, M2, 4, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 12.8, 3.2), (2.6, 2.8, 1.7), M3, 5, n_sides=8)
    for sx in (-1.0, 1.0):
        pts = [(sx * 3.4, 15.6, 0.0), (sx * 6.5, 22.8, 0.0), (sx * 3.6, 31.8, 0.0)]
        sc.add_spline_tube(pts, [2.2, 2.4, 1.05], [1.6, 1.7, 0.8], M2, 6, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 33.2, 0.0), 1.7, 1.3, M3, 7)
    sc.add_ring_torus((0.0, 23.6, 0.0), 5.6, 1.15, M1, 8, rot_mat=rot_x(80.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 31.6, 0.0), (0.0, 1.0, 0.0), 6.2, 2.5, M3, 9, n_sides=6)


def _build_mini_submarine_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Mini-Submarine Bathysphere Drone: brass cigar hull, conning tower periscope, glowing porthole & propeller."""
    # Horizontal bathysphere hull oriented along X with 3/4 readability
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (10.4, 5.6, 5.8), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 13.8, 0.0), 5.9, 1.15, M2, 2, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    # Front glowing bathysphere dome viewport (+X nose) + side porthole
    sc.sculpt_ellipsoid((9.2, 13.8, 0.0), (2.6, 3.6, 3.6), M3, 3)
    sc.add_ring_torus((7.4, 13.8, 0.0), 4.0, 0.95, M2, 4, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.5, 14.0, 5.6), (2.7, 2.7, 1.5), M3, 5, n_sides=8)
    # Conning tower + curved sonar periscope mast
    sc.add_beveled_box((-1.0, 20.4, 0.0), (6.0, 4.4, 4.0), 0.9, M2, 6)
    sc.sculpt_capsule((-0.8, 22.4, 0.0), (-0.8, 26.8, 0.0), 1.2, 1.0, M4, 7)
    sc.sculpt_capsule((-0.8, 26.8, 0.0), (2.6, 26.8, 0.0), 1.05, 1.25, M3, 8)
    # Rear shrouded hydro-propeller + lateral diving planes
    sc.add_ring_torus((-10.6, 13.8, 0.0), 3.8, 0.95, M4, 9, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((-10.6, 13.8, 0.0), (1.4, 3.4, 1.4), M2, 10)
    for sz in (-5.6, 5.6):
        sc.add_beveled_box((-1.2, 12.2, sz), (4.6, 1.6, 3.4), 0.4, M2, 11)


def _build_jellyfish_shock_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Bioluminescent Jellyfish Shock Drone: domed bell umbrella, glowing inner core & 4 curling electric tentacles."""
    # Translucent scalloped umbrella dome + glowing bell rim
    sc.sculpt_ellipsoid((0.0, 19.6, 0.0), (9.4, 6.2, 9.4), M1, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_ring_torus((0.0, 16.6, 0.0), 9.0, 1.55, M2, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.add_faceted_gem((0.0, 19.8, 0.0), (4.6, 4.2, 4.6), M3, 3, n_sides=8)
    sc.add_faceted_gem((0.0, 20.6, 6.2), (3.2, 2.8, 2.2), M3, 4, n_sides=6)
    # Four undulating shock tentacle conduits hanging beneath the bell
    for ti in range(4):
        ang = ti * math.tau / 4.0 + 0.45
        cx, cz = math.cos(ang), math.sin(ang)
        tpts = [
            (cx * 5.2, 16.0, cz * 5.2),
            (cx * 6.8, 11.4, cz * 6.8),
            (cx * 4.0, 6.6, cz * 4.0),
            (cx * 5.6, 2.6, cz * 5.6),
        ]
        sc.add_spline_tube(tpts, [1.55, 1.35, 1.15, 0.75], [1.45, 1.25, 1.05, 0.7], M3 if ti % 2 == 0 else M2, 5 + ti, n_rings=14, n_sides=6)
        sc.sculpt_ellipsoid(tpts[-1], (1.35, 1.35, 1.35), M3, 9)


def _build_manta_hydro_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Manta-Ray Hydro-Striker Drone: wide diamond wings, glowing sonar eyes & twin torpedo pods."""
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (5.8, 5.4, 6.4), M1, 1, relief=RELIEF_SCALES)
    sc.add_faceted_gem((0.0, 15.2, 5.8), (3.6, 3.2, 2.3), M3, 2, n_sides=8)
    # Swept diamond manta hydro-wings + trailing whip-tail stabilizer
    for sx in (-1.0, 1.0):
        w1 = [(sx * 3.8, 16.2, 0.0), (sx * 10.2, 20.2, -0.8), (sx * 13.0, 16.6, -1.6)]
        sc.add_spline_tube(w1, [2.6, 2.2, 0.95], [1.65, 1.4, 0.65], M2, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
        w2 = [(sx * 4.0, 13.0, 0.0), (sx * 9.8, 12.6, -0.6), (sx * 12.4, 15.8, -1.4)]
        sc.add_spline_tube(w2, [2.1, 1.75, 0.85], [1.4, 1.15, 0.6], M1, 4, n_rings=10, n_sides=8)
        # Under-wing twin hydro-torpedo emitters
        sc.sculpt_capsule((sx * 6.4, 10.6, 1.0), (sx * 6.4, 15.6, 6.4), 1.5, 1.1, M4, 5)
        sc.sculpt_ellipsoid((sx * 6.4, 16.0, 6.9), (1.75, 1.75, 1.55), M3, 6)
    sc.add_crystal_prism((0.0, 10.2, -2.0), (0.0, -0.92, -0.38), 7.4, 2.1, M3, 7, n_sides=4)
    sc.add_crystal_prism((0.0, 19.6, -0.8), (0.0, 0.96, -0.25), 6.2, 2.1, M2, 8, n_sides=4)


def _build_electric_eel_arc_gun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Electric-Eel Arc Projector: twin pressurized eel-gel flasks, sinuous shock coils & volt jaws."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.2, 9.8, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (10.2, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_SCALES)
    for sx in (-5.2, 5.2):
        sc.sculpt_capsule((sx, 12.4, -3.0), (sx, 12.4, 3.0), 2.55, 2.55, M2, 3, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 12.4, 3.5), (2.0, 2.0, 1.45), M3, 4)
    sc.sculpt_capsule((0.0, 15.8, 0.0), (0.0, 25.4, 0.0), 2.15, 1.45, M2, 5)
    for ri in range(3):
        sc.add_ring_torus((0.0, 17.8 + ri * 3.0, 0.0), 5.6 - ri * 0.9, 1.05, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-1.0, 1.0):
        pts = [(sx * 4.4, 16.2, 0.0), (sx * 6.8, 24.4, 0.0), (sx * 3.8, 31.0, 0.0)]
        sc.add_spline_tube(pts, [1.6, 1.45, 0.85], [1.25, 1.15, 0.65], M2, 7, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
    sc.add_crystal_prism((0.0, 25.0, 0.0), (0.0, 1.0, 0.0), 7.8, 2.8, M3, 8, n_sides=6)


def _build_bathysphere_twin_arc_gun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Bathysphere Twin-Barrel Hydro-Arc Cannon: ribbed diving tank & twin blazing azure plasma rails."""
    sc.sculpt_capsule((-2.8, 2.4, 0.0), (-1.0, 9.6, 0.0), 2.1, 2.3, M4, 1)
    sc.sculpt_capsule((0.0, 9.0, 0.0), (0.0, 17.4, 0.0), 5.2, 4.8, M1, 2, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 13.2, 4.9), (3.1, 3.3, 2.0), M3, 3, n_sides=8)
    for sx in (-3.5, 3.5):
        sc.sculpt_capsule((sx, 16.2, 0.0), (sx, 30.8, 0.0), 2.05, 1.65, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx, 21.2, 0.0), 2.55, 0.78, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((sx, 26.6, 0.0), 2.35, 0.76, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((sx, 29.8, 0.0), (0.0, 1.0, 0.0), 4.6, 1.8, M3, 6, n_sides=4)
    sc.sculpt_capsule((-2.9, 23.8, 0.0), (2.9, 23.8, 0.0), 1.25, 1.25, M3, 7)
    sc.sculpt_capsule((-2.9, 29.4, 0.0), (2.9, 29.4, 0.0), 1.1, 1.1, M3, 8)


def _build_maelstrom_sonar_dish_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Charybdis Maelstrom Sonar-Dish Coil: golden acoustic dish, triple emitters & glowing pearl storm core."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (9.6, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 12.0, 3.4), (2.9, 2.9, 1.8), M3, 3, n_sides=8)
    sc.add_ring_torus((0.0, 19.4, 0.0), 6.9, 1.35, M2, 4, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 24.0, 0.0), 5.0, 1.05, M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0), n_seg=16, n_sides=6)
    for sx in (-6.0, 0.0, 6.0):
        sc.add_crystal_prism((sx * 0.85, 17.6, 0.0), (sx * 0.08, 0.98, 0.0), 8.0 if sx == 0 else 6.4, 1.85, M2 if sx != 0 else M3, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 28.6, 0.0), (4.5, 4.6, 4.5), M3, 7, n_sides=8)


def _build_hydro_valve_wheel_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Submarine Hydro-Valve Wheel Wrench: T-bar grip, pressure stem & 5-spoke bulkhead hatch wheel."""
    sc.sculpt_capsule((-7.2, 4.4, 0.0), (7.2, 4.4, 0.0), 1.8, 1.8, M4, 1, flat_caps=True)
    for sx in (-7.4, 7.4):
        sc.sculpt_ellipsoid((sx, 4.4, 0.0), (1.65, 2.3, 2.3), M2, 2)
    sc.add_beveled_box((0.0, 4.4, 0.0), (4.6, 4.5, 4.0), 0.75, M1, 3)
    sc.add_beveled_box((0.0, 13.6, 0.0), (4.0, 14.8, 3.6), 0.8, M1, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 7.6, 1.85), (0.0, 19.2, 1.85), 0.95, 0.95, M3, 5)
    sc.sculpt_capsule((0.0, 7.6, -1.85), (0.0, 19.2, -1.85), 0.95, 0.95, M3, 5)
    sc.add_ring_torus((0.0, 18.4, 0.0), 3.1, 0.9, M2, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_ring_torus((0.0, 24.8, 0.0), 6.9, 1.65, M2, 7, n_seg=20, n_sides=8)
    for si in range(5):
        sa = si * math.tau / 5.0 + 0.18
        sc.sculpt_capsule((0.0, 24.8, 0.0), (math.cos(sa) * 6.7, 24.8 + math.sin(sa) * 6.7, 0.0), 1.15, 1.0, M1, 8)
    sc.add_faceted_gem((0.0, 24.8, 0.0), (3.5, 3.5, 3.3), M3, 9, n_sides=8)


def _build_pressure_hull_ratchet_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Pressure-Hull Hydraulic Ratchet Wrench: external glowing hydro-piston & 8-tooth octagonal socket head."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.45, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 14.4, 0.0), (4.8, 15.0, 3.6), 0.85, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((3.5, 11.2, 0.0), (3.5, 21.4, 0.0), 1.35, 1.35, M3, 3)
    sc.add_ring_torus((0.0, 11.2, 0.0), 3.1, 0.95, M2, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_ring_torus((0.0, 25.6, 0.0), 6.1, 1.95, M1, 5, n_seg=18, n_sides=8)
    for ti in range(8):
        ta = ti * math.tau / 8.0
        sc.sculpt_capsule(
            (math.cos(ta) * 6.2, 25.6 + math.sin(ta) * 6.2, 0.0),
            (math.cos(ta) * 8.6, 25.6 + math.sin(ta) * 8.6, 0.0),
            1.35, 1.05, M2, 6, flat_caps=True,
        )
    sc.add_faceted_gem((0.0, 25.6, 0.0), (3.6, 3.6, 3.3), M3, 7, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.9, 2.2, 2.6), M2, 8)


def _build_nautilus_claw_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Nautilus Spiral Caliper Wrench: curved asymmetric shell-claw jaws cradling a glowing coral prism."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.2, 0.0), 2.35, 2.2, M4, 1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 3.3, 1.1, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 14.0, 0.0), (5.0, 11.2, 3.6), 0.9, M1, 3, relief=RELIEF_SCALES)
    sc.add_beveled_box((0.0, 19.6, 0.0), (10.6, 3.4, 3.8), 0.75, M2, 4)
    # Asymmetric curving nautilus spiral jaws
    j_left = [(-4.4, 20.6, 0.0), (-7.0, 27.0, 0.0), (-3.2, 33.2, 0.0)]
    sc.add_spline_tube(j_left, [2.2, 1.95, 0.95], [1.7, 1.5, 0.75], M1, 5, relief=RELIEF_SCALES, n_rings=14, n_sides=8)
    j_right = [(4.4, 20.6, 0.0), (6.0, 25.6, 0.0), (3.6, 30.8, 0.0)]
    sc.add_spline_tube(j_right, [2.1, 1.8, 0.9], [1.65, 1.4, 0.7], M2, 6, relief=RELIEF_SCALES, n_rings=14, n_sides=8)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 9.6, 2.7, M3, 7, n_sides=6)


def _build_sonar_tuning_fork_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Hydro-Acoustic Sonar Tuning-Fork Wrench: parallel resonant prongs, sonar ring & suspended prism."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.4, 0.0), 2.35, 2.2, M4, 1)
    sc.add_faceted_gem((0.0, 2.2, 0.0), (2.7, 2.5, 2.5), M3, 2, n_sides=6)
    sc.add_beveled_box((0.0, 14.2, 0.0), (5.0, 11.4, 3.6), 0.9, M1, 3, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 19.8, 0.0), (11.6, 3.3, 3.8), 0.75, M2, 4)
    for sx in (-4.8, 4.8):
        sc.add_beveled_box((sx, 26.8, 0.0), (2.4, 11.8, 3.0), 0.6, M1, 5)
        sc.add_ring_torus((sx, 29.8, 0.0), 2.2, 0.7, M2, 6, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    sc.add_ring_torus((0.0, 26.6, 0.0), 3.6, 0.85, M2, 7, rot_mat=rot_y(22.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 9.4, 2.6, M3, 8, n_sides=6)


def _build_naval_depth_charge_barrel_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Naval Depth-Charge Drum Mine: banded copper-brass canister, hydrostatic fins & glowing charge band."""
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 22.6, 0.0), 6.6, 6.6, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 7.4, 0.0), 7.2, 1.4, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 20.4, 0.0), 7.2, 1.4, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (7.3, 3.4, 7.3), M3, 3)
    for si in range(6):
        ang = si * math.tau / 6.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.2, 14.0, dz * 6.2), (dx, 0.16 if si % 2 == 0 else -0.16, dz), 6.2, 2.1, M2 if si % 2 == 0 else M3, 4, n_sides=4)
    sc.sculpt_capsule((0.0, 22.2, 0.0), (0.0, 25.2, 0.0), 2.9, 2.3, M4, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 26.0, 0.0), (2.9, 2.5, 2.9), M3, 6, n_sides=8)


def _build_electric_jelly_mine_pod(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Floating Electric-Jellyfish Shock Pod Mine: glowing prism core, dual gyro rings & 4 volt barbs."""
    sc.add_faceted_gem((0.0, 14.4, 0.0), (6.5, 8.6, 6.5), M3, 1, n_sides=8)
    sc.add_ring_torus((0.0, 14.4, 0.0), 9.0, 1.45, M1, 2, rot_mat=rot_x(58.0) @ rot_y(18.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.4, 0.0), 7.1, 1.15, M2, 3, rot_mat=rot_x(-42.0) @ rot_y(-24.0), n_seg=18, n_sides=6)
    for si in range(4):
        ang = si * math.tau / 4.0 + 0.55
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.4, 14.4, dz * 6.4), (dx * 0.85, 0.52 if si % 2 == 0 else -0.52, dz * 0.85), 6.0, 1.85, M2, 4, n_sides=4)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 5.2, 2.15, M1, 5, n_sides=4)


def _build_hydro_twin_trench_bore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Dual-Auger Hydro-Pressure Trench Bore: armored bathysphere body & twin spiral trench-drills."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (11.2, 7.8, 6.4), 1.35, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.8, 3.6), (2.9, 2.9, 1.8), M3, 3, n_sides=8)
    for sx in (-3.2, 3.2):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 32.6, 0.0), 2.75, 0.65, M2, 4, flat_caps=False)
        for fi in range(4):
            t = (fi + 0.4) / 4.0
            y = 17.6 + t * 12.2
            rad = 2.85 * (1.0 - t * 0.68)
            sc.add_ring_torus((sx, y, 0.0), rad, 0.8, M3 if fi % 2 == 0 else M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0 if sx > 0 else -18.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 7.8, 1.9, M3, 6, n_sides=4)


def _build_trench_anchor_claymore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Trench Anchor Claymore: curved naval anchor-fluke crossguard, mooring ring & broad 5.4w pearl blade."""
    sc.add_ring_torus((0.0, 2.2, 0.0), 2.8, 0.95, M2, 1, n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 4.4, 0.0), (0.0, 10.2, 0.0), 1.65, 1.8, M4, 2)
    # Heavy upward-sweeping naval anchor-fluke guard arms
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 10.2, 0.0), (sx * 6.8, 12.0, 0.0), (sx * 9.8, 16.4, 0.0)]
        sc.add_spline_tube(pts, [2.2, 1.95, 0.95], [1.65, 1.45, 0.75], M2, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
        sc.add_crystal_prism((sx * 9.4, 15.8, 0.0), (sx * 0.45, 0.88, 0.0), 3.4, 1.45, M3, 4, n_sides=4)
    sc.add_faceted_gem((0.0, 10.8, 2.2), (2.7, 3.0, 1.9), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 10.2, 0.0), (0.0, 36.2, 0.0), 5.4, 1.8, M1, M3, M2, part_id=6, guard_span=1.75)
    for si in range(3):
        sy = 16.6 + si * 5.2
        sc.add_crystal_prism((0.0, sy, 1.55), (0.0, 0.92, 0.36), 3.6, 1.45, M3, 7 + si, n_sides=4)


def _build_maelstrom_wave_greatsword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Charybdis Maelstrom Greatsword: sweeping twin tidal-wave crossguard, pearl halo & broad 5.6w cyan blade."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.4, 0.0), 1.65, 1.8, M4, 1)
    sc.add_faceted_gem((0.0, 1.6, 0.0), (2.7, 2.6, 2.6), M3, 2, n_sides=8)
    for sx in (-1.0, 1.0):
        w1 = [(sx * 1.4, 9.8, 0.0), (sx * 7.2, 10.6, 0.0), (sx * 10.0, 15.0, 0.0)]
        sc.add_spline_tube(w1, [2.15, 1.8, 0.9], [1.6, 1.35, 0.7], M2, 3, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 5.8, 11.2, 0.0), (sx * 8.4, 8.4, 0.0), 1.2, 0.7, M2, 4)
    sc.add_ring_torus((0.0, 10.4, 0.0), 4.3, 1.15, M2, 5, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 10.4, 2.2), (2.7, 2.9, 1.9), M3, 6, n_sides=8)
    sc.add_ornate_blade((0.0, 10.0, 0.0), (0.0, 36.6, 0.0), 5.6, 1.85, M1, M3, M2, part_id=7, guard_span=1.65)


def _build_ranger_sonar_hydro_rifle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Ranger Sonar Hydro-Rifle: carved timber stock, swept diving-fin bow limbs & glass sonar scope."""
    pts_st = [(-5.4, 2.2, 0.0), (-3.8, 7.6, 0.0), (-0.8, 12.6, 0.0)]
    sc.add_spline_tube(pts_st, [2.55, 2.15, 2.45], [1.75, 1.55, 1.75], M4, 1, relief=RELIEF_WOOD_PLANKS, n_rings=12, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (6.5, 9.6, 4.0), 1.0, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Twin curved hydro-fin stabilizer limbs (distinct Ranger hybrid profile vs Engineer railguns!)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 2.8, 18.0, 0.0), (sx * 7.8, 22.0, 0.0), (sx * 8.6, 27.2, 0.0)]
        sc.add_spline_tube(wpts, [1.85, 1.55, 0.85], [1.25, 1.05, 0.65], M2, 3, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 7.8, 26.0, 0.0), (0.0, 17.6, 0.8), 0.8, 0.8, M3, 4)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 34.0, 0.0), 1.85, 1.35, M1, 5, flat_caps=True)
    sc.add_crystal_prism((0.0, 33.0, 0.0), (0.0, 1.0, 0.0), 4.8, 1.9, M3, 6, n_sides=4)
    sc.sculpt_capsule((4.6, 11.4, 0.0), (4.6, 21.0, 0.0), 1.5, 1.7, M2, 7)
    sc.sculpt_ellipsoid((4.6, 21.6, 0.0), (1.8, 1.3, 1.8), M3, 8)


def _build_biolum_coral_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Bioluminescent Coral Staff: sculpted driftwood shaft crowned by branching reef-coral arms & pink core."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 23.0, 0.0), 1.65, 2.0, M4, 1, relief=RELIEF_BARK)
    sc.add_ring_torus((0.0, 21.6, 0.0), 3.1, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    for sx in (-1.0, 1.0):
        a1 = [(sx * 1.4, 22.8, 0.0), (sx * 6.8, 26.8, 0.0), (sx * 9.0, 33.8, 0.0)]
        sc.add_spline_tube(a1, [2.0, 1.7, 0.9], [1.6, 1.35, 0.7], M1, 3, relief=RELIEF_GEL_CAUSTIC, n_rings=14, n_sides=8)
        sc.sculpt_capsule((sx * 5.2, 26.2, 0.0), (sx * 3.8, 32.8, 0.6), 1.25, 0.7, M1, 4)
        sc.sculpt_capsule((sx * 7.6, 29.4, 0.0), (sx * 10.6, 29.2, -0.4), 1.15, 0.65, M2, 5)
        sc.sculpt_ellipsoid((sx * 9.0, 34.0, 0.0), (1.45, 1.45, 1.45), M3, 6)
    sc.add_ring_torus((0.0, 28.6, 0.0), 4.6, 1.0, M2, 7, rot_mat=rot_x(32.0) @ rot_y(20.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 28.6, 0.0), (3.7, 4.5, 3.5), M3, 8, n_sides=8)


def _build_abyssal_pearl_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Abyssal Pearl Scepter: gilded scallop-shell crozier cradling a giant luminous sea-pearl."""
    sc.sculpt_capsule((-2.2, 1.6, 0.0), (-2.2, 25.0, 0.0), 1.65, 1.95, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-2.2, 21.8, 0.0), 3.0, 1.0, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Sweeping silver-ivory shell-wave crook arching over +X to embrace the glowing pearl
    cpts = [(-2.2, 24.4, 0.0), (-1.8, 32.8, 0.0), (4.6, 34.2, 0.0), (8.2, 29.4, 0.0)]
    sc.add_spline_tube(cpts, [2.1, 1.9, 1.65, 1.15], [1.75, 1.55, 1.35, 0.95], M1, 3, relief=RELIEF_BROCADE, n_rings=16, n_sides=8)
    # Lower crescent chalice supporting the suspended sea-pearl
    bpts = [(-1.8, 22.0, 0.0), (3.2, 18.4, 0.0), (8.0, 21.2, 0.0)]
    sc.add_spline_tube(bpts, [1.85, 1.65, 1.15], [1.5, 1.35, 0.95], M2, 4, n_rings=12, n_sides=8)
    sc.add_ring_torus((4.8, 25.4, 0.0), 4.9, 1.05, M2, 5, rot_mat=rot_y(28.0) @ rot_x(24.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((4.8, 25.4, 0.0), (4.1, 4.1, 4.1), M3, 6)
    sc.add_crystal_prism((4.8, 20.6, 0.0), (0.0, -1.0, 0.0), 4.2, 1.65, M2, 7, n_sides=4)


def _build_kraken_twin_tentacle_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Twin-Tentacle Charybdis Kraken Whip: armored brass hilt & dual barbed luminous ocean lashes."""
    sc.sculpt_capsule((-4.8, 2.0, 0.0), (-3.6, 11.4, 0.0), 2.0, 2.2, M4, 1)
    sc.add_beveled_box((-3.4, 12.4, 0.0), (6.8, 3.4, 3.6), 0.75, M2, 2, relief=RELIEF_SCALES)
    sc.add_faceted_gem((-3.4, 12.4, 2.4), (2.5, 2.5, 1.8), M3, 3, n_sides=6)
    pts_hi = [(-3.4, 14.0, 0.0), (-5.2, 23.4, 0.0), (2.2, 30.8, 0.0), (10.4, 26.8, 0.0), (12.2, 18.8, 0.0)]
    sc.add_spline_tube(pts_hi, [2.25, 2.05, 1.85, 1.55, 1.0], [1.75, 1.6, 1.45, 1.2, 0.8], M1, 4, relief=RELIEF_SCALES, n_rings=22, n_sides=8)
    for idx, (pt, dv) in enumerate([
        ((-5.2, 23.4, 0.0), (-0.85, 0.52, 0.0)),
        ((2.2, 30.8, 0.0), (0.15, 0.98, 0.0)),
        ((10.4, 26.8, 0.0), (0.82, 0.56, 0.0)),
    ]):
        sc.add_crystal_prism(pt, dv, 4.5, 1.65, M3 if idx == 1 else M2, 5 + idx, n_sides=4)
    sc.add_crystal_prism((12.2, 18.8, 0.0), (0.40, -0.92, 0.0), 4.9, 1.9, M3, 8, n_sides=4)
    pts_lo = [(-1.8, 13.4, 0.6), (3.8, 20.2, 0.6), (8.6, 15.2, 0.6), (10.2, 8.2, 0.6)]
    sc.add_spline_tube(pts_lo, [1.75, 1.55, 1.35, 0.9], [1.35, 1.25, 1.1, 0.75], M2, 9, n_rings=18, n_sides=8)
    sc.add_crystal_prism((10.2, 8.2, 0.6), (0.48, -0.88, 0.0), 4.5, 1.75, M3, 10, n_sides=4)


def _build_shark_tooth_abyssal_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Shark-Tooth Abyssal Dagger: serrated ivory-shark blade with thick glowing cyan spine (EMI >= 50px!)."""
    sc.add_ring_torus((0.0, 3.4, 0.0), 2.9, 0.95, M2, 1, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 3.4, 0.0), (2.45, 2.45, 2.55), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 12.6, 0.0), 1.6, 1.75, M4, 3)
    for sx in (-1.0, 1.0):
        gpts = [(sx * 1.2, 12.6, 0.0), (sx * 5.4, 13.8, 0.0), (sx * 7.2, 16.2, 0.0)]
        sc.add_spline_tube(gpts, [1.8, 1.55, 0.85], [1.4, 1.2, 0.65], M2, 4, n_rings=10, n_sides=8)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.75, 3.05, 3.2), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 12.8, 0.0), (0.0, 32.0, 0.0), 5.3, 1.8, M1, M3, M2, part_id=6, guard_span=1.45)
    # Thick glowing bioluminescent vein along both blade faces + blazing shark-tooth tip
    for sz in (-1.42, 1.42):
        sc.sculpt_capsule((0.0, 14.8, sz), (0.0, 27.8, sz), 1.45, 0.88, M3, 7)
    sc.add_crystal_prism((0.0, 27.2, 0.0), (0.0, 1.0, 0.0), 5.8, 2.15, M3, 8, n_sides=4)


def _build_megalodon_trident_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Megalodon Bioluminescent Fang-Sai Dagger: coral side tines, glowing fuller & blazing tips (EMI >= 55px!)."""
    sc.add_ring_torus((0.0, 3.0, 0.0), 2.85, 1.0, M2, 1, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 3.0, 0.0), (2.4, 2.4, 2.5), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 12.6, 0.0), 1.6, 1.75, M4, 3)
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 12.8, 0.0), (sx * 6.6, 15.2, 0.0), (sx * 5.9, 23.8, 0.0)]
        sc.add_spline_tube(pts, [1.95, 1.7, 0.85], [1.45, 1.25, 0.65], M2, 4, relief=RELIEF_SCALES, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 5.9, 22.8, 0.0), (sx * 0.12, 1.0, 0.0), 5.0, 1.6, M3, 5, n_sides=4)
    sc.add_ornate_blade((0.0, 12.6, 0.0), (0.0, 33.4, 0.0), 5.0, 1.8, M1, M3, M2, part_id=6, guard_span=1.35)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.7, 3.0, 3.15), M3, 7, n_sides=8)
    for sz in (-1.40, 1.40):
        sc.sculpt_capsule((0.0, 15.2, sz), (0.0, 28.6, sz), 1.38, 0.82, M3, 8)
    sc.add_crystal_prism((0.0, 28.0, 0.0), (0.0, 1.0, 0.0), 5.6, 1.95, M3, 9, n_sides=4)


def _build_abyssal_trident_lance(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Abyssal Sea-King Trident Lance: conical vamplate, wave crossbar & triple ocean-spear prongs."""
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 19.6, 0.0), 1.6, 2.0, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 1.6, 0.0), (2.4, 2.0, 2.4), M2, 2)
    sc.sculpt_capsule((0.0, 12.4, 0.0), (0.0, 17.4, 0.0), 4.6, 2.2, M2, 3, flat_caps=True)
    sc.add_beveled_box((0.0, 20.6, 0.0), (11.8, 3.2, 3.6), 0.75, M2, 4, relief=RELIEF_SCALES)
    sc.add_faceted_gem((0.0, 20.6, 2.3), (2.7, 2.9, 1.8), M3, 5, n_sides=8)
    # Central colossal glowing aqua spear + twin curved gold-cyan outer trident tines
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 14.8, 2.85, M3, 6, n_sides=6)
    for sx in (-1.0, 1.0):
        tpts = [(sx * 5.2, 21.4, 0.0), (sx * 6.8, 26.8, 0.0), (sx * 4.8, 33.6, 0.0)]
        sc.add_spline_tube(tpts, [1.85, 1.6, 0.8], [1.45, 1.25, 0.65], M1, 7, relief=RELIEF_FLUTED_ARMOR, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 4.8, 32.8, 0.0), (sx * -0.10, 1.0, 0.0), 3.6, 1.35, M2, 8, n_sides=4)


def _build_coral_bastion_maul(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Winged Coral Bastion War-Maul: heavy pearl-gold bastion block, sweeping coral fins & glowing spire."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 25.0, 0.0), 1.75, 2.05, M4, 1)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.7, 2.2, 2.6), M2, 2)
    sc.add_ring_torus((0.0, 20.6, 0.0), 3.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 26.8, 0.0), (11.6, 10.6, 8.6), 1.6, M1, 4, relief=RELIEF_BROCADE)
    for sx in (-1.0, 1.0):
        pts = [(sx * 5.2, 23.6, 0.0), (sx * 9.8, 27.6, 0.0), (sx * 8.6, 33.0, 0.0)]
        sc.add_spline_tube(pts, [2.6, 2.3, 1.1], [2.15, 1.85, 0.9], M2, 5, relief=RELIEF_GEL_CAUSTIC, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 26.8, 4.8), (3.6, 4.1, 2.1), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 31.0, 0.0), (0.0, 1.0, 0.0), 6.2, 2.75, M3, 7, n_sides=6)


def _build_charybdis_coral_twin_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Double-Crescent Coral-Pearl Reaper Scythe: vivid coral-pink + pearl-silver blades (zero dark melt!)."""
    sc.sculpt_capsule((-4.8, 1.8, 0.0), (-1.8, 31.2, 0.0), 1.8, 2.1, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((-5.0, 2.0, 0.0), (2.6, 2.4, 2.4), M2, 2)
    sc.add_beveled_box((-2.2, 27.6, 0.0), (6.2, 6.2, 4.4), 1.0, M2, 3, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((-2.2, 27.6, 2.8), (3.0, 3.2, 2.0), M3, 4, n_sides=8)
    pts_hi = [(-2.0, 30.8, 0.0), (5.2, 33.8, 0.0), (12.0, 28.6, 0.0), (14.2, 19.4, 0.0)]
    sc.add_spline_tube(pts_hi, [4.2, 5.4, 3.8, 0.95], [1.8, 1.7, 1.3, 0.55], M1, 5, relief=RELIEF_SCALES, n_rings=20, n_sides=10)
    ehi = [(0.6, 28.6, 0.6), (6.4, 30.4, 0.6), (11.2, 26.2, 0.6), (13.4, 19.6, 0.6)]
    sc.add_spline_tube(ehi, [1.85, 2.15, 1.65, 0.7], [1.05, 1.05, 0.85, 0.45], M3, 6, n_rings=14, n_sides=8)
    sc.add_crystal_prism((5.6, 33.4, 0.0), (0.35, 0.92, 0.0), 4.2, 1.5, M2, 7, n_sides=4)
    pts_lo = [(-2.6, 22.8, 0.0), (3.8, 21.4, 0.0), (8.6, 16.0, 0.0), (9.8, 10.2, 0.0)]
    sc.add_spline_tube(pts_lo, [2.85, 3.45, 2.45, 0.85], [1.4, 1.35, 1.05, 0.5], M2, 8, n_rings=16, n_sides=8)
    elo = [(0.2, 20.4, 0.6), (5.0, 19.0, 0.6), (8.8, 14.6, 0.6)]
    sc.add_spline_tube(elo, [1.35, 1.45, 0.8], [0.9, 0.9, 0.5], M3, 9, n_rings=10, n_sides=6)
    sc.add_crystal_prism((-5.2, 29.2, 0.0), (-0.88, 0.46, 0.0), 5.6, 1.9, M3, 10, n_sides=4)


def _build_maelstrom_tide_astrolabe_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Charybdis Maelstrom Tide-Compass Astrolabe: nautical cardinal fins, tilted gimbal & vortex hourglass."""
    sc.add_beveled_box((0.0, 4.6, 0.0), (10.6, 2.4, 7.6), 0.65, M2, 1)
    sc.add_beveled_box((0.0, 24.6, 0.0), (10.6, 2.4, 7.6), 0.65, M2, 2)
    sc.add_crystal_prism((0.0, 14.6, 0.0), (0.0, 1.0, 0.0), 9.6, 3.3, M3, 3, n_sides=6, tip_frac=0.12, taper=1.42)
    sc.add_crystal_prism((0.0, 14.6, 0.0), (0.0, -1.0, 0.0), 9.6, 3.3, M3, 4, n_sides=6, tip_frac=0.12, taper=1.42)
    sc.add_ring_torus((0.0, 14.6, 0.0), 2.6, 1.05, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 5.4, 0.0), (sx, 23.8, 0.0), 1.15, 1.15, M4, 6)
    sc.add_ring_torus((0.0, 14.6, 0.0), 9.5, 1.35, M1, 7, rot_mat=rot_x(32.0) @ rot_y(-24.0), n_seg=22, n_sides=6)
    # 4 cardinal nautical compass points on outer gimbal
    for ci in range(4):
        ca = ci * math.tau / 4.0 + 0.35
        sc.add_crystal_prism((math.cos(ca) * 9.2, 14.6 + math.sin(ca) * 7.8, 0.0), (math.cos(ca), math.sin(ca), 0.0), 3.6, 1.35, M2, 8 + ci, n_sides=4)


def _sculpt(
    archetype: str,
    mats: dict[int, str],
    emissive_pair: tuple[tuple[int, int, int], tuple[int, int, int]],
    params: dict[str, Any],
    *,
    yaw: float,
    tilt: float,
    pitch: float = 13.0,
    spec_mats: set[int] | None = None,
    icon_fill: float = 26.0,
    held_scale: float = 1.0,
    build_fn: Callable[[ItemSculptBuilder, dict[str, int]], None] | None = None,
) -> dict[str, Any]:
    cfg: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": {3: emissive_pair},
        "spec_mats": {1, 2} if spec_mats is None else spec_mats,
        "icon_yaw_deg": float(yaw),
        "icon_tilt_deg": float(tilt),
        "icon_pitch_deg": float(pitch),
        "icon_fill": float(icon_fill),
        "held_scale": float(held_scale),
    }
    if build_fn is not None:
        cfg["build_fn"] = build_fn
    return cfg


def _rec(result: str, ing: dict[str, int], station: str = "station_workbench", count: int = 1) -> dict[str, Any]:
    return {"result": result, "count": count, "station": station, "ing": ing}


def get_pack() -> dict[str, Any]:
    items: list[dict[str, Any]] = [
        # ======================================================================
        # 1. ENGINEER TURRETS (7) — Harpoon, Sonar, Hydro-Jet, Depth-Charge & Coral-Beam (dmg 74..98)
        # ======================================================================
        {
            "id": "turret_harpoon_depth_sentry",
            "name": "Trạm Phóng Lao Vực Thẳm",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 74,
            "range": 28.0,
            "proj_speed": 37.0,
            "knockback": 6.4,
            "cooldown": 0.48,
            "mana_cost": 16,
            "glow": [0.22, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "74 Sát thương Tháp Pháo (16 MP) — Bệ ba chân tàu lặn lắp tời đồng phóng liên tiếp mũi lao áp suất xuyên giáp kẻ địch tầm 28m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "brass", 2: "aether_cyan", 3: "cyan_core", 4: "chrono_navy"},
                EMI_SONAR_CYAN,
                {},
                yaw=-24.0, tilt=4.0, pitch=14.0,
                build_fn=_build_harpoon_depth_turret,
            ),
        },
        {
            "id": "turret_sonar_pulse_sentry",
            "name": "Trụ Phát Xung Sonar Biển Sâu",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 78,
            "range": 29.0,
            "proj_speed": 40.0,
            "knockback": 6.8,
            "cooldown": 0.47,
            "mana_cost": 17,
            "glow": [0.50, 0.90, 1.0],
            "held_style": "heavy",
            "desc": "78 Sát thương Tháp Pháo (17 MP) — Cuộn cộng hưởng thủy âm phát xung Sonar áp lực cao dò tìm và đốn hạ mục tiêu ở tầm 29m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "starlight_blue"},
                EMI_PEARL_ICE,
                {"barrels": 2, "dome_r": 6.6, "barrel_style": "tesla", "relief": RELIEF_FLUTED_ARMOR},
                yaw=16.0, tilt=-5.0, pitch=15.0,
            ),
        },
        {
            "id": "turret_hydro_jet_gatling",
            "name": "Tháp Liên Thanh Phản Lực Thủy Áp",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 82,
            "range": 29.0,
            "proj_speed": 41.0,
            "knockback": 7.0,
            "cooldown": 0.46,
            "mana_cost": 18,
            "glow": [0.28, 0.98, 0.82],
            "held_style": "heavy",
            "desc": "82 Sát thương Tháp Pháo (18 MP) — Ba nòng xoay đẩy bằng Tua-Bin thủy áp xả mưa tia nước siêu thanh càn quét đám đông tầm 29m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "verdigris", 2: "brass", 3: "cyan_core", 4: "bronze"},
                EMI_ELECTRIC_EEL,
                {"barrels": 3, "dome_r": 6.5, "barrel_style": "gatling", "relief": RELIEF_SCALES},
                yaw=-18.0, tilt=-3.0, pitch=16.0,
            ),
        },
        {
            "id": "turret_depth_charge_mortar",
            "name": "Pháo Cối Bom Chìm Áp Suất",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 86,
            "range": 31.0,
            "proj_speed": 34.0,
            "knockback": 9.8,
            "cooldown": 0.45,
            "mana_cost": 19,
            "glow": [1.0, 0.82, 0.24],
            "held_style": "heavy",
            "desc": "86 Sát thương Tháp Pháo (19 MP) — Ống phóng đồng đỏ chịu áp nã loạt bom chìm hải quân tạo sóng chấn động nổ tung đội hình địch xa 31m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "copper", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
                EMI_ANGLER_GOLD,
                {"barrels": 1, "dome_r": 7.4, "barrel_style": "mortar", "relief": RELIEF_FLUTED_ARMOR},
                yaw=26.0, tilt=4.0, pitch=17.0,
            ),
        },
        {
            "id": "turret_coral_beam_pylon",
            "name": "Trụ Chùm Tia San Hô Phát Quang",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 90,
            "range": 31.0,
            "proj_speed": 43.0,
            "knockback": 7.6,
            "cooldown": 0.44,
            "mana_cost": 20,
            "glow": [1.0, 0.40, 0.64],
            "held_style": "heavy",
            "desc": "90 Sát thương Tháp Pháo (20 MP) — Đôi cánh san hô phát quang tôi tại Tế Đàn Cổ hội tụ tia năng lượng xuyên giáp ở khoảng cách 31m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "hamster_coral", 2: "paladin_ivory", 3: "magenta_core", 4: "chrono_teal"},
                EMI_CORAL_PINK,
                {},
                yaw=-14.0, tilt=6.0, pitch=14.0,
                build_fn=_build_coral_beam_pylon_turret,
            ),
        },
        {
            "id": "turret_bathysphere_quad_cannon",
            "name": "Pháo Đài Bốn Nòng Tàu Lặn",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 94,
            "range": 32.0,
            "proj_speed": 44.0,
            "knockback": 8.2,
            "cooldown": 0.43,
            "mana_cost": 21,
            "glow": [0.24, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "94 Sát thương Tháp Pháo (21 MP) — Bốn nòng hợp kim vàng viền ngọc lam đồng loạt khai hỏa đạn thủy áp khóa chết đường tiến của Boss xa 32m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "solar_gold", 2: "aether_cyan", 3: "cyan_core", 4: "chrono_navy"},
                EMI_SONAR_CYAN,
                {"barrels": 4, "dome_r": 6.9, "barrel_style": "default", "relief": RELIEF_BROCADE},
                yaw=14.0, tilt=7.0, pitch=15.0,
            ),
        },
        {
            "id": "turret_charybdis_abyssal_spire",
            "name": "Tháp Tia Laser Vực Đen Charybdis",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 98,
            "range": 34.0,
            "proj_speed": 47.0,
            "knockback": 8.8,
            "cooldown": 0.42,
            "mana_cost": 22,
            "glow": [0.28, 0.72, 1.0],
            "held_style": "heavy",
            "desc": "98 Sát thương Tháp Pháo (22 MP) — Đỉnh tháp bọc xúc tu Charybdis hội tụ tinh thể vực sâu bắn tia Laser xuyên phá mọi mục tiêu xa 34m!",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "paladin_ivory", 2: "aether_violet", 3: "cyan_core", 4: "starlight_blue"},
                EMI_HYDRO_AZURE,
                {},
                yaw=-28.0, tilt=-4.0, pitch=18.0,
                build_fn=_build_charybdis_kraken_turret,
            ),
        },

        # ======================================================================
        # 2. ENGINEER RAILGUNS (7) — Harpoon, Sonar, Hydro-Pressure & Trench Snipers (246.2..368.0 DPS)
        # ======================================================================
        {
            "id": "railgun_abyssal_harpoon",
            "name": "Súng Điện Từ Lao Vực Thẳm",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 67,
            "range": 28.0,
            "beam_range": 28.0,
            "proj_speed": 43.0,
            "knockback": 8.6,
            "cooldown": 0.52,
            "mana_cost": 14,
            "crit_bonus": 0.16,
            "kin_mode": "accel_lance",
            "glow": [0.22, 0.94, 1.0],
            "held_style": "raised",
            "desc": "67 Sát thương Thủy Lực (14 MP · +16% Chí mạng) — Tời đồng dưới nòng kéo căng ray từ trường phóng mũi lao Laser xuyên thẳng 28m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "brass", 2: "aether_cyan", 3: "cyan_core", 4: "bronze"},
                EMI_SONAR_CYAN,
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_abyssal_harpoon_railgun,
            ),
        },
        {
            "id": "railgun_bathysphere_sonar",
            "name": "Súng Trường Định Vị Sonar Tàu Lặn",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 71,
            "range": 29.0,
            "beam_range": 29.0,
            "proj_speed": 45.0,
            "knockback": 9.0,
            "cooldown": 0.51,
            "mana_cost": 15,
            "crit_bonus": 0.18,
            "kin_mode": "accel_lance",
            "glow": [0.50, 0.90, 1.0],
            "held_style": "raised",
            "desc": "71 Sát thương Thủy Lực (15 MP · +18% Chí mạng) — Bầu khuếch đại Sonar khóa chuẩn tọa độ và xả xung định vị xuyên hàng ngũ địch xa 29m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "chrono_teal", 2: "solar_gold", 3: "cyan_core", 4: "oak_wood"},
                EMI_PEARL_ICE,
                {"coils": 3, "length": 25.4, "gun_style": "carbine", "relief": RELIEF_FLUTED_ARMOR},
                yaw=16.0, tilt=-42.0, pitch=14.0,
            ),
        },
        {
            "id": "railgun_hydro_pressure_lance",
            "name": "Pháo Thương Thủy Áp Vực Sâu",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 74,
            "range": 30.0,
            "beam_range": 30.0,
            "proj_speed": 47.0,
            "knockback": 9.6,
            "cooldown": 0.50,
            "mana_cost": 16,
            "crit_bonus": 0.19,
            "kin_mode": "accel_lance",
            "glow": [0.28, 0.72, 1.0],
            "held_style": "raised",
            "desc": "74 Sát thương Thủy Lực (16 MP · +19% Chí mạng) — Bốn cầu từ nén cột nước áp suất siêu cao bắn mũi thương thủy áp cắt xuyên giáp xa 30m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_HYDRO_AZURE,
                {"coils": 4, "length": 27.6, "gun_style": "lance", "relief": RELIEF_SCALES},
                yaw=-12.0, tilt=-46.0, pitch=15.0,
            ),
        },
        {
            "id": "railgun_coral_pulse_gauss",
            "name": "Súng Gia Tốc San Hô Biển Sâu",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 78,
            "range": 31.0,
            "beam_range": 31.0,
            "proj_speed": 49.0,
            "knockback": 10.4,
            "cooldown": 0.50,
            "mana_cost": 17,
            "crit_bonus": 0.21,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.40, 0.64],
            "held_style": "raised",
            "desc": "78 Sát thương Thủy Lực (17 MP · +21% Chí mạng) — Cặp ngàm san hô phát quang tăng tốc chùm tia huyết tương biển sâu đẩy bật kẻ địch xa 31m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "hamster_coral", 2: "paladin_ivory", 3: "magenta_core", 4: "verdigris"},
                EMI_CORAL_PINK,
                {},
                yaw=24.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_coral_pulse_gauss_rifle,
            ),
        },
        {
            "id": "railgun_trench_sniper_cannon",
            "name": "Súng Bắn Tỉa Rãnh Vực Đen",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 85,
            "range": 33.0,
            "beam_range": 33.0,
            "proj_speed": 52.0,
            "knockback": 11.0,
            "cooldown": 0.50,
            "mana_cost": 18,
            "crit_bonus": 0.24,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.82, 0.24],
            "held_style": "raised",
            "desc": "85 Sát thương Thủy Lực (18 MP · +24% Chí mạng) — Thấu kính đáy biển gắn ống ngắm dài bắt chuẩn điểm yếu Boss và bắn xuyên phá tầm 33m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "silver", 2: "brass", 3: "gold_core", 4: "chrono_navy"},
                EMI_ANGLER_GOLD,
                {"coils": 4, "length": 28.4, "gun_style": "sniper", "relief": RELIEF_FLUTED_ARMOR},
                yaw=-28.0, tilt=-38.0, pitch=16.0,
            ),
        },
        {
            "id": "railgun_nautilus_vortex_gauss",
            "name": "Pháo Xoáy Điện Từ Ốc Anh Vũ",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 91,
            "range": 34.0,
            "beam_range": 34.0,
            "proj_speed": 54.0,
            "knockback": 11.6,
            "cooldown": 0.50,
            "mana_cost": 20,
            "crit_bonus": 0.26,
            "kin_mode": "accel_lance",
            "glow": [0.28, 0.98, 0.82],
            "held_style": "raised",
            "desc": "91 Sát thương Thủy Lực (20 MP · +26% Chí mạng) — Động cơ xoắn ốc đồng hồng gia tốc chùm Laser xoáy nước phá nát lớp giáp dày xa 34m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "rose_gold", 2: "aether_cyan", 3: "cyan_core", 4: "aether_violet"},
                EMI_ELECTRIC_EEL,
                {"coils": 4, "length": 26.8, "gun_style": "gauss", "relief": RELIEF_BROCADE},
                yaw=12.0, tilt=-48.0, pitch=17.0,
            ),
        },
        {
            "id": "railgun_charybdis_abyss_cannon",
            "name": "Đại Pháo Thương Vực Đen Charybdis",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 97,
            "range": 36.0,
            "beam_range": 36.0,
            "proj_speed": 58.0,
            "knockback": 12.6,
            "cooldown": 0.50,
            "mana_cost": 22,
            "crit_bonus": 0.29,
            "kin_mode": "accel_lance",
            "glow": [0.24, 0.94, 1.0],
            "held_style": "raised",
            "desc": "97 Sát thương Thủy Lực (22 MP · +29% Chí mạng) — Đỉnh cao công nghệ tàu lặn bạch kim phóng chùm tia Laser hải lưu Charybdis xa 36m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "aether_violet"},
                EMI_SONAR_CYAN,
                {},
                yaw=-18.0, tilt=-30.0, pitch=16.0,
                build_fn=_build_charybdis_abyss_railgun,
            ),
        },

        # ======================================================================
        # 3. ENGINEER DRONES (6) — Mini-Sub, Jellyfish, Sonar Buoy, Nautilus, Manta & Angler (dmg 70..94)
        # ======================================================================
        {
            "id": "drone_mini_submarine_scout",
            "name": "Drone Tàu Lặn Trinh Sát Cỡ Nhỏ",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 70,
            "range": 27.0,
            "proj_speed": 38.0,
            "knockback": 5.8,
            "cooldown": 0.42,
            "mana_cost": 16,
            "glow": [1.0, 0.82, 0.24],
            "held_style": "heavy",
            "desc": "70 Sát thương Drone (16 MP) — Tàu lặn trinh sát bằng đồng thau gắn kính tiềm vọng tự động bay hộ vệ và bắn ngư lôi năng lượng tầm 27m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "brass", 2: "aether_cyan", 3: "gold_core", 4: "bronze"},
                EMI_ANGLER_GOLD,
                {},
                yaw=-22.0, tilt=6.0, pitch=14.0,
                build_fn=_build_mini_submarine_drone,
            ),
        },
        {
            "id": "drone_jellyfish_shock_orb",
            "name": "Drone Sứa Điện Xung Áp",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 75,
            "range": 28.0,
            "proj_speed": 40.0,
            "knockback": 6.2,
            "cooldown": 0.41,
            "mana_cost": 17,
            "glow": [0.28, 0.98, 0.82],
            "held_style": "heavy",
            "desc": "75 Sát thương Drone (17 MP) — Chuông sứa phát quang cùng bốn xúc tu điện áp cao lơ lửng giật sét liên hồi lên kẻ địch tầm 28m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "sakura_pink", 2: "aether_cyan", 3: "cyan_core", 4: "aether_violet"},
                EMI_ELECTRIC_EEL,
                {},
                yaw=20.0, tilt=-8.0, pitch=15.0,
                build_fn=_build_jellyfish_shock_drone,
            ),
        },
        {
            "id": "drone_sonar_gyro_buoy",
            "name": "Drone Phao Con Quay Sonar",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 80,
            "range": 29.0,
            "proj_speed": 41.0,
            "knockback": 6.6,
            "cooldown": 0.40,
            "mana_cost": 18,
            "glow": [0.22, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "80 Sát thương Drone (18 MP) — Ba Tua-Bin thủy âm giữ cân bằng vòng con quay quét sóng Sonar và bắn tia định vị chuẩn xác tầm 29m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "chrono_teal", 2: "solar_gold", 3: "cyan_core", 4: "dark_steel"},
                EMI_SONAR_CYAN,
                {"rotors": 3, "ring_r": 9.2, "drone_style": "gyro", "relief": RELIEF_FLUTED_ARMOR},
                yaw=-16.0, tilt=12.0, pitch=16.0,
            ),
        },
        {
            "id": "drone_nautilus_interceptor",
            "name": "Drone Đánh Chặn Ốc Anh Vũ",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 85,
            "range": 30.0,
            "proj_speed": 43.0,
            "knockback": 7.0,
            "cooldown": 0.39,
            "mana_cost": 19,
            "glow": [1.0, 0.40, 0.64],
            "held_style": "heavy",
            "desc": "85 Sát thương Drone (19 MP) — Hai khẩu pháo áp suất lắp hông đẩy tốc độ cực cao truy đuổi đánh chặn mục tiêu cơ động từ 30m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "rose_gold", 2: "paladin_ivory", 3: "magenta_core", 4: "verdigris"},
                EMI_CORAL_PINK,
                {"rotors": 4, "ring_r": 9.8, "drone_style": "interceptor", "relief": RELIEF_SCALES},
                yaw=26.0, tilt=-14.0, pitch=14.0,
            ),
        },
        {
            "id": "drone_manta_hydro_striker",
            "name": "Drone Cá Đuối Phản Lực Biển Sâu",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 89,
            "range": 31.0,
            "proj_speed": 45.0,
            "knockback": 7.4,
            "cooldown": 0.38,
            "mana_cost": 20,
            "glow": [0.28, 0.72, 1.0],
            "held_style": "heavy",
            "desc": "89 Sát thương Drone (20 MP) — Đôi cánh cá đuối thủy động lực lướt quanh người chơi bắn cặp ngư lôi huyết tương truy sát Boss tầm 31m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_HYDRO_AZURE,
                {},
                yaw=-28.0, tilt=15.0, pitch=16.0,
                build_fn=_build_manta_hydro_drone,
            ),
        },
        {
            "id": "drone_angler_lure_sentinel",
            "name": "Drone Thiên Cầu Cá Đèn Lồng",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 94,
            "range": 33.0,
            "proj_speed": 47.0,
            "knockback": 7.8,
            "cooldown": 0.37,
            "mana_cost": 22,
            "glow": [1.0, 0.84, 0.28],
            "held_style": "heavy",
            "desc": "94 Sát thương Drone (22 MP) — Đèn mồi vàng rực trên đỉnh thiên cầu bạch kim tự động khóa mục tiêu và xả tia Laser vực sâu xa 33m!",
            "sculpt": _sculpt(
                "drone_core",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "aether_violet"},
                EMI_ANGLER_GOLD,
                {"rotors": 4, "ring_r": 10.4, "drone_style": "sentinel", "relief": RELIEF_BROCADE},
                yaw=14.0, tilt=-18.0, pitch=18.0,
            ),
        },

        # ======================================================================
        # 4. ENGINEER TESLA (6) — Electric-Eel Arcs, Hydro-Coils & Biolum Storm Emitters (244.4..369.0 DPS)
        # ======================================================================
        {
            "id": "tesla_electric_eel_arc",
            "name": "Súng Hồ Quang Lươn Điện",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 57,
            "range": 26.0,
            "proj_speed": 34.0,
            "knockback": 6.2,
            "cooldown": 0.36,
            "mana_cost": 13,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.28, 0.98, 0.82],
            "held_style": "raised",
            "desc": "57 Sát thương Hồ Quang (13 MP · 2 Tia) — Hai bầu điện dịch lươn biển khuếch đại điện trường phóng cặp tia sét xanh ngọc xuyên địch tầm 26m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "verdigris", 2: "solar_gold", 3: "cyan_core", 4: "bronze"},
                EMI_ELECTRIC_EEL,
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_electric_eel_arc_gun,
            ),
        },
        {
            "id": "tesla_abyssal_hydro_coil",
            "name": "Máy Phóng Cuộn Thủy Điện Vực Sâu",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 48,
            "range": 27.0,
            "proj_speed": 35.0,
            "knockback": 6.6,
            "cooldown": 0.36,
            "mana_cost": 14,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.22, 0.94, 1.0],
            "held_style": "raised",
            "desc": "48 Sát thương Hồ Quang (14 MP · 3 Tia) — Ba vòng cuộn thủy điện bằng đồng thau xả ba luồng hồ quang nước biển giật xuyên hàng ngũ địch.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "chrono_navy"},
                EMI_SONAR_CYAN,
                {"rings": 3, "relief": RELIEF_FLUTED_ARMOR},
                yaw=18.0, tilt=-42.0, pitch=15.0,
            ),
        },
        {
            "id": "tesla_coral_volt_inductor",
            "name": "Bộ Cảm Ứng Điện San Hô",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 52,
            "range": 28.0,
            "proj_speed": 36.0,
            "knockback": 7.0,
            "cooldown": 0.36,
            "mana_cost": 15,
            "proj_count": 3,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.40, 0.64],
            "held_style": "raised",
            "desc": "52 Sát thương Hồ Quang (15 MP · 3 Tia) — Bốn tầng tụ điện san hô hồng phóng ba tia sét ziczac phát sáng cắt xuyên giáp địch tầm 28m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "hamster_coral", 2: "silver", 3: "magenta_core", 4: "rose_gold"},
                EMI_CORAL_PINK,
                {"rings": 4, "relief": RELIEF_SCALES},
                yaw=-26.0, tilt=-32.0, pitch=14.0,
            ),
        },
        {
            "id": "tesla_bathysphere_twin_arc",
            "name": "Pháo Song Nòng Hồ Quang Tàu Lặn",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 51,
            "range": 29.0,
            "proj_speed": 38.0,
            "knockback": 7.4,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 4,
            "spread_deg": 15.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.28, 0.72, 1.0],
            "held_style": "raised",
            "desc": "51 Sát thương Hồ Quang (17 MP · 4 Tia) — Hai nòng cách áp song hành nối cầu cao thế phóng chùm bốn tia sét xanh thẳm xuyên giáp Boss!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "starlight_blue", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
                EMI_HYDRO_AZURE,
                {},
                yaw=22.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_bathysphere_twin_arc_gun,
            ),
        },
        {
            "id": "tesla_biolum_storm_emitter",
            "name": "Máy Phát Bão Phát Quang Biển Sâu",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 56,
            "range": 30.0,
            "proj_speed": 40.0,
            "knockback": 7.8,
            "cooldown": 0.36,
            "mana_cost": 18,
            "proj_count": 4,
            "spread_deg": 16.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.76, 0.38, 1.0],
            "held_style": "raised",
            "desc": "56 Sát thương Hồ Quang (18 MP · 4 Tia) — Lõi phát quang tím lam giải phóng lưới bốn tia bão điện biển sâu đâm xuyên phòng tuyến địch.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "aether_violet", 2: "aether_cyan", 3: "void_core", 4: "silver"},
                EMI_KRAKEN_VIOLET,
                {"rings": 2, "relief": RELIEF_GEL_CAUSTIC},
                yaw=-12.0, tilt=-46.0, pitch=16.0,
            ),
        },
        {
            "id": "tesla_charybdis_maelstrom_coil",
            "name": "Cuộn Sấm Xoáy Nước Charybdis",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 55,
            "range": 32.0,
            "proj_speed": 43.0,
            "knockback": 8.6,
            "cooldown": 0.42,
            "mana_cost": 20,
            "proj_count": 5,
            "spread_deg": 18.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.50, 0.90, 1.0],
            "held_style": "raised",
            "desc": "55 Sát thương Hồ Quang (20 MP · 5 Tia) — Chảo gương thủy âm bạch kim hội tụ cuồng phong xoáy nước Charybdis xả năm tia sét hủy diệt!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "chrono_teal"},
                EMI_PEARL_ICE,
                {},
                yaw=-28.0, tilt=-28.0, pitch=18.0,
                build_fn=_build_maelstrom_sonar_dish_tesla,
            ),
        },

        # ======================================================================
        # 5. ENGINEER WRENCHES (6) — ALL 6 VISUALLY DISTINCT (243.8..366.7 DPS)
        # ======================================================================
        {
            "id": "wrench_diving_bell_torque",
            "name": "Cờ Lê Mô-Men Chuông Lặn",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 78,
            "range": 4.0,
            "knockback": 8.8,
            "cooldown": 0.32,
            "mana_cost": 5,
            "glow": [1.0, 0.82, 0.24],
            "held_style": "tool",
            "desc": "78 Sát thương Kỹ Sư (5 MP) — Ngàm đồng thau dày nặng chuyên siết khoang chuông lặn, đập văng địch và ép xung Tháp Pháo (+55% tốc bắn 6 giây).",
            "sculpt": _sculpt(
                "wrench",
                {1: "brass", 2: "aether_cyan", 3: "gold_core", 4: "bronze"},
                EMI_ANGLER_GOLD,
                {"jaw_span": 6.2, "length": 27.6, "double_end": False, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "wrench_hydro_valve_wheel",
            "name": "Cờ Lê Vô-Lăng Van Thủy Áp",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 84,
            "range": 4.2,
            "knockback": 9.4,
            "cooldown": 0.31,
            "mana_cost": 6,
            "glow": [0.22, 0.94, 1.0],
            "held_style": "tool",
            "desc": "84 Sát thương Kỹ Sư (6 MP) — Cờ lê chữ T gắn vô-lăng năm chấu mở van tàu lặn siêu tốc và truyền công suất ép xung toàn bộ Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "silver", 2: "chrono_teal", 3: "cyan_core", 4: "copper"},
                EMI_SONAR_CYAN,
                {},
                yaw=20.0, tilt=34.0, pitch=15.0,
                build_fn=_build_hydro_valve_wheel_wrench,
            ),
        },
        {
            "id": "wrench_pressure_hull_ratchet",
            "name": "Cờ Lê Bánh Cóc Vỏ Áp Suất",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 89,
            "range": 4.3,
            "knockback": 10.0,
            "cooldown": 0.30,
            "mana_cost": 7,
            "glow": [0.28, 0.98, 0.82],
            "held_style": "tool",
            "desc": "89 Sát thương Kỹ Sư (7 MP) — Đầu bánh cóc tám răng tích hợp Pít-Tông thủy lực nện nát vỏ giáp kẻ địch và ép xung dây chuyền Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "verdigris", 2: "solar_gold", 3: "cyan_core", 4: "dark_steel"},
                EMI_ELECTRIC_EEL,
                {},
                yaw=-30.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_pressure_hull_ratchet_wrench,
            ),
        },
        {
            "id": "wrench_nautilus_claw_spanner",
            "name": "Cờ Lê Ngàm Xoắn Ốc Anh Vũ",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 93,
            "range": 4.5,
            "knockback": 10.6,
            "cooldown": 0.29,
            "mana_cost": 7,
            "glow": [1.0, 0.40, 0.64],
            "held_style": "tool",
            "desc": "93 Sát thương Kỹ Sư (7 MP) — Cặp ngàm xoắn ốc đồng hồng kẹp lõi san hô phát sáng đánh bật địch và kích hoạt quá tải hỏa lực Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "rose_gold", 2: "hamster_coral", 3: "magenta_core", 4: "chrono_navy"},
                EMI_CORAL_PINK,
                {},
                yaw=22.0, tilt=-34.0, pitch=15.0,
                build_fn=_build_nautilus_claw_wrench,
            ),
        },
        {
            "id": "wrench_double_bulkhead_key",
            "name": "Cờ Lê Hai Đầu Khoang Tàu Lặn",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 96,
            "range": 4.6,
            "knockback": 11.2,
            "cooldown": 0.28,
            "mana_cost": 8,
            "glow": [0.28, 0.72, 1.0],
            "held_style": "tool",
            "desc": "96 Sát thương Kỹ Sư (8 MP) — Khóa vách ngăn hai đầu bằng thép biển sâu chịu áp giáng đòn chấn động và đồng bộ tăng tốc toàn bộ Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "brass"},
                EMI_HYDRO_AZURE,
                {"jaw_span": 7.4, "length": 30.2, "double_end": True, "relief": RELIEF_SCALES},
                yaw=-12.0, tilt=-46.0, pitch=17.0,
            ),
        },
        {
            "id": "wrench_sonar_tuning_fork",
            "name": "Cờ Lê Âm Thoa Sonar Charybdis",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 99,
            "range": 4.8,
            "knockback": 11.8,
            "cooldown": 0.27,
            "mana_cost": 9,
            "glow": [0.50, 0.90, 1.0],
            "held_style": "tool",
            "desc": "99 Sát thương Kỹ Sư (9 MP) — Âm thoa thủy âm bạch kim ôm tinh thể Sonar đập choáng Boss và cộng hưởng ép xung toàn bộ khí tài cơ khí!",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "aether_violet"},
                EMI_PEARL_ICE,
                {},
                yaw=26.0, tilt=-28.0, pitch=16.0,
                build_fn=_build_sonar_tuning_fork_wrench,
            ),
        },

        # ======================================================================
        # 6. ENGINEER MINES (6) — Naval Depth-Charges, Sonar Proximity & Kraken Ink Mines (245.8..367.3 DPS)
        # ======================================================================
        {
            "id": "mine_naval_depth_charge",
            "name": "Thủy Lôi Bom Chìm Hải Quân",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 72,
            "range": 20.0,
            "proj_speed": 20.5,
            "knockback": 9.4,
            "cooldown": 0.48,
            "mana_cost": 12,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.82, 0.24],
            "held_style": "heavy",
            "desc": "72 Sát thương Mìn Nổ (12 MP · 2 Quả) — Thả đôi thùng bom chìm đồng đỏ kích nổ theo áp suất tạo sóng xung kích đánh bật đám đông quái vật.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "copper", 2: "brass", 3: "gold_core", 4: "dark_steel"},
                EMI_ANGLER_GOLD,
                {},
                yaw=24.0, tilt=-8.0, pitch=13.0,
                build_fn=_build_naval_depth_charge_barrel_mine,
            ),
        },
        {
            "id": "mine_sonar_proximity_sea",
            "name": "Thủy Lôi Cảm Biến Sonar",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 77,
            "range": 21.0,
            "proj_speed": 21.5,
            "knockback": 10.0,
            "cooldown": 0.47,
            "mana_cost": 13,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": [0.22, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "77 Sát thương Mìn Nổ (13 MP · 2 Quả) — Đôi thủy lôi sáu ngòi lắp cảm biến thủy âm tự động kích nổ ngay khi kẻ địch lọt vào tầm quét.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "chrono_teal", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_SONAR_CYAN,
                {"spikes": 6, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=2.0, pitch=15.0,
            ),
        },
        {
            "id": "mine_coral_shrapnel_buoy",
            "name": "Mìn Phao Mảnh San Hô",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 76,
            "range": 22.0,
            "proj_speed": 22.0,
            "knockback": 10.6,
            "cooldown": 0.50,
            "mana_cost": 15,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.40, 0.64],
            "held_style": "heavy",
            "desc": "76 Sát thương Mìn Nổ (15 MP · 3 Quả) — Chùm ba quả mìn tám gai bọc mảnh san hô sắc bén nổ dây chuyền xé nát đội hình kẻ địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "hamster_coral", 2: "paladin_ivory", 3: "magenta_core", 4: "verdigris"},
                EMI_CORAL_PINK,
                {"spikes": 8, "relief": RELIEF_SCALES},
                yaw=16.0, tilt=12.0, pitch=16.0,
            ),
        },
        {
            "id": "mine_electric_jelly_pod",
            "name": "Mìn Kén Sứa Điện Vực Sâu",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 83,
            "range": 22.5,
            "proj_speed": 22.5,
            "knockback": 11.2,
            "cooldown": 0.50,
            "mana_cost": 16,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.28, 0.98, 0.82],
            "held_style": "heavy",
            "desc": "83 Sát thương Mìn Nổ (16 MP · 3 Quả) — Bộ ba kén tinh thể sứa điện lơ lửng phóng xung điện áp cao làm tê liệt và thiêu đốt kẻ thù.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "verdigris", 2: "aether_cyan", 3: "cyan_core", 4: "starlight_blue"},
                EMI_ELECTRIC_EEL,
                {},
                yaw=-28.0, tilt=10.0, pitch=18.0,
                build_fn=_build_electric_jelly_mine_pod,
            ),
        },
        {
            "id": "mine_kraken_ink_blast",
            "name": "Thủy Lôi Mực Nổ Kraken",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 23.5,
            "proj_speed": 23.0,
            "knockback": 11.8,
            "cooldown": 0.50,
            "mana_cost": 18,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.76, 0.38, 1.0],
            "held_style": "heavy",
            "desc": "88 Sát thương Mìn Nổ (18 MP · 3 Quả) — Ba khối cầu năm ngòi chứa mực áp suất của Kraken phát nổ giải phóng luồng huyết tương tím hủy diệt.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "aether_violet", 2: "rose_gold", 3: "void_core", 4: "royal_velvet"},
                EMI_KRAKEN_VIOLET,
                {"spikes": 5, "relief": RELIEF_GEL_CAUSTIC},
                yaw=-14.0, tilt=-14.0, pitch=17.0,
            ),
        },
        {
            "id": "mine_charybdis_abyss_detonator",
            "name": "Thủy Lôi Xoáy Vực Charybdis",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 93,
            "range": 24.5,
            "proj_speed": 24.0,
            "knockback": 12.8,
            "cooldown": 0.49,
            "mana_cost": 19,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.50, 0.90, 1.0],
            "held_style": "heavy",
            "desc": "93 Sát thương Mìn Nổ (19 MP · 3 Quả) — Bộ ba thủy lôi mười ngòi bạch kim nén áp suất đáy vực đánh sập mọi lớp giáp kiên cố của Boss!",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "starlight_blue"},
                EMI_PEARL_ICE,
                {"spikes": 10, "relief": RELIEF_BROCADE},
                yaw=28.0, tilt=-6.0, pitch=19.0,
            ),
        },

        # ======================================================================
        # 7. ENGINEER DRILLS & TRENCH-BORES (4) — power: 225, 238, 252, 265 | combat dmg 43..52 (215.0..260.0 DPS < Melee!)
        # ======================================================================
        {
            "id": "drill_bathysphere_trench_auger",
            "name": "Mũi Khoan Xoắn Rãnh Tàu Lặn",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 225,
            "mine_dps": 360.0,
            "damage": 43,
            "range": 3.9,
            "knockback": 6.8,
            "cooldown": 0.20,
            "glow": [0.22, 0.94, 1.0],
            "held_style": "tool",
            "desc": "Sức đào 225 (Tốc phá đá 360/giây) — Mũi khoan bốn rãnh dẫn động bằng Tua-Bin thủy áp khoét xuyên tầng đá đáy biển sâu gọn gàng.",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "brass", 2: "aether_cyan", 3: "cyan_core", 4: "bronze"},
                EMI_SONAR_CYAN,
                {"flutes": 4, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "pickaxe_abyssal_coral_breaker",
            "name": "Cúp Phá Đá San Hô Vực Thẳm",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 238,
            "mine_dps": 396.0,
            "damage": 46,
            "range": 4.1,
            "knockback": 7.4,
            "cooldown": 0.20,
            "glow": [1.0, 0.40, 0.64],
            "held_style": "tool",
            "desc": "Sức đào 238 (Tốc phá đá 396/giây) — Lưỡi cúp đôi rèn từ san hô hóa đá bọc bạc ngọc bổ vỡ quặng vực đen và tinh thể Sonar dễ dàng.",
            "sculpt": _sculpt(
                "pickaxe",
                {1: "hamster_coral", 2: "paladin_ivory", 3: "magenta_core", 4: "chrono_teal"},
                EMI_CORAL_PINK,
                {"span": 13.0, "relief": RELIEF_SCALES},
                yaw=18.0, tilt=-42.0, pitch=15.0,
            ),
        },
        {
            "id": "drill_hydro_twin_trench_bore",
            "name": "Máy Khoan Đôi Thủy Lực Rãnh Sâu",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 252,
            "mine_dps": 434.0,
            "damage": 49,
            "range": 4.2,
            "knockback": 7.8,
            "cooldown": 0.20,
            "glow": [0.28, 0.72, 1.0],
            "held_style": "tool",
            "desc": "Sức đào 252 (Tốc phá đá 434/giây) — Cặp mũi xoắn ngược chiều đẩy bằng Pít-Tông thủy lực nghiền nát lớp đá trầm tích rắn chắc nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "dark_steel"},
                EMI_HYDRO_AZURE,
                {},
                yaw=-12.0, tilt=-46.0, pitch=14.0,
                build_fn=_build_hydro_twin_trench_bore,
            ),
        },
        {
            "id": "drill_charybdis_sonar_laser",
            "name": "Mũi Cắt Laser Sonar Charybdis",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 265,
            "mine_dps": 476.0,
            "damage": 52,
            "range": 4.4,
            "knockback": 8.2,
            "cooldown": 0.20,
            "glow": [1.0, 0.84, 0.28],
            "held_style": "tool",
            "desc": "Sức đào 265 (Tốc phá đá 476/giây) — Mũi cắt bảy rãnh bạch kim hội tụ tia Laser thủy âm xẻ ngọt mọi tầng địa chất rãnh vực sâu nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "paladin_ivory", 2: "aether_cyan", 3: "gold_core", 4: "aether_violet"},
                EMI_ANGLER_GOLD,
                {"flutes": 7, "relief": RELIEF_BROCADE},
                yaw=24.0, tilt=-32.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 8. MELEE WAVE — KRAKEN SABRE, CORAL REEF, TRENCH ANCHOR & MAELSTROM (4) — 275.0..366.7 DPS
        # ======================================================================
        {
            "id": "sword_kraken_fang_sabre",
            "name": "Quân Đao Nanh Kraken Biển Sâu",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 51,
            "range": 4.0,
            "proj_speed": 32.0,
            "knockback": 8.8,
            "cooldown": 0.32,
            "proj_count": 1,
            "kin_mode": "zigzag_bolt",
            "glow": [0.22, 0.94, 1.0],
            "held_style": "tool",
            "desc": "51 Sát thương Cận Chiến — Lưỡi đao cong lam ngọc viền vàng ròng chém chớp nhoáng và phóng luồng sóng nanh Kraken ziczac xuyên địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "aether_cyan", 2: "solar_gold", 3: "cyan_core", 4: "brass"},
                EMI_SONAR_CYAN,
                {"blade_w": 4.9, "length": 34.8, "guard_span": 2.3, "curve": 5.0, "gear_guard": False, "relief": RELIEF_SCALES},
                yaw=-22.0, tilt=-40.0, pitch=13.0, icon_fill=26.6,
            ),
        },
        {
            "id": "sword_coral_reef_greatsword",
            "name": "Đại Kiếm Rạn San Hô Phát Quang",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 46,
            "range": 4.3,
            "proj_speed": 30.0,
            "knockback": 10.8,
            "cooldown": 0.38,
            "proj_count": 2,
            "spread_deg": 13.0,
            "kin_mode": "straight",
            "glow": [1.0, 0.40, 0.64],
            "held_style": "tool",
            "desc": "46 Sát thương Cận Chiến (2 Sóng San Hô) — Bản kiếm hồng san hô viền bạc ngọc quét đôi sóng phát quang sắc lẹm càn quét địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "hamster_coral", 2: "paladin_ivory", 3: "magenta_core", 4: "chrono_teal"},
                EMI_CORAL_PINK,
                {"blade_w": 5.1, "length": 36.2, "guard_span": 2.7, "curve": 0.0, "gear_guard": False, "relief": RELIEF_GEL_CAUSTIC},
                yaw=16.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
            ),
        },
        {
            "id": "sword_trench_anchor_claymore",
            "name": "Trọng Kiếm Mỏ Neo Rãnh Vực Đen",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 50,
            "range": 4.4,
            "proj_speed": 34.0,
            "knockback": 11.4,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "accel_lance",
            "glow": [0.28, 0.72, 1.0],
            "held_style": "tool",
            "desc": "50 Sát thương Cận Chiến (2 Tia Kiếm) — Chắn tay mỏ neo đồng thau kết hợp lưỡi bạc bản lớn xả cặp kiếm khí thủy áp nghiền nát giáp Boss!",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "brass", 3: "cyan_core", 4: "starlight_blue"},
                EMI_HYDRO_AZURE,
                {},
                yaw=-12.0, tilt=-46.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_trench_anchor_claymore,
            ),
        },
        {
            "id": "sword_maelstrom_charybdis_blade",
            "name": "Thần Kiếm Xoáy Vực Charybdis",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 54,
            "range": 4.6,
            "proj_speed": 35.0,
            "knockback": 12.2,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "sine_slither",
            "glow": [1.0, 0.42, 0.66],
            "held_style": "tool",
            "desc": "54 Sát thương Cận Chiến (2 Sóng Xoáy) — Trọng kiếm lam ngọc viền vàng ôm vòng hải lưu phóng đôi sóng xoáy nước chẻ đôi giáp Boss!",
            "sculpt": _sculpt(
                "sword",
                {1: "aether_cyan", 2: "solar_gold", 3: "magenta_core", 4: "paladin_ivory"},
                EMI_CORAL_PINK,
                {},
                yaw=24.0, tilt=-30.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_maelstrom_wave_greatsword,
            ),
        },

        # ======================================================================
        # 9. RANGER — HARPOON BOW, DEEP-SEA CROSSBOW, CORAL BOW & SONAR HYDRO-RIFLE (4) — 250.0..365.6 DPS
        # ======================================================================
        {
            "id": "bow_harpoon_compound",
            "name": "Cung Ròng Rọc Phóng Lao Biển",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 51,
            "range": 26.0,
            "proj_speed": 35.0,
            "knockback": 6.4,
            "cooldown": 0.32,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.16,
            "kin_mode": "straight",
            "glow": [0.22, 0.94, 1.0],
            "held_style": "raised",
            "desc": "51 Sát thương Xạ Thủ (2 Mũi Lao · +16% Chí mạng) — Ròng rọc đồng kéo dây siêu căng phóng đôi mũi lao biển xuyên phá mục tiêu tầm 26m.",
            "sculpt": _sculpt(
                "bow",
                {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "bronze"},
                EMI_SONAR_CYAN,
                {"arch": 9.8, "compound": True, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-36.0, pitch=12.0, icon_fill=25.6,
            ),
        },
        {
            "id": "crossbow_deepsea_repeater",
            "name": "Nỏ Liên Thanh Vực Sâu",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 56,
            "range": 27.0,
            "proj_speed": 38.0,
            "knockback": 7.0,
            "cooldown": 0.30,
            "proj_count": 2,
            "spread_deg": 7.0,
            "crit_bonus": 0.19,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.82, 0.24],
            "held_style": "raised",
            "desc": "56 Sát thương Xạ Thủ (2 Tiễn · +19% Chí mạng) — Cơ cấu tự nạp chịu áp xả liên thanh hai mũi tiễn vàng gia tốc siêu nhanh xuyên địch.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "mahogany"},
                EMI_ANGLER_GOLD,
                {"span": 12.6, "relief": RELIEF_SCALES},
                yaw=18.0, tilt=-40.0, pitch=14.0,
            ),
        },
        {
            "id": "bow_coral_spine_recurve",
            "name": "Thần Cung Gai San Hô Biển Đỏ",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 45,
            "range": 29.0,
            "proj_speed": 41.0,
            "knockback": 7.2,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.22,
            "kin_mode": "sine_slither",
            "glow": [1.0, 0.40, 0.64],
            "held_style": "raised",
            "desc": "45 Sát thương Xạ Thủ (3 Tên · +22% Chí mạng) — Thân cung uốn từ gai san hô hồng viền bạc ngọc bắn ba mũi tên lượn sóng truy sát Boss.",
            "sculpt": _sculpt(
                "bow",
                {1: "hamster_coral", 2: "paladin_ivory", 3: "magenta_core", 4: "rose_gold"},
                EMI_CORAL_PINK,
                {"arch": 10.8, "compound": False, "relief": RELIEF_GEL_CAUSTIC},
                yaw=-14.0, tilt=-44.0, pitch=16.0, icon_fill=26.2,
            ),
        },
        {
            "id": "rifle_sonar_hydro_hunter",
            "name": "Súng Săn Thủy Lực Sonar",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 50,
            "range": 32.0,
            "proj_speed": 46.0,
            "knockback": 7.8,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 8.0,
            "crit_bonus": 0.26,
            "kin_mode": "accel_lance",
            "glow": [0.50, 0.90, 1.0],
            "held_style": "raised",
            "desc": "50 Sát thương Xạ Thủ (3 Phát · +26% Chí mạng) — Súng săn báng gỗ tàu thủy gắn cánh cung lam ngọc xả loạt ba mũi tên áp suất xa 32m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "aether_cyan", 3: "cyan_core", 4: "oak_wood"},
                EMI_PEARL_ICE,
                {},
                yaw=24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_ranger_sonar_hydro_rifle,
            ),
        },

        # ======================================================================
        # 10. MAGE — SUNKEN-TRENCH GRIMOIRE, BIOLUM CORAL STAFF & ABYSSAL PEARL STAFF (3) — 262.5..366.7 DPS
        # ======================================================================
        {
            "id": "tome_sunken_trench_grimoire",
            "name": "Cổ Thư Rãnh Biển Chìm",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 54,
            "range": 25.0,
            "proj_speed": 30.0,
            "knockback": 6.6,
            "cooldown": 0.32,
            "mana_cost": 14,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "homing",
            "glow": [0.22, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "54 Sát thương Phép (14 MP · 2 Cầu Truy Kích) — Bìa sách lam tinh tú nạm vàng cổ ghi mật chú đại dương phóng cặp cầu thủy âm săn đuổi địch.",
            "sculpt": _sculpt(
                "tome",
                {1: "starlight_blue", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                EMI_SONAR_CYAN,
                {"relief": RELIEF_BROCADE},
                yaw=-20.0, tilt=6.0, pitch=14.0,
            ),
        },
        {
            "id": "staff_biolum_coral_reef",
            "name": "Trượng San Hô Phát Quang",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 45,
            "range": 27.0,
            "proj_speed": 33.0,
            "knockback": 7.0,
            "cooldown": 0.36,
            "mana_cost": 16,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.40, 0.64],
            "held_style": "raised",
            "desc": "45 Sát thương Phép (16 MP · 3 Tia) — Nhánh san hô hồng tỏa ánh huỳnh quang phóng ba luồng sét biển ziczac sắc lẹm tầm 27m.",
            "sculpt": _sculpt(
                "staff",
                {1: "hamster_coral", 2: "verdigris", 3: "magenta_core", 4: "oak_wood"},
                EMI_CORAL_PINK,
                {},
                yaw=18.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_biolum_coral_staff,
            ),
        },
        {
            "id": "staff_abyssal_pearl_scepter",
            "name": "Quyền Trượng Ngọc Trai Vực Đen",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 56,
            "range": 29.0,
            "proj_speed": 36.0,
            "knockback": 7.8,
            "cooldown": 0.36,
            "mana_cost": 19,
            "proj_count": 3,
            "spread_deg": 11.0,
            "kin_mode": "sine_slither",
            "glow": [0.50, 0.90, 1.0],
            "held_style": "raised",
            "desc": "56 Sát thương Phép (19 MP · 3 Tia) — Đài vỏ sò bạch kim ôm viên đại trân châu vực đen xả ba luồng thủy quang xuyên giáp Boss!",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "aether_cyan", 3: "cyan_core", 4: "solar_gold"},
                EMI_PEARL_ICE,
                {},
                yaw=-24.0, tilt=-32.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_abyssal_pearl_staff,
            ),
        },

        # ======================================================================
        # 11. SUMMONER — 2x KRAKEN TENTACLE WHIPS + 1x ELECTRIC-JELLY SWARM STAFF (3)
        # ======================================================================
        {
            "id": "whip_kraken_tentacle_lash",
            "name": "Roi Xúc Tu Kraken Biển Sâu",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 54,
            "range": 5.8,
            "proj_speed": 32.0,
            "knockback": 7.0,
            "cooldown": 0.32,
            "glow": [0.22, 0.94, 1.0],
            "held_style": "tool",
            "desc": "54 Sát thương Triệu Hồi — Quất dây xúc tu tím lam khắc Ấn Tập Trung (+20% sát thương Triệu Hồi 5 giây) và phóng tia truy kích.",
            "sculpt": _sculpt(
                "whip",
                {1: "aether_violet", 2: "hamster_coral", 3: "cyan_core", 4: "chrono_navy"},
                EMI_SONAR_CYAN,
                {"relief": RELIEF_SCALES},
                yaw=-24.0, tilt=-28.0, pitch=14.0, icon_fill=26.4,
            ),
        },
        {
            "id": "whip_charybdis_twin_tentacle",
            "name": "Roi Song Xúc Tu Charybdis",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 64,
            "range": 6.2,
            "proj_speed": 35.0,
            "knockback": 7.8,
            "cooldown": 0.30,
            "glow": [1.0, 0.40, 0.64],
            "held_style": "tool",
            "desc": "64 Sát thương Triệu Hồi — Song roi xúc tu lam ngọc nạm gai san hô quất rộng 6.2m, dẫn đường đàn sứa điện và Drone dồn hỏa lực vào Boss!",
            "sculpt": _sculpt(
                "whip",
                {1: "aether_cyan", 2: "solar_gold", 3: "magenta_core", 4: "paladin_ivory"},
                EMI_CORAL_PINK,
                {},
                yaw=26.0, tilt=26.0, pitch=15.0, icon_fill=26.4,
                build_fn=_build_kraken_twin_tentacle_whip,
            ),
        },
        {
            "id": "staff_electric_jelly_swarm",
            "name": "Gậy Triệu Hồi Đàn Sứa Điện",
            "kind": "summoner_bee",
            "weapon_class": "summoner",
            "damage": 76,
            "range": 26.0,
            "proj_speed": 35.0,
            "knockback": 6.4,
            "cooldown": 0.21,
            "mana_cost": 16,
            "max_summons": 6,
            "glow": [0.28, 0.98, 0.82],
            "held_style": "raised",
            "desc": "76 Sát thương Triệu Hồi (16 MP · Tối đa 6 Sinh Vật) — Triệu hồi đàn sứa điện phát quang vực sâu bám đuổi phóng xung cao áp xuyên giáp mục tiêu!",
            "sculpt": _sculpt(
                "staff",
                {1: "aether_cyan", 2: "sakura_pink", 3: "cyan_core", 4: "solar_gold"},
                EMI_ELECTRIC_EEL,
                {"head_r": 6.6, "staff_style": "hornet", "relief": RELIEF_GEL_CAUSTIC},
                yaw=-26.0, tilt=-38.0, pitch=16.0, icon_fill=27.0,
            ),
        },

        # ======================================================================
        # 12. ROGUE — 2x SHARK-TOOTH DAGGERS (EMI >= 40px!) & NAUTILUS CHAKRAM (3) — 266.7..364.3 DPS
        # ======================================================================
        {
            "id": "dagger_shark_tooth_abyssal",
            "name": "Đoản Kiếm Răng Cá Mập Vực Thẳm",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 50,
            "range": 23.0,
            "proj_speed": 38.0,
            "knockback": 6.0,
            "cooldown": 0.27,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.20,
            "kin_mode": "straight",
            "glow": [0.22, 0.94, 1.0],
            "held_style": "tool",
            "desc": "50 Sát thương Sát Thủ (2 Phi Đao · +20% Chí mạng) — Cặp chủy thủ răng cá mập bạch kim rãnh phát quang phóng siêu tốc, kích hoạt Đòn Ẩn Thân nhân đôi sát thương.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "paladin_ivory", 2: "aether_cyan", 3: "cyan_core", 4: "chrono_navy"},
                EMI_SONAR_CYAN,
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0, icon_fill=26.6,
                build_fn=_build_shark_tooth_abyssal_dagger,
            ),
        },
        {
            "id": "chakram_nautilus_shell_serrated",
            "name": "Luân Đao Vỏ Ốc Anh Vũ Răng Cưa",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 57,
            "range": 25.0,
            "proj_speed": 36.0,
            "knockback": 7.2,
            "cooldown": 0.28,
            "proj_count": 2,
            "spread_deg": 11.0,
            "crit_bonus": 0.24,
            "kin_mode": "boomerang",
            "glow": [1.0, 0.40, 0.64],
            "held_style": "heavy",
            "desc": "57 Sát thương Sát Thủ (2 Luân Đao · +24% Chí mạng) — Vành luân đao vỏ ốc anh vũ răng cưa đồng hồng xoáy quay về cắt xuyên hàng địch hai chiều.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "rose_gold", 2: "solar_gold", 3: "magenta_core", 4: "hamster_coral"},
                EMI_CORAL_PINK,
                {"is_chakram": True, "relief": RELIEF_SCALES},
                yaw=-16.0, tilt=8.0, pitch=16.0,
            ),
        },
        {
            "id": "dagger_megalodon_biolum_fang",
            "name": "Song Trảo Nanh Cá Mập Cổ Đại",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 55,
            "range": 26.0,
            "proj_speed": 42.0,
            "knockback": 6.8,
            "cooldown": 0.28,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.28,
            "kin_mode": "zigzag_bolt",
            "glow": [0.28, 0.98, 0.82],
            "held_style": "tool",
            "desc": "55 Sát thương Sát Thủ (3 Phi Đao · +28% Chí mạng) — Chủy thủ ba ngạnh bạc viền san hô phát quang phóng đường ziczac đánh úp chí mạng!",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "silver", 2: "hamster_coral", 3: "cyan_core", 4: "starlight_blue"},
                EMI_ELECTRIC_EEL,
                {},
                yaw=22.0, tilt=-44.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_megalodon_trident_dagger,
            ),
        },

        # ======================================================================
        # 13. PALADIN — DIVING-BELL WARHAMMER, ABYSSAL TRIDENT-LANCE & CORAL BASTION MAUL (3) — 263.2..366.7 DPS
        # ======================================================================
        {
            "id": "hammer_diving_bell_warhammer",
            "name": "Chiến Chùy Chuông Lặn Áp Suất",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 56,
            "range": 20.0,
            "proj_speed": 29.0,
            "knockback": 12.0,
            "cooldown": 0.38,
            "mana_cost": 12,
            "glow": [1.0, 0.82, 0.24],
            "held_style": "tool",
            "desc": "56 Sát thương Thánh Kỵ Sĩ (12 MP) — Đầu búa chuông lặn đồng thau giáng sấm mở Vòng Thánh Địa hồi máu và bắn thương thủy áp xuyên địch.",
            "sculpt": _sculpt(
                "hammer",
                {1: "brass", 2: "aether_cyan", 3: "gold_core", 4: "bronze"},
                EMI_ANGLER_GOLD,
                {"head_w": 16.8, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
            ),
        },
        {
            "id": "lance_abyssal_trident",
            "name": "Đinh Ba Chiến Thương Vực Thẳm",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 61,
            "range": 5.3,
            "proj_speed": 33.0,
            "knockback": 12.8,
            "cooldown": 0.37,
            "mana_cost": 14,
            "glow": [0.22, 0.94, 1.0],
            "held_style": "tool",
            "desc": "61 Sát thương Thánh Kỵ Sĩ (14 MP) — Đinh ba lam ngọc viền vàng ròng đâm xung kích hất văng kẻ địch và trải Thánh Địa đại dương hồi sinh.",
            "sculpt": _sculpt(
                "lance",
                {1: "aether_cyan", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                EMI_SONAR_CYAN,
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0, icon_fill=27.0,
                build_fn=_build_abyssal_trident_lance,
            ),
        },
        {
            "id": "hammer_coral_bastion_maul",
            "name": "Thánh Chùy Thành Lũy San Hô",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 74,
            "range": 22.0,
            "proj_speed": 33.0,
            "knockback": 13.6,
            "cooldown": 0.36,
            "mana_cost": 16,
            "glow": [1.0, 0.40, 0.64],
            "held_style": "tool",
            "desc": "74 Sát thương Thánh Kỵ Sĩ (16 MP) — Đại chùy thành lũy bạch kim bọc cánh san hô hồng giáng đòn phán quyết và triệu hồi Thánh Địa bất diệt!",
            "sculpt": _sculpt(
                "hammer",
                {1: "paladin_ivory", 2: "hamster_coral", 3: "magenta_core", 4: "solar_gold"},
                EMI_CORAL_PINK,
                {},
                yaw=-28.0, tilt=-40.0, pitch=16.0,
                build_fn=_build_coral_bastion_maul,
            ),
        },

        # ======================================================================
        # 14. BARD — SHELL RESONATOR LUTE & SIREN PEARL HARP (2) — 293.3..366.7 DPS
        # ======================================================================
        {
            "id": "lute_shell_resonator",
            "name": "Đàn Tỳ Bà Vỏ Sò Cộng Hưởng",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 56,
            "range": 24.0,
            "proj_speed": 29.0,
            "knockback": 6.4,
            "cooldown": 0.30,
            "mana_cost": 12,
            "proj_count": 2,
            "spread_deg": 11.0,
            "glow": [0.22, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "56 Sát thương Nhạc Sư (12 MP · 2 Nốt) — Hộp đàn vỏ sò đồng hồng cộng hưởng ngân vang hai nốt thủy âm xuyên giáp và xoay vòng 3 hào quang cổ vũ.",
            "sculpt": _sculpt(
                "instrument",
                {1: "rose_gold", 2: "aether_cyan", 3: "cyan_core", 4: "oak_wood"},
                EMI_SONAR_CYAN,
                {"is_harp": False, "relief": RELIEF_SCALES},
                yaw=-20.0, tilt=-12.0, pitch=14.0,
            ),
        },
        {
            "id": "harp_siren_pearl_symphony",
            "name": "Đàn Hạc Ngọc Trai Hải Nữ",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 56,
            "range": 26.0,
            "proj_speed": 32.0,
            "knockback": 7.2,
            "cooldown": 0.36,
            "mana_cost": 15,
            "proj_count": 3,
            "spread_deg": 13.0,
            "glow": [0.50, 0.90, 1.0],
            "held_style": "heavy",
            "desc": "56 Sát thương Nhạc Sư (15 MP · 3 Nốt) — Khung đàn bạch kim điểm hồng ngọc trai tấu khúc hải ca tiếp sức toàn đội và đánh tan giáp Boss!",
            "sculpt": _sculpt(
                "instrument",
                {1: "paladin_ivory", 2: "sakura_pink", 3: "cyan_core", 4: "solar_gold"},
                EMI_PEARL_ICE,
                {"is_harp": True, "relief": RELIEF_BROCADE},
                yaw=18.0, tilt=8.0, pitch=12.0,
            ),
        },

        # ======================================================================
        # 15. ALCHEMIST — PRESSURIZED BRINE & ABYSSAL KRAKEN INK ALEMBICS (2) — 290.3..361.8 DPS
        # ======================================================================
        {
            "id": "flask_pressurized_brine_grenade",
            "name": "Bình Lựu Đạn Muối Áp Suất",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 58,
            "range": 22.0,
            "proj_speed": 25.0,
            "knockback": 7.6,
            "cooldown": 0.31,
            "proj_count": 2,
            "glow": [0.28, 0.98, 0.82],
            "held_style": "heavy",
            "desc": "58 Sát thương Giả Kim (2 Bình) — Bình lồng đồng chứa dung dịch muối vực sâu nén áp nảy bật hai lần làm ăn mòn giáp kẻ địch diện rộng.",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "verdigris"},
                EMI_ELECTRIC_EEL,
                {"shape": "erlenmeyer"},
                yaw=-18.0, tilt=6.0, pitch=14.0,
            ),
        },
        {
            "id": "flask_abyssal_kraken_ink",
            "name": "Bình Chưng Cất Mực Độc Kraken",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 60,
            "range": 23.0,
            "proj_speed": 26.5,
            "knockback": 8.4,
            "cooldown": 0.34,
            "proj_count": 3,
            "glow": [0.76, 0.38, 1.0],
            "held_style": "heavy",
            "desc": "60 Sát thương Giả Kim (3 Bình) — Bộ ba bình hình thoi chứa mực độc cô đặc của Charybdis nổ nảy dây chuyền nghiền nát đội hình Boss!",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "aether_violet", 2: "solar_gold", 3: "void_core", 4: "starlight_blue"},
                EMI_KRAKEN_VIOLET,
                {"shape": "diamond"},
                yaw=22.0, tilt=-8.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 16. REAPER — BRIGHT SEA-CYAN, CORAL-PINK & PEARL-SILVER SCYTHES (2, ZERO DARK MELT!) — 294.4..365.7 DPS
        # ======================================================================
        {
            "id": "scythe_abyssal_anchor_reaper",
            "name": "Lưỡi Hái Mỏ Neo Vực Sâu",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 59,
            "range": 4.8,
            "proj_speed": 29.0,
            "knockback": 9.6,
            "cooldown": 0.36,
            "glow": [0.22, 0.94, 1.0],
            "held_style": "tool",
            "desc": "59 Sát thương Tử Thần — Lưỡi liềm lam ngọc sáng rực viền bạc ngọc quét vòng 360 độ và ném lưỡi hái mỏ neo xoay hồi về tay.",
            "sculpt": _sculpt(
                "scythe",
                {1: "aether_cyan", 2: "paladin_ivory", 3: "cyan_core", 4: "brass"},
                EMI_SONAR_CYAN,
                {"relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-30.0, pitch=13.0, icon_fill=27.0,
            ),
        },
        {
            "id": "scythe_charybdis_coral_crescent",
            "name": "Song Liêm San Hô Charybdis",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 71,
            "range": 5.0,
            "proj_speed": 32.0,
            "knockback": 10.6,
            "cooldown": 0.35,
            "glow": [1.0, 0.40, 0.64],
            "held_style": "tool",
            "desc": "71 Sát thương Tử Thần — Đại liêm đôi hồng san hô viền bạch kim gặt linh hồn vực sâu và phóng vầng trăng thủy triều hồi chuyển!",
            "sculpt": _sculpt(
                "scythe",
                {1: "hamster_coral", 2: "paladin_ivory", 3: "magenta_core", 4: "solar_gold"},
                EMI_CORAL_PINK,
                {},
                yaw=24.0, tilt=24.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_charybdis_coral_twin_scythe,
            ),
        },

        # ======================================================================
        # 17. CHRONOMANCER — MAELSTROM TIDE-COMPASS ASTROLABE ORBS (2) — 290.3..361.8 DPS
        # ======================================================================
        {
            "id": "orb_maelstrom_tide_compass",
            "name": "La Bàn Thủy Triều Xoáy Nước",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 59,
            "range": 25.0,
            "proj_speed": 31.0,
            "knockback": 7.2,
            "cooldown": 0.31,
            "mana_cost": 14,
            "proj_count": 2,
            "spread_deg": 10.0,
            "glow": [0.22, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "59 Sát thương Thời Không (14 MP · 2 Tia Truy Kích) — La bàn lam ngọc viền vàng bẻ cong dòng thủy triều làm chậm địch diện rộng 3 giây và hồi chiêu Lướt.",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "aether_cyan", 2: "solar_gold", 3: "cyan_core", 4: "bronze"},
                EMI_SONAR_CYAN,
                {"relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=4.0, pitch=14.0,
            ),
        },
        {
            "id": "orb_charybdis_abyssal_astrolabe",
            "name": "Tinh Bàn Hải Lưu Charybdis",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 64,
            "range": 27.0,
            "proj_speed": 34.0,
            "knockback": 8.2,
            "cooldown": 0.34,
            "mana_cost": 17,
            "proj_count": 3,
            "spread_deg": 12.0,
            "glow": [1.0, 0.42, 0.66],
            "held_style": "heavy",
            "desc": "64 Sát thương Thời Không (17 MP · 3 Tia Truy Kích) — Đồng hồ cát san hô trong vòng hải lưu bạch kim đóng băng nhịp thủy triều và phóng ba tia truy sát Boss!",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "paladin_ivory", 2: "rose_gold", 3: "magenta_core", 4: "starlight_blue"},
                EMI_CORAL_PINK,
                {},
                yaw=24.0, tilt=-10.0, pitch=18.0,
                build_fn=_build_maelstrom_tide_astrolabe_orb,
            ),
        },
    ]

    # 70 UNIQUE CRAFTING RECIPES — EVERY SINGLE RECIPE HAS A UNIQUE (station, frozenset(ing.keys())) AND (station, frozenset(ing.items()))!
    recipes: list[dict[str, Any]] = [
        # 1. Engineer Turrets (7)
        _rec("turret_harpoon_depth_sentry", {"mat_abyssal_ingot": 7, "mat_pressure_hull_plate": 4, "mat_nautilus_servo": 3, "mat_brass_gear": 4}),
        _rec("turret_sonar_pulse_sentry", {"mat_abyssal_ingot": 8, "mat_sonar_crystal": 4, "mat_deepsea_lens": 3, "mat_copper_coil": 4}),
        _rec("turret_hydro_jet_gatling", {"mat_abyssal_ingot": 8, "mat_hydro_turbine": 4, "mat_pressure_hull_plate": 4, "mat_steam_piston": 3}),
        _rec("turret_depth_charge_mortar", {"mat_abyssal_ingot": 9, "mat_pressure_hull_plate": 5, "mat_coral_capacitor": 4, "mat_sulfur_ash": 6}, "station_furnace"),
        _rec("turret_coral_beam_pylon", {"mat_abyssal_ingot": 9, "mat_coral_capacitor": 5, "mat_deepsea_lens": 4, "mat_bathysphere_circuit": 4, "item_crystal_aether": 6}, "station_altar"),
        _rec("turret_bathysphere_quad_cannon", {"mat_abyssal_ingot": 10, "mat_pressure_hull_plate": 6, "mat_hydro_turbine": 5, "mat_nautilus_servo": 4, "item_bar_aether": 7}, "station_altar"),
        _rec("turret_charybdis_abyssal_spire", {"mat_abyssal_ingot": 12, "mat_sonar_crystal": 6, "mat_bathysphere_circuit": 6, "mat_deepsea_lens": 5, "item_shard_solar": 8}, "station_altar"),

        # 2. Engineer Railguns (7)
        _rec("railgun_abyssal_harpoon", {"mat_abyssal_ingot": 6, "mat_nautilus_servo": 3, "mat_sonar_crystal": 3, "mat_clockwork_spring": 4}),
        _rec("railgun_bathysphere_sonar", {"mat_abyssal_ingot": 7, "mat_sonar_crystal": 4, "mat_deepsea_lens": 3, "item_lens": 3}),
        _rec("railgun_hydro_pressure_lance", {"mat_abyssal_ingot": 8, "mat_hydro_turbine": 4, "mat_coral_capacitor": 4, "mat_aether_capacitor": 2}),
        _rec("railgun_coral_pulse_gauss", {"mat_abyssal_ingot": 8, "mat_coral_capacitor": 5, "mat_pressure_hull_plate": 4, "mat_arc_coil": 3}, "station_furnace"),
        _rec("railgun_trench_sniper_cannon", {"mat_abyssal_ingot": 9, "mat_deepsea_lens": 5, "mat_bathysphere_circuit": 4, "mat_pressure_hull_plate": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("railgun_nautilus_vortex_gauss", {"mat_abyssal_ingot": 10, "mat_nautilus_servo": 5, "mat_hydro_turbine": 5, "mat_bathysphere_circuit": 5, "mat_superconductor_ring": 3}, "station_altar"),
        _rec("railgun_charybdis_abyss_cannon", {"mat_abyssal_ingot": 12, "mat_sonar_crystal": 7, "mat_coral_capacitor": 6, "mat_bathysphere_circuit": 6, "item_core_crimson": 5}, "station_altar"),

        # 3. Engineer Drones (6)
        _rec("drone_mini_submarine_scout", {"mat_abyssal_ingot": 6, "mat_hydro_turbine": 3, "mat_deepsea_lens": 2, "mat_brass_gear": 4}),
        _rec("drone_jellyfish_shock_orb", {"mat_abyssal_ingot": 7, "mat_coral_capacitor": 4, "mat_nautilus_servo": 3, "item_gel": 8}),
        _rec("drone_sonar_gyro_buoy", {"mat_abyssal_ingot": 8, "mat_sonar_crystal": 4, "mat_hydro_turbine": 4, "mat_nautilus_servo": 3}, "station_furnace"),
        _rec("drone_nautilus_interceptor", {"mat_abyssal_ingot": 8, "mat_nautilus_servo": 5, "mat_pressure_hull_plate": 5, "mat_bathysphere_circuit": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("drone_manta_hydro_striker", {"mat_abyssal_ingot": 9, "mat_hydro_turbine": 5, "mat_sonar_crystal": 5, "mat_bathysphere_circuit": 5, "mat_cryo_turbine": 3}, "station_altar"),
        _rec("drone_angler_lure_sentinel", {"mat_sonar_crystal": 6, "mat_deepsea_lens": 6, "mat_coral_capacitor": 5, "mat_bathysphere_circuit": 6, "item_shard_solar": 8}, "station_altar"),

        # 4. Engineer Tesla (6)
        _rec("tesla_electric_eel_arc", {"mat_abyssal_ingot": 6, "mat_coral_capacitor": 4, "mat_arc_coil": 4, "mat_hydro_turbine": 2}),
        _rec("tesla_abyssal_hydro_coil", {"mat_abyssal_ingot": 7, "mat_hydro_turbine": 4, "mat_sonar_crystal": 4, "mat_copper_coil": 5}),
        _rec("tesla_coral_volt_inductor", {"mat_abyssal_ingot": 8, "mat_coral_capacitor": 5, "mat_deepsea_lens": 4, "mat_aether_capacitor": 2}, "station_furnace"),
        _rec("tesla_bathysphere_twin_arc", {"mat_abyssal_ingot": 9, "mat_pressure_hull_plate": 5, "mat_coral_capacitor": 5, "mat_bathysphere_circuit": 4, "mat_voltaic_cell": 4}, "station_altar"),
        _rec("tesla_biolum_storm_emitter", {"mat_abyssal_ingot": 10, "mat_coral_capacitor": 6, "mat_sonar_crystal": 5, "mat_bathysphere_circuit": 5, "item_soul_ectoplasm": 6}, "station_altar"),
        _rec("tesla_charybdis_maelstrom_coil", {"mat_abyssal_ingot": 11, "mat_sonar_crystal": 6, "mat_hydro_turbine": 6, "mat_bathysphere_circuit": 6, "item_crystal_aether": 8}, "station_altar"),

        # 5. Engineer Wrenches (6)
        _rec("wrench_diving_bell_torque", {"mat_abyssal_ingot": 6, "mat_pressure_hull_plate": 3, "mat_hydro_turbine": 3}),
        _rec("wrench_hydro_valve_wheel", {"mat_abyssal_ingot": 7, "mat_pressure_hull_plate": 4, "mat_thermal_valve": 3, "mat_brass_gear": 3}),
        _rec("wrench_pressure_hull_ratchet", {"mat_abyssal_ingot": 8, "mat_pressure_hull_plate": 5, "mat_nautilus_servo": 4, "mat_steam_piston": 3}, "station_furnace"),
        _rec("wrench_nautilus_claw_spanner", {"mat_abyssal_ingot": 8, "mat_nautilus_servo": 5, "mat_coral_capacitor": 4, "mat_bathysphere_circuit": 3, "item_bar_aether": 6}, "station_altar"),
        _rec("wrench_double_bulkhead_key", {"mat_abyssal_ingot": 9, "mat_pressure_hull_plate": 6, "mat_sonar_crystal": 4, "mat_bathysphere_circuit": 5, "item_bar_iron": 8}, "station_altar"),
        _rec("wrench_sonar_tuning_fork", {"mat_abyssal_ingot": 10, "mat_sonar_crystal": 6, "mat_deepsea_lens": 5, "mat_bathysphere_circuit": 6, "item_gear_chrono": 4}, "station_altar"),

        # 6. Engineer Mines (6)
        _rec("mine_naval_depth_charge", {"mat_abyssal_ingot": 5, "mat_pressure_hull_plate": 4, "mat_sulfur_ash": 6, "item_bar_copper": 5}),
        _rec("mine_sonar_proximity_sea", {"mat_abyssal_ingot": 6, "mat_sonar_crystal": 4, "mat_pressure_hull_plate": 3, "mat_prism_lens": 2}),
        _rec("mine_coral_shrapnel_buoy", {"mat_abyssal_ingot": 7, "mat_coral_capacitor": 5, "mat_pressure_hull_plate": 4, "mat_nautilus_servo": 3}, "station_furnace"),
        _rec("mine_electric_jelly_pod", {"mat_abyssal_ingot": 8, "mat_coral_capacitor": 5, "mat_hydro_turbine": 4, "mat_bathysphere_circuit": 4, "item_gel": 8}, "station_altar"),
        _rec("mine_kraken_ink_blast", {"mat_abyssal_ingot": 9, "mat_coral_capacitor": 6, "mat_deepsea_lens": 4, "mat_bathysphere_circuit": 5, "item_soul_ectoplasm": 6}, "station_altar"),
        _rec("mine_charybdis_abyss_detonator", {"mat_abyssal_ingot": 10, "mat_sonar_crystal": 6, "mat_pressure_hull_plate": 6, "mat_bathysphere_circuit": 6, "item_shard_solar": 7}, "station_altar"),

        # 7. Engineer Drills & Trench-Bores (4)
        _rec("drill_bathysphere_trench_auger", {"mat_abyssal_ingot": 7, "mat_hydro_turbine": 4, "mat_nautilus_servo": 3, "mat_clockwork_spring": 3}),
        _rec("pickaxe_abyssal_coral_breaker", {"mat_abyssal_ingot": 8, "mat_coral_capacitor": 4, "mat_pressure_hull_plate": 4, "item_bar_iron": 6}),
        _rec("drill_hydro_twin_trench_bore", {"mat_abyssal_ingot": 9, "mat_hydro_turbine": 5, "mat_pressure_hull_plate": 5, "mat_steam_piston": 3}, "station_furnace"),
        _rec("drill_charybdis_sonar_laser", {"mat_abyssal_ingot": 10, "mat_sonar_crystal": 6, "mat_deepsea_lens": 5, "mat_hydro_turbine": 5, "mat_bathysphere_circuit": 5}, "station_altar"),

        # 8. Melee Wave (4)
        _rec("sword_kraken_fang_sabre", {"mat_abyssal_ingot": 7, "mat_sonar_crystal": 4, "mat_nautilus_servo": 3}),
        _rec("sword_coral_reef_greatsword", {"mat_abyssal_ingot": 8, "mat_coral_capacitor": 5, "mat_deepsea_lens": 4, "mat_sonar_crystal": 3}, "station_furnace"),
        _rec("sword_trench_anchor_claymore", {"mat_abyssal_ingot": 9, "mat_pressure_hull_plate": 6, "mat_hydro_turbine": 4, "mat_bathysphere_circuit": 4, "item_bar_iron": 7}, "station_altar"),
        _rec("sword_maelstrom_charybdis_blade", {"mat_abyssal_ingot": 10, "mat_sonar_crystal": 6, "mat_coral_capacitor": 5, "mat_bathysphere_circuit": 5, "item_bar_aether": 7}, "station_altar"),

        # 9. Ranger (4)
        _rec("bow_harpoon_compound", {"mat_abyssal_ingot": 6, "mat_pressure_hull_plate": 4, "mat_clockwork_spring": 4, "mat_hydro_turbine": 2}),
        _rec("crossbow_deepsea_repeater", {"mat_abyssal_ingot": 8, "mat_sonar_crystal": 4, "mat_nautilus_servo": 4, "mat_clockwork_spring": 3}, "station_furnace"),
        _rec("bow_coral_spine_recurve", {"mat_abyssal_ingot": 8, "mat_coral_capacitor": 5, "mat_nautilus_servo": 4, "mat_bathysphere_circuit": 4, "item_essence_nature": 6}, "station_altar"),
        _rec("rifle_sonar_hydro_hunter", {"mat_abyssal_ingot": 10, "mat_sonar_crystal": 6, "mat_deepsea_lens": 5, "mat_hydro_turbine": 4, "item_bar_aether": 7}, "station_altar"),

        # 10. Mage (3)
        _rec("tome_sunken_trench_grimoire", {"mat_sonar_crystal": 5, "mat_deepsea_lens": 4, "mat_coral_capacitor": 3, "item_crystal_aether": 5}),
        _rec("staff_biolum_coral_reef", {"mat_abyssal_ingot": 8, "mat_coral_capacitor": 5, "mat_sonar_crystal": 4, "mat_aether_capacitor": 2}, "station_furnace"),
        _rec("staff_abyssal_pearl_scepter", {"mat_sonar_crystal": 6, "mat_deepsea_lens": 6, "mat_bathysphere_circuit": 5, "item_crystal_aether": 6, "item_gear_chrono": 4}, "station_altar"),

        # 11. Summoner (3)
        _rec("whip_kraken_tentacle_lash", {"mat_abyssal_ingot": 6, "mat_coral_capacitor": 4, "mat_nautilus_servo": 3, "mat_copper_coil": 4}, "station_furnace"),
        _rec("whip_charybdis_twin_tentacle", {"mat_abyssal_ingot": 9, "mat_coral_capacitor": 6, "mat_sonar_crystal": 5, "mat_bathysphere_circuit": 5, "item_essence_nature": 6}, "station_altar"),
        _rec("staff_electric_jelly_swarm", {"mat_abyssal_ingot": 8, "mat_coral_capacitor": 5, "mat_nautilus_servo": 4, "mat_bathysphere_circuit": 4, "item_gel": 8}, "station_altar"),

        # 12. Rogue (3)
        _rec("dagger_shark_tooth_abyssal", {"mat_abyssal_ingot": 6, "mat_sonar_crystal": 4, "mat_deepsea_lens": 2, "mat_clockwork_spring": 2}),
        _rec("chakram_nautilus_shell_serrated", {"mat_abyssal_ingot": 8, "mat_nautilus_servo": 5, "mat_coral_capacitor": 4, "mat_brass_gear": 4}, "station_furnace"),
        _rec("dagger_megalodon_biolum_fang", {"mat_abyssal_ingot": 9, "mat_sonar_crystal": 6, "mat_nautilus_servo": 5, "mat_bathysphere_circuit": 4, "item_soul_ectoplasm": 5}, "station_altar"),

        # 13. Paladin (3)
        _rec("hammer_diving_bell_warhammer", {"mat_abyssal_ingot": 8, "mat_pressure_hull_plate": 5, "mat_steam_piston": 3, "mat_coral_capacitor": 3}),
        _rec("lance_abyssal_trident", {"mat_abyssal_ingot": 9, "mat_sonar_crystal": 5, "mat_pressure_hull_plate": 5, "mat_hydro_turbine": 4}, "station_furnace"),
        _rec("hammer_coral_bastion_maul", {"mat_abyssal_ingot": 10, "mat_coral_capacitor": 6, "mat_pressure_hull_plate": 6, "mat_bathysphere_circuit": 5, "item_shard_solar": 7}, "station_altar"),

        # 14. Bard (2)
        _rec("lute_shell_resonator", {"mat_abyssal_ingot": 7, "mat_nautilus_servo": 4, "mat_deepsea_lens": 3, "mat_clockwork_spring": 3}, "station_furnace"),
        _rec("harp_siren_pearl_symphony", {"mat_sonar_crystal": 6, "mat_deepsea_lens": 5, "mat_coral_capacitor": 5, "mat_nautilus_servo": 4, "item_essence_nature": 6}, "station_altar"),

        # 15. Alchemist (2)
        _rec("flask_pressurized_brine_grenade", {"mat_coral_capacitor": 5, "mat_hydro_turbine": 4, "mat_sulfur_ash": 8, "item_lens": 3}, "station_furnace"),
        _rec("flask_abyssal_kraken_ink", {"mat_coral_capacitor": 6, "mat_sonar_crystal": 5, "mat_alchemical_valve": 5, "mat_bathysphere_circuit": 4, "item_soul_ectoplasm": 6}, "station_altar"),

        # 16. Reaper (2)
        _rec("scythe_abyssal_anchor_reaper", {"mat_abyssal_ingot": 9, "mat_pressure_hull_plate": 5, "mat_sonar_crystal": 4, "item_soul_ectoplasm": 4}, "station_furnace"),
        _rec("scythe_charybdis_coral_crescent", {"mat_abyssal_ingot": 10, "mat_coral_capacitor": 6, "mat_pressure_hull_plate": 5, "mat_bathysphere_circuit": 5, "item_soul_ectoplasm": 7}, "station_altar"),

        # 17. Chronomancer (2)
        _rec("orb_maelstrom_tide_compass", {"mat_sonar_crystal": 5, "mat_deepsea_lens": 4, "mat_hydro_turbine": 4, "item_gear_chrono": 4}, "station_furnace"),
        _rec("orb_charybdis_abyssal_astrolabe", {"mat_sonar_crystal": 6, "mat_deepsea_lens": 6, "mat_hydro_turbine": 5, "mat_bathysphere_circuit": 5, "item_gear_chrono": 5}, "station_altar"),
    ]

    return {
        "title": "Kỹ Sư Tàu Lặn Thẳm Sâu & Đại Dương Vực Đen",
        "boss_ids": ["boss_s19_abyssal_kraken_charybdis"],
        "items": items,
        "recipes": recipes,
        "armor_sets": {},
    }
