"""Batch 03 — Part A: Kỹ Sư Đông Lạnh & Băng Vĩnh Cửu Bắc Cực — Weapons & Tools (70 Items + 70 Recipes).

Tier 3 Mid-Hardmode | Theme: Cryo-Tech Engineering, Liquid Nitrogen, Glacial Frost & Aurora Borealis.

Breakdown (EXACTLY 70 unique items + 70 crafting recipes):
  - 42 Engineer Weapons & Tools:
      * engineer_turret  x7 (Cryo sentries, blizzard gatlings, permafrost mortars, aurora beam pylons | dmg 54..76)
      * engineer_railgun x7 (Cryo-lance rifles, glacier snipers, nitrogen carbines, aurora gauss rifles)
      * engineer_drone   x6 (Frostbit gyro-drones, glacier wasps, boreal interceptors, aurora sentinels | dmg 50..72)
      * engineer_tesla   x6 (Sub-zero superconductor arcs, cryo-coil inductors, aurora storm projectors)
      * engineer_wrench  x6 (Cryo-torque spanners, permafrost ratchets, boreal calibrators)
      * engineer_mine    x6 (Cryo-freeze sea-mines, nitrogen shrapnel mines, glacier frost-snare mines)
      * pickaxe          x4 (Mining power 135, 148, 162, 175 cryo drills & ice-breakers | combat dmg 30..40)
  - 28 Cryo / Boreal / Aurora Multi-Class Weapons (All 10 other classes):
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

# Material slot aliases for custom ItemSculptBuilder functions
M1, M2, M3, M4 = 1, 2, 3, 4

# Selective HDR emissive pairs: (peak_highlight_rgb, mid_glow_rgb)
EMI_ICE_CYAN = ((226, 255, 255), (72, 224, 255))
EMI_NITROGEN = ((212, 244, 255), (56, 172, 255))
EMI_AURORA_MINT = ((216, 255, 236), (64, 236, 178))
EMI_AURORA_GREEN = ((222, 255, 198), (92, 236, 108))
EMI_AURORA_VIOLET = ((238, 214, 255), (168, 96, 246))
EMI_AURORA_PINK = ((255, 220, 248), (236, 92, 212))
EMI_FROST_WHITE = ((244, 255, 255), (146, 236, 255))
EMI_BOREAL_GOLD = ((255, 250, 206), (242, 194, 68))


# ==============================================================================
# BESPOKE 3D ITEM SCULPT BUILDERS (ZERO SILHOUETTE TWINS)
# ==============================================================================

def _build_cryo_twin_tank_sentry(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Twin-Tank Liquid-Nitrogen Sentry Turret with dual pressurized pods & cryo diffuser."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.48
        sc.sculpt_capsule((math.cos(la) * 9.0, 1.8, math.sin(la) * 7.8), (-1.0, 9.6, 0.0), 1.65, 1.85, M4, 1)
    sc.sculpt_capsule((-1.0, 7.8, 0.0), (-1.0, 14.4, 0.0), 3.6, 3.2, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-1.8, 17.6, 0.0), (10.6, 7.6, 8.6), 1.3, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Dual side-mounted pressurized liquid-nitrogen canisters with metallic valve rings
    for sz in (-5.2, 5.2):
        sc.sculpt_capsule((-5.4, 17.8, sz), (2.4, 17.8, sz), 2.3, 2.3, M3, 4, flat_caps=True)
        sc.add_ring_torus((-3.2, 17.8, sz), 2.55, 0.72, M2, 5, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((0.8, 17.8, sz), 2.55, 0.72, M2, 5, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Wide cryo-diffuser nozzle pointing along +X with frosted crystal core
    sc.sculpt_capsule((3.0, 17.8, 0.0), (11.6, 18.6, 0.0), 2.5, 3.1, M4, 6, flat_caps=True)
    sc.add_ring_torus((8.6, 18.3, 0.0), 3.5, 0.95, M2, 7, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((11.2, 18.6, 0.0), (1.0, 0.08, 0.0), 4.4, 2.0, M3, 8, n_sides=6)
    sc.add_faceted_gem((-2.4, 22.8, 0.0), (2.5, 2.6, 2.5), M3, 9, n_sides=6)


def _build_cryo_beam_pylon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Aurora Beam Pylon Turret: splayed cryo-claw base, tilted halo rings & crystal spire."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.35
        sc.sculpt_capsule((math.cos(la) * 9.8, 1.8, math.sin(la) * 8.6), (0.0, 8.6, 0.0), 1.85, 2.05, M4, 1)
        sc.add_crystal_prism((math.cos(la) * 8.4, 3.6, math.sin(la) * 7.2), (math.cos(la) * 0.4, 0.9, math.sin(la) * 0.4), 4.4, 1.3, M2, 2, n_sides=4)
    sc.add_beveled_box((0.0, 10.6, 0.0), (9.4, 7.0, 9.4), 1.4, M1, 3, relief=RELIEF_BROCADE)
    sc.add_ring_torus((0.0, 16.4, 0.0), 6.6, 1.25, M2, 4, rot_mat=rot_x(72.0) @ rot_z(16.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 21.0, 0.0), 5.0, 1.05, M1, 5, rot_mat=rot_x(72.0) @ rot_z(-18.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 13.8, 0.0), (0.0, 1.0, 0.0), 14.8, 3.3, M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (3.4, 3.6, 3.4), M3, 7, n_sides=8)


def _build_nitrogen_cryo_carbine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Liquid-Nitrogen Cryo Carbine: underslung pressurized tank, finned radiator & cryo barrel."""
    sc.add_beveled_box((-2.4, 4.2, 0.0), (5.6, 7.6, 3.2), 0.85, M4, 1, rot_mat=rot_z(14.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 13.2, 0.0), (8.2, 10.4, 4.6), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Underslung glowing liquid-nitrogen tank offset on -X side of barrel
    sc.sculpt_capsule((-5.4, 16.8, 0.0), (-5.4, 25.4, 0.0), 2.45, 2.45, M3, 4, flat_caps=True)
    sc.add_ring_torus((-5.4, 18.6, 0.0), 2.7, 0.72, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_ring_torus((-5.4, 23.6, 0.0), 2.7, 0.72, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Heavy cryo barrel & top radiator fins on +X
    sc.sculpt_capsule((0.6, 17.8, 0.0), (0.6, 32.8, 0.0), 2.3, 1.9, M2, 6, flat_caps=True)
    for fi in range(4):
        fy = 19.6 + fi * 2.9
        sc.add_beveled_box((4.4, fy, 0.0), (3.4, 1.45, 3.0), 0.35, M1 if fi % 2 == 0 else M2, 7)
    sc.add_crystal_prism((0.6, 31.8, 0.0), (0.0, 1.0, 0.0), 5.0, 2.1, M3, 8, n_sides=6)


def _build_aurora_prism_lance(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Aurora Borealis Rail-Lance: crystalline ice-wing shrouds & floating capacitor core."""
    sc.add_beveled_box((-2.2, 4.4, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.8, 0.0), (-8.4, 4.0, 0.0), 1.85, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.6, 9.2, 4.8), 1.15, M1, 3, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 13.0, 3.0), (2.7, 3.1, 1.8), M3, 4, n_sides=8)
    # Twin flared crystalline wing shrouds framing an open floating energy rail
    for sx in (-1.0, 1.0):
        pts = [(sx * 3.6, 15.8, 0.0), (sx * 5.6, 22.8, 0.0), (sx * 3.2, 32.2, 0.0)]
        sc.add_spline_tube(pts, [2.1, 2.3, 1.0], [1.6, 1.7, 0.8], M2, 5, n_rings=14, n_sides=8)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 33.4, 0.0), 1.45, 1.15, M3, 6)
    sc.add_ring_torus((0.0, 23.0, 0.0), 5.6, 1.05, M1, 7, rot_mat=rot_x(82.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 32.2, 0.0), (0.0, 1.0, 0.0), 6.2, 2.4, M3, 8, n_sides=6)


def _build_ranger_boreal_rifle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Ranger Boreal Sniper Carbine: curved hunting stock, twin crystal bow-fins & optic."""
    # Swept wooden/ivory aristocratic hunting stock
    pts_st = [(-5.4, 2.2, 0.0), (-3.8, 7.6, 0.0), (-0.8, 12.6, 0.0)]
    sc.add_spline_tube(pts_st, [2.6, 2.2, 2.5], [1.8, 1.6, 1.8], M4, 1, relief=RELIEF_WOOD_PLANKS, n_rings=12, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (6.6, 9.6, 4.0), 1.0, M1, 2, relief=RELIEF_SCALES)
    # Twin swept crystal bow-stabilizer arms (signature Ranger hybrid silhouette!)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 2.8, 18.0, 0.0), (sx * 7.6, 21.8, 0.0), (sx * 8.4, 27.0, 0.0)]
        sc.add_spline_tube(wpts, [1.8, 1.5, 0.85], [1.3, 1.1, 0.65], M2, 3, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 7.6, 25.8, 0.0), (0.0, 17.6, 0.8), 0.72, 0.72, M3, 4)
    # Long fluted sniper barrel + elevated aurora optic tube on +X
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 34.4, 0.0), 1.85, 1.35, M1, 5, flat_caps=True)
    sc.add_crystal_prism((0.0, 33.4, 0.0), (0.0, 1.0, 0.0), 4.6, 1.8, M3, 6, n_sides=4)
    sc.sculpt_capsule((4.6, 11.4, 0.0), (4.6, 21.2, 0.0), 1.5, 1.7, M2, 7)
    sc.sculpt_ellipsoid((4.6, 21.8, 0.0), (1.75, 1.2, 1.75), M3, 8)


def _build_snowflake_sentinel_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Six-Pointed Snowflake Cryo Sentinel Drone with faceted crystal halo & frost thrusters."""
    sc.sculpt_ellipsoid((0.0, 15.0, 0.0), (5.8, 5.8, 5.6), M1, 1, relief=RELIEF_GEL_CAUSTIC)
    sc.add_faceted_gem((0.0, 15.2, 5.2), (3.4, 3.4, 2.2), M3, 2, n_sides=8)
    rm = rot_x(26.0) @ rot_y(-12.0)
    sc.add_ring_torus((0.0, 15.0, 0.0), 8.2, 1.3, M2, 3, rot_mat=rm, n_seg=18, n_sides=6)
    # Six radiating crystalline snowflake spokes + glowing frost tips
    for si in range(6):
        ang = si * math.tau / 6.0
        dx, dy = math.cos(ang), math.sin(ang)
        sc.sculpt_capsule((dx * 5.2, 15.0 + dy * 5.2, 0.0), (dx * 11.2, 15.0 + dy * 11.2, 0.0), 1.35, 0.9, M2, 4)
        sc.add_crystal_prism((dx * 9.8, 15.0 + dy * 9.8, 0.0), (dx, dy, 0.0), 3.4, 1.45, M3 if si % 2 == 0 else M1, 5, n_sides=4)
    sc.sculpt_capsule((0.0, 9.2, 0.0), (0.0, 4.6, 2.2), 1.8, 1.1, M4, 6)


def _build_aurora_valkyrie_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Swept Twin-Wing Boreal Valkyrie Interceptor Drone with forward cryo-fang emitters."""
    sc.sculpt_ellipsoid((0.0, 14.6, 0.0), (5.6, 6.2, 6.0), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 15.4, 5.6), (3.3, 3.6, 2.2), M3, 2, n_sides=6)
    sc.add_crystal_prism((0.0, 19.6, -1.0), (0.0, 0.94, -0.32), 7.6, 2.2, M2, 3, n_sides=4)
    # Swept heroic twin glacial wing pinions + forward cryo guns
    for sx in (-1.0, 1.0):
        w1 = [(sx * 4.2, 15.8, 0.0), (sx * 10.0, 21.4, -0.8), (sx * 13.4, 24.4, -1.6)]
        sc.add_spline_tube(w1, [2.4, 2.1, 0.95], [1.6, 1.4, 0.7], M2, 4, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w2 = [(sx * 4.4, 12.8, 0.0), (sx * 9.8, 14.2, -0.6), (sx * 12.2, 12.0, -1.2)]
        sc.add_spline_tube(w2, [2.0, 1.8, 0.85], [1.4, 1.2, 0.6], M1, 5, n_rings=10, n_sides=8)
        sc.sculpt_capsule((sx * 6.8, 10.6, 1.0), (sx * 6.8, 16.4, 6.4), 1.55, 1.15, M4, 6)
        sc.sculpt_ellipsoid((sx * 6.8, 16.8, 7.0), (1.75, 1.75, 1.55), M3, 7)


def _build_cryo_coil_inductor(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Cryo-Coil Inductor Gun: dual frosted radiator drums & twin superconductor arc forks."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.2, 9.8, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (10.4, 7.8, 5.8), 1.25, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Twin horizontal cryo-condenser radiator drums sticking out left & right
    for sx in (-5.4, 5.4):
        sc.sculpt_capsule((sx, 12.4, -3.2), (sx, 12.4, 3.2), 2.6, 2.6, M2, 3, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 12.4, 3.6), (1.9, 1.9, 1.3), M3, 4)
    # Central ribbed ice-coil spire + forked conductor prongs
    sc.sculpt_capsule((0.0, 16.0, 0.0), (0.0, 25.8, 0.0), 2.2, 1.5, M2, 5)
    for ri in range(3):
        sc.add_ring_torus((0.0, 18.0 + ri * 3.0, 0.0), 5.6 - ri * 0.9, 1.0, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-1.0, 1.0):
        pts = [(sx * 4.4, 16.4, 0.0), (sx * 6.8, 24.4, 0.0), (sx * 3.8, 30.8, 0.0)]
        sc.add_spline_tube(pts, [1.6, 1.45, 0.9], [1.3, 1.15, 0.7], M2, 7, n_rings=12, n_sides=8)
    sc.add_crystal_prism((0.0, 25.4, 0.0), (0.0, 1.0, 0.0), 7.6, 2.8, M3, 8, n_sides=6)


def _build_subzero_arc_cannon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Twin-Barrel Sub-Zero Nitrogen Arc Cannon with coolant jacket & dual crackling tips."""
    sc.sculpt_capsule((-2.8, 2.4, 0.0), (-1.0, 9.6, 0.0), 2.1, 2.3, M4, 1)
    sc.sculpt_capsule((0.0, 9.0, 0.0), (0.0, 17.6, 0.0), 5.0, 4.6, M1, 2, flat_caps=True, relief=RELIEF_SCALES)
    sc.add_faceted_gem((0.0, 13.4, 4.8), (2.9, 3.1, 1.9), M3, 3, n_sides=6)
    # Twin parallel superconductor barrels linked by glowing frost arc bridges
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 31.0, 0.0), 2.0, 1.65, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx, 21.2, 0.0), 2.5, 0.78, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((sx, 26.8, 0.0), 2.3, 0.75, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((sx, 30.2, 0.0), (0.0, 1.0, 0.0), 4.6, 1.7, M3, 6, n_sides=4)
    sc.sculpt_capsule((-3.0, 24.0, 0.0), (3.0, 24.0, 0.0), 1.15, 1.15, M3, 7)
    sc.sculpt_capsule((-3.0, 29.6, 0.0), (3.0, 29.6, 0.0), 1.0, 1.0, M3, 8)


def _build_aurora_storm_projector(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Aurora Storm Projector: parabolic ice-dish emitter, tri-rings & hovering frost star."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (9.8, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 12.0, 3.4), (2.7, 2.7, 1.7), M3, 3, n_sides=8)
    # Wide parabolic dish ring + 3 crystal emitter petals
    sc.add_ring_torus((0.0, 19.6, 0.0), 7.0, 1.4, M2, 4, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 24.2, 0.0), 5.2, 1.05, M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0), n_seg=16, n_sides=6)
    for sx in (-6.2, 0.0, 6.2):
        dx = sx * 0.08
        sc.add_crystal_prism((sx * 0.85, 17.8, 0.0), (dx, 0.98, 0.0), 8.2 if sx == 0 else 6.6, 1.85, M2 if sx != 0 else M3, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 28.8, 0.0), (4.4, 4.6, 4.4), M3, 7, n_sides=8)


def _build_cryo_ratchet_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Permafrost Geared Ratchet-Socket Wrench with nitrogen bypass tube & hex head."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.5, 2.35, M4, 1)
    sc.add_beveled_box((0.0, 14.4, 0.0), (4.6, 15.2, 3.6), 0.85, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # External pressurized cryo-coolant bypass conduit along side of shaft
    sc.sculpt_capsule((3.4, 11.4, 0.0), (3.4, 21.4, 0.0), 1.15, 1.15, M3, 3)
    sc.add_ring_torus((0.0, 11.2, 0.0), 3.0, 0.9, M2, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Oversized geared circular permafrost ratchet head + glowing hex socket core
    sc.add_ring_torus((0.0, 25.8, 0.0), 6.2, 2.0, M1, 5, n_seg=18, n_sides=8)
    for ti in range(6):
        ta = ti * math.tau / 6.0
        sc.sculpt_capsule((math.cos(ta) * 6.4, 25.8 + math.sin(ta) * 6.4, 0.0), (math.cos(ta) * 8.8, 25.8 + math.sin(ta) * 8.8, 0.0), 1.45, 1.15, M2, 6, flat_caps=True)
    sc.add_faceted_gem((0.0, 25.8, 0.0), (3.6, 3.6, 3.2), M3, 7, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (3.0, 2.2, 2.6), M2, 8)


def _build_boreal_calibrator_key(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Boreal Tuning-Fork Calibrator Wrench with glowing suspended aurora tuning crystal."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.4, 0.0), 2.4, 2.25, M4, 1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 3.4, 1.15, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 14.0, 0.0), (5.0, 11.4, 3.6), 0.9, M1, 3, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 19.8, 0.0), (11.6, 3.4, 3.8), 0.75, M2, 4)
    # Deep tuning-fork parallel cryo-tines cradling a floating aurora crystal
    for sx in (-4.8, 4.8):
        sc.add_beveled_box((sx, 26.8, 0.0), (2.5, 11.8, 3.2), 0.6, M1, 5)
        sc.add_crystal_prism((sx * 1.15, 29.6, 0.0), (sx * 0.14, 1.0, 0.0), 4.4, 1.5, M2, 6, n_sides=4)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 9.6, 2.6, M3, 7, n_sides=6)


def _build_nitrogen_shrapnel_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Pressurized Nitrogen Shrapnel Cylinder-Mine with radial icicle shrapnel fins."""
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 22.8, 0.0), 6.8, 6.8, M1, 1, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 7.2, 0.0), 7.3, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 20.8, 0.0), 7.3, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Mid-waist glowing pressurized liquid-nitrogen window belt
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (7.4, 3.4, 7.4), M3, 3)
    # Six radial icicle shrapnel blades around perimeter
    for si in range(6):
        ang = si * math.tau / 6.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.4, 14.0, dz * 6.4), (dx, 0.14 if si % 2 == 0 else -0.14, dz), 6.4, 2.15, M2 if si % 2 == 0 else M3, 4, n_sides=4)
    sc.sculpt_capsule((0.0, 22.4, 0.0), (0.0, 25.4, 0.0), 3.0, 2.4, M4, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 26.2, 0.0), (2.8, 2.4, 2.8), M3, 6, n_sides=6)


