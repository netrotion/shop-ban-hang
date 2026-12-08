"""Batch 09 — Part A: Kỹ Sư Không Hạm Aether & Bầu Trời Bão Tố — Weapons & Tools (70 Items + 70 Recipes).

Tier 7 Hardmode | Theme: Aether Skyship Engineering, Brass Wind-Turbines, Cloud-Brass Propellers,
Lightning-Rod Harpoons, Zephyr Tempest Crystals, Storm-Brass Compasses & Sky-Sail Canvas.

Breakdown (EXACTLY 70 unique items + 70 unique crafting recipes, 70/70 bespoke 3D sculptors):
  - 42 Engineer Weapons & Tools:
      * engineer_turret  x7 (Skyship Brass Flak, Wind-Turbine Vortex, Cloud-Harpoon Ballista,
                             Lightning-Rod Pylon, Aether Propeller Gatling, Cyclone Mortar Battery,
                             Zephyrus Broadside Cannon | dmg 92..118)
      * engineer_drone   x6 (Clockwork Albatross Glider, Brass Zephyr Biplane, Storm-Balloon Scout,
                             Thunder-Vane Swarmer, Cloud-Anchor Shield, Tempest Dragonet Interceptor | dmg 88..112)
      * engineer_railgun x7 (Skyship Deck Harquebus, Lightning-Harpoon Gun, Wind-Turbine Accelerator,
                             Horizon Spyglass Sniper, Barometer Pressure Lance, Aether Propeller Gauss,
                             Zephyrus Tempest Cannon | 292.0..414.0 DPS <= 420)
      * engineer_tesla   x6 (Copper Lightning-Rod, Wind-Vane Inductor, Tempest Amber Capacitor,
                             Skyship Mast Coil, Barometer Arc Fork, Zephyrus Cyclone Dish | 291.4..414.6 DPS <= 420)
      * engineer_wrench  x6 (Skyship Rigging Spanner, Propeller Hub Wrench, Barometer Caliper Ratchet,
                             Aether Turbine Ratchet, Cloud-Anchor Hammer Wrench, Zephyrus Storm Tuner | 287.5..414.8 DPS <= 420)
      * engineer_mine    x6 (Brass Pressure Canister, Sky-Anchor Flak Buoy, Wind-Turbine Shrapnel Pod,
                             Thunder Coil Charge, Barometer Prism Cube, Zephyrus Cyclone Core | 289.4..410.2 DPS <= 420)
      * pickaxe          x4 (Mining power 315, 328, 342, 355 | combat dmg 51..59, 255.0..295.0 DPS < Melee min 322.6!)
  - 28 Skyship & Tempest Multi-Class Weapons (All 10 other classes | 293.8..414.7 DPS <= 420):
      * melee_wave x4 (322.6..413.9 DPS >= 320) | ranger x4 | mage x3 | summoner (2x whip + 1x bee) x3
      * rogue x3 | paladin x3 | bard x2 (NO curved war-horn!) | alchemist x2 | reaper x2 | chronomancer x2 (floating orbs)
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
    RELIEF_NEMES_STRIPES,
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

# High-contrast Skyship & Tempest Selective HDR Emissives: (peak_rgb, mid_glow_rgb)
# STRICT ALBEDO-EMISSIVE HUE MATCH: every M3 palette MUST match its exact emissive & glow hue!
# NEVER place M3 on fabric sails, feathers, wood, or leather — strictly focal cores, gems, lenses, lightning arcs & engines!
EMI_SKY_LIGHTNING = ((222, 254, 255), (56, 224, 255))       # matches M3="cyan_core"
EMI_TEMPEST_AMBER = ((255, 252, 206), (255, 204, 54))       # matches M3="gold_core"
EMI_SKY_FLARE = ((255, 240, 196), (255, 140, 38))           # matches M3="flame_core"
EMI_THUNDER_VIOLET = ((244, 222, 255), (178, 86, 255))      # matches M3="void_core"
EMI_ZEPHYR_GALE = ((226, 255, 200), (92, 244, 118))         # matches M3="lime_core"
EMI_AURORA_HORIZON = ((255, 226, 248), (248, 86, 188))      # matches M3="magenta_core"
EMI_BAROMETER_BEACON = ((255, 224, 226), (255, 58, 78))     # matches M3="crimson_core"

# Canonical core-material -> emissive-pair map (guarantees 100% albedo-emissive harmony)
CORE_EMI_MAP: dict[str, tuple[tuple[int, int, int], tuple[int, int, int]]] = {
    "cyan_core": EMI_SKY_LIGHTNING,
    "gold_core": EMI_TEMPEST_AMBER,
    "flame_core": EMI_SKY_FLARE,
    "void_core": EMI_THUNDER_VIOLET,
    "lime_core": EMI_ZEPHYR_GALE,
    "magenta_core": EMI_AURORA_HORIZON,
    "crimson_core": EMI_BAROMETER_BEACON,
}

# Canonical core-material -> matching HUD/VFX glow RGB
CORE_GLOW_MAP: dict[str, list[float]] = {
    "cyan_core": [0.28, 0.90, 1.0],
    "gold_core": [1.0, 0.84, 0.26],
    "flame_core": [1.0, 0.56, 0.18],
    "void_core": [0.72, 0.38, 1.0],
    "lime_core": [0.38, 0.96, 0.48],
    "magenta_core": [0.98, 0.38, 0.76],
    "crimson_core": [1.0, 0.28, 0.36],
}


# ==============================================================================
# BESPOKE 3D SKYSHIP & TEMPEST SCULPT BUILDERS (ALL 70 ICONIC SILHOUETTES!)
# ==============================================================================

# --- 1. ENGINEER TURRET SCULPTORS (ALL 7 BESPOKE) ---

def _build_skyship_brass_flak_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Skyship Brass Flak Turret: riveted oak-and-brass deck plinth, angled gun shield & twin upturned flak cannons."""
    sc.add_beveled_box((-1.6, 4.2, 0.0), (14.4, 4.8, 12.6), 1.0, M4, 1, relief=RELIEF_WOOD_PLANKS, top_scale=0.80)
    sc.add_ring_torus((-1.6, 7.2, 0.0), 5.6, 1.25, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_beveled_box((-2.2, 12.2, 0.0), (9.6, 8.2, 8.8), 1.25, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Curved forward brass gunwale blast shield plate
    sc.add_beveled_box((2.4, 14.8, 0.0), (2.4, 10.6, 10.8), 0.6, M2, 4, rot_mat=rot_z(-14.0), relief=RELIEF_FLUTED_ARMOR)
    # Glowing side barometer dial viewports & dorsal optic beacon
    for sz in (-4.7, 4.7):
        sc.sculpt_ellipsoid((-2.2, 12.2, sz), (2.5, 2.5, 1.4), M3, 5)
    sc.add_faceted_gem((-2.8, 17.8, 0.0), (2.8, 2.8, 2.8), M3, 6, n_sides=8)
    # Twin upturned skyship brass anti-air flak barrels (+X/+Y) with glowing muzzle flash rings
    for bz in (-2.2, 2.2):
        sc.sculpt_capsule((1.8, 14.4, bz), (11.8, 21.0, bz), 1.65, 1.45, M1, 7, flat_caps=True)
        sc.add_ring_torus((8.8, 19.0, bz), 2.1, 0.65, M2, 8, rot_mat=rot_y(90.0) @ rot_x(-33.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((12.2, 21.3, bz), (1.75, 1.75, 1.75), M3, 9)


def _build_wind_turbine_vortex_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wind-Turbine Vortex Sentry: steel tripod, brass ducted turbine cowling, 4 copper impeller blades & vortex nozzle."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.6, 1.8, math.sin(la) * 7.8), (-1.4, 9.6, 0.0), 1.65, 1.9, M4, 1)
    sc.sculpt_capsule((-1.4, 8.0, 0.0), (-1.4, 14.2, 0.0), 3.4, 3.0, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    # Large circular brass wind-turbine intake cowling aligned along X axis
    rm = rot_y(90.0)
    sc.add_ring_torus((-0.6, 17.8, 0.0), 7.2, 1.8, M1, 3, rot_mat=rm, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_capsule((-5.4, 17.8, 0.0), (5.2, 17.8, 0.0), 3.4, 2.8, M4, 4, flat_caps=True)
    # 4 prominent angled copper wind-turbine impeller blades radiating inside & slightly past the shroud
    for bi in range(4):
        ba = bi * math.tau / 4.0 + 0.42
        by, bz = 17.8 + math.cos(ba) * 6.4, math.sin(ba) * 6.4
        sc.sculpt_capsule((-0.4, 17.8, 0.0), (1.2, by, bz), 1.6, 1.15, M2, 5, flat_caps=True)
    # Dorsal aerodynamic skyship rudder fin (non-emissive brass)
    sc.add_beveled_box((-5.2, 24.4, 0.0), (5.8, 5.4, 1.8), 0.5, M2, 6, top_scale=0.45)
    # Blazing forward cyclone emitter crystal & side intake glow rings
    sc.add_ring_torus((4.8, 17.8, 0.0), 4.6, 1.1, M3, 7, rot_mat=rm, n_seg=18, n_sides=6)
    sc.add_crystal_prism((4.2, 17.8, 0.0), (1.0, 0.04, 0.0), 7.8, 2.5, M3, 8, n_sides=6)
    sc.sculpt_ellipsoid((-5.8, 17.8, 0.0), (2.5, 2.8, 2.8), M3, 9)


def _build_cloud_harpoon_ballista_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cloud-Harpoon Ballista Turret: timber swivel carriage, swept brass prods, winch drum & glowing storm harpoon."""
    sc.add_beveled_box((-1.6, 4.0, 0.0), (13.8, 4.6, 11.8), 1.0, M4, 1, relief=RELIEF_WOOD_PLANKS, top_scale=0.76)
    sc.sculpt_capsule((-1.6, 6.4, 0.0), (-1.6, 13.8, 0.0), 3.3, 2.9, M2, 2)
    # Horizontal ballista slide stock pointing +X
    sc.add_beveled_box((0.2, 15.6, 0.0), (14.4, 4.2, 5.2), 0.9, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Underslung coiled copper tow-cable winch drum
    sc.sculpt_capsule((-2.6, 11.6, -4.4), (-2.6, 11.6, 4.4), 2.8, 2.8, M2, 4, flat_caps=True)
    # Wide twin swept arched brass ballista prods curving outward along +/-Z
    for sz in (-1.0, 1.0):
        ppts = [(3.4, 16.0, sz * 2.2), (1.8, 16.8, sz * 7.2), (-2.6, 17.6, sz * 10.6)]
        sc.add_spline_tube(ppts, [2.1, 1.85, 1.1], [1.65, 1.4, 0.85], M2, 5, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
        sc.sculpt_capsule((-2.4, 17.6, sz * 10.4), (-5.8, 16.4, 0.0), 0.95, 0.95, M3, 6)
    # Glowing amber energy crystal & massive barbed lightning harpoon poised on the +X slide rail
    sc.add_faceted_gem((-3.4, 19.2, 0.0), (2.7, 2.7, 2.7), M3, 7, n_sides=6)
    sc.sculpt_capsule((4.2, 16.6, 0.0), (11.0, 17.0, 0.0), 1.45, 1.25, M2, 8)
    sc.add_crystal_prism((8.4, 16.8, 0.0), (1.0, 0.05, 0.0), 6.2, 2.6, M3, 9, n_sides=4)


def _build_lightning_rod_pylon_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Lightning-Rod Crow's-Nest Pylon: octagonal skyship mast base, 4 copper braces, insulator discs & storm orb."""
    sc.add_beveled_box((0.0, 4.2, 0.0), (14.4, 4.8, 12.6), 1.1, M4, 1, relief=RELIEF_WOOD_PLANKS, top_scale=0.78)
    # Octagonal crow's-nest brass parapet ring + 4 diagonal support struts
    sc.add_ring_torus((0.0, 10.2, 0.0), 6.2, 1.5, M1, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=8)
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((math.cos(sa) * 5.8, 5.8, math.sin(sa) * 5.8), (math.cos(sa) * 2.8, 17.0, math.sin(sa) * 2.8), 1.35, 1.1, M2, 3)
    # Central stepped copper arrestor spire + 3 ribbed insulator rings
    sc.sculpt_capsule((0.0, 6.2, 0.0), (0.0, 25.8, 0.0), 2.6, 1.3, M1, 4, relief=RELIEF_FLUTED_ARMOR)
    for ri in range(3):
        sc.add_ring_torus((0.0, 14.4 + ri * 3.6, 0.0), 5.2 - ri * 0.9, 1.0, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Blazing storm-core crystal inside crow's-nest + giant apex discharge orb + side arc rods
    sc.add_faceted_gem((0.0, 10.2, 0.0), (3.4, 3.6, 3.4), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (3.8, 4.0, 3.8), M3, 7, n_sides=8)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 17.2, 0.0), (sx * 7.6, 22.8, 0.0), 1.05, 0.85, M2, 8)
        sc.sculpt_ellipsoid((sx * 7.8, 23.2, 0.0), (1.7, 1.7, 1.7), M3, 9)


def _build_aether_propeller_gatling_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aether Propeller Gatling Turret: armored tripod, dorsal cooling propeller, glowing drum & quad rotary barrels."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.45
        sc.sculpt_capsule((math.cos(la) * 8.6, 1.8, math.sin(la) * 7.6), (-1.8, 9.2, 0.0), 1.65, 1.9, M4, 1)
    sc.add_beveled_box((-2.2, 14.4, 0.0), (9.6, 8.2, 8.2), 1.3, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Underslung glowing amber capacitor drum visible on front/side/low
    sc.sculpt_capsule((-2.2, 10.6, -4.6), (-2.2, 10.6, 4.6), 2.7, 2.7, M3, 3, flat_caps=True)
    # Spinning dorsal cooling propeller mast & 4 brass fan blades on top of receiver
    sc.sculpt_capsule((-2.4, 18.2, 0.0), (-2.4, 24.4, 0.0), 1.65, 1.35, M2, 4)
    for pi in range(4):
        pa = pi * math.tau / 4.0 + 0.35
        sc.sculpt_capsule((-2.4, 24.4, 0.0), (-2.4 + math.cos(pa) * 7.6, 24.6, math.sin(pa) * 7.6), 1.4, 0.95, M2, 5, flat_caps=True)
    sc.add_faceted_gem((-2.4, 25.0, 0.0), (2.4, 2.0, 2.4), M3, 6, n_sides=6)
    # Quad rotary gatling barrels pointing +X with clamping yoke & blazing muzzles
    for by, bz in [(-1.9, -1.9), (-1.9, 1.9), (1.9, -1.9), (1.9, 1.9)]:
        sc.sculpt_capsule((1.8, 15.2 + by, bz), (11.6, 16.0 + by, bz), 1.2, 1.15, M4, 7, flat_caps=True)
        sc.sculpt_ellipsoid((12.0, 16.1 + by, bz), (1.4, 1.4, 1.4), M3, 8)
    sc.add_ring_torus((7.8, 15.7, 0.0), 3.6, 1.0, M2, 9, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)


def _build_cyclone_mortar_battery_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cyclone Mortar Battery: wide deck carriage, twin recoil pistons, pressure tank & wide bell mortar with storm shell."""
    sc.add_beveled_box((-1.4, 4.2, 0.0), (14.8, 5.0, 12.6), 1.05, M4, 1, relief=RELIEF_WOOD_PLANKS, top_scale=0.82)
    sc.add_beveled_box((-2.6, 10.6, 0.0), (9.4, 7.6, 8.8), 1.25, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Rear upright pressurized storm-reservoir cylinder with glowing band
    sc.sculpt_capsule((-6.8, 8.4, 0.0), (-6.8, 20.6, 0.0), 3.1, 2.9, M2, 3, flat_caps=True)
    sc.add_ring_torus((-6.8, 14.8, 0.0), 3.4, 1.05, M3, 4, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Twin side brass hydraulic recoil pistons flanking the tilted mortar bell
    for sz in (-4.8, 4.8):
        sc.sculpt_capsule((-1.4, 10.4, sz), (5.8, 16.8, sz), 1.65, 1.35, M2, 5)
    # Wide tilted bell-shaped brass cyclone siege mortar pointing +X/+Y with huge glowing storm shell!
    sc.sculpt_capsule((-0.2, 13.4, 0.0), (9.8, 22.8, 0.0), 3.4, 4.6, M1, 6, flat_caps=True)
    sc.add_ring_torus((9.2, 22.2, 0.0), 4.7, 1.2, M2, 7, rot_mat=rot_y(90.0) @ rot_x(-42.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((10.4, 23.4, 0.0), (3.6, 3.6, 3.6), M3, 8, n_sides=8)
    sc.sculpt_ellipsoid((-2.4, 10.8, 4.6), (2.2, 2.2, 1.4), M3, 9)


def _build_zephyrus_broadside_turret(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Zephyrus Broadside Cannon: stepped citadel plinth, swept storm-dragon wing shields & cyclone cannon."""
    sc.add_beveled_box((-1.4, 4.4, 0.0), (15.2, 5.4, 13.4), 1.1, M4, 1, relief=RELIEF_FLUTED_ARMOR, top_scale=0.74)
    sc.add_beveled_box((-2.0, 11.2, 0.0), (10.4, 8.0, 9.4), 1.25, M1, 2, relief=RELIEF_BROCADE, top_scale=0.84)
    # Swept storm-dragon brass-and-gold wing shields flaring dramatically off both flanks
    for sz in (-1.0, 1.0):
        wpts = [(-2.6, 13.4, sz * 4.4), (-5.2, 20.6, sz * 8.6), (-3.0, 26.8, sz * 6.0)]
        sc.add_spline_tube(wpts, [2.5, 2.2, 1.0], [1.7, 1.45, 0.72], M2, 3, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
    # Dorsal compass-ring storm core crowning the flagship turret
    sc.add_ring_torus((-2.4, 22.0, 0.0), 4.8, 1.15, M2, 4, rot_mat=rot_y(90.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((-2.4, 22.0, 0.0), (3.7, 3.8, 3.7), M3, 5, n_sides=8)
    # Heavy flagship broadside cannon barrel (+X) ringed by twin turbo coils & blazing lance tip
    sc.sculpt_capsule((1.8, 13.0, 0.0), (11.2, 14.2, 0.0), 2.85, 2.4, M1, 6, flat_caps=True)
    for rx in (5.2, 8.6):
        sc.add_ring_torus((rx, 13.4 + (rx - 5.2) * 0.12, 0.0), 3.4, 0.95, M2, 7, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((10.2, 14.1, 0.0), (1.0, 0.11, 0.0), 5.6, 2.5, M3, 8, n_sides=6)


# --- 2. ENGINEER DRONE SCULPTORS (ALL 6 BESPOKE WITH PROPELLERS/THRUSTERS/CANNONS!) ---

def _build_clockwork_albatross_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Clockwork Albatross Glider Drone: sleek brass fuselage, swept glider wings, nose propeller & under-wing cannons."""
    # Aerodynamic fuselage nose-to-tail along Z, wings spread along +/-X (NON-emissive canvas/brass wings!)
    sc.sculpt_capsule((0.0, 14.6, -7.8), (0.0, 14.6, 7.6), 2.6, 3.5, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Glowing front cockpit canopy + ventral thruster core + belly sensor dome (vivid from LOW view!)
    sc.sculpt_ellipsoid((0.0, 17.6, 2.2), (2.5, 2.3, 3.8), M3, 2)
    sc.sculpt_ellipsoid((0.0, 14.6, -8.2), (2.4, 2.4, 2.0), M3, 3)
    sc.add_faceted_gem((0.0, 11.4, 0.6), (2.6, 2.0, 3.2), M3, 10, n_sides=6)
    # Spinning 3-blade brass mechanical nose propeller at +Z
    sc.sculpt_ellipsoid((0.0, 14.6, 8.2), (1.8, 1.8, 1.6), M2, 4)
    for pi in range(3):
        pa = pi * math.tau / 3.0 + 0.3
        sc.sculpt_capsule((0.0, 14.6, 8.6), (math.cos(pa) * 5.8, 14.6 + math.sin(pa) * 5.8, 8.6), 1.15, 0.75, M2, 5, flat_caps=True)
    # Wide swept albatross glider wings (M2 brass leading edge + M4 canvas wing body — NO M3!)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 2.6, 15.6, 0.8), (sx * 8.8, 18.8, -0.4), (sx * 13.0, 16.4, -2.2)]
        sc.add_spline_tube(wpts, [2.8, 2.4, 1.1], [1.45, 1.25, 0.65], M4, 6, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        # Twin visible under-wing mini-cannons with glowing muzzle tips!
        sc.sculpt_capsule((sx * 6.4, 12.6, -1.6), (sx * 6.4, 12.2, 5.4), 1.45, 1.2, M2, 7, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 6.4, 12.2, 6.0), (1.55, 1.55, 1.5), M3, 8)
    # Tail stabilizer fin
    sc.add_beveled_box((0.0, 18.4, -6.6), (1.6, 4.8, 4.2), 0.4, M2, 9, top_scale=0.52)


def _build_brass_zephyr_biplane_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Brass Zephyr Biplane Drone: classic stacked upper/lower wings, 4 struts, nose propeller & ventral turret gun."""
    sc.sculpt_capsule((0.0, 13.8, -7.2), (0.0, 14.2, 7.2), 2.8, 3.6, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Upper & lower biplane wings (non-emissive canvas/brass) + 4 brass interplane struts
    sc.add_beveled_box((0.0, 19.6, 0.6), (23.6, 1.9, 5.8), 0.5, M4, 2, relief=RELIEF_BROCADE)
    sc.add_beveled_box((0.0, 11.4, 0.2), (20.4, 1.8, 5.2), 0.5, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-7.4, 7.4):
        sc.sculpt_capsule((sx, 12.0, 1.4), (sx, 19.2, 1.8), 0.95, 0.95, M2, 4)
        sc.sculpt_capsule((sx, 12.0, -1.2), (sx, 19.2, -0.8), 0.95, 0.95, M2, 4)
    # Nose mechanical brass propeller + glowing golden radial engine cowling ring
    sc.add_ring_torus((0.0, 14.2, 6.8), 3.6, 1.0, M3, 5, n_seg=16, n_sides=6)
    sc.sculpt_capsule((-5.4, 14.2, 8.2), (5.4, 14.2, 8.2), 1.1, 1.1, M2, 6, flat_caps=True)
    sc.sculpt_capsule((0.0, 8.8, 8.2), (0.0, 19.6, 8.2), 1.1, 1.1, M2, 6, flat_caps=True)
    # Glowing cockpit glass, dorsal top-wing beacon lens & underslung ventral rapid-fire mini-cannon
    sc.add_faceted_gem((0.0, 16.4, -1.2), (2.6, 2.3, 3.0), M3, 7, n_sides=6)
    sc.add_faceted_gem((0.0, 21.0, 0.6), (2.8, 1.8, 2.6), M3, 11, n_sides=8)
    sc.sculpt_capsule((0.0, 9.2, -1.0), (0.0, 8.8, 5.8), 1.55, 1.25, M1, 8, flat_caps=True)
    sc.sculpt_ellipsoid((0.0, 8.8, 6.4), (1.75, 1.75, 1.65), M3, 9)
    # Tail rudder fin
    sc.add_beveled_box((0.0, 17.6, -6.2), (1.6, 5.0, 4.0), 0.4, M1, 10, top_scale=0.55)


def _build_storm_balloon_scout_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Storm-Balloon Scout Drone: ribbed brass-strapped dirigible envelope, suspended gondola, side rotors & lens gun."""
    # Upper ribbed steampunk zeppelin balloon hull (M4 canvas + M2 brass rib hoops — NO emissive on envelope!)
    sc.sculpt_ellipsoid((0.0, 20.6, 0.0), (7.6, 5.6, 10.6), M4, 1, relief=RELIEF_NEMES_STRIPES)
    for rz in (-4.4, 0.0, 4.4):
        sc.add_ring_torus((0.0, 20.6, rz), 6.2 if rz != 0.0 else 7.4, 1.05, M2, 2, n_seg=18, n_sides=6)
    # Tail stabilizing cross-fins on rear of balloon (-Z)
    sc.add_beveled_box((0.0, 20.6, -9.2), (10.6, 1.4, 3.8), 0.35, M1, 3)
    sc.add_beveled_box((0.0, 20.6, -9.2), (1.4, 8.4, 3.8), 0.35, M1, 3)
    # Suspension struts & underslung armored brass scout gondola cabin
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 11.2, 1.8), (sx * 1.15, 16.4, 2.2), 0.95, 0.95, M2, 4)
        sc.sculpt_capsule((sx, 11.2, -1.8), (sx * 1.15, 16.4, -2.2), 0.95, 0.95, M2, 4)
    sc.add_beveled_box((0.0, 9.4, 0.0), (8.2, 5.2, 9.2), 1.1, M1, 5, relief=RELIEF_FLUTED_ARMOR)
    # Twin mechanical side ducted propellers mounted on gondola flanks (+/-X)
    for sx in (-6.4, 6.4):
        sc.add_ring_torus((sx, 10.2, 0.0), 2.7, 0.85, M2, 6, n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx, 10.2, 0.0), (1.45, 1.45, 1.45), M3, 7)
    # Glowing forward spyglass lens cannon (+Z), rear thruster glow (-Z) & top beacon crystal
    sc.add_faceted_gem((0.0, 9.6, 5.0), (2.9, 2.7, 2.2), M3, 8, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 9.6, -5.0), (2.4, 2.2, 1.8), M3, 9)
    sc.add_faceted_gem((0.0, 26.6, 0.0), (2.6, 2.2, 2.6), M3, 10, n_sides=6)


def _build_thunder_vane_swarmer_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Thunder-Vane Swarmer Drone: armored barometer sphere, 4 spinning copper anemometer rotors & twin spark guns."""
    sc.sculpt_ellipsoid((0.0, 14.6, 0.0), (5.8, 5.8, 5.8), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.6, 0.0), 6.2, 1.25, M2, 2, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Glowing golden barometer eye on front & rear sensor viewport
    sc.add_faceted_gem((0.0, 15.0, 5.6), (3.3, 3.3, 2.2), M3, 3, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 15.0, -5.6), (2.4, 2.4, 1.6), M3, 4)
    # 4 radial copper anemometer-vane rotor arms with spinning propeller cups!
    for ri in range(4):
        ra = ri * math.tau / 4.0 + math.pi / 4.0
        rx, rz = math.cos(ra) * 10.4, math.sin(ra) * 10.4
        sc.sculpt_capsule((0.0, 16.0, 0.0), (rx, 17.8, rz), 1.15, 1.0, M2, 5)
        sc.add_ring_torus((rx, 18.6, rz), 2.7, 0.85, M4, 6, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((rx, 18.6, rz), (1.5, 1.3, 1.5), M3, 7)
    # Dorsal copper lightning-rod mast + twin underslung spark mini-blasters
    sc.sculpt_capsule((0.0, 20.0, 0.0), (0.0, 26.8, 0.0), 1.4, 0.9, M2, 8)
    sc.add_crystal_prism((0.0, 25.8, 0.0), (0.0, 1.0, 0.0), 4.6, 1.8, M3, 9, n_sides=4)
    for sx in (-3.6, 3.6):
        sc.sculpt_capsule((sx, 9.6, -1.6), (sx, 9.2, 5.2), 1.4, 1.15, M4, 10, flat_caps=True)
        sc.sculpt_ellipsoid((sx, 9.2, 5.8), (1.45, 1.45, 1.45), M3, 11)


def _build_cloud_anchor_shield_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cloud-Anchor Shield Drone: hexagonal hull, twin curved flak shield arcs, coaxial propellers & side laser pods."""
    sc.add_beveled_box((0.0, 14.8, 0.0), (9.8, 9.2, 7.6), 1.6, M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Twin heavy curved brass-and-steel sky-anchor flak shield wings (+/-X)
    for sx in (-1.0, 1.0):
        spts = [(sx * 6.8, 21.0, 1.6), (sx * 10.6, 14.8, 2.4), (sx * 6.8, 8.6, 1.6)]
        sc.add_spline_tube(spts, [2.2, 2.8, 2.2], [1.6, 2.0, 1.6], M2, 2, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
        # Side mechanical laser pods peeking past shields
        sc.sculpt_capsule((sx * 7.4, 14.8, -0.6), (sx * 7.4, 14.8, 6.2), 1.45, 1.15, M4, 3, flat_caps=True)
        sc.sculpt_ellipsoid((sx * 7.4, 14.8, 6.8), (1.55, 1.55, 1.55), M3, 4)
    # Counter-rotating coaxial top & bottom mechanical propellers!
    for sy, ybar in ((1.0, 23.6), (-1.0, 6.0)):
        sc.sculpt_capsule((0.0, 14.8 + sy * 4.4, 0.0), (0.0, ybar, 0.0), 1.5, 1.3, M4, 5)
        sc.sculpt_capsule((-8.6, ybar, 0.0), (8.6, ybar, 0.0), 1.15, 1.15, M2, 6, flat_caps=True)
        sc.sculpt_ellipsoid((0.0, ybar, 0.0), (2.2, 1.6, 2.2), M3, 7)
    # Giant glowing central Aether barrier gem on front & back
    sc.add_faceted_gem((0.0, 14.8, 4.2), (3.5, 3.7, 2.2), M3, 8, n_sides=8)
    sc.add_faceted_gem((0.0, 14.8, -4.2), (3.0, 3.2, 1.8), M3, 9, n_sides=8)


def _build_tempest_dragonet_drone(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tempest Dragonet Interceptor Drone: mechanical brass storm-dragonet hull, twin ducted wing-turbines & jaw gun."""
    # Angular armored mechanical dragonet torso & snout along Z
    sc.add_beveled_box((0.0, 14.6, 1.0), (7.6, 6.8, 12.6), 1.4, M1, 1, relief=RELIEF_SCALES, top_scale=0.80)
    # Glowing dual dragonet optic sensors + plasma jaw-cannon muzzle (+Z)
    for sx in (-2.4, 2.4):
        sc.sculpt_ellipsoid((sx, 16.4, 6.4), (1.45, 1.15, 1.3), M3, 2)
    sc.add_crystal_prism((0.0, 13.6, 6.4), (0.0, -0.05, 1.0), 4.6, 1.9, M3, 3, n_sides=6)
    # Articulated swept brass dragonet wings + twin ducted Aether jet-turbine pods!
    for sx in (-1.0, 1.0):
        wpts = [(sx * 3.6, 16.2, 0.6), (sx * 9.8, 21.4, -1.0), (sx * 12.6, 17.6, -2.6)]
        sc.add_spline_tube(wpts, [2.5, 2.1, 0.95], [1.5, 1.25, 0.6], M2, 4, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        # Mechanical ducted jet-turbine nacelle under each wing
        sc.sculpt_capsule((sx * 7.6, 12.6, -3.2), (sx * 7.6, 12.6, 4.6), 2.35, 2.0, M4, 5, flat_caps=True)
        sc.add_ring_torus((sx * 7.6, 12.6, 4.4), 2.3, 0.72, M2, 6, n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx * 7.6, 12.6, 4.8), (1.65, 1.65, 1.4), M3, 7)
        sc.sculpt_ellipsoid((sx * 7.6, 12.6, -3.6), (1.8, 1.8, 1.5), M3, 8)
    # Dorsal aerodynamic crest & spinning top tail-rotor
    sc.add_crystal_prism((0.0, 18.0, -2.0), (0.0, 0.85, -0.52), 7.2, 1.8, M2, 9, n_sides=4)
    sc.sculpt_capsule((-6.4, 23.6, -4.6), (6.4, 23.6, -4.6), 1.05, 1.05, M2, 10, flat_caps=True)
    sc.add_faceted_gem((0.0, 23.6, -4.6), (2.0, 1.8, 2.0), M3, 11, n_sides=6)


# --- 3. ENGINEER RAILGUN SCULPTORS (ALL 7 BESPOKE & DISTINCT!) ---

def _build_skyship_deck_harquebus(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Skyship Deck Harquebus: mahogany buttstock, barometer drum receiver & flared brass blunderbuss muzzle."""
    sc.add_beveled_box((-2.6, 4.2, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(13.0), relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_capsule((-5.4, 8.6, 0.0), (-8.4, 3.8, 0.0), 1.85, 1.5, M4, 2)
    # Circular brass barometer drum receiver housing glowing amber crystal
    sc.sculpt_ellipsoid((0.0, 12.8, 0.0), (5.2, 5.2, 3.4), M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.8, 3.2), (2.9, 2.9, 1.8), M3, 4, n_sides=8)
    sc.add_faceted_gem((0.0, 12.8, -3.2), (2.7, 2.7, 1.6), M3, 4, n_sides=8)
    # Parallel copper acceleration bars + wide flared brass blunderbuss funnel muzzle
    for sx in (-2.7, 2.7):
        sc.sculpt_capsule((sx, 16.8, 0.0), (sx, 29.8, 0.0), 1.15, 1.05, M2, 5)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 31.2, 0.0), 1.8, 1.45, M3, 6)
    sc.sculpt_capsule((0.0, 29.0, 0.0), (0.0, 34.6, 0.0), 2.5, 4.5, M2, 7, flat_caps=True)
    sc.add_faceted_gem((0.0, 34.8, 0.0), (3.0, 2.4, 3.0), M3, 8, n_sides=8)


def _build_lightning_harpoon_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Lightning-Harpoon Railgun: underslung copper cable winch reel, wide notched rails & huge barbed harpoon spear."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.6, 7.8, 3.3), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (8.2, 8.8, 4.6), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Large protruding coiled copper tow-cable winch reel on -X side of receiver
    sc.sculpt_capsule((-5.8, 15.2, -2.8), (-5.8, 15.2, 2.8), 3.6, 3.6, M2, 4, flat_caps=True)
    sc.add_ring_torus((-5.8, 15.2, 0.0), 3.8, 0.9, M4, 5, n_seg=14, n_sides=6)
    # Twin wide notched brass harpoon launch rails + blazing lightning core
    for sx in (-3.2, 3.2):
        sc.add_beveled_box((sx, 23.4, 0.0), (2.1, 13.6, 2.5), 0.5, M2, 6)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 30.8, 0.0), 1.8, 1.4, M3, 7)
    # Massive protruding double-barbed cyan lightning harpoon head at muzzle!
    sc.add_crystal_prism((0.0, 28.8, 0.0), (0.0, 1.0, 0.0), 7.6, 3.0, M3, 8, n_sides=4)
    for sx in (-1.0, 1.0):
        sc.add_crystal_prism((sx * 2.2, 31.6, 0.0), (sx * 0.72, -0.69, 0.0), 5.0, 1.45, M3, 9, n_sides=4)


def _build_wind_turbine_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wind-Turbine Accelerator Railgun: cylindrical mid-barrel jet-turbine cowling, 4 intake scoops & emerald beam."""
    sc.add_beveled_box((-2.2, 4.4, 0.0), (5.6, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 12.0, 0.0), (7.8, 7.6, 4.6), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Chunky cylindrical mid-barrel jet-turbine cowling + 4 flared aero-intake scoops!
    sc.sculpt_capsule((0.0, 16.2, 0.0), (0.0, 24.4, 0.0), 4.8, 4.4, M2, 4, flat_caps=True, relief=RELIEF_FLUTED_ARMOR)
    for si in range(4):
        sa = si * math.tau / 4.0 + math.pi / 4.0
        sc.add_crystal_prism((math.cos(sa) * 4.2, 18.0, math.sin(sa) * 4.2), (math.cos(sa) * 0.55, 0.84, math.sin(sa) * 0.55), 5.6, 1.85, M1, 5, n_sides=4)
    sc.add_ring_torus((0.0, 20.4, 0.0), 5.2, 1.15, M3, 6, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Elongated aerodynamic discharge barrel + twin muzzle vanes + glowing emerald crystal
    sc.sculpt_capsule((0.0, 24.0, 0.0), (0.0, 33.4, 0.0), 2.3, 1.7, M4, 7, flat_caps=True)
    for sx in (-2.6, 2.6):
        sc.add_beveled_box((sx, 30.2, 0.0), (1.8, 6.4, 2.0), 0.4, M2, 8)
    sc.add_crystal_prism((0.0, 32.0, 0.0), (0.0, 1.0, 0.0), 4.6, 2.1, M3, 9, n_sides=6)


def _build_horizon_spyglass_sniper(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Horizon Spyglass Sniper Railgun: extended stepped brass ship's telescope scope (+X), bipod (-X) & long needle rails."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.4, 8.0, 3.2), 0.85, M4, 1, rot_mat=rot_z(12.0), relief=RELIEF_WOOD_PLANKS)
    sc.sculpt_capsule((-4.8, 8.6, 0.0), (-7.8, 4.0, 0.0), 1.75, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (7.0, 9.2, 4.2), 1.0, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Extended stepped brass ship's spyglass telescope mounted proudly along +X!
    sc.sculpt_capsule((5.4, 9.8, 0.0), (5.4, 23.8, 0.0), 1.55, 2.35, M2, 4, flat_caps=True)
    for sy in (13.6, 18.6):
        sc.add_ring_torus((5.4, sy, 0.0), 2.15, 0.55, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((5.4, 24.4, 0.0), (2.2, 1.5, 2.2), M3, 6)
    # Folded under-barrel skyship deck bipod leg (-X)
    sc.sculpt_capsule((-3.6, 20.4, 0.0), (-7.6, 27.2, 0.0), 1.25, 0.95, M4, 7)
    # Long precision twin-rail barrel with glowing cyan pulse channel
    for sx in (-2.3, 2.3):
        sc.add_beveled_box((sx, 25.4, 0.0), (1.55, 17.6, 2.2), 0.4, M2, 8)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 34.4, 0.0), 1.5, 1.1, M3, 9)
    sc.add_crystal_prism((0.0, 33.4, 0.0), (0.0, 1.0, 0.0), 4.2, 1.9, M3, 10, n_sides=6)


def _build_barometer_pressure_lance(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Barometer Pressure Lance Railgun: twin glowing parallel pressure tanks flanking receiver & conical lance barrel."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.6, 7.8, 3.4), 0.85, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.0, 8.6, 0.0), (-8.0, 4.0, 0.0), 1.8, 1.45, M4, 2)
    sc.add_beveled_box((0.0, 13.0, 0.0), (7.6, 9.6, 4.6), 1.1, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Twin parallel glowing golden barometer pressure tanks strapped on +/-X of receiver!
    for sx in (-4.8, 4.8):
        sc.sculpt_capsule((sx, 11.4, 0.0), (sx, 21.8, 0.0), 2.15, 2.15, M3, 4, flat_caps=True)
        for ry in (13.4, 19.6):
            sc.add_ring_torus((sx, ry, 0.0), 2.45, 0.58, M2, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Elongated conical brass pressure-lance barrel with 3 graduated ring collars & diamond spear tip
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 32.0, 0.0), 2.6, 1.35, M2, 6, flat_caps=True)
    for ri in range(3):
        sc.add_ring_torus((0.0, 21.6 + ri * 3.8, 0.0), 3.6 - ri * 0.55, 0.72, M1, 7, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 30.8, 0.0), (0.0, 1.0, 0.0), 6.2, 2.4, M3, 8, n_sides=4)


def _build_aether_propeller_gauss(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aether Propeller Gauss Rifle: wide forward propeller-stator ring near muzzle, 4 copper vanes & violet rail core."""
    sc.add_beveled_box((-2.2, 4.2, 0.0), (5.8, 8.0, 3.4), 0.9, M4, 1, rot_mat=rot_z(12.0))
    sc.sculpt_capsule((-5.2, 8.6, 0.0), (-8.2, 4.0, 0.0), 1.8, 1.5, M4, 2)
    sc.add_beveled_box((0.0, 12.6, 0.0), (8.6, 9.2, 4.8), 1.15, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.6, 2.9), (2.7, 2.9, 1.8), M3, 4, n_sides=8)
    for sx in (-2.8, 2.8):
        sc.add_beveled_box((sx, 23.4, 0.0), (1.9, 14.2, 2.4), 0.45, M2, 5)
    sc.sculpt_capsule((0.0, 16.4, 0.0), (0.0, 33.0, 0.0), 1.7, 1.3, M3, 6)
    # Signature forward circular propeller-stator ring mounted near muzzle with 4 flared copper accelerator vanes!
    sc.add_ring_torus((0.0, 28.6, 0.0), 6.4, 1.35, M2, 7, rot_mat=rot_x(82.0), n_seg=20, n_sides=8)
    for vi in range(4):
        va = vi * math.tau / 4.0 + math.pi / 4.0
        sc.sculpt_capsule((math.cos(va) * 2.2, 28.6, math.sin(va) * 2.2), (math.cos(va) * 7.8, 29.8, math.sin(va) * 7.8), 1.25, 0.9, M1, 8)
    sc.add_faceted_gem((0.0, 33.4, 0.0), (2.8, 3.0, 2.8), M3, 9, n_sides=8)


def _build_zephyrus_tempest_railgun(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Zephyrus Tempest Cannon: swept storm-dragon wing blast shrouds & glowing cyan cyclone muzzle halo."""
    sc.add_beveled_box((-2.4, 4.4, 0.0), (6.2, 8.2, 3.6), 0.95, M4, 1, rot_mat=rot_z(13.0))
    sc.sculpt_capsule((-5.4, 8.8, 0.0), (-8.6, 4.0, 0.0), 1.9, 1.55, M4, 2)
    sc.add_beveled_box((0.0, 12.8, 0.0), (10.0, 9.6, 5.4), 1.25, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.8, 3.2), (3.1, 3.3, 2.0), M3, 4, n_sides=8)
    # Swept storm-dragon golden pinion shrouds flaring off both flanks (+/-X)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 3.8, 15.2, 0.0), (sx * 9.2, 21.0, 0.0), (sx * 8.2, 28.2, 0.0)]
        sc.add_spline_tube(wpts, [2.6, 2.3, 1.1], [1.7, 1.5, 0.8], M2, 5, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 8.6, 21.2, 0.0), (sx * 0.82, -0.57, 0.0), 4.4, 1.55, M1, 6, n_sides=4)
    # Heavy broadside barrel + glowing cyan cyclone vortex halo spinning at muzzle!
    sc.sculpt_capsule((0.0, 16.6, 0.0), (0.0, 29.8, 0.0), 2.75, 2.4, M1, 7, flat_caps=True)
    sc.sculpt_capsule((0.0, 16.8, 2.2), (0.0, 29.6, 2.2), 1.4, 1.2, M3, 8)
    sc.add_ring_torus((0.0, 31.2, 0.0), 5.6, 1.35, M3, 9, rot_mat=rot_x(28.0), n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 31.2, 0.0), 6.2, 1.0, M2, 10, rot_mat=rot_x(80.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 31.4, 0.0), (3.4, 3.6, 3.4), M3, 11, n_sides=8)


# --- 4. ENGINEER TESLA / STORM-ARC SCULPTORS (ALL 6 BESPOKE!) ---

def _build_copper_lightning_rod_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Copper Lightning-Rod Arc Gun: riveted transformer box, 3 copper insulator discs & forked storm spire."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.2, 9.8, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.8, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.2, 3.4), (2.9, 2.9, 1.8), M3, 3, n_sides=8)
    sc.add_faceted_gem((0.0, 12.2, -3.4), (2.6, 2.6, 1.6), M3, 3, n_sides=8)
    # Central copper lightning arrestor mast + 3 stepped insulator rings
    sc.sculpt_capsule((0.0, 15.6, 0.0), (0.0, 29.6, 0.0), 2.1, 1.2, M2, 4)
    for ri in range(3):
        sc.add_ring_torus((0.0, 18.2 + ri * 3.4, 0.0), 5.4 - ri * 0.95, 1.05, M1 if ri % 2 == 0 else M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    # Forked lightning arrestor prongs + blazing cyan storm prism apex
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 1.4, 26.0, 0.0), (sx * 5.2, 32.0, 0.0), 1.1, 0.75, M2, 6)
        sc.sculpt_ellipsoid((sx * 5.4, 32.4, 0.0), (1.5, 1.5, 1.5), M3, 7)
    sc.add_crystal_prism((0.0, 28.4, 0.0), (0.0, 1.0, 0.0), 6.8, 2.4, M3, 8, n_sides=4)


def _build_wind_vane_inductor_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wind-Vane Inductor Gun: skyship weathervane X-arm emitter with 4 glowing amber anemometer cups & arrow spire."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.2, 7.6, 5.4), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.2, 3.2), (2.7, 2.9, 1.8), M3, 3, n_sides=6)
    # Central wind-vane axis + horizontal brass anemometer cross-arms with 4 glowing induction cups!
    sc.sculpt_capsule((0.0, 15.8, 0.0), (0.0, 29.8, 0.0), 1.95, 1.3, M2, 4)
    for ai in range(4):
        aa = ai * math.tau / 4.0 + math.pi / 4.0
        ax, az = math.cos(aa) * 7.0, math.sin(aa) * 7.0
        sc.sculpt_capsule((0.0, 22.8, 0.0), (ax, 23.4, az), 1.05, 0.9, M2, 5)
        sc.sculpt_ellipsoid((ax, 23.8, az), (2.0, 2.0, 2.0), M3, 6)
    # Directional weathervane arrow fin + blazing amber apex crystal
    sc.add_beveled_box((0.0, 27.8, 0.0), (10.4, 2.2, 2.2), 0.5, M1, 7)
    sc.add_crystal_prism((0.0, 28.8, 0.0), (0.0, 1.0, 0.0), 5.8, 2.3, M3, 8, n_sides=4)


def _build_tempest_amber_capacitor_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tempest Amber Capacitor Pack: brass skyship lantern cradle holding twin glowing amber storm jars & collector arch."""
    sc.sculpt_capsule((-2.6, 2.2, 0.0), (-0.8, 9.4, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 10.6, 0.0), (13.6, 3.6, 5.4), 0.85, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 24.2, 0.0), (13.2, 2.6, 4.8), 0.7, M2, 3)
    # Twin upright glowing amber storm-capacitor jars ringed by copper collector bands
    for sx in (-4.4, 4.4):
        sc.sculpt_capsule((sx, 12.2, 0.0), (sx, 23.0, 0.0), 2.85, 2.85, M3, 4, flat_caps=True)
        for ry in (14.4, 17.8, 21.0):
            sc.add_ring_torus((sx, ry, 0.0), 3.15, 0.62, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.sculpt_ellipsoid((sx, 26.0, 0.0), (1.9, 1.8, 1.9), M2, 6)
        apts = [(sx, 26.2, 0.0), (sx * 0.62, 30.6, 0.0), (0.0, 31.4, 0.0)]
        sc.add_spline_tube(apts, [1.25, 1.15, 1.0], [1.1, 1.0, 0.9], M2, 7, n_rings=10, n_sides=6)
    sc.sculpt_capsule((0.0, 12.2, 0.0), (0.0, 29.8, 0.0), 1.45, 1.25, M4, 8)
    sc.add_faceted_gem((0.0, 31.8, 0.0), (3.5, 3.8, 3.5), M3, 9, n_sides=8)


def _build_skyship_mast_coil_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Skyship Mast Twin-Coil Arc Gun: twin parallel crow's-nest brass mast transformers bridged by blazing cyan arcs."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.1, 2.3, M4, 1)
    sc.add_beveled_box((0.0, 12.4, 0.0), (11.6, 7.2, 5.4), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.4, 3.3), (2.9, 3.0, 1.8), M3, 3, n_sides=8)
    # Twin parallel brass mast-coil towers rising side by side
    for sx in (-4.0, 4.0):
        sc.sculpt_capsule((sx, 15.8, 0.0), (sx, 29.6, 0.0), 1.85, 1.45, M2, 4, flat_caps=True)
        for ry in (18.8, 22.8, 26.8):
            sc.add_ring_torus((sx, ry, 0.0), 2.65, 0.72, M1, 5, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
        sc.add_faceted_gem((sx, 30.8, 0.0), (2.4, 2.6, 2.4), M3, 6, n_sides=6)
    # Twin crackling horizontal cyan plasma bridges leaping between the two mast coils!
    for ay in (21.0, 27.2):
        zpts = [(-3.8, ay, 0.4), (-1.2, ay + 1.5, 0.4), (1.4, ay - 1.3, 0.4), (3.8, ay, 0.4)]
        sc.add_spline_tube(zpts, [1.25, 1.35, 1.35, 1.25], [1.0, 1.05, 1.05, 1.0], M3, 7, n_rings=10, n_sides=6)


def _build_barometer_arc_fork_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Barometer Arc-Fork Projector: giant circular barometer dial housing & twin curved copper arc-horns."""
    sc.sculpt_capsule((-2.8, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    # Signature giant circular barometer dial body (glowing violet face on both sides!)
    sc.add_ring_torus((0.0, 13.8, 0.0), 5.6, 1.65, M2, 2, n_seg=20, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 13.8, 0.0), (4.6, 4.6, 3.0), M3, 3)
    # Twin huge sweeping C-shaped copper storm-arc horns framing a floating lightning prism
    for sx in (-1.0, 1.0):
        fpts = [(sx * 3.6, 17.6, 0.0), (sx * 8.6, 23.6, 0.0), (sx * 7.6, 30.0, 0.0), (sx * 3.6, 33.8, 0.0)]
        sc.add_spline_tube(fpts, [2.3, 2.1, 1.55, 0.8], [1.65, 1.45, 1.1, 0.55], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=16, n_sides=8)
        sc.sculpt_ellipsoid((sx * 3.8, 33.6, 0.0), (1.7, 1.7, 1.7), M3, 5)
    # Zigzag thunder arcs & central floating violet diamond core
    z1 = [(-6.4, 24.2, 0.5), (-2.0, 26.2, 0.5), (2.2, 23.0, 0.5), (6.4, 24.8, 0.5)]
    sc.add_spline_tube(z1, [1.25, 1.35, 1.35, 1.25], [1.0, 1.05, 1.05, 1.0], M3, 6, n_rings=12, n_sides=6)
    sc.add_faceted_gem((0.0, 26.6, 0.0), (3.1, 3.5, 3.0), M3, 7, n_sides=8)


def _build_zephyrus_cyclone_dish_tesla(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Zephyrus Cyclone Dish Coil: parabolic brass storm-collector dish, dragon-fin spines & blazing tempest orb."""
    sc.sculpt_capsule((-3.0, 2.2, 0.0), (-1.0, 9.6, 0.0), 2.05, 2.25, M4, 1)
    sc.add_beveled_box((0.0, 12.2, 0.0), (9.6, 7.6, 5.6), 1.2, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.2, 3.4), (3.0, 3.0, 1.8), M3, 3, n_sides=8)
    # Swept parabolic concentric storm-collector rings + 3 golden dragon-fin collector spines
    sc.add_ring_torus((0.0, 19.6, 0.0), 7.6, 1.5, M2, 4, rot_mat=rot_x(74.0), n_seg=20, n_sides=8)
    sc.add_ring_torus((0.0, 24.2, 0.0), 5.6, 1.15, M3, 5, rot_mat=rot_x(74.0) @ rot_z(16.0), n_seg=18, n_sides=6)
    for si in range(3):
        sa = si * math.tau / 3.0 + 0.5
        sc.add_crystal_prism((math.cos(sa) * 6.4, 18.6, math.sin(sa) * 4.4), (math.cos(sa) * 0.28, 0.94, math.sin(sa) * 0.22), 8.2, 1.85, M2, 6, n_sides=4)
    sc.add_faceted_gem((0.0, 28.8, 0.0), (4.6, 4.8, 4.6), M3, 7, n_sides=8)


# --- 5. ENGINEER WRENCH SCULPTORS (ALL 6 BESPOKE & DISTINCT, NO SHIP-WHEELS!) ---

def _build_skyship_rigging_spanner(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Skyship Rigging Spanner: mahogany rope-grip, tapered marlinspike pommel, curved S-beam & crescent hook jaw."""
    sc.sculpt_capsule((0.0, 4.2, 0.0), (0.0, 11.4, 0.0), 2.25, 2.15, M4, 1, relief=RELIEF_WOOD_PLANKS)
    # Tapered brass marlinspike pommel tip below grip
    sc.add_crystal_prism((0.0, 4.4, 0.0), (0.0, -1.0, 0.0), 4.0, 2.2, M2, 2, n_sides=6)
    # Offset curved S-beam brass shaft + glowing cyan conduit on both faces
    spts = [(0.0, 10.6, 0.0), (-2.2, 16.4, 0.0), (1.4, 22.6, 0.0)]
    sc.add_spline_tube(spts, [2.4, 2.5, 2.6], [1.85, 1.9, 2.0], M1, 3, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
    for sz in (-2.0, 2.0):
        sc.sculpt_capsule((-1.4, 13.0, sz), (0.8, 21.0, sz), 1.0, 1.0, M3, 4)
    # Bold crescent open spanner hook jaw gripping a glowing storm bolt jewel
    sc.add_ring_torus((1.6, 27.6, 0.0), 6.2, 1.9, M2, 5, arc_rad=math.pi * 1.48, start_rad=0.65, n_seg=18, n_sides=8)
    sc.add_faceted_gem((1.6, 27.6, 0.0), (3.1, 3.1, 3.2), M3, 6, n_sides=6)


def _build_propeller_hub_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Propeller Hub Socket Wrench: knurled iron shaft topped by a tri-lug propeller-fin socket & blazing amber core."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.6, 0.0), 2.35, 2.2, M4, 1)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.2, 2.8), M2, 2)
    sc.add_beveled_box((0.0, 15.2, 0.0), (4.6, 12.6, 3.6), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sz in (-1.9, 1.9):
        sc.sculpt_capsule((0.0, 10.8, sz), (0.0, 19.6, sz), 1.0, 1.0, M3, 4)
    # Hexagonal brass propeller-nut hub surrounded by 3 swept aero-fin torque blades!
    sc.add_ring_torus((0.0, 25.4, 0.0), 5.6, 1.75, M2, 5, n_seg=18, n_sides=8)
    for bi in range(3):
        ba = bi * math.tau / 3.0 + math.pi / 6.0
        sc.add_crystal_prism((math.cos(ba) * 5.2, 25.4 + math.sin(ba) * 5.2, 0.0), (math.cos(ba + 0.35), math.sin(ba + 0.35), 0.0), 5.6, 2.1, M1, 6 + bi, n_sides=4)
    sc.add_faceted_gem((0.0, 25.4, 0.0), (3.9, 3.9, 3.6), M3, 9, n_sides=8)


def _build_barometer_caliper_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Barometer Caliper Ratchet Wrench: graduated brass beam, side barometer dial (-X) & twin vernier clamp jaws (+X)."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.4, 0.0), 2.35, 2.2, M4, 1)
    sc.add_ring_torus((0.0, 2.2, 0.0), 3.1, 1.0, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 16.4, 0.0), (4.8, 15.8, 3.8), 0.85, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Protruding circular brass barometer dial on -X flank with glowing golden face on both sides!
    sc.add_ring_torus((-5.0, 16.4, 0.0), 3.8, 1.15, M2, 4, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((-5.0, 16.4, 0.0), (3.1, 3.1, 2.6), M3, 5)
    # Fixed upper caliper jaw & sliding lower vernier jaw projecting along +X
    sc.add_beveled_box((3.2, 27.0, 0.0), (11.0, 4.2, 4.0), 0.75, M2, 6)
    sc.add_beveled_box((7.2, 24.0, 0.0), (3.2, 4.8, 3.8), 0.65, M2, 7)
    sc.add_beveled_box((2.6, 19.6, 0.0), (9.4, 3.4, 3.8), 0.7, M1, 8)
    sc.add_faceted_gem((0.0, 27.0, 0.0), (2.9, 2.9, 3.4), M3, 9, n_sides=6)


def _build_aether_turbine_ratchet(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aether Turbine Ratchet Wrench: riveted navy-steel beam & enclosed circular turbine-gear ratchet with 4 stator fins."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 10.6, 0.0), 2.4, 2.2, M4, 1)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.3, 2.8), M2, 2)
    sc.add_beveled_box((0.0, 14.8, 0.0), (5.0, 11.4, 3.8), 0.9, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    for sz in (-2.0, 2.0):
        sc.sculpt_capsule((0.0, 11.0, sz), (0.0, 18.8, sz), 1.05, 1.05, M3, 8)
    # Enclosed circular brass turbine ratchet head with glowing induction rim & blazing violet core!
    sc.sculpt_ellipsoid((0.0, 25.4, 0.0), (6.6, 6.6, 3.8), M2, 4, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 25.4, 0.0), 7.2, 1.45, M3, 5, n_seg=20, n_sides=8)
    for fi in range(4):
        fa = fi * math.tau / 4.0 + math.pi / 4.0
        sc.add_beveled_box((math.cos(fa) * 8.4, 25.4 + math.sin(fa) * 8.4, 0.0), (3.2, 2.2, 3.4), 0.45, M4, 6, rot_mat=rot_z(math.degrees(fa)))
    sc.add_faceted_gem((0.0, 25.4, 0.0), (4.4, 4.4, 5.2), M3, 7, n_sides=8)


def _build_cloud_anchor_hammer_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cloud-Anchor Hammer-Wrench: asymmetrical skyship mechanic tool — open spanner jaw (+X) & rivet hammer (-X)."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 22.8, 0.0), 2.2, 2.35, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.add_ring_torus((0.0, 2.4, 0.0), 3.2, 1.05, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 25.2, 0.0), (8.2, 7.2, 5.2), 1.15, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Weighted octagonal brass rivet-hammer head projecting to -X
    sc.sculpt_capsule((-3.6, 25.2, 0.0), (-9.8, 25.2, 0.0), 3.1, 3.8, M2, 4, flat_caps=True)
    # Heavy open twin-prong spanner jaws projecting to +X
    sc.add_beveled_box((6.2, 28.0, 0.0), (7.6, 2.8, 4.2), 0.6, M2, 5, rot_mat=rot_z(10.0))
    sc.add_beveled_box((6.2, 22.4, 0.0), (7.6, 2.8, 4.2), 0.6, M2, 6, rot_mat=rot_z(-10.0))
    # Blazing emerald/cyan collar crystal visible from front, back, top & bottom!
    sc.add_faceted_gem((0.0, 25.2, 0.0), (3.4, 3.6, 4.8), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 28.6, 0.0), (0.0, 1.0, 0.0), 4.6, 2.1, M3, 8, n_sides=4)


def _build_zephyrus_storm_tuner_wrench(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Zephyrus Storm-Tuner Wrench: dragon-wing crossguard, twin curved tuning prongs & tall cyan lightning spire."""
    sc.sculpt_capsule((0.0, 2.2, 0.0), (0.0, 10.6, 0.0), 2.35, 2.2, M4, 1)
    sc.add_faceted_gem((0.0, 2.2, 0.0), (2.9, 2.7, 2.8), M3, 2, n_sides=6)
    sc.add_beveled_box((0.0, 14.4, 0.0), (5.0, 11.2, 3.8), 0.9, M1, 3, relief=RELIEF_FLUTED_ARMOR)
    # Swept storm-dragon wing crossguard
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.4, 19.6, 0.0), (sx * 7.0, 21.4, 0.0), (sx * 9.2, 25.2, 0.0)]
        sc.add_spline_tube(wpts, [2.1, 1.75, 0.95], [1.5, 1.25, 0.7], M2, 4, relief=RELIEF_FEATHER_BARBS, n_rings=10, n_sides=8)
        # Tall twin resonance tuning prongs
        sc.add_beveled_box((sx * 4.8, 27.6, 0.0), (2.3, 11.4, 3.0), 0.55, M2, 5)
    sc.add_ring_torus((0.0, 27.4, 0.0), 4.0, 1.0, M1, 6, rot_mat=rot_y(24.0), n_seg=16, n_sides=6)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 11.2, 2.9, M3, 7, n_sides=6)


# --- 6. ENGINEER MINE SCULPTORS (ALL 6 BESPOKE, per_band_emi >= 45, NO chalices / NO ship-wheels / NO curved horns!) ---

def _build_brass_pressure_canister_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Brass Pressure Canister Mine: squat 3-footed air tank, thick glowing cyan sight-glass belt & glowing gauge dome."""
    for li in range(3):
        la = li * math.tau / 3.0 + 0.52
        sc.sculpt_capsule((math.cos(la) * 8.4, 2.4, math.sin(la) * 8.4), (math.cos(la) * 4.6, 8.0, math.sin(la) * 4.6), 1.85, 2.05, M4, 1)
    # Squat ribbed brass pressure canister drum
    sc.add_beveled_box((0.0, 12.0, 0.0), (14.4, 10.4, 14.4), 2.3, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 8.2, 0.0), 7.8, 1.35, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 15.8, 0.0), 7.8, 1.35, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # Thick glowing cyan equatorial sight-glass ring + 4 stubby squared blast valves with glowing caps
    sc.add_ring_torus((0.0, 12.0, 0.0), 8.0, 1.85, M3, 5, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    for si in range(4):
        ang = si * math.tau / 4.0 + math.pi / 4.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_beveled_box((dx * 8.8, 12.0, dz * 8.8), (3.4, 3.2, 3.4), 0.55, M2, 6, rot_mat=rot_y(-math.degrees(ang)))
        sc.sculpt_ellipsoid((dx * 10.6, 12.0, dz * 10.6), (1.75, 1.75, 1.75), M3, 7)
    # Glowing domed pressure gauge on top & ventral glow plate underneath!
    sc.add_faceted_gem((0.0, 19.6, 0.0), (4.8, 3.6, 4.8), M3, 8, n_sides=8)
    sc.sculpt_ellipsoid((0.0, 6.2, 0.0), (4.4, 2.0, 4.4), M3, 9)


def _build_sky_anchor_flak_buoy_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sky-Anchor Flak Buoy Mine: faceted diamond sky-buoy, 4 squared flak blocks, broad glowing amber belt & polar gems."""
    # Faceted armored sky-buoy bicone body
    sc.add_faceted_gem((0.0, 14.0, 0.0), (8.4, 8.8, 8.4), M1, 1, n_sides=8)
    # Broad thick glowing amber equatorial beacon ring (vivid across ALL 4 angles!)
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.6, 1.9, M3, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    # 4 stout squared flak-charge detonator blocks (NO curved horns!)
    for si in range(4):
        ang = si * math.tau / 4.0
        dx, dz = math.cos(ang), math.sin(ang)
        sc.add_beveled_box((dx * 9.8, 14.0, dz * 9.8), (3.8, 3.8, 3.8), 0.65, M2, 3)
        sc.sculpt_ellipsoid((dx * 11.4, 14.0, dz * 11.4), (1.75, 1.75, 1.75), M3, 4)
    # Upper & lower glowing sky-anchor beacon crystals + brass collar bands
    sc.add_ring_torus((0.0, 20.4, 0.0), 4.2, 1.05, M2, 5, rot_mat=rot_x(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 22.8, 0.0), (4.4, 3.8, 4.4), M3, 6, n_sides=8)
    sc.add_faceted_gem((0.0, 5.2, 0.0), (4.2, 3.4, 4.2), M3, 7, n_sides=8)


def _build_wind_turbine_shrapnel_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Wind-Turbine Shrapnel Pod Mine: hexagonal brass ducted fan with 6 angled copper blades & glowing dual rings."""
    # Hexagonal armored brass outer fan duct
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.6, 2.2, M1, 1, rot_mat=rot_x(90.0), n_seg=20, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    # Dual thick glowing lime-emerald intake & exhaust plasma rings (blazes from TOP, LOW, FRT & SIDE!)
    sc.add_ring_torus((0.0, 16.4, 0.0), 7.6, 1.65, M3, 2, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    sc.add_ring_torus((0.0, 11.6, 0.0), 7.6, 1.65, M3, 3, rot_mat=rot_x(90.0), n_seg=20, n_sides=6)
    # 6 crisp angled copper turbine shrapnel blades protruding around perimeter
    for bi in range(6):
        ba = bi * math.tau / 6.0 + 0.25
        dx, dz = math.cos(ba), math.sin(ba)
        sc.add_beveled_box((dx * 9.8, 14.0, dz * 9.8), (4.2, 2.8, 1.8), 0.4, M2, 4 + bi, rot_mat=rot_y(-math.degrees(ba)) @ rot_x(26.0))
    # Huge blazing central emerald storm-turbine core spanning top to bottom!
    sc.add_faceted_gem((0.0, 14.0, 0.0), (5.2, 6.8, 5.2), M3, 10, n_sides=8)


def _build_thunder_coil_charge_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Thunder Coil Charge Mine: horizontal copper-caged storm capacitor cylinder exposing a huge blazing violet prism."""
    rm = rot_z(12.0) @ rot_y(-16.0)
    # Massive exposed horizontal glowing violet lightning capacitor core!
    sc.sculpt_capsule((-7.8, 13.0, 0.0), (7.8, 15.2, 0.0), 5.2, 5.2, M3, 1, flat_caps=True)
    # 3 heavy riveted brass/copper induction cage hoops wrapping the glowing cylinder
    for bx in (-5.0, 0.0, 5.0):
        sc.add_ring_torus((bx, 14.1 + bx * 0.14, 0.0), 6.2, 1.45, M2 if bx != 0 else M1, 2, rot_mat=rm @ rot_y(90.0), n_seg=18, n_sides=8)
    # 4 longitudinal dark-steel protective cage bars
    for bi in range(4):
        ba = bi * math.tau / 4.0 + math.pi / 4.0
        dy, dz = math.cos(ba) * 6.0, math.sin(ba) * 6.0
        sc.sculpt_capsule((-8.2, 13.0 + dy, dz), (8.2, 15.2 + dy, dz), 1.15, 1.15, M4, 3)
    # Heavy armored end-cap domes + blazing polar electrode spheres on both +/-X ends!
    for sx, cy in ((-1.0, 12.8), (1.0, 15.4)):
        sc.sculpt_ellipsoid((sx * 8.4, cy, 0.0), (2.4, 5.4, 5.4), M1, 4)
        sc.add_faceted_gem((sx * 10.8, cy + sx * 0.3, 0.0), (3.6, 4.2, 4.2), M3, 5, n_sides=8)
    # Top brass detonator handle + blazing violet trigger beacon
    sc.add_beveled_box((0.0, 21.0, 0.0), (6.4, 2.2, 3.4), 0.5, M2, 6, rot_mat=rm)
    sc.add_faceted_gem((0.0, 23.2, 0.0), (2.8, 2.6, 2.8), M3, 7, n_sides=6)


def _build_barometer_prism_cube_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Barometer Prism-Cube Mine: tilted brass gyro-cube with 6 protruding glowing golden barometer-glass crystal faces."""
    rm = rot_y(24.0) @ rot_x(18.0) @ rot_z(12.0)
    # Chunky beveled brass armored cube frame
    sc.add_beveled_box((0.0, 14.0, 0.0), (13.6, 13.6, 13.6), 2.2, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # 6 oversized blazing golden barometer prism panes protruding cleanly on ALL 6 cube faces!
    for axis in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        av = rm @ (axis[0] * 6.8, axis[1] * 6.8, axis[2] * 6.8)
        sc.add_faceted_gem((float(av[0]), 14.0 + float(av[1]), float(av[2])), (4.2, 4.2, 4.2), M3, 2, rot_mat=rm, n_sides=6)
    # Twin intersecting outer brass gyro-stabilizer hoops
    sc.add_ring_torus((0.0, 14.0, 0.0), 10.2, 1.25, M2, 3, rot_mat=rot_x(62.0) @ rot_y(20.0), n_seg=22, n_sides=6)
    sc.add_ring_torus((0.0, 14.0, 0.0), 10.0, 1.1, M4, 4, rot_mat=rot_x(-36.0) @ rot_y(-28.0), n_seg=20, n_sides=6)


def _build_zephyrus_cyclone_core_mine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Zephyrus Cyclone Core Mine: armored tri-fin aerodynamic storm sphere with wide glowing equator & twin poles."""
    sc.sculpt_ellipsoid((0.0, 14.0, 0.0), (7.6, 7.6, 7.6), M1, 1, relief=RELIEF_FLUTED_ARMOR)
    # Wide blazing cyan equatorial cyclone band + twin brass armor collars
    sc.add_ring_torus((0.0, 14.0, 0.0), 8.0, 2.0, M3, 2, rot_mat=rot_x(90.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 16.8, 0.0), 7.2, 1.0, M2, 3, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 11.2, 0.0), 7.2, 1.0, M2, 4, rot_mat=rot_x(90.0), n_seg=18, n_sides=6)
    # 3 swept aerodynamic wind-stabilizer plates (120 deg apart) inlaid with glowing emitter strips
    for fi in range(3):
        fa = fi * math.tau / 3.0 + 0.40
        dx, dz = math.cos(fa), math.sin(fa)
        sc.add_beveled_box((dx * 9.0, 14.0, dz * 9.0), (5.0, 9.6, 2.0), 0.5, M2, 5 + fi, rot_mat=rot_y(-math.degrees(fa)), top_scale=0.62)
        sc.sculpt_capsule((dx * 10.6, 10.4, dz * 10.6), (dx * 10.2, 17.6, dz * 10.2), 1.15, 1.0, M3, 8)
    # Blazing twin polar storm-core crystal domes on TOP and BOTTOM!
    sc.add_faceted_gem((0.0, 21.8, 0.0), (4.6, 3.8, 4.6), M3, 9, n_sides=8)
    sc.add_faceted_gem((0.0, 6.2, 0.0), (4.4, 3.6, 4.4), M3, 10, n_sides=8)


# --- 7. ENGINEER DRILL & PICKAXE SCULPTORS (ALL 4 BESPOKE!) ---

def _build_brass_propeller_auger_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Brass Propeller Auger Drill: riveted motor housing, 3 side cooling intake vanes & glowing cyan spiral auger cone."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 11.0, 0.0), 2.5, 3.3, M4, 1)
    sc.add_beveled_box((0.0, 13.0, 0.0), (9.4, 7.8, 7.2), 1.4, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # 3 prominent angled brass propeller-cooling vanes around motor collar
    for vi in range(3):
        va = vi * math.tau / 3.0 + 0.35
        sc.add_beveled_box((math.cos(va) * 6.4, 15.8, math.sin(va) * 6.4), (4.4, 2.4, 1.6), 0.4, M2, 3, rot_mat=rot_y(-math.degrees(va)) @ rot_x(24.0))
    sc.add_faceted_gem((0.0, 13.0, 4.0), (2.7, 2.7, 1.8), M3, 4, n_sides=6)
    # Heavy tapered rotary brass auger cone + glowing cyan helical spiral cutting bands
    sc.sculpt_capsule((0.0, 16.8, 0.0), (0.0, 33.8, 0.0), 4.2, 0.75, M2, 5, flat_caps=False)
    for fi in range(5):
        t = (fi + 0.45) / 5.0
        y = 17.6 + t * 14.0
        rad = 4.2 * (1.0 - t * 0.72)
        sc.add_ring_torus((0.0, y, 0.0), rad, 0.95, M3 if fi % 2 == 0 else M1, 6, rot_mat=rot_x(76.0) @ rot_z(20.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 4.4, 1.6, M3, 7, n_sides=4)


def _build_sky_anchor_breaker_pickaxe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Sky-Anchor Breaker Pickaxe: reinforced oak shaft, brass anchor-ring pommel & dual barbed storm-anchor flukes."""
    sc.sculpt_capsule((0.0, 3.6, 0.0), (0.0, 30.2, 0.0), 1.9, 2.15, M4, 1, relief=RELIEF_WOOD_PLANKS)
    # Heavy skyship anchor mooring ring at pommel
    sc.add_ring_torus((0.0, 3.2, 0.0), 3.4, 1.15, M2, 2, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 26.8, 0.0), (5.2, 4.6, 4.2), M2, 3, relief=RELIEF_FLUTED_ARMOR)
    # Wide sweeping sky-anchor double pick flukes with bold barbed shovel tips
    pts = [(-13.4, 21.4, 0.0), (-6.8, 27.6, 0.0), (0.0, 29.2, 0.0), (6.8, 27.6, 0.0), (13.4, 21.4, 0.0)]
    sc.add_spline_tube(pts, [1.4, 3.1, 3.6, 3.1, 1.4], [1.1, 2.1, 2.5, 2.1, 1.1], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=10)
    # Glowing amber compass crystal on both faces + glowing crystal veins & anchor tips!
    sc.add_faceted_gem((0.0, 27.0, 0.0), (3.4, 3.6, 4.6), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 29.8, 0.0), (0.0, 1.0, 0.0), 5.4, 2.4, M3, 6, n_sides=4)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 4.4, 27.6, 2.1), (sx * 10.6, 23.8, 1.6), 1.25, 0.95, M3, 7)
        sc.sculpt_capsule((sx * 4.4, 27.6, -2.1), (sx * 10.6, 23.8, -1.6), 1.25, 0.95, M3, 7)
        sc.add_crystal_prism((sx * 11.4, 23.0, 0.0), (sx * 0.78, -0.62, 0.0), 4.2, 1.65, M3, 8, n_sides=4)


def _build_zephyr_twin_turbine_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Zephyr Twin-Turbine Drill: wide dual-turbine brass motor housing & twin counter-rotating jet auger cones."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 10.6, 0.0), 2.5, 3.2, M4, 1)
    sc.add_beveled_box((0.0, 12.8, 0.0), (11.8, 8.0, 6.6), 1.4, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((0.0, 12.8, 3.7), (3.1, 3.1, 1.9), M3, 3, n_sides=8)
    sc.add_faceted_gem((0.0, 12.8, -3.7), (2.8, 2.8, 1.7), M3, 3, n_sides=8)
    # Twin counter-rotating brass jet-turbine drill cones flanking a central glowing wind-lance
    for sx in (-3.4, 3.4):
        sc.sculpt_capsule((sx, 16.4, 0.0), (sx, 32.8, 0.0), 2.9, 0.65, M2, 4, flat_caps=False)
        for fi in range(4):
            t = (fi + 0.4) / 4.0
            y = 17.6 + t * 12.4
            rad = 3.0 * (1.0 - t * 0.68)
            sc.add_ring_torus((sx, y, 0.0), rad, 0.88, M3 if fi % 2 == 0 else M1, 5, rot_mat=rot_x(76.0) @ rot_z(18.0 if sx > 0 else -18.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 9.0, 2.1, M3, 6, n_sides=4)


def _build_tempest_prism_cutter_drill(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tempest Prism Cutter Drill: sky-brass gimbal flange housing, 3 tilted barometer rings & giant violet prism bit."""
    sc.sculpt_capsule((0.0, 1.8, 0.0), (0.0, 11.0, 0.0), 2.5, 3.3, M4, 1)
    sc.add_beveled_box((0.0, 13.0, 0.0), (10.6, 8.2, 6.8), 1.4, M1, 2, relief=RELIEF_FLUTED_ARMOR, top_scale=0.82)
    sc.add_faceted_gem((0.0, 13.0, 3.8), (3.0, 3.0, 1.9), M3, 3, n_sides=6)
    # Giant 6-sided faceted violet tempest-crystal cutting cone
    sc.add_crystal_prism((0.0, 16.6, 0.0), (0.0, 1.0, 0.0), 17.6, 4.3, M3, 4, n_sides=6, tip_frac=0.60)
    # 3 graduated brass focusing gimbal rings + 3 vertical collector rods
    for ri in range(3):
        ry = 18.8 + ri * 4.4
        rr = 5.6 - ri * 1.15
        sc.add_ring_torus((0.0, ry, 0.0), rr, 0.98, M2 if ri % 2 == 0 else M1, 5 + ri, rot_mat=rot_x(78.0) @ rot_z(16.0 if ri % 2 == 0 else -16.0), n_seg=16, n_sides=6)


# --- 8. MELEE SCULPTORS (ALL 4 BESPOKE SKYSHIP BLADES!) ---

def _build_skyship_corsair_cutlass(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Skyship Corsair Cutlass: brass knuckle-bow basket D-guard, compass pommel & broad curved gale-edge sabre."""
    sc.sculpt_capsule((0.0, 2.0, 0.0), (0.0, 9.8, 0.0), 1.8, 1.95, M4, 1)
    sc.add_faceted_gem((0.0, 1.8, 0.0), (2.9, 2.7, 2.9), M3, 2, n_sides=8)
    # Sweeping brass corsair knuckle-bow D-guard + compass basket cup
    sc.add_ring_torus((0.0, 10.6, 0.0), 5.2, 1.35, M2, 3, rot_mat=rot_x(66.0), n_seg=18, n_sides=8)
    bow = [(0.0, 2.2, 0.0), (6.8, 5.4, 0.0), (7.6, 10.0, 0.0), (3.4, 11.4, 0.0)]
    sc.add_spline_tube(bow, [1.5, 1.8, 1.75, 1.5], [1.3, 1.45, 1.45, 1.3], M2, 4, n_rings=14, n_sides=8)
    sc.add_faceted_gem((0.0, 10.8, 0.0), (3.2, 3.4, 3.8), M3, 5, n_sides=8)
    # Wide sweeping curved skyship cutlass blade + prominent proud glowing cyan wind-edge fuller!
    bpts = [(0.0, 10.8, 0.0), (2.2, 18.8, 0.0), (5.4, 27.6, 0.0), (3.6, 35.8, 0.0)]
    sc.add_spline_tube(bpts, [4.6, 5.4, 4.4, 1.05], [1.95, 1.85, 1.5, 0.65], M1, 6, relief=RELIEF_FLUTED_ARMOR, n_rings=20, n_sides=10)
    # Glowing wind-cutting edge running proudly along outer curved edge & both faces
    edge_outer = [(4.2, 13.4, 0.0), (6.8, 20.6, 0.0), (8.6, 27.8, 0.0), (4.6, 35.4, 0.0)]
    sc.add_spline_tube(edge_outer, [1.55, 1.75, 1.5, 0.95], [1.65, 1.75, 1.55, 0.95], M3, 7, n_rings=16, n_sides=8)
    for sz in (-1.7, 1.7):
        epts = [(1.4, 13.6, sz), (3.6, 20.4, sz), (6.0, 27.6, sz)]
        sc.add_spline_tube(epts, [1.45, 1.55, 1.25], [1.05, 1.05, 0.85], M3, 8, n_rings=12, n_sides=6)


def _build_gale_turbine_greatsword(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gale-Turbine Greatsword: twin circular brass intake wind-turbines in crossguard & broad storm-steel blade."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.6, 0.0), 1.8, 1.95, M4, 1)
    sc.add_ring_torus((0.0, 2.0, 0.0), 3.1, 1.05, M2, 2, n_seg=16, n_sides=6)
    sc.add_beveled_box((0.0, 10.6, 0.0), (15.2, 4.0, 4.4), 0.9, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    # Twin circular brass intake wind-turbines embedded in crossguard shoulders!
    for sx in (-6.6, 6.6):
        sc.add_ring_torus((sx, 11.4, 0.0), 3.4, 1.05, M1, 4, n_seg=16, n_sides=6)
        sc.add_faceted_gem((sx, 11.4, 0.0), (2.4, 2.4, 2.8), M3, 5, n_sides=6)
    sc.add_faceted_gem((0.0, 10.8, 0.0), (2.9, 3.2, 3.3), M3, 6, n_sides=8)
    sc.add_ornate_blade((0.0, 10.8, 0.0), (0.0, 36.4, 0.0), 5.9, 1.95, M1, M3, M2, part_id=7, guard_span=1.65)
    for si in range(3):
        sy = 16.4 + si * 5.2
        sc.add_crystal_prism((0.0, sy, 1.65), (0.0, 0.94, 0.34), 3.8, 1.55, M3, 8 + si, n_sides=4)


def _build_storm_sail_halberd(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Storm-Sail Halberd Glaive: skyship mast polearm, crescent storm-axe blade (+X), aero-fin fluke (-X) & lightning pike."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 28.0, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.add_ring_torus((0.0, 2.2, 0.0), 2.9, 1.0, M2, 2, n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 25.0, 0.0), (6.4, 6.8, 4.4), 1.0, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    # Broad curved crescent storm-axe blade sweeping along +X with blazing cyan cutting edge!
    apts = [(2.6, 29.6, 0.0), (8.4, 27.6, 0.0), (10.6, 22.8, 0.0), (7.6, 17.8, 0.0), (2.4, 19.6, 0.0)]
    sc.add_spline_tube(apts, [2.6, 3.8, 4.2, 3.4, 2.4], [1.45, 1.85, 1.95, 1.65, 1.35], M1, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=18, n_sides=8)
    epts = [(8.4, 27.8, 0.0), (11.2, 22.8, 0.0), (8.0, 17.6, 0.0)]
    sc.add_spline_tube(epts, [1.55, 1.85, 1.45], [1.1, 1.25, 1.0], M3, 5, n_rings=12, n_sides=6)
    # Aerodynamic brass wind-fin counter-hook projecting to -X (NO M3 on non-gem fins!)
    fpts = [(-2.4, 26.2, 0.0), (-7.8, 25.4, 0.0), (-10.2, 21.8, 0.0)]
    sc.add_spline_tube(fpts, [2.2, 1.9, 0.95], [1.5, 1.3, 0.68], M2, 6, n_rings=10, n_sides=8)
    # Central compass gem & tall faceted lightning spear-tip above
    sc.add_faceted_gem((0.0, 25.0, 0.0), (3.1, 3.3, 3.6), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 27.6, 0.0), (0.0, 1.0, 0.0), 9.4, 2.7, M3, 8, n_sides=4)


def _build_zephyrus_tempest_blade(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Zephyrus Tempest Blade: swept storm-dragon pinion crossguard, cyclone ring & blazing cyan core spine."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 9.4, 0.0), 1.8, 1.95, M4, 1)
    sc.add_faceted_gem((0.0, 1.6, 0.0), (2.9, 2.7, 2.8), M3, 2, n_sides=8)
    # Swept storm-dragon golden pinion guard arching upward
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.4, 9.8, 0.0), (sx * 8.2, 11.6, 0.0), (sx * 10.6, 18.0, 0.0)]
        sc.add_spline_tube(wpts, [2.45, 2.05, 0.95], [1.7, 1.45, 0.72], M2, 3, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 11.4, 0.0), 4.8, 1.25, M2, 4, n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 11.4, 0.0), (3.2, 3.4, 3.4), M3, 5, n_sides=8)
    sc.add_ornate_blade((0.0, 10.4, 0.0), (0.0, 36.8, 0.0), 6.1, 2.0, M1, M3, M2, part_id=6, guard_span=1.7)


# --- 9. RANGER SCULPTORS (ALL 4 BESPOKE SKYSHIP BOWS, HARPOON ARBALEST & BAROMETER CARBINE!) ---

def _build_skysail_gale_longbow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Skysail Gale Longbow: sculpted aerodynamic brass-and-oak limbs, swept wind-vane tips & glowing cyan storm arrow."""
    pts = [(-3.4, 2.8, 0.0), (7.8, 10.4, 0.0), (10.8, 18.5, 0.0), (7.8, 26.6, 0.0), (-3.4, 34.2, 0.0)]
    sc.add_spline_tube(pts, [2.4, 3.4, 3.9, 3.4, 2.4], [1.85, 2.5, 2.9, 2.5, 1.85], M1, 1, relief=RELIEF_WOOD_PLANKS, n_rings=22, n_sides=10)
    # Non-emissive swept canvas-and-brass sail stabilizer fins at upper & lower bow limbs
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism((6.6, 18.5 + sy * 10.2, 0.0), (0.84, sy * 0.54, 0.0), 5.8, 2.1, M4, 2, n_sides=4)
        sc.add_crystal_prism((2.4, 18.5 + sy * 13.2, 0.0), (0.55, sy * 0.83, 0.0), 4.6, 1.75, M2, 3, n_sides=4)
    sc.add_ring_torus((10.4, 18.5, 0.0), 4.4, 1.3, M2, 4, n_seg=16, n_sides=6)
    sc.add_faceted_gem((10.4, 18.5, 0.0), (2.8, 2.9, 2.9), M3, 5, n_sides=8)
    # Glowing cyan wind-energy bowstring & nocked storm-lance arrow
    sc.sculpt_capsule((-2.8, 3.6, 0.0), (-2.8, 33.4, 0.0), 1.2, 1.2, M3, 6)
    sc.sculpt_capsule((-3.6, 18.5, 0.6), (14.4, 18.5, 0.6), 1.5, 1.5, M2, 7)
    sc.add_crystal_prism((12.0, 18.5, 0.6), (1.0, 0.0, 0.0), 6.2, 2.8, M3, 8, n_sides=4)


def _build_cloud_harpoon_arbalest(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cloud-Harpoon Arbalest: mahogany stock, stacked twin brass prods, side copper winch drum & barbed amber harpoon."""
    sc.add_beveled_box((0.0, 14.2, 0.0), (5.0, 24.4, 3.8), 0.9, M4, 1, relief=RELIEF_WOOD_PLANKS)
    for py, span, m_id in [(21.0, 11.4, M1), (26.4, 13.0, M2)]:
        bpts = [(-span, py - 5.2, 0.0), (-span * 0.52, py - 0.8, 0.0), (0.0, py + 1.4, 0.0), (span * 0.52, py - 0.8, 0.0), (span, py - 5.2, 0.0)]
        sc.add_spline_tube(bpts, [1.5, 2.25, 2.6, 2.25, 1.5], [1.2, 1.7, 1.95, 1.7, 1.2], m_id, 2, n_rings=18, n_sides=8)
        sc.sculpt_capsule((-span, py - 5.0, 0.4), (0.0, py - 9.8, 0.8), 0.95, 0.95, M3, 3)
        sc.sculpt_capsule((span, py - 5.0, 0.4), (0.0, py - 9.8, 0.8), 0.95, 0.95, M3, 3)
    # Side copper tow-cable winch reel + glowing amber barbed harpoon locked on track!
    sc.sculpt_capsule((4.2, 10.6, -2.4), (4.2, 10.6, 2.4), 3.3, 3.3, M2, 4, flat_caps=True)
    sc.sculpt_capsule((0.0, 13.6, 1.8), (0.0, 30.8, 1.8), 1.4, 1.3, M2, 5)
    sc.add_crystal_prism((0.0, 29.4, 1.8), (0.0, 1.0, 0.0), 6.8, 2.7, M3, 6, n_sides=4)


def _build_barometer_wind_carbine(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Barometer Wind Carbine: mahogany navigator stock, circular side barometer dial, brass spyglass & cyclone muzzle."""
    pts_st = [(-5.4, 2.2, 0.0), (-3.8, 7.6, 0.0), (-0.8, 12.6, 0.0)]
    sc.add_spline_tube(pts_st, [2.6, 2.2, 2.5], [1.8, 1.6, 1.8], M4, 1, relief=RELIEF_WOOD_PLANKS, n_rings=12, n_sides=8)
    sc.add_beveled_box((0.0, 14.8, 0.0), (6.8, 9.8, 4.4), 1.0, M1, 2, relief=RELIEF_FLUTED_ARMOR)
    # Circular barometer gauge protruding on -X flank + dorsal brass spyglass on +X!
    sc.add_ring_torus((-4.6, 15.6, 0.0), 3.1, 0.95, M2, 3, n_seg=14, n_sides=6)
    sc.sculpt_ellipsoid((-4.6, 15.6, 0.0), (2.4, 2.4, 2.2), M3, 4)
    sc.sculpt_capsule((4.8, 11.4, 0.0), (4.8, 21.8, 0.0), 1.55, 1.9, M2, 5, flat_caps=True)
    sc.sculpt_ellipsoid((4.8, 22.4, 0.0), (1.9, 1.4, 1.9), M3, 6)
    # Fluted copper barrel with twin aero stabilizer fins & glowing cyclone brake muzzle
    sc.sculpt_capsule((0.0, 19.2, 0.0), (0.0, 33.4, 0.0), 1.95, 1.5, M1, 7, flat_caps=True)
    for sx in (-1.0, 1.0):
        sc.add_beveled_box((sx * 2.8, 27.0, 0.0), (2.2, 7.0, 2.0), 0.4, M2, 8)
    sc.add_ring_torus((0.0, 32.8, 0.0), 3.2, 0.9, M2, 9, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_crystal_prism((0.0, 32.4, 0.0), (0.0, 1.0, 0.0), 4.6, 2.1, M3, 10, n_sides=4)


def _build_zephyrus_compound_bow(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Zephyrus Lightning Compound Bow: angular machined riser, oversized golden pulley cams & triple-barbed bolt."""
    pts = [(-3.0, 3.6, 0.0), (7.8, 10.6, 0.0), (10.8, 18.5, 0.0), (7.8, 26.4, 0.0), (-3.0, 33.4, 0.0)]
    sc.add_spline_tube(pts, [2.6, 3.6, 4.2, 3.6, 2.6], [1.95, 2.6, 3.0, 2.6, 1.95], M1, 1, relief=RELIEF_FLUTED_ARMOR, n_rings=22, n_sides=10)
    # Prominent oversized circular golden compound pulley cams at BOTH top & bottom limb tips!
    for cy in (4.2, 32.8):
        sc.add_ring_torus((-2.8, cy, 0.0), 3.6, 1.25, M2, 2, n_seg=16, n_sides=6)
        sc.sculpt_ellipsoid((-2.8, cy, 0.0), (2.2, 2.2, 2.2), M3, 3)
    # Forward swept storm-dragon brass sight frame & stabilizer fins on the riser
    sc.add_beveled_box((10.8, 18.5, 0.0), (5.4, 10.6, 4.4), 0.9, M2, 4)
    for sy in (-1.0, 1.0):
        sc.add_crystal_prism((7.0, 18.5 + sy * 9.8, 0.0), (0.82, sy * 0.57, 0.0), 5.6, 2.1, M2, 9, n_sides=4)
    sc.add_faceted_gem((12.0, 18.5, 0.0), (2.8, 3.4, 3.0), M3, 5, n_sides=8)
    # Glowing violet plasma string + heavy lightning-bolt arrow
    sc.sculpt_capsule((-3.0, 4.4, 0.0), (-3.0, 32.6, 0.0), 1.15, 1.15, M3, 6)
    sc.sculpt_capsule((-3.8, 18.5, 0.6), (14.4, 18.5, 0.6), 1.5, 1.5, M2, 7)
    sc.add_crystal_prism((11.8, 18.5, 0.6), (1.0, 0.0, 0.0), 6.4, 2.8, M3, 8, n_sides=4)


# --- 10. MAGE SCULPTORS (ALL 3 BESPOKE SKYSHIP TOMES & STORM STAVES!) ---

def _build_cyclone_navigation_codex(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cyclone Navigation Codex: navy-and-brass skyship meteorological tome with 8-point compass clasp & cyan eye."""
    sc.add_open_or_closed_tome((0.0, 14.0, 0.0), 17.8, 22.4, 6.2, M1, M4, M2, M3, part_base=1, open_angle_deg=0.0)
    # Ornate 8-point brass mariner's compass rose mounted on front cover (and secondary crystal on back!)
    sc.add_ring_torus((0.0, 15.0, 3.8), 5.2, 1.1, M2, 6, n_seg=18, n_sides=6)
    for ci in range(4):
        ca = ci * math.tau / 4.0
        sc.add_crystal_prism((math.cos(ca) * 4.4, 15.0 + math.sin(ca) * 4.4, 3.8), (math.cos(ca), math.sin(ca), 0.0), 4.2, 1.3, M2, 7, n_sides=4)
    sc.add_faceted_gem((0.0, 15.0, 4.4), (3.8, 3.8, 2.4), M3, 8, n_sides=8)
    sc.add_faceted_gem((0.0, 15.0, -3.8), (3.2, 3.2, 1.8), M3, 9, n_sides=8)


def _build_weathervane_storm_rod(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Weathervane Storm-Rod Staff: oak-and-copper mast shaft topped by a directional brass weathervane & amber storm orb."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 23.6, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_WOOD_PLANKS)
    sc.add_ring_torus((0.0, 21.8, 0.0), 3.4, 1.05, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Wide brass directional weathervane arrow crossbar + tail feather fin
    sc.sculpt_capsule((-9.6, 26.8, 0.0), (9.6, 26.8, 0.0), 1.35, 1.35, M2, 3)
    sc.add_crystal_prism((8.6, 26.8, 0.0), (1.0, 0.0, 0.0), 5.2, 2.4, M1, 4, n_sides=4)
    sc.add_beveled_box((-8.6, 26.8, 0.0), (4.6, 5.2, 1.8), 0.45, M1, 5, top_scale=0.72)
    # Tilted brass anemometer cage ring embracing a glowing faceted amber storm crystal
    sc.add_ring_torus((0.0, 27.6, 0.0), 6.2, 1.2, M2, 6, rot_mat=rot_x(46.0) @ rot_y(18.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 27.6, 0.0), (4.3, 4.6, 4.3), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 32.0, 0.0), (0.0, 1.0, 0.0), 4.8, 1.85, M3, 8, n_sides=4)


def _build_zephyrus_tempest_scepter(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Zephyrus Tempest Scepter: fluted ivory shaft, sweeping golden dragon-wings & swirling cyan cyclone spire."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.8, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 21.4, 0.0), 3.6, 1.1, M2, 2, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Sweeping golden storm-dragon wing arches embracing the cyclone prism
    for sx in (-1.0, 1.0):
        apts = [(sx * 1.4, 22.4, 0.0), (sx * 8.4, 26.8, 0.0), (sx * 6.8, 34.4, 0.0)]
        sc.add_spline_tube(apts, [2.3, 1.95, 1.0], [1.7, 1.5, 0.8], M2, 3, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
    sc.add_ring_torus((0.0, 29.0, 0.0), 6.2, 1.25, M1, 4, rot_mat=rot_x(32.0) @ rot_y(24.0), n_seg=18, n_sides=6)
    sc.add_faceted_gem((0.0, 29.0, 0.0), (4.5, 4.8, 4.5), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 33.4, 0.0), (0.0, 1.0, 0.0), 4.8, 1.95, M3, 6, n_sides=4)


# --- 11. SUMMONER SCULPTORS (ALL 3 BESPOKE: 2x LIGHTNING-CHAIN WHIPS + 1x STORM-WASP STAFF!) ---

def _build_thunder_copper_chain_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Thunder Copper-Chain Whip: brass dynamo hilt, copper arc coil guard & sweeping S-curved lightning-cable lash."""
    sc.sculpt_capsule((-5.0, 2.2, 0.0), (-3.8, 14.0, 0.0), 2.1, 2.3, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-5.2, 2.0, 0.0), (2.6, 2.4, 2.6), M3, 2, n_sides=6)
    sc.add_ring_torus((-3.6, 14.8, 0.0), 3.6, 1.2, M2, 3, rot_mat=rot_x(84.0), n_seg=16, n_sides=6)
    # Bold S-curved braided copper lightning cable sweeping across the 3D frame
    pts = [(-3.4, 16.0, 0.0), (-4.6, 25.4, 0.0), (2.8, 32.0, 0.0), (10.4, 27.6, 0.0), (11.8, 17.6, 0.0), (7.0, 10.6, 0.0)]
    sc.add_spline_tube(pts, [2.3, 2.15, 1.95, 1.75, 1.45, 1.0], [1.85, 1.7, 1.55, 1.4, 1.15, 0.85], M1, 4, n_rings=26, n_sides=8)
    # Glowing cyan insulator conductor beads spaced along the copper lightning cable!
    for bpt in [(-4.4, 24.6, 0.0), (2.8, 31.8, 0.0), (10.4, 27.4, 0.0), (11.6, 18.0, 0.0)]:
        sc.sculpt_ellipsoid(bpt, (2.25, 2.25, 2.25), M3, 5)
    sc.add_crystal_prism((7.0, 10.6, 0.0), (-0.55, -0.83, 0.0), 5.6, 2.2, M3, 6, n_sides=4)


def _build_zephyr_gale_dual_whip(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Zephyr Gale Dual-Chain Whip: wind-vane crossguard hilt splitting into dual barbed golden lightning chains."""
    sc.sculpt_capsule((-5.0, 2.0, 0.0), (-3.6, 14.0, 0.0), 2.05, 2.25, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((-3.4, 15.0, 0.0), (7.4, 3.8, 4.2), 0.75, M2, 2, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-3.4, 15.0, 0.0), (2.7, 2.8, 3.2), M3, 3, n_sides=6)
    pts_hi = [(-3.2, 16.6, 0.0), (-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0), (12.2, 18.6, 0.0)]
    sc.add_spline_tube(pts_hi, [2.2, 2.0, 1.8, 1.55, 1.0], [1.75, 1.6, 1.45, 1.25, 0.85], M1, 4, n_rings=22, n_sides=8)
    for bpt in [(-4.4, 25.0, 0.0), (3.0, 31.2, 0.0), (10.6, 26.8, 0.0)]:
        sc.sculpt_ellipsoid(bpt, (2.35, 2.35, 2.35), M2, 5)
    sc.add_crystal_prism((12.2, 18.6, 0.0), (0.35, -0.94, 0.0), 5.4, 2.1, M3, 6, n_sides=4)
    pts_lo = [(-1.8, 15.6, 0.6), (4.2, 20.8, 0.6), (8.8, 15.2, 0.6), (10.2, 8.2, 0.6)]
    sc.add_spline_tube(pts_lo, [1.8, 1.6, 1.4, 0.95], [1.4, 1.3, 1.15, 0.8], M2, 7, n_rings=18, n_sides=8)
    sc.add_crystal_prism((10.2, 8.2, 0.6), (0.45, -0.89, 0.0), 5.0, 1.95, M3, 8, n_sides=4)


def _build_storm_wasp_cloud_drake_staff(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Storm-Wasp Cloud-Drake Summoning Staff: brass-banded shaft crowned by clockwork storm-wasp crest & thunder orb."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 22.4, 0.0), 2.15, 2.4, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 2.0, 0.0), (3.0, 2.4, 3.0), M2, 2)
    sc.add_ring_torus((0.0, 21.4, 0.0), 3.7, 1.15, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    # Sculpted clockwork storm-wasp / cloud-drake armored thorax & twin mechanical wings!
    sc.sculpt_ellipsoid((0.0, 26.0, 0.0), (5.2, 5.6, 4.4), M1, 4, relief=RELIEF_CHITIN)
    sc.add_faceted_gem((0.0, 26.0, 0.0), (3.1, 3.5, 4.6), M3, 5, n_sides=6)
    for sx in (-1.0, 1.0):
        w_hi = [(sx * 3.6, 27.0, 0.0), (sx * 10.8, 32.0, -0.4), (sx * 12.2, 26.8, -0.8)]
        sc.add_spline_tube(w_hi, [2.6, 2.3, 1.05], [1.6, 1.35, 0.72], M2, 6, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
        w_lo = [(sx * 3.4, 24.4, 0.0), (sx * 8.8, 22.8, -0.4), (sx * 10.0, 19.6, -0.6)]
        sc.add_spline_tube(w_lo, [1.8, 1.5, 0.85], [1.2, 1.0, 0.55], M1, 7, n_rings=10, n_sides=8)
    sc.add_faceted_gem((0.0, 33.4, 0.0), (4.2, 4.2, 4.2), M3, 8, n_sides=8)


# --- 12. ROGUE SCULPTORS (ALL 3 BESPOKE GALE-FAN DAGGER, PROPELLER CHAKRAM & WIND TALONS!) ---

def _build_gale_fan_stiletto(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Gale-Fan Stiletto Dagger: brass ring pommel, 3-vane aero-fan guard & broad lime-wind stiletto blade."""
    sc.add_ring_torus((0.0, 3.2, 0.0), 3.0, 1.0, M2, 1, n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 3.2, 0.0), (2.5, 2.5, 2.6), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.4, 0.0), (0.0, 12.4, 0.0), 1.75, 1.9, M4, 3)
    # Layered swept aerodynamic brass fan-blade guard (+/-X)
    for sx in (-1.0, 1.0):
        gpts = [(sx * 1.2, 12.4, 0.0), (sx * 6.8, 14.6, 0.0), (sx * 8.4, 18.6, 0.0)]
        sc.add_spline_tube(gpts, [2.2, 1.95, 1.0], [1.5, 1.3, 0.72], M2, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
        sc.add_crystal_prism((sx * 4.8, 13.0, 0.0), (sx * 0.88, 0.48, 0.0), 4.6, 1.45, M1, 5, n_sides=4)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.9, 3.2, 3.3), M3, 6, n_sides=8)
    sc.add_ornate_blade((0.0, 12.8, 0.0), (0.0, 32.4, 0.0), 5.6, 1.9, M1, M3, M2, part_id=7, guard_span=1.45)
    for sz in (-1.45, 1.45):
        sc.sculpt_capsule((0.0, 14.8, sz), (0.0, 28.2, sz), 1.5, 0.95, M3, 8)
    sc.add_crystal_prism((0.0, 27.4, 0.0), (0.0, 1.0, 0.0), 5.8, 2.3, M3, 9, n_sides=4)


def _build_aether_propeller_chakram(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Aether Propeller Chakram: beveled flight-ring, glowing cyan inner vortex ring & 4 swept curved propeller blades."""
    sc.add_ring_torus((0.0, 14.2, 0.0), 8.2, 2.35, M1, 1, n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 14.2, 0.0), 5.6, 1.35, M3, 2, n_seg=20, n_sides=6)
    # 4 dramatic swept curved aerodynamic brass propeller cutting blades around the rim!
    for bi in range(4):
        ba = bi * math.tau / 4.0 + 0.35
        bpts = [
            (math.cos(ba) * 7.8, 14.2 + math.sin(ba) * 7.8, 0.0),
            (math.cos(ba + 0.45) * 11.4, 14.2 + math.sin(ba + 0.45) * 11.4, 0.0),
            (math.cos(ba + 0.95) * 12.2, 14.2 + math.sin(ba + 0.95) * 12.2, 0.0),
        ]
        sc.add_spline_tube(bpts, [2.3, 2.1, 0.95], [1.4, 1.25, 0.6], M2, 3 + bi, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=8)
        sc.add_crystal_prism(
            (math.cos(ba + 0.72) * 11.2, 14.2 + math.sin(ba + 0.72) * 11.2, 0.0),
            (math.cos(ba + 1.25), math.sin(ba + 1.25), 0.0),
            3.8, 1.45, M3, 7 + bi, n_sides=4,
        )


def _build_zephyr_twin_talons(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Zephyr Twin-Talon Sky-Sai: sweeping golden storm-claw side prongs & central lightning-spined steel dagger."""
    sc.add_ring_torus((0.0, 3.0, 0.0), 2.9, 1.05, M2, 1, n_seg=14, n_sides=6)
    sc.add_faceted_gem((0.0, 3.0, 0.0), (2.45, 2.45, 2.55), M3, 2, n_sides=6)
    sc.sculpt_capsule((0.0, 5.2, 0.0), (0.0, 12.6, 0.0), 1.75, 1.9, M4, 3)
    for sx in (-1.0, 1.0):
        pts = [(sx * 1.4, 12.8, 0.0), (sx * 7.2, 15.8, 0.0), (sx * 6.0, 24.8, 0.0)]
        sc.add_spline_tube(pts, [2.1, 1.85, 0.95], [1.5, 1.3, 0.68], M2, 4, relief=RELIEF_FEATHER_BARBS, n_rings=14, n_sides=8)
        sc.add_crystal_prism((sx * 6.0, 23.8, 0.0), (sx * -0.10, 1.0, 0.0), 5.0, 1.7, M3, 5, n_sides=4)
    sc.add_ornate_blade((0.0, 12.6, 0.0), (0.0, 33.4, 0.0), 5.4, 1.9, M1, M3, M2, part_id=6, guard_span=1.4)
    sc.add_faceted_gem((0.0, 13.0, 0.0), (2.8, 3.1, 3.25), M3, 7, n_sides=8)
    for sz in (-1.45, 1.45):
        sc.sculpt_capsule((0.0, 15.2, sz), (0.0, 28.6, sz), 1.45, 0.9, M3, 8)
    sc.add_crystal_prism((0.0, 28.0, 0.0), (0.0, 1.0, 0.0), 5.6, 2.15, M3, 9, n_sides=4)


# --- 13. PALADIN SCULPTORS (ALL 3 BESPOKE SKY-ANCHOR WARHAMMERS & TEMPEST LANCE!) ---

def _build_skyship_anchor_maul(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Skyship Anchor Maul: riveted shaft, heavy double-fluked brass anchor head, compass boss & cyan storm spire."""
    sc.sculpt_capsule((0.0, 3.0, 0.0), (0.0, 25.0, 0.0), 1.85, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 2.8, 0.0), 3.1, 1.05, M2, 2, n_seg=14, n_sides=6)
    sc.add_ring_torus((0.0, 19.8, 0.0), 3.6, 1.1, M2, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 26.2, 0.0), (14.4, 9.4, 8.2), 1.5, M1, 4, relief=RELIEF_FLUTED_ARMOR)
    # Swept downward-and-outward skyship anchor fluke plates on both sides (+/-X)
    for sx in (-1.0, 1.0):
        fpts = [(sx * 6.4, 27.6, 0.0), (sx * 10.6, 26.0, 0.0), (sx * 11.4, 21.4, 0.0)]
        sc.add_spline_tube(fpts, [3.2, 2.9, 1.3], [2.8, 2.4, 1.1], M2, 5, relief=RELIEF_FLUTED_ARMOR, n_rings=10, n_sides=8)
    sc.add_faceted_gem((0.0, 26.2, 0.0), (3.6, 4.0, 4.9), M3, 6, n_sides=8)
    sc.add_crystal_prism((0.0, 30.6, 0.0), (0.0, 1.0, 0.0), 6.2, 2.8, M3, 7, n_sides=4)


def _build_tempest_sky_joust_lance(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Tempest Sky-Joust Lance: tapered brass wind-cone vamplate, swept aero-wing crossguard & towering golden lance."""
    sc.sculpt_capsule((0.0, 1.5, 0.0), (0.0, 19.6, 0.0), 1.75, 2.15, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((0.0, 1.6, 0.0), (2.7, 2.2, 2.7), M2, 2)
    sc.add_beveled_box((0.0, 14.8, 0.0), (9.0, 5.8, 9.0), 1.1, M2, 3, top_scale=0.50)
    for sx in (-1.0, 1.0):
        wpts = [(sx * 1.8, 20.0, 0.0), (sx * 8.2, 23.0, 0.0), (sx * 10.0, 28.0, 0.0)]
        sc.add_spline_tube(wpts, [2.25, 1.9, 0.95], [1.55, 1.3, 0.7], M1, 4, relief=RELIEF_FEATHER_BARBS, n_rings=12, n_sides=8)
    sc.add_faceted_gem((0.0, 20.6, 0.0), (3.0, 3.2, 3.2), M3, 5, n_sides=8)
    sc.add_crystal_prism((0.0, 21.6, 0.0), (0.0, 1.0, 0.0), 15.2, 3.25, M3, 6, n_sides=6)


def _build_zephyrus_thunder_bell_maul(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Zephyrus Thunder-Turbine Maul: twin flared brass acoustic turbine bells & blazing amber core spire."""
    sc.sculpt_capsule((0.0, 1.6, 0.0), (0.0, 25.0, 0.0), 1.85, 2.15, M4, 1)
    sc.add_faceted_gem((0.0, 1.8, 0.0), (3.0, 2.6, 2.9), M3, 2, n_sides=8)
    sc.add_ring_torus((0.0, 20.4, 0.0), 3.8, 1.25, M3, 3, rot_mat=rot_x(90.0), n_seg=14, n_sides=6)
    sc.add_beveled_box((0.0, 26.8, 0.0), (12.0, 10.6, 8.8), 1.6, M1, 4, relief=RELIEF_FLUTED_ARMOR)
    for sx in (-1.0, 1.0):
        sc.sculpt_capsule((sx * 5.0, 26.8, 0.0), (sx * 11.2, 26.8, 0.0), 3.4, 4.7, M2, 5, flat_caps=True)
        sc.add_ring_torus((sx * 9.8, 26.8, 0.0), 4.7, 0.95, M1, 6, rot_mat=rot_y(90.0), n_seg=16, n_sides=6)
    sc.add_faceted_gem((0.0, 26.8, 0.0), (3.8, 4.2, 5.2), M3, 7, n_sides=8)
    sc.add_crystal_prism((0.0, 31.2, 0.0), (0.0, 1.0, 0.0), 6.4, 2.95, M3, 8, n_sides=4)


# --- 14. BARD SCULPTORS (ALL 2 BESPOKE SKYSHIP INSTRUMENTS — NO CURVED WAR-HORN!) ---

def _build_brass_accordion_lute(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Skyship Brass Accordion-Concertina: twin brass end-boxes sandwiching 4 pleated leather bellows & glowing amber crest."""
    # Left & right sculpted brass end-plates (angled cleanly for bold musical silhouette!)
    rm = rot_z(-14.0)
    sc.add_beveled_box((-6.6, 15.6, 0.0), (4.6, 15.6, 8.2), 0.95, M1, 1, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((6.6, 12.4, 0.0), (4.6, 15.6, 8.2), 0.95, M1, 2, rot_mat=rm, relief=RELIEF_FLUTED_ARMOR)
    # 4 distinct pleated leather accordion bellows ribs between the brass boxes (NON-emissive M4 leather!)
    for bi in range(4):
        bx = -3.3 + bi * 2.2
        by = 14.8 - bi * 0.55
        sc.add_beveled_box((bx, by, 0.0), (1.7, 13.8 if bi % 2 == 0 else 12.2, 7.2 if bi % 2 == 0 else 6.0), 0.35, M4, 3 + bi, rot_mat=rm)
    # Ivory keyboard strip along upper-right plate + brass melody button studs on left plate
    sc.add_beveled_box((8.8, 12.0, 2.6), (2.2, 12.2, 2.2), 0.35, M2, 7, rot_mat=rm)
    sc.add_ring_torus((-8.8, 16.0, 0.0), 3.4, 0.9, M2, 8, rot_mat=rm @ rot_y(90.0), n_seg=14, n_sides=6)
    # Glowing amber acoustic resonance crystals set on BOTH front & rear soundboards + top tuning crystal!
    sc.add_faceted_gem((0.0, 14.0, 4.4), (3.4, 3.6, 2.0), M3, 9, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem((0.0, 14.0, -4.4), (3.2, 3.4, 1.8), M3, 10, rot_mat=rm, n_sides=8)
    sc.add_faceted_gem((-6.4, 24.0, 0.0), (2.6, 2.6, 2.6), M3, 11, n_sides=6)


def _build_storm_pipe_panflute(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Storm-Pipe Brass Panflute: 7 graduated vertical wind-organ pipes bound by a sky-navy bridge & glowing cyan crystal bar."""
    # 7 graduated vertical brass wind-pipes sweeping diagonally from tall left (-X) to short right (+X)
    heights = [27.8, 25.6, 23.4, 21.2, 19.0, 16.8, 14.6]
    for pi, ph in enumerate(heights):
        px = -8.4 + pi * 2.8
        sc.sculpt_capsule((px, 4.2, 0.0), (px, ph, 0.0), 1.38, 1.32, M2 if pi % 2 == 0 else M1, 1 + pi, flat_caps=True)
        sc.sculpt_ellipsoid((px, ph + 0.5, 0.0), (1.15, 1.15, 1.15), M3, 8)
    # Curved riveted sky-navy leather & gold harmonic cross-bridge clamping all 7 pipes
    sc.add_beveled_box((0.0, 12.0, 0.0), (20.4, 4.8, 4.6), 0.85, M4, 9, rot_mat=rot_z(-12.0), relief=RELIEF_FLUTED_ARMOR)
    sc.add_beveled_box((0.0, 6.2, 0.0), (19.6, 2.6, 4.0), 0.6, M1, 10)
    # Bold blazing cyan acoustic resonance crystal bars inlaid across front AND back of the cross-bridge!
    for sz in (-2.5, 2.5):
        sc.add_beveled_box((0.0, 12.0, sz), (14.4, 2.2, 1.4), 0.35, M3, 11, rot_mat=rot_z(-12.0))


# --- 15. ALCHEMIST SCULPTORS (ALL 2 BESPOKE SKYSHIP PRESSURIZED CLOUD-FLASK & THUNDER-BOTTLE!) ---

def _build_pressurized_cloud_flask(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Pressurized Cloud-Flask Bomb: round glass cloud-condenser flask, brass barometer hoops & pressure-gauge cap."""
    sc.add_potion_vessel((0.0, 2.2, 0.0), 22.4, 8.6, 2.9, 0.78, M4, M3, M2, M1, part_base=1, shape="round")
    # Intersecting brass barometer pressure bands + copper side release valve
    sc.add_ring_torus((0.0, 10.6, 0.0), 8.8, 1.35, M2, 6, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    sc.add_ring_torus((0.0, 11.0, 0.0), 8.4, 1.15, M1, 7, rot_mat=rot_y(28.0), n_seg=18, n_sides=6)
    sc.sculpt_capsule((7.2, 13.8, 0.0), (11.2, 15.6, 0.0), 1.5, 1.3, M2, 8, flat_caps=True)
    sc.add_ring_torus((11.4, 15.8, 0.0), 2.4, 0.75, M1, 9, rot_mat=rot_y(90.0), n_seg=12, n_sides=6)
    # Raised circular barometer pressure dial cap on top of neck
    sc.add_ring_torus((0.0, 25.2, 0.0), 3.4, 1.0, M2, 10, n_seg=16, n_sides=6)
    sc.sculpt_ellipsoid((0.0, 25.2, 0.0), (2.5, 2.5, 2.4), M3, 11)


def _build_thunder_bottle_grenade(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Thunder-Bottle Grenade: diamond copper-ribbed lightning jar, ceramic collar & coiled spark-coil fuse."""
    sc.add_potion_vessel((0.0, 2.2, 0.0), 22.8, 8.6, 2.9, 0.78, M4, M3, M2, M1, part_base=1, shape="diamond")
    sc.add_ring_torus((0.0, 11.4, 0.0), 8.6, 1.4, M2, 6, rot_mat=rot_x(82.0), n_seg=18, n_sides=6)
    for sx in (-1.0, 1.0):
        rpts = [(sx * 3.0, 18.8, 0.0), (sx * 6.4, 16.0, 0.0), (sx * 6.2, 11.8, 0.0)]
        sc.add_spline_tube(rpts, [1.2, 1.1, 1.1], [1.05, 0.95, 0.95], M2, 7, n_rings=10, n_sides=6)
    # Coiled copper spark-coil fuse arching out of bottle neck into blazing golden spark orb!
    fpts = [(0.0, 23.4, 0.0), (2.4, 26.8, 0.0), (6.4, 28.4, 0.0)]
    sc.add_spline_tube(fpts, [1.25, 1.1, 0.95], [1.1, 1.0, 0.85], M2, 8, n_rings=10, n_sides=6)
    sc.add_faceted_gem((7.2, 29.0, 0.0), (3.1, 3.1, 3.1), M3, 9, n_sides=8)


# --- 16. REAPER SCULPTORS (ALL 2 BESPOKE CYCLONE-WING SCYTHES!) ---

def _build_cyclone_wing_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Cyclone-Wing Scythe: riveted steel mast-shaft, brass turbine collar & sweeping cyan storm-wing crescent blade."""
    sc.sculpt_capsule((-4.6, 2.4, 0.0), (-2.0, 31.0, 0.0), 2.3, 2.6, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((-4.8, 2.6, 0.0), 3.2, 1.15, M2, 2, n_seg=14, n_sides=6)
    for wy in (11.6, 18.0, 24.0):
        sc.add_ring_torus((-3.6 + (wy - 11.6) * 0.09, wy, 0.0), 3.1, 1.05, M2, 3, rot_mat=rot_x(84.0), n_seg=14, n_sides=6)
    # Aerodynamic brass stabilizer fin projecting below socket (non-emissive!)
    sash = [(-2.6, 23.6, 0.0), (1.8, 19.8, 0.0), (4.4, 14.4, 0.0)]
    sc.add_spline_tube(sash, [2.1, 1.85, 0.95], [1.25, 1.15, 0.65], M2, 4, relief=RELIEF_FLUTED_ARMOR, n_rings=12, n_sides=8)
    sc.add_beveled_box((-2.2, 29.0, 0.0), (7.6, 6.6, 4.8), 1.1, M2, 5, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-2.2, 29.0, 0.0), (3.2, 3.4, 3.6), M3, 6, n_sides=8)
    pts = [(-2.4, 31.0, 0.0), (5.4, 34.6, 0.0), (12.8, 29.0, 0.0), (14.8, 17.6, 0.0)]
    sc.add_spline_tube(pts, [5.2, 6.4, 4.8, 1.25], [2.2, 2.1, 1.65, 0.7], M1, 7, relief=RELIEF_FEATHER_BARBS, n_rings=22, n_sides=10)
    epts = [(0.6, 28.2, 0.7), (6.6, 30.6, 0.7), (11.8, 26.0, 0.7), (14.0, 17.8, 0.7)]
    sc.add_spline_tube(epts, [2.2, 2.5, 2.0, 0.85], [1.25, 1.25, 1.0, 0.52], M3, 8, n_rings=16, n_sides=8)
    sc.add_crystal_prism((-5.2, 30.2, 0.0), (-0.86, 0.50, 0.0), 6.2, 2.2, M3, 9, n_sides=4)


def _build_zephyrus_storm_pinion_scythe(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Flagship Zephyrus Storm-Pinion Scythe: twin-tiered dragon-wing crescent blades lined with blazing violet lightning."""
    sc.sculpt_capsule((-4.8, 1.8, 0.0), (-1.8, 31.2, 0.0), 1.9, 2.2, M4, 1, relief=RELIEF_FLUTED_ARMOR)
    sc.sculpt_ellipsoid((-5.0, 2.0, 0.0), (2.8, 2.5, 2.6), M2, 2)
    sc.add_beveled_box((-2.2, 27.6, 0.0), (6.8, 6.2, 4.6), 1.0, M2, 3, relief=RELIEF_FLUTED_ARMOR)
    sc.add_faceted_gem((-2.2, 27.6, 0.0), (3.2, 3.4, 3.6), M3, 4, n_sides=8)
    sc.add_crystal_prism((-5.0, 29.2, 0.0), (-0.75, 0.66, 0.0), 6.4, 2.15, M3, 5, n_sides=4)
    pts_hi = [(-2.0, 30.8, 0.0), (5.4, 34.0, 0.0), (12.2, 28.6, 0.0), (14.4, 19.4, 0.0)]
    sc.add_spline_tube(pts_hi, [4.5, 5.7, 4.1, 1.1], [1.95, 1.85, 1.45, 0.65], M1, 6, relief=RELIEF_FEATHER_BARBS, n_rings=20, n_sides=10)
    ehi = [(0.6, 28.6, 0.6), (6.5, 30.6, 0.6), (11.4, 26.2, 0.6), (13.6, 19.6, 0.6)]
    sc.add_spline_tube(ehi, [2.0, 2.3, 1.8, 0.85], [1.15, 1.15, 0.92, 0.5], M3, 7, n_rings=14, n_sides=8)
    pts_lo = [(-2.6, 22.8, 0.0), (3.8, 21.4, 0.0), (8.6, 16.0, 0.0), (9.8, 10.2, 0.0)]
    sc.add_spline_tube(pts_lo, [3.0, 3.6, 2.6, 0.95], [1.5, 1.45, 1.15, 0.55], M2, 8, n_rings=16, n_sides=8)
    elo = [(0.2, 20.4, 0.6), (5.0, 19.0, 0.6), (8.8, 14.6, 0.6)]
    sc.add_spline_tube(elo, [1.5, 1.6, 0.95], [0.95, 0.95, 0.55], M3, 9, n_rings=10, n_sides=6)


# --- 17. CHRONOMANCER SCULPTORS (ALL 2 BESPOKE FLOATING CELESTIAL ORBS!) ---
# (ONLY Part A uses floating celestial orb weapons!)

def _build_barometer_sky_compass_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Barometer Sky-Compass Orb: floating golden barometer orb inside tilted brass gimbals & 4 cardinal spire needles."""
    sc.add_faceted_gem((0.0, 15.2, 0.0), (5.0, 5.0, 5.0), M3, 1, n_sides=8)
    sc.add_ring_torus((0.0, 15.2, 0.0), 8.6, 1.55, M2, 2, rot_mat=rot_x(52.0) @ rot_y(16.0), n_seg=22, n_sides=8)
    sc.add_ring_torus((0.0, 15.2, 0.0), 10.4, 1.25, M1, 3, rot_mat=rot_x(-34.0) @ rot_y(-20.0), n_seg=22, n_sides=6)
    # 4 prominent cardinal skyship compass needle spires (North/South/East/West)
    for ci, (dx, dy) in enumerate([(0.0, 1.0), (0.0, -1.0), (1.0, 0.0), (-1.0, 0.0)]):
        sc.add_crystal_prism((dx * 8.6, 15.2 + dy * 8.6, 0.0), (dx, dy, 0.0), 4.6 if ci < 2 else 4.0, 1.65, M2 if ci % 2 == 0 else M3, 4 + ci, n_sides=4)
    # Calibrated compass needle hand across front face
    sc.sculpt_capsule((-5.2, 13.0, 3.8), (5.4, 17.6, 3.8), 1.0, 0.7, M2, 8)


def _build_eye_of_tempest_orb(sc: ItemSculptBuilder, _m: dict[str, int]) -> None:
    """Eye of the Tempest Astrolabe Orb: giant blazing cyan storm eye orbited by swirling hurricane vanes & spiral arms."""
    sc.add_faceted_gem((0.0, 15.6, 0.0), (5.4, 5.4, 5.4), M3, 1, n_sides=8)
    # Swirling tilted brass & silver cyclone gimbal rings
    sc.add_ring_torus((0.0, 15.6, 0.0), 8.8, 1.6, M2, 2, rot_mat=rot_x(24.0), n_seg=22, n_sides=8, relief=RELIEF_FLUTED_ARMOR)
    sc.add_ring_torus((0.0, 15.6, 0.0), 10.6, 1.15, M1, 3, rot_mat=rot_x(68.0) @ rot_z(-18.0), n_seg=22, n_sides=6)
    # 4 sweeping spiral hurricane vortex arms curving tangentially off the outer ring!
    for si in range(4):
        sa = si * math.tau / 4.0 + 0.35
        apts = [
            (math.cos(sa) * 8.6, 15.6 + math.sin(sa) * 8.6, 0.0),
            (math.cos(sa + 0.55) * 11.4, 15.6 + math.sin(sa + 0.55) * 11.4, 0.0),
            (math.cos(sa + 1.05) * 10.8, 15.6 + math.sin(sa + 1.05) * 10.8, 0.0),
        ]
        sc.add_spline_tube(apts, [1.85, 1.65, 0.85], [1.3, 1.15, 0.65], M2 if si % 2 == 0 else M1, 4 + si, n_rings=10, n_sides=6)
        sc.sculpt_ellipsoid((math.cos(sa + 1.05) * 10.8, 15.6 + math.sin(sa + 1.05) * 10.8, 0.0), (1.65, 1.65, 1.65), M3, 8)
    # Vertical skyship storm-meridian needle finial
    sc.add_crystal_prism((0.0, 23.6, 0.0), (0.0, 1.0, 0.0), 4.8, 1.85, M3, 9, n_sides=4)
    sc.sculpt_capsule((0.0, 6.8, 0.0), (0.0, 3.0, 0.0), 1.3, 0.9, M4, 10)


def _sculpt(
    archetype: str,
    mats: dict[int, str],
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
    """Build declarative sculpt spec with automatic Albedo-Emissive hue matching on slot M3."""
    core_mat = mats[3]
    if core_mat not in CORE_EMI_MAP:
        raise ValueError(f"M3 core palette '{core_mat}' is not in CORE_EMI_MAP!")
    cfg: dict[str, Any] = {
        "archetype": archetype,
        "params": params,
        "mats": mats,
        "emissive": {3: CORE_EMI_MAP[core_mat]},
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
        # 1. ENGINEER TURRETS (7) — Aether Skyship Sentries (dmg 92..118)
        # ======================================================================
        {
            "id": "turret_skyship_brass_flak",
            "name": "Pháo Phòng Không Đồng Thau Không Hạm",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 92,
            "range": 31.0,
            "proj_speed": 41.0,
            "knockback": 7.4,
            "cooldown": 0.45,
            "mana_cost": 18,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "92 Sát thương Tháp Pháo (18 Pháp Lực) — Cặp nòng phòng không đồng thau bọc khiên chắn mạn tàu tự động bắn đạn lôi quang chặn mọi đợt tập kích xa 31m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "brass", 2: "copper", 3: "cyan_core", 4: "oak_wood"},
                {},
                yaw=-24.0, tilt=4.0, pitch=14.0,
                build_fn=_build_skyship_brass_flak_turret,
            ),
        },
        {
            "id": "turret_wind_turbine_vortex",
            "name": "Tháp Tua-Bin Gió Lốc Aether",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 96,
            "range": 32.0,
            "proj_speed": 43.0,
            "knockback": 8.0,
            "cooldown": 0.44,
            "mana_cost": 19,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "96 Sát thương Tháp Pháo (19 Pháp Lực) — Lồng tua-bin bốn cánh quạt đồng nén luồng gió lốc siêu áp bắn xuyên đội hình địch xa 32m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "verdigris", 2: "brass", 3: "lime_core", 4: "dark_steel"},
                {},
                yaw=22.0, tilt=5.0, pitch=15.0,
                build_fn=_build_wind_turbine_vortex_turret,
            ),
        },
        {
            "id": "turret_cloud_harpoon_ballista",
            "name": "Nỏ Pháo Lao Móc Mây Trời",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 100,
            "range": 33.0,
            "proj_speed": 45.0,
            "knockback": 8.8,
            "cooldown": 0.43,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "100 Sát thương Tháp Pháo (20 Pháp Lực) — Cánh nỏ đồng thau tích cuộn tời cáp phóng mũi lao hổ phách giông bão xuyên thủng giáp địch tầm 33m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "bronze", 2: "gold", 3: "gold_core", 4: "mahogany"},
                {},
                yaw=-20.0, tilt=-4.0, pitch=16.0,
                build_fn=_build_cloud_harpoon_ballista_turret,
            ),
        },
        {
            "id": "turret_lightning_rod_pylon",
            "name": "Trụ Thu Lôi Đỉnh Cột Buồm",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 105,
            "range": 34.0,
            "proj_speed": 47.0,
            "knockback": 8.6,
            "cooldown": 0.42,
            "mana_cost": 21,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "105 Sát thương Tháp Pháo (21 Pháp Lực) — Đài canh cột buồm tám cạnh dựng tháp thu lôi đồng dẫn tia thiên lôi giáng thẳng xuống mục tiêu xa 34m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "copper", 2: "silver", 3: "cyan_core", 4: "oak_wood"},
                {},
                yaw=18.0, tilt=-6.0, pitch=15.0,
                build_fn=_build_lightning_rod_pylon_turret,
            ),
        },
        {
            "id": "turret_aether_propeller_gatling",
            "name": "Pháo Liên Thanh Cánh Quạt Aether",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 109,
            "range": 35.0,
            "proj_speed": 49.0,
            "knockback": 9.0,
            "cooldown": 0.41,
            "mana_cost": 22,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "109 Sát thương Tháp Pháo (22 Pháp Lực) — Cụm bốn nòng xoay làm mát bằng cánh quạt đỉnh xả mưa đạn hổ phách rực lửa băm nát kẻ địch tầm 35m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "chrono_navy", 2: "brass", 3: "flame_core", 4: "iron"},
                {},
                yaw=-26.0, tilt=6.0, pitch=14.0,
                build_fn=_build_aether_propeller_gatling_turret,
            ),
        },
        {
            "id": "turret_cyclone_mortar_battery",
            "name": "Pháo Cối Bão Xoáy Tầng Mây",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 114,
            "range": 35.5,
            "proj_speed": 39.0,
            "knockback": 10.6,
            "cooldown": 0.40,
            "mana_cost": 23,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "114 Sát thương Tháp Pháo (23 Pháp Lực) — Khẩu cối boong tàu gắn bình khí bão nén nã đạn cầu sấm tím nổ tung cả đội hình địch từ xa 35.5m.",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "starlight_blue", 2: "brass", 3: "void_core", 4: "mahogany"},
                {},
                yaw=20.0, tilt=7.0, pitch=16.0,
                build_fn=_build_cyclone_mortar_battery_turret,
            ),
        },
        {
            "id": "turret_zephyrus_broadside_cannon",
            "name": "Đại Pháo Mạn Tàu Bão Long Zephyrus",
            "kind": "engineer_turret",
            "weapon_class": "engineer",
            "damage": 118,
            "range": 37.0,
            "proj_speed": 52.0,
            "knockback": 11.0,
            "cooldown": 0.39,
            "mana_cost": 24,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "118 Sát thương Tháp Pháo (24 Pháp Lực) — Trọng pháo mạn không hạm mang đôi cánh bão long bằng vàng ròng nạp lõi cuồng phong hủy diệt tầm 37m!",
            "sculpt": _sculpt(
                "turret_kit",
                {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=-28.0, tilt=-5.0, pitch=17.0,
                build_fn=_build_zephyrus_broadside_turret,
            ),
        },

        # ======================================================================
        # 2. ENGINEER DRONES (6) — Mechanical Skyship Aerial Drones (dmg 88..112)
        # ======================================================================
        {
            "id": "drone_clockwork_albatross_glider",
            "name": "Phi Cơ Hải Âu Cơ Khí Dây Cót",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 88,
            "range": 30.0,
            "proj_speed": 41.0,
            "knockback": 6.6,
            "cooldown": 0.39,
            "mana_cost": 18,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "88 Sát thương Phi Cơ Hộ Vệ (18 Pháp Lực) — Tàu lượn hải âu khung đồng cánh buồm trắng chạy cánh quạt mũi gắn cặp pháo dưới cánh tuần tra xa 30m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "brass", 2: "copper", 3: "cyan_core", 4: "paladin_ivory"},
                {},
                yaw=-22.0, tilt=6.0, pitch=14.0,
                build_fn=_build_clockwork_albatross_drone,
            ),
        },
        {
            "id": "drone_brass_zephyr_biplane",
            "name": "Phi Cơ Hai Tầng Cánh Đồng Zephyr",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 93,
            "range": 31.0,
            "proj_speed": 43.0,
            "knockback": 7.0,
            "cooldown": 0.38,
            "mana_cost": 19,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "93 Sát thương Phi Cơ Hộ Vệ (19 Pháp Lực) — Máy bay hai tầng cánh bọc đồng thau với động cơ cánh quạt mũi và ụ pháo bụng cơ động bắn tỉa xa 31m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "copper", 2: "brass", 3: "gold_core", 4: "parchment"},
                {},
                yaw=20.0, tilt=-8.0, pitch=15.0,
                build_fn=_build_brass_zephyr_biplane_drone,
            ),
        },
        {
            "id": "drone_storm_balloon_scout",
            "name": "Phi Cơ Khinh Khí Cầu Trinh Sát Bão",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 97,
            "range": 32.0,
            "proj_speed": 44.0,
            "knockback": 7.4,
            "cooldown": 0.37,
            "mana_cost": 20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "97 Sát thương Phi Cơ Hộ Vệ (20 Pháp Lực) — Tiểu khinh khí cầu nẹp đai đồng treo khoang lái gắn đôi chân vịt mạn và pháo kính ngắm tầng mây xa 32m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "chiikawa_white"},
                {},
                yaw=-16.0, tilt=12.0, pitch=16.0,
                build_fn=_build_storm_balloon_scout_drone,
            ),
        },
        {
            "id": "drone_thunder_vane_swarmer",
            "name": "Phi Cơ Chóng Chóng Lôi Phong",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 102,
            "range": 33.0,
            "proj_speed": 46.0,
            "knockback": 7.8,
            "cooldown": 0.36,
            "mana_cost": 21,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "102 Sát thương Phi Cơ Hộ Vệ (21 Pháp Lực) — Bốn cánh quạt đo gió bằng đồng quay tít nâng khối cầu áp kế phóng tia sét hổ phách dày đặc tầm 33m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "bronze", 2: "solar_gold", 3: "flame_core", 4: "dark_steel"},
                {},
                yaw=26.0, tilt=-12.0, pitch=15.0,
                build_fn=_build_thunder_vane_swarmer_drone,
            ),
        },
        {
            "id": "drone_cloud_anchor_shield",
            "name": "Phi Cơ Khiên Mỏ Neo Tầng Mây",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 107,
            "range": 34.0,
            "proj_speed": 48.0,
            "knockback": 8.4,
            "cooldown": 0.35,
            "mana_cost": 22,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "107 Sát thương Phi Cơ Hộ Vệ (22 Pháp Lực) — Thân lục giác bọc đôi cánh khiên đồng chạy cặp cánh quạt đồng trục hộ tống và xả tia lục phong tầm 34m.",
            "sculpt": _sculpt(
                "drone_core",
                {1: "verdigris", 2: "silver", 3: "lime_core", 4: "iron"},
                {},
                yaw=-28.0, tilt=14.0, pitch=16.0,
                build_fn=_build_cloud_anchor_shield_drone,
            ),
        },
        {
            "id": "drone_tempest_dragonet_interceptor",
            "name": "Phi Cơ Tiểu Long Bão Tố Đánh Chặn",
            "kind": "engineer_drone",
            "weapon_class": "engineer",
            "damage": 112,
            "range": 36.0,
            "proj_speed": 50.0,
            "knockback": 9.0,
            "cooldown": 0.34,
            "mana_cost": 24,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "112 Sát thương Phi Cơ Hộ Vệ (24 Pháp Lực) — Tiểu long cơ khí trang bị đôi động cơ tua-bin phản lực dưới cánh cùng pháo hàm lôi tím truy kích trùm xa 36m!",
            "sculpt": _sculpt(
                "drone_core",
                {1: "chrono_navy", 2: "gold", 3: "void_core", 4: "dark_steel"},
                {},
                yaw=14.0, tilt=-16.0, pitch=17.0,
                build_fn=_build_tempest_dragonet_drone,
            ),
        },

        # ======================================================================
        # 3. ENGINEER RAILGUNS (7) — 292.0..414.0 DPS (Strict Cap <= 420)
        # ======================================================================
        {
            "id": "railgun_skyship_deck_harquebus",
            "name": "Súng Hỏa Mai Boong Tàu Không Hạm",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 77,
            "range": 31.0,
            "beam_range": 31.0,
            "proj_speed": 46.0,
            "knockback": 9.4,
            "cooldown": 0.50,
            "mana_cost": 16,
            "crit_bonus": 0.19,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "77 Sát thương Quang Điện (16 Pháp Lực · +19% Chí mạng) — Báng gỗ gụ gắn bầu áp kế và nòng loa đồng thau bắn luồng đạn hổ phách xuyên hàng địch xa 31m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "brass", 2: "copper", 3: "flame_core", 4: "mahogany"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_skyship_deck_harquebus,
            ),
        },
        {
            "id": "railgun_lightning_harpoon_gun",
            "name": "Súng Phóng Lao Thu Lôi Tầng Mây",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 82,
            "range": 32.0,
            "beam_range": 32.0,
            "proj_speed": 48.0,
            "knockback": 10.0,
            "cooldown": 0.50,
            "mana_cost": 17,
            "crit_bonus": 0.21,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "82 Sát thương Quang Điện (17 Pháp Lực · +21% Chí mạng) — Cuộn tời cáp đồng dưới nòng nạp mũi lao ngạnh sét phóng siêu thanh xuyên giáp dày xa 32m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "oak_wood"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0,
                build_fn=_build_lightning_harpoon_railgun,
            ),
        },
        {
            "id": "railgun_wind_turbine_accelerator",
            "name": "Súng Gia Tốc Tua-Bin Gió Đồng",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 87,
            "range": 33.0,
            "beam_range": 33.0,
            "proj_speed": 50.0,
            "knockback": 10.6,
            "cooldown": 0.50,
            "mana_cost": 18,
            "crit_bonus": 0.23,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "raised",
            "desc": "87 Sát thương Quang Điện (18 Pháp Lực · +23% Chí mạng) — Hộp tua-bin bốn cửa hút khí giữa nòng nén gió xoáy gia tốc tia xuyên phá thẳng tắp 33m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "verdigris", 2: "bronze", 3: "lime_core", 4: "dark_steel"},
                {},
                yaw=-14.0, tilt=-46.0, pitch=15.0,
                build_fn=_build_wind_turbine_railgun,
            ),
        },
        {
            "id": "railgun_horizon_spyglass_sniper",
            "name": "Súng Bắn Tỉa Viễn Vọng Chân Trời",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 93,
            "range": 35.0,
            "beam_range": 35.0,
            "proj_speed": 53.0,
            "knockback": 11.2,
            "cooldown": 0.50,
            "mana_cost": 19,
            "crit_bonus": 0.25,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "93 Sát thương Quang Điện (19 Pháp Lực · +25% Chí mạng) — Ống viễn vọng hoa tiêu bằng đồng gắn trên ray dài khóa chuẩn điểm yếu kẻ địch qua mây mù xa 35m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "silver", 2: "brass", 3: "cyan_core", 4: "mahogany"},
                {},
                yaw=24.0, tilt=-34.0, pitch=16.0,
                build_fn=_build_horizon_spyglass_sniper,
            ),
        },
        {
            "id": "railgun_barometer_pressure_lance",
            "name": "Thương Pháo Áp Kế Khí Quyển",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 98,
            "range": 36.0,
            "beam_range": 36.0,
            "proj_speed": 55.0,
            "knockback": 11.8,
            "cooldown": 0.50,
            "mana_cost": 21,
            "crit_bonus": 0.27,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "98 Sát thương Quang Điện (21 Pháp Lực · +27% Chí mạng) — Đôi bình áp suất hổ phách song song nén năng lượng đẩy mũi thương quang điện cắt xuyên giáp xa 36m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "copper", 2: "gold", 3: "gold_core", 4: "leather_dark"},
                {},
                yaw=-28.0, tilt=-38.0, pitch=15.0,
                build_fn=_build_barometer_pressure_lance,
            ),
        },
        {
            "id": "railgun_aether_propeller_gauss",
            "name": "Pháo Điện Từ Cánh Quạt Aether",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 103,
            "range": 37.0,
            "beam_range": 37.0,
            "proj_speed": 58.0,
            "knockback": 12.6,
            "cooldown": 0.50,
            "mana_cost": 22,
            "crit_bonus": 0.29,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "103 Sát thương Quang Điện (22 Pháp Lực · +29% Chí mạng) — Vòng stato bốn cánh quạt gần đầu nòng hội tụ trường điện từ bắn luồng sét tím hủy diệt tầm 37m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "starlight_blue", 2: "brass", 3: "void_core", 4: "obsidian"},
                {},
                yaw=14.0, tilt=-44.0, pitch=15.0,
                build_fn=_build_aether_propeller_gauss,
            ),
        },
        {
            "id": "railgun_zephyrus_tempest_cannon",
            "name": "Đại Pháo Bão Long Zephyrus",
            "kind": "engineer_railgun",
            "weapon_class": "engineer",
            "damage": 109,
            "range": 39.0,
            "beam_range": 39.0,
            "proj_speed": 61.0,
            "knockback": 13.6,
            "cooldown": 0.50,
            "mana_cost": 24,
            "crit_bonus": 0.32,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "109 Sát thương Quang Điện (24 Pháp Lực · +32% Chí mạng) — Đỉnh cao khí tài không hạm với đôi cánh bão long vàng ròng phóng chùm tia cuồng phong xuyên suốt 39m!",
            "sculpt": _sculpt(
                "railgun",
                {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=-18.0, tilt=-30.0, pitch=16.0,
                build_fn=_build_zephyrus_tempest_railgun,
            ),
        },

        # ======================================================================
        # 4. ENGINEER TESLA / STORM-ARC COILS (6) — 291.4..414.6 DPS (Cap <= 420)
        # ======================================================================
        {
            "id": "tesla_copper_lightning_rod",
            "name": "Súng Thu Lôi Dây Đồng Bão Tố",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 66,
            "range": 29.0,
            "proj_speed": 37.0,
            "knockback": 6.8,
            "cooldown": 0.35,
            "mana_cost": 15,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "66 Sát thương Hồ Quang (15 Pháp Lực · 2 Tia) — Trụ thu lôi ba tầng đĩa cách điện bằng đồng phóng đôi luồng sét xanh ziczac xuyên mục tiêu tầm 29m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "copper", 2: "brass", 3: "cyan_core", 4: "oak_wood"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_copper_lightning_rod_tesla,
            ),
        },
        {
            "id": "tesla_wind_vane_inductor",
            "name": "Máy Phóng Sét Chóng Chóng Gió",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 56,
            "range": 30.0,
            "proj_speed": 38.0,
            "knockback": 7.2,
            "cooldown": 0.36,
            "mana_cost": 16,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "56 Sát thương Hồ Quang (16 Pháp Lực · 3 Tia) — Bộ gáo đo gió bốn nhánh quay phát tĩnh điện xả ba tia chớp hổ phách cắt ngang chiến trường tầm 30m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "chrono_navy", 2: "brass", 3: "flame_core", 4: "leather_dark"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0,
                build_fn=_build_wind_vane_inductor_tesla,
            ),
        },
        {
            "id": "tesla_tempest_amber_capacitor",
            "name": "Cuộn Cao Thế Hổ Phách Giông Bão",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 61,
            "range": 31.0,
            "proj_speed": 39.0,
            "knockback": 7.6,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 3,
            "spread_deg": 14.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "61 Sát thương Hồ Quang (17 Pháp Lực · 3 Tia) — Đôi bình tụ hổ phách đặt trong khung đèn tàu tích điện phóng ba tia lôi vàng đốt cháy quân địch xa 31m.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "bronze", 2: "solar_gold", 3: "gold_core", 4: "mahogany"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=15.0,
                build_fn=_build_tempest_amber_capacitor_tesla,
            ),
        },
        {
            "id": "tesla_skyship_mast_coil",
            "name": "Pháo Hồ Quang Cột Buồm Không Hạm",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 59,
            "range": 32.0,
            "proj_speed": 41.0,
            "knockback": 8.0,
            "cooldown": 0.36,
            "mana_cost": 19,
            "proj_count": 4,
            "spread_deg": 15.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "59 Sát thương Hồ Quang (19 Pháp Lực · 4 Tia) — Cặp cột buồm đồng song song phóng cầu điện cao thế giật tung bốn luồng thiên lôi xuyên đội hình trùm!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "verdigris", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=22.0, tilt=-34.0, pitch=13.0,
                build_fn=_build_skyship_mast_coil_tesla,
            ),
        },
        {
            "id": "tesla_barometer_arc_fork",
            "name": "Máy Tạo Bão Áp Kế Lưỡng Cực",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 63,
            "range": 33.0,
            "proj_speed": 43.0,
            "knockback": 8.4,
            "cooldown": 0.36,
            "mana_cost": 20,
            "proj_count": 4,
            "spread_deg": 16.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "63 Sát thương Hồ Quang (20 Pháp Lực · 4 Tia) — Mặt đồng hồ áp kế khổng lồ nuôi đôi càng điện đồng giật lan bốn tia bão sét tím rực khắp bầu trời.",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "starlight_blue", 2: "gold", 3: "void_core", 4: "obsidian"},
                {},
                yaw=-14.0, tilt=-44.0, pitch=16.0,
                build_fn=_build_barometer_arc_fork_tesla,
            ),
        },
        {
            "id": "tesla_zephyrus_cyclone_dish",
            "name": "Chảo Sét Xoáy Bão Long Zephyrus",
            "kind": "engineer_tesla",
            "weapon_class": "engineer",
            "damage": 61,
            "range": 35.0,
            "proj_speed": 46.0,
            "knockback": 9.2,
            "cooldown": 0.41,
            "mana_cost": 22,
            "proj_count": 5,
            "spread_deg": 18.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "61 Sát thương Hồ Quang (22 Pháp Lực · 5 Tia) — Chảo gương đồng ba gai vây rồng hội tụ lõi giông bão xả năm tia sét lam chấn động toàn chiến trường!",
            "sculpt": _sculpt(
                "tesla_gun",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-28.0, tilt=-28.0, pitch=18.0,
                build_fn=_build_zephyrus_cyclone_dish_tesla,
            ),
        },

        # ======================================================================
        # 5. ENGINEER WRENCHES (6) — ALL 6 DISTINCT SILHOUETTES (287.5..414.8 DPS)
        # ======================================================================
        {
            "id": "wrench_skyship_rigging_spanner",
            "name": "Cờ Lê Dây Buồm Đồng Thau",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 92,
            "range": 4.3,
            "knockback": 9.4,
            "cooldown": 0.32,
            "mana_cost": 5,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "92 Sát thương Kỹ Sư (5 Pháp Lực) — Ngàm móc dây buồm uốn cong kèm mũi dùi đồng đánh bật kẻ địch và kích ép xung toàn bộ Tháp Pháo xung quanh.",
            "sculpt": _sculpt(
                "wrench",
                {1: "brass", 2: "copper", 3: "cyan_core", 4: "mahogany"},
                {},
                yaw=-20.0, tilt=-38.0, pitch=12.0,
                build_fn=_build_skyship_rigging_spanner,
            ),
        },
        {
            "id": "wrench_propeller_hub_wrench",
            "name": "Cờ Lê Khóa Trục Cánh Quạt",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 97,
            "range": 4.4,
            "knockback": 10.0,
            "cooldown": 0.31,
            "mana_cost": 6,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "tool",
            "desc": "97 Sát thương Kỹ Sư (6 Pháp Lực) — Khẩu lục giác ba cánh khí động siết trục chân vịt giúp tăng vọt tốc độ bắn của mọi Tháp Pháo trên boong.",
            "sculpt": _sculpt(
                "wrench",
                {1: "bronze", 2: "gold", 3: "flame_core", 4: "iron"},
                {},
                yaw=20.0, tilt=34.0, pitch=15.0,
                build_fn=_build_propeller_hub_wrench,
            ),
        },
        {
            "id": "wrench_barometer_caliper_ratchet",
            "name": "Cờ Lê Ngàm Áp Kế Khí Quyển",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 102,
            "range": 4.5,
            "knockback": 10.6,
            "cooldown": 0.30,
            "mana_cost": 7,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "102 Sát thương Kỹ Sư (7 Pháp Lực) — Thân thước cặp đồng gắn mặt áp kế bên hông cân chỉnh buồng khí và đẩy công suất hỏa lực Tháp Pháo lên tối đa.",
            "sculpt": _sculpt(
                "wrench",
                {1: "copper", 2: "brass", 3: "gold_core", 4: "dark_steel"},
                {},
                yaw=-30.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_barometer_caliper_wrench,
            ),
        },
        {
            "id": "wrench_aether_turbine_ratchet",
            "name": "Cờ Lê Bánh Cóc Tua-Bin Aether",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 106,
            "range": 4.6,
            "knockback": 11.2,
            "cooldown": 0.29,
            "mana_cost": 8,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "106 Sát thương Kỹ Sư (8 Pháp Lực) — Đầu bánh cóc bọc cánh tua-bin bốn khía xoay siêu tốc đập vỡ giáp địch và tiếp năng lượng ép xung trận địa pháo.",
            "sculpt": _sculpt(
                "wrench",
                {1: "chrono_navy", 2: "silver", 3: "void_core", 4: "abyssal_slate"},
                {},
                yaw=22.0, tilt=-34.0, pitch=15.0,
                build_fn=_build_aether_turbine_ratchet,
            ),
        },
        {
            "id": "wrench_cloud_anchor_hammer_wrench",
            "name": "Cờ Lê Búa Neo Không Hạm",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 109,
            "range": 4.8,
            "knockback": 11.8,
            "cooldown": 0.28,
            "mana_cost": 8,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "109 Sát thương Kỹ Sư (8 Pháp Lực) — Đầu kép kết hợp ngàm siết bulông và búa tán đinh đồng giáng đòn nặng nề đồng thời gia cố toàn bộ khí tài.",
            "sculpt": _sculpt(
                "wrench",
                {1: "verdigris", 2: "brass", 3: "lime_core", 4: "oak_wood"},
                {},
                yaw=-14.0, tilt=-44.0, pitch=17.0,
                build_fn=_build_cloud_anchor_hammer_wrench,
            ),
        },
        {
            "id": "wrench_zephyrus_storm_tuner",
            "name": "Cờ Lê Chỉnh Xung Bão Long Zephyrus",
            "kind": "engineer_wrench",
            "weapon_class": "engineer",
            "damage": 112,
            "range": 5.0,
            "knockback": 12.8,
            "cooldown": 0.27,
            "mana_cost": 9,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "112 Sát thương Kỹ Sư (9 Pháp Lực) — Đôi càng cộng hưởng cánh bão long ôm tinh thể thiên lôi đập choáng trùm và khuếch đại cực hạn toàn bộ Tháp Pháo!",
            "sculpt": _sculpt(
                "wrench",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=26.0, tilt=-28.0, pitch=16.0,
                build_fn=_build_zephyrus_storm_tuner_wrench,
            ),
        },

        # ======================================================================
        # 6. ENGINEER MINES (6) — ALL 6 BESPOKE, per_band_emi >= 45 (289.4..410.2 DPS)
        # ======================================================================
        {
            "id": "mine_brass_pressure_canister",
            "name": "Mìn Bình Khí Nén Đồng Thau",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 83,
            "range": 22.5,
            "proj_speed": 22.0,
            "knockback": 10.0,
            "cooldown": 0.47,
            "mana_cost": 14,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "83 Sát thương Mìn Nổ (14 Pháp Lực · 2 Quả) — Cặp bình khí áp suất đồng thau ba chân bùng nổ sóng xung kích lôi lam khi kẻ địch bước vào tầm kích hoạt.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "brass", 2: "copper", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=24.0, tilt=-8.0, pitch=14.0,
                build_fn=_build_brass_pressure_canister_mine,
            ),
        },
        {
            "id": "mine_sky_anchor_flak_buoy",
            "name": "Mìn Phao Không Chiến Mỏ Neo",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 89,
            "range": 23.0,
            "proj_speed": 22.8,
            "knockback": 10.6,
            "cooldown": 0.46,
            "mana_cost": 15,
            "proj_count": 2,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "heavy",
            "desc": "89 Sát thương Mìn Nổ (15 Pháp Lực · 2 Quả) — Đôi phao phòng không tám cạnh gắn bốn kíp nổ vuông tỏa sóng nổ hổ phách chặn đứng mọi đợt công kích.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "chrono_navy", 2: "brass", 3: "flame_core", 4: "iron"},
                {},
                yaw=-20.0, tilt=6.0, pitch=15.0,
                build_fn=_build_sky_anchor_flak_buoy_mine,
            ),
        },
        {
            "id": "mine_wind_turbine_shrapnel_pod",
            "name": "Mìn Cánh Quạt Tua-Bin Mảnh Vỡ",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 87,
            "range": 24.0,
            "proj_speed": 23.5,
            "knockback": 11.2,
            "cooldown": 0.50,
            "mana_cost": 16,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "heavy",
            "desc": "87 Sát thương Mìn Nổ (16 Pháp Lực · 3 Quả) — Bộ ba ổ tua-bin sáu cánh đồng xoay lơ lửng phát nổ văng lưỡi gió lục bảo cắt nát bầy quái xung quanh.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "verdigris", 2: "copper", 3: "lime_core", 4: "dark_steel"},
                {},
                yaw=18.0, tilt=10.0, pitch=18.0,
                build_fn=_build_wind_turbine_shrapnel_mine,
            ),
        },
        {
            "id": "mine_thunder_coil_charge",
            "name": "Mìn Cuộn Sét Cao Thế Tầng Mây",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 93,
            "range": 24.5,
            "proj_speed": 24.0,
            "knockback": 11.8,
            "cooldown": 0.50,
            "mana_cost": 18,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "heavy",
            "desc": "93 Sát thương Mìn Nổ (18 Pháp Lực · 3 Quả) — Ba ống tụ cao thế bọc khung đồng đặt ngang phóng vụ nổ điện tím làm tê liệt và tan rã giáp địch.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "starlight_blue", 2: "brass", 3: "void_core", 4: "obsidian"},
                {},
                yaw=-26.0, tilt=-6.0, pitch=16.0,
                build_fn=_build_thunder_coil_charge_mine,
            ),
        },
        {
            "id": "mine_barometer_prism_cube",
            "name": "Mìn Khối Lăng Kính Áp Kế",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 100,
            "range": 25.5,
            "proj_speed": 24.5,
            "knockback": 12.6,
            "cooldown": 0.50,
            "mana_cost": 19,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "100 Sát thương Mìn Nổ (19 Pháp Lực · 3 Quả) — Ba khối lập phương áp kế sáu mặt kính vàng treo trong vòng con quay kích nổ sóng nhiệt quang chói lòa.",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "bronze", 2: "solar_gold", 3: "gold_core", 4: "dark_steel"},
                {},
                yaw=-16.0, tilt=10.0, pitch=17.0,
                build_fn=_build_barometer_prism_cube_mine,
            ),
        },
        {
            "id": "mine_zephyrus_cyclone_core",
            "name": "Mìn Lõi Bão Xoáy Zephyrus",
            "kind": "engineer_mine",
            "weapon_class": "engineer",
            "damage": 103,
            "range": 26.5,
            "proj_speed": 25.5,
            "knockback": 13.6,
            "cooldown": 0.49,
            "mana_cost": 21,
            "proj_count": 3,
            "kin_mode": "lingering_mine",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "103 Sát thương Mìn Nổ (21 Pháp Lực · 3 Quả) — Bộ ba lõi bão ba cánh ổn định khí động nén cuồng phong Zephyrus kích nổ dây chuyền nghiền nát trùm!",
            "sculpt": _sculpt(
                "mine_bomb",
                {1: "chrono_navy", 2: "solar_gold", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=26.0, tilt=-8.0, pitch=18.0,
                build_fn=_build_zephyrus_cyclone_core_mine,
            ),
        },

        # ======================================================================
        # 7. ENGINEER DRILLS & PICKAXES (4) — power 315, 328, 342, 355 | 255..295 DPS (< Melee min 322.6!)
        # ======================================================================
        {
            "id": "drill_brass_propeller_auger",
            "name": "Mũi Khoan Xoắn Cánh Quạt Đồng",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 315,
            "mine_dps": 660.0,
            "damage": 51,
            "range": 4.2,
            "knockback": 7.6,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "Sức đào 315 (Tốc phá đá 660 mỗi giây) — Mũi khoan xoắn đồng thau gắn ba cánh tản gió xoay siêu tốc xuyên ngọt mọi vách đá mây và quặng cổ đại.",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "brass", 2: "copper", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0,
                build_fn=_build_brass_propeller_auger_drill,
            ),
        },
        {
            "id": "pickaxe_sky_anchor_breaker",
            "name": "Cúp Đập Quặng Mỏ Neo Không Hạm",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 328,
            "mine_dps": 710.0,
            "damage": 54,
            "range": 4.3,
            "knockback": 8.2,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "Sức đào 328 (Tốc phá đá 710 mỗi giây) — Đôi lưỡi mỏ neo không hạm rèn thép đồng khảm mạch hổ phách bổ vỡ tầng quặng siêu cứng chỉ trong chớp mắt.",
            "sculpt": _sculpt(
                "pickaxe",
                {1: "iron", 2: "brass", 3: "gold_core", 4: "oak_wood"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0,
                build_fn=_build_sky_anchor_breaker_pickaxe,
            ),
        },
        {
            "id": "drill_zephyr_twin_turbine",
            "name": "Máy Khoan Đôi Tua-Bin Gió Lốc",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 342,
            "mine_dps": 760.0,
            "damage": 56,
            "range": 4.5,
            "knockback": 8.6,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "Sức đào 342 (Tốc phá đá 760 mỗi giây) — Cặp nón tua-bin phản lực quay ngược chiều ôm mũi cắt lục phong nghiền vụn mọi tầng khoáng thạch kiên cố nhất!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "verdigris", 2: "silver", 3: "lime_core", 4: "chrono_navy"},
                {},
                yaw=-12.0, tilt=-46.0, pitch=14.0,
                build_fn=_build_zephyr_twin_turbine_drill,
            ),
        },
        {
            "id": "drill_tempest_prism_cutter",
            "name": "Mũi Cắt Lăng Kính Bão Tố",
            "kind": "pickaxe",
            "weapon_class": "engineer",
            "power": 355,
            "mine_dps": 815.0,
            "damage": 59,
            "range": 4.7,
            "knockback": 9.0,
            "cooldown": 0.20,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "Sức đào 355 (Tốc phá đá 815 mỗi giây) — Ba vòng hội tụ áp kế đồng vàng dẫn chùm lăng kính giông bão cắt đứt mọi bức tường thành kiên cố tức thì!",
            "sculpt": _sculpt(
                "drill_tool",
                {1: "paladin_ivory", 2: "solar_gold", 3: "void_core", 4: "starlight_blue"},
                {},
                yaw=24.0, tilt=-32.0, pitch=16.0,
                build_fn=_build_tempest_prism_cutter_drill,
            ),
        },

        # ======================================================================
        # 8. MELEE WAVE (4) — Skyship Cutlass, Greatswords & Halberd (322.6..413.9 DPS >= 320!)
        # ======================================================================
        {
            "id": "sword_skyship_corsair_cutlass",
            "name": "Đoản Đao Hải Tặc Không Hạm",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 58,
            "range": 4.3,
            "proj_speed": 36.0,
            "knockback": 9.2,
            "cooldown": 0.31,
            "proj_count": 1,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "58 Sát thương Cận Chiến — Chuôi giỏ đồng thau che kín nắm tay cùng lưỡi đao cong sắc lẹm chém chớp nhoáng phóng tia cuồng phong ziczac cắt gió.",
            "sculpt": _sculpt(
                "sword",
                {1: "silver", 2: "brass", 3: "cyan_core", 4: "leather_warm"},
                {},
                yaw=-22.0, tilt=-36.0, pitch=13.0, icon_fill=27.0,
                build_fn=_build_skyship_corsair_cutlass,
            ),
        },
        {
            "id": "sword_gale_turbine_greatsword",
            "name": "Trọng Kiếm Tua-Bin Cuồng Phong",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 55,
            "range": 4.6,
            "proj_speed": 34.0,
            "knockback": 11.8,
            "cooldown": 0.37,
            "proj_count": 2,
            "spread_deg": 13.0,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "55 Sát thương Cận Chiến (2 Sóng Kiếm) — Đôi ổ tua-bin đồng nạp gió đặt ngay chắn kiếm đẩy hai làn sóng kiếm hổ phách quét sạch hàng quân địch.",
            "sculpt": _sculpt(
                "sword",
                {1: "chrono_navy", 2: "brass", 3: "gold_core", 4: "mahogany"},
                {},
                yaw=16.0, tilt=-34.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_gale_turbine_greatsword,
            ),
        },
        {
            "id": "halberd_storm_sail_glaive",
            "name": "Chiến Kích Cánh Buồm Giông Bão",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 58,
            "range": 4.8,
            "proj_speed": 37.0,
            "knockback": 12.4,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 11.0,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "58 Sát thương Cận Chiến (2 Tia Kiếm) — Cán cột buồm lắp lưỡi rìu bán nguyệt và mũi thương sét bổ xuống phóng cặp luồng kiếm khí xuyên giáp cực mạnh!",
            "sculpt": _sculpt(
                "sword",
                {1: "dark_steel", 2: "copper", 3: "cyan_core", 4: "oak_wood"},
                {},
                yaw=-12.0, tilt=-44.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_storm_sail_halberd,
            ),
        },
        {
            "id": "sword_zephyrus_tempest_blade",
            "name": "Thần Kiếm Lôi Long Zephyrus",
            "kind": "melee_wave",
            "weapon_class": "melee",
            "damage": 61,
            "range": 5.0,
            "proj_speed": 39.0,
            "knockback": 13.2,
            "cooldown": 0.36,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "61 Sát thương Cận Chiến (2 Sóng Bão Long) — Đại kiếm bạch kim chạm đôi cánh bão long vàng ròng phóng cặp sóng cuồng phong xé toạc hộ giáp trùm!",
            "sculpt": _sculpt(
                "sword",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=24.0, tilt=-30.0, pitch=15.0, icon_fill=26.8,
                build_fn=_build_zephyrus_tempest_blade,
            ),
        },

        # ======================================================================
        # 9. RANGER (4) — Skysail Longbow, Harpoon Arbalest, Carbine & Compound (293.8..412.5 DPS)
        # ======================================================================
        {
            "id": "bow_skysail_gale_longbow",
            "name": "Trường Cung Cánh Buồm Gió Bão",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 60,
            "range": 29.0,
            "proj_speed": 40.0,
            "knockback": 7.0,
            "cooldown": 0.32,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.19,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "60 Sát thương Xạ Thủ (2 Mũi Tên · +19% Chí mạng) — Thân cung gỗ sồi nẹp vây buồm trắng giương dây lôi quang bắn đôi mũi tên xuyên gió xa 29m.",
            "sculpt": _sculpt(
                "bow",
                {1: "oak_wood", 2: "brass", 3: "cyan_core", 4: "paladin_ivory"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=13.0, icon_fill=27.0,
                build_fn=_build_skysail_gale_longbow,
            ),
        },
        {
            "id": "crossbow_cloud_harpoon_arbalest",
            "name": "Nỏ Lao Móc Mây Đồng Thau",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 63,
            "range": 30.5,
            "proj_speed": 43.0,
            "knockback": 7.8,
            "cooldown": 0.30,
            "proj_count": 2,
            "spread_deg": 7.0,
            "crit_bonus": 0.22,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "63 Sát thương Xạ Thủ (2 Mũi Lao · +22% Chí mạng) — Hai tầng cánh nỏ đồng gắn trống tời cáp phóng cặp mũi lao hổ phách gia tốc cực mạnh tầm 30.5m.",
            "sculpt": _sculpt(
                "crossbow",
                {1: "bronze", 2: "brass", 3: "gold_core", 4: "mahogany"},
                {},
                yaw=18.0, tilt=-42.0, pitch=15.0, icon_fill=26.6,
                build_fn=_build_cloud_harpoon_arbalest,
            ),
        },
        {
            "id": "rifle_barometer_wind_carbine",
            "name": "Súng Trường Áp Kế Cuồng Phong",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 52,
            "range": 32.5,
            "proj_speed": 46.0,
            "knockback": 8.0,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.25,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "raised",
            "desc": "52 Sát thương Xạ Thủ (3 Phát · +25% Chí mạng) — Súng trường hoa tiêu gắn đồng hồ áp kế và ống ngắm đồng nã loạt ba viên đạn lốc xoáy tầm 32.5m.",
            "sculpt": _sculpt(
                "railgun",
                {1: "copper", 2: "brass", 3: "flame_core", 4: "mahogany"},
                {},
                yaw=-16.0, tilt=-44.0, pitch=15.0,
                build_fn=_build_barometer_wind_carbine,
            ),
        },
        {
            "id": "bow_zephyrus_lightning_compound",
            "name": "Cung Ròng Rọc Lôi Long Zephyrus",
            "kind": "ranger",
            "weapon_class": "ranger",
            "damage": 56,
            "range": 35.0,
            "proj_speed": 50.0,
            "knockback": 8.6,
            "cooldown": 0.32,
            "proj_count": 3,
            "spread_deg": 8.0,
            "crit_bonus": 0.29,
            "kin_mode": "accel_lance",
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "56 Sát thương Xạ Thủ (3 Mũi Tên · +29% Chí mạng) — Cung trợ lực ròng rọc vàng ròng tăng gấp bội lực kéo phóng loạt ba mũi tên lôi tím xuyên trùm xa 35m!",
            "sculpt": _sculpt(
                "bow",
                {1: "chrono_navy", 2: "solar_gold", 3: "void_core", 4: "dark_steel"},
                {},
                yaw=24.0, tilt=-32.0, pitch=15.0, icon_fill=27.0,
                build_fn=_build_zephyrus_compound_bow,
            ),
        },

        # ======================================================================
        # 10. MAGE (3) — Cyclone Codex & Storm-Rod Staves (300.0..408.3 DPS)
        # ======================================================================
        {
            "id": "tome_cyclone_navigation_codex",
            "name": "Hải Đồ Thư Cuồng Phong Tầng Mây",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 61,
            "range": 28.0,
            "proj_speed": 33.0,
            "knockback": 7.2,
            "cooldown": 0.32,
            "mana_cost": 16,
            "proj_count": 2,
            "spread_deg": 12.0,
            "kin_mode": "homing",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "61 Sát thương Phép (16 Pháp Lực · 2 Cầu Truy Kích) — Cuốn hải đồ bầu trời nẹp khóa la bàn tám hướng phóng đôi cầu bão xanh truy đuổi chuẩn xác mục tiêu.",
            "sculpt": _sculpt(
                "tome",
                {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "parchment"},
                {},
                yaw=-20.0, tilt=6.0, pitch=14.0,
                build_fn=_build_cyclone_navigation_codex,
            ),
        },
        {
            "id": "staff_weathervane_storm_rod",
            "name": "Trượng Chóng Chóng Gọi Sấm",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 56,
            "range": 30.0,
            "proj_speed": 36.0,
            "knockback": 7.6,
            "cooldown": 0.36,
            "mana_cost": 18,
            "proj_count": 3,
            "spread_deg": 13.0,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "raised",
            "desc": "56 Sát thương Phép (18 Pháp Lực · 3 Tia) — Đầu gậy gắn mũi tên đo hướng gió ôm lõi hổ phách giông bão gọi ba luồng sấm vàng ziczac giáng xuống địch.",
            "sculpt": _sculpt(
                "staff",
                {1: "copper", 2: "brass", 3: "gold_core", 4: "oak_wood"},
                {},
                yaw=18.0, tilt=-32.0, pitch=14.0, icon_fill=26.8,
                build_fn=_build_weathervane_storm_rod,
            ),
        },
        {
            "id": "staff_zephyrus_tempest_scepter",
            "name": "Quyền Trượng Bão Long Zephyrus",
            "kind": "mage",
            "weapon_class": "mage",
            "damage": 63,
            "range": 32.0,
            "proj_speed": 39.0,
            "knockback": 8.4,
            "cooldown": 0.36,
            "mana_cost": 21,
            "proj_count": 3,
            "spread_deg": 11.0,
            "kin_mode": "sine_slither",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "raised",
            "desc": "63 Sát thương Phép (21 Pháp Lực · 3 Tia) — Đôi cánh vàng bão long ôm tinh thể cuồng phong xả ba luồng hào quang thiên lôi xé toạc hộ giáp trùm!",
            "sculpt": _sculpt(
                "staff",
                {1: "paladin_ivory", 2: "solar_gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=-24.0, tilt=-32.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_zephyrus_tempest_scepter,
            ),
        },

        # ======================================================================
        # 11. SUMMONER (3) — 2x Lightning-Chain Whips + 1x Storm-Wasp Staff (334.4..413.3 DPS)
        # ======================================================================
        {
            "id": "whip_thunder_copper_chain",
            "name": "Roi Dây Đồng Dẫn Sét Không Hạm",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 62,
            "range": 6.1,
            "proj_speed": 35.0,
            "knockback": 7.6,
            "cooldown": 0.32,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "62 Sát thương Triệu Hồi — Quất dây cáp đồng bện điện khắc Ấn Tập Trung tăng hai mươi phần trăm sát thương toàn bộ bầy triệu hồi trong năm giây.",
            "sculpt": _sculpt(
                "whip",
                {1: "copper", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=-24.0, tilt=-28.0, pitch=14.0, icon_fill=26.4,
                build_fn=_build_thunder_copper_chain_whip,
            ),
        },
        {
            "id": "whip_zephyr_gale_lash",
            "name": "Song Roi Lôi Xích Cuồng Phong",
            "kind": "summoner_whip",
            "weapon_class": "summoner",
            "damage": 72,
            "range": 6.5,
            "proj_speed": 38.0,
            "knockback": 8.4,
            "cooldown": 0.30,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "72 Sát thương Triệu Hồi — Chuôi gió xoáy tách đôi dây xích sấm hổ phách quất rộng 6.5m, chỉ huy bầy ong sấm cùng Phi Cơ tập kích dồn dập!",
            "sculpt": _sculpt(
                "whip",
                {1: "chrono_navy", 2: "solar_gold", 3: "gold_core", 4: "bronze"},
                {},
                yaw=26.0, tilt=26.0, pitch=15.0, icon_fill=26.4,
                build_fn=_build_zephyr_gale_dual_whip,
            ),
        },
        {
            "id": "staff_storm_wasp_cloud_drake",
            "name": "Gậy Triệu Hồi Ong Sấm Tầng Mây",
            "kind": "summoner_bee",
            "weapon_class": "summoner",
            "damage": 86,
            "range": 29.0,
            "proj_speed": 38.0,
            "knockback": 7.0,
            "cooldown": 0.21,
            "mana_cost": 19,
            "max_summons": 6,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "raised",
            "desc": "86 Sát thương Triệu Hồi (19 Pháp Lực · Tối đa 6 Sinh Vật) — Triệu hồi bầy ong sấm và tiểu long mây cơ khí cánh đồng lao tới bám đuổi cắn xé mục tiêu!",
            "sculpt": _sculpt(
                "staff",
                {1: "brass", 2: "gold", 3: "void_core", 4: "chrono_navy"},
                {},
                yaw=-26.0, tilt=-38.0, pitch=16.0, icon_fill=27.0,
                build_fn=_build_storm_wasp_cloud_drake_staff,
            ),
        },

        # ======================================================================
        # 12. ROGUE / ASSASSIN (3) — Gale-Fan Stiletto, Propeller Chakram & Talons (303.7..407.1 DPS)
        # ======================================================================
        {
            "id": "dagger_gale_fan_stiletto",
            "name": "Đoản Đao Cánh Quạt Gió Xé Mây",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 57,
            "range": 26.0,
            "proj_speed": 41.0,
            "knockback": 6.6,
            "cooldown": 0.27,
            "proj_count": 2,
            "spread_deg": 8.0,
            "crit_bonus": 0.23,
            "kin_mode": "straight",
            "glow": CORE_GLOW_MAP["lime_core"],
            "held_style": "tool",
            "desc": "57 Sát thương Sát Thủ (2 Phi Đao · +23% Chí mạng) — Cặp đoản đao chắn quạt gió khí động phóng cực nhanh, kích hoạt Đòn Ẩn Thân nhân đôi sát thương.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "silver", 2: "verdigris", 3: "lime_core", 4: "dark_steel"},
                {},
                yaw=-22.0, tilt=-38.0, pitch=12.0, icon_fill=26.6,
                build_fn=_build_gale_fan_stiletto,
            ),
        },
        {
            "id": "chakram_aether_propeller_disc",
            "name": "Luân Đao Cánh Quạt Aether",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 65,
            "range": 28.0,
            "proj_speed": 39.0,
            "knockback": 7.8,
            "cooldown": 0.26,
            "proj_count": 2,
            "spread_deg": 11.0,
            "crit_bonus": 0.27,
            "kin_mode": "boomerang",
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "65 Sát thương Sát Thủ (2 Luân Đao · +27% Chí mạng) — Bốn lưỡi cánh quạt đồng xoay lướt theo luồng gió bay vòng quay về tay cắt xuyên đội hình hai lượt.",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "chrono_navy", 2: "brass", 3: "cyan_core", 4: "silver"},
                {},
                yaw=-16.0, tilt=8.0, pitch=16.0,
                build_fn=_build_aether_propeller_chakram,
            ),
        },
        {
            "id": "dagger_zephyr_twin_talons",
            "name": "Song Trảo Cánh Gió Zephyrus",
            "kind": "rogue",
            "weapon_class": "rogue",
            "damage": 62,
            "range": 29.0,
            "proj_speed": 45.0,
            "knockback": 7.4,
            "cooldown": 0.28,
            "proj_count": 3,
            "spread_deg": 9.0,
            "crit_bonus": 0.31,
            "kin_mode": "zigzag_bolt",
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "62 Sát thương Sát Thủ (3 Phi Đao · +31% Chí mạng) — Bộ trảo ba ngạnh bão long bọc vàng ròng khảm tinh thể hổ phách phóng ziczac đánh úp chí mạng!",
            "sculpt": _sculpt(
                "dagger_chakram",
                {1: "starlight_blue", 2: "solar_gold", 3: "gold_core", 4: "obsidian"},
                {},
                yaw=22.0, tilt=-44.0, pitch=14.0, icon_fill=26.6,
                build_fn=_build_zephyr_twin_talons,
            ),
        },

        # ======================================================================
        # 13. PALADIN (3) — Sky-Anchor Maul, Tempest Lance & Thunder-Bell Maul (300.0..411.1 DPS)
        # ======================================================================
        {
            "id": "hammer_skyship_anchor_maul",
            "name": "Chiến Chùy Mỏ Neo Không Hạm",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 64,
            "range": 23.0,
            "proj_speed": 32.0,
            "knockback": 13.0,
            "cooldown": 0.38,
            "mana_cost": 14,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "64 Sát thương Thánh Kỵ Sĩ (14 Pháp Lực) — Đầu búa mỏ neo không hạm rèn thép đồng giáng sấm mở Vòng Thánh Địa hồi sinh lực và phóng tia lôi lam.",
            "sculpt": _sculpt(
                "hammer",
                {1: "iron", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=-20.0, tilt=-36.0, pitch=12.0,
                build_fn=_build_skyship_anchor_maul,
            ),
        },
        {
            "id": "lance_tempest_sky_joust",
            "name": "Thánh Thương Xung Phong Bão Tố",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 74,
            "range": 5.6,
            "proj_speed": 36.0,
            "knockback": 13.8,
            "cooldown": 0.37,
            "mana_cost": 16,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "tool",
            "desc": "74 Sát thương Thánh Kỵ Sĩ (16 Pháp Lực) — Ngọn thương kỵ sĩ bầu trời lắp chắn gió hình phễu đồng vàng đâm xung kích đẩy lùi địch và trải Thánh Địa hộ mệnh.",
            "sculpt": _sculpt(
                "lance",
                {1: "paladin_ivory", 2: "gold", 3: "gold_core", 4: "mahogany"},
                {},
                yaw=18.0, tilt=-42.0, pitch=14.0, icon_fill=27.0,
                build_fn=_build_tempest_sky_joust_lance,
            ),
        },
        {
            "id": "hammer_zephyrus_thunder_bell",
            "name": "Đại Chùy Sấm Trời Zephyrus",
            "kind": "paladin",
            "weapon_class": "paladin",
            "damage": 83,
            "range": 25.0,
            "proj_speed": 36.0,
            "knockback": 14.8,
            "cooldown": 0.36,
            "mana_cost": 18,
            "glow": CORE_GLOW_MAP["flame_core"],
            "held_style": "tool",
            "desc": "83 Sát thương Thánh Kỵ Sĩ (18 Pháp Lực) — Đại chùy hai đầu loa tua-bin vàng ròng khảm lõi hổ phách giáng đòn phán quyết sấm sét và mở Thánh Địa bất diệt!",
            "sculpt": _sculpt(
                "hammer",
                {1: "paladin_ivory", 2: "solar_gold", 3: "flame_core", 4: "chrono_navy"},
                {},
                yaw=-28.0, tilt=-40.0, pitch=16.0,
                build_fn=_build_zephyrus_thunder_bell_maul,
            ),
        },

        # ======================================================================
        # 14. BARD (2) — Brass Accordion & Storm-Pipe Panflute (340.0..408.3 DPS — NO curved war-horn!)
        # ======================================================================
        {
            "id": "lute_brass_accordion_chord",
            "name": "Đàn Phong Cầm Xếp Gió Không Hạm",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 65,
            "range": 27.0,
            "proj_speed": 32.0,
            "knockback": 7.0,
            "cooldown": 0.30,
            "mana_cost": 14,
            "proj_count": 2,
            "spread_deg": 11.0,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "65 Sát thương Nhạc Sư (14 Pháp Lực · 2 Nốt) — Đàn xếp hộp đồng thau nén gió qua nếp gấp da tấu hành khúc không hạm phóng sóng âm xuyên giáp cổ vũ toàn đội.",
            "sculpt": _sculpt(
                "instrument",
                {1: "brass", 2: "paladin_ivory", 3: "gold_core", 4: "leather_warm"},
                {},
                yaw=-20.0, tilt=-10.0, pitch=14.0,
                build_fn=_build_brass_accordion_lute,
            ),
        },
        {
            "id": "flute_storm_pipe_panflute",
            "name": "Tiêu Ống Khí Bão Tố Tầng Mây",
            "kind": "bard",
            "weapon_class": "bard",
            "damage": 63,
            "range": 29.0,
            "proj_speed": 35.0,
            "knockback": 7.8,
            "cooldown": 0.36,
            "mana_cost": 17,
            "proj_count": 3,
            "spread_deg": 13.0,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "63 Sát thương Nhạc Sư (17 Pháp Lực · 3 Nốt) — Bảy ống khí đồng vàng ghép bậc thanh thổi vang bản giao hưởng bão tố tiếp sức đồng đội và xé nát giáp trùm!",
            "sculpt": _sculpt(
                "instrument",
                {1: "copper", 2: "gold", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=18.0, tilt=8.0, pitch=12.0,
                build_fn=_build_storm_pipe_panflute,
            ),
        },

        # ======================================================================
        # 15. ALCHEMIST (2) — Pressurized Cloud-Flask & Thunder-Bottle Bomb (329.0..414.7 DPS)
        # ======================================================================
        {
            "id": "flask_pressurized_cloud_bomb",
            "name": "Bình Mây Nén Áp Suất Cao",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 65,
            "range": 25.0,
            "proj_speed": 28.0,
            "knockback": 8.4,
            "cooldown": 0.31,
            "proj_count": 2,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "65 Sát thương Giả Kim (2 Bình) — Bình thủy tinh tròn bọc đai áp kế đồng chứa mây giông hóa lỏng nảy bật hai lần giải phóng bão sét ăn mòn giáp địch.",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "brass", 2: "copper", 3: "cyan_core", 4: "glass_ice"},
                {},
                yaw=-18.0, tilt=6.0, pitch=14.0,
                build_fn=_build_pressurized_cloud_flask,
            ),
        },
        {
            "id": "bomb_thunder_bottle_grenade",
            "name": "Lựu Đạn Chai Sấm Tầng Mây",
            "kind": "alchemist",
            "weapon_class": "alchemist",
            "damage": 69,
            "range": 26.0,
            "proj_speed": 29.5,
            "knockback": 9.2,
            "cooldown": 0.34,
            "proj_count": 3,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "69 Sát thương Giả Kim (3 Bình) — Bộ ba chai sấm hình thoi gân đồng gắn ngòi cuộn điện phát nổ dây chuyền giật tung đội hình trùm trên tầng mây!",
            "sculpt": _sculpt(
                "flask_weapon",
                {1: "copper", 2: "solar_gold", 3: "gold_core", 4: "glass_ice"},
                {},
                yaw=22.0, tilt=-8.0, pitch=16.0,
                build_fn=_build_thunder_bottle_grenade,
            ),
        },

        # ======================================================================
        # 16. REAPER (2) — Cyclone-Wing Scythes (338.9..411.4 DPS)
        # ======================================================================
        {
            "id": "scythe_cyclone_wing_reaper",
            "name": "Lưỡi Hái Cánh Lốc Xoáy Mây",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 68,
            "range": 5.1,
            "proj_speed": 32.0,
            "knockback": 10.4,
            "cooldown": 0.36,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "tool",
            "desc": "68 Sát thương Tử Thần — Lưỡi liềm cánh lái tàu bầu trời gắn cổ tua-bin đồng quét tròn xung quanh và phóng vòng gió lốc lam xoay hồi về tay.",
            "sculpt": _sculpt(
                "scythe",
                {1: "chrono_teal", 2: "brass", 3: "cyan_core", 4: "dark_steel"},
                {},
                yaw=-22.0, tilt=-30.0, pitch=13.0, icon_fill=27.2,
                build_fn=_build_cyclone_wing_scythe,
            ),
        },
        {
            "id": "scythe_zephyrus_storm_pinion",
            "name": "Song Liêm Vũ Bão Zephyrus",
            "kind": "reaper",
            "weapon_class": "reaper",
            "damage": 80,
            "range": 5.3,
            "proj_speed": 35.0,
            "knockback": 11.6,
            "cooldown": 0.35,
            "glow": CORE_GLOW_MAP["void_core"],
            "held_style": "tool",
            "desc": "80 Sát thương Tử Thần — Đại liêm hai tầng cánh bão long viền vàng ròng khảm lôi thạch tím gặt bão tố và phóng cặp lưỡi hái hồi chuyển hủy diệt!",
            "sculpt": _sculpt(
                "scythe",
                {1: "starlight_blue", 2: "solar_gold", 3: "void_core", 4: "paladin_ivory"},
                {},
                yaw=24.0, tilt=24.0, pitch=16.0, icon_fill=26.6,
                build_fn=_build_zephyrus_storm_pinion_scythe,
            ),
        },

        # ======================================================================
        # 17. CHRONOMANCER (2) — Floating Barometer-Compass & Eye-of-Tempest Orbs (335.5..414.7 DPS)
        # (ONLY Part A uses floating celestial orb weapons!)
        # ======================================================================
        {
            "id": "orb_barometer_sky_compass",
            "name": "Thiên Cầu La Bàn Áp Kế Bầu Trời",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 68,
            "range": 28.0,
            "proj_speed": 34.0,
            "knockback": 7.8,
            "cooldown": 0.31,
            "mana_cost": 16,
            "proj_count": 2,
            "spread_deg": 10.0,
            "glow": CORE_GLOW_MAP["gold_core"],
            "held_style": "heavy",
            "desc": "68 Sát thương Thời Không (16 Pháp Lực · 2 Tia Truy Kích) — La bàn áp kế xoay lơ lửng giữa hai vòng đồng làm chậm kẻ địch ba giây và hồi nhanh kỹ năng Lướt.",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "bronze", 2: "solar_gold", 3: "gold_core", 4: "chrono_navy"},
                {},
                yaw=-20.0, tilt=4.0, pitch=14.0,
                build_fn=_build_barometer_sky_compass_orb,
            ),
        },
        {
            "id": "orb_eye_of_tempest_astrolabe",
            "name": "Quả Cầu Mắt Bão Tinh Bàn Zephyrus",
            "kind": "chronomancer",
            "weapon_class": "chronomancer",
            "damage": 73,
            "range": 30.0,
            "proj_speed": 37.0,
            "knockback": 8.8,
            "cooldown": 0.34,
            "mana_cost": 19,
            "proj_count": 3,
            "spread_deg": 12.0,
            "glow": CORE_GLOW_MAP["cyan_core"],
            "held_style": "heavy",
            "desc": "73 Sát thương Thời Không (19 Pháp Lực · 3 Tia Truy Kích) — Mắt bão xoáy trong tinh bàn bốn cánh gió đóng băng luồng thời gian và phóng ba tia lôi lam truy sát trùm!",
            "sculpt": _sculpt(
                "chrono_orb",
                {1: "silver", 2: "brass", 3: "cyan_core", 4: "chrono_navy"},
                {},
                yaw=24.0, tilt=-10.0, pitch=17.0,
                build_fn=_build_eye_of_tempest_orb,
            ),
        },
    ]

    # ==========================================================================
    # 70 UNIQUE CRAFTING RECIPES
    # Every recipe uses 4 ingredients: 3 of the 8 B09_SHARED_MATS + 1 distinct
    # purely base-craftable non-boss-locked modifier verified in gamedata_compiled.json!
    # Guarantees 70/70 unique (station, frozenset(ing.keys())) and ZERO collisions
    # against all 1,599 existing recipes!
    # ==========================================================================
    recipes: list[dict[str, Any]] = [
        # 1. Engineer Turrets (7)
        _rec("turret_skyship_brass_flak", {"mat_skyship_brass_ingot": 7, "mat_zephyr_wind_turbine": 4, "mat_sky_barometer_coil": 3, "mat_blueprint_turret": 1}),
        _rec("turret_wind_turbine_vortex", {"mat_skyship_brass_ingot": 8, "mat_zephyr_wind_turbine": 5, "mat_aether_propeller_hub": 4, "mat_turbine_blade": 4}),
        _rec("turret_cloud_harpoon_ballista", {"mat_skyship_brass_ingot": 8, "mat_thunder_copper_cable": 5, "mat_tempest_amber_crystal": 4, "mat_flywheel_disc": 3}, "station_furnace"),
        _rec("turret_lightning_rod_pylon", {"mat_thunder_copper_cable": 6, "mat_sky_barometer_coil": 5, "mat_skyship_brass_ingot": 8, "mat_tesla_transformer": 3}),
        _rec("turret_aether_propeller_gatling", {"mat_aether_propeller_hub": 6, "mat_zephyr_wind_turbine": 5, "mat_tempest_amber_crystal": 5, "mat_aether_coil_bus": 3}, "station_altar"),
        _rec("turret_cyclone_mortar_battery", {"mat_skyship_brass_ingot": 10, "mat_sky_barometer_coil": 6, "mat_storm_cloud_silk": 5, "mat_steam_core": 3}, "station_altar"),
        _rec("turret_zephyrus_broadside_cannon", {"mat_skyship_brass_ingot": 12, "mat_zephyr_wind_turbine": 6, "mat_horizon_glass_optic": 6, "mat_superconductor_ring": 3}, "station_altar"),

        # 2. Engineer Drones (6)
        _rec("drone_clockwork_albatross_glider", {"mat_skyship_brass_ingot": 6, "mat_storm_cloud_silk": 5, "mat_aether_propeller_hub": 3, "mat_blueprint_automaton": 1}),
        _rec("drone_brass_zephyr_biplane", {"mat_skyship_brass_ingot": 7, "mat_storm_cloud_silk": 5, "mat_zephyr_wind_turbine": 4, "mat_servo_motor": 3}),
        _rec("drone_storm_balloon_scout", {"mat_storm_cloud_silk": 6, "mat_horizon_glass_optic": 4, "mat_sky_barometer_coil": 4, "mat_pressure_gauge": 3}, "station_furnace"),
        _rec("drone_thunder_vane_swarmer", {"mat_zephyr_wind_turbine": 6, "mat_thunder_copper_cable": 4, "mat_tempest_amber_crystal": 4, "mat_polar_stabilizer": 3}, "station_altar"),
        _rec("drone_cloud_anchor_shield", {"mat_skyship_brass_ingot": 9, "mat_aether_propeller_hub": 5, "mat_sky_barometer_coil": 5, "mat_nautilus_servo": 3}, "station_altar"),
        _rec("drone_tempest_dragonet_interceptor", {"mat_zephyr_wind_turbine": 6, "mat_aether_propeller_hub": 6, "mat_tempest_amber_crystal": 6, "mat_aurora_circuit": 3}, "station_altar"),

        # 3. Engineer Railguns (7)
        _rec("railgun_skyship_deck_harquebus", {"mat_skyship_brass_ingot": 7, "mat_sky_barometer_coil": 4, "mat_tempest_amber_crystal": 3, "mat_blueprint_rail_cannon": 1}),
        _rec("railgun_lightning_harpoon_gun", {"mat_skyship_brass_ingot": 7, "mat_thunder_copper_cable": 5, "mat_aether_propeller_hub": 3, "mat_clockwork_spring": 4}),
        _rec("railgun_wind_turbine_accelerator", {"mat_zephyr_wind_turbine": 6, "mat_skyship_brass_ingot": 8, "mat_storm_cloud_silk": 4, "mat_boiler_plate": 3}, "station_furnace"),
        _rec("railgun_horizon_spyglass_sniper", {"mat_horizon_glass_optic": 6, "mat_sky_barometer_coil": 5, "mat_skyship_brass_ingot": 8, "mat_boreal_lens": 3}, "station_furnace"),
        _rec("railgun_barometer_pressure_lance", {"mat_sky_barometer_coil": 6, "mat_tempest_amber_crystal": 5, "mat_thunder_copper_cable": 5, "mat_pressure_regulator": 3}, "station_altar"),
        _rec("railgun_aether_propeller_gauss", {"mat_aether_propeller_hub": 6, "mat_thunder_copper_cable": 5, "mat_horizon_glass_optic": 5, "mat_hv_capacitor": 4}, "station_altar"),
        _rec("railgun_zephyrus_tempest_cannon", {"mat_skyship_brass_ingot": 12, "mat_zephyr_wind_turbine": 6, "mat_tempest_amber_crystal": 6, "mat_boreal_prism_core": 3}, "station_altar"),

        # 4. Engineer Tesla / Storm-Arc Coils (6)
        _rec("tesla_copper_lightning_rod", {"mat_thunder_copper_cable": 6, "mat_skyship_brass_ingot": 6, "mat_sky_barometer_coil": 4, "mat_blueprint_tesla_coil": 1}),
        _rec("tesla_wind_vane_inductor", {"mat_zephyr_wind_turbine": 5, "mat_thunder_copper_cable": 5, "mat_tempest_amber_crystal": 4, "mat_copper_coil": 4}),
        _rec("tesla_tempest_amber_capacitor", {"mat_tempest_amber_crystal": 6, "mat_skyship_brass_ingot": 7, "mat_horizon_glass_optic": 5, "mat_dynamo_magnet": 3}, "station_furnace"),
        _rec("tesla_skyship_mast_coil", {"mat_thunder_copper_cable": 6, "mat_aether_propeller_hub": 5, "mat_sky_barometer_coil": 5, "mat_arc_coil": 4}, "station_altar"),
        _rec("tesla_barometer_arc_fork", {"mat_sky_barometer_coil": 6, "mat_thunder_copper_cable": 6, "mat_storm_cloud_silk": 5, "mat_voltaic_cell": 4}, "station_altar"),
        _rec("tesla_zephyrus_cyclone_dish", {"mat_horizon_glass_optic": 6, "mat_zephyr_wind_turbine": 6, "mat_thunder_copper_cable": 6, "mat_faraday_mesh": 4}, "station_altar"),

        # 5. Engineer Wrenches (6)
        _rec("wrench_skyship_rigging_spanner", {"mat_skyship_brass_ingot": 6, "mat_storm_cloud_silk": 4, "mat_thunder_copper_cable": 3, "mat_brass_gear": 4}),
        _rec("wrench_propeller_hub_wrench", {"mat_aether_propeller_hub": 5, "mat_skyship_brass_ingot": 7, "mat_tempest_amber_crystal": 3, "mat_solder_bar": 4}),
        _rec("wrench_barometer_caliper_ratchet", {"mat_sky_barometer_coil": 5, "mat_skyship_brass_ingot": 7, "mat_horizon_glass_optic": 4, "mat_steam_piston": 3}, "station_furnace"),
        _rec("wrench_aether_turbine_ratchet", {"mat_zephyr_wind_turbine": 6, "mat_aether_propeller_hub": 5, "mat_sky_barometer_coil": 4, "mat_hydro_piston": 3}, "station_altar"),
        _rec("wrench_cloud_anchor_hammer_wrench", {"mat_skyship_brass_ingot": 9, "mat_zephyr_wind_turbine": 5, "mat_storm_cloud_silk": 5, "mat_brass_ingot": 5}, "station_altar"),
        _rec("wrench_zephyrus_storm_tuner", {"mat_thunder_copper_cable": 6, "mat_tempest_amber_crystal": 6, "mat_horizon_glass_optic": 5, "mat_mag_core": 3}, "station_altar"),

        # 6. Engineer Mines (6)
        _rec("mine_brass_pressure_canister", {"mat_skyship_brass_ingot": 6, "mat_sky_barometer_coil": 4, "mat_tempest_amber_crystal": 3, "mat_steam_valve": 4}),
        _rec("mine_sky_anchor_flak_buoy", {"mat_skyship_brass_ingot": 7, "mat_aether_propeller_hub": 4, "mat_storm_cloud_silk": 4, "mat_ballast_valve": 3}),
        _rec("mine_wind_turbine_shrapnel_pod", {"mat_zephyr_wind_turbine": 5, "mat_aether_propeller_hub": 5, "mat_tempest_amber_crystal": 4, "mat_coolant_valve": 3}, "station_furnace"),
        _rec("mine_thunder_coil_charge", {"mat_thunder_copper_cable": 6, "mat_tempest_amber_crystal": 5, "mat_sky_barometer_coil": 4, "mat_neon_tube": 3}, "station_altar"),
        _rec("mine_barometer_prism_cube", {"mat_horizon_glass_optic": 6, "mat_sky_barometer_coil": 5, "mat_tempest_amber_crystal": 5, "mat_prism_lens": 4}, "station_altar"),
        _rec("mine_zephyrus_cyclone_core", {"mat_skyship_brass_ingot": 10, "mat_zephyr_wind_turbine": 6, "mat_thunder_copper_cable": 6, "mat_cryo_condenser": 3}, "station_altar"),

        # 7. Engineer Drills & Pickaxes (4)
        _rec("drill_brass_propeller_auger", {"mat_skyship_brass_ingot": 7, "mat_aether_propeller_hub": 5, "mat_zephyr_wind_turbine": 3, "mat_boiler_plate": 4}),
        _rec("pickaxe_sky_anchor_breaker", {"mat_skyship_brass_ingot": 8, "mat_thunder_copper_cable": 5, "mat_tempest_amber_crystal": 4, "mat_pressure_hull_plate": 3}),
        _rec("drill_zephyr_twin_turbine", {"mat_zephyr_wind_turbine": 6, "mat_aether_propeller_hub": 6, "mat_skyship_brass_ingot": 9, "mat_frost_piston": 3}, "station_furnace"),
        _rec("drill_tempest_prism_cutter", {"mat_horizon_glass_optic": 6, "mat_tempest_amber_crystal": 6, "mat_sky_barometer_coil": 6, "mat_neon_filament": 4}, "station_altar"),

        # 8. Melee Wave (4)
        _rec("sword_skyship_corsair_cutlass", {"mat_skyship_brass_ingot": 7, "mat_storm_cloud_silk": 4, "mat_horizon_glass_optic": 3, "mat_bulkhead_rib_frame": 3}),
        _rec("sword_gale_turbine_greatsword", {"mat_skyship_brass_ingot": 9, "mat_zephyr_wind_turbine": 5, "mat_tempest_amber_crystal": 4, "mat_turbine_blade": 4}, "station_furnace"),
        _rec("halberd_storm_sail_glaive", {"mat_skyship_brass_ingot": 9, "mat_storm_cloud_silk": 5, "mat_thunder_copper_cable": 5, "mat_copper_piping": 4}, "station_altar"),
        _rec("sword_zephyrus_tempest_blade", {"mat_skyship_brass_ingot": 11, "mat_zephyr_wind_turbine": 6, "mat_aether_propeller_hub": 5, "mat_tesla_ingot": 4}, "station_altar"),

        # 9. Ranger (4)
        _rec("bow_skysail_gale_longbow", {"mat_storm_cloud_silk": 6, "mat_skyship_brass_ingot": 6, "mat_zephyr_wind_turbine": 3, "mat_clockwork_spring": 4}),
        _rec("crossbow_cloud_harpoon_arbalest", {"mat_skyship_brass_ingot": 7, "mat_thunder_copper_cable": 5, "mat_tempest_amber_crystal": 4, "mat_flywheel_disc": 3}, "station_workbench"),
        _rec("rifle_barometer_wind_carbine", {"mat_sky_barometer_coil": 6, "mat_horizon_glass_optic": 5, "mat_skyship_brass_ingot": 8, "mat_deepsea_lens": 3}, "station_altar"),
        _rec("bow_zephyrus_lightning_compound", {"mat_aether_propeller_hub": 6, "mat_thunder_copper_cable": 6, "mat_tempest_amber_crystal": 5, "mat_aurora_fiber": 4}, "station_altar"),

        # 10. Mage (3)
        _rec("tome_cyclone_navigation_codex", {"mat_storm_cloud_silk": 6, "mat_horizon_glass_optic": 5, "mat_sky_barometer_coil": 4, "mat_prism_lens": 3}),
        _rec("staff_weathervane_storm_rod", {"mat_zephyr_wind_turbine": 5, "mat_tempest_amber_crystal": 5, "mat_thunder_copper_cable": 4, "mat_aether_capacitor": 3}, "station_furnace"),
        _rec("staff_zephyrus_tempest_scepter", {"mat_horizon_glass_optic": 6, "mat_storm_cloud_silk": 6, "mat_zephyr_wind_turbine": 5, "mat_boreal_prism_core": 3}, "station_altar"),

        # 11. Summoner (3)
        _rec("whip_thunder_copper_chain", {"mat_thunder_copper_cable": 6, "mat_skyship_brass_ingot": 5, "mat_storm_cloud_silk": 4, "mat_copper_coil": 4}, "station_furnace"),
        _rec("whip_zephyr_gale_lash", {"mat_thunder_copper_cable": 6, "mat_zephyr_wind_turbine": 5, "mat_tempest_amber_crystal": 5, "mat_solder_bar": 4}, "station_altar"),
        _rec("staff_storm_wasp_cloud_drake", {"mat_aether_propeller_hub": 6, "mat_storm_cloud_silk": 6, "mat_tempest_amber_crystal": 5, "mat_cyber_sensor": 3}, "station_altar"),

        # 12. Rogue / Assassin (3)
        _rec("dagger_gale_fan_stiletto", {"mat_zephyr_wind_turbine": 5, "mat_skyship_brass_ingot": 6, "mat_storm_cloud_silk": 4, "mat_brass_gear": 4}),
        _rec("chakram_aether_propeller_disc", {"mat_aether_propeller_hub": 6, "mat_skyship_brass_ingot": 7, "mat_horizon_glass_optic": 4, "mat_polar_stabilizer": 3}, "station_furnace"),
        _rec("dagger_zephyr_twin_talons", {"mat_skyship_brass_ingot": 8, "mat_tempest_amber_crystal": 5, "mat_thunder_copper_cable": 5, "mat_vacuum_diode": 4}, "station_altar"),

        # 13. Paladin (3)
        _rec("hammer_skyship_anchor_maul", {"mat_skyship_brass_ingot": 8, "mat_aether_propeller_hub": 5, "mat_sky_barometer_coil": 5, "mat_boiler_plate": 4}),
        _rec("lance_tempest_sky_joust", {"mat_skyship_brass_ingot": 9, "mat_tempest_amber_crystal": 5, "mat_horizon_glass_optic": 5, "mat_superconductor_ring": 3}, "station_furnace"),
        _rec("hammer_zephyrus_thunder_bell", {"mat_zephyr_wind_turbine": 7, "mat_skyship_brass_ingot": 10, "mat_tempest_amber_crystal": 6, "mat_steam_core": 4}, "station_altar"),

        # 14. Bard (2)
        _rec("lute_brass_accordion_chord", {"mat_skyship_brass_ingot": 6, "mat_storm_cloud_silk": 5, "mat_sky_barometer_coil": 4, "mat_sonar_crystal": 3}, "station_furnace"),
        _rec("flute_storm_pipe_panflute", {"mat_skyship_brass_ingot": 7, "mat_zephyr_wind_turbine": 5, "mat_horizon_glass_optic": 5, "mat_sonar_transducer": 3}, "station_altar"),

        # 15. Alchemist (2)
        _rec("flask_pressurized_cloud_bomb", {"mat_horizon_glass_optic": 5, "mat_sky_barometer_coil": 5, "mat_storm_cloud_silk": 4, "mat_alchemical_valve": 4}, "station_furnace"),
        _rec("bomb_thunder_bottle_grenade", {"mat_horizon_glass_optic": 6, "mat_thunder_copper_cable": 5, "mat_tempest_amber_crystal": 5, "mat_liquid_nitrogen_canister": 3}, "station_altar"),

        # 16. Reaper (2)
        _rec("scythe_cyclone_wing_reaper", {"mat_skyship_brass_ingot": 9, "mat_zephyr_wind_turbine": 5, "mat_storm_cloud_silk": 5, "mat_cryo_coil": 3}, "station_furnace"),
        _rec("scythe_zephyrus_storm_pinion", {"mat_aether_propeller_hub": 6, "mat_thunder_copper_cable": 6, "mat_tempest_amber_crystal": 5, "mat_cyber_circuit": 3}, "station_altar"),

        # 17. Chronomancer (2)
        _rec("orb_barometer_sky_compass", {"mat_sky_barometer_coil": 6, "mat_horizon_glass_optic": 5, "mat_tempest_amber_crystal": 5, "mat_pressure_gauge": 4}, "station_furnace"),
        _rec("orb_eye_of_tempest_astrolabe", {"mat_horizon_glass_optic": 6, "mat_zephyr_wind_turbine": 6, "mat_sky_barometer_coil": 5, "mat_boreal_lens": 4}, "station_altar"),
    ]

    return {
        "title": "Kỹ Sư Không Hạm Aether & Bầu Trời Bão Tố",
        "boss_ids": ["boss_s21_storm_dragon_zephyrus"],
        "items": items,
        "recipes": recipes,
        "armor_sets": {},
    }
