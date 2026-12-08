"""Batch 04 — Part A: Kỹ Sư Dung Nham & Lò Rèn Địa Ngục — Weapons & Tools (70 Items + 70 Recipes).

Tier 3–4 Mid-Hardmode | Theme: Magma-Forge Thermal Engineering, Molten Slag, Obsidian Foundry & Cinder Phoenix Hellfire.

Breakdown (EXACTLY 70 unique items + 70 crafting recipes):
  - 42 Engineer Weapons & Tools:
      * engineer_turret  x7 (Molten slag turrets, hellfire gatlings, volcanic mortars, cinder laser spires | dmg 62..86)
      * engineer_railgun x7 (Thermal magma-lances, volcanic slag carbines, cinder snipers, foundry gauss | 211.5..334.0 DPS)
      * engineer_drone   x6 (Ember gyro, ember hornet, magma interceptor, phoenix gyro, hellfire sentinel | dmg 58..82)
      * engineer_tesla   x6 (Thermal plasma arcs, volcanic coil projectors, cinder storm emitters | 211.1..333.3 DPS)
      * engineer_wrench  x6 (Magma torque spanners, foundry hydraulic wrenches, thermal calibrators | 212.5..333.3 DPS)
      * engineer_mine    x6 (Molten cluster sea-mines, cinder napalm mines, volcanic pressure mines | 212.5..330.6 DPS)
      * pickaxe          x4 (Mining power 165, 178, 192, 205 magma drills & slag-breakers | combat dmg 34..44, 178.9..220.0 DPS)
  - 28 Magma / Hellfire / Cinder Phoenix Multi-Class Weapons (All 10 other classes):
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

# High-contrast Magma / Hellfire / Cinder Phoenix Selective HDR Emissive pairs: (peak_rgb, mid_glow_rgb)
EMI_MAGMA_ORANGE = ((255, 244, 192), (255, 118, 28))
EMI_SOLAR_GOLD = ((255, 252, 212), (255, 192, 46))
EMI_HELLFIRE_RED = ((255, 218, 206), (255, 58, 64))
EMI_PHOENIX_AMBER = ((255, 248, 198), (255, 156, 36))
EMI_WHITE_HOT = ((255, 255, 236), (255, 216, 118))
EMI_SLAG_CRIMSON = ((255, 210, 196), (242, 68, 42))
EMI_PLASMA_BLUE = ((226, 252, 255), (84, 214, 255))


# ==============================================================================
# BESPOKE 3D THERMAL / FOUNDRY / CINDER PHOENIX SCULPT BUILDERS (22 UNIQUE SILHOUETTES)
# ==============================================================================

def _build_magma_slag_crucible_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Molten-Slag Crucible Turret: heavy pouring vat, twin exhaust stacks & wide slag cannon."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.50
        sc.sculpt_capsule((math.cos(la) * 8.8, 1.8, math.sin(la) * 7.8), (-1.2, 9.2, 0.0), 1.75, 1.95, M4, 1)
    sc.sculpt_capsule((-1.2, 7.6, 0.0), (-1.2, 14.0, 0.0), 4.0, 3.6, M2, 2, relief=RELIEF_VORONOI_BASALT)
    # Armored crucible vat housing + boiling molten slag top bowl
    sc.sculpt_capsule((-2.0, 13.8, 0.0), (-2.0, 21.6, 0.0), 5.6, 6.2, M1, 3, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-2.0, 20.6, 0.0), 6.4, 1.25, M2, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-2.0, 22.0, 0.0), (5.0, 2.3, 5.0), M3, 5)
    # Twin rear furnace chimneys with glowing ember vents
    for sz in (-4.4, 4.4):
        sc.sculpt_capsule((-5.8, 16.4, sz), (-6.8, 25.4, sz), 1.65, 1.35, M4, 6, flat_caps=True)
        sc.sculpt_ellipsoid((-6.8, 26.0, sz), (1.7, 1.25, 1.7), M3, 7)
    # Heavy pouring-spout slag cannon along +X
    sc.sculpt_capsule((2.6, 17.6, 0.0), (12.0, 18.8, 0.0), 2.7, 3.2, M1, 8, flat_caps=True)
    sc.add_ring_torus((9.4, 18.5, 0.0), 3.6, 0.95, M2, 9, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    sc.add_faceted_gem((12.4, 18.9, 0.0), (2.4, 2.5, 2.4), M3, 10, n_sides=6)


def _build_phoenix_cinder_laser_spire(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Cinder Phoenix Laser Spire Turret: clawed tripod, sweeping golden wings & blazing spire."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.35
        sc.sculpt_capsule((math.cos(la) * 9.4, 1.8, math.sin(la) * 8.4), (0.0, 8.6, 0.0), 1.8, 2.0, M4, 1)
    sc.add_beveled_box((0.0, 10.6, 0.0), (9.0, 6.8, 9.0), 1.35, M1, 2, relief=RELIEF_BROCADE)
    # Sweeping golden phoenix wing heat-sinks flanking the central thermal crystal spire
    for sx in (-1.0, 1.0):
        wpts = [(sx * 3.8, 12.6, 0.0), (sx * 9.6, 18.8, -0.6), (sx * 11.4, 25.8, -1.2)]
        sc.add_spline_tube(wpts, [2.4, 2.1, 0.95], [1.6, 1.4, 0.7], M2, 3, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        w2 = [(sx * 4.0, 11.4, 0.0), (sx * 8.8, 14.2, -0.4), (sx * 10.4, 18.4, -0.8)]
        sc.add_spline_tube(w2, [1.8, 1.5, 0.8], [1.2, 1.0, 0.55], M1, 4, n_rings=10, n_sides=8)
    sc.add_ring_torus((0.0, 16.8, 0.0), 5.6, 1.15, M2, 5, rot_mat=rot_x(76.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 13.8, 0.0), (0.0, 1.0, 0.0), 13.4, 3.0, M3, 6, n_sides=6)
    sc.add_faceted_gem((0.0, 26.8, 0.0), (3.5, 3.7, 3.5), M3, 7, n_sides=8)


def _build_volcanic_slag_carbine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Volcanic Slag Carbine: pressurized magma drum beneath receiver, ribbed copper barrel & vent shroud."""
    sc.add_beveled_box((-2.4, 4.2, 0.0), (5.6, 7.6, 3.2), 0.85, M4, 1, rot_mat=rot_z(14.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 13.4, 0.0), (8.4, 10.2, 4.6), 1.1, M1, 3, relief=RELIEF_VORONOI_BASALT)
    # Pressurized glowing molten slag drum magazine on -X underside
    sc.sculpt_ellipsoid((-5.8, 18.4, 0.0), (3.6, 4.2, 3.4), M3, 4)
    sc.add_ring_torus((-5.8, 18.4, 0.0), 3.8, 0.85, M2, 5, rot_mat=rot_y(90.0), n_seg=14, n_sides=6)
    # Heavy copper thermal barrel + flanged furnace vent collar
    sc.sculpt_capsule((0.6, 18.0, 0.0), (0.6, 32.8, 0.0), 2.4, 1.95, M2, 6, flat_caps=True)
    for fi in range(4):
        fy = 20.0 + fi * 2.8
        sc.add_ring_torus((0.6, fy, 0.0), 3.05, 0.72, M1 if fi % 2 == 0 else M2, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.6, 31.6, 0.0), (0.0, 1.0, 0.0), 5.2, 2.2, M3, 8, n_sides=6)


def _build_obsidian_foundry_gauss(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Foundry Twin-Piston Gauss Cannon: glowing furnace core rails & sawtooth heat-sink spine."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.8, 7.8, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.4, 4.0, 0.0), 1.85, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (9.0, 9.6, 5.0), 1.15, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 13.0, 3.0), (2.8, 3.0, 1.8), M3, 4, n_sides=6)
    # Twin side hydraulic furnace pistons clamping a wide glowing central magma channel
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 31.8, 0.0), 1.85, 1.45, M2, 5, flat_caps=True)
        sc.add_ring_torus((sx, 22.8, 0.0), 2.3, 0.72, M1, 6, rot_mat=rot_x(90.0), n_seg=12, n_sides=6)
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 33.4, 0.0), 1.75, 1.35, M3, 7)
    # Sawtooth radiator fins along top +X ridge
    for fi in range(3):
        fy = 18.8 + fi * 4.2
        sc.add_crystal_prism((4.4, fy, 0.0), (0.95, 0.30, 0.0), 3.6, 1.3, M2, 8, n_sides=4)


def _build_phoenix_hellfire_lance(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Cinder Phoenix Thermal Rail-Lance: sweeping gilded phoenix wings & solar plasma spear."""
    sc.add_beveled_box((-2.2, 4.4, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.8, 0.0), (-8.4, 4.0, 0.0), 1.85, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.8, 9.2, 4.8), 1.15, M1, 3, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 13.0, 3.0), (2.9, 3.2, 1.9), M3, 4, n_sides=8)
    # Sweeping golden phoenix wing shrouds framing floating blazing solar barrel
    for sx in (-1.0, 1.0):
        pts = [(sx * 3.4, 15.6, 0.0), (sx * 6.4, 22.6, 0.0), (sx * 3.6, 32.0, 0.0)]
        sc.add_spline_tube(pts, [2.2, 2.4, 1.0], [1.6, 1.7, 0.8], M2, 5, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 33.4, 0.0), 1.65, 1.25, M3, 6)
    sc.add_ring_torus((0.0, 23.4, 0.0), 5.8, 1.1, M1, 7, rot_mat=rot_x(80.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 32.0, 0.0), (0.0, 1.0, 0.0), 6.2, 2.5, M3, 8, n_sides=6)


def _build_ember_hornet_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Mechanical Ember-Hornet Drone: armored thorax, blazing molten stinger & swept bronze wings."""
    sc.sculpt_ellipsoid((0.0, 15.2, 0.0), (5.6, 5.4, 6.2), M1, 1, relief=RELIEF_CHITIN)
    sc.add_faceted_gem((0.0, 15.8, 5.6), (3.4, 3.1, 2.2), M3, 2, n_sides=6)
    # Glowing ribbed molten abdomen + descending fiery stinger
    sc.sculpt_ellipsoid((0.0, 10.6, -2.6), (4.2, 4.4, 4.2), M2, 3)
    sc.add_crystal_prism((0.0, 8.2, -2.8), (0.0, -0.92, -0.38), 6.8, 2.4, M3, 4, n_sides=5)
    # Dual high-swept serrated copper hornet wings + forward mandibles
    for sx in (-1.0, 1.0):
        wpts = [(sx * 3.8, 17.6, -0.4), (sx * 10.0, 23.6, -1.2), (sx * 12.8, 22.0, -1.8)]
        sc.add_spline_tube(wpts, [2.3, 2.1, 0.95], [1.4, 1.2, 0.65], M2, 5, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 4.4, 13.8, 3.6), (sx * 3.0, 12.8, 8.4), 1.45, 0.85, M4, 6)
        sc.sculpt_ellipsoid((sx * 3.0, 12.8, 8.8), (1.45, 1.45, 1.45), M3, 7)


def _build_phoenix_gyro_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Cinder Phoenix Gyro-Wing Drone: tilted solar ring, 4 blazing pinions & dual ember pods."""
    sc.sculpt_ellipsoid((0.0, 14.8, 0.0), (5.6, 6.0, 5.8), M1, 1, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 15.2, 5.4), (3.5, 3.6, 2.3), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 14.8, 0.0), 8.2, 1.3, M2, 3, rot_mat=rot_x(34.0) @ rot_y(-16.0), n_seg=18, n_sides=6)
    sc.add_crystal_prism((0.0, 19.6, -0.6), (0.0, 0.96, -0.25), 7.2, 2.2, M3, 4, n_sides=4)
    # Sweeping fiery twin-tier phoenix wing pinions + ventral thermal pods
    for sx in (-1.0, 1.0):
        w1 = [(sx * 4.2, 16.0, 0.0), (sx * 10.2, 21.8, -0.8), (sx * 13.2, 24.4, -1.4)]
        sc.add_spline_tube(w1, [2.4, 2.1, 0.95], [1.6, 1.4, 0.7], M2, 5, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w2 = [(sx * 4.6, 12.4, 0.0), (sx * 9.8, 13.8, -0.6), (sx * 12.0, 11.4, -1.2)]
        sc.add_spline_tube(w2, [2.0, 1.75, 0.85], [1.4, 1.2, 0.6], M1, 6, n_rings=10, n_sides=8)
        sc.sculpt_capsule((sx * 6.4, 10.4, 1.2), (sx * 6.4, 15.8, 6.2), 1.55, 1.15, M4, 7)
        sc.sculpt_ellipsoid((sx * 6.4, 16.2, 6.8), (1.75, 1.75, 1.55), M3, 8)


def _build_volcanic_coil_projector(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Volcanic Coil Projector: twin magma condenser drums, ribbed copper spire & triple arc forks."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.2, 9.8, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (10.4, 7.8, 5.8), 1.25, M1, 2, relief=RELIEF_VORONOI_BASALT)
    for sx in (-5.4, 5.4):
        sc.sculpt_capsule((sx, 12.4, -3.2), (sx, 12.4, 3.2), 2.6, 2.6, M2, 3, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 12.4, 3.6), (2.0, 2.0, 1.4), M3, 4)
    sc.sculpt_capsule((0.0, 16.0, 0.0), (0.0, 25.8, 0.0), 2.2, 1.5, M2, 5)
    for ri in range(3):
        sc.add_ring_torus((0.0, 18.0 + ri * 3.0, 0.0), 5.6 - ri * 0.9, 1.05, M1, 6, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    for sx in (-1.0, 1.0):
        pts = [(sx * 4.4, 16.4, 0.0), (sx * 7.0, 24.4, 0.0), (sx * 4.0, 31.0, 0.0)]
        sc.add_spline_tube(pts, [1.6, 1.45, 0.9], [1.3, 1.15, 0.7], M2, 7, n_rings=12, n_sides=8)
    sc.add_crystal_prism((0.0, 25.2, 0.0), (0.0, 1.0, 0.0), 7.8, 2.9, M3, 8, n_sides=6)


def _build_hellfire_twin_plasma_cannon(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Twin-Barrel Hellfire Plasma-Arc Cannon: pressurized slag chamber & twin blazing arc rails."""
    sc.sculpt_capsule((-2.8, 2.4, 0.0), (-1.0, 9.6, 0.0), 2.1, 2.3, M4, 1)
    sc.sculpt_capsule((0.0, 9.0, 0.0), (0.0, 17.6, 0.0), 5.2, 4.8, M1, 2, flat_caps=True, relief=RELIEF_SCALES)
    sc.add_faceted_gem((0.0, 13.4, 4.9), (3.0, 3.2, 2.0), M3, 3, n_sides=6)
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 31.0, 0.0), 2.05, 1.7, M2, 4, flat_caps=True)
        sc.add_ring_torus((sx, 21.4, 0.0), 2.55, 0.8, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_ring_torus((sx, 26.8, 0.0), 2.35, 0.78, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_crystal_prism((sx, 30.0, 0.0), (0.0, 1.0, 0.0), 4.8, 1.8, M3, 6, n_sides=4)
    sc.sculpt_capsule((-3.0, 24.0, 0.0), (3.0, 24.0, 0.0), 1.2, 1.2, M3, 7)
    sc.sculpt_capsule((-3.0, 29.6, 0.0), (3.0, 29.6, 0.0), 1.05, 1.05, M3, 8)


def _build_cinder_storm_emitter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Cinder Storm Emitter: parabolic golden dish, blazing emitter petals & hovering cinder star."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.0, 0.0), (9.8, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_BROCADE)
    sc.add_faceted_gem((0.0, 12.0, 3.4), (2.8, 2.8, 1.8), M3, 3, n_sides=8)
    sc.add_ring_torus((0.0, 19.6, 0.0), 7.0, 1.4, M2, 4, rot_mat=rot_x(76.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 24.2, 0.0), 5.2, 1.05, M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0), n_seg=16, n_sides=6)
    for sx in (-6.2, 0.0, 6.2):
        sc.add_crystal_prism((sx * 0.85, 17.8, 0.0), (sx * 0.08, 0.98, 0.0), 8.2 if sx == 0 else 6.6, 1.9, M2 if sx != 0 else M3, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 28.8, 0.0), (4.5, 4.7, 4.5), M3, 7, n_sides=8)