def _build_cryo_frost_snare_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Floating Glacial Crystal Frost-Snare Mine with tilted halo & 4 icicle anchors."""
    sc.add_faceted_gem((0.0, 14.4, 0.0), (6.6, 8.8, 6.6), M3, 1, n_sides=6)
    sc.add_ring_torus((0.0, 14.4, 0.0), 9.2, 1.5, M1, 2, rot_mat=rot_x(58.0) @ rot_y(18.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.4, 0.0), 7.2, 1.15, M2, 3, rot_mat=rot_x(-42.0) @ rot_y(-24.0), n_seg=18, n_sides=6)
    for si in range(4):
        ang = si * math.tau / 4.0 + 0.55
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.6, 14.4, dz * 6.6), (dx * 0.85, 0.52 if si % 2 == 0 else -0.52, dz * 0.85), 6.2, 1.9, M2, 4, n_sides=4)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 5.4, 2.2, M1, 5, n_sides=4)


def _build_cryo_twin_auger_breaker(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Twin-Headed Permafrost Dual-Auger Drill with heavy cryo motor & glowing frost tips."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (11.2, 7.8, 6.4), 1.35, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.8, 3.6), (2.6, 2.6, 1.6), M3, 3, n_sides=6)
    # Twin parallel counter-rotating spiral permafrost augers
    for sx in (-3.2, 3.2):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 32.8, 0.0), 2.7, 0.65, M2, 4, flat_caps=False)
        for fi in range(4):
            t = (fi + 0.4) / 4.0
            y = 17.6 + t * 12.4
            rad = 2.85 * (1.0 - t * 0.68)
            sc.add_ring_torus((sx, y, 0.0), rad, 0.78, M3 if fi % 2 == 0 else M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0 if sx > 0 else -18.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 7.6, 1.8, M3, 6, n_sides=4)


def _build_valkyrie_frost_blade(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Glacial Valkyrie Winged Frost-Blade: feathered ice-wing guard & broad crystal fuller."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.6, 1.75, M4, 1)
    sc.add_faceted_gem((0.0, 1.5, 0.0), (2.5, 2.3, 2.3), M2, 2, n_sides=6)
    # Sweeping upward frost-wing crossguard
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 9.8, 0.0), (sx * 6.8, 12.0, 0.0), (sx * 9.8, 15.8, 0.0)]
        sc.add_spline_tube(pts, [2.1, 1.9, 0.85], [1.6, 1.4, 0.65], M2, 3, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 10.6, 2.2), (2.5, 2.9, 1.7), M3, 4, n_sides=8)
    # Broad sculpted Valkyrie blade (width >= 5.0) + glowing central crystal fuller
    sc.add_ornate_blade((0.0, 10.0, 0.0), (0.0, 36.2, 0.0), 5.2, 1.75, M1, M3, M2, part_id=5, guard_span=1.7)
    for si in range(3):
        sy = 16.8 + si * 5.2
        sc.add_crystal_prism((0.0, sy, 1.5), (0.0, 0.92, 0.35), 3.4, 1.35, M3, 6 + si, n_sides=4)


def _build_frostbite_chain_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Serrated Icicle-Barbed Boreal Twin-Lash Whip with frost spikes & aurora tail."""
    sc.sculpt_capsule((-4.8, 2.0, 0.0), (-3.6, 11.4, 0.0), 2.0, 2.2, M4, 1)
    sc.add_beveled_box((-3.4, 12.4, 0.0), (6.8, 3.4, 3.6), 0.75, M2, 2, relief=RELIEF_SCALES)
    sc.add_faceted_gem((-3.4, 12.4, 2.4), (2.3, 2.3, 1.6), M3, 3, n_sides=6)
    # Upper sweeping barbed glacial chain lash
    pts_hi = [(-3.4, 14.0, 0.0), (-5.2, 23.4, 0.0), (2.2, 30.8, 0.0), (10.6, 26.8, 0.0), (12.4, 18.8, 0.0)]
    sc.add_spline_tube(pts_hi, [2.2, 2.0, 1.8, 1.5, 1.0], [1.75, 1.6, 1.45, 1.2, 0.8], M1, 4, n_rings=22, n_sides=8)
    for idx, (pt, dv) in enumerate([
        ((-5.2, 23.4, 0.0), (-0.85, 0.52, 0.0)),
        ((2.2, 30.8, 0.0), (0.15, 0.98, 0.0)),
        ((10.6, 26.8, 0.0), (0.82, 0.56, 0.0)),
    ]):
        sc.add_crystal_prism(pt, dv, 4.4, 1.6, M3 if idx == 1 else M2, 5 + idx, n_sides=4)
    sc.add_crystal_prism((12.4, 18.8, 0.0), (0.40, -0.92, 0.0), 5.0, 1.9, M3, 8, n_sides=4)
    # Lower secondary aurora energy tendril
    pts_lo = [(-1.8, 13.4, 0.6), (3.8, 20.2, 0.6), (8.8, 15.2, 0.6), (10.4, 8.2, 0.6)]
    sc.add_spline_tube(pts_lo, [1.65, 1.55, 1.35, 0.9], [1.35, 1.25, 1.1, 0.75], M2, 9, n_rings=18, n_sides=8)
    sc.add_crystal_prism((10.4, 8.2, 0.6), (0.48, -0.88, 0.0), 4.4, 1.65, M3, 10, n_sides=4)


def _build_cryo_twin_icicle_fang(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Twin-Pronged Boreal Frost-Sai Dagger: ornate ring pommel & trident icicle blades."""
    sc.add_ring_torus((0.0, 3.0, 0.0), 2.8, 1.0, M2, 1, n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 12.6, 0.0), 1.6, 1.75, M4, 2)
    # Swept forward twin cryo-sai side prongs flanking a wide crystalline fang blade
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 12.8, 0.0), (sx * 6.2, 15.2, 0.0), (sx * 5.6, 23.6, 0.0)]
        sc.add_spline_tube(pts, [1.85, 1.6, 0.75], [1.4, 1.25, 0.6], M2, 3, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 5.6, 22.8, 0.0), (sx * 0.12, 1.0, 0.0), 4.4, 1.35, M3, 4, n_sides=4)
    sc.add_ornate_blade((0.0, 12.6, 0.0), (0.0, 33.4, 0.0), 4.6, 1.7, M1, M3, M2, part_id=5, guard_span=1.35)
    sc.add_faceted_gem((0.0, 13.0, 2.2), (2.2, 2.5, 1.5), M3, 6, n_sides=6)


def _build_aurora_paladin_maul(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Winged Aurora Spire War-Maul: Valkyrie gold flanges & towering crystal impact head."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 25.0, 0.0), 1.75, 2.05, M4, 1)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.7, 2.2, 2.6), M2, 2)
    sc.add_ring_torus((0.0, 20.6, 0.0), 3.5, 1.05, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Heavy hexagonal upright crystal-cored impact head flanked by twin gilded wing flanges
    sc.add_beveled_box((0.0, 26.8, 0.0), (11.2, 10.6, 8.6), 1.6, M1, 4, relief=RELIEF_BROCADE)
    for sx in (-1.0, 1.0):
        pts = [(sx * 5.2, 23.6, 0.0), (sx * 9.8, 27.6, 0.0), (sx * 8.6, 33.0, 0.0)]
        sc.add_spline_tube(pts, [2.6, 2.3, 1.1], [2.2, 1.9, 0.9], M2, 5, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 26.8, 4.8), (3.4, 4.0, 2.0), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 6.2, 2.8, M3, 7, n_sides=6)


def _build_aurora_glacial_halberd_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Double-Crescent Boreal Frost-Halberd Scythe: bright ivory/aurora twin blades & icicle spine."""
    sc.sculpt_capsule((-4.8, 1.8, 0.0), (-1.8, 31.2, 0.0), 1.8, 2.1, M4, 1)
    sc.sculpt_ellipsoid((-5.0, 2.0, 0.0), (2.6, 2.4, 2.4), M2, 2)
    sc.add_beveled_box((-2.2, 27.6, 0.0), (6.2, 6.2, 4.4), 1.0, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-2.2, 27.6, 2.8), (2.8, 3.0, 1.8), M3, 4, n_sides=6)
    # Upper sweeping glacial crescent blade studded with crisp crystal spine teeth
    pts_hi = [(-2.0, 30.8, 0.0), (5.2, 33.8, 0.0), (12.2, 28.6, 0.0), (14.4, 19.4, 0.0)]
    sc.add_spline_tube(pts_hi, [4.1, 5.3, 3.7, 0.95], [1.8, 1.7, 1.3, 0.55], M1, 5, relief=RELIEF_GEL_CAUSTIC, n_rings=20, n_sides=10)
    ehi = [(0.6, 28.6, 0.6), (6.4, 30.4, 0.6), (11.4, 26.2, 0.6), (13.6, 19.6, 0.6)]
    sc.add_spline_tube(ehi, [1.75, 2.05, 1.55, 0.65], [1.05, 1.05, 0.85, 0.45], M3, 6, n_rings=14, n_sides=8)
    sc.add_crystal_prism((5.6, 33.4, 0.0), (0.35, 0.92, 0.0), 4.2, 1.5, M2, 7, n_sides=4)
    # Lower secondary aurora frost counter-blade
    pts_lo = [(-2.6, 22.8, 0.0), (3.8, 21.4, 0.0), (8.6, 16.0, 0.0), (9.8, 10.2, 0.0)]
    sc.add_spline_tube(pts_lo, [2.8, 3.4, 2.4, 0.85], [1.4, 1.35, 1.05, 0.5], M2, 8, n_rings=16, n_sides=8)
    elo = [(0.2, 20.4, 0.6), (5.0, 19.0, 0.6), (8.8, 14.6, 0.6)]
    sc.add_spline_tube(elo, [1.3, 1.4, 0.75], [0.9, 0.9, 0.5], M3, 9, n_rings=10, n_sides=6)
    sc.add_crystal_prism((-5.2, 29.2, 0.0), (-0.88, 0.46, 0.0), 5.6, 1.9, M3, 10, n_sides=4)