def _build_foundry_hydraulic_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Foundry Hydraulic Magma Ratchet-Wrench: side magma piston & toothed gear-ring head."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.5, 2.35, M4, 1)
    sc.add_beveled_box((0.0, 14.4, 0.0), (4.8, 15.2, 3.6), 0.85, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Pressurized glowing thermal hydraulic bypass piston along shaft side
    sc.sculpt_capsule((3.6, 11.2, 0.0), (3.6, 21.6, 0.0), 1.3, 1.3, M3, 3)
    sc.add_ring_torus((0.0, 11.2, 0.0), 3.1, 0.95, M2, 4, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Oversized spoked forge gear ratchet head + molten core hex socket
    sc.add_ring_torus((0.0, 25.8, 0.0), 6.2, 2.0, M1, 5, n_seg=18, n_sides=8)
    for ti in range(6):
        ta = ti * math.tau / 6.0
        sc.sculpt_capsule((math.cos(ta) * 6.4, 25.8 + math.sin(ta) * 6.4, 0.0), (math.cos(ta) * 8.8, 25.8 + math.sin(ta) * 8.8, 0.0), 1.45, 1.15, M2, 6, flat_caps=True)
    sc.add_faceted_gem((0.0, 25.8, 0.0), (3.6, 3.6, 3.3), M3, 7, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (3.0, 2.2, 2.6), M2, 8)


def _build_thermal_calibrator_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Furnace Thermal Calibrator Fork-Wrench cradling a blazing suspended magma core crystal."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.4, 0.0), 2.4, 2.25, M4, 1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 3.4, 1.15, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 14.0, 0.0), (5.0, 11.4, 3.6), 0.9, M1, 3, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 19.8, 0.0), (11.8, 3.4, 3.8), 0.75, M2, 4)
    for sx in (-4.8, 4.8):
        sc.add_beveled_box((sx, 26.8, 0.0), (2.6, 11.8, 3.2), 0.6, M1, 5)
        sc.add_crystal_prism((sx * 1.15, 29.6, 0.0), (sx * 0.14, 1.0, 0.0), 4.4, 1.5, M2, 6, n_sides=4)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 9.6, 2.7, M3, 7, n_sides=6)


def _build_cinder_napalm_canister_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Pressurized Cinder Napalm Cylinder-Mine with glowing molten waist belt & 6 radial vents."""
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 22.8, 0.0), 6.8, 6.8, M1, 1, flat_caps=True, relief=RELIEF_VORONOI_BASALT)
    sc.add_ring_torus((0.0, 7.2, 0.0), 7.3, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 20.8, 0.0), 7.3, 1.45, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (7.5, 3.6, 7.5), M3, 3)
    for si in range(6):
        ang = si * math.tau / 6.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.4, 14.0, dz * 6.4), (dx, 0.15 if si % 2 == 0 else -0.15, dz), 6.4, 2.15, M2 if si % 2 == 0 else M3, 4, n_sides=4)
    sc.sculpt_capsule((0.0, 22.4, 0.0), (0.0, 25.4, 0.0), 3.0, 2.4, M4, 5, flat_caps=True)
    sc.add_faceted_gem((0.0, 26.2, 0.0), (2.9, 2.5, 2.9), M3, 6, n_sides=6)


def _build_volcanic_pressure_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Floating Volcanic Pressure Trap Mine: faceted magma crystal core, dual rings & 4 spike anchors."""
    sc.add_faceted_gem((0.0, 14.4, 0.0), (6.6, 8.8, 6.6), M3, 1, n_sides=6)
    sc.add_ring_torus((0.0, 14.4, 0.0), 9.2, 1.5, M1, 2, rot_mat=rot_x(58.0) @ rot_y(18.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 14.4, 0.0), 7.2, 1.15, M2, 3, rot_mat=rot_x(-42.0) @ rot_y(-24.0), n_seg=18, n_sides=6)
    for si in range(4):
        ang = si * math.tau / 4.0 + 0.55
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_crystal_prism((dx * 6.6, 14.4, dz * 6.6), (dx * 0.85, 0.52 if si % 2 == 0 else -0.52, dz * 0.85), 6.2, 1.9, M2, 4, n_sides=4)
    sc.add_crystal_prism((0.0, 21.8, 0.0), (0.0, 1.0, 0.0), 5.4, 2.2, M1, 5, n_sides=4)


def _build_magma_twin_bore_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Dual-Auger Magma-Bore Foundry Drill: armored furnace housing & counter-rotating molten cones."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (11.4, 7.8, 6.4), 1.35, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.8, 3.6), (2.8, 2.8, 1.7), M3, 3, n_sides=6)
    for sx in (-3.2, 3.2):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 32.8, 0.0), 2.75, 0.65, M2, 4, flat_caps=False)
        for fi in range(4):
            t = (fi + 0.4) / 4.0
            y = 17.6 + t * 12.4
            rad = 2.9 * (1.0 - t * 0.68)
            sc.add_ring_torus((sx, y, 0.0), rad, 0.8, M3 if fi % 2 == 0 else M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0 if sx > 0 else -18.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 7.8, 1.9, M3, 6, n_sides=4)


def _build_hydra_magma_claymore(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Magma Hydra Claymore: dragon-fang flared crossguard, broad 5.4w blade & blazing dorsal spines."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.65, 1.8, M4, 1)
    sc.add_faceted_gem((0.0, 1.5, 0.0), (2.6, 2.4, 2.4), M2, 2, n_sides=6)
    # Flared three-headed Magma Hydra fang crossguard
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 9.8, 0.0), (sx * 7.2, 12.2, 0.0), (sx * 10.0, 16.2, 0.0)]
        sc.add_spline_tube(pts, [2.2, 1.95, 0.9], [1.65, 1.45, 0.7], M2, 3, relief=RELIEF_SCALES, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 10.6, 2.2), (2.7, 3.0, 1.8), M3, 4, n_sides=8)
    # Broad fiery blade (blade_w = 5.4 >= 4.6) + glowing magma dorsal ridge prisms
    sc.add_ornate_blade((0.0, 10.0, 0.0), (0.0, 36.2, 0.0), 5.4, 1.8, M1, M3, M2, part_id=5, guard_span=1.75)
    for si in range(3):
        sy = 16.6 + si * 5.2
        sc.add_crystal_prism((0.0, sy, 1.55), (0.0, 0.92, 0.36), 3.6, 1.45, M3, 6 + si, n_sides=4)


def _build_ranger_thermal_magma_rifle(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Ranger Thermal Magma Hunter Rifle: curved mahogany stock, fiery bow-wings & solar optic."""
    pts_st = [(-5.4, 2.2, 0.0), (-3.8, 7.6, 0.0), (-0.8, 12.6, 0.0)]
    sc.add_spline_tube(pts_st, [2.6, 2.2, 2.5], [1.8, 1.6, 1.8], M4, 1, relief=RELIEF_WOOD_PLANKS, n_rings=12, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (6.6, 9.6, 4.0), 1.0, M1, 2, relief=RELIEF_SCALES)
    # Twin curved phoenix bow-stabilizer limbs (distinct Ranger hybrid silhouette vs Engineer railguns!)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 2.8, 18.0, 0.0), (sx * 7.8, 22.0, 0.0), (sx * 8.6, 27.2, 0.0)]
        sc.add_spline_tube(wpts, [1.85, 1.55, 0.85], [1.3, 1.1, 0.65], M2, 3, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        sc.sculpt_capsule((sx * 7.8, 26.0, 0.0), (0.0, 17.6, 0.8), 0.78, 0.78, M3, 4)
    sc.sculpt_capsule((0.0, 19.0, 0.0), (0.0, 34.2, 0.0), 1.9, 1.4, M1, 5, flat_caps=True)
    sc.add_crystal_prism((0.0, 33.2, 0.0), (0.0, 1.0, 0.0), 4.8, 1.9, M3, 6, n_sides=4)
    sc.sculpt_capsule((4.6, 11.4, 0.0), (4.6, 21.2, 0.0), 1.55, 1.75, M2, 7)
    sc.sculpt_ellipsoid((4.6, 21.8, 0.0), (1.8, 1.25, 1.8), M3, 8)


def _build_molten_barbed_chain_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Twin-Lashed Hellfire Molten Chain Whip with furnace knuckle-guard & fiery slag barbs."""
    sc.sculpt_capsule((-4.8, 2.0, 0.0), (-3.6, 11.4, 0.0), 2.0, 2.2, M4, 1)
    sc.add_beveled_box((-3.4, 12.4, 0.0), (6.8, 3.4, 3.6), 0.75, M2, 2, relief=RELIEF_SCALES)
    sc.add_faceted_gem((-3.4, 12.4, 2.4), (2.4, 2.4, 1.7), M3, 3, n_sides=6)
    pts_hi = [(-3.4, 14.0, 0.0), (-5.2, 23.4, 0.0), (2.2, 30.8, 0.0), (10.6, 26.8, 0.0), (12.4, 18.8, 0.0)]
    sc.add_spline_tube(pts_hi, [2.25, 2.05, 1.85, 1.55, 1.0], [1.75, 1.6, 1.45, 1.2, 0.8], M1, 4, n_rings=22, n_sides=8)
    for idx, (pt, dv) in enumerate([
        ((-5.2, 23.4, 0.0), (-0.85, 0.52, 0.0)),
        ((2.2, 30.8, 0.0), (0.15, 0.98, 0.0)),
        ((10.6, 26.8, 0.0), (0.82, 0.56, 0.0)),
    ]):
        sc.add_crystal_prism(pt, dv, 4.5, 1.65, M3 if idx == 1 else M2, 5 + idx, n_sides=4)
    sc.add_crystal_prism((12.4, 18.8, 0.0), (0.40, -0.92, 0.0), 5.0, 1.95, M3, 8, n_sides=4)
    pts_lo = [(-1.8, 13.4, 0.6), (3.8, 20.2, 0.6), (8.8, 15.2, 0.6), (10.4, 8.2, 0.6)]
    sc.add_spline_tube(pts_lo, [1.7, 1.55, 1.35, 0.9], [1.35, 1.25, 1.1, 0.75], M2, 9, n_rings=18, n_sides=8)
    sc.add_crystal_prism((10.4, 8.2, 0.6), (0.48, -0.88, 0.0), 4.5, 1.7, M3, 10, n_sides=4)


def _build_phoenix_ember_talon_sai(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Phoenix Ember-Talon Sai Dagger: solar ring pommel, curved fiery feather prongs & broad blade."""
    sc.add_ring_torus((0.0, 3.0, 0.0), 2.8, 1.0, M2, 1, n_seg=14, n_sides=6)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 12.6, 0.0), 1.6, 1.75, M4, 2)
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 12.8, 0.0), (sx * 6.4, 15.2, 0.0), (sx * 5.8, 23.6, 0.0)]
        sc.add_spline_tube(pts, [1.9, 1.65, 0.8], [1.4, 1.25, 0.6], M2, 3, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 5.8, 22.8, 0.0), (sx * 0.12, 1.0, 0.0), 4.5, 1.4, M3, 4, n_sides=4)
    sc.add_ornate_blade((0.0, 12.6, 0.0), (0.0, 33.4, 0.0), 4.8, 1.75, M1, M3, M2, part_id=5, guard_span=1.35)
    sc.add_faceted_gem((0.0, 13.0, 2.2), (2.3, 2.6, 1.6), M3, 6, n_sides=6)


def _build_volcanic_bastion_maul(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Winged Volcanic Bastion War-Maul: blazing furnace anvil head, gilded flanges & magma crown."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 25.0, 0.0), 1.75, 2.05, M4, 1)
    sc.sculpt_ellipsoid((0.0, 1.8, 0.0), (2.7, 2.2, 2.6), M2, 2)
    sc.add_ring_torus((0.0, 20.6, 0.0), 3.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 26.8, 0.0), (11.4, 10.6, 8.6), 1.6, M1, 4, relief=RELIEF_VORONOI_BASALT)
    for sx in (-1.0, 1.0):
        pts = [(sx * 5.2, 23.6, 0.0), (sx * 9.8, 27.6, 0.0), (sx * 8.6, 33.0, 0.0)]
        sc.add_spline_tube(pts, [2.6, 2.3, 1.1], [2.2, 1.9, 0.9], M2, 5, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 26.8, 4.8), (3.5, 4.1, 2.1), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 6.2, 2.8, M3, 7, n_sides=6)


def _build_phoenix_twin_crescent_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Double-Crescent Phoenix Hellfire Scythe: bright solar-gold & ivory twin blazing blades."""
    sc.sculpt_capsule((-4.8, 1.8, 0.0), (-1.8, 31.2, 0.0), 1.8, 2.1, M4, 1)
    sc.sculpt_ellipsoid((-5.0, 2.0, 0.0), (2.6, 2.4, 2.4), M2, 2)
    sc.add_beveled_box((-2.2, 27.6, 0.0), (6.2, 6.2, 4.4), 1.0, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-2.2, 27.6, 2.8), (2.9, 3.1, 1.9), M3, 4, n_sides=6)
    pts_hi = [(-2.0, 30.8, 0.0), (5.2, 33.8, 0.0), (12.2, 28.6, 0.0), (14.4, 19.4, 0.0)]
    sc.add_spline_tube(pts_hi, [4.2, 5.4, 3.8, 0.95], [1.8, 1.7, 1.3, 0.55], M1, 5, relief=RELIEF_FEATHER_BARBS, n_rings=20, n_sides=10)
    ehi = [(0.6, 28.6, 0.6), (6.4, 30.4, 0.6), (11.4, 26.2, 0.6), (13.6, 19.6, 0.6)]
    sc.add_spline_tube(ehi, [1.8, 2.1, 1.6, 0.65], [1.05, 1.05, 0.85, 0.45], M3, 6, n_rings=14, n_sides=8)
    sc.add_crystal_prism((5.6, 33.4, 0.0), (0.35, 0.92, 0.0), 4.2, 1.5, M2, 7, n_sides=4)
    pts_lo = [(-2.6, 22.8, 0.0), (3.8, 21.4, 0.0), (8.6, 16.0, 0.0), (9.8, 10.2, 0.0)]
    sc.add_spline_tube(pts_lo, [2.85, 3.45, 2.45, 0.85], [1.4, 1.35, 1.05, 0.5], M2, 8, n_rings=16, n_sides=8)
    elo = [(0.2, 20.4, 0.6), (5.0, 19.0, 0.6), (8.8, 14.6, 0.6)]
    sc.add_spline_tube(elo, [1.35, 1.45, 0.8], [0.9, 0.9, 0.5], M3, 9, n_rings=10, n_sides=6)
    sc.add_crystal_prism((-5.2, 29.2, 0.0), (-0.88, 0.46, 0.0), 5.6, 1.9, M3, 10, n_sides=4)


def _build_solar_cinder_hourglass_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Solar-Cinder Phoenix Hourglass Astrolabe framed by glowing gimbal ring & brass pillars."""
    sc.add_beveled_box((0.0, 4.6, 0.0), (10.6, 2.4, 7.6), 0.65, M2, 1)
    sc.add_beveled_box((0.0, 24.6, 0.0), (10.6, 2.4, 7.6), 0.65, M2, 2)
    sc.add_crystal_prism((0.0, 14.6, 0.0), (0.0, 1.0, 0.0), 9.6, 3.25, M3, 3, n_sides=6, tip_frac=0.12, taper=1.42)
    sc.add_crystal_prism((0.0, 14.6, 0.0), (0.0, -1.0, 0.0), 9.6, 3.25, M3, 4, n_sides=6, tip_frac=0.12, taper=1.42)
    sc.add_ring_torus((0.0, 14.6, 0.0), 2.55, 1.05, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 5.4, 0.0), (sx, 23.8, 0.0), 1.15, 1.15, M4, 6)
    sc.add_ring_torus((0.0, 14.6, 0.0), 9.6, 1.35, M1, 7, rot_mat=rot_x(32.0) @ rot_y(-24.0), n_seg=22, n_sides=6)


def _build_slag_valve_wheel_key(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D T-Handle Slag-Valve Wheel Wrench: crossbar torque grip, fluted stem & 4-spoke valve wheel."""
    # Wide horizontal T-handle crossbar at base with end caps
    sc.sculpt_capsule((-7.4, 4.4, 0.0), (7.4, 4.4, 0.0), 1.85, 1.85, M4, 1, flat_caps=True)
    for sx in (-7.6, 7.6):
        sc.sculpt_ellipsoid((sx, 4.4, 0.0), (1.7, 2.35, 2.35), M2, 2)
    sc.add_beveled_box((0.0, 4.4, 0.0), (4.8, 4.6, 4.2), 0.75, M1, 3)
    # Upright fluted steel valve stem + glowing thermal conduit strips on front/back
    sc.add_beveled_box((0.0, 13.6, 0.0), (4.0, 15.2, 3.6), 0.8, M1, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((0.0, 7.6, 1.85), (0.0, 19.6, 1.85), 0.95, 0.95, M3, 5)
    sc.sculpt_capsule((0.0, 7.6, -1.85), (0.0, 19.6, -1.85), 0.95, 0.95, M3, 5)
    sc.add_ring_torus((0.0, 18.8, 0.0), 3.1, 0.9, M2, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Iconic crimson 4-spoke furnace valve handwheel + blazing molten hub + top valve socket lug
    sc.add_ring_torus((0.0, 25.0, 0.0), 7.0, 1.65, M2, 7, n_seg=20, n_sides=8)
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi * 0.25
        sc.sculpt_capsule(
            (0.0, 25.0, 0.0),
            (math.cos(sa) * 6.8, 25.0 + math.sin(sa) * 6.8, 0.0),
            1.25, 1.1, M1, 8,
        )
    sc.add_faceted_gem((0.0, 25.0, 0.0), (3.4, 3.4, 3.3), M3, 9, n_sides=6)
    sc.add_beveled_box((0.0, 32.2, 0.0), (3.6, 2.8, 3.0), 0.55, M1, 10)


def _build_volcanic_slag_fang_dagger(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Custom 3D Volcanic Slag-Fang Dagger with glowing lava pommel/guard jewels & blazing molten fuller ridge."""
    # Ornate ring pommel cradling a glowing lava ember jewel
    sc.add_ring_torus((0.0, 3.4, 0.0), 2.85, 0.95, M2, 1, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 3.4, 0.0), (2.25, 2.25, 2.35), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.6, 0.0), (0.0, 12.6, 0.0), 1.6, 1.75, M4, 3)
    # Swept volcanic crossguard + bold dual-sided lava ruby visible from all 4 held angles
    for sx in (-1.0, 1.0):
        gpts = [(sx * 1.2, 12.6, 0.0), (sx * 5.2, 13.6, 0.0), (sx * 7.0, 15.8, 0.0)]
        sc.add_spline_tube(gpts, [1.75, 1.5, 0.8], [1.4, 1.2, 0.65], M2, 4, n_rings=10, n_sides=8)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.5, 2.8, 3.0), M3, 5, n_sides=8)
    # Broad sculpted slag-fang blade + thick glowing molten fuller ridge on both faces & blazing fang tip
    sc.add_ornate_blade((0.0, 12.8, 0.0), (0.0, 31.8, 0.0), 5.0, 1.75, M1, M3, M2, part_id=6, guard_span=1.45)
    for sz in (-1.35, 1.35):
        sc.sculpt_capsule((0.0, 15.2, sz), (0.0, 27.6, sz), 1.25, 0.72, M3, 7)
    sc.add_crystal_prism((0.0, 27.6, 0.0), (0.0, 1.0, 0.0), 5.2, 1.9, M3, 8, n_sides=4)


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
        # 1. ENGINEER TURRETS (7) — Molten Slag, Hellfire Gatling, Volcanic Mortar & Cinder Spire (dmg 62..86)
        # ======================================================================
        {
            "id": "turret_molten_slag_sentry",
            "name": "Trạm Pháo Xỉ Dung Nham",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 62,
            "range": 26.0,
            "proj_speed": 34.0,
            "knockback": 5.8,
            "cooldown": 0.52,
            "mana_cost": 14,
            "glow": [1.0, 0.52, 0.18],
            "held_style": "heavy",
            "desc": "62 Sát thương Tháp Pháo (14 MP) — Bồn xỉ dung nham gắn sau phun luồng lửa nóng chảy thiêu đốt kẻ địch trong phạm vi 26m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
                EMI_MAGMA_ORANGE,
                {"barrels": 2, "dome_r": 6.2, "barrel_style": "flamer", "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=2.0, pitch=14.0,
            ),
        },
        {
            "id": "turret_hellfire_gatling_pod",
            "name": "Tháp Liên Thanh Địa Ngục",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 66,
            "range": 27.0,
            "proj_speed": 37.0,
            "knockback": 6.2,
            "cooldown": 0.50,
            "mana_cost": 15,
            "glow": [1.0, 0.34, 0.24],
            "held_style": "heavy",
            "desc": "66 Sát thương Tháp Pháo (15 MP) — Ba nòng xoay rèn bằng thép đỏ xả bão đạn lửa địa ngục càn quét đám đông tầm 27m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "crimson_metal", 2: "brass", 3: "flame_core", 4: "mahogany"},
                EMI_HELLFIRE_RED,
                {"barrels": 3, "dome_r": 6.5, "barrel_style": "gatling", "relief": RELIEF_VORONOI_BASALT},
                yaw=18.0, tilt=-4.0, pitch=16.0,
            ),
        },
        {
            "id": "turret_slag_crucible_cannon",
            "name": "Pháo Đài Nồi Nung Dung Nham",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 70,
            "range": 27.0,
            "proj_speed": 36.0,
            "knockback": 6.8,
            "cooldown": 0.50,
            "mana_cost": 16,
            "glow": [1.0, 0.68, 0.22],
            "held_style": "heavy",
            "desc": "70 Sát thương Tháp Pháo (16 MP) — Nồi nấu kim loại kèm hai ống khói nhiệt rót dòng xỉ rực cháy qua nòng pháo hạng nặng tầm 27m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "bronze", 2: "copper", 3: "gold_core", 4: "terracotta_brick"},
                EMI_PHOENIX_AMBER,
                {},
                yaw=-30.0, tilt=5.0, pitch=13.0,
                build_fn=_build_magma_slag_crucible_turret,
            ),
        },
        {
            "id": "turret_volcanic_mortar_battery",
            "name": "Pháo Cối Núi Lửa Hạng Nặng",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 74,
            "range": 29.0,
            "proj_speed": 32.0,
            "knockback": 9.2,
            "cooldown": 0.48,
            "mana_cost": 17,
            "glow": [1.0, 0.48, 0.16],
            "held_style": "heavy",
            "desc": "74 Sát thương Tháp Pháo (17 MP) — Nòng cối nung đỏ bắn bom đá núi lửa nóng chảy giã nát phòng tuyến Boss từ khoảng cách 29m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "terracotta_brick", 2: "solar_gold", 3: "flame_core", 4: "obsidian"},
                EMI_MAGMA_ORANGE,
                {"barrels": 1, "dome_r": 7.4, "barrel_style": "mortar", "relief": RELIEF_SCALES},
                yaw=26.0, tilt=3.0, pitch=17.0,
            ),
        },
        {
            "id": "turret_pyro_arc_pylon",
            "name": "Trạm Phóng Hồ Quang Nhiệt Hạch",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 78,
            "range": 29.0,
            "proj_speed": 40.0,
            "knockback": 7.2,
            "cooldown": 0.46,
            "mana_cost": 18,
            "glow": [1.0, 0.36, 0.20],
            "held_style": "heavy",
            "desc": "78 Sát thương Tháp Pháo (18 MP) — Cuộn dây chịu nhiệt nung ở Tế Đàn Cổ phóng chuỗi tia hồ quang hỏa diệm săn mục tiêu 29m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "lollipop_orange", 2: "paladin_ivory", 3: "crimson_core", 4: "bronze"},
                EMI_SLAG_CRIMSON,
                {"barrels": 2, "dome_r": 6.6, "barrel_style": "tesla", "relief": RELIEF_HARLEQUIN},
                yaw=-14.0, tilt=-6.0, pitch=15.0,
            ),
        },
        {
            "id": "turret_foundry_quad_blaster",
            "name": "Pháo Đài Bốn Nòng Lò Rèn",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 82,
            "range": 30.0,
            "proj_speed": 41.0,
            "knockback": 7.6,
            "cooldown": 0.46,
            "mana_cost": 19,
            "glow": [1.0, 0.80, 0.26],
            "held_style": "heavy",
            "desc": "82 Sát thương Tháp Pháo (19 MP) — Bốn nòng hợp kim nhật quang đồng loạt nã loạt đạn nhiệt xuyên giáp rực lửa tới 30m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "solar_gold", 2: "crimson_metal", 3: "gold_core", 4: "mahogany"},
                EMI_SOLAR_GOLD,
                {"barrels": 4, "dome_r": 6.8, "barrel_style": "default", "relief": RELIEF_BROCADE},
                yaw=12.0, tilt=7.0, pitch=14.0,
            ),
        },
        {
            "id": "turret_cinder_phoenix_spire",
            "name": "Tháp Tia Laser Phượng Hoàng Tro Tàn",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 86,
            "range": 32.0,
            "proj_speed": 44.0,
            "knockback": 8.0,
            "cooldown": 0.44,
            "mana_cost": 20,
            "glow": [1.0, 0.90, 0.48],
            "held_style": "heavy",
            "desc": "86 Sát thương Tháp Pháo (20 MP) — Trụ tản nhiệt cánh phượng hoàng bạch kim hội tụ lõi tro lửa phóng tia Laser thiêu rụi Boss từ xa 32m!",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
                EMI_WHITE_HOT,
                {},
                yaw=-24.0, tilt=-3.0, pitch=18.0,
                build_fn=_build_phoenix_cinder_laser_spire,
            ),
        },

        # ======================================================================
        # 2. ENGINEER RAILGUNS (7) — Volcanic Slag Carbines, Cinder Snipers, Foundry Gauss & Phoenix Lances (211.5..334.0 DPS)
        # ======================================================================
        {
            "id": "railgun_volcanic_slag_carbine",
            "name": "Súng Trường Xỉ Núi Lửa",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 58,
            "range": 26.0,
            "beam_range": 26.0,
            "proj_speed": 41.0,
            "knockback": 8.2,
            "cooldown": 0.52,
            "mana_cost": 12,
            "crit_bonus": 0.14,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.54, 0.18],
            "held_style": "raised",
            "desc": "58 Sát thương Nhiệt Luyện (12 MP · +14% Chí mạng) — Bầu xỉ nóng treo dưới nòng tiếp lửa trực tiếp, phóng tia Laser dung nham xuyên 26m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "copper", 2: "brass", 3: "flame_core", 4: "mahogany"},
                EMI_MAGMA_ORANGE,
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_volcanic_slag_carbine,
            ),
        },
        {
            "id": "railgun_magma_flux_gauss",
            "name": "Súng Gia Tốc Dòng Dung Nham",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 63,
            "range": 27.0,
            "beam_range": 27.0,
            "proj_speed": 43.0,
            "knockback": 8.8,
            "cooldown": 0.52,
            "mana_cost": 13,
            "crit_bonus": 0.16,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.68, 0.22],
            "held_style": "raised",
            "desc": "63 Sát thương Nhiệt Luyện (13 MP · +16% Chí mạng) — Ba cầu từ đồng đỏ gia tốc thanh kim loại nóng chảy xuyên thủng đội hình địch 27m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "bronze", 2: "solar_gold", 3: "gold_core", 4: "leather_warm"},
                EMI_PHOENIX_AMBER,
                {"coils": 3, "length": 25.8, "gun_style": "gauss", "relief": RELIEF_FLUTED_ARMOR},
                yaw=16.0, tilt=-42.0, pitch=14.0,
            ),
        },
        {
            "id": "railgun_cinder_sniper_cannon",
            "name": "Súng Bắn Tỉa Lõi Tro Tàn",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 68,
            "range": 31.0,
            "beam_range": 31.0,
            "proj_speed": 47.0,
            "knockback": 9.4,
            "cooldown": 0.52,
            "mana_cost": 14,
            "crit_bonus": 0.22,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.34, 0.24],
            "held_style": "raised",
            "desc": "68 Sát thương Nhiệt Luyện (14 MP · +22% Chí mạng) — Ống ngắm tầm nhiệt lò rèn khóa điểm yếu Boss và bắn tia lửa xuyên giáp xa 31m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "crimson_metal", 2: "gold", 3: "flame_core", 4: "terracotta_brick"},
                EMI_HELLFIRE_RED,
                {"coils": 4, "length": 28.4, "gun_style": "sniper", "relief": RELIEF_SCALES},
                yaw=-12.0, tilt=-46.0, pitch=16.0,
            ),
        },
        {
            "id": "railgun_obsidian_foundry_gauss",
            "name": "Pháo Điện Từ Lò Rèn Hắc Diện",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 70,
            "range": 29.0,
            "beam_range": 29.0,
            "proj_speed": 46.0,
            "knockback": 10.4,
            "cooldown": 0.50,
            "mana_cost": 15,
            "crit_bonus": 0.18,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.36, 0.22],
            "held_style": "raised",
            "desc": "70 Sát thương Nhiệt Luyện (15 MP · +18% Chí mạng) — Hai Pít-Tông ép kẹp rãnh dung nham phóng xung nhiệt siêu áp đẩy bật kẻ thù 29m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "rose_gold", 2: "copper", 3: "crimson_core", 4: "obsidian"},
                EMI_SLAG_CRIMSON,
                {},
                yaw=24.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_obsidian_foundry_gauss,
            ),
        },
        {
            "id": "railgun_pyro_slag_carbine",
            "name": "Đại Pháo Xỉ Chảy Cao Áp",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 76,
            "range": 30.0,
            "beam_range": 30.0,
            "proj_speed": 49.0,
            "knockback": 10.6,
            "cooldown": 0.50,
            "mana_cost": 16,
            "crit_bonus": 0.20,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.78, 0.24],
            "held_style": "raised",
            "desc": "76 Sát thương Nhiệt Luyện (16 MP · +20% Chí mạng) — Hộp tiếp đạn hợp kim nung đỏ xả luồng tia hỏa diệm nung chảy giáp Boss xa 30m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "lollipop_orange", 2: "paladin_ivory", 3: "gold_core", 4: "bronze"},
                EMI_SOLAR_GOLD,
                {"coils": 4, "length": 25.4, "gun_style": "carbine", "relief": RELIEF_HARLEQUIN},
                yaw=-28.0, tilt=-38.0, pitch=15.0,
            ),
        },
        {
            "id": "railgun_thermal_magma_lance",
            "name": "Pháo Thương Nhiệt Dung Nham",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 82,
            "range": 32.0,
            "beam_range": 32.0,
            "proj_speed": 52.0,
            "knockback": 11.2,
            "cooldown": 0.50,
            "mana_cost": 18,
            "crit_bonus": 0.24,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.52, 0.16],
            "held_style": "raised",
            "desc": "82 Sát thương Nhiệt Luyện (18 MP · +24% Chí mạng) — Đầu nòng gắn lưỡi thương nhật quang phóng chùm tia nhiệt hạch xuyên thẳng 32m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "solar_gold", 2: "blood_ruby", 3: "flame_core", 4: "crimson_metal"},
                EMI_MAGMA_ORANGE,
                {"coils": 4, "length": 28.0, "gun_style": "lance", "relief": RELIEF_BROCADE},
                yaw=12.0, tilt=-48.0, pitch=17.0,
            ),
        },
        {
            "id": "railgun_phoenix_hellfire_lance",
            "name": "Đại Pháo Thương Địa Ngục Phượng Hoàng",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 34.0,
            "beam_range": 34.0,
            "proj_speed": 55.0,
            "knockback": 12.0,
            "cooldown": 0.50,
            "mana_cost": 20,
            "crit_bonus": 0.26,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.90, 0.50],
            "held_style": "raised",
            "desc": "88 Sát thương Nhiệt Luyện (20 MP · +26% Chí mạng) — Tuyệt tác cánh phượng hoàng bạch kim phóng mũi lao Laser địa ngục xuyên phá 34m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
                EMI_WHITE_HOT,
                {},
                yaw=-18.0, tilt=-30.0, pitch=16.0,
                build_fn=_build_phoenix_hellfire_lance,
            ),
        },

        # ======================================================================
        # 3. ENGINEER DRONES (6) — Ember Hornet, Magma Interceptor, Phoenix Gyro & Hellfire Sentinel (dmg 58..82)
        # ======================================================================
        {
            "id": "drone_ember_gyro_scout",
            "name": "Drone Con Quay Than Hồng",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 58,
            "range": 25.0,
            "proj_speed": 36.0,
            "knockback": 5.4,
            "cooldown": 0.42,
            "mana_cost": 14,
            "glow": [1.0, 0.54, 0.18],
            "held_style": "heavy",
            "desc": "58 Sát thương Drone (14 MP) — Vòng con quay ba cánh đồng đỏ bay hộ vệ liên tục và bắn mảnh than hồng chuẩn xác tầm 25m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "copper", 2: "gold", 3: "flame_core", 4: "bronze"},
                EMI_MAGMA_ORANGE,
                {"rotors": 3, "ring_r": 9.2, "drone_style": "gyro", "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=8.0, pitch=14.0,
            ),
        },
        {
            "id": "drone_ember_hornet_stinger",
            "name": "Drone Ong Lửa Lò Rèn",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 63,
            "range": 26.0,
            "proj_speed": 38.0,
            "knockback": 5.8,
            "cooldown": 0.42,
            "mana_cost": 15,
            "glow": [1.0, 0.68, 0.22],
            "held_style": "heavy",
            "desc": "63 Sát thương Drone (15 MP) — Đôi cánh đồng bén và ngòi chích dung nham lao bám sát thiêu đốt kẻ thù không ngừng nghỉ.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "solar_gold", 2: "crimson_metal", 3: "flame_core", 4: "mahogany"},
                EMI_PHOENIX_AMBER,
                {},
                yaw=22.0, tilt=-10.0, pitch=16.0,
                build_fn=_build_ember_hornet_drone,
            ),
        },
        {
            "id": "drone_magma_interceptor",
            "name": "Drone Đánh Chặn Dung Nham",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 68,
            "range": 27.0,
            "proj_speed": 40.0,
            "knockback": 6.2,
            "cooldown": 0.40,
            "mana_cost": 16,
            "glow": [1.0, 0.34, 0.22],
            "held_style": "heavy",
            "desc": "68 Sát thương Drone (16 MP) — Hai khẩu súng hỏa diệm lắp hông tăng tốc đánh chặn mục tiêu cơ động từ cự ly 27m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "crimson_metal", 2: "brass", 3: "gold_core", 4: "obsidian"},
                EMI_HELLFIRE_RED,
                {"rotors": 4, "ring_r": 9.8, "drone_style": "interceptor", "relief": RELIEF_HARLEQUIN},
                yaw=-12.0, tilt=-14.0, pitch=12.0,
            ),
        },
        {
            "id": "drone_cinder_wasp_hunter",
            "name": "Drone Ong Bắp Cày Tro Nóng",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 72,
            "range": 28.0,
            "proj_speed": 41.0,
            "knockback": 6.6,
            "cooldown": 0.40,
            "mana_cost": 17,
            "glow": [1.0, 0.42, 0.18],
            "held_style": "heavy",
            "desc": "72 Sát thương Drone (17 MP) — Bốn Tua-Bin khí nóng đẩy mũi ngòi tro rực đâm xuyên lớp giáp dày của Boss khắp đấu trường.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "lollipop_orange", 2: "paladin_ivory", 3: "crimson_core", 4: "bronze"},
                EMI_SLAG_CRIMSON,
                {"rotors": 4, "ring_r": 9.6, "drone_style": "wasp", "relief": RELIEF_CHITIN},
                yaw=26.0, tilt=12.0, pitch=18.0,
            ),
        },
        {
            "id": "drone_phoenix_gyro_wing",
            "name": "Drone Con Quay Cánh Phượng Hoàng",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 77,
            "range": 29.0,
            "proj_speed": 43.0,
            "knockback": 7.0,
            "cooldown": 0.38,
            "mana_cost": 18,
            "glow": [1.0, 0.80, 0.28],
            "held_style": "heavy",
            "desc": "77 Sát thương Drone (18 MP) — Cặp cánh phượng hoàng mạ vàng lướt trên luồng khí nóng phóng song tia hỏa diệm truy sát tầm 29m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "rose_gold", 2: "solar_gold", 3: "flame_core", 4: "blood_ruby"},
                EMI_SOLAR_GOLD,
                {},
                yaw=-28.0, tilt=16.0, pitch=15.0,
                build_fn=_build_phoenix_gyro_drone,
            ),
        },
        {
            "id": "drone_hellfire_sentinel_orb",
            "name": "Drone Thiên Cầu Địa Ngục",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 82,
            "range": 31.0,
            "proj_speed": 45.0,
            "knockback": 7.4,
            "cooldown": 0.38,
            "mana_cost": 20,
            "glow": [1.0, 0.90, 0.50],
            "held_style": "heavy",
            "desc": "82 Sát thương Drone (20 MP) — Thiên cầu bạch kim gắn bốn bộ phản lực địa ngục tự động khóa mục tiêu và bắn Laser nhiệt tầm 31m!",
            "sculpt": _sculpt(
                "drone_core",
                {1: "paladin_ivory", 2: "blood_ruby", 3: "gold_core", 4: "crimson_metal"},
                EMI_WHITE_HOT,
                {"rotors": 4, "ring_r": 10.4, "drone_style": "sentinel", "relief": RELIEF_BROCADE},
                yaw=14.0, tilt=-18.0, pitch=17.0,
            ),
        },

        # ======================================================================
        # 4. ENGINEER TESLA (6) — Thermal Plasma-Arc, Volcanic Coils & Cinder Storm Emitters (211.1..333.3 DPS)
        # ======================================================================
        {
            "id": "tesla_thermal_plasma_arc",
            "name": "Súng Hồ Quang Nhiệt Huyết Tương",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 49,
            "range": 24.0,
            "proj_speed": 32.0,
            "knockback": 5.8,
            "cooldown": 0.36,
            "mana_cost": 11,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.54, 0.18],
            "held_style": "raised",
            "desc": "49 Sát thương Hồ Quang (11 MP · 2 Tia) — Ba vòng cuộn đồng nung đỏ phóng song tia sét nhiệt huyết tương xuyên địch tầm 24m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
                EMI_MAGMA_ORANGE,
                {"rings": 3, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
            ),
        },
        {
            "id": "tesla_volcanic_coil_projector",
            "name": "Máy Phóng Cuộn Dây Núi Lửa",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 41,
            "range": 25.0,
            "proj_speed": 33.0,
            "knockback": 6.2,
            "cooldown": 0.36,
            "mana_cost": 12,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.68, 0.22],
            "held_style": "raised",
            "desc": "41 Sát thương Hồ Quang (12 MP · 3 Tia) — Hai trống ngưng tụ dung nham khuếch đại điện trường xả ba tia hồ quang nóng bỏng 25m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "bronze", 2: "crimson_metal", 3: "gold_core", 4: "mahogany"},
                EMI_PHOENIX_AMBER,
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0,
                build_fn=_build_volcanic_coil_projector,
            ),
        },
        {
            "id": "tesla_slag_surge_inductor",
            "name": "Bộ Cảm Ứng Xung Xỉ Nóng",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 45,
            "range": 26.0,
            "proj_speed": 34.0,
            "knockback": 6.6,
            "cooldown": 0.36,
            "mana_cost": 13,
            "proj_count": 3,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.34, 0.24],
            "held_style": "raised",
            "desc": "45 Sát thương Hồ Quang (13 MP · 3 Tia) — Bốn tầng cuộn nhiệt lò đúc phóng ba luồng sét đỏ rực ziczac đốt xuyên hàng ngũ địch.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "terracotta_brick", 2: "gold", 3: "crimson_core", 4: "obsidian"},
                EMI_HELLFIRE_RED,
                {"rings": 4, "relief": RELIEF_HARLEQUIN},
                yaw=-26.0, tilt=-32.0, pitch=14.0,
            ),
        },
        {
            "id": "tesla_hellfire_twin_plasma",
            "name": "Pháo Song Nòng Huyết Tương Lửa",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 46,
            "range": 27.0,
            "proj_speed": 36.0,
            "knockback": 7.0,
            "cooldown": 0.36,
            "mana_cost": 15,
            "proj_count": 4,
            "spread_deg": 15.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.40, 0.18],
            "held_style": "raised",
            "desc": "46 Sát thương Hồ Quang (15 MP · 4 Tia) — Hai nòng dẫn lửa song song nối cầu điện áp xả chùm bốn tia sét địa ngục nghiền giáp Boss!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "crimson_metal", 2: "paladin_ivory", 3: "flame_core", 4: "bronze"},
                EMI_SLAG_CRIMSON,
                {},
                yaw=22.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_hellfire_twin_plasma_cannon,
            ),
        },
        {
            "id": "tesla_solar_forge_arc",
            "name": "Súng Hồ Quang Lò Rèn Mặt Trời",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 50,
            "range": 28.0,
            "proj_speed": 38.0,
            "knockback": 7.4,
            "cooldown": 0.36,
            "mana_cost": 16,
            "proj_count": 4,
            "spread_deg": 16.0,
            "kin_mode": "zigzag_bolt",
            "glow": [0.46, 0.90, 1.0],
            "held_style": "raised",
            "desc": "50 Sát thương Hồ Quang (16 MP · 4 Tia) — Lõi nhiệt bạch lam cực đại phóng lưới bốn tia hồ quang nhiệt độ cao cắt ngọt giáp trụ.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "lollipop_orange", 2: "solar_gold", 3: "cyan_core", 4: "crimson_metal"},
                EMI_PLASMA_BLUE,
                {"rings": 2, "relief": RELIEF_SCALES},
                yaw=-12.0, tilt=-46.0, pitch=16.0,
            ),
        },
        {
            "id": "tesla_cinder_storm_emitter",
            "name": "Máy Phát Bão Tro Địa Ngục",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 50,
            "range": 30.0,
            "proj_speed": 41.0,
            "knockback": 8.2,
            "cooldown": 0.42,
            "mana_cost": 18,
            "proj_count": 5,
            "spread_deg": 18.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.90, 0.48],
            "held_style": "raised",
            "desc": "50 Sát thương Hồ Quang (18 MP · 5 Tia) — Chảo gương bạch kim viền vàng ròng hội tụ bão tro lửa giải phóng 5 luồng hồ quang hủy diệt!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "blood_ruby"},
                EMI_WHITE_HOT,
                {},
                yaw=-28.0, tilt=-28.0, pitch=18.0,
                build_fn=_build_cinder_storm_emitter,
            ),
        },

        # ======================================================================
        # 5. ENGINEER WRENCHES (6) — Magma Spanners, Foundry Hydraulic & Thermal Calibrators (212.5..333.3 DPS)
        # ======================================================================
        {
            "id": "wrench_magma_torque_spanner",
            "name": "Cờ Lê Lực Siết Dung Nham",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 68,
            "range": 4.0,
            "knockback": 8.4,
            "cooldown": 0.32,
            "mana_cost": 5,
            "glow": [1.0, 0.54, 0.18],
            "held_style": "tool",
            "desc": "68 Sát thương Kỹ Sư (5 MP) — Ngàm đồng đỏ tôi lửa quật văng kẻ địch và tức thì ép xung toàn bộ Tháp Pháo lân cận (+55% tốc bắn 6 giây).",
            "sculpt": _sculpt(
                "wrench",
                {1: "copper", 2: "gold", 3: "flame_core", 4: "mahogany"},
                EMI_MAGMA_ORANGE,
                {"jaw_span": 6.0, "length": 27.2, "double_end": False, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "wrench_slag_valve_key",
            "name": "Cờ Lê Van Xỉ Nóng Hai Đầu",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 72,
            "range": 4.1,
            "knockback": 9.0,
            "cooldown": 0.31,
            "mana_cost": 6,
            "glow": [1.0, 0.42, 0.24],
            "held_style": "tool",
            "desc": "72 Sát thương Kỹ Sư (6 MP) — Cờ lê chữ T gắn vô-lăng đỏ chuyên vặn van xả xỉ nóng vung gọn lẹ và kích hoạt quá tải Tháp Pháo quanh chiến trường.",
            "sculpt": _sculpt(
                "wrench",
                {1: "silver", 2: "crimson_metal", 3: "flame_core", 4: "terracotta_brick"},
                EMI_HELLFIRE_RED,
                {},
                yaw=20.0, tilt=34.0, pitch=15.0,
                build_fn=_build_slag_valve_wheel_key,
            ),
        },
        {
            "id": "wrench_foundry_hydraulic_ratchet",
            "name": "Cờ Lê Thủy Lực Lò Đúc",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 78,
            "range": 4.3,
            "knockback": 9.8,
            "cooldown": 0.30,
            "mana_cost": 6,
            "glow": [1.0, 0.34, 0.24],
            "held_style": "tool",
            "desc": "78 Sát thương Kỹ Sư (6 MP) — Đầu bánh cóc cỡ lớn kết hợp Pít-Tông nhiệt đập vỡ giáp địch và bơm công suất cực đại cho Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "terracotta_brick"},
                EMI_HELLFIRE_RED,
                {},
                yaw=-30.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_foundry_hydraulic_wrench,
            ),
        },
        {
            "id": "wrench_volcanic_overdrive",
            "name": "Cờ Lê Quá Tải Núi Lửa",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 83,
            "range": 4.4,
            "knockback": 10.2,
            "cooldown": 0.29,
            "mana_cost": 7,
            "glow": [1.0, 0.42, 0.18],
            "held_style": "tool",
            "desc": "83 Sát thương Kỹ Sư (7 MP) — Ngàm hợp kim cam rực giáng đòn chấn động mạnh mẽ và đồng bộ nạp xung nhiệt hạch cho mọi Tháp Pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "lollipop_orange", 2: "paladin_ivory", 3: "crimson_core", 4: "bronze"},
                EMI_SLAG_CRIMSON,
                {"jaw_span": 7.2, "length": 29.4, "double_end": False, "relief": RELIEF_HARLEQUIN},
                yaw=22.0, tilt=-34.0, pitch=15.0,
            ),
        },
        {
            "id": "wrench_thermal_calibrator",
            "name": "Cờ Lê Hiệu Chỉnh Nhiệt Năng",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 87,
            "range": 4.6,
            "knockback": 10.6,
            "cooldown": 0.28,
            "mana_cost": 8,
            "glow": [1.0, 0.78, 0.26],
            "held_style": "tool",
            "desc": "87 Sát thương Kỹ Sư (8 MP) — Đầu âm thoa đồng hồng ôm lõi tinh thể nhiệt đập tan phòng tuyến và khuếch đại tốc bắn Tháp Pháo tức thì!",
            "sculpt": _sculpt(
                "wrench",
                {1: "rose_gold", 2: "solar_gold", 3: "gold_core", 4: "crimson_metal"},
                EMI_SOLAR_GOLD,
                {},
                yaw=-12.0, tilt=-46.0, pitch=17.0,
                build_fn=_build_thermal_calibrator_wrench,
            ),
        },
        {
            "id": "wrench_phoenix_forge_spanner",
            "name": "Cờ Lê Đại Rèn Phượng Hoàng",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 90,
            "range": 4.7,
            "knockback": 11.2,
            "cooldown": 0.27,
            "mana_cost": 9,
            "glow": [1.0, 0.90, 0.50],
            "held_style": "tool",
            "desc": "90 Sát thương Kỹ Sư (9 MP) — Tuyệt tác cờ lê bạch kim hai đầu nạm lõi phượng hoàng quật ngã Boss và ép xung toàn bộ hỏa lực cơ khí!",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "blood_ruby"},
                EMI_WHITE_HOT,
                {"jaw_span": 7.6, "length": 30.6, "double_end": True, "relief": RELIEF_BROCADE},
                yaw=26.0, tilt=-28.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 6. ENGINEER MINES (6) — Molten Cluster, Cinder Napalm & Volcanic Pressure Mines (212.5..330.6 DPS)
        # ======================================================================
        {
            "id": "mine_molten_cluster_sea",
            "name": "Thủy Lôi Chùm Dung Nham",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 62,
            "range": 19.0,
            "proj_speed": 19.5,
            "knockback": 8.8,
            "cooldown": 0.48,
            "mana_cost": 10,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.54, 0.18],
            "held_style": "heavy",
            "desc": "62 Sát thương Mìn Nổ (10 MP · 2 Quả) — Rải đôi thủy lôi 6 gai bọc đồng nung kích nổ làn sóng dung nham nóng chảy đốt cháy kẻ địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
                EMI_MAGMA_ORANGE,
                {"spikes": 6, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=2.0, pitch=15.0,
            ),
        },
        {
            "id": "mine_cinder_napalm_canister",
            "name": "Mìn Bẫy Lửa Tro Tàn",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 67,
            "range": 20.0,
            "proj_speed": 20.5,
            "knockback": 9.4,
            "cooldown": 0.47,
            "mana_cost": 11,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.68, 0.22],
            "held_style": "heavy",
            "desc": "67 Sát thương Mìn Nổ (11 MP · 2 Quả) — Bình trụ nén dầu lửa tro tàn gắn sáu vòi phun nổ tung thiêu rụi cả đám đông quái vật.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "crimson_metal", 2: "brass", 3: "gold_core", 4: "terracotta_brick"},
                EMI_PHOENIX_AMBER,
                {},
                yaw=24.0, tilt=-8.0, pitch=13.0,
                build_fn=_build_cinder_napalm_canister_mine,
            ),
        },
        {
            "id": "mine_slag_burst_charge",
            "name": "Mìn Nổ Vỡ Xỉ Nung",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 68,
            "range": 20.0,
            "proj_speed": 21.0,
            "knockback": 10.0,
            "cooldown": 0.50,
            "mana_cost": 13,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.36, 0.22],
            "held_style": "heavy",
            "desc": "68 Sát thương Mìn Nổ (13 MP · 3 Quả) — Chùm ba quả mìn 8 gai nhồi xỉ nóng lò rèn tạo vụ nổ mảnh kim loại nóng đỏ dây chuyền.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "bronze", 2: "lollipop_orange", 3: "flame_core", 4: "obsidian"},
                EMI_HELLFIRE_RED,
                {"spikes": 8, "relief": RELIEF_VORONOI_BASALT},
                yaw=16.0, tilt=12.0, pitch=16.0,
            ),
        },
        {
            "id": "mine_hellfire_shrapnel_orb",
            "name": "Thủy Lôi Mảnh Lửa Địa Ngục",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 74,
            "range": 21.0,
            "proj_speed": 21.5,
            "knockback": 10.8,
            "cooldown": 0.50,
            "mana_cost": 14,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.34, 0.24],
            "held_style": "heavy",
            "desc": "74 Sát thương Mìn Nổ (14 MP · 3 Quả) — Ba khối cầu hồng ngọc 5 gai nổ tung phát tán mảnh lửa địa ngục xé toạc phòng tuyến địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "blood_ruby", 2: "gold", 3: "crimson_core", 4: "mahogany"},
                EMI_SLAG_CRIMSON,
                {"spikes": 5, "relief": RELIEF_HARLEQUIN},
                yaw=-14.0, tilt=-14.0, pitch=17.0,
            ),
        },
        {
            "id": "mine_volcanic_pressure_trap",
            "name": "Mìn Áp Suất Lòng Núi Lửa",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 80,
            "range": 22.0,
            "proj_speed": 22.0,
            "knockback": 11.4,
            "cooldown": 0.50,
            "mana_cost": 16,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.78, 0.26],
            "held_style": "heavy",
            "desc": "80 Sát thương Mìn Nổ (16 MP · 3 Quả) — Bộ ba bẫy áp suất tinh thể dung nham kích nổ cột lửa núi lửa khi quái vật vừa chạm vào.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "solar_gold", 2: "paladin_ivory", 3: "flame_core", 4: "crimson_metal"},
                EMI_SOLAR_GOLD,
                {},
                yaw=-28.0, tilt=10.0, pitch=18.0,
                build_fn=_build_volcanic_pressure_mine,
            ),
        },
        {
            "id": "mine_phoenix_supernova_bomb",
            "name": "Thủy Lôi Bùng Nổ Phượng Hoàng",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 83,
            "range": 23.0,
            "proj_speed": 23.0,
            "knockback": 12.2,
            "cooldown": 0.49,
            "mana_cost": 17,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": [1.0, 0.90, 0.50],
            "held_style": "heavy",
            "desc": "83 Sát thương Mìn Nổ (17 MP · 3 Quả) — Bộ ba thủy lôi 10 gai bạch kim nén tinh hoa lửa phượng hoàng đánh sập mọi lớp giáp Boss!",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "blood_ruby"},
                EMI_WHITE_HOT,
                {"spikes": 10, "relief": RELIEF_BROCADE},
                yaw=28.0, tilt=-6.0, pitch=19.0,
            ),
        },

        # ======================================================================
        # 7. ENGINEER DRILLS & MAGMA-BORES (4) — power: 165, 178, 192, 205 | combat dmg 34..44 (178.9..220.0 DPS)
        # ======================================================================
        {
            "id": "drill_magma_rotary_bore",
            "name": "Mũi Khoan Xoắn Dung Nham",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 165,
            "mine_dps": 242.0,
            "damage": 34,
            "range": 3.7,
            "knockback": 6.4,
            "cooldown": 0.19,
            "glow": [1.0, 0.54, 0.18],
            "held_style": "tool",
            "desc": "Sức đào 165 (Tốc phá đá 242/giây) — Mũi khoan 4 rãnh chạy Tua-Bin nhiệt cắt xuyên tầng đá bazan và mạch quặng dung nham nhanh gọn.",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
                EMI_MAGMA_ORANGE,
                {"flutes": 4, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
            ),
        },
        {
            "id": "pickaxe_volcanic_slag_breaker",
            "name": "Cúp Phá Đá Xỉ Núi Lửa",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 178,
            "mine_dps": 266.0,
            "damage": 38,
            "range": 3.9,
            "knockback": 7.0,
            "cooldown": 0.20,
            "glow": [1.0, 0.68, 0.22],
            "held_style": "tool",
            "desc": "Sức đào 178 (Tốc phá đá 266/giây) — Lưỡi cúp đôi tôi trong lò dung nham bổ vỡ lớp đá hắc diện thạch và mạch quặng địa ngục dễ dàng.",
            "sculpt": _sculpt(
                "pickaxe",
                {1: "crimson_metal", 2: "gold", 3: "gold_core", 4: "mahogany"},
                EMI_PHOENIX_AMBER,
                {"span": 12.8, "relief": RELIEF_VORONOI_BASALT},
                yaw=18.0, tilt=-42.0, pitch=15.0,
            ),
        },
        {
            "id": "drill_foundry_twin_magma_bore",
            "name": "Máy Khoan Đôi Lò Rèn Địa Ngục",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 192,
            "mine_dps": 294.0,
            "damage": 41,
            "range": 4.0,
            "knockback": 7.4,
            "cooldown": 0.20,
            "glow": [1.0, 0.36, 0.22],
            "held_style": "tool",
            "desc": "Sức đào 192 (Tốc phá đá 294/giây) — Cặp mũi xoắn ngược chiều đẩy bằng Pít-Tông nhiệt nghiền nát mọi tầng khoáng thạch cứng nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "lollipop_orange", 2: "paladin_ivory", 3: "flame_core", 4: "bronze"},
                EMI_HELLFIRE_RED,
                {},
                yaw=-12.0, tilt=-46.0, pitch=14.0,
                build_fn=_build_magma_twin_bore_drill,
            ),
        },
        {
            "id": "drill_phoenix_thermal_laser",
            "name": "Mũi Cắt Laser Nhiệt Phượng Hoàng",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 205,
            "mine_dps": 322.0,
            "damage": 44,
            "range": 4.2,
            "knockback": 7.8,
            "cooldown": 0.20,
            "glow": [1.0, 0.90, 0.50],
            "held_style": "tool",
            "desc": "Sức đào 205 (Tốc phá đá 322/giây) — Mũi cắt 7 rãnh bạch kim hội tụ tia Laser nhiệt phượng hoàng xẻ ngọt tầng lõi địa ngục sâu nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "blood_ruby"},
                EMI_WHITE_HOT,
                {"flutes": 7, "relief": RELIEF_BROCADE},
                yaw=24.0, tilt=-32.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 8. MELEE WAVE — PHOENIX SABRE, OBSIDIAN CINDER, MAGMA HYDRA & FOUNDRY GREATSWORD (4) — 231.3..330.6 DPS
        # ======================================================================
        {
            "id": "sword_phoenix_flame_sabre",
            "name": "Quân Đao Lửa Phượng Hoàng",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 43,
            "range": 3.8,
            "proj_speed": 30.0,
            "knockback": 8.4,
            "cooldown": 0.32,
            "proj_count": 1,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.68, 0.22],
            "held_style": "tool",
            "desc": "43 Sát thương Cận Chiến — Lưỡi đao cong nhật quang chém chớp nhoáng và phóng luồng sóng hỏa diệm ziczac đốt xuyên mục tiêu.",
            "sculpt": _sculpt(
                "sword",
                {1: "solar_gold", 2: "crimson_metal", 3: "flame_core", 4: "mahogany"},
                EMI_PHOENIX_AMBER,
                {"blade_w": 4.8, "length": 34.6, "guard_span": 2.2, "curve": 4.8, "gear_guard": False, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-40.0, pitch=13.0, icon_fill=26.6,
            ),
        },
        {
            "id": "sword_obsidian_cinder_blade",
            "name": "Kiếm Lưỡi Tro Đá Hắc Diện",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 42,
            "range": 4.1,
            "proj_speed": 28.0,
            "knockback": 10.8,
            "cooldown": 0.39,
            "proj_count": 2,
            "spread_deg": 13.0,
            "kin_mode": "straight",
            "glow": [1.0, 0.34, 0.24],
            "held_style": "tool",
            "desc": "42 Sát thương Cận Chiến (2 Sóng Lửa) — Lưỡi kiếm đỏ rực nạm viền vàng ròng tôi từ đá hắc diện quét cặp sóng tro lửa càn quét địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "obsidian"},
                EMI_HELLFIRE_RED,
                {"blade_w": 5.0, "length": 36.2, "guard_span": 2.7, "curve": 0.0, "gear_guard": False, "relief": RELIEF_VORONOI_BASALT},
                yaw=16.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
            ),
        },
        {
            "id": "sword_magma_hydra_claymore",
            "name": "Đại Kiếm Hỏa Xà Pyroth",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 44,
            "range": 4.2,
            "proj_speed": 32.0,
            "knockback": 9.8,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.52, 0.16],
            "held_style": "tool",
            "desc": "44 Sát thương Cận Chiến (2 Tia Kiếm) — Chắn tay nanh rồng Hỏa Xà Pyroth hội tụ nhiệt dung nham phóng song kiếm khí gia tốc cực nhanh!",
            "sculpt": _sculpt(
                "sword",
                {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "blood_ruby"},
                EMI_MAGMA_ORANGE,
                {},
                yaw=-12.0, tilt=-46.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_hydra_magma_claymore,
            ),
        },
        {
            "id": "sword_molten_foundry_greatsword",
            "name": "Trọng Kiếm Đại Lò Rèn Chảy",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 49,
            "range": 4.4,
            "proj_speed": 32.0,
            "knockback": 11.6,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "sine_slither",
            "glow": [1.0, 0.90, 0.48],
            "held_style": "tool",
            "desc": "49 Sát thương Cận Chiến (2 Sóng Nhiệt) — Trọng kiếm bản lớn bạch kim gắn bánh răng lò rèn xả đôi sóng dung nham chẻ đôi giáp Boss!",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
                EMI_WHITE_HOT,
                {"blade_w": 5.6, "length": 37.0, "guard_span": 2.9, "curve": 0.0, "gear_guard": True, "relief": RELIEF_BROCADE},
                yaw=24.0, tilt=-30.0, pitch=15.0, icon_fill=26.8,
            ),
        },

        # ======================================================================
        # 9. RANGER — CINDER COMPOUND BOW, VOLCANIC CROSSBOW, PHOENIX BOW & THERMAL RIFLE (4) — 218.8..328.1 DPS
        # ======================================================================
        {
            "id": "bow_cinder_compound",
            "name": "Cung Ròng Rọc Tro Nóng",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 45,
            "range": 24.0,
            "proj_speed": 33.0,
            "knockback": 6.0,
            "cooldown": 0.32,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.14,
            "kin_mode": "straight",
            "glow": [1.0, 0.54, 0.18],
            "held_style": "raised",
            "desc": "45 Sát thương Xạ Thủ (2 Tên · +14% Chí mạng) — Ròng rọc đồng chịu nhiệt căng dây phóng đôi mũi tên tro lửa xuyên phá tầm 24m.",
            "sculpt": _sculpt(
                "bow",
                {1: "copper", 2: "gold", 3: "flame_core", 4: "bronze"},
                EMI_MAGMA_ORANGE,
                {"arch": 9.8, "compound": True, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-22.0, tilt=-36.0, pitch=12.0, icon_fill=25.6,
            ),
        },
        {
            "id": "crossbow_volcanic_repeater",
            "name": "Nỏ Liên Thanh Núi Lửa",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 49,
            "range": 25.0,
            "proj_speed": 36.0,
            "knockback": 6.6,
            "cooldown": 0.30,
            "proj_count": 2,
            "spread_deg": 7.0,
            "crit_bonus": 0.16,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.68, 0.22],
            "held_style": "raised",
            "desc": "49 Sát thương Xạ Thủ (2 Tiễn · +16% Chí mạng) — Cơ cấu tự nạp bằng lò xo tôi lửa bắn liên thanh hai mũi hỏa tiễn gia tốc cực nhanh.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "crimson_metal", 2: "brass", 3: "gold_core", 4: "mahogany"},
                EMI_PHOENIX_AMBER,
                {"span": 12.6, "relief": RELIEF_HARLEQUIN},
                yaw=18.0, tilt=-40.0, pitch=14.0,
            ),
        },
        {
            "id": "bow_phoenix_flame_recurve",
            "name": "Thần Cung Hỏa Vũ Phượng Hoàng",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 42,
            "range": 27.0,
            "proj_speed": 39.0,
            "knockback": 6.8,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.20,
            "kin_mode": "sine_slither",
            "glow": [1.0, 0.34, 0.24],
            "held_style": "raised",
            "desc": "42 Sát thương Xạ Thủ (3 Tên · +20% Chí mạng) — Cánh cung vàng ròng nạm hồng ngọc bắn ba mũi tên hỏa vũ lượn sóng thiêu đốt Boss.",
            "sculpt": _sculpt(
                "bow",
                {1: "solar_gold", 2: "blood_ruby", 3: "flame_core", 4: "rose_gold"},
                EMI_HELLFIRE_RED,
                {"arch": 10.8, "compound": False, "relief": RELIEF_FEATHER_BARBS},
                yaw=-14.0, tilt=-44.0, pitch=16.0, icon_fill=26.2,
            ),
        },
        {
            "id": "rifle_thermal_magma_hunter",
            "name": "Súng Săn Nhiệt Dung Nham",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 45,
            "range": 30.0,
            "proj_speed": 43.0,
            "knockback": 7.2,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 8.0,
            "crit_bonus": 0.24,
            "kin_mode": "accel_lance",
            "glow": [1.0, 0.90, 0.50],
            "held_style": "raised",
            "desc": "45 Sát thương Xạ Thủ (3 Phát · +24% Chí mạng) — Súng săn báng gỗ gụ gắn cánh cung đồng đỏ xả loạt ba phát đạn nhiệt xuyên giáp 30m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "paladin_ivory", 2: "copper", 3: "flame_core", 4: "mahogany"},
                EMI_WHITE_HOT,
                {},
                yaw=24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_ranger_thermal_magma_rifle,
            ),
        },

        # ======================================================================
        # 10. MAGE — VOLCANIC GRIMOIRE, MAGMA CONDENSER & PHOENIX ASTROLABE (3) — 231.3..333.3 DPS
        # ======================================================================
        {
            "id": "tome_volcanic_foundry_grimoire",
            "name": "Ma Thư Lò Đúc Núi Lửa",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 47,
            "range": 23.0,
            "proj_speed": 28.0,
            "knockback": 6.2,
            "cooldown": 0.32,
            "mana_cost": 12,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "homing",
            "glow": [1.0, 0.54, 0.18],
            "held_style": "heavy",
            "desc": "47 Sát thương Phép (12 MP · 2 Cầu Truy Kích) — Cổ thư khắc hỏa chú lò đúc phóng cặp cầu dung nham tự động săn đuổi mục tiêu.",
            "sculpt": _sculpt(
                "tome",
                {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "mahogany"},
                EMI_MAGMA_ORANGE,
                {"relief": RELIEF_BROCADE},
                yaw=-20.0, tilt=6.0, pitch=14.0,
            ),
        },
        {
            "id": "staff_magma_condenser",
            "name": "Trượng Ngưng Tụ Dung Nham",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 41,
            "range": 25.0,
            "proj_speed": 31.0,
            "knockback": 6.6,
            "cooldown": 0.37,
            "mana_cost": 14,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.68, 0.22],
            "held_style": "raised",
            "desc": "41 Sát thương Phép (14 MP · 3 Tia) — Song trụ ngưng nhiệt bằng đồng thau phóng ba tia hỏa lôi sắc lẹm xuyên thủng kẻ địch tầm 25m.",
            "sculpt": _sculpt(
                "staff",
                {1: "copper", 2: "brass", 3: "gold_core", 4: "bronze"},
                EMI_PHOENIX_AMBER,
                {"head_r": 6.0, "staff_style": "condenser", "relief": RELIEF_HARLEQUIN},
                yaw=18.0, tilt=-40.0, pitch=14.0, icon_fill=26.6,
            ),
        },
        {
            "id": "staff_phoenix_astrolabe",
            "name": "Quyền Trượng Tinh Bàn Phượng Hoàng",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 51,
            "range": 27.0,
            "proj_speed": 34.0,
            "knockback": 7.4,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 3,
            "spread_deg": 11.0,
            "kin_mode": "sine_slither",
            "glow": [1.0, 0.90, 0.48],
            "held_style": "raised",
            "desc": "51 Sát thương Phép (17 MP · 3 Tia) — Tinh bàn bạch kim viền nhật quang hội tụ tinh hoa lửa phượng hoàng phóng ba luồng hỏa quang xuyên giáp!",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "blood_ruby"},
                EMI_WHITE_HOT,
                {"head_r": 6.3, "staff_style": "astrolabe", "relief": RELIEF_FLUTED_ARMOR},
                yaw=-24.0, tilt=-34.0, pitch=16.0, icon_fill=26.6,
            ),
        },

        # ======================================================================
        # 11. SUMMONER — 2x MOLTEN CHAIN WHIPS + 1x EMBER HORNET SWARM STAFF (3)
        # ======================================================================
        {
            "id": "whip_molten_slag_chain",
            "name": "Roi Xích Xỉ Dung Nham",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 46,
            "range": 5.5,
            "proj_speed": 30.0,
            "knockback": 6.6,
            "cooldown": 0.32,
            "glow": [1.0, 0.54, 0.18],
            "held_style": "tool",
            "desc": "46 Sát thương Triệu Hồi — Quất dải xích đồng nóng chảy khắc Ấn Tập Trung (+20% sát thương Triệu Hồi 5 giây) và phóng tia truy kích.",
            "sculpt": _sculpt(
                "whip",
                {1: "copper", 2: "gold", 3: "flame_core", 4: "bronze"},
                EMI_MAGMA_ORANGE,
                {"relief": RELIEF_FLUTED_ARMOR},
                yaw=-24.0, tilt=-28.0, pitch=14.0, icon_fill=26.4,
            ),
        },
        {
            "id": "whip_hellfire_ember_lash",
            "name": "Roi Song Xích Địa Ngục",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 58,
            "range": 5.9,
            "proj_speed": 33.0,
            "knockback": 7.4,
            "cooldown": 0.30,
            "glow": [1.0, 0.34, 0.24],
            "held_style": "tool",
            "desc": "58 Sát thương Triệu Hồi — Roi hai nhánh nạm gai lửa địa ngục quất rộng 5.9m, hiệu triệu toàn bộ đàn ong và drone dồn hỏa lực vào Boss!",
            "sculpt": _sculpt(
                "whip",
                {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "mahogany"},
                EMI_HELLFIRE_RED,
                {},
                yaw=26.0, tilt=26.0, pitch=15.0, icon_fill=26.4,
                build_fn=_build_molten_barbed_chain_whip,
            ),
        },
        {
            "id": "staff_ember_hornet_swarm",
            "name": "Gậy Triệu Hồi Đàn Ong Lửa",
            "kind": "summoner_bee",
            "weapon_class": "summoner",
            "damage": 64,
            "range": 24.0,
            "proj_speed": 32.0,
            "knockback": 6.0,
            "cooldown": 0.21,
            "mana_cost": 14,
            "max_summons": 6,
            "glow": [1.0, 0.68, 0.22],
            "held_style": "raised",
            "desc": "64 Sát thương Triệu Hồi (14 MP · Tối đa 6 Ong) — Triệu hồi đàn ong lửa lò rèn cánh đồng rực bám đuổi và châm chích thiêu đốt mục tiêu!",
            "sculpt": _sculpt(
                "staff",
                {1: "solar_gold", 2: "copper", 3: "flame_core", 4: "bronze"},
                EMI_PHOENIX_AMBER,
                {"head_r": 6.6, "staff_style": "hornet", "relief": RELIEF_CHITIN},
                yaw=-26.0, tilt=-38.0, pitch=16.0, icon_fill=27.0,
            ),
        },

        # ======================================================================
        # 12. ROGUE — VOLCANIC SLAG DAGGERS, PHOENIX CHAKRAM & EMBER TALON SAI (3) — 229.6..332.1 DPS
        # ======================================================================
        {
            "id": "dagger_volcanic_slag_fang",
            "name": "Đoản Kiếm Nanh Xỉ Núi Lửa",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 43,
            "range": 21.0,
            "proj_speed": 36.0,
            "knockback": 5.6,
            "cooldown": 0.27,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.18,
            "kin_mode": "straight",
            "glow": [1.0, 0.54, 0.18],
            "held_style": "tool",
            "desc": "43 Sát thương Sát Thủ (2 Phi Đao · +18% Chí mạng) — Cặp chủy thủ nanh xỉ nóng phóng tốc độ cao, kích hoạt Đòn Ẩn Thân nhân đôi sát thương.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
                EMI_MAGMA_ORANGE,
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0, icon_fill=26.6,
                build_fn=_build_volcanic_slag_fang_dagger,
            ),
        },
        {
            "id": "chakram_fiery_phoenix_disc",
            "name": "Luân Đao Lửa Phượng Hoàng",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 51,
            "range": 23.0,
            "proj_speed": 34.0,
            "knockback": 6.8,
            "cooldown": 0.28,
            "proj_count": 2,
            "spread_deg": 11.0,
            "crit_bonus": 0.22,
            "kin_mode": "boomerang",
            "glow": [1.0, 0.34, 0.24],
            "held_style": "heavy",
            "desc": "51 Sát thương Sát Thủ (2 Luân Đao · +22% Chí mạng) — Vành luân đao nhật quang viền hồng ngọc xoáy quay về chém xuyên hàng địch hai chiều.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "solar_gold", 2: "blood_ruby", 3: "flame_core", 4: "crimson_metal"},
                EMI_HELLFIRE_RED,
                {"is_chakram": True, "relief": RELIEF_HARLEQUIN},
                yaw=-16.0, tilt=8.0, pitch=16.0,
            ),
        },
        {
            "id": "dagger_phoenix_ember_talon",
            "name": "Song Trảo Lửa Phượng Hoàng",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 50,
            "range": 24.0,
            "proj_speed": 40.0,
            "knockback": 6.4,
            "cooldown": 0.28,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.26,
            "kin_mode": "zigzag_bolt",
            "glow": [1.0, 0.90, 0.48],
            "held_style": "tool",
            "desc": "50 Sát thương Sát Thủ (3 Phi Đao · +26% Chí mạng) — Chủy thủ ba ngạnh móng phượng hoàng phóng đường ziczac rực lửa đánh úp chí mạng!",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "paladin_ivory", 2: "lollipop_orange", 3: "gold_core", 4: "crimson_metal"},
                EMI_WHITE_HOT,
                {},
                yaw=22.0, tilt=-44.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_phoenix_ember_talon_sai,
            ),
        },

        # ======================================================================
        # 13. PALADIN — MAGMA FORGE WARHAMMER, CINDER PHOENIX LANCE & VOLCANIC BASTION MAUL (3) — 228.9..330.6 DPS
        # ======================================================================
        {
            "id": "hammer_magma_forge_warhammer",
            "name": "Chiến Chùy Lò Rèn Dung Nham",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 49,
            "range": 18.0,
            "proj_speed": 27.0,
            "knockback": 11.4,
            "cooldown": 0.38,
            "mana_cost": 10,
            "glow": [1.0, 0.54, 0.18],
            "held_style": "tool",
            "desc": "49 Sát thương Thánh Kỵ Sĩ (10 MP) — Đầu búa đồng rèn dung nham giáng sấm mở Vòng Thánh Địa hồi máu và bắn thương lửa xuyên địch.",
            "sculpt": _sculpt(
                "hammer",
                {1: "copper", 2: "gold", 3: "flame_core", 4: "bronze"},
                EMI_MAGMA_ORANGE,
                {"head_w": 16.6, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
            ),
        },
        {
            "id": "lance_cinder_phoenix_spear",
            "name": "Hỏa Thương Phượng Hoàng Solenne",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 55,
            "range": 5.0,
            "proj_speed": 31.0,
            "knockback": 12.2,
            "cooldown": 0.37,
            "mana_cost": 12,
            "glow": [1.0, 0.68, 0.22],
            "held_style": "tool",
            "desc": "55 Sát thương Thánh Kỵ Sĩ (12 MP) — Mũi hỏa thương của Phượng Hoàng Solenne đâm xung kích hất văng kẻ địch và trải Thánh Địa lửa thiêng.",
            "sculpt": _sculpt(
                "lance",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
                EMI_PHOENIX_AMBER,
                {"relief": RELIEF_SCALES},
                yaw=18.0, tilt=-42.0, pitch=14.0, icon_fill=27.0,
            ),
        },
        {
            "id": "hammer_volcanic_bastion_maul",
            "name": "Thánh Chùy Thành Lũy Núi Lửa",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 67,
            "range": 20.0,
            "proj_speed": 31.0,
            "knockback": 13.0,
            "cooldown": 0.36,
            "mana_cost": 14,
            "glow": [1.0, 0.90, 0.48],
            "held_style": "tool",
            "desc": "67 Sát thương Thánh Kỵ Sĩ (14 MP) — Đại chùy đe núi lửa gắn đôi cánh hồng ngọc giáng đòn phán quyết và triệu hồi Thánh Địa bất diệt!",
            "sculpt": _sculpt(
                "hammer",
                {1: "solar_gold", 2: "blood_ruby", 3: "gold_core", 4: "bronze"},
                EMI_WHITE_HOT,
                {},
                yaw=-28.0, tilt=-40.0, pitch=16.0,
                build_fn=_build_volcanic_bastion_maul,
            ),
        },

        # ======================================================================
        # 14. BARD — EMBER HORN-LUTE & PHOENIX FLAME HARP (2) — 260.0..333.3 DPS
        # ======================================================================
        {
            "id": "lute_ember_horn_resonator",
            "name": "Đàn Tỳ Bà Cộng Hưởng Than Hồng",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 50,
            "range": 22.0,
            "proj_speed": 27.0,
            "knockback": 6.0,
            "cooldown": 0.30,
            "mana_cost": 10,
            "proj_count": 2,
            "spread_deg": 11.0,
            "glow": [1.0, 0.54, 0.18],
            "held_style": "heavy",
            "desc": "50 Sát thương Nhạc Sư (10 MP · 2 Nốt) — Hộp đàn đồng nung đỏ cộng hưởng ngân vang hai nốt hỏa khúc xuyên giáp và luân chuyển 3 hào quang cổ vũ.",
            "sculpt": _sculpt(
                "instrument",
                {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "mahogany"},
                EMI_MAGMA_ORANGE,
                {"is_harp": False, "relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=-12.0, pitch=14.0,
            ),
        },
        {
            "id": "harp_phoenix_flame_symphony",
            "name": "Đàn Hạc Hỏa Vũ Phượng Hoàng",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 51,
            "range": 24.0,
            "proj_speed": 30.0,
            "knockback": 6.8,
            "cooldown": 0.36,
            "mana_cost": 13,
            "proj_count": 3,
            "spread_deg": 13.0,
            "glow": [1.0, 0.90, 0.48],
            "held_style": "heavy",
            "desc": "51 Sát thương Nhạc Sư (13 MP · 3 Nốt) — Khung đàn nhật quang căng dây lửa phượng hoàng tấu khúc giao hưởng bất tử tiếp sức toàn đội!",
            "sculpt": _sculpt(
                "instrument",
                {1: "solar_gold", 2: "paladin_ivory", 3: "flame_core", 4: "crimson_metal"},
                EMI_WHITE_HOT,
                {"is_harp": True, "relief": RELIEF_BROCADE},
                yaw=18.0, tilt=8.0, pitch=12.0,
            ),
        },

        # ======================================================================
        # 15. ALCHEMIST — MOLTEN THERMITE COMBAT GRENADE-ALEMBICS (2) — 258.1..326.5 DPS
        # ======================================================================
        {
            "id": "flask_molten_thermite_grenade",
            "name": "Bình Lựu Đạn Nhiệt Nhôm Chảy",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 51,
            "range": 20.0,
            "proj_speed": 23.0,
            "knockback": 7.2,
            "cooldown": 0.31,
            "proj_count": 2,
            "glow": [1.0, 0.54, 0.18],
            "held_style": "heavy",
            "desc": "51 Sát thương Giả Kim (2 Bình) — Bình lồng đồng chứa hỗn hợp nhiệt nhôm nóng chảy nảy bật hai lần làm tan chảy giáp kẻ địch diện rộng.",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "copper", 2: "gold", 3: "flame_core", 4: "terracotta_brick"},
                EMI_MAGMA_ORANGE,
                {"shape": "erlenmeyer"},
                yaw=-18.0, tilt=6.0, pitch=14.0,
            ),
        },
        {
            "id": "flask_phoenix_thermite_alembic",
            "name": "Bình Chưng Cất Nhiệt Lửa Phượng Hoàng",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 55,
            "range": 21.0,
            "proj_speed": 24.5,
            "knockback": 8.0,
            "cooldown": 0.34,
            "proj_count": 3,
            "glow": [1.0, 0.90, 0.48],
            "held_style": "heavy",
            "desc": "55 Sát thương Giả Kim (3 Bình) — Bộ ba bình hình thoi chứa tinh chất lửa phượng hoàng nổ nảy dây chuyền thiêu rụi đội hình Boss!",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "solar_gold", 2: "blood_ruby", 3: "gold_core", 4: "rose_gold"},
                EMI_WHITE_HOT,
                {"shape": "diamond"},
                yaw=22.0, tilt=-8.0, pitch=16.0,
            ),
        },

        # ======================================================================
        # 16. REAPER — BRIGHT CRIMSON/GOLD & PHOENIX MOLTEN SCYTHES (2) — 261.1..334.3 DPS
        # ======================================================================
        {
            "id": "scythe_molten_slag_reaper",
            "name": "Lưỡi Hái Dung Nham Rực Cháy",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 52,
            "range": 4.6,
            "proj_speed": 27.0,
            "knockback": 9.2,
            "cooldown": 0.36,
            "glow": [1.0, 0.36, 0.22],
            "held_style": "tool",
            "desc": "52 Sát thương Tử Thần — Lưỡi liềm thép đỏ viền vàng ròng quét vòng 360 độ và ném lưỡi hái dung nham xoay rực lửa hồi về tay.",
            "sculpt": _sculpt(
                "scythe",
                {1: "crimson_metal", 2: "solar_gold", 3: "flame_core", 4: "bronze"},
                EMI_HELLFIRE_RED,
                {"relief": RELIEF_VORONOI_BASALT},
                yaw=-22.0, tilt=-30.0, pitch=13.0, icon_fill=27.0,
            ),
        },
        {
            "id": "scythe_phoenix_hellfire_halberd",
            "name": "Song Liêm Địa Ngục Phượng Hoàng",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 65,
            "range": 4.8,
            "proj_speed": 30.0,
            "knockback": 10.2,
            "cooldown": 0.35,
            "glow": [1.0, 0.90, 0.48],
            "held_style": "tool",
            "desc": "65 Sát thương Tử Thần — Đại liêm đôi nhật quang viền bạch kim gặt linh hồn hỏa ngục và phóng vầng trăng lửa phượng hoàng hồi chuyển!",
            "sculpt": _sculpt(
                "scythe",
                {1: "solar_gold", 2: "paladin_ivory", 3: "flame_core", 4: "blood_ruby"},
                EMI_WHITE_HOT,
                {},
                yaw=24.0, tilt=24.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_phoenix_twin_crescent_scythe,
            ),
        },

        # ======================================================================
        # 17. CHRONOMANCER — SOLAR-CINDER ASTROLABE & HOURGLASS ORBS (2) — 258.1..326.5 DPS
        # ======================================================================
        {
            "id": "orb_solar_cinder_astrolabe",
            "name": "Tinh Bàn Tro Nhật Quang",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 53,
            "range": 23.0,
            "proj_speed": 29.0,
            "knockback": 6.8,
            "cooldown": 0.31,
            "mana_cost": 12,
            "proj_count": 2,
            "spread_deg": 10.0,
            "glow": [1.0, 0.68, 0.22],
            "held_style": "heavy",
            "desc": "53 Sát thương Thời Không (12 MP · 2 Tia Truy Kích) — Tinh bàn đồng lửa bẻ cong nhịp thời gian làm chậm kẻ địch diện rộng 3 giây và hồi chiêu Lướt.",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "copper", 2: "solar_gold", 3: "flame_core", 4: "crimson_metal"},
                EMI_PHOENIX_AMBER,
                {"relief": RELIEF_FLUTED_ARMOR},
                yaw=-20.0, tilt=4.0, pitch=14.0,
            ),
        },
        {
            "id": "orb_phoenix_cinder_hourglass",
            "name": "Thiên Cầu Đồng Hồ Cát Tro Lửa",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 58,
            "range": 25.0,
            "proj_speed": 32.0,
            "knockback": 7.8,
            "cooldown": 0.34,
            "mana_cost": 15,
            "proj_count": 3,
            "spread_deg": 12.0,
            "glow": [1.0, 0.90, 0.48],
            "held_style": "heavy",
            "desc": "58 Sát thương Thời Không (15 MP · 3 Tia Truy Kích) — Đồng hồ cát tro lửa trong vòng nhật quang ngưng tụ dòng thời gian và phóng 3 lưỡi quang truy sát Boss!",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "paladin_ivory", 2: "solar_gold", 3: "gold_core", 4: "blood_ruby"},
                EMI_WHITE_HOT,
                {},
                yaw=24.0, tilt=-10.0, pitch=18.0,
                build_fn=_build_solar_cinder_hourglass_orb,
            ),
        },
    ]

    recipes: list[dict[str, Any]] = [
        # 1. Engineer Turrets (7)
        _rec("turret_molten_slag_sentry", {"mat_magma_ingot": 7, "mat_thermal_valve": 4, "mat_hellfire_servo": 2, "mat_pyro_capacitor": 2}),
        _rec("turret_hellfire_gatling_pod", {"mat_magma_ingot": 8, "mat_obsidian_plate": 4, "mat_hellfire_servo": 3, "mat_brass_gear": 4}),
        _rec("turret_slag_crucible_cannon", {"mat_magma_ingot": 8, "mat_thermal_valve": 5, "mat_cinder_core": 3, "mat_obsidian_plate": 4}),
        _rec("turret_volcanic_mortar_battery", {"mat_magma_ingot": 9, "mat_cinder_core": 5, "mat_obsidian_plate": 5, "mat_thermal_valve": 4}, "station_furnace"),
        _rec("turret_pyro_arc_pylon", {"mat_magma_ingot": 9, "mat_pyro_capacitor": 5, "mat_volcanic_circuit": 4, "mat_superconductor_ring": 3, "item_shard_solar": 6}, "station_altar"),
        _rec("turret_foundry_quad_blaster", {"mat_magma_ingot": 10, "mat_furnace_lens": 6, "mat_cinder_core": 5, "mat_hellfire_servo": 4, "item_bar_aether": 7}, "station_altar"),
        _rec("turret_cinder_phoenix_spire", {"mat_magma_ingot": 12, "mat_furnace_lens": 6, "mat_volcanic_circuit": 6, "mat_pyro_capacitor": 5, "item_shard_solar": 8}, "station_altar"),
        # 2. Engineer Railguns (7)
        _rec("railgun_volcanic_slag_carbine", {"mat_magma_ingot": 6, "mat_thermal_valve": 4, "mat_pyro_capacitor": 2, "mat_copper_coil": 4}),
        _rec("railgun_magma_flux_gauss", {"mat_magma_ingot": 7, "mat_pyro_capacitor": 4, "mat_cinder_core": 3, "mat_hellfire_servo": 2}),
        _rec("railgun_cinder_sniper_cannon", {"mat_magma_ingot": 8, "mat_furnace_lens": 5, "mat_cinder_core": 4, "item_lens": 3}),
        _rec("railgun_obsidian_foundry_gauss", {"mat_magma_ingot": 8, "mat_obsidian_plate": 5, "mat_thermal_valve": 4, "mat_pyro_capacitor": 4}, "station_furnace"),
        _rec("railgun_pyro_slag_carbine", {"mat_magma_ingot": 9, "mat_cinder_core": 6, "mat_volcanic_circuit": 4, "mat_obsidian_plate": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("railgun_thermal_magma_lance", {"mat_magma_ingot": 10, "mat_pyro_capacitor": 6, "mat_volcanic_circuit": 5, "mat_superconductor_ring": 4, "item_shard_solar": 7}, "station_altar"),
        _rec("railgun_phoenix_hellfire_lance", {"mat_magma_ingot": 12, "mat_furnace_lens": 7, "mat_volcanic_circuit": 6, "mat_cinder_core": 6, "item_shard_solar": 8}, "station_altar"),
        # 3. Engineer Drones (6)
        _rec("drone_ember_gyro_scout", {"mat_magma_ingot": 6, "mat_hellfire_servo": 3, "mat_thermal_valve": 3, "mat_brass_gear": 4}),
        _rec("drone_ember_hornet_stinger", {"mat_magma_ingot": 7, "mat_cinder_core": 4, "mat_hellfire_servo": 3, "mat_clockwork_spring": 3}),
        _rec("drone_magma_interceptor", {"mat_magma_ingot": 8, "mat_obsidian_plate": 4, "mat_pyro_capacitor": 4, "mat_hellfire_servo": 3}, "station_furnace"),
        _rec("drone_cinder_wasp_hunter", {"mat_magma_ingot": 8, "mat_cinder_core": 5, "mat_furnace_lens": 4, "mat_volcanic_circuit": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("drone_phoenix_gyro_wing", {"mat_magma_ingot": 9, "mat_obsidian_plate": 5, "mat_volcanic_circuit": 5, "mat_hellfire_servo": 4, "item_shard_solar": 7}, "station_altar"),
        _rec("drone_hellfire_sentinel_orb", {"mat_furnace_lens": 6, "mat_cinder_core": 6, "mat_volcanic_circuit": 6, "mat_pyro_capacitor": 5, "item_shard_solar": 8}, "station_altar"),
        # 4. Engineer Tesla (6)
        _rec("tesla_thermal_plasma_arc", {"mat_magma_ingot": 6, "mat_pyro_capacitor": 4, "mat_arc_coil": 4, "mat_thermal_valve": 2}),
        _rec("tesla_volcanic_coil_projector", {"mat_magma_ingot": 7, "mat_thermal_valve": 5, "mat_pyro_capacitor": 4, "mat_copper_coil": 4}),
        _rec("tesla_slag_surge_inductor", {"mat_magma_ingot": 8, "mat_cinder_core": 5, "mat_pyro_capacitor": 4, "mat_aether_capacitor": 2}, "station_furnace"),
        _rec("tesla_hellfire_twin_plasma", {"mat_magma_ingot": 9, "mat_thermal_valve": 6, "mat_pyro_capacitor": 5, "mat_volcanic_circuit": 4, "item_bar_aether": 6}, "station_altar"),
        _rec("tesla_solar_forge_arc", {"mat_magma_ingot": 10, "mat_volcanic_circuit": 5, "mat_superconductor_ring": 4, "mat_furnace_lens": 5, "item_shard_solar": 7}, "station_altar"),
        _rec("tesla_cinder_storm_emitter", {"mat_magma_ingot": 11, "mat_furnace_lens": 6, "mat_volcanic_circuit": 6, "mat_pyro_capacitor": 6, "item_crystal_aether": 8}, "station_altar"),
        # 5. Engineer Wrenches (6)
        _rec("wrench_magma_torque_spanner", {"mat_magma_ingot": 6, "mat_thermal_valve": 3, "mat_obsidian_plate": 3}),
        _rec("wrench_slag_valve_key", {"mat_magma_ingot": 7, "mat_thermal_valve": 4, "mat_hellfire_servo": 2, "mat_brass_gear": 3}),
        _rec("wrench_foundry_hydraulic_ratchet", {"mat_magma_ingot": 8, "mat_cinder_core": 4, "mat_obsidian_plate": 4, "mat_steam_piston": 2}, "station_furnace"),
        _rec("wrench_volcanic_overdrive", {"mat_magma_ingot": 8, "mat_pyro_capacitor": 5, "mat_cinder_core": 4, "mat_volcanic_circuit": 3, "item_bar_aether": 6}, "station_altar"),
        _rec("wrench_thermal_calibrator", {"mat_magma_ingot": 9, "mat_furnace_lens": 5, "mat_volcanic_circuit": 5, "mat_hellfire_servo": 3, "item_shard_solar": 7}, "station_altar"),
        _rec("wrench_phoenix_forge_spanner", {"mat_magma_ingot": 10, "mat_obsidian_plate": 5, "mat_volcanic_circuit": 6, "mat_pyro_capacitor": 5, "item_shard_solar": 8}, "station_altar"),
        # 6. Engineer Mines (6)
        _rec("mine_molten_cluster_sea", {"mat_magma_ingot": 5, "mat_thermal_valve": 4, "mat_pyro_capacitor": 2, "mat_sulfur_ash": 6}),
        _rec("mine_cinder_napalm_canister", {"mat_magma_ingot": 6, "mat_thermal_valve": 5, "mat_obsidian_plate": 3, "item_gel": 6}),
        _rec("mine_slag_burst_charge", {"mat_magma_ingot": 7, "mat_cinder_core": 5, "mat_pyro_capacitor": 3, "mat_obsidian_plate": 4}, "station_furnace"),
        _rec("mine_hellfire_shrapnel_orb", {"mat_magma_ingot": 8, "mat_cinder_core": 6, "mat_volcanic_circuit": 4, "mat_thermal_valve": 4, "item_bar_aether": 5}, "station_altar"),
        _rec("mine_volcanic_pressure_trap", {"mat_magma_ingot": 9, "mat_pyro_capacitor": 5, "mat_furnace_lens": 4, "mat_volcanic_circuit": 5, "item_shard_solar": 6}, "station_altar"),
        _rec("mine_phoenix_supernova_bomb", {"mat_magma_ingot": 10, "mat_cinder_core": 6, "mat_volcanic_circuit": 6, "mat_obsidian_plate": 5, "item_shard_solar": 7}, "station_altar"),
        # 7. Engineer Drills & Magma-Bores (4)
        _rec("drill_magma_rotary_bore", {"mat_magma_ingot": 7, "mat_thermal_valve": 4, "mat_hellfire_servo": 3, "mat_brass_gear": 4}),
        _rec("pickaxe_volcanic_slag_breaker", {"mat_magma_ingot": 8, "mat_cinder_core": 5, "mat_obsidian_plate": 4, "item_bar_iron": 6}),
        _rec("drill_foundry_twin_magma_bore", {"mat_magma_ingot": 9, "mat_cinder_core": 5, "mat_hellfire_servo": 4, "mat_steam_piston": 3}, "station_furnace"),
        _rec("drill_phoenix_thermal_laser", {"mat_magma_ingot": 10, "mat_furnace_lens": 6, "mat_volcanic_circuit": 5, "mat_pyro_capacitor": 5, "item_shard_solar": 7}, "station_altar"),
        # 8. Melee Wave (4)
        _rec("sword_phoenix_flame_sabre", {"mat_magma_ingot": 7, "mat_cinder_core": 4, "mat_thermal_valve": 3}),
        _rec("sword_obsidian_cinder_blade", {"mat_magma_ingot": 8, "mat_obsidian_plate": 5, "mat_cinder_core": 5, "mat_pyro_capacitor": 3}, "station_furnace"),
        _rec("sword_magma_hydra_claymore", {"mat_magma_ingot": 9, "mat_furnace_lens": 5, "mat_cinder_core": 5, "mat_volcanic_circuit": 4, "item_shard_solar": 6}, "station_altar"),
        _rec("sword_molten_foundry_greatsword", {"mat_magma_ingot": 10, "mat_obsidian_plate": 6, "mat_cinder_core": 6, "mat_volcanic_circuit": 5, "item_bar_aether": 7}, "station_altar"),
        # 9. Ranger (4)
        _rec("bow_cinder_compound", {"mat_magma_ingot": 6, "mat_cinder_core": 4, "mat_hellfire_servo": 3, "mat_clockwork_spring": 3}),
        _rec("crossbow_volcanic_repeater", {"mat_magma_ingot": 8, "mat_obsidian_plate": 4, "mat_thermal_valve": 4, "mat_clockwork_spring": 3}, "station_furnace"),
        _rec("bow_phoenix_flame_recurve", {"mat_magma_ingot": 8, "mat_cinder_core": 6, "mat_furnace_lens": 5, "mat_volcanic_circuit": 4, "item_shard_solar": 6}, "station_altar"),
        _rec("rifle_thermal_magma_hunter", {"mat_magma_ingot": 10, "mat_furnace_lens": 6, "mat_volcanic_circuit": 5, "mat_pyro_capacitor": 4, "item_shard_solar": 7}, "station_altar"),
        # 10. Mage (3)
        _rec("tome_volcanic_foundry_grimoire", {"mat_cinder_core": 5, "mat_pyro_capacitor": 4, "mat_furnace_lens": 3, "item_crystal_aether": 5}),
        _rec("staff_magma_condenser", {"mat_magma_ingot": 8, "mat_thermal_valve": 5, "mat_pyro_capacitor": 4, "mat_aether_capacitor": 2}, "station_furnace"),
        _rec("staff_phoenix_astrolabe", {"mat_furnace_lens": 6, "mat_cinder_core": 6, "mat_volcanic_circuit": 5, "item_gear_chrono": 4, "item_shard_solar": 7}, "station_altar"),
        # 11. Summoner (3)
        _rec("whip_molten_slag_chain", {"mat_magma_ingot": 6, "mat_cinder_core": 5, "mat_thermal_valve": 3, "mat_copper_coil": 4}, "station_furnace"),
        _rec("whip_hellfire_ember_lash", {"mat_magma_ingot": 9, "mat_cinder_core": 6, "mat_volcanic_circuit": 5, "mat_furnace_lens": 4, "item_shard_solar": 6}, "station_altar"),
        _rec("staff_ember_hornet_swarm", {"mat_magma_ingot": 8, "mat_cinder_core": 5, "mat_hellfire_servo": 4, "mat_volcanic_circuit": 4, "item_gel": 8}, "station_altar"),
        # 12. Rogue (3)
        _rec("dagger_volcanic_slag_fang", {"mat_magma_ingot": 6, "mat_cinder_core": 4, "mat_thermal_valve": 2, "mat_clockwork_spring": 2}),
        _rec("chakram_fiery_phoenix_disc", {"mat_magma_ingot": 8, "mat_cinder_core": 5, "mat_obsidian_plate": 4, "mat_brass_gear": 4}, "station_furnace"),
        _rec("dagger_phoenix_ember_talon", {"mat_magma_ingot": 9, "mat_furnace_lens": 5, "mat_volcanic_circuit": 5, "mat_cinder_core": 5, "item_shard_solar": 6}, "station_altar"),
        # 13. Paladin (3)
        _rec("hammer_magma_forge_warhammer", {"mat_magma_ingot": 8, "mat_obsidian_plate": 5, "mat_cinder_core": 4, "mat_steam_piston": 2}),
        _rec("lance_cinder_phoenix_spear", {"mat_magma_ingot": 9, "mat_cinder_core": 5, "mat_furnace_lens": 4, "mat_obsidian_plate": 4}, "station_furnace"),
        _rec("hammer_volcanic_bastion_maul", {"mat_magma_ingot": 10, "mat_obsidian_plate": 6, "mat_volcanic_circuit": 5, "mat_furnace_lens": 5, "item_shard_solar": 7}, "station_altar"),
        # 14. Bard (2)
        _rec("lute_ember_horn_resonator", {"mat_magma_ingot": 7, "mat_cinder_core": 4, "mat_furnace_lens": 3, "mat_clockwork_spring": 3}, "station_furnace"),
        _rec("harp_phoenix_flame_symphony", {"mat_cinder_core": 6, "mat_furnace_lens": 6, "mat_volcanic_circuit": 5, "mat_pyro_capacitor": 4, "item_shard_solar": 6}, "station_altar"),
        # 15. Alchemist (2)
        _rec("flask_molten_thermite_grenade", {"mat_thermal_valve": 5, "mat_pyro_capacitor": 4, "mat_sulfur_ash": 8, "item_lens": 3}, "station_furnace"),
        _rec("flask_phoenix_thermite_alembic", {"mat_furnace_lens": 5, "mat_cinder_core": 5, "mat_thermal_valve": 5, "mat_volcanic_circuit": 4, "item_shard_solar": 6}, "station_altar"),
        # 16. Reaper (2)
        _rec("scythe_molten_slag_reaper", {"mat_magma_ingot": 9, "mat_cinder_core": 5, "mat_obsidian_plate": 4, "item_soul_ectoplasm": 4}, "station_furnace"),
        _rec("scythe_phoenix_hellfire_halberd", {"mat_magma_ingot": 10, "mat_cinder_core": 6, "mat_furnace_lens": 5, "mat_volcanic_circuit": 5, "item_shard_solar": 7}, "station_altar"),
        # 17. Chronomancer (2)
        _rec("orb_solar_cinder_astrolabe", {"mat_furnace_lens": 4, "mat_cinder_core": 5, "mat_pyro_capacitor": 4, "item_gear_chrono": 4}, "station_furnace"),
        _rec("orb_phoenix_cinder_hourglass", {"mat_furnace_lens": 6, "mat_cinder_core": 6, "mat_volcanic_circuit": 5, "item_gear_chrono": 5, "item_shard_solar": 7}, "station_altar"),
    ]

    return {
        "title": "Kỹ Sư Dung Nham & Lò Rèn Địa Ngục",
        "boss_ids": ["boss_s17_magma_hydra_pyroth", "boss_e10_cinder_phoenix_solenne"],
        "items": items,
        "recipes": recipes,
        "armor_sets": {},
    }