def _build_boreal_hourglass_astrolabe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Frozen-Time Boreal Crystal Hourglass Orb framed by tilted aurora gimbal rings."""
    sc.add_beveled_box((0.0, 4.6, 0.0), (10.6, 2.4, 7.6), 0.65, M2, 1)
    sc.add_beveled_box((0.0, 24.6, 0.0), (10.6, 2.4, 7.6), 0.65, M2, 2)
    # Opposed frozen-time crystal cones forming an iconic chrono-hourglass core
    sc.add_crystal_prism((0.0, 14.6, 0.0), (0.0, 1.0, 0.0), 9.6, 3.2, M3, 3, n_sides=6, tip_frac=0.12, taper=1.42)
    sc.add_crystal_prism((0.0, 14.6, 0.0), (0.0, -1.0, 0.0), 9.6, 3.2, M3, 4, n_sides=6, tip_frac=0.12, taper=1.42)
    sc.add_ring_torus((0.0, 14.6, 0.0), 2.5, 1.0, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Outer vertical structural pillars + sweeping tilted aurora gimbal ring
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 5.4, 0.0), (sx, 23.8, 0.0), 1.1, 1.1, M4, 6)
    sc.add_ring_torus((0.0, 14.6, 0.0), 9.6, 1.35, M1, 7, rot_mat=rot_x(32.0) @ rot_y(-24.0), n_seg=22, n_sides=6)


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
    icon_fill: float = 25.8,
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
        # 1. ENGINEER TURRETS (7) — Cryo Sentries, Blizzard Gatlings, Permafrost Mortars & Aurora Pylons (dmg 54..76)
        # ======================================================================
        {
            "id": "turret_cryo_nitrogen_sentry",
            "name": "Trạm Pháo Nitơ Lỏng",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 54,
            "range": 25.0,
            "proj_speed": 33.0,
            "knockback": 5.4,
            "cooldown": 0.52,
            "mana_cost": 13,
            "glow": [0.38, 0.92, 1.0],
            "held_style": "heavy",
            "desc": "54 Sát thương Tháp Pháo (13 MP) — Bình chứa nitơ lỏng phun luồng sương băng áp suất cao khóa chân quái trong phạm vi 25m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"barrels": 2, "dome_r": 6.2, "barrel_style": "flamer", "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=2.0, pitch=14.0,
            ),
        },
        {
            "id": "turret_frost_gatling_pod",
            "name": "Tháp Liên Thanh Băng Tuyết",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 58,
            "range": 26.0,
            "proj_speed": 36.0,
            "knockback": 5.8,
            "cooldown": 0.50,
            "mana_cost": 14,
            "glow": [0.46, 0.88, 1.0],
            "held_style": "heavy",
            "desc": "58 Sát thương Tháp Pháo (14 MP) — Ba nòng xoay đông lạnh xả mưa đạn băng tuyết liên thanh càn quét đám đông tầm 26m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "glass_ice", 2: "hachiware_blue", 3: "cyan_core", 4: "starlight_blue"},
                EMI_NITROGEN,
                {"barrels": 3, "dome_r": 6.5, "barrel_style": "gatling", "relief": RELIEF_VORONOI_BASALT},
                yaw=18.0, tilt=-4.0, pitch=16.0,
            ),
        },
        {
            "id": "turret_glacial_twin_cannon",
            "name": "Pháo Đài Đôi Băng Giá",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 62,
            "range": 26.0,
            "proj_speed": 35.0,
            "knockback": 6.4,
            "cooldown": 0.50,
            "mana_cost": 15,
            "glow": [0.36, 0.96, 0.88],
            "held_style": "heavy",
            "desc": "62 Sát thương Tháp Pháo (15 MP) — Đôi bình nén nitơ lắp hông tiếp áp liên tục cho nòng khuếch tán hàn băng tầm 26m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "silver", 2: "gold", 3: "cyan_core", 4: "chrono_teal"},
                EMI_FROST_WHITE,
                {},
                yaw=-30.0, tilt=5.0, pitch=13.0,
                build_fn=_build_cryo_twin_tank_sentry,
            ),
        },
        {
            "id": "turret_permafrost_mortar",
            "name": "Pháo Cối Băng Vĩnh Cửu",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 65,
            "range": 28.0,
            "proj_speed": 31.0,
            "knockback": 8.8,
            "cooldown": 0.48,
            "mana_cost": 16,
            "glow": [0.78, 0.56, 1.0],
            "held_style": "heavy",
            "desc": "65 Sát thương Tháp Pháo (16 MP) — Nòng cối siêu hàn bắn khối băng vĩnh cửu hạng nặng nện vỡ phòng tuyến Boss từ xa 28m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "lollipop_sky", 2: "unicorn_pastel", 3: "void_core", 4: "starlight_blue"},
                EMI_AURORA_VIOLET,
                {"barrels": 1, "dome_r": 7.4, "barrel_style": "mortar", "relief": RELIEF_SCALES},
                yaw=26.0, tilt=3.0, pitch=17.0,
            ),
        },
        {
            "id": "turret_subzero_arc_spire",
            "name": "Trạm Phóng Hồ Quang Âm Độ",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 69,
            "range": 28.0,
            "proj_speed": 39.0,
            "knockback": 6.8,
            "cooldown": 0.46,
            "mana_cost": 17,
            "glow": [0.40, 1.0, 0.78],
            "held_style": "heavy",
            "desc": "69 Sát thương Tháp Pháo (17 MP) — Cuộn dây làm lạnh siêu dẫn phóng chuỗi hồ quang băng giá tự động săn mục tiêu tầm 28m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "jade", 2: "paladin_ivory", 3: "lime_core", 4: "chrono_navy"},
                EMI_AURORA_MINT,
                {"barrels": 2, "dome_r": 6.6, "barrel_style": "tesla", "relief": RELIEF_HARLEQUIN},
                yaw=-14.0, tilt=-6.0, pitch=15.0,
            ),
        },
        {
            "id": "turret_boreal_quad_lance",
            "name": "Pháo Đài Bốn Nòng Bắc Cực",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 72,
            "range": 29.0,
            "proj_speed": 40.0,
            "knockback": 7.2,
            "cooldown": 0.46,
            "mana_cost": 18,
            "glow": [0.96, 0.56, 1.0],
            "held_style": "heavy",
            "desc": "72 Sát thương Tháp Pháo (18 MP) — Bốn nòng băng tinh đồng bộ hỏa lực xả loạt mũi thương cực quang chuẩn xác tới 29m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "unicorn_pastel", 2: "solar_gold", 3: "magenta_core", 4: "aether_violet"},
                EMI_AURORA_PINK,
                {"barrels": 4, "dome_r": 6.8, "barrel_style": "default", "relief": RELIEF_BROCADE},
                yaw=12.0, tilt=7.0, pitch=14.0,
            ),
        },
        {
            "id": "turret_aurora_beam_pylon",
            "name": "Tháp Tia Cực Quang Tối Thượng",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 76,
            "range": 31.0,
            "proj_speed": 43.0,
            "knockback": 7.6,
            "cooldown": 0.44,
            "mana_cost": 19,
            "glow": [0.48, 1.0, 0.92],
            "held_style": "heavy",
            "desc": "76 Sát thương Tháp Pháo (19 MP) — Trụ pha lê cực quang bạch kim xoay hai vòng hội tụ chiếu luồng Laser hàn băng xuyên giáp 31m!",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "paladin_ivory", 2: "aether_cyan", 3: "cyan_core", 4: "starlight_blue"},
                EMI_ICE_CYAN,
                {},
                yaw=-24.0, tilt=-3.0, pitch=18.0,
                build_fn=_build_cryo_beam_pylon,
            ),
        },

        # ======================================================================
        # 2. ENGINEER RAILGUNS (7) — Cryo-Lances, Glacier Snipers, Nitrogen Carbines & Aurora Gauss (198..310 DPS)
        # ======================================================================
        {
            "id": "railgun_nitrogen_carbine",
            "name": "Súng Trường Nitơ Lỏng",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 52,
            "range": 25.0,
            "beam_range": 25.0,
            "proj_speed": 40.0,
            "knockback": 7.8,
            "cooldown": 0.50,
            "mana_cost": 11,
            "crit_bonus": 0.12,
            "kin_mode": "accel_lance",
            "glow": [0.38, 0.94, 1.0],
            "held_style": "raised",
            "desc": "52 Sát thương Đông Lạnh (11 MP · +12% Chí mạng) — Bình nitơ lỏng treo dưới nòng làm mát tức thì, phóng tia Laser hàn băng xuyên 25m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "silver", 2: "aether_cyan", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_nitrogen_cryo_carbine,
            ),
        },
        {
            "id": "railgun_frost_gauss",
            "name": "Súng Gia Tốc Băng Hàn",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 56,
            "range": 26.0,
            "beam_range": 26.0,
            "proj_speed": 42.0,
            "knockback": 8.6,
            "cooldown": 0.50,
            "mana_cost": 12,
            "crit_bonus": 0.14,
            "kin_mode": "accel_lance",
            "glow": [0.46, 0.86, 1.0],
            "held_style": "raised",
            "desc": "56 Sát thương Đông Lạnh (12 MP · +14% Chí mạng) — Ba cầu từ siêu lạnh tăng tốc mũi băng đâm thủng hàng ngũ địch xa 26m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "lollipop_sky", 2: "silver", 3: "cyan_core", 4: "hachiware_blue"},
                EMI_NITROGEN,
                {"coils": 3, "length": 25.6, "gun_style": "gauss", "relief": RELIEF_FLUTED_ARMOR},
                yaw=16.0, tilt=-42.0, pitch=14.0,
            ),
        },
        {
            "id": "railgun_glacier_sniper",
            "name": "Súng Bắn Tỉa Sông Băng",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 63,
            "range": 30.0,
            "beam_range": 30.0,
            "proj_speed": 46.0,
            "knockback": 9.2,
            "cooldown": 0.52,
            "mana_cost": 14,
            "crit_bonus": 0.20,
            "kin_mode": "accel_lance",
            "glow": [0.58, 0.96, 1.0],
            "held_style": "raised",
            "desc": "63 Sát thương Đông Lạnh (14 MP · +20% Chí mạng) — Ống ngắm tinh thể băng khóa chính xác điểm yếu Boss từ cự ly 30m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "glass_ice", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                EMI_FROST_WHITE,
                {"coils": 4, "length": 28.4, "gun_style": "sniper", "relief": RELIEF_SCALES},
                yaw=-12.0, tilt=-46.0, pitch=16.0,
            ),
        },
        {
            "id": "railgun_cryo_lance_mk3",
            "name": "Pháo Thương Đông Lạnh Cao Áp",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 64,
            "range": 28.0,
            "beam_range": 28.0,
            "proj_speed": 45.0,
            "knockback": 10.2,
            "cooldown": 0.50,
            "mana_cost": 15,
            "crit_bonus": 0.16,
            "kin_mode": "accel_lance",
            "glow": [0.40, 1.0, 0.78],
            "held_style": "raised",
            "desc": "64 Sát thương Đông Lạnh (15 MP · +16% Chí mạng) — Đầu nòng gắn mũi tinh thể lục bảo bắn chùm xung hàn băng đẩy lùi địch 28m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "chrono_teal", 2: "copper", 3: "lime_core", 4: "chrono_navy"},
                EMI_AURORA_MINT,
                {"coils": 3, "length": 27.2, "gun_style": "lance", "relief": RELIEF_VORONOI_BASALT},
                yaw=24.0, tilt=-34.0, pitch=13.0,
            ),
        },
        {
            "id": "railgun_permafrost_carbine",
            "name": "Đại Pháo Băng Vĩnh Cửu",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 71,
            "range": 29.0,
            "beam_range": 29.0,
            "proj_speed": 48.0,
            "knockback": 10.0,
            "cooldown": 0.50,
            "mana_cost": 16,
            "crit_bonus": 0.18,
            "kin_mode": "accel_lance",
            "glow": [0.78, 0.56, 1.0],
            "held_style": "raised",
            "desc": "71 Sát thương Đông Lạnh (16 MP · +18% Chí mạng) — Thân pháo nạp lõi băng vĩnh cửu xả tia từ trường tử anh xuyên giáp 29m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "aether_violet", 2: "paladin_ivory", 3: "void_core", 4: "rogue_indigo"},
                EMI_AURORA_VIOLET,
                {"coils": 4, "length": 25.2, "gun_style": "carbine", "relief": RELIEF_HARLEQUIN},
                yaw=-28.0, tilt=-38.0, pitch=15.0,
            ),
        },
        {
            "id": "railgun_boreal_gauss_rifle",
            "name": "Súng Điện Từ Cực Quang Bắc Cực",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 78,
            "range": 31.0,
            "beam_range": 31.0,
            "proj_speed": 51.0,
            "knockback": 10.8,
            "cooldown": 0.50,
            "mana_cost": 18,
            "crit_bonus": 0.22,
            "kin_mode": "accel_lance",
            "glow": [0.54, 1.0, 0.56],
            "held_style": "raised",
            "desc": "78 Sát thương Đông Lạnh (18 MP · +22% Chí mạng) — Bốn cuộn siêu dẫn cực quang gia tốc luồng băng xanh lục xuyên thủng Boss ở 31m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "emerald", 2: "silver", 3: "lime_core", 4: "chrono_teal"},
                EMI_AURORA_GREEN,
                {"coils": 4, "length": 28.0, "gun_style": "gauss", "relief": RELIEF_BROCADE},
                yaw=12.0, tilt=-48.0, pitch=17.0,
            ),
        },
        {
            "id": "railgun_aurora_prism_lance",
            "name": "Đại Pháo Thương Cực Quang Tối Tân",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 82,
            "range": 33.0,
            "beam_range": 33.0,
            "proj_speed": 54.0,
            "knockback": 11.6,
            "cooldown": 0.50,
            "mana_cost": 19,
            "crit_bonus": 0.24,
            "kin_mode": "accel_lance",
            "glow": [0.96, 0.54, 1.0],
            "held_style": "raised",
            "desc": "82 Sát thương Đông Lạnh (19 MP · +24% Chí mạng) — Tuyệt tác cánh băng bạch kim phóng mũi lao Laser cực quang xuyên phá 33m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "unicorn_pastel", 3: "magenta_core", 4: "starlight_blue"},
                EMI_AURORA_PINK,
                {},
                yaw=-18.0, tilt=-30.0, pitch=16.0,
                build_fn=_build_aurora_prism_lance,
            ),
        },

        # ======================================================================
        # 3. ENGINEER DRONES (6) — Frostbit Gyro, Glacier Wasp, Boreal Interceptor & Aurora Sentinels (dmg 50..72)
        # ======================================================================
        {
            "id": "drone_frostbit_gyro",
            "name": "Drone Con Quay Sương Giá",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 50,
            "range": 24.0,
            "proj_speed": 35.0,
            "knockback": 5.0,
            "cooldown": 0.42,
            "mana_cost": 13,
            "glow": [0.38, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "50 Sát thương Drone (13 MP) — Vòng con quay ba cánh phủ băng bay lượn hộ vệ và bắn gai sương giá chuẩn xác tầm 24m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"rotors": 3, "ring_r": 9.2, "drone_style": "gyro", "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=8.0, pitch=14.0,
            ),
        },
        {
            "id": "drone_glacier_wasp",
            "name": "Drone Ong Băng Sông Băng",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 54,
            "range": 25.0,
            "proj_speed": 37.0,
            "knockback": 5.4,
            "cooldown": 0.42,
            "mana_cost": 14,
            "glow": [0.56, 0.96, 1.0],
            "held_style": "heavy",
            "desc": "54 Sát thương Drone (14 MP) — Bốn cánh quạt hợp kim băng cùng kim chích nitơ lỏng lao bám sát và đâm xuyên giáp địch.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "glass_ice", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                EMI_FROST_WHITE,
                {"rotors": 4, "ring_r": 9.6, "drone_style": "wasp", "relief": RELIEF_CHITIN},
                yaw=22.0, tilt=-10.0, pitch=16.0,
            ),
        },
        {
            "id": "drone_boreal_interceptor",
            "name": "Drone Đánh Chặn Bắc Cực",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 58,
            "range": 26.0,
            "proj_speed": 39.0,
            "knockback": 5.8,
            "cooldown": 0.40,
            "mana_cost": 15,
            "glow": [0.40, 1.0, 0.78],
            "held_style": "heavy",
            "desc": "58 Sát thương Drone (15 MP) — Đôi khẩu súng băng gắn hông tăng tốc đánh chặn mục tiêu cơ động tầm 26m không ngừng nghỉ.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "jade", 2: "silver", 3: "lime_core", 4: "chrono_teal"},
                EMI_AURORA_MINT,
                {"rotors": 4, "ring_r": 9.8, "drone_style": "interceptor", "relief": RELIEF_HARLEQUIN},
                yaw=-12.0, tilt=-14.0, pitch=12.0,
            ),
        },
        {
            "id": "drone_snowflake_sentinel",
            "name": "Drone Bông Tuyết Hộ Vệ",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 63,
            "range": 27.0,
            "proj_speed": 40.0,
            "knockback": 6.2,
            "cooldown": 0.40,
            "mana_cost": 16,
            "glow": [0.46, 0.88, 1.0],
            "held_style": "heavy",
            "desc": "63 Sát thương Drone (16 MP) — Khung tinh thể sáu cánh hoa tuyết xoay tròn quét mục tiêu 360 độ và xả tia băng xuyên thấu.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "lollipop_sky", 2: "paladin_ivory", 3: "cyan_core", 4: "hachiware_blue"},
                EMI_NITROGEN,
                {},
                yaw=26.0, tilt=12.0, pitch=18.0,
                build_fn=_build_snowflake_sentinel_drone,
            ),
        },
        {
            "id": "drone_valkyrie_cryo_wing",
            "name": "Drone Cánh Băng Chiến Thần",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 67,
            "range": 28.0,
            "proj_speed": 42.0,
            "knockback": 6.6,
            "cooldown": 0.38,
            "mana_cost": 17,
            "glow": [0.80, 0.56, 1.0],
            "held_style": "heavy",
            "desc": "67 Sát thương Drone (17 MP) — Cặp cánh băng chiến thần lướt gió cực nhanh phóng song tia cực quang truy sát Boss khắp đấu trường.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "aether_violet", 2: "solar_gold", 3: "cyan_core", 4: "starlight_blue"},
                EMI_ICE_CYAN,
                {},
                yaw=-28.0, tilt=16.0, pitch=15.0,
                build_fn=_build_aurora_valkyrie_drone,
            ),
        },
        {
            "id": "drone_aurora_sentinel_orb",
            "name": "Drone Thiên Cầu Cực Quang",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 72,
            "range": 30.0,
            "proj_speed": 44.0,
            "knockback": 7.0,
            "cooldown": 0.38,
            "mana_cost": 19,
            "glow": [0.54, 1.0, 0.58],
            "held_style": "heavy",
            "desc": "72 Sát thương Drone (19 MP) — Thiên cầu bạch kim tích hợp bốn động cơ phản lực cực quang khóa mục tiêu và bắn Laser hàn băng tầm 30m!",
            "sculpt": _sculpt(
                "drone_core",
                {1: "paladin_ivory", 2: "emerald", 3: "lime_core", 4: "starlight_blue"},
                EMI_AURORA_GREEN,
                {"rotors": 4, "ring_r": 10.4, "drone_style": "sentinel", "relief": RELIEF_BROCADE},
                yaw=14.0, tilt=-18.0, pitch=17.0,
            ),
        },

        # ======================================================================
        # 4. ENGINEER TESLA (6) — Sub-Zero Superconductor Arcs, Cryo Inductors & Aurora Projectors (188.9..309.5 DPS)
        # ======================================================================
        {
            "id": "tesla_subzero_coil",
            "name": "Cuộn Siêu Dẫn Âm Độ",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 44,
            "range": 23.0,
            "proj_speed": 31.0,
            "knockback": 5.4,
            "cooldown": 0.36,
            "mana_cost": 10,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.38, 0.94, 1.0],
            "held_style": "raised",
            "desc": "44 Sát thương Hồ Quang (10 MP · 2 Tia) — Ba vòng dây siêu dẫn hạ nhiệt độ không phóng song tia sét băng xuyên phá tầm 23m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"rings": 3, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
            ),
        },
        {
            "id": "tesla_cryo_inductor",
            "name": "Bộ Cảm Ứng Cuộn Băng",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 38,
            "range": 24.0,
            "proj_speed": 32.0,
            "knockback": 5.8,
            "cooldown": 0.36,
            "mana_cost": 11,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.46, 0.88, 1.0],
            "held_style": "raised",
            "desc": "38 Sát thương Hồ Quang (11 MP · 3 Tia) — Hai trống tản nhiệt nitơ lỏng khuếch đại từ trường xả ba tia sét lạnh buốt tầm 24m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "glass_ice", 2: "copper", 3: "cyan_core", 4: "starlight_blue"},
                EMI_NITROGEN,
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0,
                build_fn=_build_cryo_coil_inductor,
            ),
        },
        {
            "id": "tesla_permafrost_arc",
            "name": "Súng Hồ Quang Băng Vĩnh Cửu",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 41,
            "range": 25.0,
            "proj_speed": 33.0,
            "knockback": 6.2,
            "cooldown": 0.35,
            "mana_cost": 12,
            "proj_count": 3,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.80, 0.56, 1.0],
            "held_style": "raised",
            "desc": "41 Sát thương Hồ Quang (12 MP · 3 Tia) — Bốn vòng tụ băng vĩnh cửu phóng ba luồng sét tử anh ziczac xuyên qua đội hình địch.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "unicorn_pastel", 2: "silver", 3: "void_core", 4: "aether_violet"},
                EMI_AURORA_VIOLET,
                {"rings": 4, "relief": RELIEF_HARLEQUIN},
                yaw=-26.0, tilt=-32.0, pitch=14.0,
            ),
        },
        {
            "id": "tesla_nitrogen_storm_gun",
            "name": "Pháo Bão Sét Nitơ Lỏng",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 43,
            "range": 26.0,
            "proj_speed": 35.0,
            "knockback": 6.8,
            "cooldown": 0.36,
            "mana_cost": 14,
            "proj_count": 4,
            "spread_deg": 15.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.40, 1.0, 0.80],
            "held_style": "raised",
            "desc": "43 Sát thương Hồ Quang (14 MP · 4 Tia) — Hai nòng làm lạnh nitơ lỏng bắn chùm bốn tia sét siêu dẫn nghiền nát giáp Boss!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "chrono_teal", 2: "gold", 3: "lime_core", 4: "chrono_navy"},
                EMI_AURORA_MINT,
                {},
                yaw=22.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_subzero_arc_cannon,
            ),
        },
        {
            "id": "tesla_boreal_superconductor",
            "name": "Máy Phóng Siêu Dẫn Bắc Cực",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 48,
            "range": 27.0,
            "proj_speed": 37.0,
            "knockback": 7.2,
            "cooldown": 0.36,
            "mana_cost": 15,
            "proj_count": 4,
            "spread_deg": 16.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.96, 0.54, 1.0],
            "held_style": "raised",
            "desc": "48 Sát thương Hồ Quang (15 MP · 4 Tia) — Cuộn siêu dẫn hoàn hảo ở nhiệt độ âm sâu trút lưới bốn tia sét hồng quang chói lòa.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "lollipop_sky", 2: "sakura_pink", 3: "magenta_core", 4: "starlight_blue"},
                EMI_AURORA_PINK,
                {"rings": 2, "relief": RELIEF_SCALES},
                yaw=-12.0, tilt=-46.0, pitch=16.0,
            ),
        },
        {
            "id": "tesla_aurora_storm_projector",
            "name": "Máy Chiếu Bão Cực Quang",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 46,
            "range": 29.0,
            "proj_speed": 40.0,
            "knockback": 8.0,
            "cooldown": 0.42,
            "mana_cost": 17,
            "proj_count": 5,
            "spread_deg": 18.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.54, 1.0, 0.62],
            "held_style": "raised",
            "desc": "46 Sát thương Hồ Quang (17 MP · 5 Tia) — Chảo pha lê cực quang hội tụ năng lượng phương Bắc giải phóng 5 luồng bão sét hủy diệt!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "lime_core", 4: "chrono_teal"},
                EMI_AURORA_GREEN,
                {},
                yaw=-28.0, tilt=-28.0, pitch=18.0,
                build_fn=_build_aurora_storm_projector,
            ),
        },

        # ======================================================================
        # 5. ENGINEER WRENCHES (6) — Cryo-Torque Spanners, Permafrost Ratchets & Boreal Calibrators (193.8..311.1 DPS)
        # ======================================================================
        {
            "id": "wrench_cryo_torque_spanner",
            "name": "Cờ Lê Lực Siết Đông Lạnh",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 62,
            "range": 3.9,
            "knockback": 8.0,
            "cooldown": 0.32,
            "mana_cost": 5,
            "glow": [0.38, 0.94, 1.0],
            "held_style": "tool",
            "desc": "62 Sát thương Kỹ Sư (5 MP) — Ngàm thép đông lạnh đập văng mục tiêu và lập tức ép xung toàn bộ Tháp Pháo lân cận (+55% tốc bắn 6 giây).",
            "sculpt": _sculpt(
                "wrench",
                {1: "silver", 2: "aether_cyan", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"jaw_span": 6.0, "length": 27.2, "double_end": False, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "wrench_frost_pipe_key",
            "name": "Cờ Lê Ống Dẫn Nitơ",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 66,
            "range": 4.0,
            "knockback": 8.6,
            "cooldown": 0.31,
            "mana_cost": 5,
            "glow": [0.46, 0.88, 1.0],
            "held_style": "tool",
            "desc": "66 Sát thương Kỹ Sư (5 MP) — Cờ lê hai đầu chuyên siết van nitơ lỏng vung nhanh và đồng bộ quá tải Tháp Pháo quanh chiến trường.",
            "sculpt": _sculpt(
                "wrench",
                {1: "glass_ice", 2: "copper", 3: "cyan_core", 4: "starlight_blue"},
                EMI_NITROGEN,
                {"jaw_span": 6.4, "length": 28.4, "double_end": True, "relief": RELIEF_SCALES},
                yaw=16.0, tilt=-44.0, pitch=14.0,
            ),
        },
        {
            "id": "wrench_permafrost_ratchet",
            "name": "Cờ Lê Bánh Cóc Băng Vĩnh Cửu",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 72,
            "range": 4.2,
            "knockback": 9.4,
            "cooldown": 0.30,
            "mana_cost": 6,
            "glow": [0.40, 1.0, 0.78],
            "held_style": "tool",
            "desc": "72 Sát thương Kỹ Sư (6 MP) — Đầu bánh cóc băng tinh kèm ống dẫn làm mát đập nát giáp địch và đẩy công suất Tháp Pháo cực đại.",
            "sculpt": _sculpt(
                "wrench",
                {1: "jade", 2: "silver", 3: "lime_core", 4: "chrono_teal"},
                EMI_AURORA_MINT,
                {},
                yaw=-30.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_cryo_ratchet_wrench,
            ),
        },
        {
            "id": "wrench_glacial_overclock",
            "name": "Cờ Lê Ép Xung Sông Băng",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 76,
            "range": 4.3,
            "knockback": 9.8,
            "cooldown": 0.29,
            "mana_cost": 7,
            "glow": [0.80, 0.56, 1.0],
            "held_style": "tool",
            "desc": "76 Sát thương Kỹ Sư (7 MP) — Ngàm lớn khảm tinh thể sông băng giáng đòn chấn động mạnh mẽ và nạp xung siêu dẫn cho Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "unicorn_pastel", 2: "gold", 3: "void_core", 4: "aether_violet"},
                EMI_AURORA_VIOLET,
                {"jaw_span": 7.2, "length": 29.4, "double_end": False, "relief": RELIEF_HARLEQUIN},
                yaw=22.0, tilt=-34.0, pitch=15.0,
            ),
        },
        {
            "id": "wrench_boreal_calibrator",
            "name": "Cờ Lê Hiệu Chỉnh Bắc Cực",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 80,
            "range": 4.5,
            "knockback": 10.2,
            "cooldown": 0.28,
            "mana_cost": 8,
            "glow": [0.96, 0.56, 1.0],
            "held_style": "tool",
            "desc": "80 Sát thương Kỹ Sư (8 MP) — Đầu âm thoa tinh chỉnh sóng cực quang đập tan phòng tuyến và khuếch đại tốc bắn Tháp Pháo tức thì!",
            "sculpt": _sculpt(
                "wrench",
                {1: "lollipop_sky", 2: "paladin_ivory", 3: "magenta_core", 4: "starlight_blue"},
                EMI_AURORA_PINK,
                {},
                yaw=-12.0, tilt=-46.0, pitch=17.0,
                build_fn=_build_boreal_calibrator_key,
            ),
        },
        {
            "id": "wrench_aurora_cryo_spanner",
            "name": "Cờ Lê Siêu Dẫn Cực Quang",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 84,
            "range": 4.6,
            "knockback": 10.8,
            "cooldown": 0.27,
            "mana_cost": 9,
            "glow": [0.54, 1.0, 0.62],
            "held_style": "tool",
            "desc": "84 Sát thương Kỹ Sư (9 MP) — Tuyệt tác cờ lê bạch kim hai đầu nạm lõi cực quang quật ngã Boss và ép xung toàn bộ hỏa lực cơ khí!",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "solar_gold", 3: "lime_core", 4: "chrono_navy"},
                EMI_AURORA_GREEN,
                {"jaw_span": 7.6, "length": 30.6, "double_end": True, "relief": RELIEF_BROCADE},
                yaw=26.0, tilt=-28.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 6. ENGINEER MINES (6) — Cryo-Freeze Sea-Mines, Nitrogen Shrapnel & Frost-Snare Mines (191.7..312.2 DPS)
        # ======================================================================
        {
            "id": "mine_cryo_freeze_orb",
            "name": "Thủy Lôi Đóng Băng Tức Thì",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 56,
            "range": 18.0,
            "proj_speed": 19.0,
            "knockback": 8.4,
            "cooldown": 0.48,
            "mana_cost": 9,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": [0.38, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "56 Sát thương Mìn Nổ (9 MP · 2 Quả) — Rải đôi thủy lôi 6 gai chứa lõi nitơ lỏng kích nổ làn sóng băng giá đóng cứng kẻ địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"spikes": 6, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=2.0, pitch=15.0,
            ),
        },
        {
            "id": "mine_nitrogen_shrapnel",
            "name": "Mìn Mảnh Vỡ Nitơ Lỏng",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 62,
            "range": 19.0,
            "proj_speed": 20.0,
            "knockback": 9.0,
            "cooldown": 0.46,
            "mana_cost": 10,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": [0.56, 0.96, 1.0],
            "held_style": "heavy",
            "desc": "62 Sát thương Mìn Nổ (10 MP · 2 Quả) — Trụ nén nitơ gắn sáu lưỡi băng sắc bén nổ tung bắn mảnh vỡ xuyên thủng đám đông.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "glass_ice", 2: "copper", 3: "cyan_core", 4: "starlight_blue"},
                EMI_FROST_WHITE,
                {},
                yaw=24.0, tilt=-8.0, pitch=13.0,
                build_fn=_build_nitrogen_shrapnel_mine,
            ),
        },
        {
            "id": "mine_glacier_frost_snare",
            "name": "Mìn Bẫy Sương Giá Sông Băng",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 62,
            "range": 20.0,
            "proj_speed": 21.0,
            "knockback": 9.6,
            "cooldown": 0.50,
            "mana_cost": 12,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.40, 1.0, 0.80],
            "held_style": "heavy",
            "desc": "62 Sát thương Mìn Nổ (12 MP · 3 Quả) — Bộ ba bẫy pha lê lơ lửng bung vòng sương giá vây khốn đường tiến công của quái vật.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "jade", 2: "paladin_ivory", 3: "lime_core", 4: "chrono_teal"},
                EMI_AURORA_MINT,
                {},
                yaw=-28.0, tilt=10.0, pitch=18.0,
                build_fn=_build_cryo_frost_snare_mine,
            ),
        },
        {
            "id": "mine_permafrost_cluster",
            "name": "Mìn Chùm Băng Vĩnh Cửu",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 69,
            "range": 20.0,
            "proj_speed": 21.0,
            "knockback": 10.4,
            "cooldown": 0.50,
            "mana_cost": 14,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.80, 0.56, 1.0],
            "held_style": "heavy",
            "desc": "69 Sát thương Mìn Nổ (14 MP · 3 Quả) — Chùm ba quả mìn 8 gai nhồi tinh thể băng vĩnh cửu tạo vụ nổ hàn băng dây chuyền cực mạnh.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "unicorn_pastel", 2: "gold", 3: "void_core", 4: "aether_violet"},
                EMI_AURORA_VIOLET,
                {"spikes": 8, "relief": RELIEF_SCALES},
                yaw=16.0, tilt=12.0, pitch=16.0,
            ),
        },
        {
            "id": "mine_boreal_cryo_charge",
            "name": "Thủy Lôi Xung Hàn Bắc Cực",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 74,
            "range": 21.0,
            "proj_speed": 22.0,
            "knockback": 11.0,
            "cooldown": 0.49,
            "mana_cost": 15,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.96, 0.56, 1.0],
            "held_style": "heavy",
            "desc": "74 Sát thương Mìn Nổ (15 MP · 3 Quả) — Ba khối cầu 5 gai bọc hợp kim phương Bắc giải phóng xung chấn băng quang diện rộng.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "lollipop_sky", 2: "sakura_pink", 3: "magenta_core", 4: "hachiware_blue"},
                EMI_AURORA_PINK,
                {"spikes": 5, "relief": RELIEF_HARLEQUIN},
                yaw=-14.0, tilt=-14.0, pitch=17.0,
            ),
        },
        {
            "id": "mine_aurora_zero_bomb",
            "name": "Thủy Lôi Độ Không Tuyệt Đối",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 78,
            "range": 22.0,
            "proj_speed": 23.0,
            "knockback": 11.8,
            "cooldown": 0.49,
            "mana_cost": 16,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [0.54, 1.0, 0.60],
            "held_style": "heavy",
            "desc": "78 Sát thương Mìn Nổ (16 MP · 3 Quả) — Bộ ba thủy lôi 10 gai bạch kim nén nhiệt độ không tuyệt đối đánh sập mọi lớp giáp Boss!",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "paladin_ivory", 2: "solar_gold", 3: "lime_core", 4: "starlight_blue"},
                EMI_AURORA_GREEN,
                {"spikes": 10, "relief": RELIEF_BROCADE},
                yaw=28.0, tilt=-6.0, pitch=19.0,
            ),
        },

        # ======================================================================
        # 7. ENGINEER DRILLS & ICE-BREAKERS (4) — kind: "pickaxe", power: 135, 148, 162, 175 | combat dmg 30..40 (157.9..200 DPS)
        # ======================================================================
        {
            "id": "drill_cryo_ice_auger",
            "name": "Mũi Khoan Xoắn Phá Băng",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 135,
            "mine_dps": 186.0,
            "damage": 30,
            "range": 3.6,
            "knockback": 6.0,
            "cooldown": 0.19,
            "glow": [0.38, 0.94, 1.0],
            "held_style": "tool",
            "desc": "Sức đào 135 (Tốc phá đá 186/giây) — Mũi khoan 4 rãnh chạy Tua-Bin nitơ cắt xuyên lớp băng dày và tầng quặng cứng nhanh gọn.",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"flutes": 4, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "pickaxe_glacier_icebreaker",
            "name": "Cúp Phá Băng Sông Băng",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 148,
            "mine_dps": 208.0,
            "damage": 34,
            "range": 3.8,
            "knockback": 6.6,
            "cooldown": 0.20,
            "glow": [0.56, 0.96, 1.0],
            "held_style": "tool",
            "desc": "Sức đào 148 (Tốc phá đá 208/giây) — Lưỡi cúp đôi rèn từ tinh thể sông băng bổ vỡ mạch đá cổ đại và địa tầng đông cứng dễ dàng.",
            "sculpt": _sculpt(
                "pickaxe",
                {1: "glass_ice", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                EMI_FROST_WHITE,
                {"span": 12.6, "relief": RELIEF_VORONOI_BASALT},
                yaw=18.0, tilt=-42.0, pitch=15.0,
            ),
        },
        {
            "id": "drill_permafrost_twin_bore",
            "name": "Máy Khoan Đôi Băng Vĩnh Cửu",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 162,
            "mine_dps": 232.0,
            "damage": 37,
            "range": 3.9,
            "knockback": 7.0,
            "cooldown": 0.20,
            "glow": [0.40, 1.0, 0.80],
            "held_style": "tool",
            "desc": "Sức đào 162 (Tốc phá đá 232/giây) — Cặp mũi xoắn ngược chiều đẩy bằng Pít-Tông hàn băng nghiền nát mọi khối khoáng thạch cứng!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "jade", 2: "paladin_ivory", 3: "lime_core", 4: "chrono_teal"},
                EMI_AURORA_MINT,
                {},
                yaw=-12.0, tilt=-46.0, pitch=14.0,
                build_fn=_build_cryo_twin_auger_breaker,
            ),
        },
        {
            "id": "drill_aurora_thermal_cutter",
            "name": "Mũi Cắt Laser Cực Quang",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 175,
            "mine_dps": 258.0,
            "damage": 40,
            "range": 4.1,
            "knockback": 7.4,
            "cooldown": 0.20,
            "glow": [0.80, 0.56, 1.0],
            "held_style": "tool",
            "desc": "Sức đào 175 (Tốc phá đá 258/giây) — Mũi cắt 7 rãnh bạch kim hội tụ tia Laser cực quang xẻ ngọt tầng băng vĩnh cửu sâu nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "paladin_ivory", 2: "unicorn_pastel", 3: "void_core", 4: "aether_violet"},
                EMI_AURORA_VIOLET,
                {"flutes": 7, "relief": RELIEF_BROCADE},
                yaw=24.0, tilt=-32.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 8. MELEE WAVE — FROSTWYVERN, VALKYRIE, BOREAL & PERMAFROST (4) — 215.6..311.1 DPS (blade_w >= 4.5)
        # ======================================================================
        {
            "id": "sword_boreal_frost_sabre",
            "name": "Quân Đao Băng Tuyết Bắc Cực",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 40,
            "range": 3.7,
            "proj_speed": 29.0,
            "knockback": 8.0,
            "cooldown": 0.32,
            "proj_count": 1,
            "kin_mode": "zigzag_bolt",
            "glow": [0.38, 0.94, 1.0],
            "held_style": "tool",
            "desc": "40 Sát thương Cận Chiến — Lưỡi đao cong phủ sương giá chém chớp nhoáng và phóng luồng sóng băng ziczac xuyên mục tiêu.",
            "sculpt": _sculpt(
                "sword",
                {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"blade_w": 4.8, "length": 34.4, "guard_span": 2.2, "curve": 4.6, "gear_guard": False, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-40.0, pitch=13.0,
            ),
        },
        {
            "id": "sword_frostwyvern_claymore",
            "name": "Đại Kiếm Băng Long Bắc Cực",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 39,
            "range": 4.1,
            "proj_speed": 27.0,
            "knockback": 10.6,
            "cooldown": 0.39,
            "proj_count": 2,
            "spread_deg": 13.0,
            "kin_mode": "straight",
            "glow": [0.58, 0.96, 1.0],
            "held_style": "tool",
            "desc": "39 Sát thương Cận Chiến (2 Sóng Băng) — Lưỡi đại kiếm rèn từ vảy băng long rộng bản quét cặp sóng kiếm lạnh giá càn quét kẻ thù.",
            "sculpt": _sculpt(
                "sword",
                {1: "glass_ice", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                EMI_FROST_WHITE,
                {"blade_w": 5.2, "length": 36.2, "guard_span": 2.7, "curve": 0.0, "gear_guard": False, "relief": RELIEF_SCALES},
                yaw=16.0, tilt=-34.0, pitch=14.0,
            ),
        },
        {
            "id": "sword_glacial_valkyrie_blade",
            "name": "Thanh Kiếm Nữ Thần Sông Băng",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 41,
            "range": 4.0,
            "proj_speed": 31.0,
            "knockback": 9.2,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "accel_lance",
            "glow": [0.96, 0.56, 1.0],
            "held_style": "tool",
            "desc": "41 Sát thương Cận Chiến (2 Tia Kiếm) — Chắn tay cánh băng nữ thần hội tụ hào quang phương Bắc phóng song kiếm khí gia tốc cực nhanh!",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "unicorn_pastel", 3: "magenta_core", 4: "aether_violet"},
                EMI_AURORA_PINK,
                {},
                yaw=-12.0, tilt=-46.0, pitch=16.0,
                build_fn=_build_valkyrie_frost_blade,
            ),
        },
        {
            "id": "sword_permafrost_greatsword",
            "name": "Trọng Kiếm Băng Vĩnh Cửu",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 46,
            "range": 4.3,
            "proj_speed": 31.0,
            "knockback": 11.2,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "sine_slither",
            "glow": [0.50, 1.0, 0.68],
            "held_style": "tool",
            "desc": "46 Sát thương Cận Chiến (2 Sóng Cực Quang) — Trọng kiếm bản lớn khảm bánh răng siêu lạnh xả đôi sóng năng lượng cực quang chẻ đôi giáp Boss!",
            "sculpt": _sculpt(
                "sword",
                {1: "lollipop_sky", 2: "solar_gold", 3: "lime_core", 4: "chrono_teal"},
                EMI_AURORA_GREEN,
                {"blade_w": 5.6, "length": 37.0, "guard_span": 2.9, "curve": 0.0, "gear_guard": True, "relief": RELIEF_BROCADE},
                yaw=24.0, tilt=-30.0, pitch=15.0,
            ),
        },

        # ======================================================================
        # 9. RANGER — ICICLE BOW, FROST-BOLT CROSSBOW, BOREAL SNOW-BOW & AURORA SNIPER CARBINE (4) — 206.3..309.1 DPS
        # ======================================================================
        {
            "id": "bow_icicle_compound",
            "name": "Cung Ròng Rọc Mũi Băng",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 42,
            "range": 23.0,
            "proj_speed": 32.0,
            "knockback": 5.6,
            "cooldown": 0.32,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.14,
            "kin_mode": "straight",
            "glow": [0.38, 0.94, 1.0],
            "held_style": "raised",
            "desc": "42 Sát thương Xạ Thủ (2 Tên · +14% Chí mạng) — Ròng rọc đông lạnh tăng lực căng dây bắn đôi mũi tên băng nhọn xuyên thấu tầm 23m.",
            "sculpt": _sculpt(
                "bow",
                {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"arch": 9.8, "compound": True, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-36.0, pitch=12.0, icon_fill=26.0,
            ),
        },
        {
            "id": "crossbow_frostbolt_repeater",
            "name": "Nỏ Liên Thanh Băng Tiễn",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 46,
            "range": 24.0,
            "proj_speed": 35.0,
            "knockback": 6.2,
            "cooldown": 0.30,
            "proj_count": 2,
            "spread_deg": 7.0,
            "crit_bonus": 0.16,
            "kin_mode": "accel_lance",
            "glow": [0.58, 0.96, 1.0],
            "held_style": "raised",
            "desc": "46 Sát thương Xạ Thủ (2 Tiễn · +16% Chí mạng) — Cơ cấu tự nạp băng tiễn bắn liên thanh hai mũi tên hàn băng gia tốc siêu nhanh.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "glass_ice", 2: "gold", 3: "cyan_core", 4: "birch_wood"},
                EMI_FROST_WHITE,
                {"span": 12.6, "relief": RELIEF_HARLEQUIN},
                yaw=18.0, tilt=-40.0, pitch=14.0,
            ),
        },
        {
            "id": "bow_boreal_snow_recurve",
            "name": "Thần Cung Tuyết Sơn Bắc Cực",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 39,
            "range": 26.0,
            "proj_speed": 38.0,
            "knockback": 6.4,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.18,
            "kin_mode": "sine_slither",
            "glow": [0.80, 0.56, 1.0],
            "held_style": "raised",
            "desc": "39 Sát thương Xạ Thủ (3 Tên · +18% Chí mạng) — Cánh cung uốn cong tinh khiết bắn ba mũi tên tuyết lượn sóng băng giá săn mục tiêu.",
            "sculpt": _sculpt(
                "bow",
                {1: "paladin_ivory", 2: "unicorn_pastel", 3: "void_core", 4: "aether_violet"},
                EMI_AURORA_VIOLET,
                {"arch": 10.8, "compound": False, "relief": RELIEF_BROCADE},
                yaw=-14.0, tilt=-44.0, pitch=16.0, icon_fill=26.0,
            ),
        },
        {
            "id": "carbine_aurora_sniper",
            "name": "Súng Săn Bắn Tỉa Cực Quang",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 43,
            "range": 29.0,
            "proj_speed": 42.0,
            "knockback": 6.8,
            "cooldown": 0.33,
            "proj_count": 3,
            "spread_deg": 8.0,
            "crit_bonus": 0.22,
            "kin_mode": "accel_lance",
            "glow": [0.50, 1.0, 0.66],
            "held_style": "raised",
            "desc": "43 Sát thương Xạ Thủ (3 Phát · +22% Chí mạng) — Súng săn báng gỗ bạch dương gắn cánh cung tinh thể xả loạt ba tia cực quang tầm 29m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "jade", 2: "solar_gold", 3: "lime_core", 4: "birch_wood"},
                EMI_AURORA_GREEN,
                {},
                yaw=24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_ranger_boreal_rifle,
            ),
        },

        # ======================================================================
        # 10. MAGE — PERMAFROST GRIMOIRE, CRYO CONDENSER & BOREAL ASTROLABE (3) — 212.5..308.3 DPS
        # ======================================================================
        {
            "id": "tome_permafrost_grimoire",
            "name": "Ma Thư Băng Vĩnh Cửu",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 44,
            "range": 22.0,
            "proj_speed": 27.0,
            "knockback": 5.8,
            "cooldown": 0.32,
            "mana_cost": 11,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "homing",
            "glow": [0.38, 0.90, 1.0],
            "held_style": "heavy",
            "desc": "44 Sát thương Phép (11 MP · 2 Cầu Truy Kích) — Cổ thư khắc băng chú Bắc Cực phóng cặp cầu sương giá tự tìm diệt mục tiêu.",
            "sculpt": _sculpt(
                "tome",
                {1: "starlight_blue", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_NITROGEN,
                {"relief": RELIEF_BROCADE},
                yaw=-20.0, tilt=6.0, pitch=14.0,
            ),
        },
        {
            "id": "staff_cryo_condenser",
            "name": "Trượng Ngưng Tụ Đông Lạnh",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 38,
            "range": 24.0,
            "proj_speed": 30.0,
            "knockback": 6.2,
            "cooldown": 0.37,
            "mana_cost": 13,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.38, 0.96, 1.0],
            "held_style": "raised",
            "desc": "38 Sát thương Phép (13 MP · 3 Tia) — Song trụ tụ hàn mạ đồng đông đặc hơi ẩm thành ba tia băng sét sắc lẹm tầm 24m.",
            "sculpt": _sculpt(
                "staff",
                {1: "aether_cyan", 2: "copper", 3: "cyan_core", 4: "chrono_teal"},
                EMI_ICE_CYAN,
                {"head_r": 6.0, "staff_style": "condenser", "relief": RELIEF_HARLEQUIN},
                yaw=18.0, tilt=-40.0, pitch=14.0,
            ),
        },
        {
            "id": "staff_boreal_astrolabe",
            "name": "Quyền Trượng Tinh Bàn Bắc Cực",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 47,
            "range": 26.0,
            "proj_speed": 33.0,
            "knockback": 7.0,
            "cooldown": 0.36,
            "mana_cost": 16,
            "proj_count": 3,
            "spread_deg": 11.0,
            "kin_mode": "sine_slither",
            "glow": [0.50, 1.0, 0.72],
            "held_style": "raised",
            "desc": "47 Sát thương Phép (16 MP · 3 Tia) — Tinh bàn bạch kim viền vàng ròng hội tụ ánh sáng cực quang phóng ba luồng băng năng xuyên giáp!",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "solar_gold", 3: "lime_core", 4: "starlight_blue"},
                EMI_AURORA_MINT,
                {"head_r": 6.3, "staff_style": "astrolabe", "relief": RELIEF_FLUTED_ARMOR},
                yaw=-24.0, tilt=-34.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 11. SUMMONER — 2x FROSTBITE WHIPS + 1x FROST-WASP SWARM STAFF (3)
        # ======================================================================
        {
            "id": "whip_frostbite_lash",
            "name": "Roi Băng Giá Cắn Xé",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 42,
            "range": 5.4,
            "proj_speed": 29.0,
            "knockback": 6.2,
            "cooldown": 0.32,
            "glow": [0.46, 0.96, 1.0],
            "held_style": "tool",
            "desc": "42 Sát thương Triệu Hồi — Quất dải dây băng bạc khắc Ấn Tập Trung (+20% sát thương Triệu Hồi 5 giây) và phóng tia truy kích.",
            "sculpt": _sculpt(
                "whip",
                {1: "glass_ice", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"relief": RELIEF_FLUTED_ARMOR},
                yaw=-24.0, tilt=-28.0, pitch=14.0,
            ),
        },
        {
            "id": "whip_boreal_icicle_chain",
            "name": "Roi Xích Mũi Băng Bắc Cực",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 54,
            "range": 5.8,
            "proj_speed": 32.0,
            "knockback": 7.0,
            "cooldown": 0.30,
            "glow": [0.80, 0.56, 1.0],
            "held_style": "tool",
            "desc": "54 Sát thương Triệu Hồi — Roi hai nhánh gắn gai băng cực quang quất rộng 5.8m, chỉ huy toàn bộ đàn ong và drone dồn hỏa lực vào Boss!",
            "sculpt": _sculpt(
                "whip",
                {1: "unicorn_pastel", 2: "jade", 3: "void_core", 4: "aether_violet"},
                EMI_AURORA_VIOLET,
                {},
                yaw=26.0, tilt=26.0, pitch=15.0,
                build_fn=_build_frostbite_chain_whip,
            ),
        },
        {
            "id": "staff_frost_wasp_swarm",
            "name": "Gậy Triệu Hồi Đàn Ong Băng",
            "kind": "summoner_bee",
            "weapon_class": "summoner",
            "damage": 58,
            "range": 23.0,
            "proj_speed": 31.0,
            "knockback": 5.6,
            "cooldown": 0.21,
            "mana_cost": 13,
            "max_summons": 6,
            "glow": [0.46, 0.98, 0.94],
            "held_style": "raised",
            "desc": "58 Sát thương Triệu Hồi (13 MP · Tối đa 6 Ong) — Triệu hồi đàn ong băng Bắc Cực cánh pha lê bám đuổi và châm chích mục tiêu không ngừng!",
            "sculpt": _sculpt(
                "staff",
                {1: "lollipop_sky", 2: "solar_gold", 3: "cyan_core", 4: "chrono_teal"},
                EMI_FROST_WHITE,
                {"head_r": 6.6, "staff_style": "hornet", "relief": RELIEF_CHITIN},
                yaw=-26.0, tilt=-38.0, pitch=16.0, icon_fill=27.2,
            ),
        },

        # ======================================================================
        # 12. ROGUE — GLACIAL FANG DAGGERS & SNOWFLAKE SERRATED CHAKRAM (3) — 214.8..310.7 DPS
        # ======================================================================
        {
            "id": "dagger_glacial_fang",
            "name": "Đoản Kiếm Nanh Băng Giá",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 40,
            "range": 20.0,
            "proj_speed": 35.0,
            "knockback": 5.2,
            "cooldown": 0.27,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.18,
            "kin_mode": "straight",
            "glow": [0.38, 0.94, 1.0],
            "held_style": "tool",
            "desc": "40 Sát thương Sát Thủ (2 Phi Đao · +18% Chí mạng) — Cặp chủy thủ nanh băng phóng tốc độ cao, kích hoạt Đòn Ẩn Thân nhân đôi sát thương.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "glass_ice", 2: "aether_cyan", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"is_chakram": False, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "chakram_snowflake_serrated",
            "name": "Luân Đao Bông Tuyết Răng Cưa",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 47,
            "range": 22.0,
            "proj_speed": 33.0,
            "knockback": 6.4,
            "cooldown": 0.28,
            "proj_count": 2,
            "spread_deg": 11.0,
            "crit_bonus": 0.20,
            "kin_mode": "boomerang",
            "glow": [0.58, 0.96, 1.0],
            "held_style": "heavy",
            "desc": "47 Sát thương Sát Thủ (2 Luân Đao · +20% Chí mạng) — Vành răng cưa hình bông tuyết xoáy quay về chém xuyên hàng ngũ địch cả hai chiều.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "paladin_ivory", 2: "lollipop_sky", 3: "cyan_core", 4: "starlight_blue"},
                EMI_FROST_WHITE,
                {"is_chakram": True, "relief": RELIEF_HARLEQUIN},
                yaw=-16.0, tilt=8.0, pitch=16.0,
            ),
        },
        {
            "id": "dagger_aurora_frost_sai",
            "name": "Song Đao Móng Băng Cực Quang",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 46,
            "range": 23.0,
            "proj_speed": 39.0,
            "knockback": 6.0,
            "cooldown": 0.28,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.24,
            "kin_mode": "zigzag_bolt",
            "glow": [0.46, 1.0, 0.72],
            "held_style": "tool",
            "desc": "46 Sát thương Sát Thủ (3 Phi Đao · +24% Chí mạng) — Chủy thủ ba ngạnh móng băng phóng đường ziczac cực quang đánh úp chí mạng cực nhanh!",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "jade", 2: "silver", 3: "lime_core", 4: "chrono_teal"},
                EMI_AURORA_MINT,
                {},
                yaw=22.0, tilt=-44.0, pitch=14.0,
                build_fn=_build_cryo_twin_icicle_fang,
            ),
        },

        # ======================================================================
        # 13. PALADIN — FROST-GIANT WARHAMMER, VALKYRIE SKADI LANCE & AURORA MAUL (3) — 215.8..305.6 DPS
        # ======================================================================
        {
            "id": "hammer_frost_giant_warhammer",
            "name": "Chiến Chùy Khổng Lồ Băng Giá",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 46,
            "range": 17.0,
            "proj_speed": 26.0,
            "knockback": 11.0,
            "cooldown": 0.38,
            "mana_cost": 9,
            "glow": [0.38, 0.94, 1.0],
            "held_style": "tool",
            "desc": "46 Sát thương Thánh Kỵ Sĩ (9 MP) — Đầu búa khổng lồ băng giá giáng sấm mở Vòng Thánh Địa hồi máu và bắn thương băng xuyên địch.",
            "sculpt": _sculpt(
                "hammer",
                {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"head_w": 16.4, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
            ),
        },
        {
            "id": "lance_valkyrie_skadi_glacial",
            "name": "Băng Thương Nữ Thần Skadi",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 51,
            "range": 4.9,
            "proj_speed": 30.0,
            "knockback": 11.8,
            "cooldown": 0.37,
            "mana_cost": 11,
            "glow": [0.58, 0.96, 1.0],
            "held_style": "tool",
            "desc": "51 Sát thương Thánh Kỵ Sĩ (11 MP) — Mũi thương pha lê của nữ thần Skadi đâm xung kích hất văng kẻ địch và trải Thánh Địa băng quang.",
            "sculpt": _sculpt(
                "lance",
                {1: "paladin_ivory", 2: "gold", 3: "cyan_core", 4: "starlight_blue"},
                EMI_FROST_WHITE,
                {"relief": RELIEF_SCALES},
                yaw=18.0, tilt=-42.0, pitch=14.0,
            ),
        },
        {
            "id": "hammer_aurora_paladin_maul",
            "name": "Thánh Chùy Cực Quang Thần Điện",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 62,
            "range": 19.0,
            "proj_speed": 30.0,
            "knockback": 12.6,
            "cooldown": 0.36,
            "mana_cost": 13,
            "glow": [0.54, 1.0, 0.68],
            "held_style": "tool",
            "desc": "62 Sát thương Thánh Kỵ Sĩ (13 MP) — Đại chùy cánh vàng bọc trụ pha lê cực quang giáng đòn phán quyết và triệu hồi Thánh Địa bảo hộ!",
            "sculpt": _sculpt(
                "hammer",
                {1: "unicorn_pastel", 2: "solar_gold", 3: "lime_core", 4: "chrono_teal"},
                EMI_AURORA_GREEN,
                {},
                yaw=-28.0, tilt=-40.0, pitch=16.0,
                build_fn=_build_aurora_paladin_maul,
            ),
        },

        # ======================================================================
        # 14. BARD — BOREAL RESONATOR LUTE & CRYSTAL ICICLE HARP (2) — 240.0..308.3 DPS
        # ======================================================================
        {
            "id": "lute_boreal_resonator",
            "name": "Đàn Tỳ Bà Cộng Hưởng Bắc Cực",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 46,
            "range": 21.0,
            "proj_speed": 26.0,
            "knockback": 5.6,
            "cooldown": 0.30,
            "mana_cost": 9,
            "proj_count": 2,
            "spread_deg": 11.0,
            "glow": [0.46, 0.92, 1.0],
            "held_style": "heavy",
            "desc": "46 Sát thương Nhạc Sư (9 MP · 2 Nốt) — Hộp đàn băng lam cộng hưởng ngân vang hai nốt nhạc xuyên giáp và luân chuyển 3 hào quang cổ vũ.",
            "sculpt": _sculpt(
                "instrument",
                {1: "lollipop_sky", 2: "gold", 3: "cyan_core", 4: "birch_wood"},
                EMI_ICE_CYAN,
                {"is_harp": False, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=-12.0, pitch=14.0,
            ),
        },
        {
            "id": "harp_crystal_icicle",
            "name": "Đàn Hạc Pha Lê Băng Tuyết",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 47,
            "range": 23.0,
            "proj_speed": 29.0,
            "knockback": 6.4,
            "cooldown": 0.36,
            "mana_cost": 12,
            "proj_count": 3,
            "spread_deg": 13.0,
            "glow": [0.82, 0.58, 1.0],
            "held_style": "heavy",
            "desc": "47 Sát thương Nhạc Sư (12 MP · 3 Nốt) — Khung đàn pha lê căng dây băng thanh khiết tấu khúc giao hưởng cực quang tiếp sức toàn đội!",
            "sculpt": _sculpt(
                "instrument",
                {1: "glass_ice", 2: "unicorn_pastel", 3: "void_core", 4: "starlight_blue"},
                EMI_AURORA_VIOLET,
                {"is_harp": True, "relief": RELIEF_BROCADE},
                yaw=18.0, tilt=8.0, pitch=12.0,
            ),
        },

        # ======================================================================
        # 15. ALCHEMIST — LIQUID-NITROGEN GRENADE-ALEMBICS (2) — 238.7..308.8 DPS
        # ======================================================================
        {
            "id": "flask_liquid_nitrogen_bomb",
            "name": "Bình Lựu Đạn Nitơ Lỏng",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 47,
            "range": 19.0,
            "proj_speed": 22.0,
            "knockback": 6.8,
            "cooldown": 0.31,
            "proj_count": 2,
            "glow": [0.38, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "47 Sát thương Giả Kim (2 Bình) — Bình lồng thép chứa nitơ lỏng sôi lạnh nảy bật hai lần làm giòn vỡ giáp kẻ địch diện rộng.",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "glass_ice"},
                EMI_ICE_CYAN,
                {"shape": "erlenmeyer"},
                yaw=-18.0, tilt=6.0, pitch=14.0,
            ),
        },
        {
            "id": "flask_aurora_cryo_alembic",
            "name": "Bình Chưng Cất Băng Cực Quang",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 51,
            "range": 20.0,
            "proj_speed": 23.5,
            "knockback": 7.6,
            "cooldown": 0.34,
            "proj_count": 3,
            "glow": [0.46, 1.0, 0.74],
            "held_style": "heavy",
            "desc": "51 Sát thương Giả Kim (3 Bình) — Bộ ba bình hình thoi chứa tinh chất băng cực quang nổ nảy dây chuyền đóng băng cả đội hình Boss!",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "jade", 2: "solar_gold", 3: "lime_core", 4: "lollipop_sky"},
                EMI_AURORA_MINT,
                {"shape": "diamond"},
                yaw=22.0, tilt=-8.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 16. REAPER — BRIGHT ICE-SILVER & AURORA GLACIAL SCYTHES (2) — 244.4..308.6 DPS
        # ======================================================================
        {
            "id": "scythe_glacial_frost_reaper",
            "name": "Lưỡi Hái Sông Băng Lạnh Lẽo",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 49,
            "range": 4.5,
            "proj_speed": 26.0,
            "knockback": 8.8,
            "cooldown": 0.36,
            "glow": [0.38, 0.96, 1.0],
            "held_style": "tool",
            "desc": "49 Sát thương Tử Thần — Lưỡi liềm bạc băng sáng loáng viền lam ngọc quét vòng 360 độ và ném lưỡi hái sương giá xoay hồi về tay.",
            "sculpt": _sculpt(
                "scythe",
                {1: "silver", 2: "aether_cyan", 3: "cyan_core", 4: "starlight_blue"},
                EMI_ICE_CYAN,
                {"relief": RELIEF_GEL_CAUSTIC},
                yaw=-22.0, tilt=-30.0, pitch=13.0, icon_fill=27.0,
            ),
        },
        {
            "id": "scythe_aurora_frost_halberd",
            "name": "Song Liêm Băng Cực Quang",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 60,
            "range": 4.7,
            "proj_speed": 29.0,
            "knockback": 9.8,
            "cooldown": 0.35,
            "glow": [0.82, 0.56, 1.0],
            "held_style": "tool",
            "desc": "60 Sát thương Tử Thần — Đại liêm đôi bạch kim khảm tinh thể tím cực quang gặt linh hồn băng giá và phóng vầng trăng hàn quang hồi chuyển!",
            "sculpt": _sculpt(
                "scythe",
                {1: "paladin_ivory", 2: "unicorn_pastel", 3: "void_core", 4: "chrono_teal"},
                EMI_AURORA_VIOLET,
                {},
                yaw=24.0, tilt=24.0, pitch=16.0,
                build_fn=_build_aurora_glacial_halberd_scythe,
            ),
        },

        # ======================================================================
        # 17. CHRONOMANCER — FROZEN-TIME ASTROLABE ORBS (2) — 238.7..308.8 DPS
        # ======================================================================
        {
            "id": "orb_frozen_time_astrolabe",
            "name": "Tinh Bàn Ngưng Đọng Thời Gian",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 49,
            "range": 22.0,
            "proj_speed": 28.0,
            "knockback": 6.4,
            "cooldown": 0.31,
            "mana_cost": 11,
            "proj_count": 2,
            "spread_deg": 10.0,
            "glow": [0.38, 0.94, 1.0],
            "held_style": "heavy",
            "desc": "49 Sát thương Thời Không (11 MP · 2 Tia Truy Kích) — Tinh bàn đóng băng nhịp thời gian làm chậm kẻ địch diện rộng 3 giây và hồi chiêu Lướt.",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "aether_cyan", 2: "silver", 3: "cyan_core", 4: "chrono_navy"},
                EMI_ICE_CYAN,
                {"relief": RELIEF_GEL_CAUSTIC},
                yaw=-20.0, tilt=4.0, pitch=14.0,
            ),
        },
        {
            "id": "orb_boreal_frost_hourglass",
            "name": "Thiên Cầu Đồng Hồ Băng Bắc Cực",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 55,
            "range": 24.0,
            "proj_speed": 31.0,
            "knockback": 7.4,
            "cooldown": 0.34,
            "mana_cost": 14,
            "proj_count": 3,
            "spread_deg": 12.0,
            "glow": [0.82, 0.56, 1.0],
            "held_style": "heavy",
            "desc": "55 Sát thương Thời Không (14 MP · 3 Tia Truy Kích) — Đồng hồ cát pha lê giữa vòng cực quang đông cứng dòng chảy thời gian và phóng 3 lưỡi quang truy sát Boss!",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "unicorn_pastel", 2: "solar_gold", 3: "void_core", 4: "starlight_blue"},
                EMI_AURORA_VIOLET,
                {},
                yaw=24.0, tilt=-10.0, pitch=18.0,
                build_fn=_build_boreal_hourglass_astrolabe,
            ),
        },
    ]

    recipes: list[dict[str, Any]] = [
        # 1. Engineer Turrets (7)
        _rec("turret_cryo_nitrogen_sentry", {"mat_cryo_ingot": 7, "mat_coolant_valve": 4, "mat_cryo_servo": 2, "mat_frost_capacitor": 2}),
        _rec("turret_frost_gatling_pod", {"mat_cryo_ingot": 8, "mat_glacial_plate": 4, "mat_cryo_servo": 3, "mat_brass_gear": 4}),
        _rec("turret_glacial_twin_cannon", {"mat_cryo_ingot": 8, "mat_coolant_valve": 5, "mat_permafrost_crystal": 3, "mat_glacial_plate": 4}),
        _rec("turret_permafrost_mortar", {"mat_cryo_ingot": 9, "mat_permafrost_crystal": 5, "mat_glacial_plate": 5, "mat_coolant_valve": 4}, "station_furnace"),
        _rec("turret_subzero_arc_spire", {"mat_cryo_ingot": 9, "mat_frost_capacitor": 5, "mat_aurora_circuit": 4, "mat_superconductor_ring": 3, "item_bar_aether": 6}, "station_altar"),
        _rec("turret_boreal_quad_lance", {"mat_cryo_ingot": 10, "mat_boreal_lens": 6, "mat_permafrost_crystal": 5, "mat_cryo_servo": 4, "item_bar_aether": 7}, "station_altar"),
        _rec("turret_aurora_beam_pylon", {"mat_cryo_ingot": 12, "mat_boreal_lens": 6, "mat_aurora_circuit": 6, "mat_frost_capacitor": 5, "item_crystal_aether": 8}, "station_altar"),
        # 2. Engineer Railguns (7)
        _rec("railgun_nitrogen_carbine", {"mat_cryo_ingot": 6, "mat_coolant_valve": 4, "mat_frost_capacitor": 2, "mat_copper_coil": 4}),
        _rec("railgun_frost_gauss", {"mat_cryo_ingot": 7, "mat_frost_capacitor": 4, "mat_permafrost_crystal": 3, "mat_cryo_servo": 2}),
        _rec("railgun_glacier_sniper", {"mat_cryo_ingot": 8, "mat_boreal_lens": 5, "mat_permafrost_crystal": 4, "item_lens": 3}),
        _rec("railgun_cryo_lance_mk3", {"mat_cryo_ingot": 8, "mat_glacial_plate": 5, "mat_coolant_valve": 4, "mat_frost_capacitor": 4}, "station_furnace"),
        _rec("railgun_permafrost_carbine", {"mat_cryo_ingot": 9, "mat_permafrost_crystal": 6, "mat_aurora_circuit": 4, "mat_glacial_plate": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("railgun_boreal_gauss_rifle", {"mat_cryo_ingot": 10, "mat_frost_capacitor": 6, "mat_aurora_circuit": 5, "mat_superconductor_ring": 4, "item_bar_aether": 7}, "station_altar"),
        _rec("railgun_aurora_prism_lance", {"mat_cryo_ingot": 12, "mat_boreal_lens": 7, "mat_aurora_circuit": 6, "mat_permafrost_crystal": 6, "item_bar_aether": 8}, "station_altar"),
        # 3. Engineer Drones (6)
        _rec("drone_frostbit_gyro", {"mat_cryo_ingot": 6, "mat_cryo_servo": 3, "mat_coolant_valve": 3, "mat_brass_gear": 4}),
        _rec("drone_glacier_wasp", {"mat_cryo_ingot": 7, "mat_permafrost_crystal": 4, "mat_cryo_servo": 3, "mat_clockwork_spring": 3}),
        _rec("drone_boreal_interceptor", {"mat_cryo_ingot": 8, "mat_glacial_plate": 4, "mat_frost_capacitor": 4, "mat_cryo_servo": 3}, "station_furnace"),
        _rec("drone_snowflake_sentinel", {"mat_cryo_ingot": 8, "mat_permafrost_crystal": 5, "mat_boreal_lens": 4, "mat_aurora_circuit": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("drone_valkyrie_cryo_wing", {"mat_cryo_ingot": 9, "mat_glacial_plate": 5, "mat_aurora_circuit": 5, "mat_cryo_servo": 4, "item_bar_aether": 7}, "station_altar"),
        _rec("drone_aurora_sentinel_orb", {"mat_boreal_lens": 6, "mat_permafrost_crystal": 6, "mat_aurora_circuit": 6, "mat_frost_capacitor": 5, "item_bar_aether": 8}, "station_altar"),
        # 4. Engineer Tesla (6)
        _rec("tesla_subzero_coil", {"mat_cryo_ingot": 6, "mat_frost_capacitor": 4, "mat_arc_coil": 4, "mat_coolant_valve": 2}),
        _rec("tesla_cryo_inductor", {"mat_cryo_ingot": 7, "mat_coolant_valve": 5, "mat_frost_capacitor": 4, "mat_copper_coil": 4}),
        _rec("tesla_permafrost_arc", {"mat_cryo_ingot": 8, "mat_permafrost_crystal": 5, "mat_frost_capacitor": 4, "mat_aether_capacitor": 2}, "station_furnace"),
        _rec("tesla_nitrogen_storm_gun", {"mat_cryo_ingot": 9, "mat_coolant_valve": 6, "mat_frost_capacitor": 5, "mat_aurora_circuit": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("tesla_boreal_superconductor", {"mat_cryo_ingot": 10, "mat_aurora_circuit": 5, "mat_superconductor_ring": 4, "mat_boreal_lens": 5, "item_bar_aether": 7}, "station_altar"),
        _rec("tesla_aurora_storm_projector", {"mat_cryo_ingot": 11, "mat_boreal_lens": 6, "mat_aurora_circuit": 6, "mat_frost_capacitor": 6, "item_crystal_aether": 8}, "station_altar"),
        # 5. Engineer Wrenches (6)
        _rec("wrench_cryo_torque_spanner", {"mat_cryo_ingot": 6, "mat_coolant_valve": 3, "mat_glacial_plate": 3}),
        _rec("wrench_frost_pipe_key", {"mat_cryo_ingot": 7, "mat_coolant_valve": 4, "mat_cryo_servo": 2, "mat_brass_gear": 3}),
        _rec("wrench_permafrost_ratchet", {"mat_cryo_ingot": 8, "mat_permafrost_crystal": 4, "mat_glacial_plate": 4, "mat_steam_piston": 2}, "station_furnace"),
        _rec("wrench_glacial_overclock", {"mat_cryo_ingot": 8, "mat_frost_capacitor": 5, "mat_permafrost_crystal": 4, "mat_aurora_circuit": 3, "item_bar_aether": 6}, "station_altar"),
        _rec("wrench_boreal_calibrator", {"mat_cryo_ingot": 9, "mat_boreal_lens": 5, "mat_aurora_circuit": 5, "mat_cryo_servo": 3, "item_bar_aether": 7}, "station_altar"),
        _rec("wrench_aurora_cryo_spanner", {"mat_cryo_ingot": 10, "mat_glacial_plate": 5, "mat_aurora_circuit": 6, "mat_frost_capacitor": 5, "item_bar_aether": 8}, "station_altar"),
        # 6. Engineer Mines (6)
        _rec("mine_cryo_freeze_orb", {"mat_cryo_ingot": 5, "mat_coolant_valve": 4, "mat_frost_capacitor": 2, "item_gel": 6}),
        _rec("mine_nitrogen_shrapnel", {"mat_cryo_ingot": 6, "mat_coolant_valve": 5, "mat_glacial_plate": 3, "item_gel": 6}),
        _rec("mine_glacier_frost_snare", {"mat_cryo_ingot": 7, "mat_permafrost_crystal": 5, "mat_frost_capacitor": 3, "mat_glacial_plate": 4}, "station_furnace"),
        _rec("mine_permafrost_cluster", {"mat_cryo_ingot": 8, "mat_permafrost_crystal": 6, "mat_aurora_circuit": 4, "mat_coolant_valve": 4, "item_bar_aether": 5}, "station_altar"),
        _rec("mine_boreal_cryo_charge", {"mat_cryo_ingot": 9, "mat_frost_capacitor": 5, "mat_boreal_lens": 4, "mat_aurora_circuit": 5, "item_bar_aether": 6}, "station_altar"),
        _rec("mine_aurora_zero_bomb", {"mat_cryo_ingot": 10, "mat_permafrost_crystal": 6, "mat_aurora_circuit": 6, "mat_glacial_plate": 5, "item_bar_aether": 7}, "station_altar"),
        # 7. Engineer Drills & Ice-Breakers (4)
        _rec("drill_cryo_ice_auger", {"mat_cryo_ingot": 7, "mat_coolant_valve": 4, "mat_cryo_servo": 3, "mat_brass_gear": 4}),
        _rec("pickaxe_glacier_icebreaker", {"mat_cryo_ingot": 8, "mat_permafrost_crystal": 5, "mat_glacial_plate": 4, "item_bar_iron": 6}),
        _rec("drill_permafrost_twin_bore", {"mat_cryo_ingot": 9, "mat_permafrost_crystal": 5, "mat_cryo_servo": 4, "mat_steam_piston": 3}, "station_furnace"),
        _rec("drill_aurora_thermal_cutter", {"mat_cryo_ingot": 10, "mat_boreal_lens": 6, "mat_aurora_circuit": 5, "mat_frost_capacitor": 5, "item_bar_aether": 7}, "station_altar"),
        # 8. Melee Wave (4)
        _rec("sword_boreal_frost_sabre", {"mat_cryo_ingot": 7, "mat_permafrost_crystal": 4, "mat_coolant_valve": 3}),
        _rec("sword_frostwyvern_claymore", {"mat_cryo_ingot": 8, "mat_glacial_plate": 5, "mat_permafrost_crystal": 5, "mat_frost_capacitor": 3}, "station_furnace"),
        _rec("sword_glacial_valkyrie_blade", {"mat_cryo_ingot": 9, "mat_boreal_lens": 5, "mat_permafrost_crystal": 5, "mat_aurora_circuit": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("sword_permafrost_greatsword", {"mat_cryo_ingot": 10, "mat_glacial_plate": 6, "mat_permafrost_crystal": 6, "mat_aurora_circuit": 5, "item_bar_aether": 7}, "station_altar"),
        # 9. Ranger (4)
        _rec("bow_icicle_compound", {"mat_cryo_ingot": 6, "mat_permafrost_crystal": 4, "mat_cryo_servo": 3, "mat_clockwork_spring": 3}),
        _rec("crossbow_frostbolt_repeater", {"mat_cryo_ingot": 8, "mat_glacial_plate": 4, "mat_coolant_valve": 4, "mat_clockwork_spring": 3}, "station_furnace"),
        _rec("bow_boreal_snow_recurve", {"mat_cryo_ingot": 8, "mat_permafrost_crystal": 6, "mat_boreal_lens": 5, "mat_aurora_circuit": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("carbine_aurora_sniper", {"mat_cryo_ingot": 10, "mat_boreal_lens": 6, "mat_aurora_circuit": 5, "mat_frost_capacitor": 4, "item_bar_aether": 7}, "station_altar"),
        # 10. Mage (3)
        _rec("tome_permafrost_grimoire", {"mat_permafrost_crystal": 5, "mat_frost_capacitor": 4, "mat_boreal_lens": 3, "item_crystal_aether": 5}),
        _rec("staff_cryo_condenser", {"mat_cryo_ingot": 8, "mat_coolant_valve": 5, "mat_frost_capacitor": 4, "mat_aether_capacitor": 2}, "station_furnace"),
        _rec("staff_boreal_astrolabe", {"mat_boreal_lens": 6, "mat_permafrost_crystal": 6, "mat_aurora_circuit": 5, "item_gear_chrono": 4, "item_bar_aether": 7}, "station_altar"),
        # 11. Summoner (3)
        _rec("whip_frostbite_lash", {"mat_cryo_ingot": 6, "mat_permafrost_crystal": 5, "mat_coolant_valve": 3, "mat_copper_coil": 4}),
        _rec("whip_boreal_icicle_chain", {"mat_cryo_ingot": 9, "mat_permafrost_crystal": 6, "mat_aurora_circuit": 5, "mat_boreal_lens": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("staff_frost_wasp_swarm", {"mat_cryo_ingot": 8, "mat_permafrost_crystal": 5, "mat_cryo_servo": 4, "mat_aurora_circuit": 4, "item_gel": 8}, "station_altar"),
        # 12. Rogue (3)
        _rec("dagger_glacial_fang", {"mat_cryo_ingot": 6, "mat_permafrost_crystal": 4, "mat_coolant_valve": 2, "mat_clockwork_spring": 2}),
        _rec("chakram_snowflake_serrated", {"mat_cryo_ingot": 8, "mat_permafrost_crystal": 5, "mat_glacial_plate": 4, "mat_brass_gear": 4}, "station_furnace"),
        _rec("dagger_aurora_frost_sai", {"mat_cryo_ingot": 9, "mat_boreal_lens": 5, "mat_aurora_circuit": 5, "mat_permafrost_crystal": 5, "item_bar_aether": 6}, "station_altar"),
        # 13. Paladin (3)
        _rec("hammer_frost_giant_warhammer", {"mat_cryo_ingot": 8, "mat_glacial_plate": 5, "mat_permafrost_crystal": 4, "mat_steam_piston": 2}),
        _rec("lance_valkyrie_skadi_glacial", {"mat_cryo_ingot": 9, "mat_permafrost_crystal": 5, "mat_boreal_lens": 4, "mat_glacial_plate": 4}, "station_furnace"),
        _rec("hammer_aurora_paladin_maul", {"mat_cryo_ingot": 10, "mat_glacial_plate": 6, "mat_aurora_circuit": 5, "mat_boreal_lens": 5, "item_bar_aether": 7}, "station_altar"),
        # 14. Bard (2)
        _rec("lute_boreal_resonator", {"mat_cryo_ingot": 7, "mat_permafrost_crystal": 4, "mat_boreal_lens": 3, "mat_clockwork_spring": 3}, "station_furnace"),
        _rec("harp_crystal_icicle", {"mat_permafrost_crystal": 6, "mat_boreal_lens": 6, "mat_aurora_circuit": 5, "mat_frost_capacitor": 4, "item_bar_aether": 6}, "station_altar"),
        # 15. Alchemist (2)
        _rec("flask_liquid_nitrogen_bomb", {"mat_coolant_valve": 5, "mat_frost_capacitor": 4, "item_gel": 8, "item_lens": 3}, "station_furnace"),
        _rec("flask_aurora_cryo_alembic", {"mat_boreal_lens": 5, "mat_permafrost_crystal": 5, "mat_coolant_valve": 5, "mat_aurora_circuit": 4, "item_bar_aether": 6}, "station_altar"),
        # 16. Reaper (2)
        _rec("scythe_glacial_frost_reaper", {"mat_cryo_ingot": 9, "mat_permafrost_crystal": 5, "mat_glacial_plate": 4, "item_soul_ectoplasm": 4}, "station_furnace"),
        _rec("scythe_aurora_frost_halberd", {"mat_cryo_ingot": 10, "mat_permafrost_crystal": 6, "mat_boreal_lens": 5, "mat_aurora_circuit": 5, "item_bar_aether": 7}, "station_altar"),
        # 17. Chronomancer (2)
        _rec("orb_frozen_time_astrolabe", {"mat_boreal_lens": 4, "mat_permafrost_crystal": 5, "mat_frost_capacitor": 4, "item_gear_chrono": 4}, "station_furnace"),
        _rec("orb_boreal_frost_hourglass", {"mat_boreal_lens": 6, "mat_permafrost_crystal": 6, "mat_aurora_circuit": 5, "item_gear_chrono": 5, "item_bar_aether": 7}, "station_altar"),
    ]

    return {
        "title": "Kỹ Sư Đông Lạnh & Băng Vĩnh Cửu Bắc Cực",
        "boss_ids": ["boss_s16_frost_wyvern_borealis", "boss_e9_glacial_valkyrie_skadi"],
        "items": items,
        "recipes": recipes,
        "armor_sets": {},
    }
